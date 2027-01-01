#!/usr/bin/env python3
"""Preflight V2 HTML reports with only the Python standard library."""
import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

VOID = set("area base br col embed hr img input link meta param source track wbr".split())
KINDS = {"quote", "paraphrase", "synthesis", "calculation", "suggestion"}
IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
COLOR = re.compile(r"#[a-fA-F0-9]{3,8}\b")
URL = re.compile(r"""url\(\s*['"]?([^)'"\s]+)""", re.I)


class Element:
    def __init__(self, tag, attrs, line):
        self.tag, self.a, self.line = tag, dict(attrs), line
        self.children, self.content = [], []

    def get(self, key):
        return (self.a.get(key) or "").strip()

    def text(self):
        return "".join(t.text() if isinstance(t, Element) else t for t in self.content)

    def descendants(self):
        for child in self.children:
            yield child
            yield from child.descendants()


class Report(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.nodes, self.errors = [], []
        self.ids, self.sources, self.books = {}, {}, set()

    def error_at(self, node, reason):
        self.errors.append(f"L{node.line if node else 1} {reason}")

    def handle_starttag(self, tag, attrs):
        node = Element(tag, attrs, self.getpos()[0])
        self.nodes.append(node)
        if self.stack:
            self.stack[-1].children.append(node)
            self.stack[-1].content.append(node)
        if len(node.a) != len(attrs):
            self.error_at(node, f"重复属性 <{tag}>")
        if "id" in node.a:
            ident = node.get("id")
            if not ident or ident in self.ids:
                self.error_at(node, f"空或重复 id {ident}")
            self.ids[ident] = node
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1].tag != tag:
            self.errors.append(f"L{self.getpos()[0]} 标签不匹配 </{tag}>")
        else:
            self.stack.pop()

    def handle_data(self, data):
        if self.stack:
            self.stack[-1].content.append(data)

    def resource(self, node, url):
        if url.startswith("#"):
            if url[1:] not in self.ids:
                self.error_at(node, "未找到页内目标 " + url)
        elif not url.lower().startswith("data:"):
            self.error_at(node, "存在非内联地址 " + url[:80])

    def check_claim(self, node):
        kind = node.get("data-kind")
        ids = node.get("data-source-ids").split()
        if kind not in KINDS:
            self.error_at(node, "缺少或不支持的 data-kind")
        if not ids and kind != "suggestion":
            self.error_at(node, "主张缺少来源编号")
        if len(ids) != len(set(ids)):
            self.error_at(node, "同一主张多次引用同一个编号")
        for key in ids:
            if key not in self.sources:
                self.error_at(node, f"没有可读出处 {key}")
        if kind == "quote":
            pieces = [x.text() for x in node.descendants() if "data-verbatim" in x.a]
            if not pieces or len(ids) != 1:
                self.error_at(node, "直接引语需分别指向一个来源并标记 data-verbatim")
            for piece in pieces:
                if not piece.strip() or not any(
                    key in self.sources and self.sources[key][0] in {"transcript", "record"}
                    and piece in self.sources[key][1] for key in ids
                ):
                    self.error_at(node, "找不到逐字匹配的原句，或所指材料仅为旧摘录")

    def check(self):
        for n in self.stack:
            self.error_at(n, f"未闭合 <{n.tag}>")
        for tag in ("html", "title", "body", "h1"):
            found = [n for n in self.nodes if n.tag == tag]
            if len(found) != 1 or not found[0].text().strip():
                self.error_at(None, f"需要一个有内容的 <{tag}>")
        styles = [n for n in self.nodes if n.tag == "style"]
        if not styles or styles[-1].get("id") != "mobile-safety-net":
            self.error_at(None, "缺少最后的移动端安全网样式")
        if not any(re.search(r"@media\s+print\b", n.text()) for n in styles):
            self.error_at(None, "缺少打印样式")
        rid = next((n.get("data-report-id") for n in self.nodes if n.tag == "html"), "")
        for n in self.nodes:
            if "data-source" not in n.a:
                continue
            paragraphs = [x.text().strip() for x in n.children if x.tag == "p"]
            labels = [x.text().strip() for x in n.children if x.tag == "b"]
            st, key = n.get("data-source"), n.get("id")
            if not key or st not in {"transcript", "excerpt", "record"} or not any(labels) or not any(paragraphs):
                self.error_at(n, "出处需有 id、来源类型、可读定位 b 和内容 p")
            else:
                self.sources[key] = (st, "\n".join(paragraphs))
        charts = set()
        for n in self.nodes:
            for key in ("href", "xlink:href", "src", "poster", "action", "formaction"):
                if key in n.a:
                    self.resource(n, n.get(key))
            if n.tag in {"base", "iframe", "object", "embed"} or "srcset" in n.a:
                self.error_at(n, "含嵌入文档或多源资源，需改为单文件内联")
            for key in ("aria-controls", "aria-labelledby", "aria-describedby", "for"):
                for ident in n.get(key).split():
                    self.resource(n, "#" + ident)
            css = n.text() if n.tag == "style" else n.get("style")
            if re.search(r"@import\b", css, re.I):
                self.error_at(n, "含外部样式导入")
            for url in URL.findall(css):
                self.resource(n, url)
            if "data-source-ids" in n.a or "data-kind" in n.a:
                self.check_claim(n)
            if n.tag == "figure":
                chart_id = n.get("data-visual-id")
                if chart_id in charts:
                    self.error_at(n, "重复的图形标识 " + chart_id)
                charts.add(chart_id)
                for a in ("visual-id", "visual-title", "visual-relation", "visual-type", "kind", "source-ids"):
                    if not n.get("data-" + a):
                        self.error_at(n, f"图形缺少 data-{a}")
                caps = [x for x in n.children if x.tag == "figcaption"]
                if len(caps) != 1 or not caps[0].text().strip() or caps[0] not in (n.children[0], n.children[-1]):
                    self.error_at(n, "图注须是 figure 的首个或末个直接子元素")
            if n.tag == "svg":
                box = n.get("viewbox").split()
                if len(box) != 4 or box[:3] != ["0", "0", "480"] or not re.fullmatch(r"[1-9]\d*(?:\.\d+)?", box[-1]):
                    self.error_at(n, "检查正文 SVG viewBox")
                if not (n.get("aria-label") or n.get("aria-labelledby") or n.get("aria-hidden") == "true"):
                    self.error_at(n, "SVG 缺少可访问名称")
                for x in [n, *n.descendants()]:
                    for k in ("stroke", "fill", "color", "stop-color", "style", "marker-end", "marker-start", "clip-path", "mask", "filter"):
                        v = x.get(k)
                        if COLOR.search(URL.sub("", v)):
                            self.error_at(x, "SVG 含硬编码颜色")
                        if k != "style":
                            for url in URL.findall(v):
                                self.resource(x, url)
            if "data-workbook" in n.a:
                wid = n.get("data-workbook")
                fields = [x.get("name") for x in n.descendants()
                          if x.tag in {"input", "textarea"} and "data-manual" not in x.a]
                if not IDENTIFIER.fullmatch(rid) or not IDENTIFIER.fullmatch(wid) or (rid, wid) in self.books:
                    self.error_at(n, "报告或表单标识无效或重复")
                if not fields or not all(fields) or len(fields) != len(set(fields)):
                    self.error_at(n, "填写项缺少唯一名称")
                self.books.add((rid, wid))
        return len(charts)


def main():
    parser = argparse.ArgumentParser(description="检查 V2 离线报告结构，另需复核文意和渲染")
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    failed, used = False, {}
    for path in args.files:
        doc = Report()
        try:
            doc.feed(path.read_text(encoding="utf-8-sig"))
            doc.close()
            figures = doc.check()
        except (OSError, UnicodeError) as exc:
            print(f"FAIL {path}  {exc}")
            failed = True
            continue
        for key in doc.books:
            if key in used and path.resolve() != used[key]:
                doc.error_at(None, f"表单标识与 {used[key].name} 冲突 {key}")
            used[key] = path.resolve()
        if doc.errors:
            failed = True
            print(f"FAIL {path}")
            for error in doc.errors:
                print("  " + error)
        else:
            print(f"PASS {path}  出处 {len(doc.sources)}  图形 {figures}  表单 {len(doc.books)}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
