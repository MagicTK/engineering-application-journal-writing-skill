---
name: engineering-journal-rigor-review
description: Perform a submission-level rigor review of an engineering-application journal manuscript. Use to evaluate engineering significance, argument coherence, methodological correctness, evidence relevance, experimental fairness, numerical consistency, citation integrity, terminology, reproducibility, claim scope, and presentation before submission to leading IEEE, Elsevier, IFAC, or related journals. Use this canonical version for English-language requests; use the -zh mirror for Chinese-language requests.
---

# Engineering Journal Rigor Review

[中文执行版](../../skills-zh/engineering-journal-rigor-review-zh/SKILL.md)

Suite version: `4.5.1`

Audit a decision from [the equation to the conclusion](../../references/from-method-to-findings.md). Verify figure declarations, numbering, first mentions and rendered pages, and check the population behind each result. Resolve unclear operations against the [wording guide](../../references/process-wording-guide.md).

## Mission

Review the manuscript as an engineering-journal referee, not only as a language editor or ML benchmark reviewer.

Lead with actionable findings. Distinguish manuscript errors, unsupported claims, missing evidence, author decisions, and optional improvements.

<!-- invariant: no-fabrication -->
<!-- invariant: cross-paper-substantive-delta -->
<!-- invariant: authoritative-source-lock -->
<!-- invariant: claim-evidence-alignment -->
<!-- invariant: layout-lock -->
<!-- invariant: calibrated-claims -->

