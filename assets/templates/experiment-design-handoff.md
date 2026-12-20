# Handing off an experiment design / 实验设计交接

Start from a manuscript's existing result tables. Preserve the author's methods and metrics where the comparison is still valid. Choose conditions from the study question. The following rows and headings are examples to adapt.

优先恢复原稿现有的比较框架。方法和指标仍适用时沿用原名。按研究问题选择比较条件。以下表头、行名均为可替换的示例。

## Comparison / 比较范围

| Field / 字段 | Record / 应填内容 |
|---|---|
| Claim / 主张 | One change in a decision that the comparison could establish / 具体改变的诊断决定 |
| Independent unit / 独立单位 | Run, batch, product or site, plus the split boundary / 运行、批次、产品或站点及划分边界 |
| Information / 可用信息 | What is observable during fitting and at each decision / 拟合时和诊断时分别能看到什么 |
| Intervention / 干预 | What changes, what remains fixed and when the change occurs / 改变项、固定项及改变时点 |
| Evidence / 已有依据 | Matched predictions or a traceable published result on the identical protocol / 同一协议下可追溯的结果 |
| Location / 位置 | Manuscript revision, table label, row and column, figure label and file / 稿件版本、表格标签、行列、图号和文件 |

## Example response table / 结果表格示例

State both the condition and the population in the caption. In this illustration the denominator for a missing fraction is scheduled samples of the affected instrument. Acquisition rates come from the sampling schedule. A slow instrument is not missing a value at a time when it was never scheduled.

表注写清条件和总体。示例中缺失率按受影响仪表的计划采样数计算。原本未安排慢速仪表采样的时刻不计为缺失。横线表示等待同条件实测。不可行的比较单列原因。

| Method / 方法 | Metric / 指标 | Complete / 完整 | Scattered / 分散丢测 | One interval / 连续中断 | Group / 成组中断 |
|---|---|---:|---:|---:|---:|
| Existing plant rule / 现场规则 | Normal false alarms / 正常误报率 | — | — | — | — |
| Matched alternative / 可比方法 | Normal false alarms / 正常误报率 | — | — | — | — |
| Proposed method / 本文方法 | Normal false alarms / 正常误报率 | — | — | — | — |

Expand each loss pattern by the study's approved fractions. Repeat the rows for the missed-fault rate and the diagnostic metric appropriate to the task. If labels are scarce, put the fraction of **independent units** with labels in the header. For few-shot classification, specify labeled units per class. For changed conditions, name each source and target direction and any target observations used.

按原方案的比例展开每种缺失形态。另列故障漏报率和适用的诊断指标。标签受限时，表头写有标注的独立对象比例。少样本分类写每类有标签对象数。变工况写来源和目标方向，以及用到的目标资料。

## Controls and figure positions / 对照与图位

| Question / 问题 | Paired change / 配对改变 | Fixed inputs / 固定项 | Figure or table / 预留位置 |
|---|---|---|---|
| Which operation contributes? / 哪一步有效 | Remove or replace one operation / 关闭或替换单一运算 | Fit and test allocation / 拟合与测试分配 | Component table / 消融表 |
| Where does the decision fail? / 在何处失效 | Vary one design parameter / 改变一项参数 | Input and tuning set / 输入与选参集 | Horizontal axis for the parameter, vertical axis for the outcome / 参数横轴与结果纵轴 |
| Does it apply in production? / 现场是否适用 | Use the relevant plant endpoint / 选现场实际目标 | Same product or decision time / 同一产品或决策时点 | Case table and one representative trace / 案例主表与代表性过程轨迹 |

Reserve empty axes until measurements exist. Save planned tables separately from returned results. Distinguish an observed zero, an unavailable comparison and an outcome still awaiting measurement.

取得实测前只画空坐标轴。设计与回传结果分开保存。区分实测为零、当前条件不可行和待测三种情况。
