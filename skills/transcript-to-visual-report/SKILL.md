---
name: transcript-to-visual-report
description: >-
  Transform raw voice transcripts, rambling notes, annual reviews, interviews,
  meeting minutes, podcast breakdowns, lesson recaps, or longform prose into a
  single-file, zero-dependency, editorial interactive HTML visual report with
  custom inline SVG charts, pure-CSS infographic cards, light/dark theme
  support, mobile safety-net CSS, print/PDF styling, and grounded quote
  provenance. Use whenever the user provides raw text or spoken transcripts and
  asks to turn them into a visual webpage, interactive HTML summary,
  infographic brief, or WeType-style voice-recorder recap page.
---

# 口述/长文 → 杂志风互动图文简报（Single-File Visual Report）

将杂乱的语音转写稿、年终复盘、访谈实录、播客干货、会议纪要、读书笔记或课后复习单，重构为一份**单文件、零外链、双主题自适应、移动端与打印皆友好、带按需轻交互与原话溯源**的编辑部级图文简报 HTML。

> **核心理念**：绝不是把文字硬塞进固定模板，而是先做**编辑室级信息重构**（按篇幅与文体匹配骨架 + 主题聚类 + 零幻觉溯源），再按每一段内容的逻辑关系**精准匹配最恰当的内联 SVG 图表、纯 CSS 信息图或轻交互模块**。

---

## 适用边界（先判断，不硬套）

- **最适合**：个人语音复盘、长视频/播客拆解、非虚构书摘、课后知识复习单、深度会议/访谈纪要、专项决策调研（原始素材松散，但内含对比、评分、进度、因果、路线或清单）。
- **不适合强拆**：纯文学/散文/靠叙事悬念取胜的故事长文（宜保持沉浸排版）、高频增删改查的实时业务台账（宜用数据库 Web App）。

---

## 工作流（5 步标准化管线）

### 第 1 步：素材诊断、篇幅定档与风格选型

通读原文，先做 4 项决策（不要边读边写 HTML）：

1. **篇幅定档（避免小文大做或长文拥挤）**：
   - **短篇（< 1,500 字）**：`1–2` 个 Part、`2–3` 个视觉模块；可省略吸顶目录，保持轻盈。
   - **中篇（1,500–6,000 字）**：`3–6` 个 Part、`5–9` 个视觉模块；启用吸顶目录 + 主题切换 + 原话抽屉。
   - **长篇（> 6,000 字）**：`5–7` 个 Part、`7–11` 个视觉模块；必开吸顶目录 + 「精简/全文」切换 + 折叠长案例。
2. **视角与语气**：
   - 个人复盘/日记：默认保留第一人称「我」（更有温度），或按用户要求改为客观第三人称。
   - 教程/访谈/播客/会议：第三人称提炼观点与案例，落地动作可用第二人称「你」或祈使句。
3. **Hero 首屏变体（3 选 1，严禁无数字硬凑打分）**：
   - **A. 评分 / 蜕变数字型**（`.score-hero`）：原文含明确评分、关键指标或前后反差（如 `6/10`、`5h → 7–8h`）。
   - **B. 核心结论胶囊型**（`.hero-takeaways`）：原文无单一主指标，用 3 条高密度结论卡前置（适合访谈、会议纪要、读书笔记）。
   - **C. 纯编辑部导语型**：仅 `kicker` + `h1` + `.verdict` + 元信息胶囊（适合人文历史复习单、深度思辨）。
4. **视觉配色预设（按文体 3 选 1，详看 [references/design-system-and-css.md](./references/design-system-and-css.md)）**：
   - **编辑部靛蓝**（默认：复盘 / 方法论 / 会议 / 技术）
   - **暖纸书卷**（读书笔记 / 历史人文 / 课后复习 / 深度访谈）
   - **墨绿研究**（商业分析 / 财务复盘 / 行业调研）

### 第 2 步：倒金字塔重构与主题聚类

打破口述线性、跳跃、重复的顺序，重新搭骨架：

