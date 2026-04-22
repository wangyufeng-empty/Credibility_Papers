# 中文相关工作（related work）草稿

**说明**：当前综述仅覆盖你本轮提供的论文材料，用于收敛研究问题与设计实验基线；它不代表该方向的完整文献全景。

## 4 相关工作（related work）

### 4.1 医疗问答中的不确定性估计

医疗问答中的不确定性估计，首先取决于**估计对象**本身是否被区分清楚。现有工作大致覆盖四类对象。第一类是**答案层不确定性**，即模型当前答案是否可能出错，这类工作通常围绕 口头化置信度（verbalized confidence）、词元级概率（token-level probability）、单次前向分数（single-pass score） 与 基于采样的一致性（sampling-based consistency） 展开。第二类是**输入层不确定性**，代表性问题是用户提问本身存在歧义、信息不足或条件缺失，此时风险来自输入而非单纯来自模型。第三类是**检索层不确定性**，即检索证据是否相关、充分、稳定，尤其在多轮 检索增强生成（RAG） / RAR 中，检索误差会沿推理链累积。第四类是**解释层不确定性**，即系统给出的 推理依据（rationale）、自然语言 解释（explanation） 或证据链本身是否可靠。

从现有论文看，最常见的 代理指标（proxy） 仍然集中在答案层。其一是**token-level 或 标签级概率（label-level probability）**，例如显式概率与隐式 词元概率（token probability） 的比较研究表明，直接让模型口头报出概率往往不够可信，隐式概率通常更稳定。其二是**基于采样的一致性（sampling-based consistency）**，包括 语义熵（semantic entropy）、多次生成一致性（multiple generations consistency） 等，这条路线通常在 区分能力（discrimination） 上较强，但推理成本较高。其三是**行为特征 代理指标（proxy）**，即从 推理轨迹（reasoning trace） 中抽取长度、自问、自证等信号，用单次生成逼近多次采样的不确定性效果。其四是**表示层探测**，例如把输入歧义对应为 偶然不确定性（aleatoric uncertainty），并直接从 隐藏状态（hidden states） 中用线性 probe 估计。

现有证据也越来越清楚地表明，**区分能力（discrimination） 与 校准（calibration） 需要明确区分**。前者回答的是“高分样本是否更可能答对”，后者回答的是“分数数值是否能对应真实正确率”。在医疗场景下，这两者并不总是同步提升。专科、题型与任务形式变化，会使同一个模型在 AUROC 上表现良好，却在 ECE 或 Brier 上失真。因此，仅报告 accuracy 或仅报告单一 confidence 代理指标（proxy），难以支撑高风险应用结论。

在当前材料覆盖范围内，证据相对更强的方法主要有两类。第一类是**基于采样的不确定性量化（sampling-based UQ）**，尤其 语义熵（semantic entropy） 一类方法，在多个 临床问答（clinical QA） 评测中通常有更稳的 区分能力（discrimination）。第二类是**任务结构感知的 不确定性代理指标（uncertainty 代理指标（proxy））**，例如输入歧义 probe、医学 atypicality 驱动的重校准信号，以及 推理轨迹行为特征（reasoning-trace behavioural features）。这类方法的共同优势，是把医疗任务结构而非纯语言模型分数纳入 uncertainty 建模。

### 4.2 医疗问答中的校准、重校准与风险控制

医疗问答中的校准研究，正在从“模型能不能报一个分数”转向“这个分数能不能参与决策”。在你提供的论文里，校准路线大致分成三支。第一支是**置信度重校准**，代表工作通过 atypical presentations 这类医学先验修正 口头化置信度（verbalized confidence），核心目标是压低过度自信。第二支是**拒答/选择性回答**，其重点不是让模型每题都答，而是在不确定时安全退出。第三支是**澄清优先**，即在输入本身有歧义时，把追问而非回答作为第一动作。

在重校准层面，当前最有代表性的经验是：**医疗先验可以作为有效重校准信号**。这说明医疗 QA 的 校准（calibration） 不能完全照搬通用 QA。问题难度、临床非典型性、专科差异和题型差异，都可能成为后处理校准的重要条件变量。现有证据支持“单一全局阈值”往往不够，而“task-aware / specialty-aware / context-aware 重校准（recalibration）”更有前景。

