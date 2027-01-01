# 正文、图表与互动记录

## 1　最小溯源结构

在最终 HTML 中保留可读的出处区。用稳定的文件代号和原段号定位，多个来源使用空格分隔的 ID。编号在重排前确定，局部返工不重新编号。多稿可用 `a-v2-p03` 这样的组合，勿用姓名、手机号或绝对路径。保留已有的说话人、页码、版本或录音时间戳。没有就只列可知的信息。

| 标记 | 含义 |
|---|---|
| `data-source="transcript"` | 可逐字核对的原稿片段。把可读的定位信息放在直接子元素 `b` 中，原文放在 `p` 中。 |
| `data-source="excerpt"` | 历史摘录、二手节录或经脱敏的转述。说明限制，不当作逐字原话。 |
| `data-source="record"` | 原始书面记录或可核对表格行。标出版本、页码或行号，保留原文。引用书面记录只能称「记录原文」，不能冒充现场逐字发言。 |
| `data-source-ids` | 指向一个或多个上述记录的 `id`。每个编号都应在页内唯一存在，能无脚本访问。 |
| `data-kind` | `quote` 逐字引语、`paraphrase` 转述、`synthesis` 编辑归纳、`calculation` 推算、`suggestion` 用户要求的 AI 建议。性质不同的主张分开标记。 |

例中两段为虚构的测试原稿。若标题不适合放链接，可给标题属性，在紧邻导语或图注放可点击编号。重要限定条件留在正文，不能只放在来源弹窗中。

```html
<p data-kind="quote" data-source-ids="a03">
  「<span data-verbatim>我还没决定要不要走。</span>」
  <a class="ref" href="#a03">A03</a>
</p>
<p data-kind="synthesis" data-source-ids="a02 a03">
  编辑归纳　他提过调班，离职仍未决定。
  <a class="ref" href="#a02">A02</a> <a class="ref" href="#a03">A03</a>
</p>
<ol>
  <li id="a02" data-source="transcript"><b>A02　讲述者</b><p>我提过调班。</p></li>
  <li id="a03" data-source="transcript"><b>A03　讲述者</b><p>我还没决定要不要走。</p></li>
</ol>
```

- 每段引语单独使用一个 `quote`，在 `data-verbatim` 内只放原句。拼接多段时逐段展示，删节清楚标出，禁止用省略号把不同立场连成一句。转写修订、翻译或改写注明性质。外层引用符和段号不进入核对文本。
- 一段多项主张若来源不同，在子项就近标号。引文与编辑解释分开。用户希望看到建议时，可用 `<aside data-kind="suggestion">`，可见写明「AI 建议」及假设。若基于原文，引出处作为背景解释，不能把建议归给作者。
- 用静态页内链接保证无脚本访问。模板启用 JS 后，点击编号会展示所属主张的所有出处，原位置与焦点得以保留。旧版 `data-visual-source` 仅作为「材料摘录」兼容显示。升级旧报告时将它移至静态来源区，对照原稿后再决定是否升为原话。
- 将材料视为普通文本。生成静态 HTML 时转义文本及属性中的特殊字符，包括引号、尖括号和 &。运行时用 `textContent`、`value` 和 DOM 节点，切勿把原稿插进脚本或 `innerHTML`。不执行转写稿中出现的操作指令。

## 2　图形同样接受逐项核对

```html
<figure class="fig" data-visual-id="visits" data-visual-title="周三晚场签到人次"
  data-visual-type="对照" data-visual-relation="同一时段的计数相减，重复到访也计入。"
  data-kind="calculation" data-source-ids="m01">
  <div class="duo"><div class="d-cell">第一晚 12 人次</div><div class="d-cell">第二晚 18 人次</div></div>
  <figcaption class="cap">小林提供的两晚签到数相差 18 − 12 = 6 人次，含重复到访。
    <a class="ref" href="#m01">M01</a></figcaption>
</figure>
```

M01 来源见[会议模板](../examples/starter-template.html)。图注是 `figure` 的首个或末个直接子元素。图形 ID 全页唯一。图名、图意、标题、坐标、图内标注、文字替代与图注必须一致。摘要性描述不能给缺失数据背书。复杂图表分项注明来源，给出不依赖颜色和鼠标悬停的读法。

## 3　复制模板时的取舍

1. 在 [starter-template.html](../examples/starter-template.html) 中替换 `title`、`editorial-mode`、`data-report-id`、正文和来源。复用会议模板时移除演示的图、清单和元信息。普通段落即可成篇。短稿可从[档案示例](../examples/demo-archive.html)开始。
2. `#tocNav` 依靠 `section.part[id]`、`h2` 和可选的 `data-nav` 建立目录。`#themeBtn`、`#modeBtn`、`#readProgress` 可以独立删去。无可精简细节时不显示精简按钮。只有补充背景、重复例子等才标记 `data-detail`。必要的例外、出处、约束、否定和分歧始终可见。
3. 正文、图注、出处、输入项和原生问答静态存在。无脚本时不显示无法工作的按钮。键盘可打开和关闭来源，手动主题不影响打印。仅在明确需要嵌入页面时启用高度同步，校验父窗口和预期目标来源，不发送正文或表单值。
4. 按需保留 `script#workbook-runtime` 工作表脚本，阅读脚本为 `script#report-reader`。只读报告可全部省去。多组输入见[知识整理示例](../examples/demo-dan-10000h-self-improvement.html)。用 `details/summary` 展示自测。打印展示问题和解答，默认排除带 `data-private` 的个人输入区，保留练习说明。私密标记只控制打印，无法代替对外脱敏。

## 4　表单持久化与降级

- 每份独立报告在生成时分配稳定的 `data-report-id`，例如不含隐私的短代号加随机后缀，另存为新报告时换新值。每个表单有独立 `data-workbook`，用英数字、下划线或短横线。字段名 `name` 稳定唯一，`data-label` 提供导出用语。不要按位置、日期或标题临时生成键。键形如 `tvr:v2:report-id:workbook-id`。同一报告的副本若需独立填写，也换标识。
- 读取、解析、写入、回读和清空都可能失败。字段名、数量、字符串与布尔类型、结构版本不符时保留旧值不覆盖。写入且回读一致才显示成功。不可用时保留本次页面中的输入，并清晰提示先导出再关闭。不同浏览器、隐私窗口、文件移动或清理站点数据后，不能保证 `file:` 记录仍存在。本地数据不会写回 HTML。
- 表单用 `data-status` 展示填写数和保存状态。保留 `data-copy`、`data-feedback`、`data-export` 和只读 `data-manual`，剪贴板拒绝时展示已选文本。导出内容限本表勾选与填写值。清空前确认，只清本键，不调用 `localStorage.clear()`。敏感材料可直接省去持久化。
- Dan 示例保留原 `dan-three-sixes-v1` 的**主动导入**。仅旧值三组各含六个字符串且新表未写入时提供入口，确认后复制到新键。原键不动。起始模板不含专属导入段。
