# Multimodal terminology · 多模态中英术语

[Task map and writing examples · 任务分层与写作](multimodal-learning.md)

Select the term that describes the available evidence. Each reading link gives a related use or a contrasting case. The Chinese notes are working guidance for authors.

先找丢失的对象与时间单位，再选英文。表中链接供核对相关任务或对照情形，中文为写作建议。读者可在页面内查找词组或按主题阅读。

## 01 多模态基础 · Multimodal learning

| English | 中文建议 | 使用前核对 | 延伸阅读 |
|---|---|---|---|
| multimodal learning | 多模态学习 | 说明每种输入的物理或语义来源。 | [原文](https://doi.org/10.1109/TCSVT.2024.3491865) |
| multimodal data | 多模态数据 | 明确一个样本包含哪些模态以及如何配对。 | [原文](https://proceedings.mlr.press/v250/mordacq24a.html) |
| modality | 模态 | 按测量或表征方式定义，列出各模态承载的信息。 | [原文](https://doi.org/10.1109/TCSVT.2024.3491865) |
| sensor channel | 传感器通道 | 同一类测量的一个分量。撤去一相电流可能仍有电流。 | [原文](https://doi.org/10.1109/TNNLS.2022.3162949) |
| data source | 数据来源 | 可指设备、站点或数据域，先定义来源单位。 | [原文](https://doi.org/10.1109/TNNLS.2022.3162949) |
| multiple views | 多视图 | 多个观察角度或同一信号的变换视图未必独立。 | [原文](https://doi.org/10.1109/TMM.2026.3651119) |
| derived representation | 派生表示 | 由原输入计算。撤去该输入时检查派生缓存。 | [原文](https://doi.org/10.1109/TGRS.2026.3697497) |
| paired observations | 配对观测 | 记录样本、事件或时间配对规则和容差。 | [原文](https://doi.org/10.1109/TASE.2026.3658782) |
| unpaired data | 未配对数据 | 各路有样本，但缺少可确认的跨路对应。 | [原文](https://doi.org/10.1145/3770855.3817772) |
| partially paired data | 部分配对数据 | 分母用训练单元，并注明其余样本如何使用。 | [原文](https://doi.org/10.1145/3770855.3817772) |
| modality-specific features | 模态特有特征 | 指出保留的单路属性以及下游用途。 | [原文](https://doi.org/10.1109/TMM.2023.3338769) |
| shared representation | 共享表示 | 交代表示被哪些输入或任务共用。 | [原文](https://doi.org/10.1145/3770855.3817772) |
| cross-modal alignment | 跨模态对齐 | 标明对齐时间、空间、语义还是潜在表示。 | [原文](https://doi.org/10.1109/TMM.2023.3338769) |
| cross-modal interaction | 跨模态交互 | 说明信息从哪一路流入哪一路。 | [原文](https://doi.org/10.1109/TCSVT.2024.3491865) |
| multimodal fusion | 多模态融合 | 说明融合点、可见组合及单路基线。 | [原文](https://doi.org/10.1109/TASE.2026.3658782) |
| feature-level fusion | 特征级融合 | 输入分支生成特征后，在预测之前组合。 | [原文](https://doi.org/10.1109/TCSVT.2024.3491865) |
| decision-level fusion | 决策级融合 | 组合各路预测或证据，须说明缺少一个分数时的处理。 | [原文](https://doi.org/10.1109/JIOT.2026.3668199) |
| unimodal baseline | 单模态基线 | 区分独立训练网络和联合网络中的单路头。 | [原文](https://doi.org/10.1109/TASE.2026.3658782) |

## 02 弱监督与标签 · Weak supervision

| English | 中文建议 | 使用前核对 | 延伸阅读 |
|---|---|---|---|
| weakly supervised multimodal learning | 弱监督多模态学习 | 先定义评价目标，再指明标注的哪一部分不足。 | [原文](https://ojs.aaai.org/index.php/AAAI/article/download/38374/42336#page=3) |
| incomplete supervision | 不完整监督 | 一部分要求的样本或标签项未获标注。 | [原文](https://doi.org/10.1093/nsr/nwx106) |
| inexact supervision | 不精确监督 | 训练标注的粒度比预测目标粗。 | [原文](https://doi.org/10.1093/nsr/nwx106) |
| inaccurate supervision | 不准确监督 | 已有标签可能与真实目标不符。 | [原文](https://doi.org/10.1093/nsr/nwx106) |
| coarse-grained labels | 粗粒度标签 | 例为整段标签监督片段起止。若只做整段分类则另判。 | [原文](https://ojs.aaai.org/index.php/AAAI/article/download/38374/42336#page=3) |
| sparse annotations | 稀疏标注 | 明确按时间点、像素、样本还是事件计算覆盖率。 | [原文](https://openaccess.thecvf.com/content/ICCV2021/papers/Pan_Scribble-Supervised_Semantic_Segmentation_by_Uncertainty_Reduction_on_Neural_Representation_and_ICCV_2021_paper.pdf#page=1) |
| missing labels | 标签缺失 | 目标未标注。不能把未标位置默认当负例。 | [原文](https://doi.org/10.1109/TCSVT.2025.3538909) |
| noisy labels | 噪声标签 | 核验标注误差。输入信号噪声应另列。 | [原文](https://doi.org/10.1109/TCSVT.2025.3538909) |
| partial-label learning | 偏标记学习 | 候选标签集合中包含真实类别，须定义候选集合来源。 | [原文](https://proceedings.mlr.press/v157/liu21f/liu21f.pdf#page=2) |
| multi-label classification | 多标签分类 | 多个标签可同时为真，需说明未知标签项如何处理。 | [原文](https://doi.org/10.1109/TCSVT.2025.3538909) |
| semi-supervised learning | 半监督学习 | 训练时同时利用有标和无标样本，列出两者数量。 | [原文](https://openaccess.thecvf.com/content/CVPR2026/papers/Li_Towards_Multimodal_Domain_Generalization_with_Few_Labels_CVPR_2026_paper.pdf#page=3) |
| self-supervised learning | 自监督学习 | 交代监督目标由哪些输入形成，区分预训练与下游标注。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2021/hash/cfe8504bda37b575c70ee1a8276f3486-Abstract.html) |
| pixel-level annotations | 像素级标注 | 区分已确认的全背景掩码和没有标注。 | [原文](https://doi.org/10.1109/TCSVT.2024.3491865) |
| video-level labels | 视频级标签 | 说明能否定位到具体帧或片段。 | [原文](https://ojs.aaai.org/index.php/AAAI/article/download/38374/42336#page=3) |
| annotation coverage | 标注覆盖率 | 按有效监督单元计数，每个任务单独报告。 | [原文](https://openaccess.thecvf.com/content/ICCV2021/papers/Pan_Scribble-Supervised_Semantic_Segmentation_by_Uncertainty_Reduction_on_Neural_Representation_and_ICCV_2021_paper.pdf#page=1) |

## 03 小样本与资源 · Few-shot and limited-data settings

| English | 中文建议 | 使用前核对 | 延伸阅读 |
|---|---|---|---|
| few-shot multimodal learning | 多模态小样本学习 | 说明多模态在哪一阶段出现，以及样本预算的单位。 | [原文](https://doi.org/10.24963/ijcai.2025/693) |
| N-way K-shot classification | N 类每类 K 例分类 | 每个任务有 N 类，每类提供 K 个支持例。 | [原文](https://doi.org/10.24963/ijcai.2025/693) |
| support set | 支持集 | 列明每类示例、各例可用模态及标签。 | [原文](https://doi.org/10.24963/ijcai.2025/693) |
| query set | 查询集 | 通过独立样本评价，不与支持集共享原事件的重叠窗。 | [原文](https://doi.org/10.24963/ijcai.2025/693) |
| base classes | 基础类别 | 用于前期训练的类别，声明与新类的关系。 | [原文](https://doi.org/10.24963/ijcai.2025/693) |
| novel classes | 新类别 | 在规定的训练阶段未见过，明确是否使用外部预训练。 | [原文](https://doi.org/10.24963/ijcai.2025/693) |
| few-shot anomaly detection | 小样本异常检测 | 可由少量正常参照定义。单列是否提供异常样本。 | [原文](https://ojs.aaai.org/index.php/AAAI/article/download/37636/41598#page=5) |
| normal reference samples | 正常参考样本 | 按独立对象或事件计，不按数据增强后的份数计。 | [原文](https://ojs.aaai.org/index.php/AAAI/article/download/37636/41598#page=5) |
| limited labeled data | 有限标注数据 | 先写明独立标注数量，不自动归入新类小样本任务。 | [原文](https://openaccess.thecvf.com/content/CVPR2026/papers/Li_Towards_Multimodal_Domain_Generalization_with_Few_Labels_CVPR_2026_paper.pdf#page=3) |
| low-resource setting | 低资源条件 | 说明受限的是标注、目标域数据、设备还是算力。 | [原文](https://doi.org/10.18653/v1/2021.naacl-main.201) |
| zero-shot transfer | 零样本迁移 | 说明哪个目标没有监督样本，以及是否使用目标标签调参。 | [原文](https://openaccess.thecvf.com/content_cvpr_2017/papers/Ye_Zero-Shot_Classification_With_CVPR_2017_paper.pdf#page=2) |
| cross-modal transfer | 跨模态迁移 | 训练可借用其他模态，部署输入应另列。 | [原文](https://doi.org/10.1109/TMECH.2025.3649879) |

## 04 数据缺失 · Missing data

| English | 中文建议 | 使用前核对 | 延伸阅读 |
|---|---|---|---|
| missing data | 缺失数据 | 泛指数据不全，进一步给出缺失对象与单位。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2018/hash/734e6bfcd358e25ac1db0a4241b95651-Abstract.html) |
| missing value | 缺失值 | 已定义的某变量在预期位置缺少取值。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2018/hash/734e6bfcd358e25ac1db0a4241b95651-Abstract.html) |
| missing observation | 缺失观测 | 区分未安排测量和按计划应有而缺失的测量。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2018/hash/734e6bfcd358e25ac1db0a4241b95651-Abstract.html) |
| missingness pattern | 缺失模式 | 描述在哪些变量、时段、样本上缺失。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2021/hash/cfe8504bda37b575c70ee1a8276f3486-Abstract.html) |
| missingness mechanism | 缺失机制 | 说明缺失概率依赖哪些信息，区分假设与现场记录。 | [原文](https://doi.org/10.1093/biomet/63.3.581) |
| missing completely at random (MCAR) | 完全随机缺失 | 缺失机制不依赖已观测或未观测的数据值。 | [原文](https://doi.org/10.1093/biomet/63.3.581) |
| missing at random (MAR) | 随机缺失 | 给定已观测信息后，缺失概率不再依赖缺失值。 | [原文](https://doi.org/10.1093/biomet/63.3.581) |
| missing not at random (MNAR) | 非随机缺失 | 条件于已观测信息后仍依赖未观测值。缺口外形不足为证。 | [原文](https://doi.org/10.1093/biomet/63.3.581) |
| observation mask | 观测掩码 | 标明 1 表示可见还是缺失，区分原生掩码与人工掩码。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2018/hash/734e6bfcd358e25ac1db0a4241b95651-Abstract.html) |
| missing rate | 缺失率 | 给定计数单位、时间范围和分母。 | [原文](https://doi.org/10.1109/TAFFC.2025.3632063) |
| naturally missing data | 自然缺测数据 | 记录原数据的缺失状况，不凭空档归因。 | [原文](https://proceedings.mlr.press/v250/mordacq24a.html) |
| simulated missingness | 模拟缺失 | 保存原本可见的位置、重复种子和保底规则。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2021/hash/cfe8504bda37b575c70ee1a8276f3486-Abstract.html) |
| data imputation | 数据插补 | 以数值恢复为目标，注明是否使用未来信息。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2018/hash/734e6bfcd358e25ac1db0a4241b95651-Abstract.html) |
| conditional imputation | 条件插补 | 说明哪些可见观测是条件，哪些位置用于评分。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2021/hash/cfe8504bda37b575c70ee1a8276f3486-Abstract.html) |

## 05 模态缺失 · Missing modalities

| English | 中文建议 | 使用前核对 | 延伸阅读 |
|---|---|---|---|
| missing modalities | 模态缺失 | 给出样本或时间窗，列出不可用的整路输入。 | [原文](https://proceedings.mlr.press/v250/mordacq24a.html) |
| incomplete multimodal data | 不完整多模态数据 | 指明样本间组合变化还是单路内部缺失。 | [原文](https://proceedings.mlr.press/v250/mordacq24a.html) |
| available modalities | 可用模态 | 在决策截止时刻实际可读取的输入集合。 | [原文](https://doi.org/10.1109/TMM.2026.3651119) |
| missing-modality inference | 缺模态推断 | 报告测试时不同可用组合的性能。 | [原文](https://doi.org/10.1109/TMM.2026.3651119) |
| training with missing modalities | 缺模态训练 | 说明有无完整训练对和各类配置占比。 | [原文](https://doi.org/10.1145/3770855.3817772) |
| modality dropout | 模态随机丢弃 | 说明训练正则、测试模拟或实际中断，明确丢弃粒度。 | [原文](https://openaccess.thecvf.com/content/ICCV2025/papers/Tan_What_You_Have_is_What_You_Track_Adaptive_and_Robust_ICCV_2025_paper.pdf#page=6) |
| single-modality inference | 单模态推断 | 固定只用一种输入，区别于动态切换。 | [原文](https://doi.org/10.1109/TAFFC.2026.3734805) |
| arbitrary modality combinations | 任意模态组合 | 给出所测组合列表，说明是否覆盖空集。 | [原文](https://doi.org/10.1109/TMM.2026.3651119) |
| missing sensors | 传感器缺失 | 数设备或测点，检查同一模态是否还有其他通道。 | [原文](https://doi.org/10.1109/JIOT.2021.3116785) |
| within-modality missingness | 模态内缺失 | 同一路部分分量、元素或时段不可用。 | [原文](https://doi.org/10.1109/TMM.2026.3714315) |
| feature masking | 特征遮蔽 | 给出编码前后位置和元素单位，不能直接折算秒数。 | [原文](https://doi.org/10.1109/TMM.2026.3714315) |
| modality reconstruction | 模态重建 | 说清重建原始信号还是中间表征。 | [原文](https://doi.org/10.1109/TAFFC.2025.3632063) |
| modality completion | 模态补全 | 说明替代信息的来源、生成对象和不确定性。 | [原文](https://doi.org/10.1109/TCSVT.2026.3665739) |
| modality imbalance | 模态不平衡 | 区分可用频率差异和模型训练时某一路占主导。 | [原文](https://openaccess.thecvf.com/content/CVPR2026/html/He_Enhance-then-Balance_Modality_Collaboration_for_Robust_Multimodal_Sentiment_Analysis_CVPR_2026_paper.html) |
| missing both modalities | 两种模态同时缺失 | 注明是否另有第三路、历史缓存或拒判策略。 | [原文](https://doi.org/10.1109/TIP.2026.3705187) |

## 06 时序多模态缺失 · Temporal availability

| English | 中文建议 | 使用前核对 | 延伸阅读 |
|---|---|---|---|
| multimodal time series | 多模态时间序列 | 分别记录传感通路和时间索引。 | [原文](https://doi.org/10.1109/TMM.2023.3338769) |
| multivariate time series | 多变量时间序列 | 多个变量无需属于不同模态。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2018/hash/734e6bfcd358e25ac1db0a4241b95651-Abstract.html) |
| multi-rate sampling | 多速率采样 | 传感器以不同采样间隔工作，先列各自原生速率。 | [原文](https://doi.org/10.1109/JSEN.2026.3744339) |
| irregular sampling | 不规则采样 | 同一序列的采样间隔变化，先区分计划与漏采。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2021/hash/cfe8504bda37b575c70ee1a8276f3486-Abstract.html) |
| asynchronous measurements | 异步测量 | 说明时间戳与采集时钟的对应关系。 | [原文](https://doi.org/10.1109/TASE.2026.3658782) |
| unaligned multimodal sequences | 未对齐多模态序列 | 语义单元或时间索引没有逐项对应。 | [原文](https://doi.org/10.1109/TMM.2023.3338769) |
| temporal alignment | 时间对齐 | 注明物理时钟、时间桶或学习得到的序列对应。 | [原文](https://doi.org/10.1109/TASE.2026.3658782) |
| sampling time | 采样时刻 | 测量形成时刻，区别于到达记录系统的时刻。 | [原文](https://doi.org/10.1109/TCSVT.2024.3491865) |
| arrival time | 到达时刻 | 记录系统实际收到输入的时刻，缺日志时不声称实测。 | [原文](https://doi.org/10.1109/TCSVT.2024.3491865) |
| time since the last observation | 距上次有效观测的时间 | 前值被重复使用时，原采集时刻保持不变。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2018/hash/734e6bfcd358e25ac1db0a4241b95651-Abstract.html) |
| stale observation | 过期观测 | 指持续沿用旧值，说明有效期标准。 | [原文](https://doi.org/10.1109/JSEN.2026.3744339) |
| missing frames | 缺帧 | 分母按预期帧或有效原始帧统计，报告分散程度。 | [原文](https://doi.org/10.1109/JSEN.2026.3744339) |
| frame loss | 帧丢失 | 说明在视频流还是信号分帧后随机删除。 | [原文](https://doi.org/10.1109/JSEN.2026.3744339) |
| intermittent data loss | 间歇性数据丢失 | 同时报告中断次数、持续时间和间隔。 | [原文](https://openaccess.thecvf.com/content/ICCV2025/papers/Tan_What_You_Have_is_What_You_Track_Adaptive_and_Robust_ICCV_2025_paper.pdf#page=6) |
| contiguous gap | 连续缺口 | 记录起点、终点、持续时长和与判定时刻的距离。 | [原文](https://doi.org/10.1007/s11263-024-02311-4) |
| block missingness | 块状缺失 | 说明各变量是否共用同一连续时间段。 | [原文](https://doi.org/10.1109/JSEN.2024.3388893) |
| pointwise missingness | 逐点缺失 | 按离散位置报告缺失，随机抽取仍可能形成相邻段。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2021/hash/cfe8504bda37b575c70ee1a8276f3486-Abstract.html) |
| alternating modality loss | 模态交替缺失 | 列出输入在一段记录内的切换次序。 | [原文](https://doi.org/10.1007/s11263-024-02311-4) |
| video stream interruption | 视频流中断 | 仅描述期间没有新帧。硬件或网络故障需另有依据。 | [原文](https://openaccess.thecvf.com/content/ICCV2025/papers/Tan_What_You_Have_is_What_You_Track_Adaptive_and_Robust_ICCV_2025_paper.pdf#page=6) |
| sensor dropout | 传感器掉线 | 明确是物理设备掉线、未收到读数，还是实验删路。 | [原文](https://doi.org/10.1109/JIOT.2026.3750301) |
| packet loss | 丢包 | 按传输包计数，不能按缺帧率推测丢包率。 | [原文](https://doi.org/10.1109/JIOT.2021.3116785) |
| last observation carried forward (LOCF) | 末次观测值延续 | 前向保持是替代值，输入可用性掩码仍须保留。 | [原文](https://doi.org/10.1109/JSEN.2026.3744339) |
| overlapping gaps | 重叠缺口 | 以共同观察时间为分母计算两路均缺的时长。 | [原文](https://doi.org/10.1109/JSEN.2024.3388893) |
| recovery time | 恢复时间 | 定义恢复起点、判定回稳规则和未恢复时的截尾。 | [原文](https://openaccess.thecvf.com/content/ICCV2025/papers/Tan_What_You_Have_is_What_You_Track_Adaptive_and_Robust_ICCV_2025_paper.pdf#page=6) |

## 07 质量与可靠性 · Degradation and reliability

| English | 中文建议 | 使用前核对 | 延伸阅读 |
|---|---|---|---|
| corrupted observations | 受损观测 | 仍有读数或画面，质量发生变化。 | [原文](https://doi.org/10.1109/JSEN.2026.3744339) |
| visual occlusion | 视觉遮挡 | 报告覆盖区域与持续时长，区分整路视频中断。 | [原文](https://doi.org/10.1109/TCSVT.2026.3662605) |
| sensor noise | 传感器噪声 | 给出噪声注入位置、幅度和通道。 | [原文](https://doi.org/10.1109/JSEN.2026.3744339) |
| reliability-aware fusion | 可靠性感知融合 | 交代质量估计的依据以及是否另有监督。 | [原文](https://doi.org/10.1109/JIOT.2026.3725660) |
| uncertainty estimation | 不确定性估计 | 说明估计对象、校准集和评价方法。 | [原文](https://doi.org/10.1109/TAFFC.2026.3734805) |
| selective prediction | 选择性预测 | 拒绝部分样本时同时报告风险和覆盖率。 | [原文](https://openreview.net/forum?id=wNtoGVhSSn) |

## 08 方法与工程评价 · Methods and evaluation

| English | 中文建议 | 使用前核对 | 延伸阅读 |
|---|---|---|---|
| contrastive learning | 对比学习 | 定义正负对与划分边界，防止相邻窗泄漏。 | [原文](https://doi.org/10.1609/aaai.v40i24.39093) |
| knowledge distillation | 知识蒸馏 | 说明教师、学生在训练和部署能读取的模态。 | [原文](https://doi.org/10.1109/TAFFC.2026.3734805) |
| conditional diffusion | 条件扩散 | 指明条件来自已观测量、类别语义还是历史上下文。 | [原文](https://proceedings.neurips.cc/paper_files/paper/2021/hash/cfe8504bda37b575c70ee1a8276f3486-Abstract.html) |
| large language model (LLM) | 大语言模型 | 区分提示、生成说明和外部独立记录。 | [原文](https://doi.org/10.1109/TCSVT.2026.3665739) |
| vision-language model (VLM) | 视觉语言模型 | 注明输入图像、文本来源及冻结或更新范围。 | [原文](https://doi.org/10.1109/TMM.2026.3701558) |
| prompt learning | 提示学习 | 说明可训练提示与固定文本类别模板的差异。 | [原文](https://doi.org/10.1109/TMM.2026.3651119) |
| multitask learning | 多任务学习 | 分别定义输出、有效样本、共享参数与损失。 | [原文](https://doi.org/10.1109/TCSVT.2024.3491865) |
| abnormal condition diagnosis | 异常工况诊断 | 明确诊断目标是当前状态、故障类别还是未来风险。 | [原文](https://doi.org/10.1109/TCSVT.2024.3491865) |
| anomaly detection | 异常检测 | 交代正常参考、阈值与异常样本的评价来源。 | [原文](https://doi.org/10.1109/TNNLS.2022.3162949) |
| fault classification | 故障分类 | 明确类集和是否还需先检测异常。 | [原文](https://doi.org/10.1109/JIOT.2021.3116785) |
| abnormal region localization | 异常区域定位 | 以具有有效空间标注的目标作为评价单位。 | [原文](https://doi.org/10.1109/TCSVT.2024.3491865) |
| intersection over union (IoU) | 交并比 | 写清前景和背景的处理、汇总方式及空掩码约定。 | [原文](https://doi.org/10.1109/TCSVT.2024.3491865) |
| inference latency | 推断延迟 | 同机、同批量和精度下报告端到端时间。 | [原文](https://doi.org/10.1109/TMM.2026.3651119) |