在拒答层面，现有研究已经形成较清晰共识：**显式 abstention 选项本身会改变模型行为**。当题目允许“不回答”或“信息不足”这类动作时，模型的不确定性表达与决策边界都会变化。进一步地，保形预测（conformal prediction） 被用于构造 集合式不确定性信号（set-based uncertainty signal）（不确定性信号），使 选择性问答（selective QA） 不再只是口头拒答，而更接近可量化的风险控制策略。不过，这条路线当前仍以 多项选择问答（MCQA） 为主，向开放式医疗问答推广时，还缺少更成熟的 覆盖率（coverage） / 风险-覆盖率（risk-coverage） 设计。

在澄清层面，越来越多工作开始强调**先澄清后回答（clarification-before-answer）**。MEDIQ 把它做成交互 基准（benchmark），Mind the Ambiguity（关注歧义） 则把它做成输入歧义检测后的动作策略。两者共同说明，真实医疗问答的风险常常发生在“问题条件未齐”的起点，而不只发生在“答案置信度偏低”的终点。这也意味着，未来系统部署不能只在输出端做拒答，还应在输入端做澄清。

若从部署视角看，这些方法并不是彼此替代关系。更合理的架构可能是三层：先做**输入歧义检测**，再做**证据/答案不确定性评估**，最后做**询问 / 回答 / 拒答（abstain）** 决策。当前文献已经分别覆盖这三层，但三层统一建模的工作仍较少。

### 4.3 医疗问答中的知识增强与检索增强

知识增强是医疗问答最活跃的路线之一，但现有工作已经不再满足于“把检索结果拼进 提示词（prompt）”。从你提供的论文看，这一方向至少出现了四个明确演化。第一是**朴素知识注入**，以显式事实检索和 提示词（prompt） 注入为主，优点是透明、易实现。第二是**检索质量控制**，例如通过 基于推理依据的查询（推理依据（rationale）-based query）、过滤器、平衡多语料检索来减少噪声证据。第三是**多源或双源检索**，将患者事实与外部概念知识分开处理。第四是**图检索增强生成（GraphRAG） / 代理式检索（agentic retrieval）**，把图结构、路径搜索、知识更新与解释输出纳入统一框架。

检索增强生成（RAG） 在医疗场景中的关键矛盾，并不只是“有没有检索”，而是**检索结果是否真正可用**。一方面，医学问题语言复杂、患者信息冗长，导致 查询构造（query formulation） 本身就是难点。另一方面，医学语料分布很不均衡，大语料会压制指南、教材、病例等小而关键的来源。RAG2、RGAR、K-COMP 等方法，本质上都在修补这一矛盾：前者强调 推理依据引导检索（推理依据（rationale）-guided retrieval） 与 snippet filtering，后者强调 事实知识（factual knowledge） 与 概念知识（conceptual knowledge） 分层，K-COMP 则强调 reader 之前的 先验知识（prior knowledge）–guided compression。

更进一步的工作开始把**知识结构化**。AMG-RAG 将知识图谱构建、外部检索、路径推理、置信度评分（confidence scoring） 与 解释（explanation） generation 联合起来，目标已经从“补知识”升级为“持续更新、可追踪、可解释地用知识”。这说明医疗 QA 的知识增强正在从单步检索，走向动态知识编排与 agentic reasoning。

一个值得特别强调的结合点，是**retrieval 与 uncertainty 的结合**。很多工作虽然不直接写 uncertainty，但实质上都在控制 检索不确定性（retrieval uncertainty）：检索片段是否相关、是否充分、是否与参数知识冲突、是否对当前病人真的适用。真正有潜力的下一步，不是再堆更多检索源，而是把 evidence quality（证据质量） 明确转成 uncertainty signal（不确定性信号），进而影响回答、追问或拒答决策。

### 4.4 医疗问答中的可解释性与证据对齐

