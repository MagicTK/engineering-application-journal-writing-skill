# 工业过程故障诊断的英文用词

先分辨动作的对象、数据可用时间和论证条件，再核对逐字命中与词形扩展。用[分节句式与衔接](section-patterns_CN.md)回查论证，用[动作与对象](verb-object-choices_CN.md)和[词项覆盖表](phrase-coverage.md)复核措辞。

[English](process-wording-guide.md) · [工程应用术语库](engineering-application-terminology-bank_CN.md) · [易混概念辨析](terminology-decisions_CN.md)

先确定一次诊断涉及哪些过程变量、一条记录代表什么、判断时能取得哪些数据，以及最终输出是什么，再选动词。表中为英文写作备选，中文说明用于辨析含义。例句没有直接摘录论文，也不构成新模块名称的认定依据。

## 按实际操作选词

|需要交代的问题|英文备选|采用前核实|
|---|---|---|
|记录了什么|collect process data，measure a process variable，record a temperature|过程变量有名称和单位，一次测量有数值，通常还有采样时刻。控制器调整的是操纵变量，不能把所有测量变量都译成 manipulated variables。|
|用了哪些历史数据|estimate the delay from historical process data，use measurements from preceding plates|指出前几块板、哪些批次或运行记录，说明所属数据划分。用于训练的历史资料和本次诊断可取的先前观测应分别写清。[时延估计，第 8 页](https://doi.org/10.1109/TIE.2026.3657018)|
|诊断输出是什么|detect an abnormal condition，identify the fault type，locate the affected unit|是否报警、故障类别和异常位置需分别验证。多模态诊断还应交代哪些输出用到了电流测量，哪些用到了图像。[熔炉工况，第 1 页](https://doi.org/10.1109/TIE.2021.3070512)|
|对什么分组、融合|assign variables to production stages，group correlated variables within a stage，fuse features across stages|工序由生产路线划分，数据块可以由建模者划分。指明固定的归属关系、会变化的权重和更新时刻。[连续退火，第 1–2 页](https://doi.org/10.1109/TIE.2014.2303781)|
|哪些工况发生了变化|distinguish operating modes，adapt a classifier to a target domain，evaluate on unseen operating conditions|说明目标工况数据是否参与拟合、归一化或模型选择。新的运行记录可能仍来自已知工况。仅凭工况变化不能断定发生了概念漂移。[域适应，第 1 页](https://doi.org/10.1109/TIE.2022.3194654)|
|测量何时可用|sample variables at different rates，calculate the interval between samples，use measurements available by the decision time|采样速率表示单位时间采样数，采样间隔是时间差，采样时刻是时间点。样本在窗内采集，分析结果也可能在诊断后才到达。[速率，第 1 页](https://doi.org/10.1109/TSMC.2025.3578475) · [间隔，第 2 页](https://doi.org/10.1109/TII.2025.3547031)|
|缺了哪些数据|withhold consecutive measurements，impute missing values，evaluate reconstruction error|分清人为遮挡与实际缺测，说明计入分母的测量、缺失持续时间和受影响变量。未安排采样的时刻不计入应测数量。分类效果另行核验。[各传感器缺失率，第 2 页](https://doi.org/10.1016/j.neucom.2026.133238)|
|时间变化体现在哪里|extract time-domain features，estimate spectral components，capture short-term fluctuations and long-term trends|写明信号与区间。合并两类特征时使用并列的同类对象。不同周期的对应位置须有周期依据，长窗口本身不能证明同相位。[过程动态，第 1–2 页](https://doi.org/10.1109/TII.2024.3476522)|
|使用了哪些监督信息|train on labeled and unlabeled samples，generate pseudo-labels，update the teacher parameters|说明独立标注单位、各损失的训练目标、标签来源、哪些参数更新，以及最终由哪个模型给出类别。[半监督诊断，第 1–2 页](https://doi.org/10.1109/TII.2024.3523590)|
|到底什么未见|count labeled runs per fault class，identify unseen faults from class attributes|按每类独立实例统计后再划分重叠窗口。列明训练时有哪些类，类别属性来自哪里。[少样本诊断，第 1 页](https://doi.org/10.1109/TCYB.2023.3338768) · [零样本诊断，第 2 页](https://doi.org/10.1109/TII.2025.3584512)|
|先验知识如何进入模型|encode instrument descriptions，freeze the encoder，fine-tune selected layers|交代文本来源和使用时机。离线保存的表示和每次推断实际执行的语言模型应分开描述。[语言模型适配，第 1 页](https://doi.org/10.1016/j.compchemeng.2026.109705)|
|哪些专家参与了计算|compute expert weights，select experts for each stage，combine their outputs|门控网络也可能对全部输出加权。核实未入选的专家是否真的跳过计算，并说明哪些工艺测量影响选择。[软测量，第 2 页](https://doi.org/10.1109/TII.2022.3202909) · [分选，第 2 页](https://doi.org/10.1109/TII.2021.3114282)|
|模糊量衡量什么|evaluate a membership function，compute the degree of membership in a set|指明输入与所属集合。隶属度、分配给某个类别子集的证据质量和经校准的类别概率不可互换。[故障属性，第 1、11 页](https://doi.org/10.1109/TFUZZ.2024.3363708)|
|用什么证据说明效率|count model parameters，estimate arithmetic cost，measure inference time per sample|分别列出参与运算的参数量和总参数量。比较耗时须统一设备、批量、数值精度及计时包含的步骤。[计算代价，第 5 页](https://doi.org/10.1016/j.psep.2025.107781)|

页码从论文 PDF 第一页起算。文献链接用于定位对应主题，表中核对条件供当篇审稿时判断。

## 易误译的标签

|遇到的用词|先查明发生了什么|
|---|---|
|*Unlabeled*、*unobserved*、*held out*|已测样本可以缺故障标签，有标签的运行记录也可以缺测变量。留出的记录须指明被排除在哪一步拟合之外。|
|*Probe*、*probability*、*prediction*|probe 可能是用固定特征拟合的分类器，不能误译为概率。预测值可能是分数、概率或类别。指称冻结的分类器前先查哪些参数真正固定。|
|*Donor*、*source*、*reference*|先写实际输入，如其他采样速率组的测量。确有注意力运算时，说明查询来自哪个变量，哪些测量被赋权。|
|*Response*、*attribute*、*readout*|分别交代哪个变量受何种扰动而变化、编码了什么属性，或如何从特征得到分数。原稿已定义具体作用的专业词可以保留。|

## 回到上下文核对

把两个环境变量分别设为本地工程期刊和方法论文的目录，在仓库根目录运行 [check_phrase_contexts.py](../scripts/check_phrase_contexts.py)。

~~~sh
python3 scripts/check_phrase_contexts.py \
  --engineering "$ENGINEERING_PAPERS" --method "$METHOD_PAPERS" \
  --phrase "sampling intervals" --phrase "extract temporal features"
~~~

逐文件传入同一论文的不同版本时使用相同作品标识。先确认文件是否读全，再按输入顺序查每个词的命中页。若 coverage 为 partial，先排查 skipped 中的缺件或提取问题，不能把未读取的论文算作零命中。结合前后句、公式核实主语、动词、对象及范围。把训练期使用的量与诊断时可得的输入分别记录。只出现在所引题名或其他任务中的词不足以支持改名。

通用组件名按[术语库的名称准入规则](engineering-application-terminology-bank_CN.md)执行。完整名称的含义至少应在两篇独立、已发表的工程应用论文中核准。中文译法另行核实。若为本文新机制，先写清计算过程，并在首次出现时定义拟用名称。未检索到同名用法时，回看检索范围和上下文。

## 逐句收尾

- 主谓一致可对照 *each variable is measured* 与 *several variables are measured*。泛指工业过程可用 *in industrial processes*，指特定反应器可用 *in the reactor*。
- 明确分配对象。分类器 *assigns a label to a sample*，门控网络 *assigns weights to experts*。只有输出具备概率含义时才使用 probability。
- 缺失率为 10% 可写 *a 10% missing rate*。从 10% 增至 15% 是增加五个百分点。从单仪表改为全记录口径时，重新交代分母。
- 图中出现 *probs* 或 *two views* 时，明确概率对应的类别或写出两路输入。先说明另一个采样组的变量如何参与估计，再判断是否需要给它命名。
- 摘要结尾用一句话交代已核实的结果。仅有实验设计时写比较目的。较长的前置从句后用逗号，独立公式结尾按它在句中的语法作用选择标点。
