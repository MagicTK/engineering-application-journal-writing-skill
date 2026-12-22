# Experiment And Evidence Design Guide

## Contents

Claim types; evidence roles; split integrity; comparison fairness; ablation; robustness; sensitivity and interpretation; metrics; consistency; claim wording; experiment-owner handoff.

## 1. Evidence Begins With Claim Type

| Claim type | Required evidence | Frequent failure |
|---|---|---|
| comparative improvement | fair, relevant comparison | weak or mismatched comparison set |
| component contribution | a valid isolating comparison, replacement, intervention or analysis | only full-model performance used to attribute an individual effect |
| robustness | tests covering the stated disturbance/condition range | one tested point presented as robustness across untested disturbances |
| generalization | independent held-out evidence for the stated target population; condition/site/time separation when transfer is claimed | within-population testing presented as cross-condition or cross-site transfer |
| interpretation | process, label, perturbation, expert, or annotation validation | heatmap treated as proof |
| efficiency | the resource measure relevant to the claim: parameter count, operation count, measured memory, timing or energy | parameter savings presented as measured latency or deployment readiness |
| engineering relevance | evidence linking the task and evaluated conditions to an engineering need | a dataset name used as the entire engineering argument |
| applicability to a production setting | representative evidence from that setting, with acquisition and selection scope stated | a simulator result or curated subset presented as all field conditions |
| deployment | evaluated operational integration, timing, interfaces, and actual mode of use | historical data or streaming replay called deployed |

For a focused review or a single requested verification item, prioritize the unresolved premise that can change the claim. Do not replace it with a generic audit of facts already supplied as established. With possibly inaccurate assay targets, for example, trace test-reference samples to calibration periods and independent quality-control or re-assay evidence where available. A clean split and reproducible MAE do not resolve reference validity. Preserve the observed comparison against the recorded assays, but keep accuracy against the true physical target unverified until a trustworthy reference supports it. Propose this as an author check, not permission to relabel test data or run new experiments.

## 2. Evidence Role Matrix

### Benchmark Case Study

Potential evidence roles, when the construction supports them:

- controlled fault definitions;
- reproducible records;
- broad comparison;
- class-wise analysis;
- ablation and sensitivity;
- disturbance injection under defined settings.

Check rather than assume:

- simulated, test-rig or field origin and any simplification;
- label definition, version, split integrity and what is actually controlled;
- whether the evaluated conditions represent the claimed target setting.

### Real-World Industrial Case Study

Potential evidence roles:

- production-source data;
- measured process characteristics and the conditions actually retained in the dataset;
- process-specific labels and engineering meaning;
- evidence for practical relevance.

Check rather than assume:

- proprietary data and limited reproduction;
- single-site or single-period scope;
- possible annotation and selection bias;
- no automatic proof of deployment or transfer.

For a dual-evidence method paper, do not duplicate the benchmark experiment suite mechanically. Put broad ablation, sensitivity, controlled robustness, and representation analysis in the benchmark unless a production-specific question requires repetition. Use the real case for process provenance, actual data conditions, engineering interpretation, focused comparison, and a compact contribution check.

These roles are not guaranteed by the source label. A production-derived benchmark can be curated or class-balanced, while a simulator can support a well-defined engineering mechanism test. P38 in [the evidence index](published-evidence.md) selects a roughly balanced subset from much longer production recordings. Its selected class proportions are not the plant's natural event prevalence. Describe engineering relevance from the task and conditions; reserve site applicability and operational claims for evidence at those levels.

Separate the provenance of measurements from the provenance of fault conditions and labels. A dataset can combine production measurements, recorded real faults and artificially injected sensor faults, as illustrated by P31 in [the evidence index](published-evidence.md). Report those subsets without implying that every injected condition occurred in the plant. Simulation, test-rig and field measurements can each provide useful evidence, but they answer different validity questions. Protect confidential product specifications while retaining enough acquisition, target, sampling and split information to interpret the study.

Treat class imbalance as a dataset property, not as a required headline. When it materially affects training or interpretation, report the class counts in the dataset subsection, define the weighting or sampling strategy in the settings, justify macro/weighted/class-wise metrics in the metric subsection, and analyze affected classes in the results. Do not elevate imbalance to the Abstract, contribution summary, experiment overview, or Conclusion unless handling imbalance is itself a central research question or claimed contribution. Conversely, do not hide it when it changes metric choice, optimization, or the meaning of aggregate performance.

### Field Trial Or Online Deployment

Requires:

- operating duration and workflow;
- prediction timing and latency;
- human or control-system interface;
- failure handling;
- maintenance and recalibration;
- prospective or online evaluation criteria.

## 3. Split Integrity Checklist

Identify the real independence unit:

- window;
- run;
- batch;
- product;
- machine;
- patient;
- production campaign;
- site;
- time period.

Check whether adjacent or overlapping windows cross splits. Fit normalization and other preprocessing parameters, and choose imputation, resampling, feature-selection and threshold settings using the permitted fitting data, without test-label-driven selection. Applying a fixed transformation to permitted test measurements is different from fitting on test data: a deterministic timestamp mapping or forward hold is not itself test-set learning. For declared target-pool adaptation, document its distinct information access rather than silently treating it as ordinary source-only fitting.

Record native observations separately from the model grid. A held/interpolated entry, padded position or entirely unobserved grid time is not another sensor acquisition. Count measurement values, multivariable samples, windows and quality targets in their declared units; the number of grid rows alone does not settle those counts. Distinguish scheduled absence under a slower clock from an unexpected sensor dropout and from deliberately withheld evaluation entries. Compare models at the same target/issue times with their actual available inputs; preserve a downsampled contextual baseline without presenting discarded observations as unavoidable for every comparator. These checks neither forbid valid resampling nor require an imputation output when the predictor uses available observations directly.

For early prediction or online monitoring, exclude future measurements, downstream inspection results, or labels unavailable at decision time.

Judge this boundary at the actual output time, not from an architecture name. A bidirectional encoder may analyze a complete batch at batch end, or a completed trailing window for its endpoint decision. Unmasked attention within that available input is not automatically future leakage or a pointwise causal model. Likewise, smoothing over a TRAIN sequence can support parameter fitting while TEST prediction uses only current and past observations. A historical state estimate revised with later observations is a delayed estimate, not the prediction originally available at that earlier time. State the target time, information cutoff and issued output before proposing a mask or model change.

Inspect the observations actually used, not only the latest permitted cutoff. A late output can result from computation on inputs already available at the target time, with no later-information access. Such a delay still needs truthful timing, but is not by itself future-data leakage. If later-released measurements are actually used, assess the estimate at its declared delayed issue time; do not relabel it as an earlier zero-delay decision. Keep this access check separate from meeting a latency deadline.

For adaptive evaluation, record the sequence `predict -> receive permitted feedback -> update` or the actual declared alternative. Target labels used to measure a prediction must not silently enter that prediction's adaptation step. Delayed quality assays require their release times to be distinguished from the time of the represented process sample. For augmentation, split independent real units before fitting the generator; synthetic relatives of a test unit must not leak into training. These rules concern information access, not whether a model is called online, generative or semisupervised.

## 4. Comparison Fairness Record

### Worked contrast: one acquisition problem, four different studies

Read the question above the results table before borrowing its rows. The following page references are to the PDFs in the [published evidence index](published-evidence.md). These are observations about particular papers, **not a compulsory three-family taxonomy**.