医疗问答中的可解释性，至少包含三种形式。第一类是**推理依据（rationale） / 思维链（CoT） 型解释**，它强调模型给出推理过程。第二类是**evidence citation（证据引用） 型解释**，它要求答案中的关键陈述可回溯到外部证据。第三类是**图路径（graph path） / structured evidence chain 型解释**，它强调结构化路径而非自然语言长解释。当前材料显示，这三类解释形式在医疗 QA 中都有代表性工作，但其可靠性并不等价。

现有研究已经提示，**有解释不等于解释可靠**。一方面，思维链（CoT） 可能出现每一步看似合理、整条链却断裂的现象，这正是 DCMKC 试图解决的问题。另一方面，citation 也可能只是表面贴标，如果缺乏 证据充分性（evidence adequacy） 检查，检索噪声仍会进入生成链路。MedTrust-RAG 在这方面向前迈了一步，它把 引用感知推理（citation-aware reasoning）、验证代理（verification agent） 和 evidence-insufficient refusal 绑定起来，使解释开始承担风险控制功能，而不只是展示功能。

另一个正在浮现的主题是**解释不确定性（解释（explanation） uncertainty）**。传统 UQ 多集中在最终答案，但在高风险医疗场景下，用户往往同样会依赖解释文本做判断。因此，解释本身需要 coverage 或 reliability guarantee。已有工作开始把自然语言 解释（explanation） 视作 uncertainty set（不确定性集合） construction 的对象，这为“解释可信度”提供了一个独立于“答案可信度”的研究方向。

综合来看，证据对齐正在成为医疗 QA 可解释性的主轴。未来更有价值的解释，可能不是更长的 推理依据（rationale），而是**更短、更可核查、并带有可靠性标记的证据链**。在这一意义上，可解释性与 uncertainty、retrieval、verification 正在逐渐汇合。

## 5 当前研究的共同不足

综合这批论文，可以看到几个共同不足。第一，**评测碎片化**仍然明显。很多论文单独研究 校准（calibration）、refusal、retrieval 或 解释（explanation），但很少把这些维度放在同一系统中联合评估。第二，**开放式医疗问答的风险控制仍弱于 多项选择问答（MCQA）**。目前拒答、CP 和选择性回答的成熟实验，大多建立在离散选项空间之上。第三，**检索增强与 uncertainty 的连接还不够紧密**。大量 检索增强生成（RAG） 论文已经意识到检索噪声问题，但真正把它形式化为 uncertainty 并参与决策的工作仍少。第四，**解释可靠性明显滞后于解释生成**。大家已经会生成 推理依据（rationale）、citation、图路径（graph path），但还缺少成熟的 解释可靠性（解释（explanation） reliability） 基准（benchmark）。第五，**真实部署研究不足**。多数结论仍来自 基准（benchmark），而不是连续交互、真实用户提问、指南更新、或人机协同流程中的长期观察。

## 6 对当前医学问答课题最相关的切入点

结合你当前的医学问答方向，这批论文最相关的切入点有三条。第一条是**把 input ambiguity、答案不确定性（answer uncertainty） 与 abstention/clarification 统一起来**。这条线直接承接 MEDIQ、Mind the Ambiguity（关注歧义） 和 MedAbstain，既能快速起实验，也能自然扩展到多轮系统。第二条是**做 uncertainty-aware 医疗检索增强生成（医疗检索增强生成（medical 检索增强生成（RAG）））**。你已有循证与检索背景，可以把 RAG2、MKRAG、MedTrust-RAG 的思路融合起来，研究“证据质量如何影响回答、拒答与解释”。第三条是**做 解释可靠性（解释（explanation） reliability） / evidence alignment（证据对齐）**。这条线目前论文数量还不多，但与 EB-MQA 的证据导向非常契合，尤其适合你把 evidence citation（证据引用）、verification 与 calibrated confidence 联合起来，形成更完整的可信医疗问答框架。

从风险和收益平衡看，最适合先落地的策略，是先选一个**可运行的风险控制 基线（baseline）**，例如 MEDIQ 或 MedAbstain，再把**证据增强模块**接进去；等系统跑稳之后，再往**解释可靠性**与**多层置信控制**扩展。这样既能保证实验起步快，也能让后续创新自然衔接。