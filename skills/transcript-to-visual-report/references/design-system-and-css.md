# 设计系统、组件 CSS 与离线阅读

从[起始模板](../examples/starter-template.html)复制完整阅读框架最快。这里只取需要的 CSS 段落，保留最后的移动端与打印样式。内容优先，图形选型另见[映射表](visual-mapping.md)。目录、主题、来源、表单的行为见[交互约定](provenance-and-interaction.md)。

## 1　双主题与色彩

默认采用编辑部靛蓝。暖纸书卷、墨绿研究均为可选覆盖层，跟在默认变量之后。配色可随材料调整，正文与图形用语义变量。`.ac` 标出重点，`.wr` 与 `.gd` 仅用于有依据的评价，文字同时说明含义。避免整段着色。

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
  --good: #187452;
  --good-soft: rgba(46, 143, 107, .12);
  --on-good: #ffffff;
  --warn: #ae4238;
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

### 暖纸书卷

```css
:root { --page-bg:#f8f5ef; --surface:#fffdf9; --surface-2:#f1ece2; --text:#24201b; --text-2:#6c645a; --accent:#9a5b32; --accent-soft:rgba(154,91,50,.11); --border:#e6dfd3; --border-2:#d2c8b8; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --page-bg:#171512; --surface:#211e1a; --surface-2:#2b2722; --text:#ece7de; --text-2:#a59c8e; --accent:#d69a6c; --accent-soft:rgba(214,154,108,.15); --border:#35302a; --border-2:#474038; } }
:root[data-theme="dark"] { --page-bg:#171512; --surface:#211e1a; --surface-2:#2b2722; --text:#ece7de; --text-2:#a59c8e; --accent:#d69a6c; --accent-soft:rgba(214,154,108,.15); --border:#35302a; --border-2:#474038; }
```

### 墨绿研究

```css
:root { --page-bg:#f4f7f6; --surface:#ffffff; --surface-2:#e9f0ee; --text:#182421; --text-2:#536661; --accent:#1f7a63; --accent-soft:rgba(31,122,99,.10); --border:#dce6e3; --border-2:#c1d3ce; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --page-bg:#101715; --surface:#18221f; --surface-2:#212f2b; --text:#e6efec; --text-2:#93aba4; --accent:#54c4a4; --accent-soft:rgba(84,196,164,.14); --border:#293834; --border-2:#384c46; } }
:root[data-theme="dark"] { --page-bg:#101715; --surface:#18221f; --surface-2:#212f2b; --text:#e6efec; --text-2:#93aba4; --accent:#54c4a4; --accent-soft:rgba(84,196,164,.14); --border:#293834; --border-2:#384c46; }
```

## 2　排版与阅读

先写可独立阅读的正文。可用 `.hero` 放情境或问题，`.score-hero` 只适用于原文指标，`.hero-takeaways` 的数量按内容决定。`section.part` 内放标题和所属内容，目录可用 `data-nav` 缩短显示。可用连续段落、引语、少量模块或混排。正文较长时让 `.module.long` 跨页。`.callout` 用于明确紧迫项，`.insight` 不能冒充原话。

长度只提示阅读成本。约 1,500 字以内常可单线阅读，约 1,500–6,000 字可按主题加小标题，超过约 6,000 字可考虑导航、检索或折叠案例。任何长度都不绑定章节数、首屏样式、交互或图形数量。精简仅折叠 `data-detail` 标记的补充内容。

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
.toc a[aria-current] { color: var(--accent); background: var(--accent-soft); border-color: var(--accent); }
.top-actions { display: flex; align-items: center; gap: 6px; flex-shrink: 0; }
.icon-btn {
  appearance: none; background: var(--surface); border: 1px solid var(--border);
  color: var(--text-2); font-size: 12px; font-weight: 600; border-radius: 999px;
  padding: 5px 10px; cursor: pointer; white-space: nowrap; transition: all .15s ease;
}
.icon-btn:hover { color: var(--text); border-color: var(--border-2); }
.icon-btn[aria-pressed=true] { color: var(--accent); border-color: var(--accent); background: var(--accent-soft); }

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

