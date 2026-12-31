# 内联 SVG 图表与纯 CSS 信息图组件手册（Cookbook）

所有 SVG 图表统一使用 **`viewBox="0 0 480 H"`**，并用 `design-system-and-css.md` 中定义的语义类着色（严禁写死颜色值），确保浅色/深色模式自动适配、手机/电脑高清缩放。

> **SVG 坐标安全区与防压线 4 条铁律**：
> 1. **左右安全边界**：图形与文字保持在 `x = 16..464` 内；若右侧数字跟在柱条后面，确保 `barEndX + 8 + textWidth <= 468`。
> 2. **标注离曲线留距**：标注文字的 `y` 坐标与曲线/圆点至少保持 **`12–16px`** 间距，绝不把长横字压在斜坡曲线正上方。
> 3. **靠近线/网必加光晕**：凡是靠近参考虚线、网格线或折线的 `<text>`，一律加上 `.svg-halo`（`paint-order: stroke fill; stroke: var(--surface); stroke-width: 4.5px`），避免线条穿字影响阅读。
> 4. **长标签放柱上方**：标签超过 6 个汉字时，不要硬挤在左侧标签列，直接放到对应柱条正上方（参考第 7 类效率对比图）。

---

## 第一部分：7 类内联 SVG 矢量图表

### 1. 降序横向条形图（多维度评分 / 排序对比 + 虚线基准线）
- **坐标系**：左侧标签区 `x = 0..88`（`class="sLab end" x="88"`），图表区 `x = 96..440`（总宽 `344px`），数值标在柱右侧 `x = 96 + width + 8`。
- **高度计算**：每行占 `28px`，`H = 16 + N * 28 + 26`。
- **视觉心法**：按数值降序排列；高分用深透明度 `.cA`，中分递减 `fill-opacity`，痛点/最低分用 `.cW` 砖红突出；加一条 `.gp` 虚线标出及格线/均值线。

```html
<svg aria-label="多维度评分条形图" role="img" viewBox="0 0 480 170">
  <!-- 纵向网格线与基准线 -->
  <line class="gl" x1="96" x2="96" y1="16" y2="144"></line>
  <line class="gl" x1="268" x2="268" y1="16" y2="144"></line>
  <line class="gl" x1="440" x2="440" y1="16" y2="144"></line>
  <line class="gp" x1="302" x2="302" y1="16" y2="144"></line>
  <text class="sSub s105 mid" x="302" y="11">基准线 6</text>

  <!-- 柱条（宽 = score / 10 * 344） -->
  <text class="sLab end" x="88" y="32">维度 A</text>
  <rect class="cA" fill-opacity="0.9" height="16" rx="4" width="275" x="96" y="20"></rect>
  <text class="sT fw" x="379" y="32">8</text>

  <text class="sLab end" x="88" y="60">维度 B</text>
  <rect class="cA" fill-opacity="0.65" height="16" rx="4" width="206" x="96" y="48"></rect>
  <text class="sT" x="310" y="60">6</text>

  <text class="sLab end" x="88" y="88">维度 C（痛点）</text>
  <rect class="cW" fill-opacity="0.85" height="16" rx="4" width="138" x="96" y="76"></rect>
  <text class="sT fw cW" x="242" y="88">4</text>

  <!-- X 轴 -->
  <line class="ax" x1="96" x2="440" y1="144" y2="144"></line>
  <text class="sSub mid" x="96" y="160">0</text>
  <text class="sSub mid" x="302" y="160">6</text>
  <text class="sSub mid" x="440" y="160">10</text>
</svg>
```

---

### 2. 前提对照 + 水平刻度点轴（恒定前提下的数值偏移：如体重/KPI）
- **视觉心法**：上方一行写明不变前提 + 细分隔线；下方画一条刻度轴，目标用绿色虚线空心圆（`class="stG" fill="none" stroke-dasharray="3 3"`），历史用蓝实心圆（`.cA`），现状警报用红实心圆（`.cW`）。