1. **首屏前置核心锚点**：从**全文（尤其是结尾！）**捞出最概括全局的结论、总分、架构或核心反差，放到 Hero；若有一张能概括全篇的「总览主图」（如多维条形图、三段式系统架构图），直接放在 Hero 底部，让读者 5 秒看懂全貌。
2. **跨段主题聚类**：把分散在不同段落的同类话题合并成均衡的 `PART 01`–`PART 0N`，每个 Part 下放 `2–5` 张 `.module` 卡片。每张卡片只讲 1 个清晰子主题，`h3` 必须带信息量（用「主题：核心结论」格式，而非空泛的「关于 XX」）。
3. **卡片节奏变体**：
   - 最紧迫痛点 / 最高优先级红线 → `.module.callout`（左 4px 警示红边）。
   - 深刻反身洞见 / 核心法则 → `.insight`（灰底 + 左 3px 主色边）。
   - 余韵收尾句 / 客观注释 → `<p class="sub">`。

### 第 3 步：编辑室去水与「零幻觉」数据溯源

1. **压缩冗余，保留灵魂**：删除口头禅（「我觉得」「然后」「其实」）与车轱辘话；保留最打动人的**原话金句**并加中文直角引号 `「…」`；绝不替作者强行拔高、说教或杜撰原文没有的建议。
2. **克制 3 色语义高亮**：`<b class="wr">`（警示/痛点/亏损）、`<b class="gd">`（正向/改善/达标）、`<b class="ac">`（洞察/亮点/新方向）、`<b>`（中性关键数字/名词）。每段最多 1–2 处染色，禁止满屏彩色。
3. **强制原话溯源与诚实披露（防幻觉铁律）**：
   - **每个 `<figure>` 必须携带 5 个溯源属性**：
     ```html
     <figure class="fig"
       data-visual-id="唯一英文短id"
       data-visual-title="图表标题"
       data-visual-type="图表类型"
       data-visual-relation="一句话概括此图表达的逻辑或数据关系"
       data-visual-source="摘自原文的真实原话片段">
     ```
   - **严禁捏造精度**：原文只说「大概」「9 万多」「没说单位」「夏天低谷入冬回稳」或属于概念示意图时，**必须在 `<figcaption class="cap">` 诚实注明**（如：`原话未注明单位` / `按原话概数绘制，非精确比例` / `概念示意曲线，非实测数据`）。

### 第 4 步：信息结构 → 视觉组件精准映射

逐模块识别内在逻辑，按表精准匹配，**内联 SVG 与纯 CSS 信息图交替穿插**，避免连续重复同一种图表（代码模板与坐标防重叠法则见 [references/svg-chart-cookbook.md](./references/svg-chart-cookbook.md)）：

| 原文中的信息关系 | 推荐视觉组件 | 渲染方式 |
|---|---|---|
| 全局逻辑层级 / 系统框架 | 2–3 段式流程/架构框图 | 内联 SVG |
| 多维度评分 / 排序对比（含基准线） | 降序横向条形图 + 虚线基准线 | 内联 SVG |
| 恒定前提 vs 变动刻度（目标/历史/现状） | 上下对照 + 水平刻度点轴 | 内联 SVG |
| 理想时间 vs 实际时间区间 | 时间轴 + 半透明警示带 + 理想锚点 | 内联 SVG |
| 地理位移 / 行程路线 | 虚线贝塞尔路线 + 箭头 + 起终点 | 内联 SVG |
| 随时间变化的趋势 / 波动 / 下限抬升 | 平滑贝塞尔曲线 + 关键拐点标注 | 内联 SVG |
| 目标完成度 / 负债/预算进度 | 胶囊双段进度条 + 起止标注 | 内联 SVG |
| 投入产出 / 效率悬殊对比 | 对齐参考线的对比条形图 | 内联 SVG |
| 因果机制 / 止损模型（如水桶漏洞、多巴胺重置） | 极简双层/原理示意图 | 内联 SVG |
| 全年特定月份/周期打卡出勤 | 12 格周期条 `.mstrip`（12 列→6 列） | 纯 CSS Grid |
| 主观预期 vs 客观现实（反差对照） | 双行胶囊箭头条 `.e-rows` | 纯 CSS Flex |
| 约束前提下的二选一抉择 | 顶部前提条 + 红/绿双栏路径卡 `.paths` | 纯 CSS Grid |
| 并列双对象对照 / 2×2 四象限原则 | 双栏卡 `.duo` / 四象限卡 `.wins-grid` | 纯 CSS Grid |
| 主营 vs 新探索 / 常态 vs 保底双轨 | 实线现状卡 + 虚线强调卡 `.w-cards` | 纯 CSS Grid |
| 账目流水 / 置换对比 + 衍生规则 | 流水行 `.swap` + 主色底规则栏 `.s-rule` | 纯 CSS Flex |
| 3 个及以上对象的去向/状态流转 | 三栏状态卡 + 胶囊状态标 `.status-grid` | 纯 CSS Grid |
| 跨阶段路线图 / 未来规划 | 节点连线时间轴 `.plan`（窄屏自动转竖线） | 纯 CSS Grid |

