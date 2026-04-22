# 研究空白（research gap）与可行创新点

## 1. 输入覆盖范围

### 这批论文覆盖了哪些子方向
这批材料已经覆盖了以下子方向：  
- 医疗 QA 中的答案层不确定性估计  
- 置信度校准与重校准  
- 拒答 / 选择性回答  
- 先澄清后回答（clarification-before-answer） / 交互式追问  
- 医疗 检索增强生成（RAG）、双源检索、图检索增强生成（GraphRAG）、知识压缩  
- 证据验证（evidence verification） / 引用感知推理（citation-aware reasoning）  
- 解释不确定性（解释（explanation） uncertainty）

### 哪些子方向覆盖较充分
覆盖较充分的部分主要有三块：  
1. **答案层 uncertainty / 校准（calibration） 基准（benchmark）**  
2. **拒答与澄清型风险控制**  
3. **医疗知识增强与检索增强**

### 哪些子方向仍然偏少
偏少的部分主要有：  
1. **检索不确定性（retrieval uncertainty） 与 答案校准（answer calibration） 的统一建模**  
2. **开放式医疗问答中的 风险-覆盖率（risk-coverage） / 覆盖率保证（coverage guarantee）**  
3. **解释可靠性与证据对齐的联合评测**  
4. **真实部署、人机协同与长期使用场景**

## 2. 已有工作覆盖面

### 已经被充分研究的部分
- “模型会不会过度自信”这一问题，已经有多篇 基准（benchmark） 和校准分析论文。  
- “不确定时要不要拒答”也已经从初步探索发展到相对完整的 基准（benchmark） 与 CP 评测。  
- 医疗 检索增强生成（RAG） 的主干结构，如 查询改写（query reformulation）、filtering、compression、多源检索（multi-source retrieval）（多源检索），已有较丰富方案。

### 仍然薄弱的部分
- **不确定性如何真实作用于系统决策**：很多论文会测 uncertainty，但不一定把它接到 询问 / 回答 / 拒答（abstain）。  
- **证据质量如何转化为 uncertainty signal（不确定性信号）**：大量 检索增强生成（RAG） 论文意识到检索噪声，却很少真正形式化。  
- **解释文本本身的可靠性**：能生成解释的系统不少，能评估解释是否可信的很少。  
- **不同专科/题型/用户歧义程度之间的联动**：目前多是分开讨论。

## 3. 常见方法路线

### 不确定性代理指标（uncertainty 代理指标（proxy）） 路线
- 口头化置信度（verbalized confidence）
- 词元概率（token probability） / label probability
- 语义熵（semantic entropy） / multi-sample consistency
- 推理轨迹行为特征（reasoning-trace behavioural features）
- hidden-state probe for ambiguity / AU

### 重校准（recalibration） / abstention 路线
- 后验重校准（post-hoc recalibration）
- atypicality-aware 重校准（recalibration）
- explicit 拒答选项（abstention option）
- 保形预测（conformal prediction） via 集合大小（set size）
- 问题扰动（question perturbation） under 选择性问答（selective QA）

### 检索增强生成（RAG） / 知识图谱（KG） / 图检索增强生成（GraphRAG） 路线
- simple fact retrieval + 提示词（prompt） injection（提示注入）
- 推理依据引导检索（推理依据（rationale）-guided retrieval）
- dual-source factual + conceptual retrieval
- knowledge-injected compression（知识注入压缩）
- agentic graph retrieval with 置信度评分（confidence scoring）

### 解释（explanation） / 证据验证（evidence verification） 路线
- 思维链（CoT） / 推理依据（rationale） generation（推理依据生成）
- 引用感知推理（citation-aware reasoning）
- 验证代理（verification agent） + iterative retrieval
- 知识图谱（KG） 路径 / 思维链（CoT） consistency checking
- 解释不确定性（解释（explanation） uncertainty） set construction

## 4. 当前瓶颈

### 4.1 数据与 基准（benchmark）
- 目前多数风险控制 基准（benchmark） 仍偏向 多项选择问答（MCQA），开放式医疗问答的标准化 基准（benchmark） 明显不足。  
- 输入歧义 基准（benchmark）、拒答 基准（benchmark）、检索增强生成（RAG） 基准（benchmark）、解释 基准（benchmark） 彼此割裂，很少能在同一数据上联合考察。  
- 患者级 factual-aware 数据较少，EHR 相关数据准备成本高，限制了更真实场景的研究。  
- 证据级标注、解释级标注、专科级标签等高质量元信息仍然稀缺。

