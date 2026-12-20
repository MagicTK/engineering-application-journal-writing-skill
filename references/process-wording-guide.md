# Choosing words for industrial process diagnosis

Identify the object, availability time and claim before comparing literal and inflected counts. Check [sentence roles and transitions](section-patterns.md) and review [actions and objects](verb-object-choices.md) with the [phrase index](phrase-coverage.md).

[中文](process-wording-guide_CN.md) · [Terminology bank](engineering-application-terminology-bank.md) · [Decisions for ambiguous terms](terminology-decisions.md)

Start with one decision. Identify the process variable, the unit of observation, what was available when the decision was made, and the output. Choose the verb last. The phrases below are options for describing operations. They are neither quotations nor approved names for new methods.

## Match the wording to the operation

| What the reader needs to know | Possible wording | Check before using it |
|---|---|---|
| What was recorded? | collect process data, measure a process variable, record a temperature | A variable has an identity and units. A measurement has a value and usually a sampling time. A manipulated variable is an input adjusted by the controller. |
| Whose history was used? | estimate the delay from historical process data, use measurements from preceding plates | Identify the plates, batches or runs and the partition. A training archive and the observations available for a new diagnosis serve different purposes. [Delay estimation, p. 8](https://doi.org/10.1109/TIE.2026.3657018) |
| What was diagnosed? | detect an abnormal condition, identify the fault type, locate the affected unit | A binary alarm, a class and a location require distinct evidence. In multimodal diagnosis, specify which output uses electric current measurements and which uses images. [Furnace conditions, p. 1](https://doi.org/10.1109/TIE.2021.3070512) |
| What is grouped or fused? | assign variables to production stages, group correlated variables within a stage, fuse features across stages | A production stage follows the process route. A block can be a modeling choice. State which assignment is fixed, which weights vary, and at what time. [Continuous annealing, pp. 1–2](https://doi.org/10.1109/TIE.2014.2303781) |
| Which conditions changed? | distinguish operating modes, adapt a classifier to a target domain, evaluate on unseen operating conditions | Specify any target data used for fitting, normalization or model selection. New runs can repeat a known condition. A change in operating conditions alone does not establish concept drift. [Domain adaptation, p. 1](https://doi.org/10.1109/TIE.2022.3194654) |
| When was a measurement available? | sample variables at different rates, calculate the interval between samples, use measurements available by the decision time | Report a rate in samples per unit time, an interval in time units and a sampling time as a point. A delayed result can be unavailable even when its sampling time lies inside the window. [Rates, p. 1](https://doi.org/10.1109/TSMC.2025.3578475) · [Intervals, p. 2](https://doi.org/10.1109/TII.2025.3547031) |
| What was lost? | withhold consecutive measurements, impute missing values, evaluate reconstruction error | Distinguish imposed masks from recorded loss. Give the eligible measurements, denominator, duration and affected variables. An unscheduled sample is outside that denominator. Assess classification separately. [Sensor-specific missing rates, p. 2](https://doi.org/10.1016/j.neucom.2026.133238) |
| What changes over time? | extract time-domain features, estimate spectral components, capture short-term fluctuations and long-term trends | Name the signal and interval. Use parallel objects when combining two feature sets. Verify a cycle before calling two positions phase-aligned. A long window alone establishes no period. [Process dynamics, pp. 1–2](https://doi.org/10.1109/TII.2024.3476522) |
| What supervision was available? | train on labeled and unlabeled samples, generate pseudo-labels, update the teacher parameters | Identify independent labeled units and the target of each loss. State who supplies each label, which parameters change and which model makes the final prediction. [Semisupervised diagnosis, pp. 1–2](https://doi.org/10.1109/TII.2024.3523590) |
| What was unseen? | count labeled runs per fault class, identify unseen faults from class attributes | Count independent examples before extracting overlapping windows. Report the classes available for training and the source of any attributes. [Few-shot diagnosis, p. 1](https://doi.org/10.1109/TCYB.2023.3338768) · [Zero-shot diagnosis, p. 2](https://doi.org/10.1109/TII.2025.3584512) |
| How was prior knowledge used? | encode instrument descriptions, freeze the encoder, fine-tune selected layers | Specify the origin of the text and when it enters the computation. Distinguish stored embeddings from a language model executed at inference. [Language model adaptation, p. 1](https://doi.org/10.1016/j.compchemeng.2026.109705) |
| Which experts contribute? | compute expert weights, select experts for each stage, combine their outputs | A gating network may weight every output. Check whether unselected experts actually skip computation. Specify what changes the selection. [Soft sensing, p. 2](https://doi.org/10.1109/TII.2022.3202909) · [Sorting, p. 2](https://doi.org/10.1109/TII.2021.3114282) |
| What does a fuzzy quantity measure? | evaluate a membership function, compute the degree of membership in a set | Name the set and input. A membership degree, a mass assigned to a subset of classes and a calibrated class probability have different definitions. [Fault attributes, pp. 1, 11](https://doi.org/10.1109/TFUZZ.2024.3363708) |
| What evidence supports efficiency? | count model parameters, estimate arithmetic cost, measure inference time per sample | Report active and total parameters separately. A latency comparison requires matched devices, batch sizes, precision and timed operations. [Cost measures, p. 5](https://doi.org/10.1016/j.psep.2025.107781) |

Page numbers refer to the article PDF, starting at one. Each link illustrates the indicated topic. The checks in the last column are editorial decisions for the current manuscript.

## Resolve ambiguous labels

| Label to check | Ask what changed |
|---|---|
| *Unlabeled*, *unobserved*, *held out* | A fault label can be absent for a measured sample. A variable can be unobserved in a labeled run. A held-out run was deliberately excluded from a specified fitting step. |
| *Probe*, *probability*, *prediction* | A probe may be a classifier fitted to fixed features. A prediction may be a score, a probability or a class. Check which parameters were frozen before naming the classifier. |
| *Donor*, *source*, *reference* | Name the actual input, such as measurements from a different rate group. If attention is used, state which variable supplies the query and which measurements are weighted. |
| *Response*, *attribute*, *readout* | Name the variable and disturbance, the property encoded, or the mapping from features to scores. Preserve a technical term when the manuscript defines that specific role. |

## Check the phrase in context

Run [check_phrase_contexts.py](../scripts/check_phrase_contexts.py) from the repository root with local collections supplied in the two environment variables.

~~~sh
python3 scripts/check_phrase_contexts.py \
  --engineering "$ENGINEERING_PAPERS" --method "$METHOD_PAPERS" \
  --phrase "sampling intervals" --phrase "extract temporal features"
~~~

Use the same work label for different editions of a paper when passing individual files. Check coverage and the pages for each candidate in input order. If coverage is partial, inspect the skipped files before interpreting an apparent absence. Verify the noun, verb, object and scope in the surrounding sentences and equations. Separate observations during training from inputs available at diagnosis. A match in a cited title or an unrelated application is insufficient.

For a reusable component name, apply the [admission rule](engineering-application-terminology-bank.md#0-admit-names-not-search-counts). Check the complete meaning in at least two independent published engineering papers. Verify Chinese usage separately. If the operation is new, describe what it computes and define any proposed name at first use. A search with no matches calls for review.

## Final sentence check

- Write *each variable is measured* or *several variables are measured*. Use *in industrial processes* for a general setting and *in the reactor* for a specific unit.
- Specify what is updated. A classifier **assigns a label to a sample**. A gate **assigns weights to experts**. Report a probability only if the output has that interpretation.
- Use *a 10% missing rate* for the fraction missing. A change from 10% to 15% is five percentage points. Give the denominator when changing from instruments to whole records.
- Expand unclear figure labels such as *probs* and *two views*. State the probability represented or name the two inputs. A measurement from another sampling group needs a defined role before it can be called a source of information.
- End the abstract with one sentence on the verified outcome. When only an evaluation plan exists, specify what the comparison will test. Use a comma after a long introductory clause and punctuate a displayed equation according to its role in the sentence.
