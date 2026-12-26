# Multimodal learning in industrial applications · 工业多模态学习

[Missing modalities and decision timing · 模态缺失与决策时序](missing-modalities.md) · [Multimodal terminology · 中英术语表](multimodal-terms.md) · [Topic playbooks · 工程专题](topic-playbooks.md) · [Missing measurements](diagnosis-with-missing-measurements.md) · [Incomplete reference labels](when-the-reference-is-missing.md)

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

## 7. Industrial decisions with incomplete inputs · 从工业决策区分研究问题

Choose the target before designing a mask. Detection asks whether an anomaly is present. Diagnosis can mean identifying an abnormal operating condition or a fault type. Localization asks where or when it occurred. State which labels support each output. A mask that removes observations does not create a new fault class.

| 现场问题 | 应交代的输入与目标 | 能定位困难的比较 |
|---|---|---|
| 某类传感器不再安装 | 训练时有成对记录，部署时长期只有一类观测。说明设备变化和新工况是否同时发生。 | 独立训练单路模型、联合训练后撤路、冻结剩余编码器重训分类层。若只改分类层已足够，先解释决策边界的变化。 |
| 两种观测相继中断 | 按同一物理时钟列出各自应采、实到、有效的记录。说明目标时刻能否读取恢复后的数据。 | 同一目标重放几种中断次序，固定每路损失量、目标标签和允许的历史，比较中断前、期间与恢复后。 |
| 记录已到，质量下降 | 暗光、遮挡、漂移和饱和仍可能有有效局部。明确失效标记来自设备还是模型。 | 完整、仅降质、仅缺失和两者并存使用相同样本。把已知故障标记与自行估计质量分开报告。 |
| 输入端缺图，评价端有标注 | 人工隐藏的图像可保留独立副本供评分。真实空档没有图像时，交代是否另有工况记录。 | 分开列出判别和定位的有效分母。空白背景掩码、没有标注和无法判定对应不同情况。 |
| 想加入文字说明 | 记录文字来源、生成时刻、接收时刻及所依赖的信号。静态说明属于先验，由现有信号生成的描述属于派生视图。 | 对照无文字、仅设备说明、时限内真实日志、同工况中打乱的日志。隐藏源信号时重新构造或撤去相应派生输入。 |

**写作示例。** 某一路测量停止更新后，另一种测量可能仍能区分部分工况。若完整输入下训练的判别器依赖两路的共同变化，直接撤去一路所得的误差就同时包含信息损失和判别器失配。为分清两者，可先固定剩余信号的编码器，比较原判别器与在同类输入上重新拟合的判别器，再用独立训练的单路模型检验表示本身的判别能力。该比较只定位可能的原因，不能将三组分数视为严格可加的因果效应。

**Writing example.** A missing stream removes some diagnostic information. It also changes the input to the classifier. To examine the second effect, keep the encoder fixed and fit a classifier on the retained stream using training data only. Compare both classifiers on the same test events. A separately trained single-stream model helps assess whether the retained representation still distinguishes the operating conditions.

