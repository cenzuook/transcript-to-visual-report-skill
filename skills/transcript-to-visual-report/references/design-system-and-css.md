# 设计系统、全套组件 CSS 与移动端安全网规范

本参考文档提炼并增强自高质感编辑部级图文简报系统，包含 **CSS 变量体系、核心布局与卡片组件、轻量交互栏样式、以及类名无关的移动端安全网**。生成 HTML 时可直接内联到 `<head><style>` 中。

---

## 1. 语义配色与双主题变量（Light / Dark）

### 预设 A：编辑部靛蓝（默认 · 适合年终复盘 / 个人思考 / 会议纪要 / 技术总结）

```css
:root {
  color-scheme: light dark;
  --page-bg: #f6f7fa;
  --surface: #ffffff;
  --surface-2: #eef1f7;
  --text: #1c2333;
  --text-2: #5c6577;
  --accent: #4c5fd5;
  --accent-soft: rgba(76, 95, 213, .10);
  --border: #e3e7ef;
  --border-2: #cdd4e4;
  --good: #2e8f6b;
  --good-soft: rgba(46, 143, 107, .12);
  --on-good: #ffffff;
  --warn: #c2554a;
  --warn-soft: rgba(194, 85, 74, .10);
  --radius: 14px;
  --font: -apple-system, BlinkMacSystemFont, "PingFang SC", "Noto Sans SC", "Microsoft YaHei", sans-serif;
}

@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --page-bg: #111420;
    --surface: #1a1e2b;
    --surface-2: #232839;
    --text: #e8eaf2;
    --text-2: #9aa3ba;
    --accent: #8b9bf0;
    --accent-soft: rgba(139, 155, 240, .14);
    --border: #2b3042;
    --border-2: #3a4157;
    --good: #57c496;
    --good-soft: rgba(87, 196, 150, .14);
    --on-good: #0d1f18;
    --warn: #e08a80;
    --warn-soft: rgba(224, 138, 128, .12);
  }
}

:root[data-theme="dark"] {
  --page-bg: #111420;
  --surface: #1a1e2b;
  --surface-2: #232839;
  --text: #e8eaf2;
  --text-2: #9aa3ba;
  --accent: #8b9bf0;
  --accent-soft: rgba(139, 155, 240, .14);
  --border: #2b3042;
  --border-2: #3a4157;
  --good: #57c496;
  --good-soft: rgba(87, 196, 150, .14);
  --on-good: #0d1f18;
  --warn: #e08a80;
  --warn-soft: rgba(224, 138, 128, .12);
}
```

### 可选预设 B：暖纸书卷（适合读书笔记 / 人文历史 / 深度访谈）
- 浅色：`--page-bg:#f8f5ef; --surface:#fffdf9; --surface-2:#f1ece2; --text:#24201b; --text-2:#6c645a; --accent:#9a5b32; --accent-soft:rgba(154,91,50,.11); --border:#e6dfd3; --border-2:#d2c8b8;`
- 暗黑：`--page-bg:#171512; --surface:#211e1a; --surface-2:#2b2722; --text:#ece7de; --text-2:#a59c8e; --accent:#d69a6c; --accent-soft:rgba(214,154,108,.15); --border:#35302a; --border-2:#474038;`

### 可选预设 C：墨绿研究（适合商业分析 / 财务复盘 / 行业调研）
- 浅色：`--page-bg:#f4f7f6; --surface:#ffffff; --surface-2:#e9f0ee; --text:#182421; --text-2:#536661; --accent:#1f7a63; --accent-soft:rgba(31,122,99,.10); --border:#dce6e3; --border-2:#c1d3ce;`
- 暗黑：`--page-bg:#101715; --surface:#18221f; --surface-2:#212f2b; --text:#e6efec; --text-2:#93aba4; --accent:#54c4a4; --accent-soft:rgba(84,196,164,.14); --border:#293834; --border-2:#384c46;`

---

## 2. 基础排版、Hero、章节与卡片 CSS

