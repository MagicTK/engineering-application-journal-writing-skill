# Argument And Prose Craft For Engineering Applications

## Purpose

Use this guide to turn a supported engineering contribution into coherent manuscript prose. It is self-contained: the writing procedure does not require another installed Skill. Apply it after identifying the engineering task, available evidence, and the actual contribution. Language revision must preserve the science and expose missing support in author notes.

The intended reader studies an engineering object: a process, equipment item, production line, sensing arrangement, or operating decision. Keep that object visible while explaining diagnosis, monitoring, root-cause analysis, soft sensing, anomaly detection, or another task. Introduce AI operations when their role in that task becomes clear.

## 1. Choose The Argument From The Contribution

Use [contribution routes](contribution-narratives.md) for route selection and its evidence requirements. Problem novelty and method novelty are separate questions. A manuscript can contribute through a new formulation, interacting conditions, a mechanism for an established problem, engineering adaptation, or a focused comparative finding. Several routes can coexist.

In prose, give the dominant route the emphasis it needs: define what changes in a new formulation; explain the interaction for a coupled-condition study; connect the remaining capability to the mechanism for an established task; and show which operating requirement makes an adaptation necessary. An empirical contribution should explain what the comparison teaches about the engineering task. Classify the work from its formulation and evidence before choosing a label.

The contribution list should follow these actual advances. It has no preset item count. Keep related mechanisms together when they support one claim. A long module list and a blanket best-performance claim do not substitute for a clear advance.

## 2. Build The Engineering Argument

Construct an internal argument map before drafting:

`engineering objective -> relevant operating condition -> established capability -> remaining requirement -> design response -> discriminating evidence -> engineering implication`

Each arrow must express a reason. An operating condition may change which measurements are available; that change may invalidate an assumption; a mechanism may then preserve information that the decision requires. Explain those links using the manuscript's facts. A chain of adjectives cannot supply them.

For each central claim, record:

| Field | What the author must supply |
|---|---|
| Engineering objective | The decision or quantity that matters in the process |
| Relevant condition | The measured or specified constraint, including its source |
| Closest prior capability | What the cited approach accomplishes under its reported assumptions |
| Remaining requirement | The exact capability relevant to this manuscript and why it remains open |
| Design response | The operation that responds to that requirement |
| Evidence | The comparison, intervention, measurement, or analysis that tests the claim |
| Implication | What the evidence changes for the engineering task |

The map is an authoring aid. Do not paste its field labels or audit language into the manuscript. If a field is unsupported, record the missing source or experiment in an author note and draft the supported parts.

## 3. Compare Prior Work Fairly

First explain a method family's achievement and the conditions enabling it. Then identify the difference relevant to the current study. Attribute only claims verified in the source.

Distinguish three statements:

- **An assumption is specified:** the source states or the implementation requires it. Explain its relevance to the current condition.
- **A setting was not evaluated:** the reported evidence leaves performance in that setting unresolved. This does not establish failure there.
- **A limitation was observed:** the source or a documented, fair reproduction measures the limitation. State the tested condition and measurement.

Avoid collective accusations such as “existing methods ignore industrial complexity” and unsupported claims about what authors failed to consider. Describe the relevant methods, assumptions, and evidence. Use “first,” “unexplored,” and “no existing method” only when a documented literature search supports that scope.

For a focused comparison, justify the reference method by task relevance and comparable assumptions. Report improvement relative to the evaluated references. A focused comparison need not claim superiority to every method, and it must still include the closest relevant alternatives when they could change the conclusion.

Generalization is an evaluation claim. Identify the population to which the prediction claim applies and the independent units held out. New samples from the same population can evaluate predictive generalization; changed regimes, periods, equipment or sites require corresponding evidence when transfer is claimed. Robustness to a specified missing-data pattern does not by itself establish transfer to another plant. Link practical value to a measured quantity such as false alarms, detection delay, estimation error, annotation effort, or resource demand when that quantity is available.

