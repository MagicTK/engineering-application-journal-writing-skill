# From an industrial decision to an abstract, contributions and algorithm

Use [corrections that transfer to another paper](rigor-and-handoff.md#revision-decisions) when an author challenges a sentence, a design or an attribution. Check both possible owners of a feature, the first exchange between branches and the exact experiment that would justify the verb. After a substantive review, record which check was missing or why the existing guidance was sufficient. Keep local preferences with their paper.

Read the neighboring sentences and both paragraph boundaries after each consequential edit. Check [sentence roles and transitions](section-patterns.md) and review [actions and objects](verb-object-choices.md) with the [phrase index](phrase-coverage.md).

[中文](engineering-revision-pass_CN.md) · [Sentence comparison sheet](../assets/templates/sentence-review.md) · [Evidence in the abstract](abstract-and-contribution-craft.md)

Use this guide when a passage needs sentence-level comparison, when a contribution names a module without explaining its purpose, or when checking an algorithm against the figures. Respect the author's argument and scope. After handoff, work on reusable guidance separately. Resume editing the manuscript only when asked. If the author wants to settle the English first, defer the final translation.

## Test the idea

Identify the decision, the object being classified or predicted, the measurements available and their deadline. Describe two cases that the reference operation could confuse. Find the particular averaging, exclusion or selection that loses a useful distinction. Check whether the proposed operation can preserve that distinction at the same deadline with the same information. Give a condition under which it would still fail. If the two computations are equivalent, renaming one adds no scientific contribution. If they receive different information, report the difference.

State what stays fixed, what varies with the measurements, how it is computed and which decision it can change. Go one level below the module name to identify a normalization set, order of differencing, selection criterion or observation cutoff. Separate mathematical capability, implemented behavior and observed performance.

## Compare exemplars sentence by sentence

1. Match the industrial task, process structure and information available at the decision. For a comparative review, prioritize three to five close engineering journal papers and, where useful, two or three method papers on the relevant operation. Start with the author's exemplars. Identify gaps in access and use the available evidence for a provisional draft.
2. Locate the abstract, opening and closing sentences of each introduction paragraph, bridge to the contributions, contribution list, relevant equation or algorithm, case introduction and conclusion. Record title, DOI or verifiable file, PDF page and location. Describe each sentence's job, subject, verb, object, condition, comparator and what the next sentence needs. Avoid reproducing the source sentence or swapping a few synonyms.
3. Compare two or three ways of doing the same job. If one study detects abnormal operation and another identifies the fault class, record the scope separately. Borrow a relevant operation without attributing diagnosis to a monitoring study. Keep factual locators and paraphrases. Exclude private manuscripts, referee notes and copied passages from reusable materials.
4. Set the exemplars aside and write from the present measurements and operations. Check the facts against the source. Read each edit with its neighbors, the paragraph before and the paragraph after it. Trace one quantity through the title, keywords, abstract, contribution, equation, figure and conclusion. Verify Chinese technical usage and sentence order separately when a Chinese version is commissioned.

### Where to look

The observations below concern presentation. Page numbers count from the first page of the publisher PDF. An exemplar cannot establish the evidence for another method.

| Paper | Location | Useful comparison and limit |
|---|---|---|
| [JPC 2025, multistage fault diagnosis](https://doi.org/10.1016/j.jprocont.2025.103460) | pp. 1, 2, 5 | Process organization motivates the diagnostic task. Intermediate quantities and equation references connect algorithm steps. Verify the new paper's own fusion rule |
| [JPC 2021, decentralized dynamic process monitoring](https://doi.org/10.1016/j.jprocont.2020.12.006) | pp. 1, 2 | The opening identifies a distinction a reference method can miss. Contributions name a partition criterion. Limit evidence to monitoring |
| [CEP 2025, industrial fault diagnosis](https://doi.org/10.1016/j.conengprac.2025.106468) | pp. 1, 2 | The temporal extent of the observations limits a comparison. Avoid claims about every convolution or attention model |
| [CEP, coiling temperature prediction](https://doi.org/10.1016/j.conengprac.2025.106517) | pp. 1, 2, 5 | Separate the prediction targets and scales. Keep training branches that change the update |
| [TII, heterogeneous measurements](https://doi.org/10.1109/TII.2025.3611706) | pp. 1, 6 | Observation constraints motivate the input representation. A prediction-only algorithm can omit optimization loops |

## Build a single paragraph

Combine or omit roles to fit the study. The following cooling example is fictional. The sentences illustrate syntax and do not report evidence.

| Role | Content | Possible sentence and check |
|---|---|---|
| Opening | State the decision or ambiguous observation | `A brief interruption in coolant flow and a persistent restriction can cause similar initial temperature rises.` |
| Relevant practice | Identify the actual operation | `Some diagnostic methods characterize each observation window by its mean temperature.` Verify the class of methods in a real paper |
| Limitation | Name the distinction lost | `The same mean can be obtained whether the temperature recovers or continues to rise.` Use a transition only where it clarifies the contrast |
| Central design | Introduce the main decision early | `A diagnostic method is proposed that compares the temperature before and after the pump restarts.` The restart must be observable before the decision |
| Mechanism | Explain the input and its next use | `A reference temperature is estimated from measurements preceding the interruption. The deviation from this reference is evaluated after the pump restarts.` Give the actual estimator if it matters |
| Link to the task | State what can now be distinguished | `The sign of the deviation and its rate of change are used to distinguish recovery from continued heating.` Both quantities must actually be used |
| Evidence | Bound the close by completed tests | For a plan, `The planned evaluation examines whether the two faults can be distinguished at the same decision time.` |

In a typical engineering abstract, introduce the principle in one sentence and develop the linked operations in three or four more. Respect the author's and journal's requirements. Impersonal or passive construction is often suitable. Vary subjects according to what is being explained. Remove introductory connectives temporarily and see whether the measurement or inference in one sentence prepares the next. Avoid a string of `We`, `The model` or purpose clauses. A shared decision, error or observation can carry the reasoning without repeating the last noun.

Use `Case studies on … demonstrate …` or `The proposed method was evaluated on …` only within the scope of completed work. Retain adverse results that change the interpretation. A component test supports a component claim. For a qualitative abstract, leave metric lists, seeds, parameter grids and ablations in the experiments. Blank tables do not establish effectiveness.

### Check the author's argument against the reading copy

Identify the PDF the author has open by checking the title, opening and closing sentences, source and revision. Preserve it for comparison. When the project original, an author edit and a review copy coexist, establish which one prompted the feedback. Show the changes from the reading copy first. Keep a separate cumulative comparison with the project original and count a revised passage once across successive edits.

Follow the sequence specified by the author. For an industrial diagnosis paper, check the setting, two observations that could be confused, the existing operation and its limitation, the proposal, its central idea, the linked operations, the diagnosis and the closing evidence. Combine adjacent roles when appropriate. State the change in the engineering decision in one sentence. Check whether a reader can recover that idea from the overview sentence alone. If the reader must infer the idea from several implementation steps, revise the overview first.

A paragraph on the challenges may stand on its own in the introduction. Give a condition that exposes each difficulty and explain why the established operation leaves it unresolved. Follow the proposal through to the final decision. If the paper has three contributions, identify a distinct operation and a checkable equation, figure or comparison for each. Describe timing protocols and ablations in the experimental section. An experimental procedure merits a separate contribution when the new procedure itself advances the research.

**Check the closing evidence.** For a one-sentence close, first identify the comparator, fixed conditions, outcome and exceptions in each case. The following examples illustrate forms only. Replace their assumptions with verified facts.

| Evidence | Possible form | Check before use |
|---|---|---|
| Two cases support the same outcome | The effectiveness of the proposed method in distinguishing the two faults is demonstrated by case studies on … | Both cases must test that distinction under comparable decision times |
| Evidence covers one operation | Tests on … show that the same classifications can be obtained with fewer model evaluations. | Verify the outputs, operation counts and elapsed time separately. Fewer evaluations alone cannot establish faster inference |
| Mixed outcomes or a material trade-off | In both case studies, fewer faults were missed at the expense of more false alarms. | This example requires the trade-off in both cases. If the direction differs, name the respective conditions in one or two sentences |
| Only an evaluation plan exists | The planned evaluation examines whether … | Identify the untested question. Empty tables cannot support a completed case study |

Reread the typeset text. Check that each paragraph starts from the same engineering task, each contribution adds a distinct operation, and the closing evidence stays within its comparison. Give the author the source passage, the revision, a reason for changing or retaining it and any unresolved evidence.

## Develop the introduction and contributions

Open each paragraph with the engineering task. Explain how process operations, material flows or instrument schedules complicate the decision. Describe the advance offered by a relevant existing approach and the condition under which it may still lose the distinction of interest. Develop a few representative studies after establishing the point. Group citations only when they support the same proposition. Follow journal conventions for authors' surnames. Avoid opening a paragraph with an unrelated research category or a list of authors.

For interacting constraints, show how the second changes how the first can be handled. Sparse sampling restricts temporal observations. Few independent fault records also limit the data available for learning relationships across sampling rates. Overlapping windows do not add independent fault instances. The motivation can contrast two observations that share the same statistic before introducing the object needed to tell them apart.

The paragraph before the contributions should answer the last unresolved challenge, introduce the overall approach, identify the intermediate quantities and explain how they lead to the final decision. Go a level deeper in the list. A three-part argument can use distinct sentence forms.

- **Measurements and representation.** Start with a comparison of known scope, such as `A convolution applied to an isolated short interval …`. State the additional observations and the time scales they support. Limit the claim to that input range.
- **Variables and selection.** Start with the actual update, such as `The weight assigned to each measurement is updated according to …`. Distinguish fixed physical membership from varying weights. Feature similarity alone does not establish equal distributions.
- **Fusion and decision.** Identify which objects share a common representation in the reference design, which quantities receive separate weights and what difference remains available to the classifier. If only some experts are selected, identify when selection occurs. Reduced work, latency and energy each need their own evidence.

Use three parts only when three related advances exist. For missing measurements, consider admissible observations, recovery conditions and the final decision. For weak supervision, identify the label unit, the source of supervision and how unlabeled measurements enter the objective. Grouping, spectra and expert models are conditional choices.

## Explain why the method fits the process

Read comparable industrial studies for the role of each sentence. List the first and last sentence of every paragraph and the point that remains unresolved. Expand a short paragraph where an engineering inference is missing. Extra citations, transitions and a prescribed length cannot supply it.

1. Explain the need for the method family. Start with a measurement consistent with two plausible causes. Identify what the current treatment misses, which observation could distinguish them, and how that affects the decision.
2. Explain the choice of application. State what the method selects, compares or weights, what physical unit that decision concerns, when it is made and which observations inform it. Introduce a technical development only when it explains a capability. Distinguish the origin of a technique from a later application.
3. Show why a further design choice matters. Hold one input fixed and vary another. Separate changes in model selection, features, weights and the final prediction. A selected expert may stay the same while the probability assigned before selection changes the size of a correction. Check the actual equation. Executing fewer models, storing fewer parameters and reducing measured latency are different claims.
4. Read consecutive opening sentences together. Repeated leads such as For or In merit review. Vary the reasoning and the subject according to the physical relation, finding, limitation or design choice being introduced. Preserve purposeful parallelism. Avoid exchanging prepositions to disguise repetition or imposing a uniform paragraph length across papers.
5. State the observation, mechanism or result before citing its figure. Avoid opening a prose paragraph with Figure, Fig., In Fig., As shown in Fig. or equivalent wording. Tie the reference to the claim it supports. Treat captions, panel labels and lists of figures separately. A superficial change to “The example in Fig.” leaves the problem unresolved. Read the passage without the reference and check that it still explains the point. An illustration alone cannot establish an empirical gain.
6. Verify the earlier failure, the revision, included files, adjoining paragraphs and compiled pages. Record any justified exceptions. Protect collaborative changes, figures, protocols and results. When publishing online, compare the actual project, rendered text and sentence comparison.

For example, “A pressure drop across the filter can increase as the flow rate rises. The two operating points in Fig. 2 illustrate why the pressure drop must be interpreted at comparable flow rates.” Use only observations supported by the current study.

### Check the paragraph sequence against the manuscript

Run the [paragraph review](../scripts/review_paragraphs.py) from the suite directory on a local copy. It uses the Python standard library. Choose the literal case names and comparison methods from the current paper. Repeat an option to include an abbreviation.

~~~bash
python3 -B scripts/review_paragraphs.py main.tex --outline --case "Loop A" --comparison "Reference model"
~~~

- Use the same options on the prior version and the intended delivery. Locate file names and source lines before comparing the surrounding paragraphs. Read each opening together with the previous ending. Identify what the industrial evidence permits the reader to conclude and what remains unexplained. A transition such as “With advances in …” needs a concrete change in the available measurements, computation or decision.
- The report lists figure-led openings in body text and runs of three or more introductory paragraphs with the same selected lead. Case and comparison terms are checked in the abstract, introduction and motivation. A repeated structure can express a real parallel. Decide whether to keep it after reading the text. Use a named method in the technical section when it is a component of the proposed system.
- Plain text and Markdown are also supported. Markdown headings help locate sections. The TeX reader follows literal relative inputs below the entry directory. It omits figures, tables, algorithms and displayed equation environments. Check those elements, captions, experimental settings in the method, and any custom macros against the PDF separately. Openings and endings are excerpts, not sentence boundaries. Keep excerpts inside the paper project.
- Omit the outline option for a shorter report. With the strict option, status 1 means the report found candidates, and status 2 means the input could not be read as specified. A clean report cannot establish scientific accuracy, logical continuity or a match to the deployed version.

## Check where experimental details belong

Apply the author's section plan. For a method paper whose author reserves specific cases and comparisons for the experimental section, use the following review. When a production line or product is itself the research subject, retain the industrial details necessary to define that subject.

| Section | Reader's need | Editorial check |
|---|---|---|
| Abstract | Industrial setting, diagnostic difficulty, prior approach and limitation, central idea, linked operations, evidence | Keep approved sentences. Normally use one closing sentence for evidence. If case names are reserved for experiments, identify case types accurately. Omit baseline names, acronyms, table numbers, settings and scores. State the evaluation aim for work in progress and qualify costs or contrary results |
| Introduction | Why this engineering task calls for the proposed approach | Explain previous work through authors, measurements, operations and limitations. Define comparison systems by name in the experiments. Establish concepts essential to the new method, such as a mixture of experts, when their role becomes clear. Expand short paragraphs by explaining missing process relationships |
| Motivation and formulation | Which conditions are hard to distinguish, what is known and what must be decided | Develop a physical example and give the quantities that distinguish the cases. Check figure text and captions. Preserve sources and matching conditions for empirical illustrations |
| Method | How each contribution transforms its inputs and when it applies | Define the necessary mathematical objects. Put case-specific settings, thresholds, data splits, random seeds and comparison lists in the experimental section. Restore the first definition of any abbreviation moved there |
| Conclusion | Method, supported result and scope, then future work | In the first paragraph connect the method to the industrial problem and the evidence, including limitations that change the claim. Avoid a catalogue of scores or ablations. Use the second paragraph to identify a specific unresolved operating or validation condition. When tests are pending, describe what remains to be assessed |

### Checks before delivery

1. Keep the author's reading PDF, sentence comparison and project version. Use a quoted phrase to locate the whole passage. Read adjacent paragraphs before deciding which words require a change. Preserve the argument across papers without imposing identical sentences.
2. Derive a list of case names, alternative spellings, abbreviations and comparison systems from experimental headings and tables. Search visible text in the abstract, introduction, contributions, motivation, problem formulation, captions and methods. Exclude comments, paths, citation keys, cross-references and internal labels. Check line breaks, discretionary hyphens and included files. Distinguish the proposed method, basic operations and experimental comparators.
3. Record the location, purpose, decision and verification for each match. Read for misplaced protocols and rankings that contain no recognizable names. Review the opening and closing sentences of each paragraph, the diagrams and the rendered paper even when the search yields no matches.
4. Before delivering a final revision, account for each finding. Confirm that the same check detects the original defect in the earlier version. Build the comparison from the delivered source. After online editing, retrieve both the source and the compiled paper. Verify the opening, disputed passage, end of the method and conclusion. Resolve discrepancies by checking the project, root file, revision and visible text. Protect concurrent edits.

## Check terms at the level where they are used

| Object | Useful wording | Verify |
|---|---|---|
| A physical quantity, a value at one time, a collection of records | process variable, measured value, process data | A measurement is recorded, a variable varies with time, a feature is extracted or combined |
| Temporal extent and representation | short-term fluctuations, longer-term trends, time-domain features, frequency-domain features | Match the semantic level. Projecting low-frequency coefficients can yield features. Low frequency alone does not prove periodicity. One observation per product does not describe its internal trajectory |
| Relationships and grouping | related process variables, groups of variables, assignment weights | Define the computation before using cluster or prototype. Distinguish physical stages, statistical groups and internal clusters |
| Strength of claim | is designed to, allows, was evaluated, improved | Distinguish intent, structural capability, completed evaluation and measured gain. Match the task, available data and counting unit |

Use engineering journals for the object and action, and primary method papers for mathematical operations. Restate unfamiliar terms using the input and action before searching for comparable usage. For attention across sampling groups, `cross-rate attention` is a candidate description only when the operation genuinely uses attention across groups. Do not automatically add working labels to a general terminology bank.

Use a motivation figure to compare alternatives at a common level, an overview to show the implementation and a detail to clarify a consequential operation. Define new objects in the caption or adjacent prose. Trace arrows, index ranges, summation sets and information deadlines. Distinguish illustration colors from measured weights. In a vector copy, keep the canvas and crop fixed for a title adjustment. Center the visible glyphs and compare the regions outside the edit.

### Check the physical meaning of a time interval

If a diagram says “change between successive blocks,” identify the quantity, the time span and the operation before editing the caption. A block can denote a production stage, a group of variables or an interval. If the axes show two averages, name the process variable and the two intervals. For a pressure signal, “Mean pressure in two adjacent time intervals” identifies the plotted quantities. If the ordinate is a difference, state which mean was subtracted. Preserve established phrases such as “consecutive measurements” when the sampling order matters. A repeated display of one measurement cannot establish a fluctuation.

Inspect detail figures at their printed width. Retain the axes, the region defined by the equations, measurement units and markers. Remove an outer title band only if it duplicates the caption. Compare the final paper with the editable source. Confirm the figure number and the first reference in the text.

### Review grammar in context

Use only the proofreading surface authorized by the author. Keep shared documents and dictionaries untouched. Record which manuscript and included files were checked. Distinguish grammar corrections from terminology prompts and suggestions aimed at LaTeX commands, equation alignment or nonbreaking spaces. Review the subject, verb, adjacent sentences and the corresponding equation before making a change. A future-tense caption for a planned experiment must not imply that results already exist. Recompile and verify the edited sentence. Report coverage of the suggestions actually displayed, leaving inaccessible sections explicit.

## Write and draw the algorithm

Decide whether the reader needs fitting, prediction or both. List actual inputs and attainable outputs. Distinguish fitting data, frozen parameters, eligibility tests and the rule for empty inputs. Flag unspecified behavior for the author. Keep full derivations in the method. Pair brief actions with key variables, show the update that changes the decision and refer to numbered equations for reusable encoders and long objectives. Use labels for repeated prediction steps so edits do not invalidate line numbers.

This fictional two-estimator example illustrates placement of a decision rule.

1. Estimate errors `e₁, e₂` on the development set and fix a threshold `τ`.
2. For the new sample, form the set `A` of candidates whose measurements arrived by the deadline.
3. If `A` is empty, return the defined status for insufficient measurements.
4. Select `j* = argmin eⱼ` over `A`, breaking ties in a specified order.
5. If `eⱼ* ≤ τ`, return estimate `j*`. Otherwise report that the error requirement was not met.

Label branches with their conditions. Distinguish observations, training targets, losses and prediction outputs in a diagram. Check dimensions, indices, deadlines, exceptional cases and step references. Inspect wrapped formulas, stranded words and neighboring floats at column width. Half a column can be a starting point when brevity is requested. Preserve every decision-critical step.
