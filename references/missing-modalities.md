# Multimodal diagnosis with unavailable observations · 多模态观测缺失与诊断

Use this note when input availability can change an engineering decision. Select the relevant checks for the acquisition system, task and claim. Keep general writing rules in the parent guide. A sensor, signal channel, transformed view, data source and modality can denote different objects.

适用于实际观测是否可用会改变决策的稿件。以下问题按数据和主张选用。不同工况域、同一信号的频谱、相邻帧和设备数量不能直接相加成模态数。

## What reaches the decision · 到达决策端的证据

1. Identify the decision unit and time. List the acquisition time, receipt time if logged, sensor, physical quantity, native rate and permitted history for each stream. If the system records only whole seconds, identify the uncertainty in within-second ordering. Claim data synchronization only to the supported precision.
2. For each possible reading separate the scheduled observation, the recorded sample, its availability by the deadline, its quality and label availability. A slower sensor may have no scheduled reading. A received black frame can be unusable. A background mask is an annotation. Missing annotation alone establishes no input dropout.
3. State which inputs remain in training and in inference. Give full, each supported subset, within-stream gaps, and the no-current-evidence policy separately where relevant. Account for history and cached features. Declare whether the model observes the availability mask, estimates it or gets privileged fault information.
4. Trace each derived view to the input used to create it. When withholding that input, withhold dependent captions, embeddings, estimates and future-derived statistics too. An independently recorded and timely operator note can be evaluated as a separate source after checking for label and intervention leakage.

先说明要判断哪个时刻的什么状态，再给出传感器能提供的证据。区分原本未采、按计划采集却丢失、已采但晚到、到达但质量受损、派生特征受限和监督缺失。若只确认到同一工况，把配对写到工况级。表征维度相同不证明物理时刻同步。

## Terms and collocations · 词项与操作

| English expression | 中文工作释义 | Evidence to ask for |
|---|---|---|
| missing modalities, incomplete multimodal inputs | 模态不可用，多模态输入不完整 | Specify missing sources and the unit over which each is unavailable. |
| partially observed sequence, missing frames | 部分观测的序列，缺帧 | Give timestamp support and the number or duration of gaps. |
| a contiguous gap, an interruption in the video stream | 连续缺口，视频中断 | Distinguish one gap, repeated gaps and the time after restoration. |
| modality dropout during training | 训练时随机撤去模态 | State the sampling unit and any rule retaining an input. This operation does not identify a physical cause. |
| asynchronous measurements, measurements acquired at different rates | 异步测量，多速率采集 | Check clocks, nominal schedules and arrival delay independently. |
| corrupted observations, occlusion | 受损观测，遮挡 | Quantify quality and visible area. Keep lost packets separate. |
| align observations in time, align representations | 建立时间对应，约束表征一致 | Identify the timestamps or the representations being compared. |
| impute measurements, reconstruct features, distill predictions | 插补测量、重建特征、蒸馏预测 | Name the target of supervision and the inference inputs. |
| classify the operating condition, localize the abnormal region | 判别工况、定位异常区域 | State label provenance, valid evaluation subsets and metric aggregation. |

Use these as descriptive wording candidates. Cite an author’s named model using its actual publication. A common phrase does not establish that its assumptions hold. Treat adjacent sensor samples and model-generated views as dependent unless their independence has been shown.

## From observation to contribution · 从工艺现象组织段落

- **Abstract.** Establish the inspection task, the missing evidence and the resulting mistake. Introduce an operation that addresses that failure. State only verified comparisons and their setting. 中文摘要先把判断困难落实到具体观测，结尾按已完成的测量和验证范围收束。
- **Introduction.** Compare how representative studies use the remaining sources. Explain where one of their input assumptions changes. Avoid inferring the inadequacy of an entire method family from a single ablation. 引言把工艺现象和上一段留下的判别困难接起来。
- **Motivation.** Consider two plausible explanations for the same input. For example, a stable reading during a video gap may indicate a stable process or a sensor that has stopped updating. Identify the timestamp or independent evidence that could distinguish them. A contextual example is a hypothesis until a recorded case supports it.
- **Problem formulation.** Define decision time, observation history, availability, quality, class label and pixel target before describing the network. State whether labels are independently acquired, copied across a window or derived from a mask. 训练样本可见性、标签可用性和评价资格分开记。
- **Method and figure.** Follow one actual source through each operation and into its prediction. Show where the missing branch stops, which parameters remain shared and what is computed in a fallback. Introduce the observation or operation before citing its figure. In an architecture diagram, the pixel branch must agree with the evaluation policy.
- **Results.** Compare matched cases, including the intact case. Report degradation by source and timing, errors corrected and errors introduced, recovery and coverage if claimed. For each metric name the evaluation population. Give the simpler explanation that the control experiment addresses.