| Published comparison | What the paper actually compares | Boundary when transferring that design |
|---|---|---|
| TKDE P08, PDF p.10, Sec. IV-B | Causal discovery after downsampling or upsampling, causal discovery on irregular observations, and methods for multirate series. One multirate feature extractor is paired with the study's graph-discovery stage to produce a comparable output. | Simulated graphs admit edge-level scoring; the production example has expert propagation knowledge, not a complete reference graph. Do not report a classification score as a graph-recovery metric, or treat every unconfirmed plant edge as false. |
| TII P34, pp.6–7, comparison methods and benchmark | Quality prediction from statistical and neural models: three comparisons use downsampled measurements; two handle multirate inputs. The target is an observed quality quantity. | A prediction gap between two complete systems cannot isolate loss due to downsampling. To test that specific explanation, hold the predictor and target times fixed where feasible and vary the input treatment. |
| TSMC: Systems P73, pp.6, 8, Table V and Fig. 5 | A model that handles the acquired subsets without resampling is compared with other process monitors; the paper reports missed detections, false alarms and a lag-order study. | A lag-order sweep is not an intervention on sampling rate. Detection delay requires an onset reference and a declared alarm rule; a lower missed-detection rate does not establish an earlier alarm. |
| TNNLS P23, pp.4–5, 8–9 | The motivation discusses resampling trade-offs; a reported neural comparison uses only the highest-rate sensors versus a method combining rates for hydraulic condition classification. | An operation discussed in the introduction is not necessarily a baseline run in the experiments. The comparison also changes the set of sensors. Do not attribute the entire difference to resampling or to the encoder alone. |

**Original design exercise: an outlet concentration estimate at sample-draw time.** A valve position is logged every second, a composition analyzer every minute, and an assay arrives after the prediction deadline. Split by production run before constructing overlapping windows. Use the same prediction deadlines and the same set of subsequently assayed targets. For each row write *observed channels / time available / constructed input / predictor / score*. Build the table in two parts:

- **Change the input, hold the learner fixed where compatible.** Compare a slow grid (state decimation, aggregation and any filter), a fast grid with a stated past-only fill rule, or zero plus an explicit observation mask. A numerical zero may be a genuine measurement. Interpolation using a future analyzer reading is an offline comparator, not a deployable online baseline. Do not call forward fill a new measurement; do not duplicate a slow assay and count it as several independent labels.
- **Change the learner, match the information.** Include a conventional regression baseline and a time-aware or native-rate learner if they accept the permitted observations. Label a highest-rate-channel-only model as a sensor-subset control. Do not bury its missing channels in the method name. Where two systems cannot share an input representation, report the complete-system comparison separately rather than claiming a one-factor test.
- **Choose a figure that could change the interpretation.** Show the raw observation times, prediction mark and delayed reference as different symbols. For a rate-ratio stress test, vary the observation schedule under a declared rule, plot error at identical reference times, and distinguish simulated thinning from physical reacquisition. An error versus rate plot is not proof of root cause or deployment speed. A one-rate ablation may suffice when the paper claims only a single operating setting.

**中文执行。** 多速率是采集条件，不是任务。先确认要预测浓度、报出异常、识别故障类别，还是恢复边；再选目标一致的范文。对比方法应把“如何处理输入”和“用哪个预测器”分列：降采样可能丢掉快速变化，上采样必须说明补的是历史保持值、插值还是带掩码的占位值，原生多速率与按不规则时间处理也不是同义词。不能仅因模型讨论过某种策略就写成做过对照，更不能把只用最快一组传感器说成只改变采样率。图中用不同标记画实测点、给出预测的时刻和化验结果返回的时刻；表中只在真实参照值处计分。

For each comparison method:

```text
Method:
Primary citation:
Implementation source:
Input representation:
Information available:
Hyperparameter selection:
Training budget:
Evaluation split:
Result source: reproduced | author code | cited
Known adaptation:
```

Report method variants once in the settings. Tables may use shorter names when unambiguous.

Separate matched-information comparisons from references with additional inputs. A separately labeled reference using later-released measurements can examine performance under that extra access, but is not an equal-access online competitor or a proven upper bound. State the input timing and purpose, and exclude it from matched-information win counts. Do not infer leakage in the main method solely from a separate reference's access. If the added input contains the prediction target itself, explain the resulting circularity rather than interpreting it as predictive skill. This is not a requirement to add such a reference or rerun an otherwise valid study.

