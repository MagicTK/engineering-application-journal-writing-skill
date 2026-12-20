---
name: engineering-experiment-evidence-design
description: Design, audit, and organize experimental evidence for engineering-application journal papers. Use for benchmark and real-world case roles, data splits, comparison methods, ablations, robustness, sensitivity, interpretability, statistical reporting, numerical consistency, reproducibility, or deciding which claims current results can support. Use this canonical version for English-language requests; use the -zh mirror for Chinese-language requests.
---

# Engineering Experiment And Evidence Design

[中文执行版](../../skills-zh/engineering-experiment-evidence-design-zh/SKILL.md)

Suite version: `4.5.1`

Select the [comparison for the industrial problem](../../references/industrial-argument-routes.md), then write [separate case openings](../../references/from-method-to-findings.md). Check which observations and labels exist in each case before interpreting errors.

## Mission

Make every experiment answer a scientific or engineering question. Replace result accumulation with a traceable evidence chain:

`claim -> appropriate evidence -> data/assumptions and controls -> metric or derivation -> evidence artifact -> allowed conclusion`

<!-- invariant: no-fabrication -->
<!-- invariant: verified-data-version -->
<!-- invariant: claim-evidence-alignment -->
<!-- invariant: result-dependent-artifacts -->
<!-- invariant: calibrated-claims -->

## 1. Start With Claims

Classify each intended claim:

- `structural`: a specified mathematical/architectural property under stated assumptions;
- `resource`: a reusable data/annotation/benchmark capability with documented provenance and access conditions;
- `comparative`: method improves a measured outcome;
- `component`: a module contributes to the outcome;
- `robustness`: performance remains acceptable under disturbances;
- `generalization`: prediction on new samples from a stated population, or transfer across defined conditions, sites, products or domains;
- `interpretability`: outputs correspond to meaningful process or fault information;
- `efficiency`: resources, latency, or model size are reduced;
- `practical`: method is useful under tested industrial conditions;
- `deployment`: method operates in an actual online workflow.

Each claim type requires different evidence. Accuracy on one split cannot support all of them.

## 2. Build A Claim-Evidence Matrix

| Claim | Evidence required | Case/data | Controls | Metric | Artifact | Status | Allowed wording |
|---|---|---|---|---|---|---|---|

Use `planned`, `available`, `verified`, `inconsistent`, or `missing` for status.

## 3. Assign Case-Study Roles

### Benchmark

Use the benchmark's documented settings for relevant comparisons and mechanism analysis. Verify label provenance, controlled factors, and repeatability rather than assuming them from its name; choose ablation, sensitivity, robustness, or class-wise analysis only when it answers the claim.

### Real-World Industrial Case

Describe measured process conditions, data and label provenance, the variation actually present, and the engineering interpretation. Production-source measurements may still contain artificial fault injections or restricted operating coverage; distinguish these facts rather than calling all conditions and faults real.

Dataset properties should appear at the level where they affect evidence. For class imbalance, report counts with the data, handling with the settings, metric consequences with the metric definitions, and affected-class behavior with the results. Keep it out of high-level summaries unless imbalance is the research problem or a claimed contribution.

### Single Background-Driven Case

Use for operational value, condition coverage, current practice comparison, and process-informed analysis. Add a benchmark only if it tests a genuinely transferable claim.

Do not call two datasets complementary unless their evidential roles are stated.

### Inherit Verified Dataset Versions

Reuse source-verified settings before asking the author. Record source version/page or file/config/hash, raw points, windows, independent events, class range, sampling interval, condition splits and unlabeled-data access; same dataset name is not a version identifier. Use [the data-version record](../../assets/templates/data-version-record.md) when these facts affect comparability. Diagnose transcription/export conflicts before proposing a matched rerun; do not silently blend result populations.