Illustrative English for a proposed comparison. “Two windows may lose the same number of frames while retaining different evidence of the transition. To isolate the effect of gap position, we would move a fixed-duration gap within each held-out window.” Replace the example with the actual process and use a completed-action tense only after execution.

## Falsifiable checks · 可证伪的试验

- **Denominators.** Count affected examples, missing modality slots, unavailable scheduled samples and seconds without usable input separately. With M modalities and at least one retained in every example, the missing-slot fraction is at most (M−1)/M. A training pairing ratio is a different quantity. Report the duration of overlapping gaps. Real missingness needs logs before attributing it to communication faults.
- **Temporal evidence.** Divide by run or event before making windows and building retrieval stores. Check whether the selected history fits the split. Fix the missing duration and shift the gap. For recovery, build a consistent observation timeline before sliding windows. Check whether a mask-only classifier predicts the class from acquisition habits.
- **Single-source references.** With the same test cases, compare the best validation-selected standalone model, the joint model’s available branch, the fusion output and a simple late-fusion control. Separate the effect of re-fitting a head from changes to feature extraction. Keep test labels out of branch selection.
- **Multitask evidence.** Compare classification only, segmentation only and shared training on matched labels. Record losses over valid examples separately. Skip spatial loss when the required reference is absent under a visible-frame task. A derived class label and its parent mask provide related supervision. A negative gradient dot product alone does not demonstrate poorer generalization.
- **Efficiency.** Compare at fixed history, hardware, precision and batch size. Include missingness detection, cache maintenance, retrieval, generation and fallback in the measured costs. Distinguish parameters, executed operations and end-to-end latency.

## Examples with bounded support · 对照阅读

