# transcript-to-visual-report

一套跨平台通用的 **Agent Skill**：将杂乱的语音转写稿、年终复盘、访谈实录、播客干货、会议纪要、读书笔记或课后复习单，转化为**单文件、零外链、浅/深双主题自适应、移动端与打印皆友好、带按需轻交互与原话溯源**的编辑部级互动图文 HTML 简报。

## 核心特性

- **编辑室级重构**：倒金字塔 Hero 首屏（评分型 / 3 条结论卡 / 纯导语型 3 种变体自适应）+ 跨段主题聚类 + 按短/中/长篇自动匹配模块密度。
- **零幻觉原话溯源**：每张图表强制绑定 `data-visual-source` 原文依据，自动生成可点击展开的「原话」抽屉；概数与定性示意在 `<figcaption>` 诚实标注。
- **15+ 视觉组件库**：8 类手写内联 SVG（全 CSS 变量着色，暗黑模式零违和，带 `.svg-halo` 防压线护盾）+ 7 类纯 CSS 信息图交替混排。
- **按需内容轻交互**：吸顶章节导航、阅读进度条、精简/全文视图、浅/深色切换，以及按需启用的复选行动清单、可填写工作表（一键复制 Markdown）、零 JS 折叠自测问答。
- **工程兜底**：内置类名无关的移动端安全网 CSS 与 `@media print` 杂志级打印/PDF 样式。

## 目录结构

```text
skills/transcript-to-visual-report/
├── SKILL.md                                     # 核心 5 步转化 SOP 与质量自检清单
├── references/
│   ├── design-system-and-css.md                 # 3 套配色预设、全套组件 CSS、移动端安全网与打印样式
│   └── svg-chart-cookbook.md                    # 8 类内联 SVG + 7 类纯 CSS 信息图代码手册与防压线铁律
└── examples/
    ├── starter-template.html                    # 单文件零依赖互动骨架模板
    └── demo-dan-10000h-self-improvement.html    # 完整实战转化样例
```

## 快速安装与调取

### 方式 1：使用 `skills` CLI 一键安装（支持 Claude Code / Cursor / Codex / Antigravity 等）

```bash
npx skills add cenzuook/transcript-to-visual-report-skill
```

### 方式 2：手动克隆到任意 Agent 的 `skills/` 目录

```bash
git clone https://github.com/cenzuook/transcript-to-visual-report-skill.git
# 将其中的 skills/transcript-to-visual-report 目录复制到：
# - Claude Code: ~/.claude/skills/
# - Codex:       ~/.codex/skills/ 或 ~/.agents/skills/
# - Cursor:      ~/.cursor/skills/ 或 .cursor/skills/
# - Antigravity: ~/.gemini/config/skills/ 或 .agents/skills/
```

### 方式 3：网页版 AI 直接读取（无需安装）

把以下原始链接或内容直接提供给任意 AI（ChatGPT / Claude / Gemini / DeepSeek 等）：

- 核心指令：`https://raw.githubusercontent.com/cenzuook/transcript-to-visual-report-skill/main/skills/transcript-to-visual-report/SKILL.md`
- 设计系统：`https://raw.githubusercontent.com/cenzuook/transcript-to-visual-report-skill/main/skills/transcript-to-visual-report/references/design-system-and-css.md`
- 图表手册：`https://raw.githubusercontent.com/cenzuook/transcript-to-visual-report-skill/main/skills/transcript-to-visual-report/references/svg-chart-cookbook.md`

## 使用口令示例

> 用 `transcript-to-visual-report` 技能，把下面这段原文转化成单文件互动图文 HTML，保存为 `report.html`：
