# Revise the engineering argument and its evidence

Use this check when writing a first draft, revising a complete paper or deciding whether to accept a sentence-level edit. It applies equally when no language checker is available.

## From the decision to the measured result

1. Describe the engineering decision, who or what supplies its input, and which observations and labels exist at the decision time. Introduce the method at the same level of generality as the problem. Name instruments or products in a general introduction when a clearly signposted example needs them.
2. For each central claim identify a comparison that could disconfirm it. Record the unit held out, the unit counted in the table, and the data used for model selection. Five fits on one test set are five training replicates. They provide no additional independent test acquisitions. If test scores informed model choice, make that qualification visible to the reader where the result is first interpreted.
3. Trace each mechanism from its input to the output needed by the next section. If a stage descriptor selects an expert and the local tensor is transformed by that expert, draw and describe the paths separately. If only training labels are disjoint, do not say that the training data are disjoint. Identify shared unlabeled data explicitly.
4. Read each paragraph without the preceding one, then read both together. A reader should be able to identify the subject of the opening sentence and the reason to read on. Replace a vague reference such as “that comparison” with the measured contrast when the reader could reasonably choose more than one. Use each cited paper to support a specific assertion about the problem, method or evidentiary limit. Preserve distinctions between tasks such as monitoring and classification.
5. Return from a copyedit to its context. Check the previous sentence, the next sentence, and the conclusion that the paragraph supports. Reserve a final full-manuscript read for changed claims, notation, figures, table placement and cross-references to supplements. Verify that cited supplementary tables actually travel with the manuscript.

## Evaluate language suggestions one at a time

- Repair an unambiguous typo, an interrupted word, a missing article or a genuine agreement error. For a comma in a list, first identify what is being coordinated. A comma inside a word or command deserves investigation in the source and the compiled PDF.
- Establish the actor and the experimental status before changing voice or tense. Logs that will be collected cannot substantiate a present-tense result. A development split supplies the data from which investigators select settings. It does not perform the selection.
- Favor a concrete subject where it improves continuity. A method, an instrument, a feature or an experiment can serve as subject. Read consecutive sentences aloud before introducing another “we” or another passive construction.
- Name a computed quantity by what it represents. State the pooling axis and support when defining an operation. Later references to a stage or rate-group vector need not restate its full construction. A mass function in evidence theory has a different domain from a probability vector over individual classes.
- Reject replacements that change the actor, the denominator, the time of observation, the degree of uncertainty or the population being compared. Exclude LaTeX commands, citation keys, dimensions and code identifiers from automatic replacement. Record what was actually visible if a checker showed a count but no accessible suggestion text.

## Choose the comparison before choosing the layout

A classification-error comparison should usually show the relevant comparator methods on the same samples. Align method order with the main table. Use one true-class order on the rows, the matching predicted-class order on the columns and a shared color scale. Explain the denominator and how repeated allocations and fits were combined. For a two-by-four grid, print a common legend and annotate counts or percentages only where readable at final width. Do not reconstruct off-diagonal entries from accuracy, recall or F1. A single matrix can still answer a specified question about a single model. Size it to the evidence it carries.

Compare dimensionality reductions only when their inputs are known. Use stable sample identifiers, an identical split and a specified seed. Record the activation or statistic extracted from each fitted model. Independent PCA or t-SNE fits can have different rotations, scales or neighborhoods. If only final class probabilities have common semantics across very different methods, project those probabilities on a declared common basis and call the figure a **decision-space projection**. A matrix of predicted class identifiers cannot recover those continuous scores. Keep training projections apart from test discrimination. If comparable data are missing, report the missing model and arrange inference from its frozen weights before interpreting a full panel.

Keep the comparison, its interpretation and its case together in the typeset PDF. Do not group testing, development sensitivity and fitting diagnostics under a single result claim. When a float creates large empty regions or separates both cases from their text, revise the physical page as well as the source order.
