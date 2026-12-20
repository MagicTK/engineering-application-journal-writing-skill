# Multimodal learning in industrial applications · 工业多模态学习

[Multimodal terminology · 中英术语表](multimodal-terms.md) · [Topic playbooks · 工程专题](topic-playbooks.md) · [Missing measurements](diagnosis-with-missing-measurements.md) · [Incomplete reference labels](when-the-reference-is-missing.md)

A camera stops updating while a current sensor continues to report values. A different line has video and current but only a shift-level fault label. A third line has three independently annotated fault events. These situations change different parts of the learning problem. Start with the decision, then identify what is observed, what is labeled and what counts as an independent example.

同一条生产线上可能出现三种困难。画面不再更新时，变化的是可用输入。只有班次记录却要求定位异常时段时，训练标签比评价目标粗。每类故障仅有三次独立记录时，限制来自样本数。若三者同时存在，分别记录其作用，再选一个主问题设计对照。

## 1. Task map · 先判断缺的是什么

| Question | Research setting | 写作时应交代的事实 |
|---|---|---|
| What does each source measure? | Multimodal learning | 分别列出物理来源、采样单位、派生视图和输出。多个工况域、多台设备、多个传感通道与多模态分开计数。 |
| What can the training label resolve? | Weakly supervised multimodal learning | 哪些样本有标签，标签细到什么程度，如何复核错误。 |
| How many independent examples are available? | Few-shot multimodal learning | 每类支持例或正常参照的个数，支持集与查询集的隔离单位，以及目标域适配权限。 |
| Which inputs can be used? | Learning with missing modalities | 哪些模态可用，缺失发生在训练、部署或两者，是否有任何始终可见的输入。 |
| When is evidence unavailable? | Missing observations in multimodal time series | 明确时钟、预期采样、缺口位置、时间跨度、重叠与恢复。 |
| Does the input arrive but become unreliable? | Degraded or corrupted observations | 记录遮挡、噪声、饱和、冻结与更新延迟，单列完全中断。 |

Use the [glossary](multimodal-terms.md) to search by English term, Chinese wording, decision rule or related reading. The last column points to a source or a contrasting example. It does not claim the cited paper uses that exact expression or ran every suggested test. The English phrases are candidates for writing and search. Verify the particular meaning against the manuscript.

## 2. Supervision and sample budget · 弱监督与小样本

**Weak supervision.** Start with the prediction target. An event tag for an entire video can supervise video classification directly. Learning event boundaries from that same tag requires a different account of supervision. Record incomplete coverage, inexact granularity and inaccurate labels separately. Missing input, noisy input, absent annotation and incorrect annotation require distinct masks or records.