- [Wu et al., TCSVT](https://doi.org/10.1109/TCSVT.2024.3491865), pp. 2637–2639 and Table VIII. Trace shared labels and separate outputs.
- [Wang et al., TASE](https://doi.org/10.1109/TASE.2026.3658782), Sec. IV-A and Table XI. Separate state-level video pairing from temporal coincidence and compare the available heads.
- [TII harmonic-drive diagnosis](https://doi.org/10.1109/TII.2024.3396339), Tables V and VII, and [LAUA](https://doi.org/10.1145/3770855.3817772), pp. 5304–5309. Check what the training ratio counts and what is still seen at test time.
- [RGBT tracking](https://doi.org/10.1007/s11263-024-02311-4) and [Centaur](https://doi.org/10.1109/JSEN.2024.3388893). Compare the temporal shape of a gap and the grouping of affected channels.
- [GradNorm](https://proceedings.mlr.press/v80/chen18a.html) and [PCGrad](https://proceedings.neurips.cc/paper_files/paper/2020/hash/3fe78a8acf5fda99de95303940a2420c-Abstract.html). Separate loss-scale imbalance from gradient conflict. Neither technique establishes a benefit for a new application.

词频统计按去重论文报告题名、摘要和各节样本的分母，区分命中篇数和出现总数。若题名或摘要来自不同版本，保留正式题录和实际文本来源。先取回上下句核对动作与对象，再决定用词。语料统计留在研究项目内，不把某次检索的频次当成通用期刊规范。

## Reviewing a decision when a stream is interrupted · 中断前后如何逐句审稿

### Name the decision before the method · 题名、摘要和引言

Read the first paragraph without its model names. A reader should still know what an operator must decide, which observation is unavailable, when the decision is due and what could go wrong. Use the narrowest supported verb. *Detect an anomaly*, *locate an affected region*, *rank regions for inspection* and *schedule a measurement* require different evidence. Reserve *recover* for an explicitly named object. A stream can resume without any missing image being reconstructed.

先选一条工业问题主线。若第二个限制只改变训练条件，在讲清部署时缺什么之后再引入。摘要可从一次具体误判写起，交代常用做法在哪种条件下失效，再说明方法改变了哪项判断。贡献段比摘要多写一步，说明一次有因果意义的操作、它解决的歧义和可以检验的后果。上下句通过同一个对象或判断衔接，避免逐句复述模块输出。案例名称、基线缩写和执行参数留到实验节。摘要末句按已完成的证据收束。

| Manuscript passage | A useful sentence pair to adapt | What to inspect |
|---|---|---|
| Introduction · observation | A camera may resume transmission while part of the surface remains obscured. A clear image recorded earlier can show a boundary that has since moved. | Identify the visible surface. Verify what the camera actually records. |
| Motivation · failure | A ranking identifies the closest available match. With only one candidate, its normalized weight is one regardless of its quality. | Is there an outside option, a null token or an independent acceptance rule? |
| Problem formulation · time | Measurements are indexed by acquisition time. Only packets received before the decision deadline are eligible. | Check the actual inequality, including equality at the cutoff and any time reserved for inference. |
| Method · supervision | A pair contributes to the comparison loss only if both targets are available. Each labeled observation still contributes to the classification loss. | Trace the mask on each loss and its denominator. Check the empty set. |
| Evaluation · attribution | We held the observation window and the available measurements fixed. Only the rule for selecting a reference changed. | Confirm paired records and equal opportunities to act before using this past tense. |
| Discussion · scope | The replay identifies decisions for which the rules disagree. Establishing which rule is preferable requires an independent outcome. | Specify the unit and the reference label. Report the result of a trained model separately. |

These are original illustrations. Keep only assumptions supported by the implementation. For a paper without a separate related-work section, connect each family of approaches to the next unresolved engineering decision. A paragraph opening should name that decision or the preceding limitation. Introduce the figure after explaining what it illustrates.

### Check the operation against a limiting case · 按操作查词和画图

| Prefer when supported | Potentially misleading shorthand | A test the prose and figure should both pass |
|---|---|---|
| retain a previous observation, reject a correction | restore the missing stream | With one reference, can the current observation still be used alone? |
| exclude a pair from the loss, retain the individual labels | discard the samples | Remove the last eligible pair and trace all remaining gradients. |
| update weights using jointly observed intervals | no data, reset the weights | Check separately for no new evidence, no evidence so far and no candidate. |
| combine scores, apply one threshold | vote, fuse decisions | Trace the order of weighting and thresholding for two scores on opposite sides of the threshold. |
| rank pending measurements, select a completed observation | identify the most useful sensor | Distinguish what was available, selected, completed and evaluated by the cutoff. |
| update regional scores, reorder inspection priorities | improve detection | A redistribution may change the leading region while preserving an aggregate score. Check the aggregation rule and any clipping. |
| match by operating condition, align by timestamp | synchronized modalities | A common operating state or trigger does not by itself establish simultaneous receipt. |

使用术语时，先查同任务的工程论文如何称呼观测对象，再回到方法论文核对具体算子。记录章节、原句上下文、动作和宾语。低频词先核实物理含义，再决定采用或改写。图中的箭头也应有同样的宾语。若框中只有特征，就不能把框后的输出画成已恢复的原始信号。

### Match the comparison to the claim · 核对引文与试验

- In [Feng et al., TNNLS](https://doi.org/10.1109/TNNLS.2022.3162949), Fig. 5 and Eq. (22), one detector scores two disjoint parts of a signal. When citing this example, identify the common operation as score combination. Verify the source of each score before attributing a particular sensor arrangement to the paper.
- For observations that arrive at different times, draw acquisition, receipt and decision on separate rows of a common time axis. Show late arrivals and the path used when there is no admissible input. Use a small panel for a branch that changes the prediction. Keep the same variable, color and threshold as in the equation.
- For selective comparisons, report how many examples and pairs were eligible, retained and scored. Match total supervision as well as sample identity when testing whether a weighting rule matters. A split with only one class cannot establish a trade-off between class-specific error rates.
- For replay studies, distinguish observed records, imposed interruptions, outcomes computed with reference labels, and predictions made without them. Retrospective selection using the target is a diagnostic comparison. A policy that changes which observations become available requires a corresponding evaluation of its actions.

交稿时，按段记录原句、候选、理由及依据。核对题名、摘要、贡献、方法图和结论中的任务对象是否相同。把已修正、仍待实验、需要作者判断三类事项分开。多人同时改稿时以实际使用的版本为准，遇到相同段落已变更就逐句合并。
