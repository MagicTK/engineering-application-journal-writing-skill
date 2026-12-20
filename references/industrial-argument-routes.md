# Building an industrial paper around the decision

Once the primary task is clear, identify which decision changes under the second constraint. Check [sentence roles and transitions](section-patterns.md) and review [actions and objects](verb-object-choices.md) with the [phrase index](phrase-coverage.md).

[中文](industrial-argument-routes_CN.md) · [Topic guide](topic-playbooks.md) · [Sentence review](engineering-revision-pass.md) · [Evidence design](experiment-evidence-design.md)

Use these hypothetical examples to plan an argument or diagnose a weak transition. Every operation and comparison below is conditional. Check the implementation before describing a method, and the results before stating its effect. The examples do not establish terminology, novelty or performance.

## How to choose the main problem

Ask what decision the plant needs, what the instrument or inspection actually supplies and when the decision is due. Organize the introduction around that problem. Add a second constraint where it changes what an existing solution can do. If removing it leaves the input, supervision, decision and test unchanged, it may belong in the setting alone.

**Worked transition.** A viscosity assay arrives less often than the mixing measurements. The first part of the introduction can explain how methods relate these sources in time. If only a few batches have verified fault labels, make the next paragraph explain what remains unknown even after alignment. “Aligning the assay results with the mixing measurements identifies which observations belong to a batch. Only a few of these batches have been inspected for the fault of interest.” This motivates learning from other batches before introducing a training objective. A missing assay and an unconfirmed fault are different events. Vary the sampling schedule and the fraction of labeled batches independently.

**Compare before drafting.** For each paragraph, locate the closest industrial papers and record their first claim, the operation behind a representative result and the remaining limitation. Explain a few relevant studies sufficiently to tell what they measured and decided. Cite the family where a broader comparison is justified. Use original method papers to verify lower-level operations. Trace the noun and verb back to their objects in the source, especially when translating. See [operation names](operation-names.md).

In each example, **Opening** gives the abstract's industrial problem and the reason for the method. **Introduction** gives the argument in paragraph order. The three numbered pairs connect possible contributions to discriminating tests. Keep only genuine advances. A routine operation may explain another contribution. Avoid forcing a fixed count, voice or sentence pattern.

## 1. Multistage production

**Opening.** Coating defects can appear similar after drying even when the coating conditions differ. Combining all measurements from a production stage too early can conceal which variables distinguish the defects.

**Introduction.** Explain how coating and drying records are linked to one product. Review stage-specific models, then explain which distinctions are lost when only stage averages are exchanged. Introduce variable grouping after identifying which measurements may need joint analysis.

1. Link records by product identity. Compare with time alignment alone on the same products.
2. Estimate groups within each stage. Compare fixed and input-dependent groups with equal capacity.
3. Allow groups to use different measurements from another stage. Compare a shared stage representation and inspect confusions between similar defects.

**Figure and limit.** Draw two groups using different measurements at the same total stage weight. Learned weights describe feature use. Physical fault propagation requires separate evidence.

## 2. Multirate measurements

**Opening.** During distillation, temperature may be available before the next composition analysis. A classifier using an interpolated value must respect the time when the result becomes available.

**Introduction.** Start with the required decision time. Explain common-grid reconstruction and methods retaining the observation times. Show what a change in the reporting delay would do to the measurements available at diagnosis. Add scarce labels here if they limit estimation of relationships between rates.

1. Preserve actual observation times. Compare with resampling under the same cutoff.
2. Predict a slower variable from faster measurements. Withhold the target values and test errors by time since the last observation.
3. Combine information across rates for diagnosis. Compare with separate rate groups on identical runs and report errors by sampling schedule.

**Figure and limit.** Mark sampling, release and decision times on one axis. Separate imposed subsampling from instrument schedules and unscheduled outages.

## 3. Missing measurements

**Opening.** An interrupted pressure signal can leave several trajectories consistent with the observed flow. The diagnostic consequence depends on whether those trajectories support the same fault class.