- 若只有部分像素画过标记，其他像素仍未知。若核验过整帧均为背景，才可以计作已知负例。
- 只给类别、缺少时段边界，与多标签向量中漏填若干类别有不同的评价分母。参看 [CLASP 的任务定义](https://ojs.aaai.org/index.php/AAAI/article/download/38374/42336#page=3)、[TCSVT 的两种不完整性](https://doi.org/10.1109/TCSVT.2025.3538909)和[弱监督分类](https://doi.org/10.1093/nsr/nwx106)。
- 仅有少量标注时，说明是否同时使用未标样本、自监督目标或外部标签。按实际学习过程选择术语。

**Few-shot settings.** In an N-way K-shot episode, give the support count per class, query sampling and relation between training and target classes. For anomaly detection, a small bank of normal references can define the budget even when no labeled fault is supplied. Specify which observations the support and query examples contain.

同一异常过程切出一百个重叠窗，独立事件数仍为一。若每类只有三个独立事件，先分事件，再生成支持集和查询集。少量正常参照、少量标注、少量配对和目标设备无标注应分别说明。[新类图像分类中的多模态知识迁移](https://doi.org/10.24963/ijcai.2025/693)与[少量正常参照的多模态异常检测](https://ojs.aaai.org/index.php/AAAI/article/download/37636/41598#page=5)提供不同的计数例子。

## 3. Missing observations and missing modalities · 数据缺失与模态缺失

Define a modality by the measurement or information it contributes. Give the sample and time interval over which it is expected. If one pressure transducer fails and others remain, count the lost sensor. If the only camera is unavailable for the entire decision window, record complete video loss for that window. A caption computed from the withheld video cannot serve as an independently observed stream. Track the parent input and the creation time of each derived view.

| Condition | 例子与建议表述 | What to hold fixed |
|---|---|---|
| Paired and unpaired training | 部分客户端只有图像，另一些只有文本。报告训练配对率。 | Same test inputs and independent training units |
| Training-time modality dropout | 训练时按样本随机停用一条输入。另列实测掉线情况。 | Same inference subsets and training budget |
| Fixed single-modality inference | 多路教师训练，部署端固定只读一路。说明有无目标域微调。 | Same adaptation data and deployment input |
| Variable modality subsets | 不同样本或相邻时段可用的模态组合不同。 | Same events across subsets |
| Within-modality loss | 部分帧、部分变量或特征元素被遮蔽。 | Same amount, observed support and target |
| No current observation | 当前没有新测量，系统可能仍有过去状态。 | Same history, expiry and abstention rule |

**Missingness mechanism.** MCAR, MAR and MNAR describe assumptions about the relation between missingness and data values. Gap shape describes where measurements are absent. A continuous gap alone cannot establish MNAR. A simulated independent mask cannot identify a physical network failure. State which variables are conditioned on, and whether the mechanism is assumed, simulated or supported by records. See [Rubin](https://doi.org/10.1093/biomet/63.3.581).

[自然缺失与额外撤路](https://proceedings.mlr.press/v250/mordacq24a.html)、[联邦训练中的不配对](https://doi.org/10.1145/3770855.3817772)与[固定单路学生](https://doi.org/10.1109/TAFFC.2026.3734805)可以放在同一相关工作段中讨论，但需要点明各自改变的是何种输入条件。

## 4. Gaps in multimodal time series · 时序多模态缺失

For a decision at time t, distinguish the scheduled reading, successful acquisition, availability by the deadline, measurement quality and label availability. Use the native clock of each sensor. If only whole seconds are recorded, the order of measurements within a second may be unknown.

| 需核实的情形 | 推荐表达 | 最小可检验对照 |
|---|---|---|
| 测量按不同固定周期产生 | multi-rate sampling | 按原生速率处理，与统一网格比较。空网格位置未必需要填值。 |
| 两路都有数据但时间不同 | asynchronous measurements | 保持观测量不变，只改变时间偏移。 |
| 已收到旧值，当前时刻还没更新 | stale observations | 比较直接重复前值和保留原时标的更新。 |
| 单路丢失离散帧 | missing frames | 给出原始帧数、删帧数与时间分布，注明是否前向保持。 |
| 一段时间没有新视频 | a contiguous gap in the video stream | 固定时长、目标时刻及末帧可见性，只移动缺口。 |
| 两路同时中断或轮流中断 | overlapping or alternating gaps | 固定各路边际缺失量，改变交集时长。 |
| 新观测重新到达 | resumption of sensor updates | 从第一条新观测起报告错误恢复曲线，对照保留和重置缓存。 |

**A denominator check.** Consider a constructed ten-second example with two streams. Remove four seconds from each. The overlap can range from zero to four seconds. If both samples remain partly visible, the number of entirely missing streams in that window is zero. Separately, if m modalities are expected per example and at least one remains, the fraction of completely missing example–modality slots cannot exceed (m−1)/m.

把受影响样本数、缺失整路数、未到的计划采样点数和中断秒数分别除以各自的分母。连续运行实验先在整条记录上生成一次缺口，再取滑窗。若同一原始时刻在相邻窗口被独立遮挡，应把试验写成窗口压力测试。真实缺口没有参考值时，另从可核实的观测构造隐藏集，不能让填充值充当自身真值。

Compare [BRITS](https://proceedings.neurips.cc/paper_files/paper/2018/hash/734e6bfcd358e25ac1db0a4241b95651-Abstract.html) on masks and elapsed time, [CSDI](https://proceedings.neurips.cc/paper_files/paper/2021/hash/cfe8504bda37b575c70ee1a8276f3486-Abstract.html) on imputation targets, and [dynamic stream availability in tracking](https://openaccess.thecvf.com/content/ICCV2025/papers/Tan_What_You_Have_is_What_You_Track_Adaptive_and_Robust_ICCV_2025_paper.pdf#page=6). Check the right boundary of any bidirectional operation before claiming online use.

## 5. From wording to evidence · 论文写法与实验证据

1. **Abstract.** Identify which observation is lost and which decision becomes difficult. Name the operation that changes the decision. Close with the strongest verified comparison and the tested conditions.
2. **Motivation.** A constant value may be a stable measurement or a repeated old sample. Explain which timestamp, independent reading or intervention record would distinguish them. A model score alone cannot identify the physical cause.
3. **Problem formulation.** Define the unit of classification and the target of localization. A class label derived from a pixel mask and that mask share supervision. If the reference image is unavailable, declare whether the task permits prediction of an unseen region and how it is validated.
4. **Method.** State whether a model reconstructs measurements, predicts features, retrieves an example, distills outputs or adapts the decision rule. A category prompt constructed before training is distinct from an independent operating log. Explain how invalid inputs affect each branch, cache and loss.
5. **Experiments.** Evaluate matched events under intact inputs, each eligible single-source configuration, simple fusion and the proposed model. Include both a separately trained unimodal baseline and the available head of a joint model when feasible. Measure corrections and newly introduced errors. Keep true labels out of branch selection.
6. **Reporting.** Split runs and events before creating windows or retrieval stores. Record effective class and pixel denominators. Check masks alone, gap location, training budget and delayed information. Compare latency at the same input size, precision, hardware and batch size. A result on historical data supports the tested retrospective setting.

**写法示例。** 先讲现场为何难判，再说明对照如何隔离因素。下面是拟议试验的原创句式，只有实际完成后才能改写为结果。

> A camera interruption can leave the latest frame older than the electrical measurements used for diagnosis. To test whether the timing of the interruption matters, we would shift a gap of fixed duration within the same recording and evaluate the same target frame.

**图表复核。** 标注输入层的时间跨度、删除发生的位置、预测头可以看到哪些观测和哪些样本进入损失。类别与像素任务分开归一化。缺少区域标注不等于存在一张全背景图。只有两项监督都有效时才比较共享层梯度。检查负梯度夹角是否伴随验证性能下降，再决定是否加入冲突处理。

**有用的工程对照。** [TCSVT 炉况识别与定位](https://doi.org/10.1109/TCSVT.2024.3491865)区分输出与标注来源。[TASE 工业融合](https://doi.org/10.1109/TASE.2026.3658782)的表 XI 可对读融合头和可用单路头。[TII 谐波传动诊断](https://doi.org/10.1109/TII.2024.3396339)的表 V 与 VII 说明测试输入和训练样本配比要分开读。[IEEE Sensors Journal 的丢帧与保持实验](https://doi.org/10.1109/JSEN.2026.3744339)则适合核实旧值如何进入模型。

## 6. Reading and search · 组合检索与核验

Combine a task, an availability condition and a decision. Use a separate query for supervision or sample budget when it changes the study.

- 工业整路缺失　`("missing modalities" OR "missing modality") AND ("fault diagnosis" OR "anomaly detection")`
- 时序缺段　`("video stream" OR "multimodal time series") AND ("missing frames" OR "contiguous gaps" OR "sensor dropout")`
- 弱监督定位　`("weakly supervised" OR "video-level labels") AND ("audio-visual" OR "multimodal") AND localization`
- 小样本异常检测　`("few-shot" OR "normal reference samples") AND "multimodal anomaly detection"`

Return to the methods and tables. Record the independent unit, input subsets, condition at training and inference, denominator, metric, actual version and page. Count papers containing a phrase separately from total occurrences. Retain zero hits as a property of the sampled corpus. Keep private corpora, person-specific instructions and unpublished experiments outside the shared skill.
