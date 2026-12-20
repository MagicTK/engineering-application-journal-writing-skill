# Context-Sensitive Terminology Decisions

Use this alongside the [terminology bank](engineering-application-terminology-bank.md), not as a replacement dictionary. Published use establishes that a term can be legitimate; it does not establish that it describes this manuscript's object. Source IDs refer to the [published evidence index](published-evidence.md). Author preferences belong in the individual manuscript's terminology map.

## Decision Procedure

For multimodal studies, consult the [task map and writing examples](multimodal-learning.md) and [bilingual terminology table](multimodal-terms.md). Identify the input that disappeared, the time interval, the available supervision and the independent sample budget.

1. Identify the referent: physical quantity, acquired observation, sample, latent feature, condition, learned state, or model operation.
2. Inspect the sentence, the definition/equation, and its recipient. Do not infer an operation from a module name alone.
3. Check comparable published contexts. Search exact phrases and inflections, excluding references and quoted titles; inspect whether a match is a noun, verb or citation.
4. Classify the decision: correct; correct but needs definition; author preference; ambiguous; scientifically inconsistent; evidence unavailable.
5. Propose a local clause-level change only if needed, with source/page and rationale. Never run global substitution on these entries.

No search hit means **not found in this searched corpus**, not ungrammatical or forbidden. Search frequency is not a measure of scientific correctness. The optional terminology audit script only finds candidates for human review.