**Introduction.** Explain the physical interruption, then how neighboring measurements constrain recovery. Describe why a long gap may remove the local comparison. Introduce longer histories only if the method uses them.

1. Represent available and missing values separately. Compare identical gaps with and without observation indicators.
2. Combine nearby observations and a longer history. Vary gap length at a fixed missing fraction and remove the longer history.
3. Check whether plausible reconstructions change the predicted class. Report both reconstruction error and diagnostic errors by gap pattern.

**Figure and limit.** Show alternative completions and the resulting decisions. Multiple window lengths alone do not establish periodic alignment or adaptive segmentation.

## 4. Semisupervised diagnosis

**Opening.** Many compressor runs are recorded, but only a subset receives a confirmed fault label. A reconstruction task may be solved by nearby sensors without learning the relationships relevant to diagnosis.

**Introduction.** Establish the fault distinction before discussing label scarcity. Compare supervised diagnosis, learning from unlabeled measurements and the information needed to solve each auxiliary task. Explain where labels connect the learned features to fault classes.

1. Restrict the inputs available for predicting a measured quantity. Compare with unrestricted reconstruction.
2. Train jointly on labeled and unlabeled runs. Hold labeled runs and validation costs fixed while varying access to unlabeled runs.
3. Use the learned features in a decision rule. Hold that rule fixed when testing the network, then hold the network fixed when testing the rule.

**Figure and limit.** Separate training paths from retained predictors. Report labels per independent run, including model selection. A gain in the full system may come from a separate decision rule.

## 5. Weak supervision

**Opening.** A winding inspection may identify a defective roll without identifying the affected interval. A roll label alone cannot validate the location predicted by a model.

**Introduction.** Explain the inspection unit and the required output resolution. Review whole-roll classification before discussing how local scores are combined. Identify which intervals, if any, have independent annotations.

1. Align process measurements with roll boundaries. Verify that no interval crosses a product boundary.
2. Aggregate interval scores into a roll decision. Compare alternative aggregation rules on the same rolls.
3. If localization is claimed, score predicted intervals against independently marked defects and measure false alarms per inspected length.

**Figure and limit.** Place the inspection label above the intervals. Distinguish inferred locations from verified ones. With roll labels alone, report roll-level performance.

## 6. Few-shot diagnosis

**Opening.** A rare valve malfunction may leave only a few independent examples. More overlapping windows can give one event excessive influence on the description of its class.

**Introduction.** Define a fault occurrence and its available measurements. Discuss what can be learned before a new example is labeled. Explain how the limited examples define the comparison used for a new occurrence.

1. Learn features from permitted prior data. Compare initialization choices under the same label budget.
2. Give each support event equal weight. Compare with pooling all windows when event durations differ.
3. Classify independent events. Vary examples per class and repeat the selection of support events.

**Figure and limit.** Show which windows belong to each event and which events supply class references. More windows from one occurrence do not increase the number of shots.

## 7. Zero-shot diagnosis

**Opening.** A new pump fault may have a documented symptom description but no labeled example. Two fault descriptions may agree on every quantity measured by the installed sensors.

**Introduction.** Define unavailable classes and permissible engineering knowledge. Compare methods for known classes with methods linking measurements to descriptions. Explain which observable symptom can distinguish the proposed classes.

1. Map symptoms to measured variables. Audit the mapping without target-class records.
2. Estimate the match between observed symptoms and each description. Remove or permute a distinguishing attribute.
3. Compare known and unseen classes under the declared candidate set. Report per-class confusions and the cost of rejecting ambiguous cases if rejection is implemented.

**Figure and limit.** Mark observed, unobserved and shared attributes. A new operating point for a known fault is a different task.

## 8. Changing operating conditions

**Opening.** A new load can shift normal motor current into a range previously associated with a fault. A diagnosis may be required before normal data at that load have been collected.

**Introduction.** Explain variation under normal operation. Contrast methods that update on target observations with those fitted on historical conditions alone. State whether the fault classes and historical conditions are comparable.