When local source is available, [review the paragraph sequence](../../references/engineering-revision-pass.md#check-the-paragraph-sequence-against-the-manuscript). Review repeated openings, figure-led paragraphs and premature case names in context.

## 1. Establish Review Scope

Record:

- target journal or journal class;
- manuscript archetype;
- engineering task and claimed contribution;
- authoritative source/PDF version;
- confirmed incomplete experiments or placeholders;
- author-defined content, data, and layout locks.

Review the latest manuscript, tables, figures, bibliography, and available experiment notes together.

## 2. Review Dimensions

Before inspecting headline results, write a short review contract containing the manuscript's strongest intended claim, the minimum evidence needed to support it, and the conditions that would force the claim to be weakened. This reduces result-driven rationalization during review.

Score or assess nine dimensions:

1. **Engineering significance**: Is the practical problem important and well defined?
2. **Positioning and novelty**: Is the gap literature-grounded and nontrivial?
3. **Argument coherence**: Do problem, design, claims, and evidence form one chain?
4. **Methodological correctness**: Are assumptions, formulas, symbols, dimensions, and operations coherent?
5. **Evidence relevance**: Does each experiment test the claim attached to it?
6. **Experimental rigor**: Are splits, comparisons, metrics, ablations, and settings fair and reproducible?
7. **Scope calibration**: Are robustness, generalization, interpretation, and practical claims bounded correctly?
8. **Source and data integrity**: Are citations, results, captions, tables, and prose consistent?
9. **Presentation quality**: Are terminology, figures, tables, captions, and layout readable and professional?

## 3. Severity Levels

- **Critical**: invalidates a central claim, task, result, or submission artifact.
- **Major**: materially weakens novelty, correctness, evidence, reproducibility, or interpretation.
- **Minor**: should be fixed but does not change the central conclusion.
- **Suggestion**: optional improvement with a clear benefit.

Do not inflate style preferences into major findings.

## 4. Engineering Significance Audit

Check whether:

- the industrial object and decision objective are explicit;
- the difficult condition arises from process, sensing, operation, data, or workflow;
- the method addresses a real requirement rather than a generic representation gap;
- the output has a defined diagnostic, predictive, monitoring, control, or inspection role;
- practical relevance is supported by the case-study design.

For background-driven papers, verify that the process mechanism truly shapes the method. For general methods, verify that the abstraction is broader than one dataset but not universal.

## 5. Positioning And Novelty Audit

Check:

- representative engineering and method literature;
- current target-journal terminology;
- closest methods and their assumptions;
- absence of strawman criticism;
- novelty at problem, method, integration, evidence, or system level;
- contribution items that map to method and experiments.

Flag novelty claims based only on renaming known modules.

### Cross-Paper Contribution Review

For related studies, trace reused data/modules/code and attribution, the actual mechanism change, operating assumptions, new capability and isolating evidence. Use [the cross-paper delta record](../../assets/templates/cross-paper-delta.md). Familiar tasks do not invalidate independent follow-up work; a focused adaptation can be legitimate. Conversely, names, seeds, arbitrary subset changes or rewritten prose alone do not justify a separate paper. Recommend merging or dropping unsupported standalone claims; similarity software does not replace substantive review. Track A/B/C does not determine venue tier or relax evidence standards. Apply [contribution boundaries](../../references/research-planning-and-contribution.md).

## 6. Argument Coherence Audit

Build this map:

`observation -> gap -> requirement -> design -> claim -> evidence -> conclusion`

Flag:

- motivated problems not addressed by the method;
- modules without a role in the stated requirement;
- contributions without the evidence they need, whether analysis, experiments or operational validation;
- experiments unrelated to claims;
- conclusions that introduce new claims;
- benchmark and real-world cases presented as interchangeable.

## 7. Method And Mathematics Audit

Check:

- problem definition and information available at inference time;
- set, partition, mask, graph, direction, and constraint definitions;
- symbol uniqueness and dimensions;
- predicted probabilities versus predicted labels;
- stage/rate/cluster/class indices;
- objective terms and weights;
- consistency between equations, captions, diagrams, and prose;
- whether equations add necessary formal meaning;
- whether domain knowledge is defined and introduced at the correct operation.

Do not demand more formulas when prose is clearer. For a central mathematical claim, test a minimal example before accepting the wording: zeroing a finite logit does not exclude its class after softmax; row and column normalization have different denominators; a block-diagonal operator does not prove physical independence. Check shapes, reduction axes and subsequent operations against the implementation when available. Treat an unavailable implementation as a verification limit, not permission to silently repair the method. A published reference can motivate this check but cannot override the mathematics.

## 8. Evidence And Experiment Audit

For each main claim, identify the required evidence type. Check:

- data provenance and split unit;
- leakage from adjacent windows, repeated products, future labels, or normalization;
- comparison relevance and information access;
- reproducibility of input adaptations and settings;
- main comparison and ablation alignment;
- plausible robustness conditions;
- sensitivity of scientifically important parameters;
- metric suitability for imbalance and class-wise diagnosis;
- uncertainty when small differences matter;
- interpretation validation beyond attractive visualizations.

Use the [experiment-evidence guide](../../references/experiment-evidence-design.md).

## 9. Numerical And Cross-Artifact Audit

Recompute or compare where possible:

- sample totals and split counts;
- weighted averages from class support;
- main full-model and ablation full-model values;
- Abstract/Introduction/Conclusion values against tables;
- figure labels and captions against source data;
- metric names and percentage/percentage-point wording;
- method names and variants across prose and tables;
- bibliography entries and citation keys.

Classify an issue as transcription, arithmetic, version mismatch, missing result, or scientific inconsistency.

## 10. Claim-Scope Audit

Evidence needed:

| Claim | Minimum evidence |
|---|---|
| improvement | fair comparison |
| component contribution | valid isolating comparison, intervention or analysis |
| robustness | evaluation spanning the claimed disturbance/condition range |
| generalization | independent held-out evidence for the claimed population or transfer setting |
| interpretability | validation against process, label, perturbation, or expert evidence |
| efficiency | parameters/FLOPs/time/memory as claimed |
| engineering relevance | task-grounded evidence under meaningful engineering conditions; not automatically field validation |
| production applicability | evidence from the claimed production setting, with acquisition and selection scope |
| deployment | evaluated actual operational integration, with advisory/shadow/closed-loop scope stated |

Downgrade wording when evidence cannot be expanded. Check comparator, metric and aggregation level before accepting `best`, `all classes` or `consistently`; an aggregate lead is not class-wise dominance. See the [consistency ledger](../../references/experiment-evidence-design.md#9-consistency-ledger).

## 11. Terminology And Presentation Audit

Check:

- engineering objects introduced before model objects;
- process variables versus channels;
- domain/expert/prior knowledge usage;
- real-world, industrial, online, and deployment wording;
- abbreviations defined once;
- section and paragraph functions;
- caption independence and readability;
- table font and figure placement against author locks;
- blank columns, isolated text, tiny labels, and float order in the rendered PDF.

## 12. Independent Review Passes

When scope permits, perform separate passes before synthesis:

1. engineering/domain reviewer;
2. method/math reviewer;
3. experiment/data reviewer;
4. writing/terminology reviewer;
5. adversarial reviewer testing the strongest claim.

Do not let one pass see and merely repeat another pass's verdict. Merge duplicate findings afterward.

If the task is to answer received comments and verify corresponding revisions, use [review response](../engineering-review-response/SKILL.md). For iterative research evidence handoffs use [the collaboration workflow](../../references/research-collaboration-workflow.md).

## 13. Review Output

Write findings first, ordered by severity. Each finding contains:

- ID and severity;
- location;
- observed issue;
- why it matters;
- exact fix or required decision;
- evidence/source used to identify it.

Then provide:

- strengths that should be preserved;
- manuscript-level verdict: ready, minor revision, major revision, or blocked;
- direct-fix list;
- author-decision list;
- experiment-owner list, limited to genuine inconsistencies or missing evidence.

Do not bury critical issues in a long general summary.

## 14. Revision Verification

After revision:

- check every critical and major finding;
- verify that fixes did not create new numerical or layout inconsistencies;
- recompile and inspect affected pages when LaTeX is available;
- run a final citation/reference check;
- distinguish resolved, partially resolved, accepted limitation, and unresolved.

## 15. Quality Gate

A manuscript is submission-ready only when:

- no central claim lacks relevant evidence;
- the method is mathematically and semantically coherent;
- data splits and comparison settings are defensible;
- numbers agree across artifacts;
- citations are real and correctly used;
- engineering significance remains visible;
- claims remain within tested scope;
- the latest source compiles and the rendered manuscript is professionally readable;
- remaining author tasks are short, specific, and non-duplicative.

For a full manuscript, use [Revise the engineering argument and its evidence](../../references/manuscript-coherence-and-comparative-visuals.md) from first draft through the final read after copyediting.

## Cross-check with the manuscript

Ask a reader to identify the inputs, operation and consumer from the printed framework and detail figures; verify their answer against the method and the evidence. See [cross-figure checks and revision roles](../../references/manuscript-coherence-and-comparative-visuals.md).

## Challenge the mechanism before accepting a revision

For each leading claim, identify an observable change in the final decision and a competing explanation. Check whether a preliminary rule can bypass the learned component. If two components changed together, compare all four combinations on the same eligible cases when stored predictions permit it. Report which cases change, which become correct, and which newly fail. Distinguish the scope of a paired diagnostic intervention from the full test population.

Classify each result as a fitted example, a held-out evaluation, a retrospective reanalysis, or a prospective replication. A verified source package establishes reproducibility of the manuscript. A recommendation on the research also requires evidence about the competing explanation. Record the specific claim to withdraw or narrow if that evidence fails.

## Verify the comparator and the event clock

For every statement that an outcome rose or fell, name the two methods, the same eligible cases, and the denominator. Read the two counts from the original tables or confusion matrices. If the text switches references, include all relevant counts in one sentence or row. Verify changes on paired samples. A wrong fault label that changes to a normal prediction during a fault is a missed alarm. Aggregate accuracy can stay constant while the type of error changes.

For paired windows with one true class and one prediction per method, verify that corrections, new errors and switches between wrong labels sum to all changed decisions. Corrections minus new errors must equal the change in the number correct. For a transition out of a specific error, use windows with that true class and starting prediction as the denominator. Count abstentions separately.

For adjustments to flow and pressure, verify the starting input for each contrast on the same windows and fitted model. Compare the joint adjustment with the original input for the total change, and with the flow-only adjustment for the additional change from adjusting pressure. To assess pressure adjustment alone, compare it directly with the original input while leaving flow unchanged. Recount transitions from each starting prediction.

When a decision requires consecutive windows, identify the clock origin, event boundary, treatment of a straddling window, and the time at which confirmation is recorded. Check earlier windows for the same fault. Distinguish the first confirmation in the record, the first confirmation after the event, an alarm that persists across onset, and an alarm that recurs after a gap. Trace the wording from the abstract to the conclusion.

When a diagram illustrates a calculation, compare its example with actual sample counts. Equal-length records cannot test the benefit of balancing records by length. A second run under the same schedule supplies another record. Evidence for transfer to another condition requires a documented change in process operation.

## Match each check to the version it covers

Compare the manuscript, included files, figures, and bibliography against the versions named in the review and publication records. A later author edit can explain a difference between a local copy and a server proof. Preserve that edit and repeat the checks it affects. Verify the printed references as well as the entries actually cited.

Keep distinct records for independent scientific review, source retrieval, server compilation, and language review. A language panel that does not load leaves the review pending. Record the source version, visible suggestions, items actually read, decisions, and remaining issues after reopening the panel.

## Audit the cases supporting the main result

Count unique trajectories as well as windows and runs. Check how much of the apparent evidence comes from repeated constant segments. Report the largest contributing class and repeat the comparison without it. Preserve the sign of any reversal. A zero count of accepted normal windows leaves conditional accuracy for normal windows undefined. Report coverage and count the excluded windows explicitly.

When two rules give the same total, compare their selections by identity. If they exchange examples, report their outcomes. A numerical equivalence check against an exact solver tests the calculation. Evidence for industrial decisions requires separate comparisons on appropriate held-out records.

## Check the limits of a score correction

For a bounded change to class scores, ask whether the recorded class can tie for first place under the global bound, then under the bound for that window. Compare with the actual direction and predicted class. A small gap between the two leading scores says little about a third class. Use true labels for retrospective checks only.

Compare a fixed correction estimated on training records with a window-specific correction on the same classifier. Name the baseline in each sentence that reports a change. Identify whether any gain arose before the fault. With only one source condition, explicitly check which losses require pairs of source conditions and whether those losses were active.

## Check what a change in input descriptions can establish

Ask which fields the intervention changed and which identifiers still reveal the variable. Permuting entire instrument descriptions may change names, units, and roles together. Compare this intervention with a targeted exchange between instruments with the same units and roles. Verify the actual tokens and check whether the model still receives a channel identifier.

For the same frozen model and measurements, count changes in class probabilities, changes in the predicted class, and corrections of earlier errors separately. Check whether new false alarms offset genuine corrections. A probability shift alone does not establish a diagnostic benefit. If a comparison requires refitting, report its training data, initialization, and trainable capacity separately.

When the same fault code denotes different events in two case studies, inspect the typeset pages at publication width. Identify the process and fault in the first sentence after a page break and in any table caption that could be read alongside the other case.

## Check whether improved reconstruction prevents diagnostic errors

Compare the decision rules at a common threshold and again at matched coverage. In the first comparison, count additional decisions and their errors. In the second, match the number of decisions within each fold and identify the cases that entered or left the selected set.

State when the ranking and tie rules were chosen. If either method falls short of the planned coverage, report the achieved coverage and leave error at the planned level unestimated. With no accepted normal cases, the conditional false alarm rate is undefined.

For a classifier that must assign every case, count corrected errors and new errors on the same windows. Among the new errors, count those for which reconstruction improved. Trace their true and predicted classes before recommending a longer history or a stricter constraint.

## Check reconstruction near the diagnostic decision

When gaps of different lengths end at the same decision time, changing the length can change both the last available measurement and the samples being scored. Compare each method over the full gap and over the same final samples. Use predictions made at the same cutoff.

For each length, count windows where the method reduces the error over the full gap but increases it near the decision. Count the reverse cases and ties separately. Report how many runs contribute to each count. State which windows enter each mean.

Compare absolute errors as well as rankings. A method can lose to the reference less often as the gap grows even while its own error rises. Check whether the reference also deteriorates. Evidence of fewer diagnostic errors requires paired fault predictions.

## Verify names from variables to modules

Trace a module back to its inputs and reconstruct its diagnostic output from those inputs. Check whether the normalization set includes the query itself. Report visible terms, internal identifiers and unused files separately.

[Five checks and the cross-rate attention example](../../references/operation-names.md)

## Match the conclusion to the observation population

Check the raw denominator, independent unit and retained subset for every contrast. Repeated windows, fitted records, independent runs in a development release and the separate test release can all have legitimate but different roles. Identify whether the intervention changed at fitting time, decision time or both. If a scalar diagnostic score ranks faults well while the classification rule raises frequent false alarms, preserve both findings. A plot of class probabilities describes model outputs even if the same projection method is also used to plot internal features.

## Check whether a change in scores can alter the diagnosis

For a correction limited to two classes, compare the higher corrected score with the final scores of every other class. A smaller loss within the pair can leave another class in first place. Check both corrections and new errors on the same records.

For a fixed classifier whose pairwise score differences are affine in one mixing weight, a class that wins at both endpoints under a fixed class order wins throughout the interval. If endpoint winners differ, the class labels alone generally cannot identify the weights that recover the recorded class. That check needs the endpoint scores or their differences from a common reference for all classes. Distinguish a bound on possible corrections from the result at the weight selected on validation data. A nonlinear operation after mixing requires a fresh derivation.