```css
* { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }
html, body { background-color: var(--page-bg); transition: background-color .2s ease, color .2s ease; }
body {
  font-family: var(--font);
  font-size: 15px;
  line-height: 1.75;
  color: var(--text);
  -webkit-font-smoothing: antialiased;
}
.wrap { max-width: 720px; margin: 0 auto; padding: 0 20px 72px; }
b, strong { font-weight: 650; }
.wr { color: var(--warn); font-weight: 600; }
.gd { color: var(--good); font-weight: 600; }
.ac { color: var(--accent); font-weight: 600; }

/* 顶部进度条与吸顶交互栏 */
.read-progress {
  position: fixed; top: 0; left: 0; height: 2.5px; width: 0%;
  background: var(--accent); z-index: 100; transition: width .1s linear;
}
.topbar {
  position: sticky; top: 0; z-index: 50;
  background: var(--page-bg);
  background: color-mix(in srgb, var(--page-bg) 88%, transparent);
  backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--border);
}
.topbar-inner {
  max-width: 720px; margin: 0 auto; padding: 8px 20px;
  display: flex; align-items: center; gap: 10px;
}
.toc {
  display: flex; align-items: center; gap: 6px; flex: 1; min-width: 0;
  overflow-x: auto; scrollbar-width: none; -webkit-overflow-scrolling: touch;
}
.toc::-webkit-scrollbar { display: none; }
.toc a {
  flex: 0 0 auto; text-decoration: none; font-size: 12px; font-weight: 600;
  color: var(--text-2); padding: 4px 10px; border-radius: 999px;
  border: 1px solid transparent; transition: all .15s ease; white-space: nowrap;
}
.toc a:hover { color: var(--text); background: var(--surface-2); }
.toc a.active { color: var(--accent); background: var(--accent-soft); border-color: var(--accent); }
.top-actions { display: flex; align-items: center; gap: 6px; flex-shrink: 0; }
.icon-btn {
  appearance: none; background: var(--surface); border: 1px solid var(--border);
  color: var(--text-2); font-size: 12px; font-weight: 600; border-radius: 999px;
  padding: 5px 10px; cursor: pointer; white-space: nowrap; transition: all .15s ease;
}
.icon-btn:hover { color: var(--text); border-color: var(--border-2); }
.icon-btn.active { color: var(--accent); border-color: var(--accent); background: var(--accent-soft); }

/* Hero 首屏 */
.hero { padding: 36px 0 6px; }
.kicker { font-size: 12px; letter-spacing: .14em; color: var(--accent); font-weight: 700; }
h1 { font-size: clamp(27px, 6.4vw, 35px); line-height: 1.28; font-weight: 800; letter-spacing: .01em; margin: 12px 0; }
.verdict { color: var(--text-2); font-size: 15.5px; max-width: 60ch; }
.score-hero { display: flex; align-items: center; gap: 26px; flex-wrap: wrap; margin: 24px 0 16px; }
.big .b-row { display: flex; align-items: baseline; gap: 5px; line-height: 1; }
.big .num { font-size: 60px; font-weight: 800; color: var(--accent); letter-spacing: -.02em; font-variant-numeric: tabular-nums; }
.big .den { font-size: 16px; color: var(--text-2); font-weight: 600; }
.big .b-lbl { display: block; font-size: 12px; color: var(--text-2); margin-top: 8px; }
.hm-row { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.hm-note { font-size: 12.5px; color: var(--text-2); margin-top: 8px; }
.arr { color: var(--text-2); font-weight: 600; }

/* Hero 变体 B：无主评分时的 3 条核心结论卡 */
.hero-takeaways { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 20px 0 14px; }
.takeaway { background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 12px 14px; }
.takeaway .t-k { font-size: 11px; font-weight: 700; color: var(--accent); margin-bottom: 4px; letter-spacing: .04em; }
.takeaway .t-v { font-size: 13px; color: var(--text); line-height: 1.55; }

/* 胶囊标签 */
.chip {
  display: inline-block; font-size: 11px; padding: 2px 10px;
  border-radius: 999px; border: 1px solid var(--border-2);
  color: var(--text-2); white-space: nowrap;
}
.c-acc { color: var(--accent); border-color: var(--accent); background: var(--accent-soft); }
.c-good { color: var(--good); border-color: var(--good); background: var(--good-soft); }
.c-warn { color: var(--warn); border-color: var(--warn); background: var(--warn-soft); }

/* 章节与模块卡片 */
.part { display: flex; align-items: center; gap: 12px; margin: 44px 0 16px; scroll-margin-top: 64px; }
.part .p-no { font-size: 11px; font-weight: 800; letter-spacing: .12em; color: var(--accent); white-space: nowrap; }
.part h2 { font-size: 20px; font-weight: 800; white-space: nowrap; }
.part::after { content: ""; flex: 1; height: 1px; background: var(--border); }

.module {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 22px 22px 20px; margin-bottom: 16px;
}
.module h3 { font-size: 16.5px; font-weight: 750; margin-bottom: 10px; }
.module p { margin: 7px 0; }
.module p.sub { font-size: 13px; color: var(--text-2); }
ul.b { list-style: none; margin: 8px 0 2px; }
ul.b li { position: relative; padding-left: 16px; margin: 6px 0; }
ul.b li::before {
  content: ""; position: absolute; left: 2px; top: 11px;
  width: 5px; height: 5px; border-radius: 50%; background: var(--accent);
}
.callout { border-left: 4px solid var(--warn); }
.insight {
  margin-top: 12px; background: var(--surface-2); border-left: 3px solid var(--accent);
  border-radius: 8px; padding: 10px 14px; font-size: 13px; color: var(--text-2); line-height: 1.7;
}

/* 图表容器与原话溯源按钮 */
.fig { margin: 14px 0 6px; position: relative; }
.fig-foot { display: flex; align-items: flex-start; justify-content: space-between; gap: 10px; margin-top: 6px; }
figcaption.cap { font-size: 11.5px; color: var(--text-2); flex: 1; }
.src-btn {
  appearance: none; background: transparent; border: 1px solid var(--border);
  color: var(--text-2); font-size: 11px; border-radius: 999px;
  padding: 2px 9px; cursor: pointer; flex-shrink: 0; transition: all .15s ease;
}
.src-btn:hover { color: var(--accent); border-color: var(--accent); background: var(--accent-soft); }
.src-drawer {
  display: none; margin-top: 8px; padding: 10px 12px; border-radius: 8px;
  background: var(--surface-2); border: 1px dashed var(--border-2);
  font-size: 12.5px; color: var(--text-2); line-height: 1.65;
}
.src-drawer.open { display: block; }
.src-drawer .src-rel { color: var(--text); font-weight: 600; margin-bottom: 4px; }

/* 精简模式（仅看图表与要点） */
body.visuals-only .module > p:not(.keep),
body.visuals-only .module > ul.b { display: none; }
body.visuals-only .module:not(:has(figure)):not(.callout):not(:has(.insight)) { opacity: .6; }
```

