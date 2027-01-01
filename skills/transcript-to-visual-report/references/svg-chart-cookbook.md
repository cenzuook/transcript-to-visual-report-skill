# 内联 SVG 图表与纯 CSS 信息图组件手册（Cookbook）

先查[信息关系映射表](visual-mapping.md)。以下为局部示范，数字与标签均为虚构演示数据，不能带进实际报告。原文若不支持图中关系，改写成文字。交付时按[溯源约定](provenance-and-interaction.md)包入有图注和可读出处的 figure，替换示例数据与 aria-label，重复使用时给 marker、渐变和裁剪路径分配全页唯一 ID。

所有报告正文 SVG 使用 **`viewBox="0 0 480 H"`**，并用 `design-system-and-css.md` 中定义的语义类着色（严禁写死颜色值），同时检查深浅两种模式。`.recipe` 在窄屏放大标注，换入长标签后重新核对。坐标是 viewBox 单位，缩成窄图时字体同步变小。标签过密就移到图外用 HTML 排版或换成表格，图注保留核心数值与单位。

> **SVG 坐标安全区与防压线 4 条规则**：
> 1. **左右安全边界**：图形与文字保持在 `x = 16..464` 内。若右侧数字跟在柱条后面，确保 `barEndX + 8 + textWidth <= 468`。
> 2. **标注离曲线留距**：标注文字的 `y` 坐标与曲线/圆点至少保持 **12–16 个坐标单位** 间距，绝不把长横字压在斜坡曲线正上方。
> 3. **靠近线/网必加光晕**：凡是靠近参考虚线、网格线或折线的 `<text>`，一律加上 `.svg-halo`（`paint-order: stroke fill; stroke: var(--surface); stroke-width: 4.5px`），避免线条穿字影响阅读。
> 4. **长标签放柱上方**：标签放不进左列时，不要硬挤在左侧标签列，直接放到对应柱条正上方（参考第 7 类对比图）。

---

## 第一部分：内联 SVG 矢量图表

### 1. 降序横向条形图（多维度评分 / 排序对比 + 虚线基准线）
- **坐标系**：左侧标签区 `x = 0..88`（`class="sLab end" x="88"`），图表区 `x = 96..440`（总宽 344 个坐标单位），数值标在柱右侧 `x = 96 + width + 8`。
- **高度计算**：每行占 38 个坐标单位，`H ≥ 32 + N × 38 + 32`，基准标签可加留白。
- **视觉心法**：按数值降序排列。示范假定原文给出了 10 分制、6 分基准和明确痛点。基准与评价没有出处时去掉基准线、评价词和警示色。

```html
<svg class="recipe" aria-label="多维度评分条形图" role="img" viewBox="0 0 480 216">
  <!-- 纵向网格线与基准线 -->
  <line class="gl" x1="96" x2="96" y1="32" y2="169"></line>
  <line class="gl" x1="268" x2="268" y1="32" y2="169"></line>
  <line class="gl" x1="440" x2="440" y1="32" y2="169"></line>
  <line class="gp" x1="302" x2="302" y1="32" y2="169"></line>
  <text class="sSub s105 mid svg-halo" x="302" y="23">基准线 6</text>

  <!-- 柱条（宽 = score / 10 * 344） -->
  <text class="sLab end" x="88" y="48">维度 A</text>
  <rect class="cA" fill-opacity="0.9" height="16" rx="4" width="275" x="96" y="36"></rect>
  <text class="sT fw" x="379" y="48">8</text>

  <text class="sLab end" x="88" y="86">维度 B</text>
  <rect class="cA" fill-opacity="0.65" height="16" rx="4" width="206" x="96" y="74"></rect>
  <text class="sT svg-halo" x="316" y="86">6</text>

  <text class="sLab end" x="88" y="124">维度 C</text>
  <rect class="cW" fill-opacity="0.85" height="16" rx="4" width="138" x="96" y="112"></rect>
  <text class="sT fw cW" x="242" y="124">4</text>

  <!-- X 轴 -->
  <line class="ax" x1="96" x2="440" y1="169" y2="169"></line>
  <text class="sSub mid" x="96" y="203">0</text>
  <text class="sSub mid" x="302" y="203">6</text>
  <text class="sSub mid" x="440" y="203">10</text>
</svg>
```