For general names of mechanisms, modules, methods or operations, follow the
[two-source admission and separate Chinese check](engineering-application-terminology-bank.md#0-admit-names-not-search-counts).
One source may establish its own defined name, not a general category. Preserve
attribution, author-proposed identities and accurate plain descriptions. A
familiar head word does not validate every compounded qualifier.

## Objects And Data Units

**What warrants changing a word?** Use three different editorial actions. *Keep* `records` in “sensor and inspection records were linked by batch identifier”: the objects are log entries. *Replace* it in “the model was tested on 80 records” with `80 batches` only when the test unit and count are verified. *Query* “80 independent samples” when the author has counted windows cut from an unknown number of batches: ask what was split and counted. The same distinction applies to the verb: a classifier that predicts a labeled fault type does not thereby *locate* its source. Preserve an author's preferred phrasing when both alternatives identify the same object; reserve “incorrect” for a mismatch in meaning.

| Choice | Use when | Do not imply |
|---|---|---|
| process variable / measured variable | temperature, pressure, flow or another measured/controlled quantity | that a latent embedding is a physical variable |
| quality variable | a measured target describing product or process quality | that every label is a continuous quality measurement |
| feature / feature representation | an input descriptor or a learned representation; specify which if material | that the operation changes the measured variable itself |
| channel | a tensor/model axis, after mapping it to variables or signals | one channel equals one variable in every model |
| sample | the unit supplied to learning or evaluation, explicitly defined as a window, plate, batch, cycle or other object | a database row necessarily equals one statistically independent sample |
| instance / bag (in multi-instance learning) | a defined member representation and the collection supplied to a bag-level learner; instances may be points, subsequences or learned features | an internal instance necessarily equals an independently acquired or individually labeled production sample; bag supervision necessarily supports fine localization |
| observation / measurement | an acquired value, vector or observation event | one observation always has the same unit as one sample |
| record | an actual log/database record when describing storage, linkage or acquisition | a preferred synonym for a training sample |
| attribute | a registered product statistic, semantic descriptor, graph-node attribute, or metadata field, as defined in the study | a default replacement for measured process variables |

For process-model training counts, prefer `training samples` and `test samples`. Use `development set` only if it really denotes a training/selection pool, and explain its partition. Do not rename a training set to imply an unperformed validation step. Do not replace `records` before determining whether rows and samples differ.

P05-P06 and P29 use semantic attributes for zero-shot fault categories; P20 uses graph-node attributes. P29 explicitly separates structured fault descriptors from sensor measurements and their textualized representations. These uses are compatible with preferring `process variables` for physical measurements. The word `attribute` as a verb in an explanation is unrelated to that decision.

### Instruments, process variables, and recorded attributes

Read an instrument tag against the plant's variable list. Ruiz-Cárcel et al. list mass flow, density, and temperature at the riser outlet under one tag. Even the tag and unit together can identify several fields. Table 1 lists both the pressure at the top of the riser and the base-to-top pressure difference under PT408, both in MPa. Report the physical quantity and location, including the two measurement points and their order when a field is a pressure difference. Count instruments and variables separately. [Control Engineering Practice, §2.1 and Table 1, entries 3 and 6](https://doi.org/10.1016/j.conengprac.2015.04.012)

In a specification-dependent production table, an *attribute* can be a statistic calculated from a process variable for one product. Ren et al. describe each plate sample through time-aggregated sensor statistics. In a new dataset, record which statistic and aggregation interval define the field. For example, the mean and maximum pressure over a cycle would be two attributes of the same process variable. Check the product specification before counting missing values. An expected statistic can lack a value, and a different specification can omit that statistic altogether. [IEEE Transactions on Industrial Informatics, §IV-A, Fig. 3](https://doi.org/10.1109/TII.2025.3611706)

When reporting a missing fraction, specify whether one entry represents a sensor reading or a summary over an interval. Zhang et al. estimate missing measurements in sampled energy-network data. In a table of product summaries, a recorded mean establishes that the mean is available. To determine how many readings contributed, check the underlying records, a saved count, or a reporting rule that guarantees a particular count. If the table contains only the summary and its availability flag, reading-level coverage may remain unknown. [IEEE Transactions on Automation Science and Engineering, pp. 3576–3578](https://doi.org/10.1109/TASE.2023.3281394) · [Fictional reading check](../evals/reviews/measurement-fields-and-window-counts.md)

### Measured and manipulated variables

Use *process variables* for a collection that includes both measurements and control inputs. A *measured variable* records the observed process quantity. A *manipulated variable* is an input adjusted to control the process. A *controlled variable* is the quantity the controller seeks to regulate. The same measurement can serve as the controlled variable in a feedback loop. Capaci et al. list the measured D-feed rate and its associated manipulated input separately in one loop. [Quality Engineering, Table 1](https://doi.org/10.1080/08982112.2018.1461905)

Read the unit for each field from the documentation for the data release. In the original Tennessee Eastman model, the numerical command uses a 0–100 scale. The corresponding limits in the manipulated-variable table have engineering units. The measured D-feed flow has its own entry in the measurement table. These three fields describe the command, its physical range, and the measured flow. [Computers & Chemical Engineering, Tables 3–4 and the note to Table 3](https://doi.org/10.1016/0098-1354(93)80018-I)

### Product targets, measured values, and model inputs

A product target gives the specified value of a quantity. A measurement records a value obtained from an instrument. Huang et al. distinguish the specified final strip thickness from the exit thickness measured by an X-ray gauge. Chen et al. distinguish the target coiling temperature from strip temperatures measured along the cooling line. Use *setpoint* when the process documentation identifies a reference supplied to a controller. A product specification alone establishes a target value. [Huang et al., §1, Eq. 10 and §4](https://doi.org/10.3390/act13100415) · [Chen et al., §2.1 and Fig. 1](https://doi.org/10.2355/isijinternational.ISIJINT-2019-104)

When a classifier receives several kinds of production information, describe the collection as *input variables* and name the fields that matter for the decision. For example, a furnace record may supply a temperature setpoint and an average measured temperature as inputs, while a separate inspection supplies the class label. An average stored in one row can summarize many readings. A claim about the sampling interval or within-product changes requires the corresponding acquisition times or ordered readings.

### Describing an imposed fault and the measured response

In a test-rig study, identify how the experimenters introduced the fault and which signals the diagnostic model received. Ruiz-Cárcel et al. gradually closed valve VC404 to impose a separator inlet blockage. They recorded the valve opening to describe the intervention and monitored its effect using process measurements, including the pressure difference across the valve. When reporting detection delay, specify the event used as the time origin. The authors used the first manipulation to seed this fault. [Control Engineering Practice, §§3.2–3.3 and Figs. 6–7](https://doi.org/10.1016/j.conengprac.2015.04.012)

A constant actuator setting establishes how the rig was operated over an interval. To describe the measured response as *settled*, identify the relevant signal and criterion, or cite a separately documented stability flag. In the hydraulic test-rig data of Helwig et al., each cycle has four component-condition annotations and a separate flag recording whether the rig had settled or might still be in transition. State how transition intervals enter the evaluation when the aim is early detection or diagnosis during settled operation. [Hydraulic test-rig dataset, variable information and profile column 5](https://doi.org/10.24432/C5CW21) · [Fictional rotor example](../evals/reviews/imposed-fault-and-settling.md)

### What was repeated?

A trajectory contains successive observations from one process realization and can supply many windows. Check the data dictionary before counting trajectories by a column called *run*. In the Tennessee Eastman release of Rieth et al., `faultNumber` identifies the simulated state, and `simulationRun` identifies a simulator random-number state within a split. The training and test releases use disjoint seeds. Within a release, the same numerical run identifier occurs under different fault settings. Name the keys that distinguish complete trajectories and the unit kept together for splitting or uncertainty estimates. [Rieth et al., release description, columns 1–3](https://doi.org/10.7910/DVN/6C3JR1)

A training run repeats model fitting. For plant measurements, name the unit actually recorded, such as a start-up or a production batch. When reporting variation across runs, state what the seed controlled (such as simulated disturbances, the data split, or model initialization) and whether the same test trajectories were used each time.

*Fictional example.* “We fitted the dryer fault classifier six times on the same training data, varying only its initial weights. We tested each fitted model on the same three held-out start-ups and report the standard deviation across the six test accuracies.” If the test start-ups were also resampled, the spread would reflect that sampling decision as well.

Published examples distinguish these uses. Li and Xiao count observations within each simulated process run. Li et al. average classification accuracy over seeded repetitions. Koçak et al. identify several sources of variation within one set of repetitions, including the choice of test runs. [Li and Xiao, §4.1, Eqs. (23)–(25)](https://doi.org/10.1186/1687-6180-2011-83) · [Li et al., p. 3591, Table II](https://doi.org/10.1109/TII.2024.3523590) · [Koçak et al., §2.6.1](https://doi.org/10.3390/pr14162569)

## State, Condition And Mode

| Term | Appropriate meaning | Verification question |
|---|---|---|
| operating condition(s) | load, setpoint, speed, material or other operating circumstances under which data arise | Is this an identifiable regime or condition, rather than a hidden feature vector? |
| operating mode | a defined discrete operating regime | Were mode labels or boundaries defined? |
| operating state / operational state | the current behavior/status of a process, system or local unit | Is the object physical status, inferred status or a learned encoding? |
| process state | a physical, monitored or mathematically defined state of a process | Does the surrounding definition make the state meaningful? |
| latent state / hidden state | an internal mathematical representation | Is it being mistaken for a verified physical condition? |
| prototype | a learned/defined representative vector, exemplar or center | Is an actual prototype mechanism present? |

`Process state` is not an invalid phrase: P04 uses it in plant-level monitoring. P16 uses operational-state language in quality-related diagnosis; P10 studies operating conditions across domains. These are contextual examples, not a ranking of commonness.

A learned fuzzy state (P07), a discrete operating mode and a state vector in a dynamic model have different definitions. That state vector may be a statistical latent representation or have a justified physical meaning; the state-space form alone does not decide which. Preserve those definitions even when `state` occurs in all three. A process disturbance is an input or event that perturbs behavior, not a synonym for the condition under which measurements were obtained.

In a state-space description, connect the transition model, observation model and final output. P34 pp.2-6 estimates latent variables for quality prediction, while P73 pp.2-6 estimates dynamic/static latent variables for monitoring statistics. Neither a latent coordinate nor its covariance is automatically a measured physical state or a fault probability. A physically grounded state remains legitimate when its mapping is defined. P73 p.5 explicitly notes nonunique parameterizations before standardization; a normalization does not by itself make latent coordinates physically identifiable.

Do not replace `state` with `condition` merely for fluency: a continuously changing local representation is not automatically a discrete operating regime. `Local operational state` is usable if the model actually adapts to local measured behavior; it should not silently assert that the model identifies physical states. Never introduce `prototype state` when the method has no defined prototype.

For an actual prototype, name what it represents and how it is constructed: a class-conditioned feature mean, a selected exemplar and an independently optimized reference vector are not interchangeable. P46 and P47 compute class representatives from labeled features, with different later uses. A mean computed through a learned encoder is not necessarily a separate trainable parameter, and a class representative is not a measured operating state. Describe its connection to the next operation, such as query matching or a training loss, rather than assuming every prototype is a classifier or every class has exactly one. See the [paired terminology record](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope) for the checked scope and Chinese wording.

P79 p.9 defines source-class prototypes from classifier weight vectors and keeps
them fixed during target representation learning. Preserve that attributed
construction rather than rewriting it as stored source-sample means. A model
parameter used as a class reference, a source-instance replay buffer and a buffer
constructed from target measurements are different retained objects.

For `dynamic` or `adaptive`, identify **what changes**. Input-conditioned attention, group assignments or gates can change on every prediction while trained parameters remain fixed. A recurrent state or rolling reference statistic can also update without fitting model parameters. Online learning or test-time parameter adaptation is a different claim, requiring an actual update rule and its permitted information. P24's elapsed-interval weighting and P04's rolling anomaly-score statistics illustrate different changing objects; neither name alone establishes continual learning. Describe the verified operation directly, such as `input-dependent grouping`, without banning an accurately defined adaptive mechanism.

Kalman state prediction/correction and EM parameter fitting also change different objects. Check the conditioning horizon: filtering for time `t` uses permitted observations through `t`; smoothing may revise that state using later observations. A forward/backward E-step on training sequences (P34/P73) does not itself imply future observations enter current-time prediction. Conversely, a fixed-lag retrospective estimate may legitimately use later measurements if issued after their release; it should not be reported as a zero-delay result. Keep prediction-time state recursion, parameter updates and the final quality estimate or monitoring decision distinct in the abstract and Methods. The [paired base-name record](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope) does not admit every neural, adaptive or multirate full name.

Output delay alone does not establish use of later information: computation may finish late even when every input was already available at the target time. Compare actual measurement-release times with the claimed decision cutoff. Using later-released inputs for a claimed earlier decision is an information-access violation; misreporting a delayed computation as instantaneous is a latency/reporting problem even without later inputs. A cutoff described only as `available by issuance` does not identify the latest observation actually used.

Adaptation need not involve gradient updates: P05 adjusts semantic reference vectors from unlabeled test-sample predictions while retaining its network forward outputs. Describe that changed object and the data available to it. A whole-target-batch adjustment and a causal stream with only past/current observations have different information access, even when both run at test time. Preserve a source's attributed adjustment name; do not call every changing threshold or reference vector incremental parameter learning.

Separate target-side fitting from evaluation-time updates. A frozen backbone can
receive a correction from another component that was fitted earlier; its later
statistics may change while both networks' trainable weights remain fixed.
Control-only inputs to that later update do not imply that the earlier fitting
loss never used sensor measurements. Similarly, confirmed-normal calibration
data retain their health-status information even without fault-type labels.
Describe these phases positively, using the [scoped test-time record](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope)
where applicable. An analytically assigned bias can itself be a model parameter;
absence of backpropagation does not make a changed parameter unchanged.

For **source-free domain adaptation**, identify the phase in which source samples
are unavailable. A source-trained model can retain labeled historical knowledge
while its target-side adaptation uses unlabeled measurements (P78/P79). Record
the provided model information and actual updated components: freezing an entire
classifier is one design, not the definition. Source-data access, target-label
access, source/target class overlap and prediction timing are separate axes.
Do not rename known-class adaptation zero-shot merely because target annotations
are absent, or infer a causal online stream from the source-free label.

For **domain generalization**, distinguish source-only model development from
prediction on a previously unseen domain (P50 p.2; P99 pp.4,7). The prediction
still consumes its permitted measurement input. A fixed normalization computed
within that input window differs from refitting stored statistics on the whole
unlabeled target pool. The latter changes the access profile even with frozen
network weights; a declared target-adaptive or hybrid setting can be legitimate
but is not the same source-only comparison. Shared fault classes under new
operating conditions do not establish unseen-fault recognition. If a source uses
`zero-shot transfer` for unseen domains, preserve its explicit meaning rather
than silently interpreting it as class-level zero-shot diagnosis.

Trace a style-reference feature called `target` to its origin: in P50's p.3
background formula it names a recipient style, not by itself permission to use
the held-out target domain. An invariance objective also does not identify
physical causes or guarantee identical representations under every shift.
Record actual source counts, selection data and changing objects rather than
turning one multisource implementation into a universal DG requirement.

Trace a `pseudo-source` object to its data origin and construction. A bank of
pseudolabeled target samples does not become acquired source data through its
name, nor add new independent measurements. State the verified access restriction
positively in manuscript prose. If stronger privacy is claimed, establish its
mechanism and scope separately; withholding raw source samples alone does not
certify a formal privacy guarantee. Keep such claim checks in author notes when
they are not needed to define the method.

For incremental learning, specify the new information and model update rather than assuming new classes: P30 updates a classifier under distribution change, while P63 also accommodates changes in measured input dimensions. Continual-learning claims additionally concern learning across a sequence while retaining earlier capability (P64/P65); memory buffers are one possible design, not a requirement. These labels can overlap. State the actual sequence, feedback and retention question instead of forcing them into mutually exclusive categories.

## Variables And Their Features

| Wording | Meaning and caution |
|---|---|
| variable-wise encoding / features | encoding organized separately by variable; define what the output contains |
| independently encoded variable features | features obtained by a path that encodes variables separately; verify the actual independence boundary |
| individual-variable features / features of individual variables | a relatively neutral description of the represented object |
| variable-specific features | features particular to individual variables, potentially emphasizing distinctiveness; valid English, but not identical to independent encoding |
| variable-specific behavior | behavior that differs across variables; name the actual difference, such as responses to a disturbance, when clearer |
| local variable features | features local to a defined unit, stage or neighborhood; not automatically features from an independent branch |

Do not globally replace `variable-specific` with `variable-wise`: the former describes what is distinctive; the latter often describes organization or computation. The reviewed corpus does not establish every exact collocation above. These distinctions are semantic guidance; retain only phrases supported by the actual mechanism and the author's accepted terminology.

For explicit subset selection, `feature selection` retains identified input descriptors: P40 returns selected feature indices, and P61 eliminates process-variable inputs using a ranking criterion. `Feature extraction` constructs descriptors. Published names also need their local definition: P62 calls an input-weighting/ranking layer a feature-selection layer, without defining a fixed-size subset in that layer. Preserve that attributed name and describe the weighting; do not turn every attention weight into a selection mechanism or insist that a weighted input is a newly extracted coordinate.

State which object is reduced. Several retained spectral or statistical descriptors may still require every original sensor. A later implementation may compute only the retained descriptors if their dependencies allow it; neither that saving nor removal of sensors follows from the selected-feature count alone. Check acquisition and preprocessing dependencies before claiming fewer required measurements, and measure the relevant computation before claiming faster inference. An explicitly implemented sensor subset can support a reduced-input claim without requiring a separate physical removal trial.

## Forecast Targets And Life Quantities

Define what is predicted and relative to which time. P45 p.6 constructs RUL
labels from run-to-failure trajectories with a maximum label; P81 pp.3,6 uses
RUL/TTF targets for its declared cases. P95 pp.3-4 forecasts process-variable
values and separately connects them to operating-limit alarms. Its broad
prognosis label is not a reason to rename all future trajectories as RUL.

| Object | State explicitly | Do not infer |
|---|---|---|
| Future process-variable trajectory | predicted quantities, units, issue time, horizon and allowed inputs | a remaining-life target, physical causal model or implemented alarm |
| Current health indicator | how the indicator is constructed and evaluated | time to failure without an established endpoint mapping |
| Remaining useful life | current reference time, end-of-use/failure criterion, units and target definition | that a cycle is a second or every future alarm crossing ends useful life |
| Capped/normalized life label | cap or scaling and the reference used for evaluation | an early constant physical remaining life or error on the uncapped target |
| Forecast-based alarm | decision rule, reference event and actual issue/crossing times | longer warning lead from lower trajectory RMSE alone |

Keep operating cycles, physical time, raw sensor samples and model windows
distinct. A sensor's sampling frequency does not define the duration of a life
cycle. Known historical failure times can label training histories without
being model inputs; unknown evaluation outcomes must not enter the declared
current-time prediction. Planned future controls available at issue time are
different from later realized measurements. Name the actual information access
and output using [forecast/life evaluation](experiment-evidence-design.md#forecasting-and-life-evaluation),
not a universal ban on future-indexed quantities or historical target creation.

## Regression Errors And Target Coordinates

Keep the physical target, fitted target transform and scored coordinates
distinct. For one target with a fixed nonzero affine scale `y = a*z + b`,
consistently transforming both references and predictions gives
`MAE_y = abs(a)*MAE_z` and `RMSE_y = abs(a)*RMSE_z` on the same scored items and
weights. Report a normalized error as normalized, or return it to the declared
physical units; a value does not acquire those units merely from its table
heading. Nonlinear transforms need their actual inverse and scoring path.

For `R2 = 1 - SSE/SST`, define the scored reference mean, weights and population.
A consistent fixed affine transform leaves a nonconstant target's R2 unchanged.
Negative R2 is possible; do not clip it to zero or substitute squared correlation
without checking the declared definition. Using reference outcomes to calculate
a score's mean is different from fitting the predictor or its preprocessing on
them. Constant-reference SST is zero; a software option that replaces nonfinite
scores with 1/0 is a reporting convention, not proof of a defined ordinary ratio
or absence of prediction error. Inspect the actual implementation rather than
calling an unfamiliar finite value fraudulent. The [official r2_score definition](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.r2_score.html)
illustrates these conventions, not a mandatory package or journal rule.

For MAPE, state the denominator, zero/near-zero treatment and whether a relative
value is multiplied by 100 for display. A nonzero multiplicative rescaling preserves the
ordinary relative ratio, but centering need not: it changes the denominator's
meaning and can create zeros. Keep a justified ratio-scale MAPE; do not ban all
normalized evaluation or silently choose an epsilon, drop zero targets or change
the metric. The [official MAPE definition](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_absolute_percentage_error.html)
is one explicit relative-value/epsilon convention.

For multiple targets, retain per-target results and the stated scales/weights.
An equal-output mean before scaling and a mean of scaled errors can rank methods
differently while answering different questions. Combining errors with unlike
units does not give one target's physical unit or an application-cost objective.
Keep the defined numerical composite when justified and name it accurately.

P17 p.5 separates concentration error, trend decisions and tolerance passing;
P34 p.6 states normalization and Eqs.(58)-(60) for quality-prediction metrics.
These source roles do not certify their code, all inverse transforms or every
threshold convention. In Results, interpret the measured error or trade-off on
its declared target; improved RMSE alone does not establish better trend
decisions, passing rate or operational control. Put calculation checks in
settings or author notes instead of padding the abstract with them.

## Predictive Outputs And Intervals

Name the random quantity before calling an output uncertain. A distribution
over model parameters, latent features, a conditional mean and a new measured
quality value are not interchangeable. A credible interval concerns its stated
posterior quantity; an output prediction interval concerns a specified
observation, not automatically the mean. Repeated-training score error bars
describe yet another source of variation.

For stochastic prediction, distinguish variation represented by the predictive
distribution from numerical error in estimating its moments. More Monte Carlo
draws can improve that numerical approximation. Dividing predictive SD by the
square root of the draw count constructs neither an observation interval nor
automatically a valid mean interval; mean-estimation error needs its own
variance components and draw-dependence assumptions. Identify included
observation noise and model uncertainty rather than
assuming latent variance covers both. A Gaussian moment approximation is not
an exact quantile calculation for an arbitrary predictive distribution.

P103 pp.4-6 connects predictive quantities to process monitoring; P104 pp.5-6
defines output intervals and coverage/width evaluation for soft sensing.
These are different mechanisms and tasks, not a matched admission of their
complete method names. Specify scalar marginal intervals versus a joint
multivariable region, target/issue times, units and the consumer of the bounds.
Nominal coverage and observed coverage are distinct; aggregate coverage alone
does not establish coverage in every operating condition. Use the
[conditional interval-evaluation route](experiment-evidence-design.md#output-prediction-intervals)
only when such outputs or reliability claims are actually part of the paper.

## Source Roles And Representation Provenance

Resolve what `source` denotes before assigning a problem, method or test suite.
Several operating domains and several simultaneously acquired streams are not
the same information profile; derived views add another distinction.

| Source role | What must be connected in the paper | Appropriate question |
|---|---|---|
| Operating domains, such as different conditions or sites | Training populations, target access, branch learning and the retained target predictor; P44 pp.2,4-5 illustrates this role. | What distribution/label spaces and fitting information differ? Unrelated events need not be synchronized. |
| Acquired streams for one event/unit | Physical measurements, pairing/timing and their actual fusion or cross-modal use; P38 pp.4,6-7 illustrates video/current. | Which streams are available at the claimed decision time and what correspondence is required? |
| Derived views of a parent measurement | Transformation, parent identity and the recipient representation model | What is newly represented rather than newly acquired or annotated? Preserve parent grouping when assessing independence. |

These roles can coexist. Two sources alone establish neither different
modalities nor domain shift. Preserve a source's sound attributed use of
`multimodal` or `multiview` while making acquisition provenance explicit; a
derived representation is not independently acquired evidence. Count parent
units, views and label assignments separately, without equating a count to
statistical independence or annotation effort.

Trace information by phase. Multiple training domains may supply learned
branches whose decisions about one target input are combined; this is not
runtime fusion of the source datasets. Training-only modalities may guide a
predictor that uses fewer inputs. State whether the recipient combines features,
logits or probabilities, and select evaluation for that actual interface.
P44/P38 provide contrasting source roles, not a matched definition pair for a
new universal fusion/adaptation module; their full algorithms remain attributed.

## Imputation Masks And Training Targets

For measurement imputation, identify the unavailable entries and the information
used to estimate them. Keep initialization/prefill, model reconstruction and the
delivered completed input distinct. P106 p.5 uses observed=1, while P107 p.3
uses missing=1; neither convention follows from the mask's name. Missing
measurements, deliberately hidden training targets and unavailable quality
labels are different objects.

With reference-observation mask R and supplied-input observation mask M,
`H = R * (1-M)` selects artificially withheld entries with known references
when M is a subset of R; multiplication is elementwise. Naturally unknown
entries are not scoreable against a hidden truth merely because they receive
estimates. A measured zero remains observed. Reinserting available measurements
can improve an all-entry error without changing recovery at unavailable inputs;
report the denominator and output being scored.

An observed value withheld inside training can remain a legitimate reconstruction
target. A naturally unavailable value has no measured target; a comparison to
prefill, a previous candidate or a teacher output has that specific meaning.
P106's selected description initializes unobserved inputs and includes a
missing-position term; its target representation is not implementation-verified.
Do not call it true-value supervision, impossible training or leakage by guess.
Evaluation references remain scoring-only under the declared holdout design.

Candidate-value iteration and parameter fitting are separate: P107 describes
both during its imputation procedure. A declared transductive fitting design
need not use frozen amortized prediction; a frozen imputer need not fit each
test batch. Preserve the actual access profile. Imputation may itself be the
task, or supply a separately trained soft sensor/classifier. Its output is not
automatically a quality estimate, and observed-only imputer learning does not
make a label-trained downstream pipeline unsupervised.

### Missing rate and masking ratio

Use *missing rate* for the fraction of expected measurements unavailable in a specified input. State whether the gaps were recorded during production or imposed for an experiment. For variables sampled on different schedules, specify which variable–time pairs were expected. Wang et al. varied the proportion of missing inputs in a soft-sensing experiment. Xiong et al. distinguished the missing rates imposed in a sintering case study from the monthly rate observed at the plant. [Wang et al., IEEE TII, PDF pp. 6–7](https://doi.org/10.1109/TII.2024.3476522) · [Xiong et al., Control Engineering Practice, PDF p. 8](https://doi.org/10.1016/j.conengprac.2026.107274)

Use *masking ratio* or *mask rate* for deliberate withholding during training and identify the eligible units. Ren et al. sampled a feature mask using a Bernoulli probability. Liu et al. applied an additional mask to observed entries for self-supervision. A sampling probability specifies a rule. To report the fraction actually hidden, divide the realized count by the eligible count in the same units. [Ren et al., IEEE TII, PDF pp. 5 and 7](https://doi.org/10.1109/TII.2021.3131471) · [Liu et al., Chemometrics and Intelligent Laboratory Systems, PDF p. 7](https://doi.org/10.1016/j.chemolab.2026.105631)

For example, suppose a variable has four equal-length, disjoint patches with 3, 1, 4, and 2 acquired readings. Hiding the first two patches masks 2 of 4 patches and 4 of 10 acquired readings. A mean squared error per hidden reading then has a denominator of 4. An average that first gives each masked patch equal weight measures a different quantity.

### Prediction targets in industrial pretraining

Xiaohan Chen et al. use a prediction head to map frequency-domain features toward time-domain features from an augmented signal. Their loss uses cross-correlation between the prediction and the encoded time-domain target. In a review of this method, *predict time-domain features from frequency-domain features* identifies both operands. [Control Engineering Practice, PDF p. 5, prediction head and loss](https://doi.org/10.1016/j.conengprac.2024.105900)

Youqiang Chen et al. mask one process variable in a chemical-process sample and predict its recorded value from the remaining variables. The reconstruction objective compares the output with the original value using squared error. *Reconstruct a masked process-variable value* identifies the measurement that supplies the reference. For either study, report subsequent fault classification separately, using the diagnostic labels and metric actually evaluated. [Process Safety and Environmental Protection, PDF p. 3, Section 2.1](https://doi.org/10.1016/j.psep.2025.107939)

## Hypergraph Objects And Propagation

Use this distinction only for a manuscript that actually uses hyperedges.
Define the node first: a measured variable, equipment component and acquired
sample are different objects. P96 constructs sample-neighborhood hyperedges;
P105 represents equipment parts/components. Neither interpretation transfers
automatically to another model.

For an unsigned membership representation, an incidence matrix has nodes as
rows and hyperedges as columns; a square adjacency has two node axes. Even a
square incidence matrix need not be an adjacency. State whether membership,
hyperedge weights and node features are fixed, fitted or input-dependent. A
fixed rule can rebuild neighborhoods for each permitted batch without updating
learned parameters. Declare batch access separately from online learning.

The checked normalized base operation passes features from nodes to hyperedges
and back. For binary membership H and positive degrees, one common form is
`S = Dv^(-1/2) H W De^(-1) H^T Dv^(-1/2)`, followed by the specified feature
projection/nonlinearity. Define node and hyperedge degrees, self-contributions
and weight constraints before using that formula. Empty hyperedges, isolated
nodes, signed membership or directed variants need their actual convention;
do not silently insert this unsigned recipe. P105's signed construction and
its degree interface are outside the completed base-operation check.

A binary pairwise projection loses membership grouping, not necessarily every
useful computation. With unit weights, one hyperedge containing three nodes
and three two-node hyperedges both project to a triangle. For the stated
normalization their updates on `(1,0,0)` are respectively `(1/3,1/3,1/3)` and
`(1/2,1/4,1/4)`. An ordinary weighted matrix, or a suitably weighted graph with
self-contributions, can reproduce each particular linear operator. This
synthetic example proves neither universal expressive superiority nor better
diagnosis. Link the actual grouping and propagation to the retained task output;
do not add a fusion stage merely to end the abstract.

## Counterfactual Inputs And Their Use

For classifier-directed counterfactual generation, identify the original input,
requested outcome, changed coordinates, returned candidate and model used to
judge its target agreement. State whether that outcome differs from the
original; agreement with an already-predicted class is not a class-changing
explanation. P62 pp.5,7 returns desired-class inputs for model
interpretation; P94 pp.4-5 perturbs selected inputs toward target fault classes
for augmentation. This supports a scoped shared operation, not one architecture,
one prediction-time path or identification of real process causes.

| Intended use | Follow the output to | Distinct evidence |
|---|---|---|
| Model explanation | changed inputs and the specified model's response | target agreement, meaningful change/distance and explanation scope |
| Training augmentation | candidate acceptance, training data and retained predictor | utility on untouched real evaluation units |
| Proposed process action | controllable settings and the process response | stated joint constraints, reachability and identified effect at the claimed scope |

Model-level target agreement is a legitimate property, but not a measured new
fault or successful corrective action. Small changes, coordinate bounds and
joint physical consistency are different properties. Even a jointly consistent
vector is not automatically a reachable safe control trajectory. Conversely,
do not require a plant intervention for every model explanation or valid
observational causal estimate. Keep the declared causal target and identifying
assumptions when that is the actual study.

State whether any candidate meeting the requested outcome exists under the
declared constraints. A failed finite search alone does not prove nonexistence.
Use [counterfactual-output evaluation](experiment-evidence-design.md#counterfactual-outputs)
only for the retained generation, explanation, augmentation or action claim.

## Granger Causality And The Declared Prediction Target

Use the checked base name for the contribution of specified histories to a later
prediction. P113 p.3 Eq.(2) concerns conditional future distributions; P114
pp.2-3 Eqs.(1)-(7) uses linear autoregressive residual comparisons and
conditioning. State which histories, lags, target and criterion are actually
used. A distribution can change in variance while its conditional mean remains
unchanged, so a mean-squared-error test and a distributional definition need not
give the same answer. Do not transfer the linear source's stationarity or F-test
recipe to every neural Granger construction.

Pairwise and conditional relations answer different questions. An observed
common driver can explain a pairwise predictive link; conditioning on a mediator
can remove an additional predictive contribution even when an indirect physical
path exists. Thus a positive or absent conditional link alone does not determine
a physical intervention effect. Preserve justified causal identification under
stated assumptions; neither require a plant trial for every claim nor equate a
learned edge, neural weight or root-cause ranking with such identification.

In author-facing prose, name the verified prediction relationship and its use
positively. Put the information-set definition in the method, and unresolved
causal interpretation in the review note where needed; do not append routine
negative disclaimers to every abstract. The [checked core record](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope)
does not admit every spectral, neural or topology-qualified module. This is
conditional writing guidance, not a recommendation to add causal discovery to
an ordinary classification study.

## Adversarial: Identify The Opponent And Changed Object

Identify the actual game before using the shared adjective. In the checked
sample-synthesis GAN definitions, a generator learns against real/generated
discrimination (P71/P72). Domain discrimination instead trains a representation
against source/target identification (P70/P44). An input-attack evaluation
deliberately modifies measurements to induce a wrong diagnostic decision;
P101 describes that role and P102's abstract corroborates its purpose. These are
different targets, not evidence for one universal module or for one another's
robustness. Preserve a technically defined source name without inferring its
operation from the word alone.

Call GAN-produced data generated or synthesized samples when that is the actual
object. Do not automatically call them adversarial examples merely because the
generator was trained adversarially. Conversely, training a classifier with
purposefully perturbed inputs need not introduce a GAN or a new inference branch.
P101 p.8 supplies one such training context; P102's abstract is not a second
full training definition. Keep the [bank's scoped contrast](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope),
including its incomplete algorithm/Chinese-name admission, separate from whether
an actual author's defined method is valid.

Noise stress, deliberate input manipulation, a learned-graph node attack and a
physical plant intervention also change different objects. A bounded numerical
perturbation does not by itself prove unchanged fault semantics, physical
imperceptibility or process security. Use the conditional
[input-attack evidence check](experiment-evidence-design.md#input-attack-evaluation)
only when that claim is made, not as another required experiment for every paper.

## Weight Roles And Class Decisions

Name what a weight multiplies and which phase uses it. P92 p.4 weights the
selection of minority examples for sample generation; P93 p.5 weights training
residuals in an ELM objective; P94 pp.3-4 uses reweighting to select prototypes
before augmentation. These are distinct roles, not a matched definition pair
for one class-weighted classifier. P39 p.5 instead uses a prediction-dependent
focal factor in a classification objective; it is not automatically an
inverse-frequency class weight. Preserve each source's attributed name without
borrowing its causal or minority-benefit claims.

P96 p.3, Eqs.(3)-(4), explicitly multiplies cross-entropy by a class factor;
its proposed objective on p.6 additionally changes a class logit through a
margin, then applies a factor. These are two identifiable operations. P97 p.4,
Table 1, calls a class-factor expression weighted cross-entropy, but p.8,
Eqs.(35)-(36), instead displays unweighted binary cross-entropy with one scalar
classification-objective coefficient. Keep this source conflict unresolved
without implementation evidence; neither its title nor its algorithm alone
certifies the whole reported loss or completes a clean matched-name pair.

For the checked multiclass form, P111 p.5 Eq.(16) sums weighted negative
log-softmax terms, whereas P112 accepted version p.4 Eq.(2) averages categorical
terms over observations. P112 states inverse-frequency weights; the inspected
P111 passage leaves their construction unspecified. The shared loss name does
not supply a missing rule. P112's observation is a pixel, not a process window.

When reproducing a weighted objective, specify its reduction: `sum(a_i * l_i)`,
division by the observation count, and division by `sum(a_i)` are different
definitions (the last requires a positive denominator). Doubling every fixed
factor doubles the first two but leaves the third unchanged. Check relative
coefficients before asserting equivalence in a combined objective. Multiplying
logits before softmax is not the same operation as weighting the resulting
negative log-probability. Resampling can reproduce a weighted expected risk
under matched assumptions; it does not make finite sampled updates or reduction
conventions identical. Keep this detail in the objective/settings, not an
abstract that only needs the method's purpose.

An offset applied to logits inside the logarithm is different from multiplying
the final cross-entropy term. P18 p.4, Eq.(6), uses class-prior offsets in a
training objective; p.5, Eq.(10), uses an adjustment for pseudo-label construction,
not automatically for the final diagnostic prediction. Record the sign, operand
and consumer at each phase rather than treating opposite signs as an error or
moving an adjustment to inference because it is called post-hoc. Keep logit as
an explicitly defined pre-normalization class score when a Chinese translation
has not been independently established; do not substitute probability or physical
cost. Source-specific balanced-softmax and margin names stay attributed.

For fixed class weights in a supplied method, say that per-class factors weight
the specified training loss. Sampling probabilities change which examples are
drawn; feature weights change a representation; decision-score weights change
prediction; support weights in weighted F1 change an evaluation average. One
does not establish another. A sample-dependent coefficient need not be constant
within a class. If a coefficient scales a residual before squaring, inspect the
resulting squared coefficient rather than rewriting it as a linear loss weight.

Also inspect a loss coefficient's **computation graph**. A prediction-derived
factor can contribute its own derivative; stop-gradient treats its current value
as fixed for that update. For the supplied synthetic `L=(1-q)^2*(-ln q)`, at
`q=1/2` the full derivative with respect to `q` is `-ln(2)-1/2`, whereas stopping
the factor gradient gives `-1/2`. For `q=sigmoid(z)`, the corresponding logit
derivatives are `-ln(2)/4-1/8` and `-1/8`. Equal forward coefficients therefore
need not imply equal updates. Frozen parameters in a weighting network do not
alone block gradients through its input. A count-derived constant, a
differentiable confidence factor and a detached forward factor require their
actual implementation; do not impose one treatment or infer another inference
module. P96/P100's [class-factor placement record](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope)
does not certify complete losses or source gradient implementations.

Inspect the recipient of a feature coefficient too. P98 p.6, Eq.(10), scales
target features using class counts derived from target pseudo-labels before
the mapping `phi(w*f)`;
P44 p.5, Eq.(13), instead supplies weighted features to a domain discriminator.
Neither is another definition of the P96 classification-loss factor. In general,
`phi(w*f)` cannot be rewritten as `w*phi(f)` without checking the mapping's
homogeneity. Linear maps, and some appropriately homogeneous nonlinear maps,
permit this equality. The selected P98 equation does not specify a verified
nonlinear kernel; do not attribute the synthetic quadratic counterexample to
its implementation. Its count-based expression is also not a literal
inverse-frequency rule merely because nearby prose uses that wording. Keep the
source formula and unresolved implementation details rather than moving its
coefficient to a different layer for fluency.
When the candidate classes are fixed, these counts concern pseudo-label
assignments to those classes, not newly created fault categories.

Follow the fitted predictor to its actual decision. A loss weight need not be
multiplied into class scores again at prediction. An explicitly implemented
score adjustment remains valid but is a separate operation. Check how weights
were determined and how sampling changes their effective objective using
[the metric and weighting guidance](experiment-evidence-design.md#8-metric-integrity).
Describe observed class trade-offs rather than inferring minority improvement,
calibration or physical misclassification cost from the word balanced.

## Label Objects

| Term or object | Meaning to establish |
|---|---|
| query label | Identify the phase and role: supervision in training, selection using a query in a documented validation episode, a newly acquired training annotation, or a label reserved for final evaluation. The word query alone does not determine permission. |
| missing annotation | An unknown target, not a confirmed negative; define whether absence applies to an entire sample or selected labels |
| candidate-label set | Alternative possible targets; state how many may be true and whether the true target is guaranteed to be included |
| multilabel target | Multiple labels may genuinely apply to the same sample; this is not ambiguity merely because more than one entry is positive |
| partial label space | A restricted set handled by a classifier, as in P39; do not infer incomplete annotations from the phrase |
| label enhancement / soft training target | A constructed numerical representation whose source and learning role must be defined; not automatically a corrected observation, probability or severity measurement |
| noisy label / noisy measurement | Error in the annotation/target versus corruption of the input observation; identify which is affected and which reference supports evaluation |

P39-P40 are adjacent machinery examples for these distinctions, not evidence that all process-industry supervision has the same form. P40's neighborhood-derived label values illustrate a learned object; a physical severity interpretation requires an independently justified relation to damage, intensity or another stated severity target. Do not rename sound paper-specific terminology globally, or infer field-wide usage from a title.

For active learning, follow the selection, external annotation and learner update
(P89-P91). Labels obtained from an authorized acquisition pool can legitimately
train the predictor; labels reserved for final evaluation cannot select it.
Model-generated targets are a different source of supervision. Active acquisition
and semisupervised objectives can coexist, but merely scoring an unlabeled pool
does not specify such an objective. Read what is selected: samples for annotation
and physical inputs for fault-hypothesis discrimination are different actions.
Keep the actual budget unit and acquisition phase rather than assigning all
methods one query count, new-class rule or real-time interaction claim.

For zero-shot diagnosis, separate **measured training examples, class semantics
and synthesized training objects**. P05/P06 provide descriptions of unseen faults
without their labeled measurement examples; P80 additionally generates unseen-class
features for classifier fitting. A conditioning class ID on a generated vector is
not a newly acquired and annotated fault sample. Historical seen-class labels and
expert descriptions remain supervision/resources, so zero-shot is not synonymous
with an entirely unlabeled learning history. Record whether unlabeled unseen-class
measurements enter adaptation separately from that labeled-example boundary.

A fault-attribute entry can identify an affected variable or symptom without
being that variable's measured value. P06's attribute hierarchy and P05's category
descriptions have class-semantic roles; they do not rename raw process variables
or define production-stage partitions. Semantic matching can identify a named
unseen candidate, whereas unknown rejection only flags a sample outside the known
set. Specify the candidate pool and the information used to construct or adjust
its descriptions before borrowing either task name. No in-context demonstration
in an LLM prompt is a different resource statement from absent labeled examples
of a fault class.

## Structure And Operations

| Distinction | Decision |
|---|---|
| intra-stage / inter-stage / cross-stage | intra = within a stage; inter = between stages; cross = across stage boundaries. `Inter-stage relationships` and `cross-stage fusion` can coexist coherently. Do not reverse intra/inter or force identical prefixes onto different roles. |
| stage-wise / stage-level / stage-structured | stage-wise describes separate treatment; stage-level describes granularity; stage-structured claims a retained arrangement. Use the last only when that structure is actually retained and defined. |
| partition / grouping / clustering | partition may be fixed by knowledge; grouping may be learned or predefined; clustering implies a defined data-driven grouping mechanism. Soft assignments need not yield hard clusters. |
| aggregation / fusion / interaction | aggregation combines or summarizes a defined set; fusion combines identified information sources at a stated level; interaction computes relationships or exchanges between defined objects. These uses overlap: none alone specifies an operator, reduced dimension or physical influence. |
| relationship / dependency / correlation | relationship is broad; dependency is statistical or modeled dependence, not automatically causation; correlation needs a defined statistic or justified usage. |
| topology / prior / constraint | identify the engineering source and mathematical role. An additive attention bias is not necessarily a hard constraint or a causal graph. |
| causal convolution / predictive dependence / physical causation | A causal convolution excludes future inputs from a specified output; predictive dependence concerns information useful for prediction. Neither alone identifies a physical intervention effect or root cause. |
| spatial / spatiotemporal | Define the represented axis or relation: physical layout, process topology, graph neighborhood, or explicitly defined inter-variable structure. For spatiotemporal, identify the time axis too. Model-grid adjacency does not establish physical proximity or process coupling. |
| gate / attention / fusion module | a gate regulates a contribution; attention computes weighted relations/aggregation; a fusion module combines paths. Verify shapes and operations instead of interchanging names. |
| residual connection / signal residual / prediction residual | An additive network path, a remainder after a specified signal decomposition, and a measurement-minus-prediction error are different objects. Define operands and the next use. A linear dimension-matching path can be a valid residual connection; concatenating independent paths does not establish an additive one. |
| generator / discriminator / diagnostic classifier | Follow the actual input, output and training target. A generator may synthesize samples or encode acquired measurements; a discriminator may predict real/generated identity or domain identity. Neither target is automatically a physical fault class. Preserve attributed source names while describing their actual roles (P70-P72). |
| unified / global / plant-wide representation | name the scope actually represented. Combining two paths does not itself prove universal generalization or complete plant coverage. |

For `stage`, first distinguish a production unit, a temporal phase in a batch, and a learning phase. For `local/global`, identify the domain over which locality is defined. A temporal receptive field is not a plant region. For `propagation`, distinguish graph-feature updates from a physical disturbance spreading through the process. These decisions change scientific meaning, not merely style.

For multi-head attention, separate the head axis, attended positions and feature
axis. P11 concatenates head features before output projection; P82 additionally
routes coefficient matrices to a different summary. State which object is merged
and what receives it. Different query/key/value projections of one input can
still be self-attention; a separate query source changes that input relationship,
not the head count. Normalized attention rows do not make the projected output
a fault probability or prove independent physical relations. Use the [scoped
multi-head record](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope),
not the base attention name to admit every full variant.

For causal convolution, inspect the tap offsets, padding and time axis (P81/P82).
Current-position access can satisfy a causal filter; strictly past-only prediction
requires the corresponding input/target lag. Dilation spaces taps on the model
grid rather than changing acquisition frequency. Trace subsequent operations
before claiming pointwise causal output, using the [decision-time check](experiment-evidence-design.md#3-split-integrity-checklist).
A completed trailing window can legitimately support an endpoint estimate even
when internal positions interact across that available window. Preserve the
actual task and [scoped base name](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope),
not an unverified physical-causality or complete qualified-module claim.

For graph-based descriptions, trace the node update separately from any later
unit/graph summary and final decision. P13 combines neighboring and own-node
features before a separate unit readout; P14 applies adjacency-weighted
projections before feature fusion and classification. A mean over updated nodes
does not itself make those node representations identical, although the summary
need not preserve their individual values. State the receiver/sender convention
from the actual multiplication; do not infer it from `A_ij` or a borrowed drawing.
Learned weights within a fixed allowed edge set do not establish that the whole
topology was learned. Use the [scoped message-passing record](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope)
without importing a source's full causal or hierarchical component name.

For an additive residual path, check matching feature axes and the position of
projection, activation and normalization (P11/P15/P14). A projected input is not
an identity mapping, but its addition can still be residual learning. Do not infer
lossless retention from the sum or turn a trend remainder into a fault score
without its defined decision rule. Preserve an approved author-proposed component
name while describing its actual merger; a title containing `residual` does not
authorize changing concatenation into addition or admitting the full name as a
general family. See the [checked base record](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope).

For a gate, identify its input, coefficient axis, regulated operand and subsequent
combination. P08 gates convolution features, P33 gates attention outputs and P36
weights experts for quality prediction; their names do not impose one
normalization or discrete-selection rule. P19 also shows why the bypass matters:
its `F + w*F` has coefficient `1+w`, so a small sigmoid weight attenuates the
added branch, not necessarily the final output relative to `F`. Follow later
projections or normalization separately. A feature gate can coexist with an
attention description; preserve an attributed name while explaining the actual
operation. A gate value's range alone establishes neither fault-probability
semantics nor sensor removal. Input-dependent coefficients with fixed trained
parameters are also different from online parameter learning; resource savings
require a verified execution path rather than merely small weights.

For soft thresholding with a nonnegative threshold, identify the transformed
quantity (P87 p.3 Eq.(4); P88 p.3 Eq.(2)). The map sets values inside the threshold
interval to zero and reduces larger magnitudes while retaining their signs.
Applying it to feature values does not prune network parameters. A threshold
computed from each input by fixed trained weights can vary without online
learning. Follow the later bypass or fusion: a zero on this branch need not be a
zero in the final representation. Small magnitude alone does not identify noise;
describe shrinkage positively and reserve a measured denoising claim for matching
evidence. Do not silently import P88's printed sigmoid formulas: at zero their
denominator vanishes, contradicting the stated bounded range. The scoped base
definition does not certify the complete source module or its implementation.

For origin analysis, distinguish the initiating disturbance, the earliest observed response and the model's selected node. A learned directed graph, a graph-load redistribution score and a real change to plant operation are different objects (P13/P16). Preserve a valid conditional causal-effect estimate from observational data when its target and identifying assumptions are stated; do not require a physical trial for every causal sentence. Conversely, a predictive relation or simulated graph attack alone does not identify a physical effect. Use the [interpretation evidence check](experiment-evidence-design.md#7-interpretation-design) for the corresponding claims, not as a compulsory addition to ordinary classification.

For `multiscale convolution`, state what varies across branches or layers and along which input axis. Kernel extent, dilation, stride and preceding layers jointly affect the input support; do not equate a kernel width with the full network's receptive field or a measured physical time constant. The checked base-name examples P01/P11/P15 use different branch supports, with addition or concatenation of their outputs. Their complete proposed block names remain attributed. A valid architectural `local/global` description need not claim physical process scales; a spectral-separation or plant-wide interpretation needs its own stated basis. For abstracts and contributions, connect the combined features to their actual next use instead of adding an unsupported physical benefit.

For fusion wording, identify the operands and next consumer before choosing a more specific name. P01 pp.4-5 combines stage representations, P03 pp.4-5 weights attention-derived features, and P14 p.4 concatenates multiscale features before classification. Addition and concatenation can both implement feature fusion; neither automatically implements attention, a gate or a learned alignment. Combining classifier predictions is a different level from combining their hidden features, even if both use a weighted sum. In the abstract, connect the actual outputs to their next use instead of relabeling every combination as the same module. In contributions, explain the supported advance rather than treating a more elaborate fusion name as the advance.

Do not force a rigid aggregation-versus-fusion taxonomy onto source wording. P02 p.5, Section 3.3.2 and Eq.(31), calls its weighted combination of pooled features aggregation; P03 Eq.(17) calls a related combination of different representations fusion. Their complete component names are not thereby interchangeable or multi-source general categories. P02 also calls one input max pooling in prose but defines it by an average in Eq.(28); retain that ambiguity when borrowing implementation details rather than silently choosing the more convenient word. An attributed terminology example does not certify the source's complete algorithm.

For pooling, state which axis is reduced, which axes remain and what consumes the output. P01 p.4 pools each stage's encoded features before a separate stage-fusion operation: `global` pooling within one input does not itself model whole-plant relations. Mean, maximum and covariance pooling are different computations, not stylistic alternatives (P02 p.4 uses covariance-based pooling). Symmetry of a mean/max reduction over encoded positions does not make the whole model insensitive to raw-input order; the preceding encoder may already encode that order. Describe the actual summary and its next use, without automatically claiming denoising or diagnostic improvement.

Check the averaging set and denominator. Equal averaging of unit means and a mean over all nodes differ when unit sizes differ. For a verified masked mean, exclude only the positions defined as padding or unobserved; a measured zero remains a valid value. P13 Eq.(9) averages node features before projection and activation: the readout is learned, but the displayed averaging coefficients are uniform. A later projection does not establish learned node weights. Use the [scoped pooling record](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope), not a new name for every summary-to-gate or summary-to-predictor path.

For soft assignments, identify the assigned object, candidate groups/centers, normalization axis and downstream use. P33/P48 define sample-to-cluster weights, not variable-to-group weights. A normalized assignment vector is still distinct from the hard label obtained by a later argmax, and from an attention vector that merely weights a sum. Preserve a genuine soft assignment when implemented, but do not infer physical modes, fuzzy memberships or calibrated uncertainty from normalization alone. In an abstract, connect the assigned representations to their actual next operation; keep index-level details in the method unless needed to resolve ambiguity.

For `mask`, `sparse` and `constraint`, inspect where the operation acts. A zero-valued attention edge, zeroed logit, excluded class and unexecuted expert are different outcomes. Finite zeroed logits still receive positive softmax probability; ordinary dense softmax also does not establish sparse execution. Likewise, a block-diagonal graph restricts that graph operation, not necessarily later feature mixing or physical dependence between units. Keep the abstract's benefit at the level the full computation supports.

For a compression or selection claim, follow tensor sizes and the retained execution graph. P74's smaller query set changes the attention-score operation while its output still includes the other channel-value tokens; selective weighting is not proof of a smaller represented set. Zero weights may remain stored and executed densely, while actual channel removal may reduce later tensor dimensions. Neither operation alone establishes fewer required sensors or measured speed. Preserve an accurately defined removal operation rather than banning it because another source only reweights features.

A fixed parameter mask that zeros selected scalar weights can accurately be
described as unstructured weight pruning even when tensor shapes stay unchanged.
Distinguish the nonzero-weight count, allocated parameter slots, serialized bytes
and executed operations. The named operation does not establish a resource gain.
Conversely, clipping all weights to an interval changes their range, not their
membership in a retained subset. P76's background wording conflicts with the
original WGAN clipping step; its own input-gradient penalty is a third operation.
Preserve source attribution while describing the verified computation. See the
[name-admission check](engineering-application-terminology-bank.md#0-admit-names-not-search-counts)
before promoting complete names to shared recommendations.

Also record **where the modified object is used**. A masked encoder copy may
supply a training view while the original encoder supplies predictions. That
relationship can be useful without making the deployed model smaller. Do not
confuse a parameter mask with a missing-measurement mask, graph-edge removal or
channel deletion. Keep the actual training and retained prediction paths clear
in the abstract, contribution and overview, without inventing a new module name.

When pruned model variants are prepared and retrained before evaluation, keep
that preparation distinct from a runtime policy that selects an existing variant
or routes a task elsewhere (P85 p.4). Input-dependent model choice need not update
any predictor weights. Specify what an accuracy constraint uses: a candidate's
estimated aggregate accuracy is not the realized correctness of every prediction.
A modeled computation-cost relation can support a simulation result under that
relation, not automatically device latency. Connect the selected model to the
actual fault decision and preserve the evaluation level in the result sentence.

For **structural reparameterization**, describe the trained structure, parameter conversion and retained inference structure. P45 pp.4-5 and P132 pp.5-6 support compatible convolution-branch conversion as a scoped base operation; their full named methods remain attributed. This changes the representation of a computation, whereas pruning selects parameters or connections and distillation supplies a learning objective. These operations can coexist. The Gaussian reparameterization used in a VAE concerns latent sampling, not inference-branch merging.

Exact conversion depends on the operations. With fixed inference statistics, convolution and batch normalization can be folded into an affine map; retain the actual variance/epsilon and bias terms. Check compatible shapes, kernel alignment, padding, stride, grouping and activation placement before claiming equivalent outputs. Adding affine branches before a shared activation is not generally equivalent to averaging separately activated heads. Input-batch-dependent normalization also changes the computation. Numerical agreement on checked inputs supports the tested implementation, not all-input equivalence by itself.

Keep the writing proportional: explain the conversion once in Methods, connect the retained predictor to its engineering purpose, and report resource measurements where available. Fewer inference branches alone do not establish faster execution or lower measured peak memory. A complete conversion name or a published formula does not remove these checks.

## Topic-Specific Terms

For **soft sensing**, name the estimated quantity and the measurements available to estimate it. In P57, `primary` and `secondary` describe target/input roles, not an importance ranking or the first and second physical sensors. A target's earlier observed values can also be inputs if released by the prediction time; a past process timestamp alone does not establish that a delayed assay was available. Distinguish training targets, historical target inputs, current estimates and future targets before polishing their names. Keep `predict` when it is an ordinary statistical verb; a forecasting claim additionally needs a future target relative to when the estimate is issued. Use the [scoped base-name record](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope), not a new literal translation of every sensor name.

- **Multi-rate observation:** distinguish differences between streams from variation within one stream. Different fixed periods can coexist with noncoincident timestamps; timestamp mismatch does not require each stream to have irregular intervals. Irregular timing, multiple rates and missing entries may also coexist. Define `asynchronous` in the actual acquisition or control context rather than imposing one cross-field meaning. P08/P73 define rate groups and observed subsets; P24 explicitly models unequal sample intervals. These are related observation settings, not one interchangeable module family.

For the related quantities, use the [sampling and timing lookup](#sampling-and-timing-lookup). It connects common words to their objects and units rather than treating each problem name as a complete terminology map.

For problem-only wording, use the [observation availability/counting profile](problem-first-classification.md#observation-availability-and-counting)
before selecting a method. A grid blank, a lost expected acquisition and a
late-released value can require different descriptions and denominators.

- **Limited supervision:** few-shot counts labeled examples; zero-shot requires a clear unseen-class definition and available semantics; semi-supervision uses labeled and unlabeled data; weak supervision may use bags or coarse labels; self-supervision specifies how targets arise. These settings are not interchangeable. See P05-P06 and P17-P22.
- **Fuzzy models:** membership degree is not automatically a calibrated probability; define the actual membership and aggregation. A fuzzy clustering layer does not necessarily contain linguistic rules. An evidential uncertainty score is a different object unless the method establishes a connection. See P07 and P27-P29, P33.
- **Knowledge-guided models:** distinguish expert rules, process topology, physical laws and learned similarities. A prior's provenance and role matter more than the adjective. See P04, P12-P14.
- **Quality-related diagnosis:** identify the actual target: a product inspection category, a quantitative quality measurement, or a decision about whether a process fault affects quality. These support different claims. Classification of defect labels does not identify the responsible unit or fault cause. Do not require a quality-related/unrelated decomposition when the method has none; do not omit one when it defines the method's decision. See P01, P09 and P16, and [the task distinctions](topic-playbooks.md#10-interpretability-localization-root-cause-and-trust). Avoid repeating incidental defect names throughout the abstract and experiment overview.

| Direction-specific choice | Meaning to retain | Check before editing |
|---|---|---|
| conditional drift / concept drift | A change in a specified distribution, not one universal shift definition | Which of `P(X)`, `P(Y)`, `P(X|Y)` or `P(Y|X)` changes, and which is assumed stable? P30 uses a particular class-conditional definition. |
| event-triggered learning / sampling / alarm | Respectively a learning update, acquisition event or diagnostic output | What triggers what, and is the required measurement or label available then? P27 concerns learning updates. |
| generation condition / operating condition | The former may be a fault label or health indicator; the latter describes operating circumstances | Do not replace generic conditioning with operating-condition language without checking its variable. See P32. |
| diffusion step / acquisition time | Model noising/denoising iteration versus measurement time | Do not describe diffusion steps as physical temporal evolution or sensor-noise removal by default. See P32, P35. |
| reservoir state / process state | A recurrent model's internal state versus a defined process state | The reservoir in P28 is a computational object, not a physical tank. |
| slow feature / quality-related feature | Temporal variation and target relevance are separate properties | Which objective or equation relates the feature to quality? See P34. |
| filtering / smoothing | State estimation from observations up to the target time versus estimation also using later observations | Specify the estimation time and information cutoff. Training smoothing, delayed retrospective estimates and current-time predictions have different roles; P34 separates fitting from online estimation. |
| efficiency / real time | A specified resource comparison versus meeting a decision-time requirement | Identify training, generation or prediction cost and the timing boundary; parameter count does not establish latency. |
| task balancing / load balancing | Training influence across prediction tasks versus distribution of work or expert usage | P36 balances task gradients; this does not imply sparse routing or device-load balancing. |
| cross-modal alignment / synchronization | Learned representation compatibility versus paired acquisition timing | P38 separates acquisition synchronization, token construction and cross-modal attention; equal feature dimensions do not prove temporal pairing. |
| local outside-class / unknown fault | Outside one sub-classifier's label set versus unknown to the whole system | P37's pairwise OOD class does not by itself establish system-level novel-fault detection. |

For operating-condition terms, use the [problem-level profile](problem-first-classification.md#operating-conditions-and-cross-condition-problems) before editing a title or gap. New conditions, temporal changes and unseen fault classes are different statements. Read both conditional directions and the stated stable quantities; a change in class frequencies alone does not prove a fixed-class-conditional label-shift setting.

### Sampling And Timing Lookup

Use only the rows relevant to the sentence. These are quantity distinctions,
not new mechanism names or a requirement to list every clock in an abstract.
Identify the acquisition object first, then its model representation.

| Term or description | Object and units | Writing decision |
|---|---|---|
| sampling period; nominal sampling period | A fixed or scheduled separation between acquisitions, in seconds or another time unit | Distinguish the intended schedule from the intervals actually observed. A lost scheduled measurement can lengthen an observed gap without changing the nominal period. |
| sampling interval; time interval between observations | A specified timestamp difference, in time units | Define the endpoints. Adjacent intervals `t_i - t_(i-1)` differ from the all-pairs separations `abs(t_i - t_j)` in P24 p.4, Eq.(10). An interval matrix is not necessarily a vector of gaps since the previous sample. |
| sampling frequency / sampling rate | Acquisitions per unit time in the stated measurement stream | For uniform sampling, `f = 1 / Delta t`: a longer period means a lower frequency. Keep the acquisition rate distinct from oscillation frequencies in the measured process and from the rate of a resampled model input. |
| rate-group index; interval multiplier | A group identifier or a defined dimensionless ratio | Neither is automatically a frequency in Hz. Read the definition before saying a larger index means faster acquisition; a larger period multiplier means slower acquisition when the reference period is fixed. |
| reference time grid; grid spacing | The timestamps and spacing used to organize model inputs | State whether grid entries are acquired, held, interpolated or unobserved. A common grid need not be a clock shared by all sensors; a held value is not a new acquisition. |
| window length; window stride; output interval | Respectively the input extent, displacement between windows and time between issued predictions | Specify whether length/stride counts native observations, grid positions or physical time. A sample count alone need not determine duration for irregular observations; output cadence need not equal sensor cadence. |

For irregular observations, a declared average-rate statistic can be useful,
but does not make the intervals equal. The reciprocal of the mean interval
and the mean of reciprocal intervals generally differ. State which statistic
and observation span were used when reporting a numerical rate.

Sequence position, time since the latest measurement, assay-release delay
and physical process lag have different endpoints or roles even when some are
measured in seconds. Name the actual timing input and its recipient rather
than inventing a time-qualified gate or module. For availability and missingness,
follow the [observation profile](problem-first-classification.md#observation-availability-and-counting).

P34 pp.4-5 and P73 p.3 define rate groups and available measurements; P23 p.2
explicitly describes complete uniform streams whose shared-grid display has
uncollected entries. P24 pp.3-4 instead defines irregular observations and
pairwise elapsed times. Preserve these differences when adapting a source's
wording. The [Chinese wording checks](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope)
verify the base period/interval/frequency words, not every compound label above.

### Rate Conversion And Interpolation

Describe the actual operation on the stated axis. These distinctions help write
preprocessing and comparator settings; they do not prescribe preprocessing or
admit a new industrial module name.

| Wording | Operation to verify | Keep distinct |
|---|---|---|
| downsampling; temporal subsampling | Retaining selected time positions. For every `M`th observation of a uniform stream, the output rate is `f_in / M`; the starting offset also matters. | Selecting observations is not averaging a time bin, filtering, or changing which variables are measured. Do not add an unreported filter. |
| time-series resampling | Forming a sequence on specified output times, possibly by selection, interpolation or filtered rate conversion. | A changed model-input grid does not change the original sensor clock. Resampling training examples to alter class balance is a different use of the word. |
| interpolation | Estimating values at specified positions between known observations with the stated rule and coordinate, such as elapsed time rather than array index. | Estimation outside the supported interval is extrapolation. A completed value is not a newly acquired measurement; using observations unavailable at the prediction time needs a different evaluation claim. Retrospective interpolation is not inherently invalid. |
| upsampling | Increasing sequence resolution using the operation actually defined by the source or implementation. | Zero insertion, holding, interpolation and learned prediction are different computations. Neither a longer array nor a higher output-grid rate establishes new measured information. |

P23 p.2 defines temporal subsampling for rate matching; P34 p.7 describes it in
soft-sensor comparators. This is paired industrial usage of downsampling, not
proof that every model must discard fast observations or that every reduction
harms diagnosis. P73 p.7 separately describes deliberately resampled benchmark
streams; retain that construction rather than presenting their rates as native
acquisition. P23's use of upsampling for predicted low-rate values is a
source-specific usage, not a definition of every numerical upsampling operator.

For implementation semantics, the official [rate-conversion guide](https://www.mathworks.com/help/dsp/ug/design-of-decimatorsinterpolators.html)
separates selection, zero insertion and filtered conversion; the
[resample documentation](https://www.mathworks.com/help/signal/ref/resample.html)
distinguishes its different calling forms. Where spectral preservation matters,
check the actual filtering and output bandwidth before claiming alias-free
conversion. Do not assume every resampling call filters, or infer physical
information recovery from smoothing. Filter support, delay compensation and
observation availability matter for a time-specific prediction.

The official Chinese [downsample](https://ww2.mathworks.cn/help/signal/ref/downsample.html),
[upsample](https://ww2.mathworks.cn/help/signal/ref/upsample.html) and
[resampling guide](https://ww2.mathworks.cn/help/signal/ug/signal-resampling.html)
support 下采样, 上采样, 重采样, 插值 and the documented 抽取 convention. These
are numerical terminology checks, not additional industrial-paper evidence or
a universal equivalence between `decimation` and unfiltered point selection.

### Alignment: State The Object And Criterion

Use `alignment` with the object it actually constrains, not as a synonym for fusion or recovered information.

| Intended operation | What establishes the description | What does not follow |
|---|---|---|
| Acquisition/time correspondence | Timestamp, trigger, lag or event-matching rule linking observations | Equal tensor length or embedding width alone does not pair physical events. |
| Dimensional compatibility | Projection or reshaping to a specified length/width | It need not interpolate measurements or estimate missing values; P08 p.6 maps encoded sequences to a common length. |
| Distribution alignment | A defined statistical or adversarial objective on specified feature populations, as in P10/P44 | A marginal-distribution objective does not by itself align individual pairs or preserve class meanings. Class-conditional objectives require their actual label or pseudolabel source. |
| Pair/representation agreement | A specified relation between paired or contrasted representations, as in P08 | The existence of an agreement objective is not proof of physical synchronization, causality or complete information retention. |

For MMD, name both compared distributions and whether the quantity is a training objective or evaluation statistic. Matching two marginals is not the same as measuring mutual information, which depends on a joint distribution; some dependence criteria compare a joint distribution with a product distribution, so inspect the operands rather than rejecting every possible connection. A kernel discrepancy decreasing on fixed operands supports that limited observation, not automatically more shared diagnostic information. For abstract wording, retain the actual operation and intended task role; put unsupported interpretations and needed evidence in the author note, not a string of defensive qualifications in the replacement sentence.

## Fuzzy Rule Outputs

For a predictor that combines local rule outputs using normalized activations,
trace the quantities rather than using `membership` for the entire computation:

`input representation -> membership degrees -> rule activations -> normalized rule weights -> local-output combination -> task output`

P27 Eqs.(4)-(6) uses this relationship for quality regression. P77 Eqs.(3)-(7)
combines local class scores before a class-axis softmax. The input match, product
activation, rule weight, local consequent and final class probability are
different objects. Membership values need not sum to one unless that partition
is defined; normalization across rules does not make rules fault classes.
Combining scores and then applying softmax generally differs from combining
already-softmaxed probabilities. Preserve the actual order and legitimate class
probability output without claiming empirical calibration from normalization.
Other fuzzy inference systems need their own output and aggregation definitions;
this checked path is not a mandatory architecture for every fuzzy model.

Name the local consequent and its aggregation separately. A constant consequent
and an affine function of the input are different local models; input-dependent
rule weights can make either complete mapping nonlinear. With antecedent
functions fixed, the combined numerical score can be linear in consequent
coefficients without being affine in the input. Joint antecedent/consequent
fitting and any later softmax need their actual objectives. The scoped P77/P108
TSK record does not make every Gaussian-weighted model the same classifier,
or turn its numerical rules into expert-defined physical regimes.

Identify the domain of the rule inputs. A learned latent coordinate can support
a numerical fuzzy predictor without a verified physical label such as high
temperature. Conversely, physically defined inputs and documented linguistic
rules can support a readable interpretation; do not ban that interpretation
merely because another model uses embeddings. State whether rules come from
experts, numerical fitting or both. Centers, widths and consequent coefficients
can be learned without input-conditioned predictions becoming online training.

In an abstract, connect the matching and rule output to the actual quality or
diagnostic decision. If a consistency loss shapes rule activations during
training, name that recipient instead of inventing another inference-time fusion
module. Keep detailed quantity checks in author notes; see the
[base-name and translation record](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope).

## Evidential Classification Quantities

For the checked nonnegative-evidence, unit-prior form in P52/P75, use the actual definitions: `alpha_k = e_k + 1`, `S = sum_k alpha_k`, `b_k = e_k/S`, `u = K/S`, and expected class probability `p_k = alpha_k/S = b_k + u/K`. The belief masses sum to `1-u`; the class probabilities sum to one. `S` includes the prior contribution K, so it is not just the learned evidence sum or an acquired-sample count. A different prior or evidential regression model needs its own definitions; do not impose this form on every method with `evidential` in its name.

An input-dependent Dirichlet output is not automatically a sequential Bayesian update or online parameter learning. Equal expected class probabilities can accompany different concentration and uncertainty masses. Scaling evidence before adding the prior is not the same operation as scaling alpha; inspect the actual operands before interpreting a strength change. A smaller u therefore does not itself mean a smaller error probability, a known-class input, or a proportional increase in diagnostic reliability. Conversely, expected probabilities remain legitimate model outputs; do not ban probability language merely because belief masses and uncertainty are also present. Specify what `confidence` refers to when the distinction matters.

Connect each output to its actual consumer: a class decision may use p, while a rejection rule may use u. If the method has no rejection consumer, do not invent one. A trained head's evidence is not physical testimony or a generic feature weight, and the head alone is not a Dempster combination rule. Complete source-specific names remain attributed; the [base-name record](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope) supports only the stated class-evidence formulation. Keep these semantic checks in author notes unless needed to define the method in prose.

In results about a defined calibration bin, report the observed frequency and confidence gap for that bin. Carry the scope in the result itself, for example, `Confidence agrees with observed accuracy in this bin, whereas the comparison model has a larger confidence-accuracy gap.` When no population-wide claim remains, put the reason for refusing such a guarantee in the author note rather than repeating it as a closing negative sentence. Retain a substantive negative finding or necessary limitation when it changes the result's interpretation.

## Combining Belief Masses

When the implemented operation is Dempster's rule, identify the common hypothesis
frame and the mass assigned to its subsets. For nonempty A, the normalized rule
is `m(A) = sum_{B intersect C = A} m1(B)m2(C)/(1-K)`, where
`K = sum_{B intersect C = empty} m1(B)m2(C)` and `m(empty)=0`.
It requires `K < 1`; for `K = 1`, the normalized expression is undefined.
A declared abstention or an explicitly specified alternative can handle that
case, but adding an epsilon silently changes the computation. Keep numerical
tolerances and fallback behavior in Methods rather than inventing them while
polishing an abstract. The [definition record](engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope)
separates the base rule from source-specific improved designs.

Keep the objects distinct: a softmax-weighted feature sum combines feature
vectors, a class-evidence head constructs masses, and the rule combines mass
functions. Source discounting, when actually implemented with `0 <= r <= 1`, can
scale non-total masses by r and assign `1-r+r*m(Theta)` to the total frame; it is not merely
renormalizing the surviving singleton masses. Define whether the total-frame
mass represents uncommitted support, and distinguish Theta from the empty set.
Separate heads or sensors do not alone establish independent evidence. Nor is
an agreement-derived or learned weight automatically calibrated reliability.

Connect combined masses to the actual task decision. If a probability transform
is used, state its definition; the mass on a set of hypotheses is not already a
probability for one class. Do not silently substitute class renormalization,
discard total-frame mass, or add rejection to a classifier that has none. A
positive abstract can connect source outputs, the distinguishing combination
principle and the final decision without reciting the full algebra. Put unresolved
source-dependence and calibration checks in author notes unless they qualify a
retained claim. A correct base formula is not itself a new contribution.

## Fault detection rates and fault-class recall

In process monitoring, a detector may assign each observation a normal or faulty status. Define the evaluation unit with the rate. A *false alarm rate* computed over normal samples divides the count that signal a fault by the number of normal samples. A sample-level *fault detection rate* counts faulty samples that signal any fault, using all faulty samples as its denominator. Chen et al. distinguish false alarms, fault detection and detection delay in plant-wide monitoring (PDF pp. 7–9, Tables III–IV). Lou et al. give the separate pre-fault and post-fault sample denominators in their Tennessee Eastman case (Table 4). In other studies the denominator may be a number of runs or a duration. State how consecutive decisions become alarm events before reporting an event count or a delay. [Chen et al., IEEE Transactions on Industrial Informatics](https://doi.org/10.1109/TII.2019.2893125) · [Lou et al., Scientific Reports](https://doi.org/10.1038/s41598-021-02676-3)

For a multiclass diagnostic classifier, *recall for a fault class* counts predictions of that particular class among its true samples. Assigning a faulty sample to another fault class detects an abnormality under a binary collapse and misses the correct diagnosis. If the manuscript uses *false-positive rate* (FPR), identify the positive outcome. “FPR on normal samples” is appropriate when any fault prediction on a normal input counts as a false positive. For a classifier that can refer an input for inspection, report its referral handling and denominator as well. Li et al. define class-specific recall before computing weighted F1 (PDF pp. 6–7, Eqs. 12–13). [Li et al., IEEE Transactions on Industrial Informatics](https://doi.org/10.1109/TII.2024.3523590)

**Worked example.** Of 20 welds with defect A, a classifier calls 12 A, five B and three normal. Recall for A is 12/20. If any defect prediction counts as detection, 17/20 of these A welds are detected. The false-positive rate on sound welds requires a separate count of sound welds and their predictions.

## Reporting And Scope

**Red lines are conditional, not banned strings.** For each term record the precise assertion that must be removed, what evidence would permit it and a narrower replacement. Four field examples:

| Do not write under this condition | Say instead, if true | What would change the decision? |
|---|---|---|
| “concept drift was detected” from only a change in input histograms | “the distribution of the monitored inputs shifted” | Define the conditional relationship meant by drift and examine suitable outcome or other identifying evidence; P30 p.2 uses an explicit distributional definition. |
| “the agent diagnosed the fault” when it only picked a tool | “the router selected the diagnostic routine; the routine predicted the fault class” | An end-to-end *system* claim may be valid when evaluated, but name the actual predictor when attributing a decision. |
| “sampling frequency decreased” because an event-driven sensor had one longer gap | “the interval between these observations increased” | Establish a changed acquisition schedule to describe a new nominal sampling frequency; irregular intervals and several fixed rates are not synonyms (P24/P73). |
| “real-time on the edge” from fewer weights alone | “the model has fewer trainable parameters than [matched baseline]” | End-to-end timing on the intended system under stated deadlines and workload. Even measured throughput differs from single-request latency (P45/P74). |

`Real-world data` describes provenance, not online operation. Do not routinely prefix it with `offline`; retain the distinction if retrospective versus prospective evaluation matters. Class imbalance belongs in dataset/metric analysis when relevant. Mention it in an abstract or contribution only when it is part of the research problem or supported advance, not merely a property of one case.

`Offline assay` may accurately identify a laboratory measurement procedure or delayed quality label; it is not the same as calling every industrial dataset offline. `Online` may identify sequential computation or actual live evaluation; define which. Deployment requires operational integration, and shadow-mode evaluation does not demonstrate closed-loop benefit.

Task names also require definitions. Detection may denote an alarm, while diagnosis may identify a fault class, location or cause; published usage varies (P02). Inspect the target and evaluation before correcting a name. Quality prediction may target a continuous measurement or a quality category (P09); class labels must not be rewritten as continuous quality variables for apparent consistency.

In continuous monitoring, `window-level`, `pointwise`, `point-adjusted` and `event-level` describe distinct evaluation objects or scoring rules. A positive window does not locate the anomalous point inside it. Filling a labeled interval after one hit changes the reported score, not the emitted alarm times; P07 and P22 use different choices. `Inference time` measures a defined computation, while `detection delay` relates an actual alarm to a reference onset and required information availability. `Early warning` additionally needs a defined advance-warning target; fast computation alone supplies none of these temporal claims. See [monitoring evaluation](experiment-evidence-design.md#continuous-monitoring-what-is-scored-and-when).

`Experimental settings` is a useful ordinary heading. `Evaluation protocol` is also legitimate when a reproducible evaluation procedure is genuinely being defined. An author's preference against it is not a field-wide ban.

The non-negotiable restrictions concern false meaning: fabricated results/citations, invented input semantics, unsupported causal/deployment/generalization claims, and concealed selection leakage. No ordinary word alone establishes any of these failures.