---

## 3. SVG 统一样式类（暗黑模式自动适配核心）

所有内联 `<svg>` 均通过以下 CSS 类着色，**绝不在 SVG 属性里写死十六进制颜色**：

```css
svg { display: block; width: 100%; height: auto; max-width: 600px; font-family: inherit; }
.ax { stroke: var(--border-2); stroke-width: 1; }
.gl { stroke: var(--border); stroke-width: 1; }
.gp { stroke: var(--text-2); stroke-width: 1; stroke-dasharray: 4 4; opacity: .5; }
.sT { fill: var(--text); font-size: 12px; }
.sB { fill: var(--text); font-size: 13px; font-weight: 600; }
.sLab { fill: var(--text-2); font-size: 12px; }
.sSub { fill: var(--text-2); font-size: 11px; }
.s11 { font-size: 11px; } .s115 { font-size: 11.5px; } .s105 { font-size: 10.5px; } .s95 { font-size: 9.5px; }
.mid { text-anchor: middle; } .end { text-anchor: end; } .fw { font-weight: 600; }
.cA { fill: var(--accent); } .cW { fill: var(--warn); } .cG { fill: var(--good); }
.fSurf { fill: var(--surface); } .fS2 { fill: var(--surface-2); } .fWs { fill: var(--warn-soft); }
.onGood { fill: var(--on-good); }
.stA { stroke: var(--accent); } .stW { stroke: var(--warn); } .stG { stroke: var(--good); } .stB { stroke: var(--border); }
.lnA { stroke: var(--accent); stroke-width: 2.5; fill: none; stroke-dasharray: 7 6; stroke-linecap: round; }
.lnS { stroke: var(--accent); stroke-width: 2.5; fill: none; stroke-linecap: round; }
.lnW { stroke: var(--warn); stroke-width: 2.2; fill: none; stroke-dasharray: 5 4; stroke-linecap: round; }
.lnG { stroke: var(--good); stroke-width: 2.6; fill: none; stroke-linecap: round; }
/* 防压线文字描边光晕：文字靠近曲线或网格线时必加 */
.svg-halo { paint-order: stroke fill; stroke: var(--surface); stroke-width: 4.5px; stroke-linejoin: round; }
```

---

## 3.5 按需内容互动组件（复选清单 & 折叠自测问答）

```css
/* 可勾选行动清单（配合 localStorage 记录进度） */
.checklist { list-style: none; margin: 12px 0 4px; display: flex; flex-direction: column; gap: 8px; }
.checklist label {
  display: flex; align-items: flex-start; gap: 10px; cursor: pointer;
  background: var(--surface-2); border: 1px solid var(--border);
  border-radius: 10px; padding: 10px 12px; font-size: 13.5px; transition: opacity .15s ease;
}
.checklist input[type="checkbox"] { margin-top: 4px; accent-color: var(--accent); width: 16px; height: 16px; flex-shrink: 0; }
.checklist label:has(input:checked) { opacity: .65; text-decoration: line-through; }

/* 零 JS 折叠自测问答（适合课后复习单 / 访谈 FAQ） */
.qa-item { border: 1px solid var(--border); border-radius: 10px; background: var(--surface-2); margin: 8px 0; overflow: hidden; }
.qa-item summary { list-style: none; padding: 11px 14px; font-size: 13.5px; font-weight: 650; cursor: pointer; display: flex; justify-content: space-between; align-items: center; gap: 10px; }
.qa-item summary::-webkit-details-marker { display: none; }
.qa-item summary::after { content: "展开"; font-size: 11px; color: var(--accent); font-weight: 600; flex-shrink: 0; }
.qa-item[open] summary::after { content: "收起"; color: var(--text-2); }
.qa-body { padding: 0 14px 12px; font-size: 13px; color: var(--text-2); line-height: 1.7; border-top: 1px solid var(--border); padding-top: 10px; }
```