---

### 2. 前提对照与水平刻度点轴
- **视觉心法**：上方一行写明不变前提 + 细分隔线。下方画一条刻度轴，标明单位。下例假设目标达成有利、现状偏高不利。目标用绿色虚线空心圆（`class="stG" fill="none" stroke-dasharray="3 3"`），历史用蓝实心圆（`.cA`），明确不利的现状可用红实心圆（`.cW`）。

```html
<svg class="recipe" aria-label="同样路线的用时对照，单位为分钟" role="img" viewBox="0 0 480 176">
  <text class="sB" x="16" y="26">路线长度</text>
  <text class="sT" x="136" y="26">与前两次一致</text>
  <line class="gl" x1="16" x2="464" y1="42" y2="42"></line>
  <text class="sB" x="16" y="66">用时（分钟）</text>
  <line class="ax" x1="36" x2="452" y1="128" y2="128"></line>
  <circle class="stG" cx="90" cy="128" fill="none" r="6" stroke-dasharray="3 3" stroke-width="2"></circle>
  <text class="s11 mid cG fw" x="90" y="104">目标值</text>
  <text class="sSub mid" x="90" y="161">120</text>
  <circle class="cA" cx="240" cy="128" r="5"></circle>
  <text class="s11 mid sT" x="240" y="104">曾达值</text>
  <text class="sSub mid" x="240" y="161">125</text>
  <circle class="cW" cx="390" cy="128" r="6"></circle>
  <text class="s11 mid cW fw" x="390" y="104">当前维持</text>
  <text class="sSub mid" x="390" y="161">130</text>
</svg>
```

---

### 3. 时间轴区间对照（理想时间点 vs 实际发生区间）
- **视觉心法**：如原文评价实际时间偏晚，区间可用柔和红底圆角矩形（`.fWs` + `.stW` 描边）铺在时间轴上。理想点用绿竖线 + 绿圆点标注在上方，反差一目了然。

```html
<svg class="recipe" aria-label="时间区间对照" role="img" viewBox="0 0 480 142">
  <rect class="fWs" height="28" rx="6" width="100" x="240" y="74"></rect>
  <rect class="stW" fill="none" height="28" rx="6" stroke-opacity="0.55" width="100" x="240" y="74"></rect>
  <line class="ax" x1="40" x2="440" y1="88" y2="88"></line>
  <text class="sSub mid" x="40" y="128">22点</text>
  <text class="sSub mid" x="140" y="128">23点</text>
  <text class="sSub mid" x="240" y="128">0点</text>
  <text class="sSub mid" x="340" y="128">1点</text>
  <text class="sSub mid" x="440" y="128">2点</text>
  <line class="stG" stroke-width="2" x1="140" x2="140" y1="54" y2="88"></line>
  <circle class="cG" cx="140" cy="88" r="5"></circle>
  <text class="s11 mid cG fw" x="140" y="42">理想 ≈23:00</text>
  <text class="s11 mid cW fw svg-halo" x="292" y="62">实际常在 0—1 点</text>
</svg>
```

---

### 4. 行程 / 演进路线示意（起点 → 终点）
- **视觉心法**：虚线三次贝塞尔路径 `.lnA` + `<marker>` 箭头。起点实心圆 `.cA`，终点白心描边圆 `.fSurf .stA`，中部上方写总里程或耗时。必须配 `<figcaption>` 注明「路线示意，不按实际比例」。

```html
<svg class="recipe" aria-label="路线示意" role="img" viewBox="0 0 480 122">
  <defs>
    <marker id="arrRoute" markerHeight="7" markerWidth="7" orient="auto-start-reverse" refX="8" refY="5" viewBox="0 0 10 10">
      <path class="cA" d="M0 0L10 5L0 10z"></path>
    </marker>
  </defs>
  <path class="lnA" d="M 46 76 C 130 28, 220 88, 300 54 C 352 32, 404 30, 436 46" marker-end="url(#arrRoute)"></path>
  <circle class="cA" cx="46" cy="76" r="5.5"></circle>
  <text class="sLab mid" x="46" y="107">起点</text>
  <circle class="fSurf stA" cx="440" cy="46" r="5.5" stroke-width="2.5"></circle>
  <text class="sLab mid" x="440" y="78">终点</text>
  <text class="sT mid cA fw" x="250" y="26">约 70—80 公里</text>
</svg>
```