For a limited-label comparison, record unique source/base annotations, current-task support labels and derived training examples separately. Repeated episodes and augmented views can reuse the same labels. Match earlier training/semantic resources when the claim is about that comparison, or disclose the relevant difference and scope the finding accordingly; a pretrained model is not invalid merely because it used more historical labels. A `K`-shot result concerns its declared support budget, not automatically the total human annotation cost. A total-cost claim also needs the relevant earlier labeling resources and a defined comparison. Use the [few-shot distinctions](topic-playbooks.md#2-scarce-labels-few-shot-zero-shot-weak-or-self-supervised-learning) only for studies with this claim, not as extra requirements for every diagnostic paper.

For active acquisition, report the budget unit: new distinct labeled samples,
annotation requests, rounds, assays or measured labor are different quantities.
Keep initial labels, newly acquired targets and generated targets separate;
reusing cached labels in training does not create additional annotations. Compare
selectors with matched initial resources, permitted acquisition pools and stated
budgets. Higher accuracy at a fixed budget and fewer labels at a fixed accuracy
are different findings. Revealing existing benchmark labels can evaluate a
selection policy without measuring real expert time. Separate acquisition and
final-evaluation units before windowing where needed; a stream must also specify
prediction and feedback order. Record stopping/model choices without using the
labels reserved for final evaluation. P89-P91 support the acquisition role, not
automatic validation of all source splits, budget symbols or savings claims.

Input adaptation such as interpolation, aggregation, masking, or resampling is normally a documented setting, not a separate method row. For source-only selection, use training data and any separately defined validation data. Declared target adaptation may fit preprocessing to permitted target measurements; labels reserved for final scoring cannot select it. Record the actual access conditions rather than replacing target fitting with an unperformed source-only procedure. Do not import published single-rate results into a newly constructed multi-rate, missing-data, multimode, or cross-domain setting unless information access and data construction are demonstrably identical.

## 5. Ablation Design

### Change the comparison when information access changes

Use the rows below **after** writing down the industrial decision. The first column is a passage check, not a claim that the authors ran the suggested experiment in the second column. One well-matched control can be more informative than another table of named networks.

| Published distinction | Design for a new manuscript; what to plot | Inference to withhold |
|---|---|---|
| P21 (TII), pp.5–8: predicted labels contribute to a relation graph; general and time-series semisupervised comparators appear in the experimental setup. P17 pp.5–8 predicts a measured concentration, not a fault class. | For classification, separate labeled-only, self-training/pseudolabeling and pretraining-then-fitting from joint training. Report the same **actual labeled runs** per split, the unlabeled pool and any extra pretraining corpus. Vary the label budget with common splits; where feasible use several label draws. For regression, change the target, metrics and comparators to ones that can predict the assay. | A fully labeled reference is a different budget, not a fair equal-cost win. A pretext objective is not a new supervision setting. Neither label efficiency nor correct pseudolabels follows from more unlabeled rows alone. |
| P22 (TII), pp.6–8: segment supervision, point-level evaluation and a declared decision not to apply point adjustment. Contrast P68's representations with bags formed from time intervals. | Match label resolution **in training**. Compare simple pooling and a learned aggregator on the same instance scores. Plot a labeled segment, raw scores and, only if available, independent event references. Separate performance of the bag decision from point/event performance, including alarm handling. | A high-scoring window is a model output; it is not a verified event onset. Dense labels available only to evaluators do not make training fully supervised. |
| P30 (TII), pp.2, 5–7: an incremental update uses new labels; P65 (TII), pp.3–7: adaptation proceeds sequentially without replaying previous target instances; source data remain available. | Draw **predict → reference becomes available → eligible update** on a time axis. Compare frozen, update-once and sequential policies at the same label delay and replay budget. For retention, plot a domain-by-update matrix and define whether each score is before or after that domain's update. If all one has is covariate shift, report that. | A change in measured inputs alone does not establish a changed conditional target relationship. Average final accuracy cannot by itself distinguish rapid learning from forgetting. Do not call access to source data source-free. |
| P32 (TCYB), pp.6–9 distinguishes a real/synthetic discriminator from downstream prediction on original test samples; P35 (TII) uses latent generation for diagnosis under limited data. | Compare real-only training, simple augmentation, and generated augmentation with an unchanged downstream task and real held-out units. If claiming sample efficiency, vary the number of **real** training units. For imputation instead, test on masked known readings under a stated mask process. Label generated and measured curves separately. | Sample resemblance is not improved diagnosis. Error under simulated masks is not proof that genuinely missing, unobserved values were recovered. Generation-time cost differs from deployed classifier latency when generation is training-only. |
| P45 (TII), p.7/Table II measures memory and inference time; P74 (TCYB), p.8 reports complexity alongside diagnosis. Neither comparison concerns every possible device. | Separate trainable parameters, exported bytes and peak working memory. For training speed, compare time to a declared performance target (or fixed-budget throughput); report hardware, stopping rule and pretraining accounting. For edge inference, record the actual device, precision, batch size and latency distribution; include communication/queue time separately if prediction crosses the edge/cloud boundary. Plot task performance against the **measured** resource. | Smaller parameter count need not mean fast training, short on-device latency or deadline compliance. If deployment hardware is absent, report model size/estimated operations as such, not measured edge performance. |

**中文实验核对。** 同一“少标签”题目下，伪标签、预训练后微调和联合训练是不同对照；不能把使用额外预训练样本的方法默认算成相同数据预算。弱标签要分清训练标签粒度和独立评测真值；持续学习要区分更新前与更新后得分。扩散模型若只提供训练用增强数据，生成耗时不可充当在线分类时延。轻量化、训练高效、推理高效、满足端侧期限是四种不同主张；模型参数量、训练墙钟时间、设备时延和端到端期限不能相互代替。

Map each variant to a specific claim or verification question. A control can
resolve a mechanism, implementation or evaluation uncertainty without becoming
a separate novelty contribution. Every retained contribution still needs
appropriate evidence; a derivation may establish a structural property, whereas
empirical benefit and resource validity require evidence for those roles.

| Claim or verification question | Operation/configuration | Variant/control | Discriminating evidence | Actual finding |
|---|---|---|---|---|

Use one-factor removal or a meaningful alternative. If modules interact strongly, add a limited interaction ablation and explain why.

Avoid an ablation table that contains many arbitrary partial models but cannot isolate a scientific claim.

For a claimed gate contribution, specify the replacement computation rather than
only labeling a row `without gating`. In `F + g*F`, forcing `g=0` retains `F`,
whereas `g=1` gives `2F`; neither is a universal neutral setting for all gated
models. A fixed-coefficient control, deleting the gated branch and deleting the
bypass answer different questions and may change information access or feature
scale. Select controls for the actual claim and document the remaining
differences. A gate's input dependence can change feature weighting with fixed
parameters; this is not evidence of online learning. If both branches are fully
computed before weighting, small gate values alone do not establish skipped
computation or lower latency. These are design and interpretation checks, not
permission to change approved results or launch additional experiments during a
terminology revision.

When interaction between constraints A and B is a central claim, state how A changes the information, assumptions, or decisions involved in B. Where meaningful and feasible, compare neither constraint, A only, B only, and both; distinguish this condition 2×2 from switching model components on and off. Select method controls that isolate the claim: unadapted source methods, a naive serial composition, and the joint design with matched information and resource budgets. If a condition is unavailable or scientifically invalid, document the limitation and narrow the claim.

For comparable risk/error measurements on a common scale, the contrast `R_AB - R_A - R_B + R_0`, with uncertainty over the appropriate independent units, can diagnose interaction. It is scale-dependent and does not establish a causal mechanism. A joint design that shows no supported increment over the simpler composition warrants revising, merging, or rejecting that claim; the comparison must not presuppose a win.

## 6. Robustness Design

Choose disturbances from the data-generation process:

- measurement noise and drift;
- missing or delayed measurements;
- communication loss;
- visual occlusion, lighting, water mist, or dust;
- operating-condition variation;
- load, recipe, material, or product changes;
- limited labels, imbalance, or unseen faults.

State severity, injection location, whether training includes the disturbance, and which metric defines acceptable degradation. Verify the original acquisition/generation noise before describing a benchmark as clean; newly injected noise is an additional stress test. Calibrate perturbation magnitude from training statistics and document whether the transformation preserves task labels. If it changes the physical fault state or label meaning, redesign the test or relabel with justified evidence rather than forcing the original label. Choose disturbance families relevant to the claimed scope; one Gaussian injection does not establish all field robustness.

For threshold-based processing, distinguish a better downstream decision under
declared noise from recovery of an independently known clean signal. The latter
needs a matching reference and recovery metric; it is not required for a study
claiming only diagnostic robustness. Trace any bypass before interpreting branch
zeros as removed information. If comparing threshold generators, account for
both the changed transformation and its fusion interface, rather than treating
ordinary zero-valued activations as a measured execution-speed benefit. P87/P88
support the operation distinction, not automatic verification of their gains.

For missing-value recovery claims, separate accuracy at withheld entries from the downstream prediction result. When ground truth is available by deliberately hiding observed values in independent held-out units, score the hidden entries and report the masking pattern and denominator. Keep those values out of the supplied input and fitted preprocessing; define an aggregation that remains interpretable across different missing fractions and variable scales. A loss divided by the number of sequences is not automatically an error per missing entry. Naturally unobserved values without an independent reference cannot supply a direct recovery error; downstream diagnosis can still be evaluated legitimately. Randomly withheld values support the tested masking setting, not every sensor outage pattern. A reconstruction loss on observed entries (P33) or training degradation mask (P17) is not a substitute for this held-out evidence.

For a missingness severity parameter, inspect its actual definition. A
segment-start ratio and a realized mask fraction have different numerators;
segment lengths, overlaps, boundary clipping and affected-variable coverage
can change the latter. P37 p.6 defines the former, not a verified realized
entry fraction. Use the [observation counting profile](problem-first-classification.md#observation-availability-and-counting)
to keep expected acquisitions and common-grid blanks distinct. Do not relabel
published generator settings or infer unreported source-code behavior.

When a method claims to leave observed measurements unchanged, inspect the final output equation or implementation rather than the mask's name. For finite placeholders, `x_complete = M*x_input + (1-M)*x_estimate`, with `M=1` at observed positions, preserves them by construction; masked selection must handle NaNs safely if they are present. A mask inside an encoder, or adding a learned output to the input, needs a separate check. Preservation is a useful property to report, not proof that the missing entries are accurate. This check does not require a method that estimates its output directly from available observations to introduce an imputation stage.

For missing-data supervision and evaluation, distinguish the reference
availability mask from the mask actually supplied to the model. Their difference
can identify deliberately hidden, scoreable measurements, but not reference
values for naturally unobserved entries. Artificially hidden training values
can legitimately supervise imputation inside training; evaluation references
must remain outside fitting/selection under the holdout design. State whether
a missing-position objective uses a measured reference, initialization, previous
candidate or generated target. Lower loss against the latter quantities is not
itself true-value recovery evidence. Use the
[mask/target account](terminology-decisions.md#imputation-masks-and-training-targets)
without forcing observed-only losses or frozen amortized prediction on every
valid imputation study.

### Input-Attack Evaluation

Use this route when the claim concerns deliberately manipulated diagnostic
inputs, not as a compulsory extension of ordinary noise robustness. Record the
attacker's objective, knowledge/access, modifiable channels, input coordinates,
budget and evaluated decision. Check the complete defended prediction path,
including any preprocessing. P101 gives a selected training/evaluation example;
P102's abstract motivates attack-aware evaluation but does not supply a fully
checked algorithm or a security guarantee.

Budgets must refer to defined coordinates. In a supplied two-channel example,
normalization divides by training standard deviations `[1,100]`; a normalized
infinity-norm bound of `0.1` permits raw-coordinate magnitudes `[0.1,10]`. A raw
bound of `0.1` instead gives normalized magnitudes `[0.1,0.001]`. Compare the
declared perturbation sets, physical units and preprocessing rather than equating
identical numbers. A small bound alone does not establish preserved physical
fault labels or a valid process trajectory. Additional perturbed versions of one
acquisition are not additional independent measured units.

State scoring populations. For a fictional 100-input evaluation with 80 initially
correct predictions, 30 induced errors among those 80 and no recovered original
errors, post-attack accuracy is `50/100`; success conditional on initial
correctness is `30/80=37.5%`. These are different denominators, not two scores to
rename interchangeably. Define any success/accuracy metric in the actual study
and retain clean as well as attacked performance when the claim requires both.

A fixed-attack comparison legitimately measures performance under that specified
attack. A stronger defense-aware claim needs attacks that account for the actual
pipeline, permitted knowledge and resource budgets; inaccessible gradients alone
are not a robustness certificate. Empirical attack results do not prove a global
worst-case or production-system safety guarantee. Preserve a justified formal
guarantee within its own assumptions when one exists. Keep additional checks as
an author/experiment handoff unless execution is separately authorized; do not
rewrite results or silently run attacks during a language revision.

## 7. Interpretation Design

Match the artifact to an engineering question:

| Artifact | Question | Validation |
|---|---|---|
| t-SNE/UMAP | Are classes/stages separated in representation? | labels, repeats, quantitative separability |
| attention/heatmap | Where does the model assign weights or highlights, and do these reflect its predictive dependence? | a defined attribution target, perturbation/fidelity checks, process consistency, expert review |
| learned graph/group | Are interactions structurally plausible? | known topology, stability, alternative initialization |
| localization map | Where is the fault/anomaly? | region annotation or inspection evidence |
| frequency response | Which bands reflect condition changes? | signal/process analysis |

Use causal wording for a specified causal target supported by its identification assumptions, argument and study evidence. A physical intervention is one route, not a universal prerequisite: observational data can identify an effect under justified assumptions. Do not infer those assumptions from predictive accuracy or a directed graph alone. Where the evidence establishes only structural agreement or engineering plausibility, `consistent with` describes that result more accurately. A model-node attack or input deletion changes a computation; calling it an intervention does not by itself establish a physical process intervention. State the perturbation semantics and check whether out-of-distribution inputs explain an apparent attribution effect.

Separate the reference and scoring unit before interpreting a diagnostic number. P13 p.7 counts recovered directed relations for graph precision/recall/F1, while its subsequent table evaluates root locations; P16 p.6 separates a fault/quality-relevance decision from abnormal-link analysis. Graph-edge F1, fault-class F1 and root-location success are different quantities. Root-cause accuracy needs an independent origin reference and a defined unit, such as an event, component or variable; class labels alone may not supply it. An earliest measured response can be a declared localization proxy without being the physical initiating disturbance. For ranked candidates, state the candidate universe, k and event denominator; when several origins are possible, specify whether a hit means finding any or all reference origins. Score a two-level unit/variable search end to end as well as conditionally when that distinction governs the claim. Do not add a root-cause benchmark to a paper that claims only fault classification.

A confusion matrix can be useful when class-pair errors are scientifically important; it is not required for every classification paper. During evidence planning, prefer analysis that answers a central mechanism or engineering question. For an existing approved manuscript, preserve its figures and metrics: a constrained page budget or language review is not authorization to delete evidence. Propose any change to that scope for author confirmation.

Sensitivity and interpretation plots are result-dependent artifacts. Their curves, point clouds, heat maps, and error bars must be generated from traceable experimental outputs; a design brief or placeholder may be prepared before the data, but the visible result cannot be fabricated.

### Attribution Target, Reference And Aggregation

For an attribution result, identify the explained model quantity before naming
important variables: a selected class score, a probability and a combined
monitoring index answer different questions. State its output scale/link, the
background or reference data, and how absent coalition features are represented.
Background replacement in an explainer is not evidence of recovering missing
sensor measurements or of respecting process-variable dependence. The
[DeepExplainer](https://shap.readthedocs.io/en/stable/generated/shap.DeepExplainer.html)
and [KernelExplainer](https://shap.readthedocs.io/en/stable/generated/shap.KernelExplainer.html)
definitions clarify these technical roles; neither is a mandatory implementation.

Keep signed sample contributions separate from aggregate importance. A negative
contribution lowers the explained quantity relative to its reference; it is not
a negative fault probability or proof of a healthy variable. A signed mean can
cancel opposing contributions, whereas a mean absolute value measures their
magnitude over the stated population. A sum also depends on that population's
size. Specify which samples, classes and time positions enter the reduction;
do not compare unlike aggregations or backgrounds as one importance measure.
Check additive consistency in the declared output units, with the approximation's
tolerance. Applying a nonlinear probability conversion separately to each
contribution does not preserve their additive decomposition.

In an abstract or contribution, connect prediction to its explanation and the
engineering use; leave these settings in Methods and figure captions as needed.
P116 explains classifier outputs, while P117 explains a monitoring index. Neither
the largest attribution nor additive consistency alone establishes a physical
root cause. Retain valid model-level findings without requiring a new causal
study when no causal claim is made.

中文：先确定解释哪个模型输出、参考什么数据，再解释贡献的正负与汇总值。带符号均值、绝对值均值和求和不是同一量；样本级贡献也不直接证明变量异常或物理根因。摘要交代预测、解释及工程用途之间的联系，具体参考与汇总设置放在方法或图注，不机械增加限定语。

### Counterfactual Outputs

Select checks by the returned object's use. For a model explanation, define the
original input, requested class/score, evaluation model and permitted edits.
For a class-change claim, check that the requested class differs from the
original prediction. Target agreement under that model is a valid metric; it
does not independently verify a real fault label. Separate distance, number of changes and diversity
from target agreement. Report the candidate denominator when quoting a success
rate: agreement among accepted outputs is not agreement among all attempts.

If claiming physical feasibility or an actionable correction, specify immutable
and controllable variables, coordinate bounds, relevant joint relations, units,
context and tolerances. Evaluate the constraints actually claimed, using the
[physical-constraint guidance](#knowledge-and-physical-constraint-claims).
Coordinate clipping alone cannot establish an unencoded balance, and static
feasibility alone cannot establish dynamic reachability or intervention benefit.
Preserve justified analytical or observational evidence; a real plant trial is
not mandatory for a model-only explanation. Distinguish a proved empty feasible
target set from a heuristic failing to find a candidate.

For augmentation, trace permitted training measurements through generation and
acceptance into the downstream learner. Evaluate that learner on untouched real
units rather than using the generation model's target agreement as a utility
score. State what is retained at prediction: P62 explicitly returns generated
explanations, while P94 motivates generation for augmentation. No common name
settles that interface. Keep observed class-level trade-offs and avoid turning
generated fault examples into a demonstrated process-correction policy.

These checks address the manuscript's retained claim; they do not require a
counterfactual branch, physical trial or another experiment suite in ordinary
diagnosis papers, and they do not authorize changing results or running studies.

### Hypergraph Structure And Access

When the contribution depends on hyperedge grouping, compare the claimed
construction with a relevant alternative while keeping node identity, feature
inputs, training/selection access and output task interpretable. Match capacity
or cost where needed to isolate the claim; do not mandate a fixed ablation
suite. Report normalization, edge weights and self-contributions for an
operator-equivalence claim. Identical binary pairwise projections need not
give identical propagation, while a weighted graph can reproduce a particular
linear propagation matrix. Neither fact establishes diagnostic superiority.

For sample-node models, define which samples can share a neighborhood, whether
query/test batches influence construction, and what information is available at
the claimed decision time. Declared unlabeled transductive access can be valid;
it is not isolated-sample or necessarily causal streaming prediction. Rebuilding
an incidence structure does not establish online parameter learning. Evaluate
batch composition/order sensitivity only when needed for the claimed prediction
interface. Keep source-specific signed/directed conventions and unknown
implementation details in author checks instead of silently adopting an
unsigned formula or alleging leakage from the batch name alone.

### Knowledge And Physical-Constraint Claims

If the claimed benefit is physical consistency, define the tested equation or inequality, its variables/units, applicable conditions and tolerance. Evaluate its residual or violation at the claimed output and on the claimed evaluation domain; a smaller total training loss or better diagnostic score does not establish this property. A finite-weight penalty can trade off against other objectives. Even a zero residual at training points does not by itself prove satisfaction everywhere. For an exact construction or projection, check the relation it actually enforces and preserve a justified guarantee within that scope; empirical residual checks and mathematical guarantees are different evidence.

Check the coordinate system of that relation. If network variables are standardized or scaled, either transform the physical equation consistently or evaluate it after returning to physical units; a sum-to-one identity in scaled coordinates is not automatically a physical balance. For distance-based corrections, state the space and weighting of the distance: unequal scaling changes which feasible point is nearest. Satisfying selected equalities does not additionally guarantee nonnegative outputs or unencoded inequalities. Audit only constraints actually claimed, not an invented set of process laws.

For an iterative constrained layer, distinguish feasibility, distance optimality and prediction accuracy. A solved KKT system in a nonconvex problem does not generally certify the globally nearest feasible point; P60 author version v2 explicitly makes this distinction in Section 2. A finite iteration budget alone does not certify convergence. When relevant, ask for residual tolerance, failure handling and the actual differentiation path; compare against a post-training correction only if that isolates the claimed training benefit. These are author checks, not permission to run extra experiments or weaken a verified analytical construction.

For a knowledge-guided architecture without a physical-consistency claim, select evidence about its actual contribution, such as prediction quality with the specified structural information. Do not require a conservation-law experiment or redesign. If an uncertain prior is central, state its source, what is updated and which data are available for that update; examine prior misspecification only when it is part of the claim. Keep these as targeted author checks, not permission to alter results or launch experiments. For knowledge represented in latent space, establish the mapping before interpreting embedding-distance changes as physical-law compliance.

## 8. Metric Integrity

**What does “new fault” mean in this table?** P51 (TSMC: Systems), PDF pp.2–4 and 6–8, gives a known/unknown decision; P06 (TFS), pp.2–4 and 6–8, uses class descriptions for identifying named unseen faults; P131 (TCYB accepted version), pp.3–6, updates the classifier as labeled classes arrive. Three different questions follow.

1. *Reject or accept?* Declare classes withheld from training, which data set the rejection threshold, unknown detection versus false rejection of known classes, and known-class accuracy. Include a reject decision in the figure. An undifferentiated “unknown” output is not a diagnosis of each novel type.
2. *Which previously unseen type?* Declare the class descriptors available before testing and whether the candidate set contains unseen classes only or also seen classes. Use independent labeled test examples and report class-wise results. An attribute is class information, not a hidden training observation or a measured process variable. For few-shot instead, report genuinely acquired labeled support per target class or condition; test on disjoint queries.
3. *Can the model retain earlier classes after learning this one?* Identify when labels arrive, what past examples or model information are retained and what classes are eligible outputs at each step. Show old versus new class performance at successive updates. The ability to incorporate a **labeled** new fault later says nothing on its own about detection before it was labeled.

中文表头应写明是“已知/未知拒识”“已知名称、未见样本的类别识别”还是“有标签新类的增量学习”。变量分布变了也未必是类别变了。不能给三张不同任务的表套同一个“未知故障准确率”。

Define:

- unit of evaluation;
- positive class;
- averaging method;
- class support;
- threshold selection;
- metric direction;
- repeated-run aggregation.

For weighted metrics, verify:

\[
M_{\mathrm{weighted}}=\frac{\sum_k n_k M_k}{\sum_k n_k}.
\]

Do not assume class-wise F1 averages reproduce micro-F1 or accuracy.

Distinguish nonlinear metric recomputation from checks that survive averaging:
fixed class-support weights preserve the outer weighted sum, and full
single-label support-weighted recall equals accuracy under matched scoring
definitions. Use the [scoped run-aggregation checks](journal-migration-and-completeness.md#run-aggregation-identities)
before accepting a mismatch or proposing a numerical correction.

Separate metric support weights from fitting coefficients and sampling. For a
declared fixed-denominator expected loss with class draw probabilities `q_k`,
class loss weights `w_k` and class-conditional mean losses, contributions are
proportional to `q_k * w_k` times those means. Changing both the sampler and the
loss weights changes this objective; it is not automatically an error or a
second correction that must be removed. Check the implemented reduction and
normalization, especially when a minibatch denominator also depends on weights.
Do not impose weights summing to one as a universal requirement. Determine class
counts and any chosen weighting rule from permitted fitting/selection resources,
not final-evaluation labels.

Check where a factor enters the implemented objective. Multiplying a true-class
cross-entropy term and shifting logits inside the logarithm are different
computations; a later pseudo-label adjustment is another use, as in P18. P96
separates a class factor from a logit margin. When a source algorithm and equation
disagree, as in P97 Table 1 versus Eqs.(35)-(36), retain the conflict rather than
copying one as an established recipe. For the supplied single-sample weighted
loss, dividing by sample count or by the sum of its weights also gives different
scales; a weight-sum reduction cancels that sample's positive class factor.
This arithmetic does not prove that reweighting has no effect in general.

A prediction-dependent coefficient needs a computation-graph check as well as
a forward formula. Record whether gradients pass through its construction,
whether it is detached for the update, and when any count/score statistics are
refreshed. Identical coefficient values can yield different training gradients;
freezing a separate component's weights does not by itself cut its input path.
Use the [synthetic product-rule check](terminology-decisions.md#weight-roles-and-class-decisions)
to explain this distinction, not to assert a source paper's implementation.
Retain a verified differentiable or detached design; unresolved details belong
in the implementation handoff, not an invented rerun or an automatic flaw claim.

For feature scaling, record whether a coefficient acts before or after a mapping
or discriminator, as in the different P98/P44 interfaces. With `phi(v)=v^2`,
`phi(3*2)=36` but `3*phi(2)=12`; a valid homogeneous-map equivalence should still
be retained when it applies. A mean coefficient of one does not generally keep
feature means or kernel geometry unchanged. Inspect the actual normalization,
mapping, count source and prediction path before interpreting an alignment
effect. This synthetic check neither identifies a source's kernel nor validates
its reported alignment or minority-class gains, and does not require relocating
the weight or rerunning an otherwise valid study.

A support-weighted F1 gives larger classes larger aggregation weights; it does
not establish a class-weighted training loss or equal attention to rare faults.
Use class-wise and/or macro results when the claim concerns minority outcomes,
and a defined cost evaluation for operational-cost claims. Preserve the actual
evaluation population rather than silently balancing the test set. A valid
balanced test can answer an equal-class question, but is not automatically an
estimate under production prevalence. Report mixed outcomes directly: improved
weighted F1 and reduced macro F1 are compatible findings, not grounds for
changing either number or claiming universal class improvement.

For zero-shot evaluation, record the classes supplying real labeled training
measurements, the semantic resources, generated features and any unlabeled target
pool separately. IDs on generated examples do not create real unseen-class
annotations. Check both the test examples and the allowed prediction labels:
unseen-only evaluation and a seen/unseen candidate union answer different
questions. If reporting the seen/unseen harmonic mean, define the aggregation
for `S` and `U` and compute `H = 2*S*U/(S+U)` on the same scale, with a stated
zero-denominator convention; an arithmetic mean is another statistic. Report
both components when their trade-off matters. Do not invent a joint-class
experiment or impose its metric on a study that only tests unseen candidates.
Document semantic construction/review and fitting/selection access; declared
unlabeled target adaptation is distinct from using target ground truth to choose
the model. Generated-feature realism, novelty and diagnostic usefulness require
their actual evidence, not merely an attribute-consistency loss name.

Check a metric's formula, implementation, scale and better/worse direction rather than copying its name from a reference paper. In generation studies, a discriminator's accuracy near chance has a different interpretation from diagnostic classification accuracy; establish the discriminator's data balance and held-out evaluation before interpreting indistinguishability. A generation-utility predictor must use the declared synthetic/real training arrangement and an untouched real test set. Visual overlap alone does not establish generation quality or privacy.

Also identify the discrimination target. In P70, it is source versus target domain; in P71/P72's generation definitions, it is real versus generated input. Low domain discrimination can reflect confusion or a weak discriminator, not automatically useful class-conditional alignment; it is not a generation-fidelity score. A low GAN training loss or near-chance real/generated score does not establish convergence, diversity or diagnostic improvement. Evaluate the actual retained detection/classification path. If detection optimizes a latent input at prediction time (P71), include that work when making a latency claim; augmentation-only generation cost belongs to its actual training/generation phase.

Plan repetitions before the principal comparison according to the sources of randomness, independent run/event/condition units, uncertainty needed for the claim, and available budget. Separate training-seed variation from variation across independent data units. Repeated deterministic calls on fixed data add no independent evidence; repeatedly slicing one sequence does not create independent runs. A pilot or best seed alone cannot establish stable superiority. Contribution tracks and journal tiers do not set reliability thresholds or a universal repetition count. Reuse existing run-level evidence and report actual n, selection rules, and appropriately constructed uncertainty using [the repetition-reporting guidance](journal-migration-and-completeness.md#report-actual-repetitions).

Lock the aggregation and comparison unit along with the metric. Mean run-wise scores, metrics from pooled predictions and a single representative run answer different questions; numerical disagreement alone does not make one erroneous. Retain matched split/run/block identifiers when a comparison is paired, rather than reconstructing difference uncertainty from separate mean +/- SD columns. A seed-based interval on a fixed test set concerns that declared source of variation, not a new plant/site population. Use [the same reporting guidance](journal-migration-and-completeness.md#report-actual-repetitions) before proposing a correction, inferential claim or figure conversion; reading these checks does not authorize changing results or rerunning experiments.

For a claimed improvement in learned temporal slowness, audit feature scale and the time axis. If `z_new(t) = c z_old(t)`, its unnormalized squared first-difference energy scales by `c^2` even though the trajectory has only changed amplitude. Check normalization or noncollapse constraints, sampling intervals, feature dimensions and the aggregation before comparing scores; a first difference per sample is not a derivative per physical unit time when intervals differ. Classical SFA constrains the representation to exclude trivial constant solutions, whereas a deep model may encourage the corresponding properties with soft penalties. Report the actual objective and separately evaluate the retained prediction or monitoring claim. Do not prescribe a new SFA experiment for a model that only claims ordinary trend smoothing.

For regression outputs, follow the [target-coordinate and metric check](terminology-decisions.md#regression-errors-and-target-coordinates)
when interpreting scaled errors, R2 or a composite over several quality targets.
It supplements the existing unit/aggregation checks; it neither prescribes a
metric set nor authorizes changing results or the target transformation.

### Forecasting And Life Evaluation

Record the forecast origin, latest available observations, target quantities,
horizons and issue times. Evaluate the declared rollout: supplying true earlier
targets during training is not the same as using them during a multistep test
rollout. Actual future measurements are unavailable to a claimed current-time
forecast; genuinely known future operating plans can be allowed exogenous
inputs when stated. Fit preprocessing using permitted data. Audit overlapping
input/target times rather than forbidding all shared historical context.
Chronological evaluation on an existing asset and prediction on held-out assets
answer different questions; neither split is universally mandatory for the other.

For life estimates, record the endpoint definition, time/cycle units, life-label
cap or scaling and the evaluated reference. Constructing historical supervised
targets from known end times is legitimate; feeding those outcomes into a
declared unknown-future prediction is not. Do not assign an unobserved failure
time merely because recording ended. Identify whether errors are aggregated
over windows, trajectory endpoints, assets or horizons; pooled and equal-asset
averages can give different results. A point estimate or small RMSE does not
establish a calibrated interval, and a capped-label error need not equal error
on uncapped remaining life. P45/P81 support the target distinctions, not one
mandatory cap, sampling clock or universal evaluation formula.

If future trajectories drive an alarm (P95), separately evaluate the stated
conversion rule and event matching at actual issue times. Prediction horizon,
execution latency and measured warning lead are distinct. Reduced average
trajectory RMSE can coexist with worse long-horizon error or unchanged event
F1; retain the actual trade-off instead of implying improved warning or RUL.
Choose timing, missed-event or false-alarm evidence only for those claims; the
[continuous-monitoring rules](#continuous-monitoring-what-is-scored-and-when)
do not replace a defined forecast target or authorize additional experiments.

### Output Prediction Intervals

Use this route for claimed interval or predictive-distribution outputs, not as
a mandatory extension of point prediction. Define the target observation,
issue time, input cutoff, units, nominal level and endpoint construction.
Record what model/noise variation is represented and which approximation is
used. Keep fitting, any actual calibration or threshold selection, and held-out
evaluation separate; do not invent a calibration set the study did not use.

For a scalar interval, empirical coverage counts measured targets between the
declared endpoints. Report its denominator and evaluate width on the same
targets and scale. State any normalization reference; widths with incompatible
normalizations are not directly comparable. A very wide interval can cover
many targets without being useful. P104 pp.5-6 supplies a scoped coverage/width
example, not a universal formula or a requirement to copy all its metrics.

Match a reliability claim to its population. Overall coverage can conceal poor
coverage in a minority condition; where condition-level reliability is claimed,
retain the relevant breakdown and its sample support. Individual-variable or
horizon coverage does not by itself establish simultaneous coverage of a vector
or trajectory. Keep dependent time points and independent production units
distinct when estimating uncertainty in measured coverage. The nominal level,
a finite test fraction and a verified conditional guarantee are different claims.

If bounds drive a warning or control action, define that rule and evaluate its
actual decisions. Coverage alone is not false-alarm performance or operational
safety. Trace the output-to-decision connection rather than adding another
fusion module to the overview. These checks authorize neither new experiments
nor changes to accepted results; [predictive-quantity guidance](terminology-decisions.md#predictive-outputs-and-intervals)
and [repetition reporting](journal-migration-and-completeness.md#report-actual-repetitions)
address different uncertainty targets.

### Adaptive State, Feedback And Retention

For a source-only domain-generalization claim, trace training, preprocessing
fitting and configuration/checkpoint selection to the declared source data.
P99 p.7 uses a source-domain validation subset; this is an example, not a required
split or permission to invent validation for a completed study. The frozen
predictor still receives new measurements. A deterministic transform confined
to its current input window differs from replacing stored BN statistics using
the full unlabeled target pool. The latter is target-informed fitting even if
trainable weights remain fixed; it can support a separately declared adaptive
or hybrid comparison rather than a pure source-only result. Retain the actual
access profile and matched comparison role instead of deleting legitimate
target access, changing results or inventing a rerun. Report held-out conditions
and any class-space changes separately, with per-condition trade-offs when
relevant; do not infer unseen-fault rejection from condition novelty.

For source-free adaptation, record access by phase: source-model fitting, target
adaptation and final prediction/scoring. Source files elsewhere in a benchmark
project do not themselves violate an adaptation-stage restriction; inspect what
the adaptation loader, loss and selection procedure actually consume. List
provided checkpoints, class references, statistics and any replay contents by
their origin rather than assuming all model-retained information is raw data.
Target-derived pseudolabel buffers reuse those target acquisitions. Distinguish
allowed unlabeled target-pool adaptation from target-label-driven model or
threshold selection; the latter changes the independence and supervision account
even when labels never enter a gradient. Do not repair the prose by inventing an
unperformed validation split or changing results.

A frozen source model is a useful reference for the effect of adaptation.
Compare other adapters under the declared information access for matched claims;
a source-data-dependent method may remain a clearly labeled contextual reference,
not a source-free comparator. State whether the target batch is visible before
classification or predictions precede sequential feedback. Claims about future
samples, unseen fault classes, deployment or formal privacy need their own
evidence, not merely the source-free setting. Keep these records in experimental
settings and author checks rather than loading every boundary into the abstract.

For a central adaptation claim, record the object that changes, its update trigger, permitted observations/labels and the order of prediction, scoring and update. Include resets or persistence between domains, tasks and independent runs. Batch access can be legitimate when declared: P05 adjusts semantic references from a target test set without fitting network weights. That evaluation should be compared under matching target-data access, rather than described as a causal real-time stream merely because it uses no target labels. Conversely, a truly sequential method should retain the predictions made before later feedback or updates.

Inspect side information used to trigger adaptation. P64 assumes an operator supplies mode-switch timing; this is different from detecting switches from unlabeled measurements. Threshold updates and network updates may follow different rules. When a threshold should be computed from past accepted values, preserve decision-before-update and any freeze/exclusion rule; computing it with the current anomaly can alter the alarm being evaluated. Do not convert an adaptive threshold into proof of learned fault representations.

If earlier capability is part of the claim, compare it before and after adaptation alongside performance on the new condition. Improved current-condition accuracy alone does not demonstrate reduced forgetting. Report the actual reference and retention quantity; an explicit regularizer is a design intended to retain knowledge, not a guarantee that forgetting has been eliminated. Retain a mixed adaptation/retention result when it occurs.

Specify the scope of replay-free or data-access statements: past target examples, source examples, feature buffers, generated examples and saved model parameters are different resources. P65 retains source data despite not replaying past target instances; P64 caches features. Neither statement alone establishes data privacy or the absence of all historical information. Select additional memory, update-cost or recovery analyses only when needed for the paper's claim.

### Selection Outputs And Resource Claims

For parameter pruning, record the selected parameter set, mask/removal rule,
remaining nonzeros and retained prediction graph. Count stored parameter slots
and bytes separately: zeroed entries can remain in dense storage and dense
execution. If the pruned copy exists only during fitting, evaluate its training
contribution and the actual predictor rather than assigning its sparsity to
deployment. Require a matched timing boundary and measured runtime only for
runtime claims, not merely to report a verified masking operation. Range clipping
and an input-gradient penalty are different computations, even when a source
uses inconsistent terminology; resolve that source note before borrowing a name.

If several variants coexist, distinguish the selected variant's cost from the
resident model collection: include stored weights, masks/indices and any routing
state in the memory claim at issue. P85 selects among prepared instances; P86
explicitly addresses sparse-index overhead. Neither makes storage free. Separate
analytical/simulated costs from timing on the actual backend, and identify how
candidate accuracy estimates were obtained before using them in selection. A
constraint on an estimated accuracy profile is not a per-sample correctness
guarantee. These checks do not require a hardware trial for a count-only claim.

For a feature/sensor-selection claim, identify the candidate objects, ranking or selection rule, retained output and its use in the predictor. A positive weighting of all inputs does not itself delete a feature, even if the source calls its layer feature selection. For explicit subsets, trace retained descriptors back to required raw measurements and preprocessing. Permit computation of only selected descriptors when the actual dependencies support it; do not assume the complete original feature pipeline must always run.

State which data fit the selector, label transformations, subset size and stopping
rule. Supervised selection is part of model fitting, so final-test labels used to
choose a subset also influence the reported predictor. Describe the permitted
fitting and model-selection data actually used: a training-only rule, a predefined
setting, documented validation-based selection or declared unlabeled target-pool
fitting can have different legitimate roles. Do not invent an unperformed split
or rewrite target fitting as source-only selection; retrospective renaming of a
selected final test does not restore independence. Independent selection stability
is relevant when stability is claimed, not mandatory for every grammar revision.

Report resource savings at the measured level: descriptor count, required measurement channels, prediction latency or another stated quantity. A reduced descriptor count alone establishes none of the others. If the deployed computation demonstrably reads only two sensors, retain that reduced-input result; claiming that the plant can remove hardware or reduce maintenance costs additionally requires evidence about its other sensing and control uses. Learned ranks or counterfactual changes in a classifier do not alone identify physical fault causes.

For attention-cost analysis, record query count, key/value count, embedding widths and any later concatenation. A score array has `n_query * n_key` entries; its weighted output may be smaller while the downstream representation retains all value tokens (P74). That entry count is neither a complete FLOP count nor measured runtime. Trace projections, normalization, later layers, memory layout and any actually skipped work when those affect the claim. Dense zeroing and a dimension-reduced execution graph have different cost implications. If a converted graph is claimed to be exactly equivalent, check inference-mode statistics and activation placement against the original graph before comparing resources; a faster nonequivalent graph may be a valid approximation, but needs that description and its task evaluation.

For a head-count comparison, record per-head widths, total concatenated width,
projection sizes and all changed operations. Holding total width fixed and holding
per-head width fixed define different comparisons; neither automatically gives
equal parameters or runtime. State the actual control rather than silently
resizing it to make the result fairer. A matched single-head comparison can test
the stated task benefit, but does not prove that heads identify independent
physical factors. Additional controls are needed only for the stronger retained
claim, and their design does not authorize rerunning experiments.

### Multilabel And Compound-Fault Decisions

Use this check when several labels can apply to one sample or when the claim concerns identifying a complete compound fault. Distinguish scores/rankings, thresholded label indicators and the final fault set. Document threshold selection and the encoding of normal operation; do not silently impose an all-zero convention on a study with a separate normal label or detector. Local mutually exclusive classifiers can still yield a multilabel final decision through a defined combination rule (P37/P39).

Per-label errors and exact recovery of the full set are not interchangeable. For a binary `N`-sample by `L`-label target, Hamming loss normally averages incorrect entries over `N*L`; exact-set accuracy counts samples whose entire label vector is correct. State the actual definitions rather than copying a metric name. A reduction in the former need not improve the latter, and many absent labels can inflate entrywise accuracy. P40 p.5 reports both label-averaged metrics and zero-one loss, but refers its formulas elsewhere; this source supports distinguishing evaluation roles, not importing an uninspected implementation.

Select metrics for the claim, not a compulsory list. When complete combination identification is central, evaluate complete sets alongside the relevant label-wise evidence; when the task only ranks candidate faults, retain that narrower output scope. Report the treatment of empty sets and averaging where it changes a metric. Preserve valid composite-class evaluation when that is the actual task; do not require a multilabel redesign solely to match other papers. These checks can often be made from existing predictions and labels without retraining, subject to the author's authorization.

### Continuous Monitoring: What Is Scored And When

When the problem is incipient or weak faults, establish the [severity/observability setting](problem-first-classification.md#weak-fault-signatures-and-early-detection) separately from this timing evaluation. An amplitude/noise comparison and an alarm-delay comparison support different claims.

Use this branch only for a claim about a time sequence, fault interval or alarm. Identify the target timestamp and prediction unit before interpreting a metric. A window labeled positive when it contains any anomalous observation is a window-level target; its classification score does not establish pointwise localization or onset accuracy. State any verified rule mapping overlapping window outputs to point scores and evaluate that output at its actual granularity.

Pointwise, point-adjusted and event-level scores answer different questions. In one common point-adjustment rule, a single hit inside a labeled anomaly interval makes all its points count as detected. This changes the scoring outcome, not the alarms actually emitted. Such F1 can hide late or sparse detection and weights long intervals differently from an event-level recall. P07 uses that adjustment, whereas P22 explicitly omits it for point-level evaluation; see the [passage notes](published-evidence.md). Describe the chosen rule and compare methods under that same rule rather than imposing one published convention or relabeling an adjusted score as timely warning. If raw and adjusted rankings differ, report the trade-off relevant to the stated objective.

For a timing claim, separate the time represented by the input, the time all required information becomes available, model computation, and the first emitted alarm. A centered window with future observations is delayed analysis of its center even when its forward pass is fast. Derive detection delay from unadjusted alarm times and an identified onset reference; report missed events separately rather than silently excluding them. For a bounded follow-up using existing traces, calculate per-event first-alarm delay alongside detected/total events. False-positive observations, false alarm episodes and alarms per operating hour have different denominators; name the one used. Do not require these additional metrics for a paper that only makes an accurately scoped window-classification claim.

### Scores, Probabilities And Rejection Decisions

For a claimed fuzzy-rule capability, inspect the input domain, membership
functions, rule combination, consequent output and final decision separately.
Ablate or inspect the specific rule-learning/consistency operation when it is
central to the claim; a rule count alone does not establish interpretability or
prediction improvement. Preserve an evidenced physical/linguistic interpretation
where the input meanings and rules support it, and distinguish that evidence
from a numerical head operating on learned coordinates. Evaluate quality error
for a quality estimate and class/decision metrics for a diagnostic output. When
the claimed benefit varies across operating conditions, retain both the aggregate
gain and the conditions where performance worsens. Calibration tests concern
an output given a probability interpretation, not every rule activation.

Use this check for a claimed confidence, uncertainty or rejection capability, not as an extra experiment suite for every fuzzy model or classifier. First follow the quantity from its definition to its consumer: a feature weight, class probability, uncertainty score and thresholded rejection have different evidence needs.

| Claim | Relevant check |
|---|---|
| weights improve feature combination | isolate the weighting operation with matched inputs and inspect the task outcome; unit-sum weights alone do not measure reliability |
| predicted probabilities reflect correctness frequencies | compare predictions with held-out outcomes over the stated population; classification accuracy alone does not establish calibration |
| a score distinguishes known from unknown inputs | evaluate the declared known/unknown sets and score direction; ranking performance does not establish a useful fixed threshold or calibrated probabilities |
| a rejection rule is useful at an operating point | report known-class errors including false rejection, unknown rejection, and threshold selection without held-out test labels; an aggregate depends on the known/unknown mixture |
| abstaining improves accepted predictions | report both the fraction retained and errors among retained predictions, with rejected samples accounted for separately |

For classifier-logit energy `E(z) = -T log sum_c exp(z_c/T)` with fixed positive `T`, adding the same constant `a` to every class logit leaves softmax probabilities unchanged but changes energy to `E(z)-a`. This algebraic check shows why the score is not itself a probability and why a threshold is not portable merely because class probabilities match. Verify score sign and range against the actual implementation; do not replace a disputed sign or threshold by guessing. P18 and P51 use related base definitions for different purposes, as recorded in [the terminology bank](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope).

For a global constant shared by all samples, changing a threshold `t` to `t-a`
preserves `E>t` decisions and score ordering. A purely equivalent notation change
does not itself require a new training run. An input-dependent common offset
`a(x)` still preserves each sample's softmax but can change energy ordering;
one global threshold correction is not generally equivalent. Keep ranking
metrics distinct from a frozen operating point: a uniform score translation can
preserve the former while an untransformed threshold changes decisions. Evaluate
the actual score/threshold pair, not the name energy or unchanged class accuracy.

Keep the proposed evaluation proportional to the retained claim. If a model only learns feature perturbations and outputs known fault labels, evaluate its stated condition-generalization task without inventing a rejection head. If an uncertainty estimate does drive rejection, the chain `estimate -> decision -> measured outcome` should appear consistently in the overview, contributions and results. Designing these checks does not authorize running new experiments or changing recorded outcomes.

For a Dirichlet class-evidence output, reduced uncertainty mass is a change in a model quantity, not an error-rate measurement. Probability calibration evaluates the stated probabilities against outcomes; calibration of an error-probability score would target that different event. Neither follows merely from threshold selection on separate calibration data. Equal class-probability means can accompany different concentration, so preserve both the score definition and the measured decision outcome before describing a reliability improvement. Use the [quantity check](terminology-decisions.md#evidential-classification-quantities) without requiring every uncertainty score to be an error probability.

## 9. Consistency Ledger

Maintain one ledger for confirmed results:

| Case | Split/version | Metric | Main table | Ablation | Figure | Abstract/Conclusion |
|---|---|---|---|---|---|---|

Update prose only from the ledger. Reused results from the same runs must agree across artifacts, allowing declared rounding and aggregation differences. Independent reruns under the same setting can differ; record the run population and do not force numerical equality or choose whichever value is more favorable. A changed split, configuration or metric must also be identified.

Audit comparative quantifiers as well as arithmetic. `Highest weighted F1`, `highest F1 for every class`, and `better than reference B on selected classes` require different cells. State the metric, comparison set and aggregation level before using `all`, `consistently` or `best`. An aggregate lead does not establish class-wise dominance, and a lower-ranked comparison does not by itself reveal which representation it failed to learn. Keep confirmed outcomes direct and distinguish a mechanism explanation from a measured attribution.

Link each confirmed result to a `split_id`, `run_id`, metric implementation, and source artifact whenever available. Structured entry may be automated; Abstract, Results, Discussion, and Conclusion must still be rewritten from the verified result pattern.

## 10. Claim Wording By Evidence Status

When a reference exists only for some times, events, classes or components, use [the four worked reference-availability decisions](when-the-reference-is-missing.md). A recorded input, a hidden-but-retained measurement, a fault label and a physical initiating cause are not interchangeable test targets.

- `verified`: direct conclusion within tested scope;
- `available but unchecked`: descriptive wording, no strong comparison;
- `inconsistent`: no conclusion until corrected;
- `planned`: identify as planned in an internal plan or an explicitly prospective/future-work passage, never as a completed result;
- `missing`: remove or weaken the claim.

## 11. Experiment-Owner Handoff

Use three short sections:

1. values or artifacts that conflict;
2. missing information required for reproducibility;
3. missing experiment required for a retained claim.

For each item include location, current value, conflicting value or missing field, and requested correction. Do not send a generic reproducibility checklist when only two concrete errors exist.

Preserve author-approved table fonts, widths, grouping, and float order during handoff. A large table should not be made unreadable to solve page composition; revise its evidence density or move secondary detail instead.

## Check the support of each comparison

For a paired evaluation, retain case identifiers and report both directions of a decision change at the fixed operating point. Separately test whether probability loss, ranking or calibration changed. For intermittent observations, compare cases that share the same cutoff and actual opportunities to observe a change. Check how many independent events contributed. Shared endpoints can inflate apparent persistence. Repeat the comparison on disjoint intervals and report how eligibility changed. If the usable cases change, a difference between summaries also reflects selection.

For a nominal capacity limit, record the realized width after clipping by available inputs. A sensitivity plot can contain several labels for the same operating point. For independent repeats, count distinct runs. In a timing study, report the acquisition clock, arrival clock and timer boundaries. Describe training hardware separately from the inference device, and identify whether buffering, transfer and decoding enter the measurement. A simulation can establish feasibility under specified assumptions without measuring latency on a device.

同一对照跨稿复用时，追到划分、输入、配置、预测文件及聚合方法。发现同值先核对条件，不能据此断定有误。出现方向反转时，先在同一版本复算整行，再决定能否保留原解释。见[对照与反例](rigor-and-handoff.md#revision-decisions)。

## Match the target time before interpreting overlap

A delay can change both the available input and the reference used for scoring. When comparing two decisions, hold the reference time fixed. If the question concerns the first frame recorded after an interruption, use its annotation. If the question concerns an end-of-interval decision, name that endpoint. A source timestamp alone cannot identify the first packet received. Agreement between two annotations measures how much the reference changed. Measuring model performance requires predictions from admissible inputs.

For nonempty regions A and B, let q be the smaller area divided by the larger area. Intersection over union cannot exceed q, since the intersection cannot exceed the smaller area and the union contains the larger one. Split the loss as

> 1 − IoU = (1 − q) + (q − IoU).

The first term is unavoidable given the two areas. The second measures the remaining shortfall from containment. Shape, position, registration and annotation can all affect it. Neither term identifies a physical cause. For concentric regions where one contains the other, the second term vanishes even when IoU is low. Two disjoint regions of equal area give the opposite case. Use a separate convention for empty masks.

When comparing delays, compute paired differences of both terms over the same examples. A component of a difference can exceed the total when the other component has the opposite sign. Report the signed contrasts. For overlapping windows, compare window and episode averages, state the episode rule and check whether one episode crosses the split. If an episode also appears in training, do not describe it as an unseen event.

**核对示例。** 检查涂层缺陷时，同心斑块向外扩展也会降低交并比。先核对两张图是否对应同一判定时刻，再分开报告面积约束与剩余差异。若主张位置移动，还需配准和位移证据。若原文只报告重叠程度，保留原结论即可。画面上突出两块区域时，注明哪一块是预测，哪一块是参照，以及各自时刻。不能让读者把两张历史标注当成模型预测与真值。