```html
<svg aria-label="前提与数值变化对照" role="img" viewBox="0 0 480 150">
  <text class="sB" x="16" y="26">前提指标</text>
  <text class="sT" x="86" y="26">与近两年基本一致</text>
  <line class="gl" x1="16" x2="464" y1="42" y2="42"></line>
  <text class="sB" x="16" y="66">实际结果</text>
  <line class="ax" x1="36" x2="452" y1="118" y2="118"></line>
  <circle class="stG" cx="90" cy="118" fill="none" r="6" stroke-dasharray="3 3" stroke-width="2"></circle>
  <text class="s11 mid cG fw" x="90" y="94">目标值</text>
  <text class="sSub mid" x="90" y="138">120</text>
  <circle class="cA" cx="240" cy="118" r="5"></circle>
  <text class="s11 mid sT" x="240" y="94">曾达值</text>
  <text class="sSub mid" x="240" y="138">125</text>
  <circle class="cW" cx="390" cy="118" r="6"></circle>
  <text class="s11 mid cW fw" x="390" y="94">当前维持</text>
  <text class="sSub mid" x="390" y="138">130</text>
</svg>
```

---

### 3. 时间轴区间对照（理想时间点 vs 实际发生区间）
- **视觉心法**：实际区间用柔和红底圆角矩形（`.fWs` + `.stW` 描边）铺在时间轴上；理想点用绿竖线 + 绿圆点标注在上方，反差一目了然。

```html
<svg aria-label="时间区间对照" role="img" viewBox="0 0 480 142">
  <rect class="fWs" height="28" rx="6" width="105" x="240" y="74"></rect>
  <rect class="stW" fill="none" height="28" rx="6" stroke-opacity="0.55" width="105" x="240" y="74"></rect>
  <line class="ax" x1="30" x2="450" y1="88" y2="88"></line>
  <text class="sSub mid" x="30" y="112">22点</text>
  <text class="sSub mid" x="135" y="112">23点</text>
  <text class="sSub mid" x="240" y="112">0点</text>
  <text class="sSub mid" x="345" y="112">1点</text>
  <text class="sSub mid" x="450" y="112">2点</text>
  <line class="stG" stroke-width="2" x1="135" x2="135" y1="54" y2="88"></line>
  <circle class="cG" cx="135" cy="88" r="5"></circle>
  <text class="s11 mid cG fw" x="135" y="42">理想 ≈23:00</text>
  <text class="s11 mid cW fw" x="292" y="62">实际常在 0—1 点</text>
</svg>
```

---

### 4. 行程 / 演进路线示意（起点 → 终点）
- **视觉心法**：虚线三次贝塞尔路径 `.lnA` + `<marker>` 箭头；起点实心圆 `.cA`，终点白心描边圆 `.fSurf .stA`，中部上方写总里程或耗时。必须配 `<figcaption>` 注明「路线示意，不按实际比例」。

```html
<svg aria-label="路线示意" role="img" viewBox="0 0 480 110">
  <defs>
    <marker id="arrRoute" markerHeight="7" markerWidth="7" orient="auto-start-reverse" refX="8" refY="5" viewBox="0 0 10 10">
      <path class="cA" d="M0 0L10 5L0 10z"></path>
    </marker>
  </defs>
  <path class="lnA" d="M 46 76 C 130 28, 220 88, 300 54 C 352 32, 404 30, 436 46" marker-end="url(#arrRoute)"></path>
  <circle class="cA" cx="46" cy="76" r="5.5"></circle>
  <text class="sLab mid" x="46" y="98">起点</text>
  <circle class="fSurf stA" cx="440" cy="46" r="5.5" stroke-width="2.5"></circle>
  <text class="sLab mid" x="440" y="70">终点</text>
  <text class="sT mid cA fw" x="250" y="26">约 70—80 公里</text>
</svg>
```

---

### 5. 定性趋势 / 情绪波动曲线（时间轴 + 拐点标注）
- **视觉心法**：实线平滑贝塞尔曲线 `.lnS` 表达起伏（不画假纵轴数字，左上角注明「示意」），在低谷标红点 `.cW` + 虚引线，在回稳/高峰标绿点 `.cG`。