**SVG 硬性规范**：
- 统一 `viewBox="0 0 480 H"`，**严禁硬编码十六进制颜色**，全部用 CSS 变量类着色以自动适配暗黑模式。
- **防重叠铁律**：任何文字标签距折线/柱条至少留 `12–14px` 安全距离；叠加在曲线或网格线附近的文字统一加 `.svg-halo`（背景色描边光晕）防止穿线难读。

### 第 5 步：单文件装配、按需轻交互与验收

结合 [references/design-system-and-css.md](./references/design-system-and-css.md) 与 [examples/starter-template.html](./examples/starter-template.html)（另有完整实战样例 [examples/demo-dan-10000h-self-improvement.html](./examples/demo-dan-10000h-self-improvement.html)）装配为单个 `.html` 文件：

1. **基础阅读交互（默认内置，纯原生 JS 零依赖）**：
   - 顶部阅读进度条 + 吸顶章节导航（短篇可省略）+ 手动浅/深色主题切换 + 「精简/全文」模式切换。
   - 自动读取 `figure[data-visual-source]` 挂载「原话」抽屉（用 `textContent` 安全渲染，禁止拼接 `innerHTML`）。
2. **内容驱动互动模块（按需启用，宁缺毋滥）**：
   - 原文含**行动清单 / 待办 / 课后任务** → 可勾选复选框清单（`localStorage` 记忆勾选进度）。
   - 原文含**纸笔练习 / 目标设定 / 复盘提问** → 可填写互动工作表（本地持久化 + 一键复制 Markdown 笔记）。
   - 原文含**自测问答 / 知识点考察** → 原生 `<details>/<summary>` 零 JS 折叠问答卡。
3. **工程兜底（必须保留）**：
   - 类名无关的 `<style id="mobile-safety-net">` 移动端防溢出安全网。
   - `@media print` 打印与导出 PDF 友好样式（隐藏吸顶栏与按钮，卡片防跨页撕裂）。
   - 如需嵌入第三方网站 iframe，可选附加 `postMessage` 高度同步脚本。

---

## 输出前必做质量自检（Checklist）

- [ ] **单文件零外链**：无外部 `<link>` / `<script src="http...">`，完全离线可用。
- [ ] **Hero 贴合内容**：未对无数字文本硬凑假分数；篇幅档位与模块密度匹配。
- [ ] **双主题无破损**：正文内所有 `<svg>` 零硬编码十六进制色，浅/深模式切换均清晰可读。
- [ ] **原话溯源与诚实标注**：每个 `<figure>` 均有 5 项 `data-visual-*` 属性，脚本用 `textContent` 渲染；概数/示意均在 `<figcaption>` 诚实披露。
- [ ] **SVG 坐标无重叠裁切**：左右不超 `480` 边界，文字不压线、不撞点（必要处加 `.svg-halo`）。
- [ ] **移动端与打印兜底完整**：包含 `mobile-safety-net` 与 `@media print`，无横向溢出。
- [ ] **运行无报错**：JS 语法无误；若环境有浏览器/无头 Chrome，建议截一张全页图肉眼核验 SVG 文字与曲线是否重叠。