## 4. Make Sentences Carry The Reasoning

Use these as editing questions, not rigid sentence templates:

1. **Known to new:** does the opening connect to a defined object or the preceding result before introducing the next concept?
2. **Subject and action:** can the reader identify what performs the operation, what changes, and under what condition? Keep the subject near its verb. When listing operations, make modifier scope explicit: a clause defining how one input is obtained must not ambiguously describe subsequent transformations. Reorder or split the sentence without changing the mathematical dependency.
3. **Emphasis:** does the sentence end on the information the reader should carry forward?
4. **Specific reference:** replace an ambiguous “this” with “this missingness pattern,” “this comparison,” or the appropriate object.
5. **Information gain:** does the sentence add a fact, relation, operation, evidence, or necessary inference? Delete statements that only announce importance or clarity.
6. **Claim strength:** is an observation presented as an observation, an explanation as an inference, and a hypothesis as something to test?

Prefer verbs that name operations: estimate, constrain, align, propagate, compare, or measure. Keep conventional passive constructions when the measured object deserves emphasis. Preserve an accurate verb such as “combine” or “extend” when it describes the work; replacing it with “develop” cannot increase scientific novelty.

## 5. Give Each Paragraph One Main Job

Write a one-line author note describing the paragraph's purpose. Then check whether each sentence advances it. A paragraph may establish a phenomenon, compare a method family, derive a requirement, explain a mechanism, interpret a result, or discuss a transfer condition.

A useful progression is point -> supporting facts or reasoning -> implication. A paragraph need not end with a summary when the reasoning already reaches its destination. Transitions should carry substantive links: the changed condition, the remaining requirement, or the consequence of the previous operation. Repeated “Furthermore” or “To address this issue” cannot establish those links.

When drafting selected sections from a fact sheet, select facts for each section's purpose rather than forcing every supplied detail into the requested excerpts. Reproducibility details can remain assigned to Methods or Experiments, with an author note if those sections are outside the request. After shortening one section, read the excerpts together: moving its surplus setup checklist into the Introduction does not improve the argument. In an existing manuscript, preserve those facts in their appropriate home; this selection rule does not authorize deleting protected content or omitting a condition essential to a claim.

When successive paragraphs motivate different parts of a method, identify what changes between them. One may concern **which relationships are represented**, another **which temporal information is available**, and another **what supervision constrains learning**. These are useful distinctions only when supported by the paper. The next paragraph should introduce its own consequence, not repeat `complex dependencies remain challenging` with different module names. Conversely, one underlying problem can motivate several cooperating operations; do not invent a separate research gap for each component.

Checked examples show several valid structures: P04 moves from structural information to a frequency-representation question; P08 develops one information-granularity issue using an illustrative sampling example; P17 distinguishes scarce quality labels from degraded measurements; P34 relates quality relevance to incomplete multirate observation. These are observations about argument organization, not endorsements of every broad limitation claim in those papers. Use [the source locations](published-evidence.md) and retain only distinctions established for the current study.

For Related Work, arrange the progression around changing capabilities and assumptions. For example, a discussion may move from learning with complete measurements, to using partial observations, to jointly handling observation loss and scarce labels. Use that sequence only when the cited literature and the paper's task support it. Explain what each family enables and which condition motivates the next family. The sequence need not be chronological, and each subsection need not end by criticizing prior work.

If Related Work is integrated into the Introduction, first map each retained paragraph to its role: establish prior capability, compare assumptions, support a remaining requirement, or supply essential context. Place its evidence near the claim it supports, combine overlapping summaries, and write the connecting sentence around the shared object. Preserve useful opening/closing logic without preserving every original sentence. Do not remove the entire evidence chain because its section heading disappears, or move citations so far that they appear to support a different claim.

For Results, distinguish the roles of text and figures. The text states and interprets the supported finding; a caption identifies the setup, plotted quantities, and enough context to read the figure. Keep them consistent without requiring the same conclusion to appear three times.

<a id="published-paragraph-review"></a>

