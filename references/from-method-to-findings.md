# From a method equation to a conclusion

Check first mention order, section and actual figure page separately. Match every annotated image to its frame and coordinates. Check [sentence roles and transitions](section-patterns.md) and review [actions and objects](verb-object-choices.md) with the [phrase index](phrase-coverage.md).

[中文](from-method-to-findings_CN.md) · [Industrial problems](industrial-argument-routes.md) · [Wording](process-wording-guide.md) · [Experiment design](experiment-evidence-design.md) · [Figures](figure-and-latex-production.md)

Use the same engineering decision to check the equations, algorithm, figures, case studies and conclusion. The drying example below is fictional. Use the reasoning only where the actual method, operating records and evaluation support it.

## Open each case with its purpose

**Experiments.** “The experiments examine whether a fault can be identified before a drying batch is discharged. A controlled comparison varies the delay in humidity measurements. The industrial study examines which measurements reached the operator before discharge.” Name what each case can establish before listing models or settings.

**Benchmark.** Specify what the original data contain, which constraint is imposed and what stays fixed. For example, “The benchmark provides a complete humidity trace for each batch. We delayed each humidity report by the same interval and retained the original acquisition times. The same batches and discharge times were used at each delay.” If a comparison is planned, use future tense and leave the result cells empty.

**Industrial case.** Identify the process, measured variables, inspection unit and source of the reference label. Report actual counts and exclusions where they affect interpretation. A possible opening is “The production records contain inlet temperature and exhaust humidity for each drying batch. Final inspection assigns one quality grade to the batch.” A quality grade alone cannot establish a fault cause. Without a confirmed fault label, limit the industrial claim to data availability or the task actually evaluated. Verify receipt times before describing the measurements available for a decision.

## Check the operation once in three forms

**Equation.** Let \(r_{bi}\) be the receipt time of report \(i\) for batch \(b\), and let \(d_b\) be the discharge time. If reports received exactly at discharge are eligible, the reports available for classification form the set
\[
A_b=\{i\mid r_{bi}\le d_b\}.
\]
The period completes the sentence. Use a comma when a following clause continues the same sentence. Define the time reference, the aggregation index and any empty-set rule before using a denominator.

**Pseudocode.** Retain the comparison that changes the prediction. Refer back to the equation for repeated calculations. The following example assumes a documented rule for batches with no reports.

```text
For each batch b
    Form A_b from receipt times and the decision time d_b.
    If A_b is empty, record an unavailable diagnosis and continue.
    Apply the fitted classifier to the measurements indexed by A_b.
    Record the predicted class for batch b.
```

**Detail figure.** Add a compact panel if a reader could implement two different rules from the overview. Draw a single time axis with one report sampled before discharge but received later, and another received exactly at discharge. Mark which enters the classifier. If the overview already resolves both cases, keep it. Reuse its symbols, colors and scale. Check the panel in one column.

## Verify figure order in the source and the PDF

Make one row per figure. Record the active source file and declaration line, label, compiled number, first substantive mention in the body with section and page, and the page where the figure appears. Check the section that explains the figure on the rendered pages. Follow included files in reading order. Captions, lists of figures, comments and inactive source do not count as the first mention. Check written numbers as well as cross-references.

For a motivation diagram and a method overview, try this sequence.

1. Explain the engineering ambiguity in Motivation, then cite Fig. 1 in the explanation. An introduction that already develops the same example may cite it there. Start the paragraph with the observation.
2. Introduce the framework in the methodology overview and cite Fig. 2 when explaining how it resolves the ambiguity. Keep a preview of the contribution in the introduction free of a premature reference to the architecture.
3. Flag a missing first mention, a reference to Fig. 2 before Fig. 1, a paragraph starting with a figure reference, or a mismatch between a panel and its explanation. Check that the compiled numbers follow the intended sequence and that each label resolves to the correct caption.
4. In a two-column draft, first try placing the motivation diagram on page 3 and the framework on page 4. A wide float may need an earlier declaration than its first mention. Move the declaration and caption as a unit, keep the prose in its logical section and recompile until references settle. Prefer a nearby natural placement over adding filler or forcing a page break. Record the actual pages and any remaining mismatch.

## Interpret the outcome and close the paper

Check the number of eligible batches, the number classified and the handling of unavailable diagnoses. A fall in errors among classified batches can occur when more difficult batches receive no diagnosis. Compare both classifiers on the same eligible population and report coverage alongside the relevant error rates. If the trade-off is observed, explain what changed in the decisions before suggesting a mechanism.

In the first conclusion paragraph, restate the operation and the finding in the population actually evaluated. For instance, if the supporting results exist, “Restricting the classifier to reports received by discharge reduced errors among classified batches. Fewer batches received a diagnosis.” In a short final paragraph, specify the unresolved question and the evidence needed to answer it. Here, paired records of acquisition and receipt times from another line could test whether the coverage loss recurs under a different reporting schedule.