---

### 5. 有依据的阶段趋势示意（时间轴与拐点）
- **视觉心法**：只在材料明确描述完整的变化轨迹且读者需要看整体形态时才用示意曲线。两句情绪自述用原话，不补过渡轨迹。实测点用真实时间间距的折线，缺失处断开。下例假设已知先平稳、逐渐走低、触底后持续回升的过程（不画假纵轴数字，左上角注明「示意」），在低谷标红点 `.cW` + 虚引线，在回稳/高峰标绿点 `.cG`。

```html
<svg class="recipe" aria-label="趋势波动示意" role="img" viewBox="0 0 480 198">
  <text class="sSub" x="36" y="26">趋势变化（示意）</text>
  <path class="lnS" d="M 36 74 C 90 72,130 78,175 100 C 205 116,225 128,258 130 C 295 132,322 100,355 86 C 395 70,430 62,454 58"></path>
  <circle class="cW" cx="258" cy="130" r="4.5"></circle>
  <line class="stW" stroke-dasharray="3 4" stroke-opacity=".6" stroke-width="1" x1="258" x2="258" y1="66" y2="121"></line>
  <text class="s11 mid cW fw svg-halo" x="258" y="53">低谷</text>
  <circle class="cG" cx="454" cy="58" r="4.5"></circle>
  <text class="s11 end cG fw" x="452" y="42">回稳</text>
  <line class="ax" x1="36" x2="456" y1="156" y2="156"></line>
  <text class="sSub" x="36" y="184">起初</text>
  <text class="sSub end" x="456" y="184">后来</text>
</svg>
```

---

### 6. 目标完成度 / 负债进度条（双段胶囊进度条）
- **视觉心法**：底轨用 `.fS2 .stB`（宽度 440 个坐标单位），已完成段用 `.cG` 覆盖并内置反白字 `.onGood`。顶部左右两端分别写起点现状和终极目标。

```html
<svg class="recipe" aria-label="目标进度" role="img" viewBox="0 0 480 110">
  <text class="sT" x="20" y="24">任务进度</text>
  <text class="sT end cA fw" x="460" y="24">目标 20 项</text>
  <rect class="fS2 stB" height="30" rx="8" width="440" x="20" y="34"></rect>
  <rect class="cG" height="30" rx="8" width="220" x="20" y="34"></rect>
  <text class="onGood s115 fw" x="34" y="54">完成 10 项 · 50%</text>
  <text class="sLab s115" x="252" y="54">剩余 10 项</text>
  <text class="sSub s105" x="20" y="94">10 ÷ 20 = 50%</text>
</svg>
```

---

### 7. 同口径产出对比（对齐参照线的粗柱条）
- **视觉心法**：文字放在柱条正上方（避免左侧标签过长被挤爆），只对齐同口径结果。示例为同一班组每次 8 小时的合格件数，批次数据不足以证明原因。

```html
<svg class="recipe" aria-label="同一班组每 8 小时的合格件数" role="img" viewBox="0 0 480 222">
  <line class="ax" x1="36" x2="36" y1="40" y2="192"></line>
  <line class="gl" stroke-dasharray="3 4" x1="351" x2="351" y1="46" y2="186"></line>
  <text class="sT s115" x="36" y="26">批次 A（8 小时）</text>
  <rect class="cA" fill-opacity=".85" height="18" rx="4" width="315" x="36" y="42"></rect>
  <text class="s115 fw cA" x="359" y="55">105 件</text>
  <text class="sT s115" x="36" y="86">批次 B（8 小时）</text>
  <rect class="cA" fill-opacity=".32" height="18" rx="4" width="195" x="36" y="107"></rect>
  <text class="sT s115" x="239" y="120">65 件</text>
  <text class="sT s115" x="36" y="151">批次 C（8 小时）</text>
  <rect class="cA" fill-opacity=".85" height="18" rx="4" width="315" x="36" y="172"></rect>
  <text class="s115 fw cA" x="359" y="185">105 件</text>
</svg>
```

---