A simulator or equipment manual can give the unit of a physical flow while the exported column holds a valve command or a scaled reading. Trace the field from the dictionary to the release before applying a conversion or embedding its unit. Retain the released scale and record an unknown unit when that link is undocumented.

Define low-label, few-shot, zero labeled target-condition data, and unseen fault-class zero-shot separately. Labels reserved for final evaluation cannot select the model. Training-query supervision, documented validation-query model selection and labels acquired through a declared active-learning pool have different, potentially valid roles; identify the actual stage and permissions. Do not invent a validation split to justify selection. Adjacent/non-overlapping windows do not by themselves constitute independent shots. Verify the actual condition-by-class file matrix rather than assuming a full factorial dataset. Apply [task and representation boundaries](../../references/research-planning-and-contribution.md) when missingness, tokenization, multi-label claims, or early-fault timing matters.

## 4. Audit Data Provenance And Splits

Record:

- sample unit: point, window, run, batch, product, campaign, machine, or site;
- label source and annotation timing;
- training, validation, and testing separation unit;
- window overlap and adjacency;
- normalization statistics and where they are estimated;
- missing-value and resampling operations;
- future, downstream, or privileged information;
- repeated products, runs, patients, machines, or production campaigns;
- class distribution and imbalance handling.

Prevent leakage across the operational unit that matters. A random window split may be invalid when adjacent windows come from the same run or product. If the available files cannot be traced to distinct acquisitions, report the file and window counts and leave the number of independent acquisitions unresolved.

For windows labeled from a control log, state whether the classifier is meant to identify the command in effect or the resulting physical state. The process response can still be changing while the command is constant. To label an interval as settled, give the independent basis for that label, such as measured responses meeting a stated settling criterion. Compare methods using the same target, treatment of transitions, and eligible test windows.

Across operating points, the same disturbance label can cover different intervention histories. Count the windows from each acquisition that share a command setting and elapsed time since the change. Check the preceding setting and dwell time where the process has memory. Distinguish matching interventions across acquisitions from comparing two classifiers on the same target window. Assess repeatability at the level of the original acquisitions.

For an evaluation on a second data release, document the frozen parameters, column mapping, overlap check, and any shared simulator or production source. Choose the sampling unit before scoring. Report both absolute scores and the paired difference with its interval, including a small or reversed difference. Say which fitted models and which population of runs the interval covers.

To test how a fitted routing mechanism affects predictions, keep local inputs and weights fixed and record both routing decisions and final predictions for each object. Count changed routes per eligible stage and changed diagnoses per product or window. Check archived discrete decisions and numerical outputs separately. If numerical tolerances or eligibility rules change, retain the original check and document when the change was made relative to examining the new results.

For a classifier that combines a base score with an optional branch, record the weight chosen on source validation for each fit and transfer direction. When the selected weight is zero, verify identical target decisions and attribute those predictions to the base classifier. If zero weight wins by a tie on the source-validation criterion, report the tied candidates and the declared tie rule. A claim that every positive weight performed worse requires validation scores for those candidates. For distance-based normalized weights over historical references, report the highest-weight reference’s absolute distance in the fitted standardized coordinates alongside its weight. The normalized weight expresses preference among available references. On the same windows, distinguish corrections, newly introduced errors, and switches between incorrect classes. Report class-specific consequences, including false alarms during normal operation, when accuracy and macro-F1 give different impressions.

When several fits classify the same rare cases, link their predictions by physical sample. Give the total number of distinct samples in the class, how many were detected at least once, and the number of fits that detected each one. For a paired intervention, report errors corrected and introduced per fit alongside this sample coverage.

## 5. Choose Comparisons By Assumption

Use a layered comparison set when appropriate:

- established statistical or machine-learning method;
- standard deep-learning architecture;
- relevant current time-series or multimodal method;
- strongest industrial or task-specific method;
- proposed method.

