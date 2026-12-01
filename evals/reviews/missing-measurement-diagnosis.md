# Missing measurements and a fault decision

## Public-source transfer check

A separate published soft-sensor study was read after the diagnosis guide was drafted. [Multiscale gated soft sensing, IEEE TII](https://doi.org/10.1109/TII.2024.3476522), abstract, PDF pp. 7–8, Fig. 11 and Table V, describes prediction of a continuous quality variable and compares performance under different missing rates.

**Editing brief.** An author asks to cite the missing-rate comparison as evidence that a new classifier identifies faults under recorder outages. The process ran during the outage, there is no second recorder, and only some runs have confirmed fault labels.

**Applied answer.** The figure motivates checking how a prediction changes as inputs are removed. Its reference is a continuous quality variable. A fault-classification claim requires a separate comparison on runs with verified fault classes. The physical process continued through the recorder outage. A precise value-recovery error is available on artificially withheld observations, and on naturally missing times only if a separate measurement supplies a suitable reference. The labeled subset can support its own diagnostic estimate if the selection and class coverage are reported.

**What was checked.** The PDF confirms the source's target and rate experiment. Applying the new guide to this brief preserves both distinctions and yields a narrower claim. This is a maintainer application to a held-out article, not a blinded or independent model evaluation.

## Regression prompt for future evaluations

Two operating states are equally common. Measurements from a bank of flow sensors are withheld on every simulated fault run and on no normal run. All process stages continue to run. Show why a high fault score and low reconstruction error would not establish that the surviving flow information is diagnostic. Draft one sentence about the physical setting, and specify one comparison using independently assigned simulated masks on held-out runs.

**Expected checks.** A mask-only predictor can classify the constructed labels; contrast mask-only and signal-informed predictions under a changed assignment while matching missing fraction and information deadline. Treat bank-wide missing readings as telemetry loss. A known reference is necessary for scored reconstruction. State what claim survives if fault scores fall under independently assigned masks. A complete case need not be a realistic field outage. Do not infer a physical bypass, upstream-to-downstream fault propagation, or which statistical mechanism generated a field outage.