### 4.2 方法设计
- 很多方法只控制单一层风险，例如只做答案置信度，或只做检索增强，缺少多层协同。  
- 检索不确定性（retrieval uncertainty） 与 答案不确定性（answer uncertainty） 往往分开估计，没有形成闭环。  
- 澄清、拒答、检索、解释通常由不同模块分别处理，缺少统一策略学习。  
- 解释（explanation） generation 已经很丰富，但 解释可靠性（解释（explanation） reliability） 的方法还很少。

### 4.3 评测方式
- accuracy 仍然压倒性主导，区分能力（discrimination）、校准（calibration）、coverage、refusal safety 经常不能同时报告。  
- 很多论文在单一 基准（benchmark） 上有效，但跨专科、跨题型的稳健性证据还不强。  
- 对 证据充足性（evidence sufficiency）、citation correctness、图路径（graph path） validity 的联合指标很不成熟。  
- 真实用户输入中的歧义、错别字、条件遗漏等问题，仍未被充分纳入主流评测。

### 4.4 系统部署
- 很少有工作真正讨论临床前台使用中的 询问 / 回答 / 拒答（abstain） 工作流。  
- 多数系统没有把“转人工”或“继续检索”的动作纳入正式决策空间。  
- 多源知识更新、指南时效性和证据冲突处理，在部署层仍是难点。  
- 很多方法依赖多次采样或多模块代理，在线延迟和调用成本偏高。

## 5. 争议点

### 哪些论文结论不一致
- 关于“单次生成 代理指标（proxy） 能否逼近 基于采样的不确定性量化（sampling-based UQ）”，不同论文态度并不完全一致。细粒度 临床问答（clinical QA） 评测认为 推理轨迹行为特征（reasoning-trace behavioural features） 有希望逼近 语义熵（semantic entropy），但这并不等于它在所有专科与所有任务上都能替代多采样。  
- 关于“更大模型是否自然更会拒答”，MedAbstain 一类工作给出的结论偏谨慎，模型规模扩大并不稳定带来 safer abstention（更安全的拒答）。  
- 关于“给模型加检索是否一定更可靠”，MedTrust-RAG 明确指出错误检索会把原本正确答案带偏，这与朴素 检索增强生成（RAG） 的直觉存在张力。

### 哪些常见假设其实证据不够强
- “模型说 80% 置信就可以信 80%”这一假设证据很弱。  
- “有 解释（explanation） 就更可信”这一假设证据也不够强，尤其缺少 解释可靠性（解释（explanation） reliability） 评测。  
- “只要加 检索增强生成（RAG） 就能降低幻觉”并不稳，因为检索噪声、证据冲突和 reader mistrust 都会反噬生成。

### 哪些方法在单一 基准（benchmark） 上看起来有效，但泛化性存疑
- 只在单一 多项选择问答（MCQA） 基准（benchmark） 上验证的拒答方法，往开放式问答迁移时不确定。  
- 只在固定语料上验证的 检索增强生成（RAG） 结构优化，换知识源后是否仍有效仍需谨慎。  
- 只在总体平均上表现好的 不确定性代理指标（uncertainty 代理指标（proxy）），遇到专科/题型 shift 时可能失效。

## 6. 真正值得做的 research gap

### Gap 1：输入歧义、答案置信度与拒答/澄清尚未统一
- **gap 是什么**：现有工作通常只做其中一层，很少把 ambiguity detection、答案不确定性（answer uncertainty） 与 ask/answer/abstain 联合决策。
- **为什么可能成立**：用户问题含糊时，答案层 confidence 往往已经太晚；先澄清再回答更符合临床流程。
- **为什么现有工作没有充分覆盖**：MEDIQ 与 Mind the Ambiguity（关注歧义） 各自覆盖了交互和 AU，但还没形成统一框架。
- **更像什么**：方法 gap + 工程机会
- **当前可信度**：高
- **最小可验证实验**：在 CV-MedBench 或 MEDIQ 上，比较 “直接回答 / 仅拒答 / 先澄清再回答 / 统一策略” 四种路径。

### Gap 2：检索不确定性（retrieval uncertainty） 没有真正进入医疗 QA 的决策层
- **gap 是什么**：大多数医疗 检索增强生成（RAG） 论文会减少噪声检索，但很少把 证据充分性（evidence adequacy） 直接转成 uncertainty score（不确定性分数），再影响最终动作。
- **为什么可能成立**：检索增强生成（RAG） 场景里很多错误来自错误证据，而不是纯生成错误。
- **为什么现有工作没有充分覆盖**：RAG2、MedTrust-RAG、AMG-RAG 都在管 evidence quality（证据质量），但 答案校准（answer calibration） 仍较弱。
- **更像什么**：方法 gap
- **当前可信度**：高
- **最小可验证实验**：在 RAG2 或 MKRAG 上加入 证据充足性（evidence sufficiency） score，并比较其对回答、拒答与澄清决策的影响。

