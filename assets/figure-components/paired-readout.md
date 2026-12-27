# Paired estimates of pump power · 泵功率成对估计

[Editable SVG · 可编辑矢量图](paired-readout.svg)

![The center row follows a log entry from receipt to a pair of power estimates. Dotted guides connect each step to its detail. 中轴展示日志处理，虚线指向对应模块的细节。](paired-readout.svg)

## What the difference means · 这个差值说明什么

A pump monitor estimates power from the recent pressure trace and a bypass state recorded in a shift log. To see how much the model relies on this entry, evaluate the same model twice at one cutoff. Keep the pressure trace, time, record identity, preprocessing and weights fixed. Replace only the state value with a reserved blank on the second pass.

监测系统根据近期压力曲线和交接班日志中的旁路状态估计泵功率。为了检查模型对这条记录的依赖程度，在同一截止时刻调用同一模型两次。压力曲线、时间、记录标识、预处理和权重均保持一致，第二次只把状态值换成预留的空白符。

For the illustrated entry, A = f(x, on), B = f(x, blank) and ΔP = A − B, in kW. A positive difference means that supplying the state raised the estimate for this particular input. Estimating the physical effect of switching the bypass would require a separate study.

图中 A 为携带“开启”状态的估计，B 为置空后的估计。两者之差以千瓦表示。差值为正，说明在这一输入下提供状态后模型上调了功率估计。要确定实际切换旁路对功率的影响，还需独立研究。

## Reading the drawing · 读图

| Module / 模块 | Contract / 操作边界 |
|---|---|
| (a) Receipt check / 到达时间检查 | Compare receipt time with the cutoff. A message arriving exactly at the cutoff is timely. A late entry skips this comparison. / 按接收时间判断，恰好到达截止时刻也算及时。迟到的日志不参与本次比较。 |
| (b) Field decoding / 字段解码 | Extract the bypass state from the timely entry. Both on and off are known values. An unknown state skips the comparison. / 从按时收到的日志提取旁路状态。开启和关闭都是已知值，未知状态不进入成对比较。 |
| (c) Paired readout / 成对读出 | Pass the decoded value and the reserved blank through the same regressor with the same context. Keep the field present in both passes. / 两次读出共享回归器和上下文。字段始终存在，仅将已解码值换成空白符。 |

A skipped pair has no ΔP. A computed zero means that both estimates are equal. If the model cannot accept a reserved blank, choose a supported comparison and name the substituted input explicitly.

未形成配对时差值无定义。计算得到零则表示两次估计相等。若模型没有定义空白输入，应选择它支持的对照，并在图中明确替代输入是什么。

## Adapting the layout · 复用方法

1. Keep the actual data path in the center. Label a box with its operation and the outgoing arrow with the value it carries. A phrase such as *Field decoding* belongs on the box. A state such as *on* belongs on the arrow.  
   将实际数据流放在中轴。框名写操作，箭头标输出。例如框中写“字段解码”，箭头写“开启”。
2. Use lettered panels above and below the path for details. A dotted guide points to an expanded view of the same operation. Use a solid arrow only for an actual dependency. Draw both exclusion routes so the reader can tell when each check is possible.  
   用字母把上下展开图与中轴模块对应起来。虚线联系同一操作的局部详图，带箭头的实线表示真正的依赖关系。分别画出两条排除路径，明确何时才能作出各项判断。
3. Fork the shared input once. Mark the changed input on both arms and state the order of subtraction. If both arms receive the same value in a deterministic model, their difference must vanish.  
   共享输入从一个节点分出。两支均标出对照值，写明相减顺序。对于确定性模型，两支输入完全相同时差值应为零。
4. After renaming a module, check the center label, detail heading, connector, caption and term list together. At final print width, verify that the line types and status labels remain distinct in grayscale.  
   模块更名后同步检查中轴、展开标题、连接线、图注与术语表。缩到刊宽并转为灰度后，线型和状态标记仍应能分辨。

## Editable source · 源文件

The illustration is an original teaching example. The curve, message and event positions are schematic. The SVG contains editable text and paths. Its native width is 180 mm. For a single column, extract one panel and reset the labels at the intended print size.

本图为独立构造的教学示意。曲线、日志与事件位置均为示例。SVG 中的文字和路径可分别编辑，原宽 180 毫米。排成单栏时宜抽取单个模块，按实际刊宽重新调整标注。

| SVG group | Content / 内容 |
|---|---|
| central-flow | Inputs, operations and output / 输入、操作与输出 |
| arrival-detail | Two receipt times on a common clock / 同一时轴的两种到达情况 |
| decoding-detail | Field, value and category / 字段、取值与类别 |
| paired-detail | Shared history and two estimates / 共享历史与两次估计 |
| excluded-inputs | Late receipt and unknown state / 迟到与未知状态 |
| detail-guides, line-key | Detail links and line styles / 展开关系与线型图例 |

## English terminology

| Term | Role | Use when | Check |
|---|---|---|---|
| Receipt check | Operation | Receipt time controls access | Define the cutoff and equality rule |
| Field eligibility | Condition | Several observable checks determine whether a field can be used | Separate checks before and after decoding |
| Field decoding | Operation | A log phrase yields a discrete state | Show which words supply the state |
| Semantic decoding | Operation | Language must be mapped to a defined meaning | Use a specific output name when only one field is decoded |
| Known state | Category | The state is resolved | An off state is a known state |
| Unknown state | Category | The message does not specify a usable state | Keep an unknown state separate from a failed computation |
| Reserved blank | Control input | The model accepts a distinct blank value | Keep the field and its metadata in place |
| Shared sensor history | Input | Both passes receive identical observations | Verify the same time window and preprocessing |
| Paired readout | Operation | The same predictor is applied twice with one input changed | Keep the weights and inference mode fixed |
| Estimated power difference | Output | The first estimate is compared with the blank control | Specify the subtraction order and power unit |
| Excluded pair | Status | Either eligibility check fails | Leave the difference undefined |
| Detail guide | Drawing | A detail repeats a central operation at higher resolution | Use the same panel letter at both ends |
| Data flow | Drawing | A value passes between operations | Label the edge with the actual value or variable |

## 中文术语

| 名称 | 类别 | 适用条件 | 核对 |
|---|---|---|---|
| 到达时间检查 | 操作 | 按到达时间判断可用性 | 注明截止时刻以及等号是否成立 |
| 字段准入条件 | 条件 | 多项可观察条件共同决定字段是否可用 | 区分解码前和解码后的条件 |
| 字段解码 | 操作 | 将日志语句解码为离散状态 | 画出决定状态的词 |
| 语义解码 | 操作 | 需从语言提取有定义的含义 | 只解码一个字段时优先指明字段 |
| 已知状态 | 类别 | 状态可确定 | 关闭也是已知状态 |
| 未知状态 | 类别 | 消息没有给出可用状态 | 未知状态与计算失败分别记录 |
| 预留空白符 | 对照输入 | 模型支持独立的置空值 | 保留字段及其元数据 |
| 共享传感器历史 | 输入 | 两次调用输入同一组观测 | 核对时间窗与预处理 |
| 成对读出 | 操作 | 同一预测器调用两次且只改变一项输入 | 固定权重和推断模式 |
| 功率估计差 | 输出 | 将首次估计与置空对照比较 | 写明相减顺序和功率单位 |
| 未纳入比较的配对 | 状态 | 任一准入条件不满足 | 差值记为无定义 |
| 局部展开引线 | 绘图 | 单独展开中轴的同一操作 | 两端标注同一分图字母 |
| 数据流 | 绘图 | 操作间确有数值传递 | 在连线上标出实际值或变量 |