### 8. 三段式系统架构图（适合方法论 / 课程 / 流程总览 Hero 主图）
- **坐标系**：3 张等宽卡片 `width="136"`，横向坐标 `x = 16 / 172 / 328`，间距 20 个坐标单位，中间放向右箭头 `marker-end`。收尾阶段可用 `.fGs .stG` 突出有依据的结果。并列主题去掉箭头并用同色。

```html
<svg class="recipe" aria-label="三段式系统架构" role="img" viewBox="0 0 480 230">
  <defs>
    <marker id="arrSys" markerHeight="6" markerWidth="6" orient="auto" refX="7" refY="5" viewBox="0 0 10 10">
      <path class="cA" d="M0 0L10 5L0 10z"></path>
    </marker>
  </defs>
  <rect class="fS2 stA" height="154" rx="10" stroke-width="1.5" width="136" x="16" y="18"></rect>
  <text class="s105 cA fw" x="24" y="49">阶段一</text>
  <text class="sB" x="24" y="83">梳理资料</text>
  <text class="sSub" x="24" y="117">· 核对清单</text>
  <text class="sSub" x="24" y="151">· 分配段号</text>
  <line class="stA" marker-end="url(#arrSys)" stroke-width="1.8" x1="154" x2="167" y1="95" y2="95"></line>
  <rect class="fS2 stA" height="154" rx="10" stroke-width="1.5" width="136" x="172" y="18"></rect>
  <text class="s105 cA fw" x="184" y="49">阶段二</text>
  <text class="sB" x="184" y="83">核对内容</text>
  <text class="sSub" x="184" y="117">· 检查归属</text>
  <text class="sSub" x="184" y="151">· 核对原话</text>
  <line class="stA" marker-end="url(#arrSys)" stroke-width="1.8" x1="310" x2="323" y1="95" y2="95"></line>
  <rect class="fGs stG" height="154" rx="10" stroke-width="1.5" width="136" x="328" y="18"></rect>
  <text class="s105 cG fw" x="338" y="49">阶段三</text>
  <text class="sB" x="338" y="83">整理成稿</text>
  <text class="sSub" x="338" y="117">· 安排章节</text>
  <text class="sSub" x="338" y="151">· 补上出处</text>
  <text class="sSub mid" x="240" y="208">示例流程可按材料特点调整</text>
</svg>
```

---

## 第二部分：纯 CSS 信息图组件

将下列 CSS 加入 `<style>`，即可按需拼装，比硬画 SVG 更易换行、更适配窄屏：