Read the experimental conditions in [training with missing images](https://doi.org/10.1016/j.measurement.2025.118278), [single-stream deployment](https://doi.org/10.1109/TII.2024.3396339), [industrial multimodal classification](https://doi.org/10.1109/TASE.2026.3658782) and [industrial inspection](https://doi.org/10.1109/TMECH.2025.3607147). Check the input available at inference in each case before transferring the argument.

## 8. A shared clock and a decision deadline · 共同时间轴和判定时限

For each stream keep a list of **scheduled sample indices**, timestamps and receipt times when available. Several readings may carry the same timestamp. Compute missing sample fractions from indices. Use durations only if an interval convention or a documented outage supports them. If a stream has no scheduled sample in a window, the fraction is undefined. An event-driven stream can be silent without losing any scheduled event.

对两路中断区间的并集分别记为 $G_1$、$G_2$，并裁剪到同一观察窗 $W$。令 $d_m$ 为第 $m$ 路中断总时长，$c$ 为两路共同中断时长，$H$ 为窗长。四种互斥状态的时长为

| 状态 | 时长 |
|---|---|
| 两路均可用 | $H-d_1-d_2+c$ |
| 只有第一路可用 | $d_2-c$ |
| 只有第二路可用 | $d_1-c$ |
| 两路均不可用 | $c$ |

可行范围为 $\max(0,d_1+d_2-H)\leq c\leq\min(d_1,d_2)$。固定两路各自的中断时长后，交集每增加一个时间单位，两路同时可用的时长也增加一个单位。因此，直接比较同步与错开中断，只能说明整体时间安排的影响。若要考察次序，保持四类时长不变，再匹配最近有效观测距判定时刻的时间、最长共同空档和目标所在状态。若无法同时满足，报告哪些条件一起改变。

Separate the fraction of samples selected for masking from the fraction removed within those samples. If each step keeps at least one of $M$ scheduled modalities, the missing fraction over all modality–step pairs cannot exceed $1-1/M$. Check whether a published rate is a nominal setting, a rounded value or a measured fraction. A fraction over time steps has a different denominator.

**应避免的推断。** 在预提取特征上置零不等于相机中断。两段序列中相同的相对位置不保证对应同一物理时段。补值时可以读到缺口两端，在线判别只能使用截至判定时刻已经到达的信息。信号恢复后的回溯修正单独评价，不回填当时的在线分数。

Compare [missing dialogue modalities](https://doi.org/10.1109/TPAMI.2023.3234553), [tracking with missing observations](https://doi.org/10.1007/s11263-024-02311-4), [interrupted sensor channels](https://doi.org/10.1109/JSEN.2024.3388893) and [recovery after loss of satellite positioning](https://doi.org/10.1109/TIM.2023.3314802). These studies use different clocks and targets. The matched comparisons above are design recommendations.

## 9. From a method name to a test · 从技术名称回到可验证的操作

Use the two perspectives in [Wu et al., Fig. 2](https://openreview.net/pdf?id=tc7RFcx4hT#page=3). An approach may combine several mechanisms. Name the object changed by each mechanism before assigning a method family.

| 主要改动 | 需要交代的技术细节 | 足以改变结论的对照 |
|---|---|---|
| 补回观测 | 说明检索样本的来源，或生成器以什么为条件。扩散、对抗生成和自编码器都可能输出原始量或隐特征。 | 同样的可见信息下，与不补、简单估计和直接判别比较。分别评价恢复误差与诊断错误。 |
| 学习表征 | 说明哪些特征应靠近、哪些差异应保留。对比目标写清正负对来自什么时间、设备或事件。 | 比较全部对齐与只约束共同成分，检查由单路独立提供的判别信息是否被削弱。 |
| 改变网络内的信息交换 | 明确查询来自哪一路、哪些键值可见、时间错位如何处理。蒸馏要指出教师可见而学生不可见的输入。 | 保持可见数据不变，比较同步配对、受控错配和关闭交互。教师或生成器在部署时若仍运行，计入时延。 |
| 组合模型 | 分清单独训练、预测集成与路由。写清路由单位是样本、时间片、对象还是整段。 | 比较固定分支、按可用性查表和学习路由，匹配实际执行预算。 |
| 加入语言或协作模块 | 区分类别语义、检索文本、独立记录和模型生成的补充说明。指明模型被冻结、微调还是只用于离线标注。 | 固定同一检索库和信息量，比较简单模板、单次生成和多步核查。检查错配说明会不会增加误报。 |

Continual learning requires a sequence of updates and a retention test. Federated learning requires a defined client partition and communication protocol. A mixture of experts need not involve language models or agents. An attention map alone cannot identify a physical cause. Check [object-level expert routing](https://openaccess.thecvf.com/content/CVPR2025/html/Park_Resilient_Sensor_Fusion_Under_Adverse_Sensor_Failures_via_Multi-Modal_Expert_CVPR_2025_paper.html), [edge scheduling](https://doi.org/10.1109/JIOT.2026.3702723) and [generation with verification](https://doi.org/10.1109/TPAMI.2026.3696678) for contrasting roles.

**选题与证据。** 测量与仪器论文需说明传感器实际失效方式、采集链路与判定时限。通用工业方法需在有实质区别的装置、工况或采样体系中验证同一判断。视觉应用或基准论文应让他人能复现划分、掩码和评分，说明新任务揭示了哪些已有设置看不出来的失败。若只在已有数据上增加人工掩码，准确命名为评价协议或衍生基准，说明原数据授权。先按炉次、运行或事件切分，再构造重叠窗口。逐条记录基线与类别覆盖。有效窗口数不能替代独立事件数。