```html
<svg aria-label="趋势波动示意" role="img" viewBox="0 0 480 188">
  <text class="sSub" x="36" y="20">趋势变化（示意）</text>
  <path class="lnS" d="M 36 74 C 90 72,130 78,175 100 C 205 116,225 128,258 130 C 295 132,322 100,355 86 C 395 70,430 62,454 58"></path>
  <circle class="cW" cx="258" cy="130" r="4.5"></circle>
  <line class="stW" stroke-dasharray="3 4" stroke-opacity=".6" stroke-width="1" x1="258" x2="258" y1="66" y2="121"></line>
  <text class="s11 mid cW fw" x="258" y="58">低谷节点说明</text>
  <circle class="cG" cx="454" cy="58" r="4.5"></circle>
  <text class="s11 end cG fw" x="452" y="42">回稳节点说明</text>
  <line class="ax" x1="36" x2="456" y1="156" y2="156"></line>
  <!-- 按实际月份/阶段等分放置 X 轴刻度 -->
</svg>
```

---

### 6. 目标完成度 / 负债进度条（双段胶囊进度条）
- **视觉心法**：底轨用 `.fS2 .stB`（宽 `440px`），已完成段用 `.cG` 覆盖并内置反白字 `.onGood`；顶部左右两端分别写起点现状和终极目标。

```html
<svg aria-label="目标进度" role="img" viewBox="0 0 480 110">
  <text class="sT" x="20" y="22">初始总额：9 万多</text>
  <text class="sT end cA fw" x="460" y="22">目标：全部完成</text>
  <rect class="fS2 stB" height="30" rx="8" width="440" x="20" y="34"></rect>
  <rect class="cG" height="30" rx="8" width="220" x="20" y="34"></rect>
  <text class="onGood s115 fw" x="34" y="54">已完成约 50%</text>
  <text class="sLab s115" x="252" y="54">剩余约 50%</text>
  <text class="sSub s105" x="20" y="94">按原话概数绘制，非精确比例。</text>
</svg>
```

---

### 7. 效率 / 投入产出悬殊对比图（对齐参照线的粗柱条）
- **视觉心法**：文字放在柱条正上方（避免左侧标签过长被挤爆），画一条纵向虚线对齐等值结果，用红柱 `.cW`（高耗时低回报）对比蓝柱 `.cA`（低耗时高回报）。

```html
<svg aria-label="效率对比" role="img" viewBox="0 0 480 158">
  <line class="ax" x1="36" x2="36" y1="24" y2="150"></line>
  <line class="gl" stroke-dasharray="3 4" x1="351" x2="351" y1="30" y2="144"></line>
  <text class="sT s115" x="36" y="18">方案 A（耗时 8—10 小时）</text>
  <rect class="cW" fill-opacity=".85" height="18" rx="4" width="315" x="36" y="26"></rect>
  <text class="s115 fw cW" x="359" y="39">≈100 多元</text>
  <text class="sT s115" x="36" y="70">方案 B（1 单位）</text>
  <rect class="cA" fill-opacity=".32" height="18" rx="4" width="195" x="36" y="78"></rect>
  <text class="sT s115" x="239" y="91">60 多元</text>
  <text class="sT s115" x="36" y="122">方案 B（2 单位）</text>
  <rect class="cA" fill-opacity=".85" height="18" rx="4" width="315" x="36" y="130"></rect>
  <text class="s115 fw cA" x="359" y="143">≈100 多元</text>
</svg>
```

---

### 8. 三段式系统架构图（适合方法论 / 课程 / 流程总览 Hero 主图）
- **坐标系**：3 张等宽卡片 `width="136"`，横向坐标 `x = 12 / 172 / 332`，间距 `24px`，中间放向右箭头 `marker-end`。收尾阶段可用 `.fGs .stG` 绿色突出最终落地闭环。