### Reading a manuscript alongside published papers / 用已发表范文逐段对读

For a first draft or a full revision, select three to five published papers that answer different needs. One should face the same engineering decision, another should have comparable measurement or label constraints, and a third can inform the method or comparison design. For each, note the figure, section or PDF page that supports the comparison. A forecasting paper can illustrate how to depict acquisition times. A diagnostic paper with verified class labels is the relevant reference for what a fault-classification result means. The [published evidence index](published-evidence.md) gives examples with passage locations.

Before writing the opening sentences, identify the decision each exemplar motivates, the observation that makes it difficult, and the point at which the paper introduces a particular application. Build the new outline around the present decision and its evidence. State the job of each paragraph and what the next paragraph needs from it. Check that the abstract, method overview, experiments, and conclusion each keep the same meaning of the target, available inputs, and evaluation unit. In a general-method paper, move from variable roles to named instruments when introducing a worked example or a case study. A process-specific paper can introduce the named operation in its first sentence when it defines the problem. Use the same questions during revision to discover omissions across the whole draft.

For the abstract opening, identify the engineering decision, the observations it relies on, and the condition that makes the decision uncertain. Follow that condition into the specific research problem before naming the method. In the introduction, place a source beside the first substantive claim it supports. A paper on industrial imputation can establish a documented pattern of data loss. A study comparing classifiers can establish how researchers have evaluated fault identification with incomplete observations. Check the scope of each attribution and carry the unresolved point into the next paragraph.

摘要起笔先交代工程任务依赖什么信息，继而说明这些信息在什么条件下不足。引言展开同一问题时，在首次陈述已有发现或方法能力处就地给出出处。首先逐句标明范文的作用，再检查本稿中的依据。例如，烧结插补研究可以支持工业缺失模式的描述，故障分类对比研究可以支持补全后判类这一研究路线。每段所需引文取决于其实际论断。

逐段对读时，先给现稿每段写一句旁注：它承接上文哪个对象，给读者增加什么事实，留下什么问题。再读范文中承担同一作用的段落，记录可借鉴的推理次序及其适用条件。可以学习作者如何从一个实测现象提出问题。句子、实验结论和未公开素材各有归属。

| Section / 位置 | What to compare in the source and draft / 对读落点 |
|---|---|
| Abstract / 摘要 | Trace one engineering decision from the opening phenomenon through the distinguishing operation to the measured outcome. 若只验证了中间量，末句写明这个量；最终任务的效果仍须相应标签验证。 |
| Introduction / 引言 | Read the last sentence of each paragraph together with the first of the next. Identify what a cited method can recover or decide, which information it needs, and which condition leads to the next family. 引用作者提出的方法时，把引文放在相应姓名后；若数篇工作支撑同一命题，可按命题合写。 |
| Motivation and problem formulation / 动机与问题定义 | Introduce an observed or explicitly illustrative case. State when the decision is due, what is observable then, and how the outcome is checked. 举例中的两个时刻、受影响的对象和数据单位应能在随后定义中逐一找到。 |
| Method / 方法 | At a section boundary, carry the preceding output into the first operation that consumes it. Name the object and its units, index or dimensions where these explain the operation. Timing assumptions in equations, captions and algorithm inputs must agree. |
| Experiment and conclusion / 实验与结论 | State the question before naming the table. Describe comparators once in the setup, then interpret a matched difference and its denominator. 结论区分模型的数学性质、实测结果及仍需在哪些工况验证。 |

**A paragraph transition / 一个段落接口。** Suppose a second gauge reports after a diagnosis has been issued. An introduction can close with “The second gauge can help reconstruct the earlier pressure excursion once its reading arrives.” The next paragraph can open with “At the original decision time, only the first gauge was available to distinguish the two faults.” The returning gauge connects the two paragraphs and motivates a comparison at a specified deadline. 中文可写“第二支仪表恢复上报后，新增读数可以约束此前的压力变化。首次诊断只能依据当时已收到的读数，因此还需判断这部分测量能否区分两类故障。” This is an illustrative scenario, not an empirical result.