For every method, record implementation source, input adaptation, hyperparameter selection, information access, and whether results were reproduced or cited. Do not present methods with different prediction-time information as equal-access competitors. A clearly labeled reference with extra inputs may be reported separately; explain its purpose and access in the [comparison record](../../references/experiment-evidence-design.md#4-comparison-fairness-record).

Separate the industrial challenge from the method family with [the taxonomy](../../references/industrial-ai-taxonomy.md). A preprocessing strategy used to make a comparison method accept the input is not automatically a separate comparison method. Describe its construction and declared data access: training and any separately defined validation data for source-only selection, or permitted target measurements for declared adaptation. Labels reserved for final scoring cannot select the input construction.

To test whether other instruments carry information specific to the current window, compare their current readings with readings from an earlier, nonoverlapping window of the same trajectory. State the lag in time units. When the clock and availability match, keep the fitted predictor, target readings, relative sampling positions, and availability indicators fixed. Score both inputs and a common reference on the same eligible targets. Aggregate errors at the level of independent acquisitions and report which variables benefit from current readings and which still benefit from earlier readings. Evaluate any claimed diagnostic gain on independent fault records.

## 6. Design Ablations Around Contributions

Give each core design claim evidence appropriate to its scope. When a component can be meaningfully intervened on, an ablation can compare:

- full model;
- one component removed or replaced at a time;
- structurally meaningful alternative;
- same training and evaluation setting.

Avoid arbitrary combinations that cannot be interpreted. A coupled component may need a valid replacement or joint-interaction test rather than deletion. A correct derivation can establish a structural property within its assumptions; empirical benefit and numerical implementation claims need their own appropriate evidence. A validity-only control need not become another novelty item. If a full-model result is reused, it must match the main comparison. Independently repeated runs under the same settings may differ; identify their run populations rather than forcing numerical equality.

For a mechanism comparison, name the operation replaced, the components held fixed and the parameters refitted. If the replacement also changes model capacity, the measured difference applies to the full replacement. A different architecture evaluated on the same inputs answers which complete predictor performed better under those conditions. Record when its design was specified and its implementation fixed relative to disclosure of the first test results. For a design implemented after those results became known, state how its checkpoint was selected and whether the same test set was reused.

To isolate the effect of an adaptation procedure, match the labeled units and the target information available at each stage. Report optimizer updates and window draws per update separately. Equal update counts can hide different sample budgets. Even with identical draws, check whether corresponding layers started with the same weights. Call early and final models checkpoints of one fit only when the training history connects them.

## 7. Use Sensitivity Selectively

Analyze only parameters central to the scientific mechanism or practical operation:

- diagnostic window or patch length;
- number of groups, clusters, bands, or stages;
- rate factors or sampling intervals;
- knowledge/gating strength;
- latent size when capacity affects the claim;
- threshold when it affects decisions.

A sensitivity curve should answer whether the method is stable, why a setting is chosen, or how an engineering trade-off behaves.

## 8. Design Robustness And Generalization Tests

Match disturbances to plausible conditions:

- sensor noise, drift, missing values, or corruption;
- class imbalance or limited labels;
- changing load, recipe, product, stage, or working condition;
- unseen fault, machine, site, or production period;
- visual interference, environmental disturbance, or communication delay.

Specify severity and test conditions. A single perturbed point supports a narrow robustness observation, not robustness across a range. For generalization, a leakage-safe independent random split can assess new samples from the same population; cross-condition/site/time transfer requires the corresponding separation. Check acquisition dependence before treating random samples as independent.

Separate a change in physical operating point from a change in which measurements the acquisition system requests. For the first question, hold the instrument dictionary and fault type fixed. Match intervention history and elapsed time when relevant. Compare the measured distributions, then fit at one setting and evaluate at the other using identical inputs for competing readouts. For the second question, change the specification on the same underlying windows. Record whether model weights, normalization, individual-record mixing coefficients or population estimates can change at deployment. Distinguish paired windows from independent acquisitions when interpreting either result.

## 9. Treat Interpretation As Evidence, Not Decoration

Define what an interpretation artifact is expected to show:

- variable or stage contribution;
- fault-relevant time/frequency region;
- process-consistent interaction;
- localized abnormal region;
- learned grouping or topology;
- failure case or uncertainty.

Low-dimensional projections, attention maps, heatmaps, and clustering do not prove causality. Validate them with process knowledge, labels, perturbation, expert review, or task-specific annotations where possible.

A confusion matrix is optional, not a default requirement. Include it only when class-pair errors answer an important engineering question that is not already visible in class-wise metrics or a more diagnostic analysis.

## 10. Report Metrics Correctly

Choose metrics based on task and class distribution:

- class-wise precision, recall, and F1 for diagnostic categories;
- macro-F1 for equal class importance;
- support-weighted averages for the evaluated sample distribution, which need not equal operational prevalence;
- AUROC/AUPRC for detection when appropriate;
- localization metrics for spatial or variable localization;
- prediction errors for quality/soft-sensor tasks.

State averaging definitions. Recompute aggregates from class support when possible. Do not mix macro, micro, weighted, and overall accuracy in prose.

Export the inference weights and fitted preprocessing constants, omitting optimizer state and training-only branches. Reload the package and compare its decisions with the source checkpoint on the same inputs. For windowed diagnosis, name the start and end events, such as reading a completed window and returning its class. Identify the checkpoint timed. If it was a warm-up model, measure the selected final classifier before reporting its latency.

## 11. Statistical And Reproducibility Discipline

Use repeated runs, uncertainty, or statistical tests when stochastic variation could change the conclusion, especially for small gains. Match the repetition plan and independent units to the claim and budget; a single reported run does not support statistical significance. Apply [the evidence guide](../../references/experiment-evidence-design.md) for constraint interactions, noise-label semantics, explanation perturbations, and repetition design; use [the efficiency and routing playbooks](../../references/topic-playbooks.md) for MoE or end-to-end cost claims.

Record:

- framework and hardware;
- optimizer and learning-rate schedule;
- key model settings;
- training selection rule;
- comparison-method settings;
- data preparation;
- seeds or repeated-run policy when available.

Use placeholders only for genuinely missing author inputs, and list them once.

## 12. Numerical Consistency Audit

Check:

- class-wise values against aggregate values;
- main full model against ablation full model;
- Abstract and Conclusion against latest tables;
- figures against source data;
- percentages versus percentage points;
- metric names and directions;
- class counts and split totals;
- benchmark and real-world result versions.

Flag transcription errors separately from missing experiments.

When a multiclass diagnosis also triggers a normal/fault alarm, match the two models on the same test objects and training repetitions. Count normal objects called faulty and faulty objects called normal using their respective class totals. A wrong fault subtype still triggers an alarm. Report both rates and their paired directions alongside the multiclass score when the operational interpretation depends on them. Estimate uncertainty at the independent run or batch level.

Report score ranking, alarms under the original multiclass decision, and performance at a separately calibrated binary alarm threshold as distinct results. To compare them, align the fitted models and evaluation records. For ranking, give the fault score, the positive and negative groups, the pairing unit, and the treatment of ties. Disclose a post hoc analysis. For the original decision, give the count of truly normal records assigned any fault and the normal denominator. Strong ranking can coexist with frequent normal alarms. A separate operating point requires calibration and evaluation of its own.

For a binary alarm, identify the score, the rule for a tie at the threshold, and the normal runs used to set that threshold for each fitted model. Report the nominal calibration budget alongside the false-alarm and miss rates actually observed on the same target records. Changing the calibration population can change which model misses fewer faults. A source threshold frozen before target scoring answers a deployment question. Calibrating on other folds of an already examined test release answers a retrospective comparison at similar achieved rates. Identify any overlap with checkpoint selection. If uncertainty is intended to include threshold estimation, resample independent calibration runs and test runs separately and recalibrate in each draw. An interval from resampling target runs alone conditions on the frozen fits and thresholds.

When a common alarm budget is set on measurement configurations available during fitting, report the achieved false-alarm and miss rates for each unseen configuration and their variation across fits.

When recall rises for one fault class, check how often each fitted model predicts that same class on truly normal records. Use the same test records for both models. Report the change in correct calls among records of the fault class and the change in false calls among normal records, with each group’s denominator. Identify the fitted pair covered by the comparison. If the fault was chosen after inspecting the results, describe the comparison as a post hoc error analysis.

When an analysis selects confident and correct predictions, identify the class score, its threshold, and the reference labels. Count the records meeting the confidence threshold, those classified correctly, and those meeting both conditions. Give the true-class counts in the intersection. If no normal records qualify, report the false-alarm count and its denominator among all normal records before selection. A conditional rate for normal operation is then undefined. Limit the finding for the selected records to the fault classes they represent.

When two criteria score the same proposed target class, match their scores and predicted classes by window. Count disagreements about passing the thresholds and disagreements between the two predicted classes separately. If selection requires both criteria to pass, count the windows passing only the first criterion and those passing only the second. For each group with reference labels available for audit, report how many correct targets were discarded and how many incorrect targets were excluded. Plot successive checkpoints of the same student fit on development records. Report the selected checkpoint's performance on independent test records separately.

When a comparison table reuses published results, check both the mean and its reported spread against the source for the same method, class, and metric. If the spread alone has changed, locate the newer run record or correct that cell. For a sensitivity sweep, check a stated minimum or maximum against every tested setting, including the endpoints. When a regenerated plot carries an older seed in its file metadata, identify the checkpoint and the plotting inputs before naming the run in the paper.

## 13. Result Writing

For each subsection:

1. state the question;
2. identify the relevant comparison or condition;
3. report the result precisely;
4. interpret it through the design and engineering context;
5. state the boundary when needed.

Do not describe every cell. Focus on results that change the paper's argument.

When recomputable scores or predictions on the same evaluation cohort answer the discussion question, give the main-text table to that measured comparison. Include the shared denominator and the decision rule used for each rate. Keep unfinished ablation questions, controls, and required outputs in the experiment handoff. If a retained claim depends on those measurements, identify the missing evidence in the text.

Use `experimental settings`, `data preparation`, or direct factual description for ordinary settings. `Evaluation protocol` is legitimate for a defined split, access, repetition, or scoring procedure, including an established benchmark procedure; it need not itself be the research contribution. Do not rename a valid procedure merely to avoid the word.

Preserve author-approved table font size, width, grouping, and float order. If a table does not fit, revise its scientific content or column design before shrinking text. Use [figure and LaTeX guidance](../../references/figure-and-latex-production.md) for evidence-bearing artifacts.

## 14. Human Handoff

Return a short list split into:

1. **Confirmed inconsistency**: values or descriptions that conflict.
2. **Missing evidence**: an intended claim has no adequate test.
3. **Author decision**: scientific framing or experiment scope needs approval.
4. **Direct fix completed**: transcription or wording already corrected.

Do not ask the experiment owner to reconfirm information already present and consistent.

Read the expanded [evidence design guide](../../references/experiment-evidence-design.md) when auditing a full manuscript.

## 15. Quality Gate

Evidence is ready only when:

- each retained contribution has claim-appropriate evidence, whether empirical, analytical or resource-validation evidence; a separate model-deletion row is not mandatory for every contribution;
- comparisons have fair information access;
- splits match the real operational unit;
- aggregate and class-wise values are consistent;
- robustness/generalization claims match test diversity;
- interpretation has a validation route;
- practical relevance is not inflated into deployment;
- unresolved tasks are precise and assignable.

For a full manuscript, use [Revise the engineering argument and its evidence](../../references/manuscript-coherence-and-comparative-visuals.md) from first draft through the final read after copyediting.

## Cross-check with the manuscript

Give the next reviewer the unit held out, the training and selection information, the relevant control and the claim affected by a negative result. See [cross-figure checks and revision roles](../../references/manuscript-coherence-and-comparative-visuals.md).

## Check that the proposed comparison can answer the question

For a removal or masking experiment, count the observations eligible for removal in each group. Work out whether the stated rule can produce each planned subgroup and how many observations it removes on average. If point and block removal produce different losses, match retained counts before attributing a difference to temporal placement. Report the number of eligible pairs or parent runs for every conditional rate. When that count is zero, the rate cannot be estimated.

In a paired comparison, identify what changes between the two views. The correctness of a fixed teacher prediction against the same label is constant within a pair, even when the student input changes. A prediction recomputed on the reduced view can change. State which of these quantities the experiment measures before interpreting an acceptance rate.

When a feature description, grouping, or metadata assignment can act as a stable identifier, separate two questions. Changing the assignment at inference with weights fixed tests sensitivity to the mapping seen during fitting. Fitting once with each assignment and testing each model with its own assignment tests their relative value under training. If both questions matter, put the two fits in rows and both query assignments in columns. Use identical query observations throughout and record the support records, initialization, and sampling decisions shared by the fits. A result for one alternative supports a comparison with that alternative. To isolate the meaning of a description, also consider which units, instrument types, and amounts of missing information the reassignment changes.

To distinguish a physical change in operating point from a change in input composition, identify which inlet settings, loads, recipes, or production conditions actually vary. A pair of views built from the same underlying record can isolate the effect of changing the measurement dictionary. A physical transfer test requires records acquired under different documented conditions, with a common dictionary if the aim is to isolate that change. Count independent acquisitions for each condition and disturbance before counting derived windows. A reverse-direction fit reuses its parent recordings. If a reference paper and a local archive give different class definitions, keep both distributions separate until plate or run identifiers and a label mapping have been verified.

For nested support budgets, record the labeled trajectories and the independent acquisition groups represented in each allocation. If repeated allocations share group identifiers, report the size of their union before using the results to discuss variability. Distinguish a group with no eligible prediction targets from a measured error of zero, even if its training-loss contribution is set to zero. To test what one branch contributes at inference, keep the fitted classifier, encoder parameters, and queries fixed and change only that branch. Retraining a branch-free model answers a separate question about learning.

When reporting an expected proportion under a sampler, identify the training stage, the order of the draws, and the unit given equal weight in the average. Drawing several examples after a single class draw can change a positive-pair proportion even when the total batch size stays fixed. Label a value derived from the sampling rule as an expectation. Measure the realized proportion from the actual draw log.

For a perturbation at the input of a frozen model, trace the same observations through the comparison method's own preprocessing. A diagnostic control can bypass that step. Name the control in its caption and give the full comparator its own result. A change at the embedding establishes sensitivity at that layer. Assess any claimed benefit to the final prediction on matched held-out cases.

To test sensitivity to sample order, reverse the selected values at their original observation times. Reversing whole time–value pairs and then sorting by distinct timestamps restores the original sequence. Keep the mask, other variables and normalization constants fixed. Count windows in which the values actually change. If a sample enters several branches, identify any disabled features or flags by variable and trace which paths still receive the reordered values. Shifting the sampling phase can select different measurements.

For known-class diagnosis with several reference conditions, check which classes are present across all fitting acquisitions and which conditions cover every class on their own. An absolute classifier can serve a task with full class coverage across acquisitions even if no single condition supplies a complete reference. If only one reference qualifies, its normalized weight is one for every query. Such a transfer can test adding a reference score. Testing reference choice requires more than one eligible alternative.

When comparing a nonlinear window transformation with averaging first, state where the mean is taken and what receives equal weight. Averaging within each acquisition before transforming can produce a different answer from transforming the grand mean. Report the change in the transformed statistic in its own units. Interpreting the difference as within-acquisition variance requires a variance decomposition valid for that transformation.

When a comparison subsamples a periodic acquisition schedule, count the window-start phases that the chosen stride actually tests. A stride divisible by every sampling period can give thousands of test windows at a single phase. Score each comparator on the same window identifiers, training allocation, and optimization seed before comparing their errors. Report repeated-fit results on the full test grid separately. If normal-state recall collapses, use the already fitted classifiers to check whether the error is present on the training trajectories as well. Identify any exact training windows reused in this diagnostic.

For windows replayed on training trajectories, separate exact draws from partial overlap. Match observations by trajectory, time and variable. Take the union across training draws before reporting the fraction of distinct observed positions covered. Check separately which trajectories contributed to normalization. A window never drawn in full can still share nearly all its observations with training.

In semisupervised diagnosis, distinguish a change to the auxiliary objective from a change in access to unlabeled records. To attribute a gain to those records, fix the labeled allocation, architecture, objectives, model-selection protocol and held-out evaluation. Fit with and without the extra unlabeled examples. Where only a predictor or loss has been removed, attribute the comparison to that intervention and identify the data-access question that remains open.

If a training example includes neighboring records, apply the visibility restriction to each neighbor at its original position. Closing the gaps changes which records fall inside the window. Refit preprocessing statistics and reference banks using only records visible to that fit, and verify the identities actually read. Evaluate both fits on the same held-out records with the same input visibility.

If access to extra training records changes which cases reach a fallback branch, compare both complete systems on the same full test set. Compare the branch predictions on the cases both systems send to that branch. Report each system’s referral coverage and their overlap as counts out of the eligible test total and as percentages. The overlap count is the denominator for the paired branch comparison. If shared hyperparameters were chosen only during development with the full training pool, state that the comparison is conditional on those settings.

For a model trained on complete and partially observed views, identify the fitting records and views used to normalize each descriptor. A coverage fraction can be constant in the original windows and variable after artificial masking. Measure its numerical range before and after scaling on permitted fitting windows. To isolate an unstable scale, keep the center, examples, masks and initial weights fixed and compare the resulting input and output ranges. Report this as a preprocessing check. Diagnostic performance requires trained models evaluated on held-out acquisitions.

When a predictor learns from both measurement values and an acquisition schedule, fit a separate timing-and-availability control on the same fitting records. Select its penalty on the same grouped folds and compare both frozen predictors against a fitting-only mean on identical validation targets. Report each variable’s error in its own units before summarizing relative reductions. To distinguish tracking a trajectory from estimating its mean level, center each model’s residuals within that trajectory and compare the remaining squared errors. Evaluate any claimed diagnostic benefit on independent labeled queries.

## Identify the clock and the unit that carries a label

For consecutive production records, verify whether adjacent rows represent adjacent products, retained positions after sampling, or elapsed time. Describe an imposed sampling schedule by its variable groups, periods, phase convention, and origin. Keep it separate from the instrument schedule. Record the label owner of each window and the last observation available to the classifier. Check the underlying record identifiers for overlap between support and evaluation windows.

Count independent units, decisions, and repeated fits separately. With a fixed set of test episodes, report changes among correct identification, a wrong fault class, and a missed fault. On normal episodes, distinguish the first eligible decision from any alarm during the entire observation period.

## Separate screening, ranking, and student performance

For a teacher trained on process records, log the class proposed on the original input, the class supported by the reduced measurements, and the class assigned by the trained student separately. Identify the denominator of each comparison. Match the number selected within each predicted class. If pooled results and individual runs disagree, repeat the matching within run and predicted class, retaining the original comparison. A predicted-class quota cannot guarantee coverage of the true normal state.

Hold eligibility fixed before comparing ranking rules. Compare confidence alone, confidence after the common screening step, the unnormalized margin, and the proposed relative margin. Count the shared and exclusive selections, then check the errors in the exchanged windows. Recompute the difference leaving one predicted class out at a time. Mark analyses prompted by observed outcomes as exploratory. A comparison of fixed teacher predictions does not establish how a newly trained student would perform.

## Evaluate the timing of fault decisions

Separate the interval before an intervention from the interval when it is active. Count false alarms before onset, any alarm during the intervention, and correct identification of the fault during the intervention. Keep the same windows across scoring rules. A change from one incorrect fault label to the normal state removes an alarm while leaving the number correctly classified unchanged.

Set the decision clock independently of the intervention. Define how to handle a window crossing onset, the number of consecutive predictions required for confirmation, and how to treat an event that ends without confirmation. Report the first qualifying sequence and whether that same alarm was already active or had ceased before onset. Compare rules within each fitted model and each recording. Multiple fits of one trial do not provide multiple physical interventions.

## Compare fitted models on a common set of runs

For a retrospective comparison, list the runs used to fit each model, estimate its normalization statistics, select its settings, or choose its checkpoint. Exclude the union of those runs from the common evaluation pool. State which other analyses have used the remaining records. A run excluded from a particular fit may already have informed another baseline or a choice of fault class. Keep this analysis separate from the planned test.

When performance may change over the course of a disturbance, define the early and late windows before scoring. Match their sampling phases and use the same elapsed times for normal records. Report the paired difference at each time and its direction in each training allocation. Keep both windows and all predictions from the same independent run together when resampling. Count fitted models, decisions, and independent runs separately.

For a fault that the model identifies more often, measure how often it also assigns that label during normal operation. On the same windows, distinguish a missed fault from a fault assigned to the wrong class. A method can reduce missed alarms and still give the operator the wrong diagnosis more often.

## Separate changes in classifier fitting from changes in the test input

When a label belongs to the last product in a sequence, compare its measurements with those of an earlier product at the same sampling phase. Keep the window summary, feature dimension, labeled products and test set fixed. Check whether the summary already includes the last product.

If the features have the same meaning and scale at both positions, fit a classifier for each position. Evaluate each classifier with both inputs. Give the four scores for each allocation of labels. Compare inputs within each fitted classifier before comparing the two refitted systems.

A large difference between the refitted systems can coexist with little change when the test input alone moves. Report which normal products and which defect classes account for the difference. State how many distinct products supplied labels across repeated allocations.

## Preserve the comparison the author asked to make

For an experiment design, recover the earlier table and identify which columns specify conditions and which require observed outcomes. Put the comparison methods in the rows. Give the denominator for each rate in the heading or caption. Keep matched results and adverse observations. A dash can denote a pending outcome only if the caption defines it. Explain infeasible comparisons separately.

Use the [table and figure handoff](../../assets/templates/experiment-design-handoff.md) to preserve original row labels, planned ablations, sensitivity axes and the locations of the figures. Distinguish a count derived from the sampling schedule from measured diagnostic performance.

## Separate changes in a decision rule and a classifier

A rule may classify some records directly and send the rest to a classifier. If training changes both components, check that each classifier can process every record referred by either rule. Where the saved outputs permit, cross the two rules with the two classifiers on the same evaluation records. Retain each component's fitted preprocessing. A fixed rule holds the referred records constant. A different rule can change both the direct decisions and the cases that reach the classifier.

Let $S_{ij}$ be the same performance measure for rule $i$ and classifier $j$. Report the four combinations. Along one path the changes are $S_{10}-S_{00}$ and $S_{11}-S_{10}$. Along the other they are $S_{01}-S_{00}$ and $S_{11}-S_{01}$. Both paths must sum to $S_{11}-S_{00}$. If the two paths assign different gains to a component, condition its contribution on the companion component. With outputs only for the original referrals, restrict the classifier comparison to their intersection and report its size.
