# Engineering sentence review ｜ 工程论文逐句对读

[English guide](../../references/engineering-revision-pass.md) · [中文说明](../../references/engineering-revision-pass_CN.md)

Use one row per consequential edit. Keep this sheet with the project. Use your own words to describe published exemplars. 仅记录有实际作用的改动。对读表留在项目内，公开材料不附私人稿件、审稿原话或范文长段。

## Decision ｜ 这篇论文在判什么

| Item / 核查项 | Record / 填写 |
|---|---|
| Decision unit, target and time / 判决单位、目标与时点 | |
| Available measurements and labels / 此时可用的测量与标签 | |
| Two cases easily confused / 容易混淆的两个情形 | |
| Operation that loses the distinction / 丢失差别的具体操作 | |
| Proposed change and failure condition / 改动和仍会失效的条件 | |
| Comparable baseline and supporting evidence / 同条件对照及证据 | |
| Protected content and approval scope / 保护项和获准范围 | |

## Source comparison ｜ 按句子作用核实范文

| Role / 句子作用 | Journal, DOI, page and locator / 期刊、DOI、页与位置 | Object and verb / 工程对象与动作 | Conditions and limits / 条件和不可迁移的含义 |
|---|---|---|---|
| Opening and existing practice / 开头与现有做法 | | | |
| Limitation and bridge / 局限与承接 | | | |
| Operation and contribution / 运算与贡献 | | | |
| Algorithm or diagram / 算法或图示 | | | |
| Evidence and close / 实证和结尾 | | | |

## Read the finished argument ｜ 按实际校样回读

| Check / 核查 | Source and decision / 位置与判断 |
|---|---|
| PDF in hand, original and revision / 在读校样、原稿、本轮稿各是哪一版 | |
| Industrial case and competing explanation / 工业现象与另一种可能原因 | |
| Existing operation and what it misses / 现有方法在哪一步丢掉哪种差别 | |
| Central contribution in one sentence / 先用一句话概括整体贡献 | |
| Challenge, operation, purpose and locator / 每项挑战对应的操作、作用和公式位置 | |
| Path to the final decision / 从中间量到诊断或预测结果 | |
| Evidence common to the named cases / 各案例共同支持的结论 | |
| Limitations that change the interpretation / 影响结论的反例、代价和待核记录 | |
| Actual final sentence in the PDF / 排印稿实验收句原文 | |

If the same passage was edited twice, separate the most recent comparison from the cumulative history. 同一段多轮修改时，区分本次变化和累计变化。

## Paragraph review ｜ 逐段论证与引图

| Review / 检查 | Evidence and revision / 原句、依据及修改 |
|---|---|
| Same observation and two possible explanations / 同一观测可对应哪些不同原因 | |
| Need for the method and its industrial use / 为什么用这一类方法，为什么用在这个工艺环节 | |
| Choice, inputs, unchanged quantities and effect / 选择对象、依据、不变量及影响 | |
| Last inference and next opening / 上段留下的问题与下段首句 | |
| Consecutive openings that repeat a structure / 连续起句与有意平行的保留理由 | |
| Claim before each figure citation / 先讲什么，再用哪张图支持 | |
| Previous defect, revised source and printed page / 旧例、源文与排印页复核 | |

[Review paragraph openings](../../scripts/review_paragraphs.py) on both versions. Record one confirmed prior issue and the reason for any exception. 同一组名称核对两版。记录旧稿中的一处已知问题和现稿保留例外的理由。

## Section review ｜ 章节与实稿复核

| Check / 核查 | Source, decision and verification / 依据、处理与复查 |
|---|---|
| Reading PDF and source version / 作者当前 PDF 与源文件版本 | |
| Approved passages and intended changes / 保留段及真正需改的内容 | |
| Names to reserve for experiments / 案例名、对比方法与拼写变体 | |
| First use after moving a name / 后移后的首次定义与对应引文 | |
| Abstract through the method, captions included / 摘要到方法及图注的可见文字 | |
| Method and supported result in paragraph one / 结论首段的方法、实证与适用范围 | |
| Future work in paragraph two / 第二段所指的真实未决条件 | |
| Earlier defect detected and revised passage checked / 旧例命中与新稿复查 | |
| Project, root file, revision and compiled text / 项目、主文件、版本与排印稿核对 | |

## Edits ｜ 供作者判断

| PDF page, source line / 页与源行 | Original / 原句 | Revision / 修订句 | Why here / 本句与前后文 | Equation, data or code / 依据 | Status / 状态 |
|---|---|---|---|---|---|
| | | | | | |

## Trace one quantity ｜ 顺着同一个量读到底

| Input, unit and availability / 输入、单位和可见时点 | Operation and symbol / 运算与符号 | Diagram and algorithm line / 图与算法行 | Use at decision / 如何判决 | Matched test and limit / 对照与边界 |
|---|---|---|---|---|
| | | | | |

- [ ] One clear task still runs from the title to the conclusion. 题名、引言、动机和结论都落在同一任务。
- [ ] Each technical term is introduced before reuse. 列清变量、测量、特征、模型对象和操作，未经核证的名称保留为候选。
- [ ] Differences that matter remain in the final abstract. 摘要不提前宣布未测结论，影响主张的负结果没有被删去。
- [ ] Fitting and prediction use the stated information. 算法框、分支和图注对应真实输入与输出，空输入行为有出处。
- [ ] Review, publication and pending checks are separate. 区分已改、待作者决定、待核记录和已上线，课题组接管后保留已确认版本。