**Introducing a pretrained model.** In the second page of their Introduction, Zhao et al. identify the work an expert does when assigning semantic attributes to faults. Once they characterize that work as a language task, introducing a language model has an engineering rationale. They next ask whether its training supplies the required domain knowledge. A paper on numerical measurements needs its own bridge. For example, an estimate of a missing pressure transient could reproduce the operating level shared by two faults. The next paragraph can ask whether adding that estimate changes their relative class scores when both records pass through the same encoder. Only then does pretraining enter the argument as a way to learn the temporal representation. Use the numerical encoder's original study to support its capabilities and paired labeled runs to test the diagnostic claim. [Zhao et al., Control Engineering Practice](https://doi.org/10.1016/j.conengprac.2025.106406) · [Goswami et al., ICML](https://proceedings.mlr.press/v235/goswami24a.html)

引入新技术时，先找出上段末尾尚待解决的具体操作，再从已发表论文中核查该技术能承担这项操作的依据。对读卡可记录“范文及页码／上段留下的问题／本段新增的能力和限制／下一段要检验的判断”。保留这条推理关系，用当前论文的测点、响应和判决时间重写。

**Four passes for a substantial revision / 四轮复核。**

1. **Argument.** Mark the decision, observation and result in each paper and in the draft. Redirect passages whose evidence concerns a different task. 核对摘要、贡献和结论描述的是同一项工程任务。
2. **Paragraphs.** Read neighboring paragraphs and chapter boundaries in sequence. Repair a jump by supplying the specific missing relationship. A short paragraph that already completes its job may remain short. 重点检查综述转动机、动机转定义、方法总览转分模块。
3. **Terms and figures.** Follow one example through the symbols, data path, caption and text. Check the verb against the object: instruments record measurements, a model estimates missing values, and a classifier assigns a fault class. 首次引图时，先陈述现象或关系，再将读者引到相应子图。
4. **Evidence and proof.** Read the tables at publication size, reconcile the denominators and labels, and trace each result sentence back to its unit of evaluation. For a consequential change retain the location, original sentence, revised sentence, source passage and reason. 最后回读摘要中的结果句，确认每项结论都能追溯到对应证据。