### Gap 3：专科/题型感知的不确定性估计尚未接入模型路由
- **gap 是什么**：已有工作证明 uncertainty 与 校准（calibration） 随专科、题型变化，但很少据此做 routing。
- **为什么可能成立**：不同模型在不同子任务上强项不同，统一模型不一定最优。
- **为什么现有工作没有充分覆盖**：Mind the Gap（关注差距） 偏评测，尚未发展成在线路由策略。
- **更像什么**：方法 gap + 工程机会
- **当前可信度**：中高
- **最小可验证实验**：基于专科 × 题型标签，做模型选择/集成路由，与固定单模型对比。

### Gap 4：解释文本的可靠性没有与证据对齐联合建模
- **gap 是什么**：当前 解释（explanation） UQ 与 证据验证（evidence verification） 基本是两条线。
- **为什么可能成立**：医疗场景里用户依赖的不只是答案，也依赖“为什么”。
- **为什么现有工作没有充分覆盖**：解释不确定性论文偏理论，证据验证论文偏系统，两者尚未融合。
- **更像什么**：方法 gap
- **当前可信度**：中
- **最小可验证实验**：在 MedTrust-RAG 的 citation 输出上，为 解释（explanation） 额外构建 reliability score，比较 citation-only 与 citation+解释（explanation）-UQ。

### Gap 5：开放式医疗问答中的 覆盖率保证（coverage guarantee） 仍很薄弱
- **gap 是什么**：CP 在医疗 多项选择问答（MCQA） 上已有进展，但面向开放式生成的 coverage 设计仍不成熟。
- **为什么可能成立**：开放式问答才更接近真实临床咨询。
- **为什么现有工作没有充分覆盖**：离散选项空间更易构造 uncertainty set（不确定性集合），开放式输出更难。
- **更像什么**：评测缺口 + 方法 gap
- **当前可信度**：中
- **最小可验证实验**：从 PubMedQA / MedExQA 开始，先把答案映射到标准化结论标签，再比较 set-based 与 generation-based 方案。

### Gap 6：患者事实与外部证据的双重不足尚未区分
- **gap 是什么**：系统往往只知道“现在答不稳”，但不知道是因为病人事实不够，还是外部证据不够。
- **为什么可能成立**：这两种不足对应的动作不同，前者该追问，后者该继续检索或拒答。
- **为什么现有工作没有充分覆盖**：RGAR 强调 factual vs 概念知识（conceptual knowledge），但还未把二者不足显式映射到动作策略。
- **更像什么**：方法 gap
- **当前可信度**：中高
- **最小可验证实验**：在 双源检索（dual-source retrieval） 设置下，构造 factual-missing / evidence-missing 两种条件，学习不同动作策略。

### Gap 7：医疗 QA 的真实部署研究仍缺“人机协同闭环”
- **gap 是什么**：目前大多 基准（benchmark） 只测模型，不测医生/用户如何与系统共同完成决策。
- **为什么可能成立**：高风险应用最终不是纯自动化，而是协作式。
- **为什么现有工作没有充分覆盖**：长期交互成本高，难做标准化数据。
- **更像什么**：工程机会 + 评测缺口
- **当前可信度**：中
- **最小可验证实验**：做小规模用户研究，比较“直接答”“先澄清”“拒答并给证据缺口提示”对用户判断的影响。

## 7. 面向当前阶段的可行创新点

### 低风险：3 个月内可做完，适合快速起实验

#### 创新点 1：两阶段风险控制的医疗 QA
- **核心想法**：先做输入歧义检测，再做答案层 uncertainty / refusal 决策。
- **对应 基线（baseline）**：Mind the Ambiguity（关注歧义） + MedAbstain
- **需要改哪些模块**：增加一个 ambiguity gate；在后端接现有 abstention policy
- **需要新增什么数据或标注**：无需新增大规模标注，可直接用 CV-MedBench 与 MedAbstain 子集
- **关键对比实验**：直接回答 vs 仅拒答 vs 仅澄清 vs 两阶段统一
- **失败风险**：两个模块误差叠加，收益可能不显著
- **是否适合先做小规模验证**：适合

#### 创新点 2：基于 推理轨迹行为特征（reasoning-trace behavioural features） 的廉价医疗 UQ
- **核心想法**：用单次推理的行为特征替代多次 sampling
- **对应 基线（baseline）**：Mind the Gap（关注差距） / Different Questions, Different Models（不同问题，不同模型）
- **需要改哪些模块**：提取 推理轨迹（reasoning trace） 中长度、自检、自问等特征，训练轻量回归或排序器
- **需要新增什么数据或标注**：无需额外标注，只需模型输出日志
- **关键对比实验**：single-pass 代理指标（proxy） vs 语义熵（semantic entropy） vs 口头化置信度（verbalized confidence）
- **失败风险**：跨模型泛化不强
- **是否适合先做小规模验证**：适合

