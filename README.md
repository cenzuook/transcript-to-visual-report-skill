# transcript-to-visual-report · V2.0

把口述转写、访谈、读书笔记和规划整理成一份可离线阅读、打印和回查原文的 HTML 报告。先按阅读目的决定保留什么、如何重组，再判断图表是否能让内容更容易理解。

## 快速安装

在有 Node.js 和 Git 的环境中运行以下命令，按提示选择 Agent 和安装范围。

```bash
npx skills add cenzuook/transcript-to-visual-report-skill --skill transcript-to-visual-report
```

只安装到当前项目的 Codex、Claude Code 和 Cursor，可用下面的命令。按需保留对应的 Agent 名称。需要跨项目使用时将 `--project` 改为 `--global`。

```bash
npx skills add cenzuook/transcript-to-visual-report-skill --skill transcript-to-visual-report --project --agent codex claude-code cursor
```

也可[下载 ZIP](https://github.com/cenzuook/transcript-to-visual-report-skill/archive/refs/heads/main.zip)，解压后把 [skills/transcript-to-visual-report](skills/transcript-to-visual-report) 整个文件夹复制到目标工具的技能目录。保留 `SKILL.md`、`references/`、`examples/` 和 `scripts/` 的相对位置。已有旧版时请先备份个人修改。

安装后，在支持 Agent Skills 的工具中打开项目，用技能名调取。可在 [SKILL.md](skills/transcript-to-visual-report/SKILL.md) 的文件头查看版本。

## 选择编辑模式

| 模式 | 适用材料 | 编辑重点 |
| --- | --- | --- |
| 档案 | 年度复盘、个人日记、重要谈话 | 保留语气、时间线、矛盾和思考过程 |
| 编辑简报 | 访谈、播客、会议 | 跨段整理主题，前置可靠结论，标明分歧和条件 |
| 知识整理 | 书籍、课程、研究资料 | 梳理概念、关系、案例和适用边界 |
| 决策行动 | 年度规划、项目决策 | 分清约束、备选、已决事项和待解问题 |

**试一试**

> 用 transcript-to-visual-report 的档案模式整理附件中的年度复盘，保留第一人称和仍在犹豫的部分。让关键段落可以回查原文，输出一份可离线打开的 report.html。

## 报告与示例

- 正文和图表都可以关联多段出处，区分直接引语、转述、归纳、计算和额外建议。详见[溯源和交互约定](skills/transcript-to-visual-report/references/provenance-and-interaction.md)。
- [视觉映射表](skills/transcript-to-visual-report/references/visual-mapping.md)帮助选择图示。文字足够清楚时可以不放图。样式和交互脚本内联，支持浅深色、窄屏与打印。
- [档案示例](skills/transcript-to-visual-report/examples/demo-archive.html)保留未决问题。[会议模板](skills/transcript-to-visual-report/examples/starter-template.html)展示带条件的行动清单。[知识整理示例](skills/transcript-to-visual-report/examples/demo-dan-10000h-self-improvement.html)展示图解与练习。下载后在浏览器中打开 HTML 即可体验。

报告可能包含完整原文。分享前请检查正文、原稿、隐藏内容和导出内容。工作表会尝试保存在当前浏览器，建议将重要填写内容导出留存。

## 检查报告

如需自动检查，可在仓库根目录使用 Python 3 运行随附脚本，无需第三方 Python 包。

```bash
python skills/transcript-to-visual-report/scripts/check_report.py report.html
```

脚本检查页面结构、页内链接、出处和标记的引语等。内容保真度、移动端排版和交互还需按[验收清单](skills/transcript-to-visual-report/references/acceptance.md)复核。

[MIT 许可证](LICENSE)