For diagnosis, worked examples of acquisition deadlines, missing fractions and downstream outcomes appear in [fault diagnosis with incomplete measurements](diagnosis-with-missing-measurements.md#measurement-loss-example).

## 6. Remove Defensive And Empty Prose

Classify a flagged sentence before editing it:

| Function | Treatment |
|---|---|
| Protective metadiscourse or imagined objection | Delete when it adds no scientific information |
| Repeated claim about importance, clarity, or novelty | Replace with the specific finding or delete |
| Necessary scope condition | State the evaluated scope directly; keep it close when omission would mislead |
| Methodological limitation | Describe its effect on interpretation in Methods or Discussion |
| Real uncertainty | Name its source and calibrate the verb |
| Substantive contrast | Retain when the distinction is part of the argument |

Flag habitual “not X but Y,” “we do not claim,” “to avoid misunderstanding,” “it should be emphasized,” and “this further clarifies.” They are inspection cues, not forbidden strings. Retain a meaningful distinction, such as fault localization versus causal identification, when the reader needs it. Remove the surrounding self-protection.

Keep an essential qualifier in the Abstract or result sentence when the claim would otherwise change meaning. Put detailed design limits in Methods and their practical consequences in Discussion. Repetition is warranted only when another statement independently needs the boundary to remain accurate.

Do not remove uncertainty to sound confident, soften a confirmed result into multiple hedges, or add unmeasured benefits while polishing. Natural academic style follows from precise objects, informative verbs, and cumulative reasoning. Evaluate language by information, logic, and evidence. Vocabulary, punctuation, and sentence length cannot establish whether a passage was AI-generated; do not impose mechanical word bans, punctuation quotas, sentence-length quotas, or AI-detection probability targets. Do not introduce artificial variation merely to change a surface pattern.

## 7. Small Engineering Revision Examples

These examples demonstrate language choices in hypothetical settings. They report no project findings and supply no experimental numbers. The revised prose is usable only when the stated prerequisite is confirmed; otherwise retain the issue in author notes. Literature citations must come from verified sources.

### A. An Established Problem With A Specific Remaining Requirement

**Author diagnosis:** the problem is fault diagnosis with incomplete measurements. The draft's “entirely new problem” label has no support. The relevant cited methods require a fixed sensor set, while the current study addresses varying sensor availability. Verify that distinction before drafting.

**Before:** “Existing methods ignore the complexity of real industry. We therefore propose an entirely new fault-diagnosis problem and a revolutionary framework.”

**Manuscript prose after verification:** “The cited methods diagnose faults using a fixed sensor set. Sensor availability varies in the process considered here, requiring diagnostic decisions from different subsets of measurements. The proposed aggregation rule operates on the measurements available in each window.”

The final sentence requires a method that actually performs that operation. Add citations to the first sentence and a source for the operating condition. The paragraph makes no performance claim.

### B. A Coupled Condition Requiring Investigation

**Author diagnosis:** sparse labels and changing operating conditions are both present. Their interaction is a proposed motivation; the mechanism and empirical effect still need evidence.

**Before:** “Few labels and unknown conditions create a fundamentally new problem that previous studies cannot solve.”

**Manuscript prose for a study question:** “This study examines fault diagnosis when labeled examples are scarce and operating conditions change. The evaluation tests how these conditions jointly affect diagnosis and whether the proposed adaptation mechanism reduces the resulting error.”

Use this wording for an evaluation the manuscript actually specifies. To claim a new coupled problem, additionally establish the distinguishing interaction and its relation to the closest formulations. Do not turn a planned test into a completed result.

### C. A Direct Scope Statement

**Author diagnosis:** only historical production records have been evaluated. The scope belongs beside the data description; the paper cannot claim deployed benefit.

**Before:** “We do not claim that the method has already been deployed, and this should not be taken to imply that it resolves every practical issue.”

**Manuscript prose:** “The evaluation uses historical production records from the studied process.”

If timing or feedback affects interpretation, specify it in the experimental design and discuss the required prospective validation. The short sentence alone must not erase such a material limit.

### D. Information Flow In A Method Paragraph

**Author diagnosis:** the method includes a valid indicator for unavailable measurements; its use in the estimator is confirmed.

**Before:** “A mask is introduced. Furthermore, missing data are important. This allows the model to effectively extract better features.”

**Manuscript prose:** “Unavailable sensor readings are marked by a binary mask. The estimator uses this mask to separate observed values from imputed inputs.”

The second sentence develops the object introduced by the first and names the operation. Any accuracy benefit requires separate evidence.

### E. A Quantitative Result That Has Not Been Supplied

**Before:** “The excellent results further clarify the superiority and generalization ability of our method.”

**Author diagnosis:** identify the metric, comparator, evaluation condition, measured difference, and uncertainty. Determine whether the split actually tests generalization.

**Author-only drafting scaffold:** “Under [verified condition], [method] achieves [measured metric] compared with [verified comparator result]. [Additional analysis] supports [specific interpretation].”

This scaffold is not manuscript-ready. Obtain the real values and supporting analysis, or restrict the draft to verified observations. Do not fill the gaps with plausible numbers or substitute another unsupported adjective.

### F. Two Requirements Without Repeating One Gap

**Synthetic, confirmed setting:** the process has a known unit map, and measured response patterns vary over time within those units. The method uses the map for fixed unit membership and learns input-dependent weights inside each unit. No claim about all existing methods is supplied.

**Local transition:** "The unit map specifies where the measurements originate. The observed response patterns vary within these units. An input-dependent weighting mechanism represents these variations while retaining the unit membership."

The connection is between a fixed structural assignment and a changing modeled contribution, not between `good knowledge` and `bad data`. This example explains a design reason, not a demonstrated accuracy gain or proof that learned weights measure diagnostic relevance. It need not be used in a method without those two confirmed properties. For a time-frequency paper, replace this reasoning with its actual temporal or spectral requirement rather than importing a grouping narrative.

### G. An Observation Pattern Becomes An Estimation Requirement

**Synthetic, confirmed setting:** sensor groups have different fixed sampling intervals; the proposed estimator uses the observed variables directly in a likelihood, and a supervised equation maps its estimated state to a quality target. It does not first impute a complete measurement grid.

**Local transition:** "The sensor groups are measured at different intervals, leaving only a subset of variables observed at many prediction times. An observed-subset likelihood incorporates the available measurements into a common state estimate. A supervised output equation relates this state to the quality target."

The acquisition fact motivates the operation, and the resulting state supplies the target estimate. This is not an assertion that unobserved values have been recovered or that all multi-rate methods need a latent state. A completion-based or interval-encoding method needs its own verified connection instead. If comparing prior work, add the checked assumption and source that make this requirement relevant; these three sentences alone do not establish novelty or a literature gap.

### H. Decide Whether to Accept a Language-Tool Suggestion / 语言建议取舍

Compare propositions before counting words. Identify the actor, the object, the observation interval or denominator, and the strength of the verb on both sides. **Correct** an error with a determinate reading; **keep** a clear original when the change is merely stylistic; **query** a change that needs an unknown fact. When the user wants revision and a suggestion fails this test, a smaller third wording may work. Passive voice suits a known procedure when its operator is unknown or immaterial; a possessive or a shorter noun stack is not automatically clearer.

**Fictional one-sentence edit:** “The shift lead's inspection was logged after shutdown.” A tool proposes “The shift lead logged the inspection after shutdown.” The original attributes the inspection, not the log entry. **Keep the original** when that distinction matters. If only the log update and its timing are confirmed, write “The inspection log was updated after shutdown.” Neither version establishes when the inspection took place. 中文：检查者不一定是记录人。原句若要保留检查者，就不要为改主动语态而指定记录人；若只确认了日志更新时间，也不要把它改成检查时间。

In Results, name the comparison before compressing it. Delete a closing sentence that only announces that the preceding numbers “demonstrate an effect.” Keep a closure that identifies a real exception, operating condition or decision; never delete a qualifier just because it lengthens the sentence. 中文：若段末只是再说一次“结果说明参数有影响”，可以删；若限定了哪种工况下没有改善、比较基线或计量口径，则应保留。给作者标明是纠错、可选改写还是待核事实，不把语气偏好列为语法错误。

### Agreement, timing and experimental controls / 数、时点与对照实验

Check whether a list describes simultaneous inputs or alternatives evaluated in turn. If each run designates one target from several instruments, “the estimate for the designated target” is singular. Changing it to “their estimates” changes the classifier input. When “including fallbacks” applies to multiple outcomes, identify the eligible cases in a separate sentence so the qualifier covers every reported outcome.

In an ablation, name the component or training objective that changes and the outcome being compared. “Controls for” implies adjustment for another factor. Use it only when the design actually makes that adjustment. In timing statements, distinguish when a sensor acquires a measurement, when the diagnostic system receives it, and whether using it improves a decision at the stated deadline.

连读修改句前后的段落。段首的 “that comparison” 若可能指向两种比较，就写出本段固定的条件和改变的输入。把图号放在需要图证的判断旁；图本身是讨论对象时，也可以作主语。对照表格中的待测标记检查动词时态，再从编译后的句子核对图号、符号、逗号和空格。

### Two ways to write about a new production condition / 新工况的两种段落

**A. Predict before target data exist.** P50 (TCYB), abstract, introductory comparisons on pp.1–2 and experiments from p.6, starts from the access restriction on adaptation. An original example: “The inspection model must be set before production starts on a new tool. Historical tools provide labeled traces, but measurements from the new tool are unavailable when the model is selected.” The first sentence fixes the deadline; the second makes *which* adaptation evidence is absent explicit. A paragraph on existing target-data methods can now end with their access assumption. Do not claim that those methods have low accuracy under their intended protocol. The formulation must withhold target data from fitting **and selection**; the experiment withholds complete tool conditions.

**B. Adapt after target production begins.** P78 (TII), abstract, pp.2–3 and case studies from p.5, instead retains a source model and adapts with unlabeled target measurements. “After a tool change, new traces become available before the first inspection report. A diagnosis model can use these traces for adaptation, but their fault labels cannot guide that update.” The second sentence changes the methodological question. Contributions should explain what changes during adaptation; Methods must distinguish the retained source model, available measurements and parameters updated. The experiment measures performance after a declared amount of target access, separately from any pre-adaptation prediction.

中文：A 的难点是“在看到目标工况之前就定好模型”，B 的难点是“现在能看到目标测量，却还没有目标标签”。这不是同一个 however 换两个同义词。把模型名删掉，这两个困难仍然成立。若参考工作只报告过 B，不能写成它在 A 上实验失败；应指出它需要 A 不允许使用的信息。若此次还能用少量目标标签，改写为第三种协议，注明有标签的独立样本数及其使用阶段。

### When the method chooses tools / 当方法负责选工具

In [He et al.](https://ietresearch.onlinelibrary.wiley.com/doi/full/10.1049/cim2.70080), read the end of Sec. 1, Sec. 2.1 and the execution checks in Sec. 2 against the experimental questions in Sec. 3. The important transition is from choosing a suitable specialist to making the specialist's decision; not every answer produced by the entire system is an LLM prediction. This IET paper is an industrial routing example, not an IEEE precedent for every agent claim.

An original passage for a **fictional** valve-test bench: “A vibration test and a pressure-decay test call for different diagnostic routines. A maintenance request may identify the valve without specifying which test produced the file. We check the request against its acquisition metadata before selecting a routine. When the metadata do not identify the test, the system refers the request for inspection.” Sentence 1 gives the engineering reason for routing; 2 locates the ambiguity; 3 introduces evidence that can resolve it; 4 bounds execution. In Results give the fraction referred to review as well as accuracy among automatically processed requests. Neither measure alone gives correct decisions per incoming request. This narrative does not require an LLM: a rule-based selector is a serious comparison, not evidence that the challenge is solved or novel.

中文：若输入请求只写了设备，没写检测类型，真正的难点不是“缺少智能体”，而是“在证据不全时能否匹配可用工具，何时必须转人工”。引言写这一判断，公式定义可选工具、允许读取的资料和拒绝执行条件；方法写谁核验、谁选、谁输出故障判断；结果区分选对、判对和转人工。若研究只用大模型从手册离线生成固定描述，则应删掉这套选工具叙事。

## 8. Delivery And Final Pass

Separate the output into manuscript text and concise author notes when unresolved support exists. Author notes identify the source, experiment, or scientific decision needed; the manuscript contains the supported argument. Use visibly marked placeholders only in an internal draft. Do not silently resolve scientific uncertainty through language edits.

Check that the contribution route matches the work; prior capability is represented fairly; each claimed improvement has matching evidence; paragraphs advance through substantive links; essential scope survives; and empty praise, protective metadiscourse, and repeated conclusions have been removed. Preserve formulas, citations, measured values, author terminology locks, and layout constraints.

## Adaptation Note

This guide adapts general practices examined in `anti-defensive-writing`, `research-writing-skill`, `ml-paper-writing`, and `systems-paper-writing`: direct claims with necessary precision, evidence-preserving revision, reader-oriented information order, and traceable design arguments. The engineering examples and procedures here are newly written. Conference page budgets, fixed contribution counts, repetition formulas, and promotional novelty vocabulary are not adopted. Source provenance and currency are tracked at suite level.