/* Hero 变体 B：按需并列的摘要 */
.hero-takeaways { display: grid; grid-template-columns: repeat(auto-fit,minmax(min(175px,100%),1fr)); gap: 10px; margin: 20px 0 14px; }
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

.part .p-no { font-size: 11px; font-weight: 800; letter-spacing: .12em; color: var(--accent); white-space: nowrap; }
.part h2 { font-weight: 800; }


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

/* 版面与控制栏。与基础样式合并时放在后面。 */
:root { --serif: "Songti SC", "Source Han Serif SC", "Noto Serif CJK SC", "STSong", "SimSun", serif; }
:root[data-theme=dark] { color-scheme: dark; }
:root[data-theme=light] { color-scheme: light; }
[hidden] { display: none !important; }
::selection { background: var(--accent-soft); color: var(--text); }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
body { font-size: 16px; line-height: 1.85; }
.wrap, .topbar-inner { max-width: 818px; }
.topbar-inner { gap: 16px; min-height: 54px; }
.toc { gap: 2px; }
.toc a, .icon-btn { line-height: 1.45; min-height: 32px; padding: 6px 10px; font-size: 13px; }
.toc a[aria-current] { color: var(--accent); background: var(--accent-soft); }
.icon-btn[aria-pressed=true], .switches button[aria-pressed=true] { background: var(--accent-soft); color: var(--accent); border-color: var(--accent); }
.brand { display: flex; align-items: center; gap: 10px; font-size: 13px; font-weight: 700; letter-spacing: .12em; color: var(--accent); white-space: nowrap; }
.brand::before { content: ""; width: 14px; height: 18px; border: 1.5px solid currentColor; border-left-width: 4px; border-radius: 2px 4px 4px 2px; box-shadow: 3px -3px 0 -1px var(--page-bg), 4px -4px 0 -1px currentColor; margin: 2px 4px 0 0; }
.top-actions { margin-left: auto; }
.skip { position: absolute; left:-9999px; }
.skip:focus { position: fixed; inset: 6px auto auto 8px; background: var(--surface); padding: 8px 12px; z-index: 200; }
.hero { padding: 54px 0 32px; }
.kicker { font-size: 13px; letter-spacing: .12em; }
h1 { margin: 16px 0 18px; font-family: var(--serif); font-size: clamp(32px, 5vw, 43px); line-height: 1.36; text-wrap: balance; }
.verdict { line-height: 1.9; color: var(--text); font-size: 17px; max-width: 42em; }
.meta { display: flex; flex-wrap: wrap; gap: 4px 14px; font-size: 13px; color: var(--text-2); margin-top: 16px; }
.meta span + span { border-left: 1px solid var(--border-2); padding-left: 14px; }
.part { display: block; margin: 0; padding: 8px 0 12px; scroll-margin-top: 70px; }
.part::after { content: none; }
.part h2, .sources h2 { font-size: 23px; line-height: 1.5; white-space: normal; margin: 0 0 16px; letter-spacing: .015em; }
.part .p-no { color: var(--accent); font-size: 13px; letter-spacing: .08em; margin-right: 12px; vertical-align: .18em; font-weight: 700; }
.part + .part { margin-top: 16px; }
.module { padding: 26px 28px; margin-bottom: 16px; }
.module h3 { font-size: 18px; line-height: 1.55; }
.module p { margin: 8px 0; }
.module > :first-child { margin-top: 0; }
.module > :last-child { margin-bottom: 0; }
.module p.sub, .sub, .insight { font-size: 14px; color: var(--text-2); line-height: 1.8; }
.insight { padding: 14px 18px; }
.callout { border-left-color: var(--warn); }
.q { text-wrap: balance; padding-left: 18px; border-left: 2px solid var(--accent); font-size: 20px; font-family: var(--serif); line-height: 1.9; }
.refs { display: inline-flex; max-width: 100%; gap: 3px; flex-wrap: wrap; vertical-align: middle; }
.ref { display: inline-block; font: 600 12px/1.55 var(--font); vertical-align: .1em; color: var(--accent); text-decoration: none; padding: 2px 6px; margin: 0 1px; border-radius: 5px; letter-spacing: .02em; font-variant-numeric: tabular-nums; background: var(--accent-soft); }
.ref:hover { text-decoration: underline; }
.fig { margin: 20px 0 8px; }
.fig svg { margin: 0 auto; }
figcaption.cap { font-size: 13px; line-height: 1.75; margin-top: 12px; }
figcaption.cap .ref { vertical-align: baseline; }
.sources { scroll-margin-top: 76px; margin-top: 36px; border-top: 1px solid var(--border-2); padding-top: 22px; }
.sources ol { list-style: none; padding: 0; }
.sources li, .excerpt { padding: 16px 0; scroll-margin-top: 78px; border-top: 1px solid var(--border); }
.sources li:first-child { border: 0; }
.sources li:target { background: var(--accent-soft); }
.sources b, .excerpt strong { display: block; color: var(--accent); letter-spacing: .015em; font-size: 13px; }
.sources p, .excerpt p { padding-inline-end: .55em; overflow-wrap: anywhere; font-size: 14px; line-height: 1.8; margin-top: 4px; }
.sources a:not(.ref), footer a { color: var(--accent); text-underline-offset: 4px; }
footer { display: flex; align-items: baseline; justify-content: space-between; gap:12px; flex-wrap: wrap; margin-top: 32px; border-top: 1px solid var(--border); padding-top: 18px; font-size: 13px; color: var(--text-2); }
.source-dialog { overflow-wrap: anywhere; color: var(--text); background: var(--surface); border: 1px solid var(--border-2); padding: 0 24px 12px; border-radius: 16px; width: min(560px, 92vw); max-height: 80vh; margin: auto; box-shadow: 0 16px 64px rgb(0 0 0 / .18); }
.source-dialog::backdrop { background: rgb(13 20 36 / .46); }
.dialog-head { display: flex; position: sticky; top: 0; align-items: center; justify-content: space-between; gap: 10px; padding: 16px 0; font-size: 16px; background: var(--surface); }
.relation { color: var(--text-2); font-size: 14px; margin: 0 0 14px; }
.legacy, .subtle { font-size: 14px; color: var(--text-2); }
summary { cursor: pointer; }
.hero-takeaways { grid-template-columns: repeat(auto-fit, minmax(min(175px,100%),1fr)); }
.plan li:last-child::before { background: var(--accent); }
.plan span, .d-cell p, .w-card p, .status-card p, .win-card p, .p-card { font-size: 14px; }
.d-cell h4, .w-head, .p-t, .plan b { font-size: 15px; }
@media screen { body.visuals-only [data-detail] { display: none !important; } }
@media (max-width: 660px) {
  .topbar-inner { padding: 8px 16px; gap: 8px; }
  .brand.compact { font-size: 0; gap: 0; }
  .top-actions { gap: 4px; }
  .icon-btn { padding: 6px 9px; }
  .hero { padding: 34px 0 24px; }
  .verdict { font-size: 16px; }
  .chip, .badge, .e-tag { white-space: normal; overflow-wrap: anywhere; }
  .part h2 { margin-bottom: 12px; }
  .part + .part { margin-top: 8px; }
  .q { font-size: 18px; }
  .meta { gap: 6px 14px; }
  .meta span + span { padding-left: 0; border: 0; }
  .source-dialog { padding-inline: 16px; }
}
```

## 3　SVG 语义类

正文 SVG 用下列样式。绘图示例和周期格、对照、路径、状态等 CSS 组件见[组件手册](svg-chart-cookbook.md)。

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
.fGs { fill: var(--good-soft); } .fAs { fill: var(--accent-soft); } .stB2 { stroke: var(--border-2); }
.onGood { fill: var(--on-good); }
.stA { stroke: var(--accent); } .stW { stroke: var(--warn); } .stG { stroke: var(--good); } .stB { stroke: var(--border); }
.lnA { stroke: var(--accent); stroke-width: 2.5; fill: none; stroke-dasharray: 7 6; stroke-linecap: round; }
.lnS { stroke: var(--accent); stroke-width: 2.5; fill: none; stroke-linecap: round; }
.lnW { stroke: var(--warn); stroke-width: 2.2; fill: none; stroke-dasharray: 5 4; stroke-linecap: round; }
.lnG { stroke: var(--good); stroke-width: 2.6; fill: none; stroke-linecap: round; }
/* 防压线文字描边光晕：文字靠近曲线或网格线时必加 */
svg.recipe text { font-size: 15px; }
@media (max-width: 600px) { svg.recipe text { font-size: 19px; } }
.svg-halo { paint-order: stroke fill; stroke: var(--surface); stroke-width: 4.5px; stroke-linejoin: round; }
```