```css
/* 1. 12 个月/周期打卡格子条 (.mstrip) */
.mstrip { display: grid; grid-template-columns: repeat(12, 1fr); gap: 4px; margin: 14px 0 4px; }
.mstrip span { font-size: 11px; text-align: center; padding: 7px 0; border: 1px solid var(--border); border-radius: 7px; color: var(--text-2); }
.mstrip span.on { background: var(--accent-soft); border-color: var(--accent); color: var(--accent); font-weight: 700; }
@media (max-width: 560px) { .mstrip { grid-template-columns: repeat(6, 1fr); } }

/* 2. 预期与实际的对照行 (.e-rows) */
.e-rows { display: flex; flex-direction: column; gap: 8px; margin: 12px 0 2px; }
.e-row { display: flex; align-items: center; gap: 10px; border: 1px solid var(--border); border-radius: 10px; padding: 9px 12px; font-size: 13.5px; background: var(--surface-2); }
.e-tag { font-size: 11px; font-weight: 700; padding: 2px 9px; border-radius: 999px; white-space: normal; }
.t-warn { background: var(--warn-soft); color: var(--warn); }
.t-good { background: var(--good-soft); color: var(--good); }
.e-arrow { color: var(--text-2); }

/* 3. 有前提的备选路径，默认中性 (.paths) */
.paths { margin: 14px 0 4px; }
.p-top { background: var(--surface-2); border: 1px solid var(--border); border-radius: 10px; padding: 10px 16px; text-align: center; font-size: 13.5px; }
.p-top span { color: var(--text-2); font-size: 12.5px; }
.p-split { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 12px; }
.p-card { border-radius: 10px; padding: 12px 14px; font-size: 13px; line-height: 1.65; }
.p-t { font-weight: 700; font-size: 13.5px; margin-bottom: 4px; }
.p-bad { background: var(--warn-soft); } .p-bad .p-t { color: var(--warn); }
.p-good { background: var(--good-soft); } .p-good .p-t { color: var(--good); }

/* 4. 业务/项目双轨状态卡 (.w-cards，新探索项用 .new 虚线边框) */
.w-cards { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 14px 0 2px; }
.w-card { border: 1px solid var(--border); border-radius: 10px; padding: 13px 15px; }
.w-card.new { border-style: dashed; border-color: var(--accent); }
.w-head { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; font-weight: 700; font-size: 14px; margin-bottom: 6px; }
.badge { font-size: 10.5px; padding: 1px 8px; border-radius: 999px; white-space: normal; }
.b-q { background: var(--warn-soft); color: var(--warn); }
.b-new { background: var(--accent-soft); color: var(--accent); }
.w-card p { font-size: 12.8px; color: var(--text-2); margin: 3px 0; line-height: 1.65; }

/* 5. 流水账对比 + 说明栏 (.swap) */
.swap { margin: 14px 0 4px; display: flex; flex-direction: column; gap: 8px; }
.s-row { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; border: 1px solid var(--border); border-radius: 10px; padding: 10px 14px; background: var(--surface-2); }
.s-name { font-weight: 700; font-size: 13.5px; min-width: 88px; }
.s-flow { font-size: 12.8px; color: var(--text-2); flex: 1; min-width: 170px; }
.s-rule { background: var(--accent-soft); border: 1px solid var(--accent); border-radius: 10px; padding: 10px 14px; font-size: 13px; }

/* 6. 双栏对照 (.duo) 与多对象状态流转三栏 (.status-grid) */
.duo { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin: 12px 0 2px; }
.d-cell { border: 1px solid var(--border); border-radius: 10px; padding: 14px 16px; background: var(--surface-2); }
.d-cell h4 { font-size: 13.5px; margin-bottom: 6px; }
.d-cell p { font-size: 12.8px; color: var(--text-2); margin: 4px 0; line-height: 1.65; }

.status-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin: 14px 0 4px; }
.status-card { border: 1px solid var(--border); border-radius: 10px; padding: 12px 14px; background: var(--surface-2); }
.status-head { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; margin-bottom: 6px; }
.status-head b { font-size: 14px; }
.status-head > span:not(.chip) { font-size: 12px; color: var(--text-2); }
.status-card p { font-size: 12.8px; color: var(--text-2); margin: 0; line-height: 1.65; }

/* 7. 跨阶段路线时间轴 (.plan，窄屏自动转左侧竖线) */
.plan { list-style: none; margin: 16px 0 4px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.plan li { position: relative; padding-top: 18px; border-top: 2px solid var(--border-2); }
.plan li::before { content: ""; position: absolute; top: -6px; left: 0; width: 10px; height: 10px; border-radius: 50%; background: var(--accent); }

.plan b { display: block; font-size: 13.5px; margin-bottom: 4px; }
.plan span { font-size: 12.5px; color: var(--text-2); line-height: 1.6; display: block; }
@media (max-width: 600px) {
  .plan { grid-template-columns: 1fr; gap: 0; }
  .plan li { padding: 2px 0 14px 20px; border-top: none; border-left: 2px solid var(--border-2); }
  .plan li::before { top: 6px; left: -6px; }
}

/* 并列四项的两列排版，不默认推断四象限 */
.wins-grid { display: grid; grid-template-columns: repeat(2, minmax(0,1fr)); gap: 12px; }
.win-card { padding: 14px 16px; border-radius: 10px; border: 1px solid var(--border); background: var(--surface-2); }
.win-card p { color: var(--text-2); margin: 4px 0 0; }

.mstrip .unknown { border-style: dashed; }
.p-card { border: 1px solid var(--border); }
@media (max-width: 660px) {
  .duo, .p-split, .w-cards, .wins-grid, .status-grid { grid-template-columns: minmax(0,1fr); }
  .e-row { flex-wrap: wrap; }
}
```

周期格请在每格内写出月份和实际状态，不能只靠着色。未知状态可用 `.unknown` 和「未记录」。路径卡默认等权，原文有明确约束或评价时再选 `.p-good` 与 `.p-bad`。移动端仍放入[安全网样式](design-system-and-css.md)。