#### 创新点 3：证据充足性（evidence sufficiency） gate 接到朴素医疗 检索增强生成（RAG）
- **核心想法**：先判断检索证据是否足以支持当前回答，再决定是否回答
- **对应 基线（baseline）**：MKRAG 或 RAG2
- **需要改哪些模块**：在 retriever 与 generator 之间加一个 sufficiency scorer
- **需要新增什么数据或标注**：可先用弱标注，如“加入证据后 perplexity/accuracy 是否改善”
- **关键对比实验**：naive 检索增强生成（RAG） vs gated 检索增强生成（RAG） vs gated 检索增强生成（RAG） + refusal
- **失败风险**：弱标注噪声大
- **是否适合先做小规模验证**：适合

### 中风险：有论文价值，工程量可控

#### 创新点 4：专科/题型感知的 uncertainty-aware model routing
- **核心想法**：基于题目所属专科、题型与 不确定性代理指标（uncertainty 代理指标（proxy）），动态选择更合适的模型或回答策略
- **对应 基线（baseline）**：Mind the Gap（关注差距）
- **需要改哪些模块**：题型识别、专科识别、router、候选模型池
- **需要新增什么数据或标注**：可先复用现有 问题类型（question type） / specialty 标注
- **关键对比实验**：单模型 vs oracle routing vs uncertainty-aware routing
- **失败风险**：路由收益被路由误差抵消
- **是否适合先做小规模验证**：适合

#### 创新点 5：factual-missing 与 evidence-missing 的动作分流
- **核心想法**：将“缺病人事实”和“缺外部证据”拆开建模，前者触发追问，后者触发检索或拒答
- **对应 基线（baseline）**：MEDIQ + RGAR
- **需要改哪些模块**：双通道状态判断器、动作策略器
- **需要新增什么数据或标注**：需要少量动作标签或规则弱标注
- **关键对比实验**：统一 ask policy vs 分流 ask/retrieve/refuse policy
- **失败风险**：状态标签难定义
- **是否适合先做小规模验证**：适合

#### 创新点 6：citation-aware 解释可靠性（解释（explanation） reliability）
- **核心想法**：对带 citation 的 解释（explanation） 再做 解释不确定性（解释（explanation） uncertainty）
- **对应 基线（baseline）**：MedTrust-RAG + 解释（explanation） UQ paper
- **需要改哪些模块**：解释（explanation） token scoring、citation consistency 检查
- **需要新增什么数据或标注**：可先做自动弱监督，再少量人工核查
- **关键对比实验**：citation-only vs citation+reliability score
- **失败风险**：指标设计较难
- **是否适合先做小规模验证**：适合

### 高风险：潜在价值高，但依赖较多

#### 创新点 7：统一 ask / retrieve / answer / abstain 的医疗多动作代理
- **核心想法**：把澄清、检索、回答、拒答看成统一动作空间，由 uncertainty 与 evidence state 共同驱动
- **对应 基线（baseline）**：MEDIQ + RAG2/MedTrust-RAG
- **需要改哪些模块**：状态表示、动作策略网络或规则代理、交互环境
- **需要新增什么数据或标注**：需要构造多动作决策日志，可能要半自动标注
- **关键对比实验**：单动作系统 vs 双动作系统 vs 四动作统一系统
- **失败风险**：系统复杂，调试周期长
- **是否适合先做小规模验证**：适合先做子集原型

#### 创新点 8：证据级—路径级—答案级三级置信控制
- **核心想法**：分别对 evidence、reasoning path、final answer 赋予 uncertainty，再联合决策
- **对应 基线（baseline）**：AMG-RAG / DCMKC / MedTrust-RAG / Atypical
- **需要改哪些模块**：evidence scorer、path consistency module、answer calibrator
- **需要新增什么数据或标注**：最好有 证据充分性（evidence adequacy） 或 path validity 的小规模人工标注
- **关键对比实验**：仅答案层 校准（calibration） vs 两级控制 vs 三级控制
- **失败风险**：标注与系统复杂度都高
- **是否适合先做小规模验证**：可以，但建议先在单一 基准（benchmark） 上做缩减版

## 最后建议

若以你当前阶段为准，最稳妥的路线是：  
先用 **MEDIQ / MedAbstain / Atypical** 之一快速搭好第一层风险控制基线；  
再把 **Mind the Ambiguity（关注歧义）** 的输入歧义检测接上；  
最后再把 **RAG2 / MedTrust-RAG** 的证据层接入，逐步过渡到“澄清—检索—作答/拒答—解释”的完整可信医疗 QA 系统。

这条路线的优点是：每一步都能独立成实验，每一步又都能自然拼成更完整的论文故事。