## 4　可选练习与自测

清单、折叠问答、填写和导出的样式可分别取用。输入项使用可见标签，给键盘焦点留轮廓。填写区域默认标记 `data-private`，正文保留练习题意，打印时排除个人草稿。

```css
/* 可勾选行动清单（配合 localStorage 记录进度） */
.checklist { list-style: none; margin: 12px 0 4px; display: flex; flex-direction: column; gap: 8px; }
.checklist label {
  display: flex; align-items: flex-start; gap: 10px; cursor: pointer;
  background: var(--surface-2); border: 1px solid var(--border);
  border-radius: 10px; padding: 10px 12px; font-size: 13.5px; transition: opacity .15s ease;
}
.checklist input[type="checkbox"] { margin-top: 4px; accent-color: var(--accent); width: 16px; height: 16px; flex-shrink: 0; }
.checklist label:has(input:checked) { text-decoration: line-through; }

/* 零 JS 折叠自测问答（适合课后复习单 / 访谈 FAQ） */
.qa-item { border: 1px solid var(--border); border-radius: 10px; background: var(--surface-2); margin: 8px 0; overflow: hidden; }
.qa-item summary { list-style: none; padding: 11px 14px; font-size: 13.5px; font-weight: 650; cursor: pointer; display: flex; justify-content: space-between; align-items: center; gap: 10px; }
.qa-item summary::-webkit-details-marker { display: none; }
.qa-item summary::after { content: "展开"; font-size: 11px; color: var(--accent); font-weight: 600; flex-shrink: 0; }
.qa-item[open] summary::after { content: "收起"; color: var(--text-2); }
.qa-body { padding: 0 14px 12px; font-size: 13px; color: var(--text-2); line-height: 1.7; border-top: 1px solid var(--border); padding-top: 10px; }

.workbook { margin-top: 18px; padding: 18px; border-radius: 12px; border:1px solid var(--border); background: var(--surface-2); }
.workbook .checklist label { background: var(--surface); border: 1px solid var(--border); }
.workbook input[type=checkbox] { accent-color: var(--accent); }
.workbook .checklist input:checked + span { text-decoration: line-through; }
.workbook .checklist label:has(input:checked) { opacity: 1; text-decoration: none; }
.workbook label { display: flex; align-items: center; gap: 10px; font-size: 14px; }
.workbook label + label { margin-top: 8px; }
.workbook label b { color: var(--accent); font-size: 13px; font-variant-numeric: tabular-nums; }
.workbook input[type=text], .workbook textarea { display:block; min-width:0; flex: 1; width:100%; background:var(--surface); color:var(--text); border:1px solid var(--border-2); padding: 9px 12px; font: 16px/1.55 var(--font); border-radius:7px; }
.workbook textarea { min-height: 150px; resize: vertical; }
.workbook [data-export] label { display: block; margin-top: 12px; }
.workbook [data-export] textarea { margin-top: 6px; min-height: 190px; }
.workbook fieldset { border: 0; min-width:0; margin: 14px 0; }
.workbook legend { margin-bottom: 10px; font-weight: 600; font-size: 15px; }
.switches, .form-actions { display: flex; gap: 8px; flex-wrap: wrap; }
.switches .icon-btn { border-radius:7px; }
.form-actions { margin-top:10px; }
.form-actions .primary { color: var(--surface); background: var(--accent); }
.workbook [role=status], .workbook [data-feedback] { font-size: 13px; color:var(--text-2); }
.workbook [data-feedback]:empty { display:none; }
@media (max-width:600px) { .workbook { padding:12px; }
  .switches { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 5px; }
  .switches .icon-btn { padding: 6px 2px; font-size: 13px; white-space: normal; }
  .switches .seq { display:none; }
}
```

