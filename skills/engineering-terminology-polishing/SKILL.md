---
name: engineering-terminology-polishing
description: Polish English or Chinese engineering-application journal prose while preserving technical meaning, formulas, citations, confirmed results, and layout. Use to remove computer-science-conference phrasing, improve engineering terminology, paragraph transitions, sentence rhythm, claim calibration, and author voice in industrial, control, automation, process, and equipment papers. Use this canonical version for English-language requests, regardless of manuscript language; use the -zh mirror for Chinese-language requests.
---

# Engineering Terminology And Polishing

Trace one engineering decision across the terms, equations, figures and experimental records. Check [sentence roles and transitions](../../references/section-patterns.md) and review [actions and objects](../../references/verb-object-choices.md) with the [phrase index](../../references/phrase-coverage.md).

[中文执行版](../../skills-zh/engineering-terminology-polishing-zh/SKILL.md)

Suite version: `4.5.1`

Use the [process wording guide](../../references/process-wording-guide.md) and [local phrase check](../../scripts/check_phrase_contexts.py) to compare the verb and its object in engineering and method papers separately. Inspect the original pages and the next sentence before revising.

For each recurring term, identify the measurement, action, and decision in the [terminology examples](../../references/engineering-revision-pass.md). Distinguish features from their source coefficients and a descriptive label from an established method name.