```html
<svg aria-label="三段式系统架构" role="img" viewBox="0 0 480 156">
  <defs>
    <marker id="arrSys" markerHeight="6" markerWidth="6" orient="auto" refX="7" refY="5" viewBox="0 0 10 10">
      <path class="cA" d="M0 0L10 5L0 10z"></path>
    </marker>
  </defs>
  <rect class="fS2 stA" height="110" rx="10" stroke-width="1.5" width="136" x="12" y="18"></rect>
  <text class="s105 cA fw" x="24" y="38">PART 01 · 底层</text>
  <text class="sB" x="24" y="60">模块一标题</text>
  <text class="sSub" x="24" y="82">· 关键动作 1</text>
  <text class="sSub" x="24" y="100">· 关键动作 2</text>
  <line class="stA" marker-end="url(#arrSys)" stroke-width="1.8" x1="150" x2="168" y1="73" y2="73"></line>
  <rect class="fS2 stA" height="110" rx="10" stroke-width="1.5" width="136" x="172" y="18"></rect>
  <text class="s105 cA fw" x="184" y="38">PART 02 · 中层</text>
  <text class="sB" x="184" y="60">模块二标题</text>
  <text class="sSub" x="184" y="82">· 关键动作 1</text>
  <text class="sSub" x="184" y="100">· 关键动作 2</text>
  <line class="stA" marker-end="url(#arrSys)" stroke-width="1.8" x1="310" x2="328" y1="73" y2="73"></line>
  <rect class="fGs stG" height="110" rx="10" stroke-width="1.5" width="136" x="332" y="18"></rect>
  <text class="s105 cG fw" x="344" y="38">PART 03 · 闭环</text>
  <text class="sB" x="344" y="60">模块三标题</text>
  <text class="sSub" x="344" y="82">· 关键动作 1</text>
  <text class="sSub" x="344" y="100">· 关键动作 2</text>
  <text class="sSub mid" x="240" y="148">一句话概括三层之间的因果递进关系</text>
</svg>
```

---

## 第二部分：7 类纯 CSS 信息图组件

将下列 CSS 加入 `<style>`，即可按需拼装，比硬画 SVG 更易换行、更适配窄屏：

```css
/* 1. 12 个月/周期打卡格子条 (.mstrip) */
.mstrip { display: grid; grid-template-columns: repeat(12, 1fr); gap: 4px; margin: 14px 0 4px; }
.mstrip span { font-size: 11px; text-align: center; padding: 7px 0; border: 1px solid var(--border); border-radius: 7px; color: var(--text-2); }
.mstrip span.on { background: var(--accent-soft); border-color: var(--accent); color: var(--accent); font-weight: 700; }
@media (max-width: 560px) { .mstrip { grid-template-columns: repeat(6, 1fr); } }

/* 2. 主观担心 vs 客观实际对照行 (.e-rows) */
.e-rows { display: flex; flex-direction: column; gap: 8px; margin: 12px 0 2px; }
.e-row { display: flex; align-items: center; gap: 10px; border: 1px solid var(--border); border-radius: 10px; padding: 9px 12px; font-size: 13.5px; background: var(--surface-2); }
.e-tag { font-size: 11px; font-weight: 700; padding: 2px 9px; border-radius: 999px; white-space: nowrap; }
.t-warn { background: var(--warn-soft); color: var(--warn); }
.t-good { background: var(--good-soft); color: var(--good); }
.e-arrow { color: var(--text-2); }

/* 3. 约束前提 + 红/绿二选一路径 (.paths) */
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
.badge { font-size: 10.5px; padding: 1px 8px; border-radius: 999px; white-space: nowrap; }
.b-q { background: var(--warn-soft); color: var(--warn); }
.b-new { background: var(--accent-soft); color: var(--accent); }
.w-card p { font-size: 12.8px; color: var(--text-2); margin: 3px 0; line-height: 1.65; }

/* 5. 流水账对比 + 衍生铁律框 (.swap) */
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
.plan li:last-child::before { background: var(--good); }
.plan b { display: block; font-size: 13.5px; margin-bottom: 4px; }
.plan span { font-size: 12.5px; color: var(--text-2); line-height: 1.6; display: block; }
@media (max-width: 600px) {
  .plan { grid-template-columns: 1fr; gap: 0; }
  .plan li { padding: 2px 0 14px 20px; border-top: none; border-left: 2px solid var(--border-2); }
  .plan li::before { top: 6px; left: -6px; }
}
```
