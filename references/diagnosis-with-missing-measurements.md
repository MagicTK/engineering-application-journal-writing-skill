# Fault diagnosis with missing process measurements / 过程测量缺失条件下的故障诊断

Use this guide when the engineering output is a fault decision and some expected process readings are unavailable. For a study whose output is an estimate of a missing measurement, see [evaluation with a partial reference](when-the-reference-is-missing.md). For how to count missing entries or distinguish an acquisition schedule from an outage, see [observation availability and counting](problem-first-classification.md#observation-availability-and-counting).

## What the literature establishes / 范文支持什么

| Published example | Design choice to examine | Boundary for a diagnostic paper |
|---|---|---|
| [Zhang et al., IEEE TASE](https://doi.org/10.1109/TASE.2023.3281394), PDF pp. 8–10, comparison with filling methods and long-duration signal loss | Even when an intermediate step fills inputs, compare the final fault decisions. | Classification scores cannot establish the numerical accuracy of an unmeasured signal. |
| [Iron ore sintering study, Control Engineering Practice](https://doi.org/10.1016/j.conengprac.2026.107274), experimental settings and results, PDF pp. 8–12 | Separate randomly hidden entries, temporal blocks and spatiotemporal blocks when assessing imputation. | Borrow the masking design. A result for sintering measurement recovery supplies no fault-label evidence. |
| [Cross-sensor distillation study, Neurocomputing](https://doi.org/10.1016/j.neucom.2026.133238), Sec. 4.2 and Fig. 7 | Inspect class-specific recognition and unequal missing rates across sensors in addition to an aggregate result. | Sensor coverage, fault-class frequency and the presence of a physical sensor defect are three different quantities. |

## Names, masks and physical meaning / 用词与物理含义

For a manuscript title or task definition, use *missing data* or *missing process measurements*. For a value at a given sensor and sample, write *missing value* or *missing measurement*. Label the two input states **Observed** and **Missing**. Show **Imputed** or **Estimated** only if the method supplies a numerical estimate. When a model retains a range of admissible values, label the range; its interior is not a recovered trajectory.

| Figure or passage | Evidence and application |
|---|---|
| Input window and mask | Liu et al., Figs. 2–3 (PDF p. 4), distinguish the observed, missing and imputed entries. Align the original values and observation indicators cell by cell. A recorded zero retains an observed indicator. [Industrial soft-sensor paper](https://doi.org/10.1016/j.chemolab.2026.105631) |
| Length of a missing segment | Wang et al., Fig. 5 and Sec. III-B (p. 1272), describe missing intervals in a variable. Name the measured quantity: consecutive missing samples, duration without readings or time since the last observation. Give samples or time units. [IEEE TII](https://doi.org/10.1109/TII.2024.3476522) |
| Missingness patterns | Xiong et al., Fig. 3 and Sec. 2.2 (PDF p. 3), distinguish random missing, temporal block missing and spatial block missing. Identify which sensors are affected and over which times. For a physical production-stage grouping, state the stage membership and the mask construction explicitly. [Control Engineering Practice](https://doi.org/10.1016/j.conengprac.2026.107274) |
| Fault diagnosis from incomplete observations | Zhang et al., Fig. 1 (p. 3578), label the sampled input, network topology and training labels separately. Borrow that distinction when applicable. A diagnosis-time diagram must show only information available by its cutoff. [IEEE TASE](https://doi.org/10.1109/TASE.2023.3281394) |

中文稿区分“数据缺失”“某测点的测量值缺失”“连续缺测时长”和“缺测模式”。短图例用 Observed / Missing。英文 *gap* 可指已经定义的连续缺测区间，一般不作为缺失问题或点位图例的名称。缺失率必须指出分母及可计入的测点和采样时刻。类别分差则写 *score margin* 或 *score difference*。

- Use **missing measurements** for expected readings that are unavailable, **imputation** for numerical estimates at specified positions, and **fault diagnosis with incomplete measurements** for a fault decision made from the available evidence. A completed input table, a learned patch representation and a diagnosed class are distinct outputs. State which ones can be scored.
- Describe what disappears and for how long. Isolated missing readings, consecutive missing readings of one variable, and simultaneous loss of measurements from several instruments are geometries. If all expected readings from one production stage are unavailable, write **measurements from that stage were unavailable during the interval**. “Stage bypass,” “stage shutdown” and “fault propagation” describe physical events and require independent process evidence.
- Describe how missing positions were generated separately from their geometry. A fixed-length block can be selected independently of all measurement values, using observed covariates, or using the values that will be hidden. Missing completely at random (MCAR), missing at random (MAR) and missing not at random (MNAR) refer to that dependence. Under MAR the conditional probability of the observed pattern may depend on observed information and, given that information, does not depend on the unobserved values. Under MNAR dependence on the unobserved values remains. Use these terms only if the design or assumptions justify them. A field acquisition log alone rarely identifies the mechanism. [Rubin, Biometrika](https://doi.org/10.1093/biomet/63.3.581)
- 中文表述可用“部分测点断采”“某一时段整组测量不可用”“给定决策时刻的可用测量”。写“轧制工序测量暂缺时，诊断需更多地依据其他工序的信息”即可准确说明信息可用性的改变。若要写生产中断、物理旁路或故障向下游传播，另需工艺记录或对传播路径的独立验证。随机选取缺口起点、连续缺失以及变量间缺失率不均衡，各自仅说明抽样规则、形状和测量覆盖。

## Build the argument / 从摘要到方法

1. **Abstract.** Name the decision at risk and the evidence an operator or classifier ordinarily uses. State what a particular gap removes. Name the verified method operation that changes how the remaining measurements inform the decision. Close with the evaluation setting and the conclusion the fault labels actually support. For a proposal, leave measured outcomes for the results. 中文可先讲“哪些测量本可区分哪些状态”，再写它们同时缺失后还剩哪类依据，最后才引出方法。
2. **Introduction.** The opening can link the production task to the need for measurements from several sensors. The next paragraph can explain why separated gaps and joint outages remove different information at a comparable missing fraction. Review one line of recovery methods for access to temporal or cross-variable references, then direct diagnostic methods for the fault information they retain. Carry a specific unresolved comparison into the contribution, such as performance when the sensors that distinguish two faults disappear together. Adapt the progression to the actual sources. 中文逐段写“决策对象 → 缺失如何改变判别依据 → 已有方法实际能利用什么 → 尚需哪项验证”，用上一段末提出的问题引出下一段。
3. **Motivation and problem formulation.** Specify the independent experimental unit, the expected measurement set, the available values and their times, the decision deadline, and the fault reference. For example, two hypotheses may remain indistinguishable on the available measurements until another sensor reports. Increasing the number of imputed values does not provide new independent measurements. Whether a later reading may be used depends on the deadline. No fault label, no classification score for that unit. 中文用一个可核实的缺测事件或一个明示的假设例子说明“此时还看得到什么”，把这个问题带入定义。
4. **Method.** Follow one decision from the observed input and mask to the diagnostic output. Explain whether a recovered value is delivered, used internally, or absent from the model. For patch encoders, distinguish a partly observed patch from an entirely unobserved one and explain how both reach the predictor. For pretrained models, state the pretraining source, the adapted parameters and what the model sees at the deadline. Describe those choices as proposed until they are implemented.

## Which experiment could change the conclusion? / 什么实验能区分解释

| Question | Matched comparison | Interpretation / 中文要点 |
|---|---|---|
| Does the model use the surviving signals or a relationship between mask and class? | Evaluate observed values plus mask, an availability-only predictor, and a simple diagnostic model on the same independent runs. If simulated masks depend on fault classes, repeat with masks assigned independently where feasible. Check mask–class associations by acquisition group. | 单看掩码就能判类时，先追查采集路径、样本选择或人为遮蔽规则。工厂中关联可能真实，跨采集条件沿用该规律仍需验证。 |
| Is the difficulty the missing fraction or the loss of a particular group? | At equal realized missing fraction among the eligible readings and on the same units, contrast dispersed losses with a joint outage. Give counts, affected variables, run durations and class-wise errors. If all sensors in a group are unavailable, report whether other inputs can still distinguish the classes. | 全部丢失的工序要单列。整体均值可能掩盖两类故障在此条件下已难区分。若不同批次或故障类别无重叠，注明可比较的范围。 |
| Does restoration help the fault decision? | Compare direct masked diagnosis and a simple fill-plus-classifier. To isolate the fill step, use the same downstream training recipe and change only the imputer. Score withheld observed values separately from classified units. | 插补误差较低、故障识别无改善是有意义的结果。报告正常波动与故障偏差是否被一同平滑，勿把数值恢复证据写成诊断改进。 |
| Does pretraining contribute beyond the architecture? | If claimed, match the backbone, data access, masking, evaluation units and tuning allowance. Contrast pretrained and randomly initialized trainable counterparts and a small mask-aware baseline. For a frozen encoder, a matched frozen random-feature control helps distinguish features from head capacity. | 声称轻量还需在相同硬件与输入下报告资源或耗时。训练参数少不能证明推理成本低。 |

Split by independent runs or batches before fitting preprocessing or selecting masks. For a retrospective imputer, later observations can be admissible within a held-out unit. For an issued diagnosis, preserve the stated information deadline throughout every model and baseline. Keep repeated mask draws on a run paired across methods. Estimate uncertainty across independent runs where possible; hundreds of overlapping windows or masks from one run do not supply hundreds of independent plant runs. A naturally missing signal has no reference for entrywise error unless another validated instrument supplies one. Its run can still support diagnostic evaluation when an independent fault label exists.

## Simulating measurement loss by process stage / 按工序模拟测量缺失

Start with observed process records. Mask selected readings in the copy supplied to the diagnostic model and retain their original values for scoring. This design applies to complete records as well as records with existing gaps. Keep the recorded control inputs, process trajectory, and fault labels fixed. Specify which variables belong to each stage and, for time series, the interval over which they are hidden.

在同一批记录上分别模拟单工序部分缺测、整组缺测和多个工序同时缺测，并设置遮蔽数量相同的分散缺测对照。以同一批被遮住的实测值为目标，先用本工序可用信息重构，再分别加入上游和下游信息；只有在诊断时已经到达的测量才能用于当时的判断。分别报告重构误差和故障识别表现。

<a id="measurement-loss-example"></a>

## From a missing entry to a fault decision / 从测点缺测到故障判别

Start with the measurement path. A pressure transmitter may continue supplying the local controller while a separate diagnostic recorder receives no data. Describe that occurrence as *missing pressure measurements in the diagnostic record*. A transmitter fault, controller failure or process interruption requires evidence about the corresponding equipment. 中文可写“诊断记录中一段时间未收到压力测量”。若日志仅记录了未收到报文，正文应把故障原因留作待查。

| Observation or operation / 事实或操作 | Manuscript wording / 可用表述 |
|---|---|
| An instrument was due to report, but its reading was unavailable at the deadline | *missing scheduled reading* / 应采而未获得的读数。一个低速仪表尚未到计划采样时刻，应在时钟或掩码中另行表示。 |
| The recording resumes after several consecutive expected samples were lost | *consecutive missing readings*, *duration of the interruption*, *first reading after acquisition resumed* / 连续缺测读数、中断时长、恢复采集后的首个读数。Report elapsed time when sampling intervals vary. |
| Several sensors lose readings over a common interval | *simultaneous loss of measurements from a group of instruments* / 一组测点同步缺测。State group membership and whether it follows a shared acquisition path, a process stage or a pattern imposed for testing. |
| Other measurements are candidates for reconstruction or diagnosis | *related process variables* / 相关过程变量。Describe how these variables were identified and which readings had arrived. A relationship fitted on development runs, a physical connection, and an estimated causal effect support different claims. |
| A withheld reference, an available input and a reconstructed quantity share a plot | *observed reading*, *withheld reference*, *estimated value* / 实测读数、留作核验的实测值、估计值。Keep the time coordinate fixed. If a schematic places a missing marker on a reference trace, explain that its height was unavailable to the model. |

**Which fraction? / 分母是什么？** In a controlled masking experiment, let `Eᵢ` contain the expected readings of instrument `i` with a usable original measurement and let `Hᵢ` contain those deliberately hidden. The actual missing fraction for that instrument is `|Hᵢ|/|Eᵢ|` when the denominator is positive. For any reported set of instruments, use the total hidden count divided by the total eligible count in that set. Distinguish the nominal masking rate from the realized rate after rounding. For naturally missing readings the acquisition schedule or a validated record of expected reports supplies the denominator; diagnosis can be evaluated on labeled runs even if the individual missing values have no reference.

例如，三个仪表在同一窗口分别应采且实有 12、6、3 个读数。人为遮去 3、2、0 个后，受影响仪表占 2/3；前两个仪表内的实际缺测率为 5/18（27.8%）；计入第三个仪表后，全窗缺测率为 5/21（23.8%）。三个单变量缺测率的简单平均为 19.4%。这里各仪表采样数不同，汇总时应按合格读数数目加权。数据集、方法或缺测模式之间的成对比较还应核对实际遮住的是哪些变量、时刻和运行。

**Which reading was available? / 何时可以用？** “The downstream temperature was acquired during the same batch and reached the recorder after the initial diagnosis. We used it to reassess the original interval when it arrived.” 中文可写“下游温度在该批次内完成采集，首次诊断后才传回。回判原时间窗时纳入该读数，并沿用原故障标签。” State the acquisition time, receipt time and decision time separately when delivery delays matter. Inspect whether retrospective and initial decisions used the same evaluation cohort, especially when some instruments never resumed reporting.

**Which conclusion follows? / 实验应回答什么？** A smaller pressure error at hidden reference positions supports a reconstruction claim for pressure, in its documented unit. To test whether the added variable helps fault identification, keep the run, target-sensor mask, cutoff and comparison protocol fixed and score classes against independent fault labels. Report the definition of F1. For single-label multiclass classification with exactly one prediction for every case and all classes included, micro-F1 equals accuracy. If the method can withhold a decision, report the fraction assigned a class and the error among those decisions, alongside the stated full-cohort evaluation. 数值恢复、可作判决的样本比例和分类正确率各有明确分母。整理摘要或结论时，可从[逐段对读的四轮复核](argument-and-prose-craft.md#published-paragraph-review)回查这三类证据。

