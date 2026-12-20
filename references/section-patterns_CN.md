# 从工业问题写到有证据支持的结论

[English](section-patterns.md) · [动词、工程对象与使用条件](verb-object-choices_CN.md)

把上段末句、正在修改的内容和下段首句连起来读。找出贯穿其间的测量量、诊断任务或尚未区分的情形。如果读到下文时这个问题消失了，先补足论证，再考虑转折词。下列英文例句均为原创示意，使用前须核对实际工艺、算法和实验记录。

## 怎样理解统计

按研究主题选取的 88 篇英文工程论文覆盖故障诊断、过程监测和相关应用。分数表示在适合该项核查的论文中，至少命中一次相应线索的独立篇数。同一篇可命中多项。引言分析排除一篇以 Background 开篇的文章，保留 87 篇。后续章节分析排除一篇综述，也保留 87 篇。两组样本有区别。

章节标题、词语线索和推定段落边界分别核查。引言部分仅配对同页、同栏、推定同段且句序连续的句子。后续章节仅配对同页同一连续文本块中的相邻完整句。两种方法均不跨过被过滤的句子。公式、双栏和图注可能打断文本提取。命中可帮助定位值得细读的段落，频次不能证明期刊要求某种句式或某句话写得好。

## 摘要

88 篇工程论文的摘要共切出 727 句，中位数为 8 句。去掉 1 篇综述后，87 篇研究文章中有 63 篇在第三或第四句首次提出方案。起草时先看相邻两句做了什么，再决定是否需要连接词。下表每一行按独立篇数计。

| 相邻句作用 | 87 篇中命中篇数 | 校订时看什么 |
|---|---:|---|
| 任务或现有做法 → 困难 | 63 | 点明妨碍判断的具体歧义。 |
| 困难 → 本文方案 | 71 | 写清方法改变了哪一步。此处以 To address 起句的有 26 篇，其他句式同样可以承接。 |
| 方案 → 技术动作 | 84 | 明确所用测量量和处理方式。 |
| 技术动作 → 技术动作 | 79 | 看两步如何相互依赖，避免逐句照搬前一句的宾语。 |
| 技术动作 → 验证或发现 | 84 | 让结论与实际取得的证据相符。 |

56 篇仅用一句说明验证，其中 55 篇以这句话收束实质内容。作者偏好一句收束时，把验证任务和主要发现合为一句。对比方法清单、数据集简称和详细设置放在实验节。若尚未开展实验，工作稿只说明拟检验的比较，结果留空。多个操作共享对象时可以合并。

以不同采样速率下的观测为例。按计划没有采样与本应采样却缺测，在填充后可能取值相同。只有采样计划可知时，依据计划构造的标识才能区分两者。若再叠加标注有限，就要解释某种测量组合为何难以获得足够的已标注记录。两个约束都应具体改变方法或验证方式。

## 引言

### 第一段

写清要判断什么、现场能测到什么，以及为何需要区分这些情形。82 篇可确认完整首句的论文中，31 篇出现重要性措辞，39 篇有引文标记，3 篇以 *With* 加发展类措辞开头。72 篇有可用首段句对，其中 13 篇从对象或任务直接转入困难。只有当技术发展确实改变了可用测量或诊断方式时，才值得从发展过程讲起。

> In a cooling circuit, a fall in flow can arise from a valve restriction or a reduction in pump speed. Flow measurements alone may leave the cause uncertain.

### 文献评述和未解决的挑战

每段围绕一项诊断能力展开。说明代表性工作使用什么数据、能区分哪些情形、在何种条件下仍难以区分。选几项作用各异的工作充分讨论，避免逐篇报题名。没有独立相关工作章节时，在引言中展开这些比较。引用监测、软测量或预测研究时，准确保留原文的任务范围。

35/87 篇引言中，文献评述线索后紧接局限。第二个条件应在它改变第一个问题的地方引入。以少标签多速率诊断为例，先讲慢采样可能漏掉什么，再说明现有标签为什么不足以判断这些变化的性质。

> Interpolation places the two signals on a common time grid. A brief excursion between samples can still go unrecorded. With few confirmed faults, it can also be difficult to determine which excursions indicate a fault.

读完末句接着读下段。若难点是采样时刻，下段就应说明如何把时间关系用于判断。案例名称、对比方法清单和实验设置留到实验部分。

### 提出方法及贡献

37/87 篇引言出现提出方法后紧接操作的句对。严格规则下，只有 5/87 篇出现局限后直接提出方法的句对。需要解释原因时可以在两者之间展开。先写整体思路改变了哪一步，接着写它怎样影响可用特征，最后落到故障判断。

> Sampling times are retained when the measurements are aligned. The classifier can then distinguish a newly acquired value from one carried forward from an earlier sample.

72/87 篇引言出现贡献提示。在提示后可辨认出列项的 55 篇中，36 篇至少有一条首句采用被动提出结构，11 篇采用第一人称复数提出结构。根据技术含义选择主语。三项贡献需要衔接时，从测量量沿着关键运算写到诊断中的实际用途。每一项交代保留了什么或解决了什么，避免只报模块名。

## 研究动机与问题定义

