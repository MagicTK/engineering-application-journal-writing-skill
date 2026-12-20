# Choosing the action and its engineering object

[中文](verb-object-choices_CN.md) · [Phrase and verb index](phrase-coverage.md) · [From one sentence to the next](section-patterns.md) · [Industrial problem types](industrial-argument-routes.md)

## Before changing a sentence

1. Restate the intended observation in the author's language. Name the physical object, what is measured, who makes the decision, when the observations become available and which evidence supports the statement. Read the preceding sentence and the opening of the next paragraph.
2. Retrieve papers that address the same industrial decision and the same constraint. Where two constraints interact, find a counterpart for each and state which is primary. Check the subject, verb, object and qualifier in context. Search the singular, plural and alternative spellings separately. Search the verb's inflections in a second pass.
3. Check the abstract and opening paragraphs against industrial papers. Use technical sources to verify lower-level operations such as projections, attention and pooling. An operation that exists in a method paper still needs a physical interpretation in an application paper.
4. Write a fresh sentence. Check how its output is used in the next operation. An implicit link through a shared measurement is often enough. Log the before and after text, neighboring sentences, section, rationale, supporting page and any unresolved empirical claim.
5. Reread the paragraph without its transition words. If the causal or technical connection disappears, supply the missing assumption or operation. Retain precise author wording when an alternative only increases its frequency score.

## Reading the phrase index

The index records a descriptive audit of 88 engineering papers and 60 papers on methods, including preprints. Counts are distinct documents with text matches from abstract through the body before references. Abstract counts are subsets. A blank expanded count means that no inflection query was run. Expanded counts include variants and must never be added to literal counts. A hit can come from a caption or another scientific task. These purposefully selected sets differ from the published bibliography. The underlying texts are not distributed. Recount in a topic-specific collection before treating a usage as conventional.

Prefer a recurrent expression with the right sense. For one or two hits, inspect every passage and check applicability. For no literal hits, check hyphenation and alternative constructions and look for an established term in primary sources. Keep a rare standard term if its definition is essential. Omit an invented label when the object and operation can be named directly. Names, units, formulas and fault identifiers need an independent check.

## Decisions at different levels

| What has to be conveyed | Candidate wording to verify | Check before use |
|---|---|---|
| Process and operating state | collect process data, measure the outlet temperature, identify a fault, distinguish operating modes | A measurement is a value. A variable is the quantity measured. One run can contain many observation windows. Use the actual unit of analysis. |
| Production stages | group variables within a stage, assign weights to the stages, combine features across stages | A stage is fixed by the process. A learned group can change with the input. Explain why aggregating the whole stage first can hide a diagnostic difference. |
| Sparse experts | select an expert for each stage, weight its output, evaluate only the selected experts | Identify the inputs to the gate and to the expert. A sparse weight vector alone cannot establish that computation was skipped or that inference was faster. |
| Multirate measurements | sample at different rates, retain the acquisition times, align measurements over a common interval | Distinguish rate, interval, time stamp and reference time. A common endpoint need not imply equal duration or simultaneous acquisition. |
| Limited supervision | label a run, train on labeled and unlabeled samples, generate pseudo-labels, update the teacher | State whether labels belong to runs or windows. Explain the information withheld and who may use it. Use few-shot for limited labeled examples and zero-shot for classes unseen during training. |
| Missing measurements | reconstruct missing values, impute a measurement, classify a partially observed sample | A scheduled gap differs from loss of an expected measurement. If a classifier uses observed values directly, avoid claims about reconstruction accuracy. |
| Operating conditions | vary the setpoint, hold out an operating mode, assign weights to source domains | Separate setpoints, disturbance commands and measured values. A previously unseen operating condition need not contain an unseen fault. |
| Pretraining and language models | encode instrument descriptions, freeze the encoder, update the adapter parameters | Distinguish parameters trained offline from features computed at inference. State exactly what is cached and whether new samples require the encoder. |
| Fuzzy and evidential inference | calculate membership degrees, assign mass to a focal set, combine evidence | Keep membership, belief mass and class probability distinct. State the validity condition and the treatment of missing evidence before interpreting uncertainty. |
| Time and frequency | extract time-domain features, obtain frequency-domain features from spectral coefficients | Compare like objects. The coefficient is an input to a projection. Low frequencies alone do not establish periodicity. Check the limiting case of a single observation. |
| Multimodal measurements | record three-phase currents, acquire video frames, locate the abnormal region | State the physical field of view. A frame annotation, an estimated mask and an attention map have different meanings. The classification unit and localization unit may differ. |
| Efficiency | count trainable parameters, estimate computation, measure inference time | Separate stored, trainable and executed parameters. Give hardware, batch size and timing boundaries for an empirical speed claim. |

## Phrases that need an explicit object

| Wording to review | More precise alternative when applicable |
|---|---|
| donor variable, receiving cluster | measurements sampled at another rate, a variable group in the stage being diagnosed. Explain any actual donor mechanism separately. |
| feed the probs, frozen probes | pass the class probabilities to the classifier, keep the two auxiliary classifiers fixed. Check whether those are probabilities, logits or features. |
| successive blocks, production history, earlier records | consecutive observation windows, measurements from preceding plates, historical process data. Identify time order, physical order or partition membership. |
| reference vector, relative contribution, feature level | name the learned prototype, the normalized stage weight, or the weighted mean of variable features. State the denominator. |
| compress the coefficients | specify both dimensions. When the intermediate width can equal the input width, describe the two mappings. |
| novel, superior, robust, efficient | name what changed, under what comparison and with which outcome. If results are pending, state what the comparison evaluates. |

## Figure, equation and algorithm

Read the printed PDF in addition to the source. For every figure list its role, first body reference, section, reference page, figure page and panel labels. First mention order and actual placement are independent tests. Place the motivation diagram near the engineering argument and introduce the architecture in the method overview. Move a float when a page break separates it from its purpose. Never add filler to hit a predetermined page.

A subfigure should resolve a specific ambiguity, such as which axis is normalized or whether two relations can differ by direction. Retain color roles, white interiors, centered title bands and comparable font sizes. Separate physical connections from control or signal paths. Distinguish an unmeasured schematic viewpoint from a measured camera position. Match the exact frame, annotation, time and coordinates for any paired localization example. Use a common scale and keep acquisition details in the caption.

In pseudocode, state the input, output, loop unit and one expression per decisive operation where useful. Give routine preprocessing in words. Point to long equations once. Check the training and inference branches, dimensions, single-sample behavior and invalid observations. Compare every arrow with the relevant formula. Avoid carrying case names, random seeds or experimental settings into a general method.