---

## 4. 移动端安全网 CSS（必选 · 类名无关兜底）

将此段样式放在 `<head>` 的最后一个 `<style id="mobile-safety-net">` 中。即使模型按新题材自由发明了新组件类名，也能保证手机端（375px–430px）零溢出、不挤压、不留空半行：

```css
/* Component-name-agnostic mobile safety net */
*, *::before, *::after { box-sizing: border-box; }
html { width: 100%; min-width: 0; -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { width: 100%; min-width: 0; margin: 0; overflow-wrap: break-word; }
main, header, footer, nav, section, article, aside, figure, div, ul, ol, li, dl, dd, details { min-width: 0; }
img, picture, video, canvas, svg { display: block; max-width: 100%; height: auto; }
pre, code, kbd, samp { max-width: 100%; overflow-wrap: anywhere; word-break: break-word; }
h1, h2, h3, h4, h5, h6, p, li, td, th, dt, dd, blockquote, figcaption { overflow-wrap: anywhere; }
input, textarea, select, button { max-width: 100%; font: inherit; }

/* 表格防溢出横向滚动 */
.table-scroll, .table-wrap, .matrix-wrap, [data-table-scroll], [data-scroll-x] {
  max-width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch;
}
.data-value, .metric-value, [data-value] { max-width: 100%; font-variant-numeric: tabular-nums; }

/* 任何网格仅剩唯一子元素时自动占满整行 */
[class*="grid"] > :only-child,
[class*="board"] > :only-child,
[class*="cluster"] > :only-child,
[class*="split"] > :only-child,
[class*="cols"] > :only-child,
[class*="columns"] > :only-child,
[class*="layout"] > :only-child,
[class*="panel"] > :only-child,
[data-grid] > :only-child,
[data-cols] > :only-child {
  grid-column: 1 / -1 !important;
  width: 100% !important;
}

@media (max-width: 600px) {
  body { font-size: 14.5px !important; line-height: 1.66 !important; }
  .wrap { padding: 0 16px 56px !important; }
  .module { padding: 18px 16px 16px; }
  h1 { font-size: 27px !important; line-height: 1.24 !important; letter-spacing: 0 !important; }
  h2 { font-size: 19px !important; line-height: 1.3 !important; letter-spacing: 0 !important; }
  h3 { font-size: 16px !important; line-height: 1.42 !important; letter-spacing: 0 !important; }

  /* 通用多列折叠：除非声明 data-keep-columns，否则统一退化为单列 */
  [class*="grid"]:not([data-keep-columns]),
  [class*="board"]:not([data-keep-columns]),
  [class*="split"]:not([data-keep-columns]),
  [class*="cols"]:not([data-keep-columns]),
  [class*="columns"]:not([data-keep-columns]),
  [class*="layout"]:not([data-keep-columns]),
  [data-grid]:not([data-keep-columns]) {
    grid-template-columns: minmax(0, 1fr) !important;
  }
  /* 声明 data-keep-columns 的紧凑网格保持双列，奇数尾项自动通栏 */
  [data-keep-columns]:not(.mstrip) { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }
  [data-keep-columns]:not(.mstrip) > :last-child:nth-child(odd) { grid-column: 1 / -1 !important; }
  [data-span-all] { grid-column: 1 / -1 !important; }

  /* 横向流转竖向 */
  [class*="flow"], [class*="chain"], [class*="timeline"] { flex-direction: column !important; }
  table { font-size: 12.5px; }
  th, td { padding: 9px 8px !important; }
  button.icon-btn { min-height: 34px; }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    scroll-behavior: auto !important;
    animation-duration: .01ms !important;
    transition-duration: .01ms !important;
  }
}

/* 打印与导出 PDF 友好样式 */
@media print {
  .topbar, .read-progress, .src-btn, .six-btns { display: none !important; }
  html, body { background: #fff !important; color: #111 !important; }
  .wrap { max-width: 100%; padding: 0; }
  .module, figure, .callout { break-inside: avoid; page-break-inside: avoid; }
  .src-drawer { border-style: solid; }
}
```
