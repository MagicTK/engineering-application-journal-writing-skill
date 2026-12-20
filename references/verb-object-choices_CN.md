# 先确定工程对象，再选择动作

[English](verb-object-choices.md) · [词项与动宾覆盖表](phrase-coverage.md) · [句子与段落衔接](section-patterns_CN.md) · [按工业问题组织论证](industrial-argument-routes_CN.md)

## 逐句检查

1. 先用作者熟悉的语言说清原意。谁在什么时刻，依据哪个测量量，对什么对象作什么判断。连读前句、当前句、后句，以及上段末句和下段首句。
2. 先查相同工业任务和相同约束的论文。兼有两个问题时明确主问题，另找能说明第二个约束的论文。按主语、动词、宾语和成立条件逐项看上下文。单复数、连字符分别查，动词变形另查。
3. 摘要和引言使用工程期刊能对应实际生产对象的语言。查方法论文时聚焦投影、注意力、池化等具体运算。由技术操作上升为应用模块时，补足所处理的过程量和解决的诊断困难。
4. 依据本稿重写，把前一步得到的量带入下一步。衔接可以是隐含的，无须逐句复述前一句的宾语。交接时保留位置、原句、改句、上下句、理由、依据页码和待查事实。
5. 去掉转折词读一遍。如果前后因果随之消失，优先补论据或说明操作。频次高的替代词若改变了作者原意，则保留原句。

## 如何使用覆盖表

针对 88 篇工程文章和 60 篇方法文章进行描述性统计。方法组包含预印本。从摘要至参考文献前按独立论文计数，摘要是全文的子集。动词扩展列留空表示未查词形，已查的扩展数含变形，不能与逐字数相加。命中可能出现在图注或其他研究任务中。这组样本与套件公开书目有区别，公开版只提供汇总。使用时应在自己的同题范文中复核。

同义时优先选择多篇反复出现的表达。只命中一两篇时逐处读上下文。零命中时核查连字符、单复数、同义表达和领域原始定义。有明确定义且不可替代的低频术语仍可使用。若删除自拟名称后操作反而更清楚，就直接写对象与动作。人名、单位、故障编号和数学符号另查。

## 按问题选择搭配

| 先明确的问题 | 待核对的英文搭配 | 使用条件 |
|---|---|---|
| 对象与工况 | collect process data, measure the outlet temperature, identify a fault, distinguish operating modes | 变量指被测的量，测量值指一次观测。一条运行记录可生成多个窗口，说明真正的分析单位。 |
| 多工序 | group variables within a stage, assign weights to the stages, combine features across stages | 工序取决于工艺，分组可随输入变化。先解释只保留一个工序特征会掩盖什么差异。 |
| 多专家与轻量化 | select an expert for each stage, weight its output, evaluate only the selected experts | 分清门控和专家分别读取哪些量。稀疏权重本身不能证明跳过了计算或降低了延迟。 |
| 多速率 | sample at different rates, retain the acquisition times, align measurements over a common interval | 区分采样率、采样间隔、时间戳和参考时刻。共同终点不保证时长相同或同时采样。 |
| 有限标签 | label a run, train on labeled and unlabeled samples, generate pseudo-labels, update the teacher | 先交代标签属于记录还是窗口。明确谁可以使用标签。少样本看类别可用标注数，零样本看训练期间未见的类别。 |
| 数据缺失 | reconstruct missing values, impute a measurement, classify a partially observed sample | 按计划未采与应采而缺分开。若直接用已观测量分类，就只评价相应分类结果。 |
| 变工况 | vary the setpoint, hold out an operating mode, assign weights to source domains | 区分设定值、扰动指令和实测值。新工况中也可能是已见故障。 |
| 预训练与语言模型 | encode instrument descriptions, freeze the encoder, update the adapter parameters | 分清离线更新的参数、新样本到来时计算的特征和缓存对象。 |
| 模糊与证据 | calculate membership degrees, assign mass to a focal set, combine evidence | 分清隶属度、证据质量和分类概率。说清无效观测如何处理，公式适用于哪些观测。 |
| 时频域 | extract time-domain features, obtain frequency-domain features from spectral coefficients | 并列对象处于同一层次。频谱系数可作投影输入，低频分量本身不足以证明周期性。核对单次观测时的处理。 |
| 多模态 | record three-phase currents, acquire video frames, locate the abnormal region | 交代镜头真正拍到的物理表面。区分区域标注、预测掩码和注意力图。检查分类单位和定位单位。 |
| 效率 | count trainable parameters, estimate computation, measure inference time | 存储、可训练和实际参与运算的参数分别统计。报告实测用时须给出硬件、批量和计时范围。 |

## 慎用表达和核对方法

| 需回看原意 | 按实际含义选择 |
|---|---|
| donor variable, receiving cluster | 测量来自另一采样速率时写 measurements sampled at another rate。若确有供体选择机制则另作定义。变量分组先解释对象与理由。 |
| feed the probs, frozen probes | 写明传入的是 class probabilities、logits 还是 features。若两个辅助分类器参数不更新，可写 keep the two auxiliary classifiers fixed。 |
| successive blocks, production history, earlier records | 按对象写 consecutive observation windows、measurements from preceding plates 或 historical process data。区分时间顺序、生产顺序和数据划分。 |
| reference vector, relative contribution, feature level | 若指原型、归一化工序权重、变量特征加权均值，就直接说明它们的含义和归一化分母。 |
| compress the coefficients | 先核查输入和中间维数。允许相等时，写清两次映射的维数。 |
| novel, superior, robust, efficient | 说明实际改变、比较条件和结果。待实验时只写将如何检验。 |

## 图、公式与算法

除源码外还要检查编译成品。每幅图记录作用、首次正文引用、所在章节、首引页、落图页、分图名。顺序正确仍可能排错页。动机图贴近工程矛盾，主框图在方法总览首次解释。若分页把图与论述分开，再调整浮动体。页码按本稿版面判断，不靠填充文字凑页。

只有在轴向归一化、两个方向关系是否相同等具体问题仍难以解释时才增设子图。沿用主图颜色、白底、标题带和相近字号。物理连接与控制、采集连线要分清。示意机位须和实测位置区分。成对定位图逐帧核对时间、标注、坐标和显示比例。把采样细节放到图注。

伪代码交代输入、输出、循环单位和决定性计算。常规预处理用短语，必要时每步给一个关键表达式，长公式引用编号。复核训练和推断分支、维数、单样本和无效观测。图中每条箭头须和公式一致。通用方法段不穿插案例名称、随机种子和实验设置。