Before delivery, [explain why the method fits the process](../../references/engineering-revision-pass.md#explain-why-the-method-fits-the-process). Check repeated openings across paragraphs. State the engineering observation or claim before directing the reader to a figure. Avoid figure-led openings in body paragraphs.

## Mission

Improve precision, readability, and engineering register without changing the science.

Polishing is constrained revision, not rewriting by instinct.

Read [argument and prose craft](../../references/argument-and-prose-craft.md) when revising argument flow, prior-work comparisons, contribution framing, or defensive prose. Its procedures and engineering examples are self-contained.

<!-- invariant: authoritative-source-lock -->
<!-- invariant: layout-lock -->
<!-- invariant: calibrated-claims -->
<!-- invariant: anti-defensive-writing -->
<!-- invariant: multiple-innovation-routes -->
<!-- invariant: author-manuscript-separation -->

## 1. Establish Locks

Before editing, identify:

- authoritative manuscript version;
- content that may or may not be rewritten;
- confirmed terminology, formulas, citations, and numerical values;
- author-defined figure/table placement and style;
- target journal and language;
- author writing samples or preferred wording.

If the task is language-only, do not alter equations, experimental settings, results, references, floats, table fonts, or figure sizes.

When both an uploaded archive and a live collaborative manuscript exist, compare their current contents before choosing the revision base. Reused filenames do not establish version identity. Review active LaTeX and the compiled PDF; exclude comments and disabled branches from findings about published text. Keep local revision, author approval, online synchronization, and verified online compilation as separate states.

When changing an operation or output name, [trace the corresponding figure labels](../../references/figure-and-latex-production.md#match-each-mark-to-an-operation) to the same mathematical object. A stage summary, a routing weight and a class prediction play distinct roles. Record any out-of-scope figure change for its editor.

## 2. Build A Terminology Map

Create a manuscript-specific map:

| Concept | Preferred term | Avoid or restrict | Reason |
|---|---|---|---|

Cover:

- process/equipment names;
- task definition;
- variables, sensors, stages, units, rates, and conditions;
- domain/expert knowledge;
- model objects;
- metrics and case-study names;
- offline, online, real-world, and deployment wording.

Use the same term for the same object across title, Abstract, figures, formulas, tables, and Conclusion.

Use the shared [engineering-application terminology bank](../../references/engineering-application-terminology-bank.md) for generic terms and caution words. Keep manuscript-specific terminology maps in the manuscript project rather than adding them to the shared bank.

For an already checked base name, choose the relevant [lookup group](../../references/engineering-application-terminology-bank.md#11-checked-core-names-and-remaining-scope), then read its exact record, scope and separate Chinese wording check. These are reading routes, not exclusive problem/method classes; a local wording query need not load every unrelated record.

Apply its name-admission procedure before recommending a shared mechanism,
module, method or operation category: at least two distinct relevant published
journal papers with matching meanings, preferably three to five for ambiguous
terms. Keep the full name separate from its head word. Verify Chinese online
independently, preserving the English identity when a translation is unverified.
Distinguish attributed single-paper names, author-proposed names and plain
functional descriptions from general terms. Do not erase an accurate name or
invent a replacement just because general-admission evidence is incomplete.

For disputed state/condition, variable/attribute, sample/record and feature wording, read [context-sensitive terminology decisions](../../references/terminology-decisions.md). The read-only `scripts/audit_terminology.py` at the suite root can list candidates and recurring collocations through common literal text-emphasis wrappers, retaining source line spans; it does not judge grammar, expand arbitrary TeX macros or replace active-PDF verification. Do not treat corpus absence as a ban or the author's local preference as a universal rule.

Its ordinary within-paragraph line-wrap handling reports source `line`/`end_line` spans. Literal braced `input`, `include`, `includegraphics` and `includepdf` targets are excluded as file metadata, without reading the referenced files. Unbraced/custom forms still need manual review. Excluded metadata and literal directive lines are conservative phrase boundaries, so absence across such syntax is not proof that the rendered phrase is absent. Keep the script's tokenizer limits separate from the semantic terminology review.

For a full-manuscript terminology audit, extract recurring content words and
two-to-four-word collocations, then review those carrying engineering meaning.
Three occurrences is a configurable starting point, not a reason to ignore a
consequential term used once. Inspect relevant published contexts for disputed
usage; record coverage only for sources actually searched. Do not limit a full
audit to the author's examples. For a sentence-level request, stay within the
authorized scope and flag only necessary consistency dependencies. Exclude
routine mathematical operators, activation functions, tensor operations, method
names and dataset labels unless inconsistent. Rewrite by semantic function,
not a global synonym replacement.

## 3. Keep Engineering Objects Primary

Prefer engineering terms before model terms:

- `process variables` before `channels`;
- `production stages` before `branches`;
- actual sampling times and intervals before `interval embeddings`;
- `process connections` before `graph edges`;
- `operating conditions` before `domains`;
- `inspection regions` before `spatial tokens`.

When a process variable is represented as one input channel, define that correspondence once. Then use `channel` only for model operations.

For multi-rate or irregular observations, use the [sampling and timing lookup](../../references/terminology-decisions.md#sampling-and-timing-lookup). Do not assume a fixed sampling cycle when only timestamps or unequal intervals are defined.

### Industrial Data Descriptions

- Name the actual object: `sample` for one learning/evaluation instance, `observation` or `measurement` for a measured value or time step, `dataset` for the collection, and `process variable` for a measured or manipulated process quantity. Define whether one sample represents a product, batch, window, or other unit.
- Do not substitute `record`, `snapshot`, `descriptor`, or `attribute` for these objects merely for stylistic variety. These terms remain appropriate when they genuinely denote database/log records, explicitly defined instantaneous states, derived feature descriptors, or semantic/graph attributes. `Dataset size` denotes a count, not the dataset itself.
- Introduce class meanings and counts where the dataset is described. Use ordinary lowercase fault names in prose unless a proper name or official identifier requires otherwise. Repeat names only when the new sentence needs them; preserve labeling priorities for coexisting defects without repeatedly re-listing the taxonomy.
- Describe the production source, authorized collection period, sample/label construction, data partitions, and preprocessing to the extent needed to interpret and reproduce the evaluation. Do not import facts from another paper's dataset. Preserve the distinction between a development set and its training/validation subsets.
- Exclude confidential product specifications, grades, recipes, or selection details when disclosure is not authorized. Where omission affects reproducibility or scope, record the need for an approved aggregate description in the author handoff. Check the shareable source as well as the visible PDF; retain originals only in the protected local history, not in a submission package.
- Removing a term such as `snapshot` must not remove the definition of what the model actually receives. For a vector-based industrial case using a temporal model, explain the real input construction and settings; never describe padding or variable ordering as observed temporal dynamics.

## 4. Use Knowledge Terms Precisely

- `domain knowledge`: process topology, equipment relations, control logic, known production routes, or expert rules.
- `expert knowledge`: information obtained from operators, engineers, or specialists.
- `prior knowledge`: acceptable when the knowledge is introduced before learning.
- `prior`: use as a technical noun only when a mathematical prior, graph, mask, constraint, or bias is defined.

Prefer `fusion guided by domain knowledge` or `domain-knowledge-guided fusion` according to sentence position. Avoid long stacks of hyphenated modifiers.

## 5. Calibrate Engineering Evidence Terms

- `benchmark case study`: evaluation on a defined reference task or dataset; public access and experimental control require separate verification.
- `real-world industrial case study`: production-source evidence.
- `actual production conditions`: tested operating context.
- `practical relevance` or `engineering applicability`: may be supported by a real-world industrial case within its evaluated scope.
- `online operation` or `industrial deployment`: use only with evaluated online/deployed evidence.

Prefer `comparison methods` or `comparative methods` in engineering prose and tables. `Baseline` is acceptable when referring to a specific reference configuration.

## 6. Revise Sentences By Function

For each sentence, ask:

- What fact, relationship, method action, result, or implication does it carry?
- Is the subject the correct engineering or model object?
- Is the verb precise?
- Does the qualifier match the evidence?
- Can a stacked noun phrase be expanded?
- Is the sentence longer than its logical structure can support?

Use subordinate clauses when they clarify the relationship between ideas. Split sentences whose independent claims, enumerations, or nested method details obscure that relationship; do not enforce a fixed clause or word count.

Move from known information to new information: a defined engineering object or result introduces the next operation or implication. Keep the subject near its verb and make pronoun references explicit. Delete sentences that add no fact, relation, evidence, or necessary guidance. Preserve accurate verbs such as `combine`, `adapt`, and `extend`; promotional word substitutions cannot increase novelty.

Length is an outcome, not the objective. Use enough detail to make the engineering meaning and logical progression clear, without redundant restatement. Add missing necessary information and remove repetition as appropriate; do not shorten or expand a mature manuscript simply to make the revision visible.

## 7. Revise Paragraphs By Role

Each paragraph should have one main job:

- opening: establish the point or transition;
- middle: provide evidence, comparison, or technical development;
- closing: state implication, limitation, or transition.

Do not begin a paragraph with `Fig. X illustrates...` when the paragraph's real job is motivation. State the scientific point first and cite the figure naturally.

Avoid repetitive transitions such as a sequence of `However`, `Therefore`, and `To address this issue` paragraphs.

Check the substantive link between paragraphs: the preceding capability, condition, or result should motivate the next requirement or inference. A paragraph need not end with a summary when its reasoning is complete. Keep author-facing paragraph diagnoses out of manuscript prose.

## 8. Abstract Polish

Check six functions:

1. engineering context and challenge;
2. existing limitation;
3. proposed method;
4. principal design ideas;
5. evaluation cases;
6. evidence-based conclusion.

The first sentence should connect context and difficulty without becoming overloaded. Remove implementation transitions that add no scientific relationship. Close on the actual evaluation and its supported conclusion; use a benchmark/production pair only when both exist. Keep this concise without inventing another case or turning it into a leaderboard summary.

### Match words to process quantities

- Distinguish the process variable (pressure), its measurement (the value at an instant), process data (a collection of records), and a feature extracted from those records. State which object varies. A pressure may rise, a controller may increase coolant flow, operating conditions may change, and the importance of a measurement may vary with the load. Replacing `change` with `vary` everywhere does not specify the relationship.
- Similar temporal patterns, correlation, equality of distributions and independence are distinct claims. If grouping compares learned features with reference vectors, describe that comparison. Do not infer a test of equality of distributions, a hard partition or a physical connection. Verify whether a time difference affects membership, describes a group after weighting, or enters only the next operation.
- Use wording such as `short-term fluctuations and longer-term trends` when both scales are represented. Low-frequency information alone does not identify a periodic cycle. Do not imply an individual trajectory for a single measurement. Explain why the record is divided in time before referring to a patch or segment. Retain exact mathematical terms where defined. Check the target paper's notation for technical operations such as `1-D convolution`.
- In the abstract, introduce an engineering use for a representation before a computational label. In Methods, match the names for variables, features, scores and weights to the equations and figure labels. A word found in a journal is evidence of usage in that context, not proof of technical equivalence.
- If the author requests an initial draft using only the supplied brief, use plain descriptions of the operation. Flag any missing terminology checks in the review note. Corpus calibration is required for recommending a term as established usage, not a precondition for that preliminary draft.

## 9. Introduction And Related Work Polish

- Keep the industrial object visible after the opening paragraph.
- Define process/data properties before introducing computational strategies.
- Make topic sentences carry the paragraph argument.
- Explain prior capabilities and the relevant assumptions; identify a remaining requirement only when supported by the source or a documented comparison.
- Introduce the method only after the unresolved requirement is clear.
- Keep contribution items concrete and testable.

Calibrate the argument to the actual innovation route: a new problem/formulation, an interaction between familiar conditions, a mechanism for an established problem, an engineering adaptation, or a focused comparative finding. Routes can coexist. Do not manufacture a new problem during polishing or weaken a supported new formulation merely because the field already has related tasks. Explain what changes and how the evidence tests it.

Organize Related Work by capability development and changing assumptions. Distinguish an explicit assumption, an untested setting, and an observed failure. Avoid treating non-evaluation as failure or using collective criticism such as `existing methods ignore industrial complexity`. Link the supported remaining requirement to the mechanism and its evaluation. Use as many contribution items as the real advances require; there is no preset count.

## 10. Method And Experiment Polish

For methods, use:

`motivation -> input/output -> operation -> engineering meaning -> transition`

For results, use:

`question -> evidence -> comparison -> engineering interpretation -> boundary`

Avoid `Table X shows` as the only analysis. Avoid explaining every improvement as `better feature extraction`.

Separate measured findings, mechanism interpretations, and hypotheses. Identify the changed operating conditions or sites when claiming generalization, and the measured engineering benefit when claiming practicality. A focused comparison supports a statement about its relevant reference set; it does not require a claim of universal superiority. Captions and text must agree without mechanically repeating the same conclusion three times.

## 11. Remove AI-Typical Prose

Revise:

- repeated abstract nouns and inflated adjectives;
- uniform sentence lengths;
- excessive throat-clearing;
- generic phrases such as `plays a crucial role`, `has attracted extensive attention`, or `provides a new perspective` when unsupported;
- repeated negative framing and defensive caveats;
- excessive `not only ... but also ...` structures;
- decorative words such as `novel`, `comprehensive`, `holistic`, and `superior` without specific meaning.

Do not pursue detector evasion. Aim for precise, varied, author-compatible academic prose.

Judge revisions by information, logic, and evidence. Vocabulary, punctuation, and sentence length cannot establish AI authorship. Use contextual diagnosis without mechanical word bans, punctuation or sentence-length quotas, or AI-detection probability targets.

Classify each flagged sentence as empty metadiscourse, a necessary scope condition, a real limitation, an evidence-based qualification, or a useful conceptual contrast. Remove defensive framing aimed at imagined objections and unsupported phrases such as `this further clarifies the superiority`. State the object, operation, or finding directly. Inspect habitual `not X but Y` without deleting a scientifically necessary contrast.

Keep a necessary qualifier beside a claim when omission would change its meaning, including in the Abstract. Put detailed methodological limits in Methods and their implications in Discussion. Avoid repeated caveats unless another statement independently needs them for accuracy. Preserve real uncertainty and name its source. For ordinary experiments, prefer direct descriptions to `protocol` wording.

## 12. Corpus And Author Calibration

Priority:

1. discipline and task terminology;
2. target-journal convention;
3. author's established style;
4. generic academic-writing preference.

Use multiple recent target-journal papers. Author-written samples may calibrate voice only after their technical terminology has passed external-corpus review; they must not define the terminology standard for their own revision. Extract preferences; do not copy sentences. Follow [corpus calibration](../../references/corpus-calibration-workflow.md), [terminology guidance](../../references/terminology-and-style.md), and the [terminology bank](../../references/engineering-application-terminology-bank.md).

## 13. Output Modes

### Direct Revision

Edit the authoritative source, preserve locks, compile when requested, and report substantive changes.

### Suggested Rewrite

Provide original/revised text only when the user wants to decide before editing.

### Terminology Audit

Return a concise table of inconsistent, computer-science-heavy, ambiguous, or overclaimed terms.

### Manuscript Text And Author Notes

Separate proposed manuscript wording from author-facing diagnoses, unverified literature statements, missing evidence, and scientific decisions. Preserve supported text and record the exact source or experiment needed for unresolved claims. Visibly mark placeholders in internal drafts; do not fill them with plausible values or present planned results as completed. Worked examples in the shared guide are hypothetical and become usable manuscript prose only after their factual prerequisites are verified.

## 14. Quality Gate

Before handoff, verify:

- meaning and numbers are unchanged unless explicitly corrected;
- engineering and model objects are not conflated;
- terminology is consistent;
- claims match evidence;
- the contribution route matches the work and prior capabilities are represented fairly;
- sentence rhythm is varied but controlled;
- paragraph transitions reflect logic;
- citations remain attached to the correct claims;
- author diagnostics and unresolved placeholders are distinct from manuscript-ready prose;
- layout locks have not been disturbed.

For a full manuscript, use [Revise the engineering argument and its evidence](../../references/manuscript-coherence-and-comparative-visuals.md) from first draft through the final read after copyediting.

## Cross-check with the manuscript

After a local grammar edit, check its antecedent, evidence strength and the transition to the next paragraph. See [cross-figure checks and revision roles](../../references/manuscript-coherence-and-comparative-visuals.md).

## Proofread the revision that readers will see

Apply the same checks during drafting and after revision. In a description of a defined pair of experiments, “each of the two sweeps” identifies that pair. “Each sweep” also works if the pair was just named. “Two sweeps” introduces the experiments for the first time. Read introductory conditions and lists aloud to check where the grouping changes. Define technical abbreviations at first use and preserve the spelling of cited methods and official institutions.

When a live Grammarly check is requested, review each suggestion against its exact sentence. Every later change to the manuscript text, including a change made after scientific review, reopens the proofreading check for that revision. Record the source version and repeat the live check on the affected files. Revisit the abstract, first definitions and captions if the change affects them. Before delivery, cover the complete current manuscript. A previous count establishes only what was visible in the version and source file reviewed. See [the worked examples and revision record](../../references/manuscript-coherence-and-comparative-visuals.md#proofreading-after-a-later-revision).

On a newly loaded document, the checker can show a partial list while it indexes the source. Close the sidebar, reopen it from the active editor, and compare two fully loaded lists against the current file. If dismissing a repeated glossary prompt clears related cards, distinguish the number of cards read from the number of dismissal actions. For a punctuation suggestion next to inline mathematics, read the complete subject and predicate in the compiled sentence.

A single card can contain several edits. Keep a valid comma or article even when the same card would change a defined index or an official name. Apply the accepted part directly in the source, then read the sentence again.

After accepting a suggestion in a live editor, check where it landed in the saved source. For a single punctuation edit, the before-and-after difference should show the intended clause and no unrelated change. If the mark landed elsewhere, stop using Accept for that revision, preserve any coauthor edits, and correct both locations. Reopen the checker on the corrected file.

When editing a comparison sentence, name the prediction, the observations used to obtain it, and the reference label wherever the distinction affects the claim. For instance, “the teacher retained its accuracy after removal” is ambiguous if the original prediction was held fixed. Check whether the authors scored a new prediction on the reduced input or counted correct original targets among the accepted cases. Use the term that matches the calculation in the caption, Results, and conclusion.

Check what *independent* modifies in the abstract, method, figure headings, and uncertainty statements. Two models can be fitted separately on the same support runs and evaluated on the same queries. In this case “two separate fits” describes the procedure. Reserve “independent runs” or “independent samples” for an experimental unit and an independence claim the study can justify. A stable coverage rate can follow from a rule that leaves input in every window. Describe that as guaranteed input availability and use paired prediction errors to discuss diagnostic robustness.

Check a grouping adjective against the exact condition in the equation, algorithm, and diagram. A group with registered attributes can be represented even when none of its values were observed. Define that group as represented and reserve observed for the measurements that are present. Place a query, coefficient, or feature symbol next to the noun it denotes. When narrowing a sentence after copyediting, confirm that the symbol has not moved next to the object to which the operation is applied. In a reported data count, name its source and its unit so that published class counts, local records, and derived windows remain distinguishable.

Read a numerical phrase once with its surrounding paragraph and once on its own in the abstract, caption, or table heading. Supply the missing denominator when a reader could interpret a number as a total. For example, “five labeled trajectories per class” identifies the annotation unit, whereas “five trajectories” is ambiguous in a multiclass study. Distinguish class support used to weight an evaluation metric from labeled support used to fit a classifier. After accepting a punctuation or article suggestion, confirm that it landed in the intended sentence and that mathematical delimiters still match. Reopen the live grammar review after the corrected version has loaded.

In a sentence about a bound, test the verb and its conditions against a counterexample. A bound can guarantee the order of two scores, allow a reversal, or exclude a candidate class. A claim that the fitted model reversed the order requires the actual signed scores. A claim that the reversal corrected a fault also requires its true label. If a copyeditor flags a qualifier such as “away from zero,” replace it with the exact condition, for example “when both norms exceed the numerical floor,” after checking the equation.

When writing that a model preserves a signal, identify what remains unchanged and where. A measured value in physical units, a normalized value at an observed position, and an encoder output are different quantities. State the conditions for equality at the relevant layer, such as matching normalization and positions. Even with identical input embeddings at one position, changes at neighboring positions can alter its contextual state.

For an agreement suggestion, locate the subject and its finite verb before accepting a change to a word between them. In “Both sensors in the training set supplied readings,” *supplied* is the verb, and *set* names the data. If the sentence still leaves the observation unit unclear, name the instruments, runs, or windows that supplied the measurements.

After revising a sentence about prior work, check both the labeling unit and the verb forms that the new wording requires. A study that labels training windows and a study that labels entire runs use different budgets even if both report the same percentage. Changing “by measuring and comparing” to “to measure and compare” changes both verbs. Reopen the grammar panel after saving the full sentence. Verify that the editor and panel are attached to the revised manuscript before treating an empty panel as a completed check.

## Check the function of a label and the grammar of its sentence

Ask what the box consumes and returns. Replace a vague “readout” with “within-unit averaging” when the output is a group mean, or “fault classification” when the output is a class. A held-out run belongs to the data split. In a diagram, “Diagnose a New Window” tells the reader what is done with that run. Preserve an established term when it identifies the actual operation.

Write “each of the five runs” for a specified set and “each run” for a general rule. A comma often separates an introductory clause from the main clause. Use a comma before *and* when it connects two independent clauses that need separation. A shared subject with two verbs normally takes no such comma. For example, “The model estimates the flow and predicts the fault class.” Hyphenate a compound before a noun when it prevents a misreading. Check the scope of both adjectives and quantities.

Review suggestions on the saved revision file by file. Reopen the editor panel when it fails to load. Record corrections, dismissed changes with reasons, and items that were unavailable. Protect official institutional names, mathematical case, operators, and model names. Expand an abbreviation on first use in each independently read text and use it consistently afterward. Reread the corrected sentence with the preceding sentence and the next paragraph.

## Give the operation a precise name

Use measurement for an instrument value, sample for an indexed time point, and record for an acquired sequence when those are the units in the paper. In diagrams, distinguish a sample withheld for training from an unscheduled time. If auxiliary classifiers assess the fault class proposed by a teacher, explain their function before specifying when their parameters are frozen. “Eligibility” needs the actual conditions next to it. Keep the output of the teacher distinct from the fault assigned by the deployed student.

Name the quantity that changed. Adjusting stored flow or pressure values for a classifier changes its input. A change in the plant’s operating point requires evidence from the process record. If an adjustment uses a normal period at the target condition, state how that period was identified and when it became available.

Describe a metadata control by the fields it removes and retains. Withholding instrument names can leave units, roles and channel identifiers available. If a model averages token embeddings, a claim of order invariance applies to rearranging the existing tokens. Editing the original text can change the tokenization.

Separate genuine corrections from invitations to save a term in a shared dictionary. Review the sentence around a formula before adding punctuation. Verify reported counts against their denominators after changing a singular or plural noun. A glossary invitation is no reason to submit a term from a private manuscript.

## Check technical language against the compiled page

Use process measurements for recorded physical quantities, class scores for the values being compared, and scoring rule for the operation that produces a ranking. Use the same terms in the method, captions, diagram labels, and table headings. A time window, a physical run, and an operating condition describe different objects.

When checking an editor suggestion, read the source and the rendered sentence. Preserve equation alignment and the closing braces of section labels. Treat optional glossary entries separately from corrections. After changing prose, reopen the checker on the edited file and verify the remaining suggestions. An empty or partially loaded panel does not establish a clean review.

## Verify names from variables to modules

Inspect the governing equation before retaining donor, probe, view or readout. Preserve established technical usage. Check first definitions against the abstract, contributions, algorithm, figures, tables and supplement.

[Five checks and the cross-rate attention example](../../references/operation-names.md)

## Resolve ambiguity before a grammar edit

Ask what would change if the disputed noun were replaced by its definition. A new run can repeat the same operating point. A new operating point requires a changed setting. A fold partitions records, while a rate group partitions measurements by sampling period. Choose the expression supported by the selection rule. In diagrams replace a vague plural with the actual source and output, such as two classifiers and their class scores.

Check the rendered clause around each display. A dependent clause defining a symbol can continue after a comma. A new independent claim starts a new sentence. Preserve the distinction between a subscripted metric and an identically spelled fault code. If the author permits only a browser extension, use it on the approved editor surface. Keep shared workspaces, personal dictionaries and other authors' documents untouched. Record an unavailable check as pending.