## 5　移动端与打印兜底

最后放入 `<style id="mobile-safety-net">`。它提供基础防护，仍需实测长标题、长词与 SVG。适合横向阅读的宽表可用 `.table-scroll` 局部滚动。`data-keep-columns` 只用于足够紧凑的内容，放大字体后也要可读。避免给固定高度容器强制隐藏溢出。打印白底、还原精简内容、隐藏按钮，长节允许分页。

```css
/* Component-name-agnostic mobile safety net */
*, *::before, *::after { box-sizing: border-box; }
html { width: 100%; min-width: 0; -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { width: 100%; min-width: 0; margin: 0; overflow-wrap: break-word; }
main, header, footer, nav, section, article, aside, figure, div, ul, ol, li, dl, dd, details { min-width: 0; }
img, picture, video, canvas, svg { display: block; max-width: 100%; height: auto; }
pre, code, kbd, samp { max-width: 100%; overflow-wrap: anywhere; word-break: break-word; }
h1, h2, h3, h4, h5, h6, p, li, td, th, dt, dd, blockquote, figcaption { overflow-wrap: anywhere; }
input, textarea, select, button { max-width: 100%; font-family: inherit; }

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
  body { font-size: 15px !important; line-height: 1.66 !important; }
  .wrap { padding: 0 16px 56px !important; }
  .module { padding: 18px 16px 16px; }
  h1 { font-size: 30px !important; line-height: 1.24 !important; letter-spacing: 0 !important; }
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
  button.icon-btn { min-height: 36px; }
  .part h2, .chip, .badge { white-space: normal; }
  .module, .duo > *, .w-cards > *, .status-grid > * { min-width: 0; }
  .part .p-no { white-space: normal; }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    scroll-behavior: auto !important;
    animation-duration: .01ms !important;
    transition-duration: .01ms !important;
  }
}

/* 常规打印保留正文、图注和出处。私密草稿只由读者主动导出。 */
@media print {
  :root, :root[data-theme], :root:not([data-theme]) {
    color-scheme: light !important;
    --page-bg: white !important; --surface: white !important; --surface-2: #f3f4f6 !important;
    --text: #111 !important; --text-2: #303239 !important; --border: #d0d2d8 !important; --border-2: #9397a4 !important;
    --accent: #2c407c !important; --accent-soft: #eef2fb !important; --good: #165a48 !important; --warn: #943728 !important;
    --good-soft: #e9f3ed !important; --warn-soft: #faefed !important; --on-good: white !important;
  }
  :focus-visible { outline: none; }
  .topbar, .read-progress, .src-btn, .skip, button, dialog, [data-private], footer { display: none !important; }
  html, body { background: white !important; color: #111 !important; transition:none !important; font-size: 11pt; }
  .wrap { width:100%; max-width: none; padding: 0 !important; }
  .wrap .hero { padding: 0 0 12px; }
  .wrap .hero h1 { font-size: 26pt; margin: 8px 0 10px; }
  .wrap .part { margin: 0; padding: 4px 0; }
  .wrap .sources { margin-top: 14px; padding-top: 14px; }
  .wrap .entry { padding: 14px 0; }
  .wrap .sources li { padding: 8px 0; }
  .wrap .sources > .sub { break-after: avoid; }
  .wrap .entry p, .wrap .entry .q { color: #111; }
  .wrap .module h3 { margin-bottom: 6px; }
  .wrap .fig { margin-top: 8px; }
  .wrap .bucket svg { max-width: 438px; }
  .wrap .reading-map { margin: 14px 0 0; padding: 16px; }
  .wrap .part h2 { margin-bottom: 10px; font-size: 16pt; }
  h1, h2, h3, h4, summary { break-after: avoid; }
  p, li { orphans: 2; widows: 2; }
  figure, .callout, .sources li, .qa-item, .win-card, .d-cell, .entry { break-inside: avoid; }
  .module { break-inside: avoid; padding: 14px 16px; }
  .module.long { break-inside: auto; }
  .fig, svg { print-color-adjust: exact; -webkit-print-color-adjust: exact; }
  .ref { padding-inline: 3px; background: transparent; }
  .sources p { font-size: 10pt; }
  .sources, .part { break-inside:auto; }
  .qa-item summary::after { display: none; }
  details::details-content { display:block !important; content-visibility: visible !important; }
}
```