1. Estimate references from historical normal records. Verify which records supply normalization.
2. Compare classes at common operating points. Hold references fixed and compare uniform and setpoint-dependent weights.
3. Combine class scores for the new load. Report false alarms and fault recall for each transfer direction.

**Figure and limit.** Plot the same measured value against different normal ranges. With only one eligible reference, its normalized weight is always one, so the allocation of weights among operating points cannot be evaluated.

## 9. Mixture of experts and efficient inference

**Opening.** In a water treatment plant, similar deviations in effluent quality may occur under different inlet conditions. Measurements from another unit may help select a local model before the final classification.

**Introduction.** Start from local process models and joint diagnosis. Explain when combining fixed local outputs is insufficient. Introduce expert selection by specifying which measurements inform the choice and when. Discuss cost only if computation actually changes.

1. Add operating context to expert selection. Compare local-only selection on the same inputs.
2. Select a subset of experts. Compare sparse and dense execution at matched model capacity.
3. Combine the selected outputs. Measure errors by condition and end-to-end latency at matched hardware, batch size and preprocessing.

**Figure and limit.** Draw which experts execute for two matched local inputs. Distinguish active parameters, stored parameters and measured latency. Zeroing an output after evaluation saves no expert computation.

## 10. Pretrained encoders and large language models

**Opening.** Two instruments may report similar values in different units or locations. Their descriptions can clarify the physical meaning of a measurement if that information is available at prediction time.

**Introduction.** Explain the ambiguity in the process measurements. Establish what a numerical encoder can learn. Identify what pretraining or instrument descriptions add and how information reaches the prediction.

1. Associate values with variable identities, units and timing. Test incorrect pairings as a diagnostic check.
2. Adapt a pretrained representation. Compare frozen, adapted and suitably initialized alternatives with matched inputs.
3. Combine textual and numerical features. Compare authentic, permuted and absent descriptions while excluding fault labels and retrospective notes.

**Figure and limit.** Follow one measurement and its description to the classifier. Mark frozen and trainable operations. A pretrained numerical encoder alone does not demonstrate language understanding.

## 11. Fuzzy evidence

**Opening.** Two pressure instruments may support different fault hypotheses, or one may be unavailable. These states can require different decisions despite similar aggregate scores.

**Introduction.** Define the competing hypotheses and the meaning of each degree of support. Review how uncertainty is represented before describing evidence combination. Explain how the final decision treats disagreement and lack of observations.

1. Derive support from measurements. Check boundary cases and sensitivity to the membership function.
2. Combine sources under the stated assumptions. Compare missing, conflicting and duplicated inputs separately.
3. Convert the combined evidence into a decision. Report errors and decision coverage if cases can be deferred.

**Figure and limit.** Trace one missing source and one conflicting source through the equations. Do not interpret a membership degree as a calibrated probability without supporting analysis.

## 12. Multimodal diagnosis

**Opening.** A conveyor drive can draw similar current during overload and a mechanical obstruction. A camera may show whether material has accumulated, provided the relevant area is visible.

**Introduction.** Explain first what the electrical measurements reveal. Describe the added observation from video, the timing and the conditions that limit visibility. Identify the fault distinction that requires both sources.

1. Align frames and current measurements by event. Test sensitivity to a controlled timing offset.
2. Estimate what each modality contributes. Compare single-modality inputs under the same event split.
3. Combine observations under varying visibility. Report errors separately for clear, obstructed and unavailable images.

**Figure and limit.** Align a current trace and selected frames on the event timeline. Improvement on synchronized data cannot establish performance during camera loss.

## Closing the paper

In the abstract, reserve one sentence for the strongest supported finding and its essential qualification. When results are pending, state the evaluation objective. Keep case-specific protocols and lists of comparison methods in the experiments. Describe a benchmark transformation separately from the industrial acquisition process. For an unfinished comparison, provide the method rows, condition columns, units and intended figure axes with results left unfilled. In the conclusion, summarize the method and the supported finding, then identify the next unresolved engineering decision.