仅有 4 篇可辨认出独立动机章节。另有 5 处合题标题，单独统计。可以用简短反例说明为什么需要某种表征。先讲物理情形，再引图。指出读者应该从图中看出何种差异，并把这一区别带入任务定义。

> Two pressure records can have the same final value. A sharp drop followed by recovery occurs in only one of them.

25 篇有独立问题定义的论文中，13 篇出现定义或记号线索，10 篇有以 *Given*、*Let*、*Consider* 或 *Suppose* 开头的句子。21 篇有可用句对，其中 4 篇由定义直接接到目标。交代样本单位、判断时刻、可用输入、训练标签和输出。涉及分组或采样约定时，先解释含义再用符号。

> Let X contain the measurements available by the inspection time. The task is to identify the fault affecting the inspected unit.

## 方法

### 总览与图

80 篇可辨认方法章首句的论文中，20 篇出现总览或架构词，14 篇提及图号。35 篇可定位框架小节的论文中，26 篇在节内引图，17 篇提到输入或输出。先说明数据怎样参与判断，再在需要图解的操作旁引图。首引、图号、图注、所属小节和编译后的落页应合在一起核查。若测量何时可用、权重如何分配等问题在主图上难以看清，可增加局部示意图。

> Each sensor supplies a sequence of measurements and their acquisition times. A separate encoder summarizes each sequence before the summaries are combined for diagnosis.

### 部件、公式与算法

44/87 篇出现组成之后紧接操作的句对。60/87 篇在公式释义后接着说明后续操作。逐个模块核对输入量、改变该量的运算和输出的下一处用途。区分物理工序和学习得到的分组，也要区分应当采样和实际取得测量值。

在编号公式后可找到完整 *where* 句的 83 篇中，67 篇使用了释义动词，60 篇说明了维度或运算。筛选条件本身已要求有 *where*。新符号在首次出现时解释，陈列公式的标点服从整句语法，分母可能为零时说明处理办法。

> The denominator counts the available measurements. If the count is zero, the channel is excluded from the average.

算法流程中用简短动词配合关键更新式或公式编号，区分训练与推理。方法末尾说明实际应用时需要的输入和给出的判断。基准设置、调参取值和随机种子归入实验方案。

## 实验与讨论

### 验证目标、基准与实际案例

85 篇可辨认实验章首句的论文中，45 篇出现评估或验证措辞。22/87 篇从验证目的转到案例或数据。交代各案例分别检验什么。基准案例说明人为构造的变化，实际案例说明测量或检验过程。现场采集条件与后来执行的降采样、掩蔽或标签限制应分别写清。

> The benchmark isolates the effect of sampling interval. The production records allow the same decision to be examined under the sampling schedules used on the line.

17/87 篇从采集来源接到数据组成或数量，19/87 篇从组成接到数据划分。分清原始记录、输入窗口和独立事件。说明按什么单位划分、排除了哪些样本、预处理参数由哪部分数据估计。先核对总数再解释结果。

### 对比与证据

先核对测试样本范围、可用标签量、输入条件与评价指标，说明平均方式和分母。需要比较时再引出对应表格。68/87 篇出现图表定位后紧接观察或比较的句对，32/87 篇在结果后接着解释。讨论罕见故障时要有对应类别的证据。

> The two classifiers achieved similar overall accuracy. Their recall differed most for the least frequent fault.

待做实验列出对比对象、条件、指标列与图轴。结果核实前留空，已经完成的证据与拟开展的工作分开写。

### 消融、敏感性、解释与效率

46 篇出现明确消融线索的论文中，30 篇写到移除或替换。下列为写作核查建议，本轮未对每一类实验分别估计出现频次。

- **消融。** 交代改变的操作、保留项和重新拟合方式。替换整条分支无法单独识别其中一个门控的作用。
- **敏感性。** 核对每个取值到底改变了什么。将变化归因于单一参数前，先看截断规则、输入长度和参数量。
- **解释。** 指明目标得分、参照输入和汇总方式。真实类别的得分和预测类别的得分可能不同。
- **效率。** 区分总参数、参与计算的参数、实际执行的运算和耗时。声称缩短推理时间需要可比的实测数据。

> The ablation replaces the learned weights with equal weights. Both variants use the same inputs and are fitted on the same training runs.

### 跨案例讨论

在可比条件下比较同一指标。若排序变化，点明对应条件。缺少直接对照时，解释要保留不确定性。末句点出最影响结论适用范围的未知条件，在展望中接续。

> The improvement was confined to records with short gaps. Longer interruptions remain untested.

## 结论与未来工作

62/87 篇结论中，方法线索后紧接操作，28/87 篇接到案例或结果。第一段简述判断任务、关键机制和证据最充分的发现，少复述逐项指标与消融。64/87 篇有未来工作措辞。19/87 篇从结果直接转到未来研究，9/87 篇从局限转到未来研究。可另起一段，把尚未验证的条件与下一步检验办法配对。

> The evaluation covered only fixed sampling intervals. Future work will examine how a change in sampling interval during a run affects fault identification.

## 用同题文章逐句复查

选取解决同一工业任务的论文。存在第二个约束时，再选相应方向的范文。记录章节、页码、前句的作用、本句的操作和后句的作用。根据原文含义核对术语，底层运算另查对应方法文献。独立成文后跨段再读一遍，已经衔接清楚的句子可保留。
