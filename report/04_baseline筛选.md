# Top 5 候选基线（baseline）排名（已联网核实代码情况）

说明：这里的目标不是选“性能最强”的论文，而是选“最适合快速起跑并继续改进”的论文。排序综合考虑了官方代码、可访问性、README/环境说明、数据准备难度、最小实验路径、与你的研究目标匹配度，以及后续扩展空间。

## 总体结论

### 首选基线（baseline）
**MEDIQ**

### 备选基线（baseline）
**MedAbstain**  
**Enhancing Healthcare LLM Trust with Atypical Presentations Recalibration（非典型临床表现重校准）**

### 不建议作为第一基线的论文
**AMG-RAG、RGAR、Mind the Gap（关注差距）、MedTrust-RAG、R2C、Quantifying Uncertainty in Natural Language Explanations**  
原因主要有三类：  
1）工程链条太长，依赖多源检索、图数据库、外部接口（API） 或多智能体流程。  
2）代码虽有或思路很强，但 说明文档（README） / 资产准备 / 数据闭环不够轻。  
3）任务离“先快速跑通一个医疗 QA 主系统”还有距离，更适合作为后续创新参考。

---

## Rank 1. MEDIQ

**论文标题**：MEDIQ: Question-Asking LLMs and a 基准（benchmark） for Reliable Interactive Clinical Reasoning  
**官方代码链接**：https://github.com/stellalisy/mediQ  
**是否官方**：是  
**最近维护情况**：仓库当前可访问，公开页面显示 13 次提交，说明文档（README）、环境文件、数据入口都在。  
**主要依赖**：Python + conda 环境；如使用 OpenAI 路径，还需要 API 密钥（API key）。  
**数据准备难度**：低到中。官方提供 基准（benchmark） 代码与公开数据入口。  
**训练/推理成本**：中。最小测试运行成本低，完整多轮交互评测成本中等。  
**最小复现实验路径**：  
1. clone 仓库并按 environment.yml 建环境；  
2. 使用 说明文档（README） 给出的固定 Expert + RandomPatient 小规模测试命令先跑通；  
3. 在该骨架上替换 Expert 策略，加入你自己的 confidence / ask / answer policy；  
4. 再扩展到真实 patient variant 和完整 基准（benchmark）。  
**适合做 基线（baseline） 的理由**：  
- 代码与数据闭环清晰，最小运行路径明确。  
- 任务定义非常接近真实医疗问答里的“信息不足先澄清”。  
- 后续可以自然扩展到拒答、检索增强、证据验证、多智能体协作。  
**不适合的地方**：  
- 完整实验是交互式的，比静态 多项选择问答（MCQA） 更复杂。  
- 若想与传统静态 基准（benchmark） 做严格对齐，需要额外设计比较协议。

---

## Rank 2. MedAbstain

**论文标题**：Knowing When to Abstain（知道何时拒答）: Medical LLMs Under Clinical Uncertainty  
**官方代码链接**：https://github.com/sravanthi6m/MedAbstain  
**是否官方**：是  
**最近维护情况**：仓库当前可访问，公开页面显示 56 次提交；目录中含 data、scripts、requirements、run_experiment。  
**主要依赖**：Python 3.12；Hugging Face 模型或 OpenAI 接口（API）；CP 评测脚本。  
**数据准备难度**：中。官方 基准（benchmark） 已集成，但完整跑法分 open-source / closed-source 两条路径。  
**训练/推理成本**：中。开源模型子集可以先跑；全部题目变体和多模型覆盖会明显增大成本。  
**最小复现实验路径**：  
1. 先只走 open-source workflow；  
2. 准备一个本地开源模型与一个题目变体子集；  
3. 跑 uncertainty 计算与 CP 评测；  
4. 在此基础上再扩展到 拒答选项（abstention option）、扰动题和更多模型。  
**适合做 基线（baseline） 的理由**：  
- 拒答 / 选择性问答（selective QA） 的任务边界清楚。  
- 代码比很多新论文成熟，适合作为“风险控制层”基线。  
- 后续很容易接入检索质量、专科信息和澄清策略。  
**不适合的地方**：  
- 主要是 多项选择问答（MCQA），不是开放式生成。  
- 与 evidence-based retrieval 的结合还需要你自己补。

---

## Rank 3. Enhancing Healthcare LLM Trust with Atypical Presentations Recalibration（非典型临床表现重校准）

**论文标题**：Enhancing Healthcare LLM Trust with Atypical Presentations Recalibration（非典型临床表现重校准）  
**官方代码链接**：https://github.com/jeremy-qin/medical_confidence_elicitation  
**是否官方**：是  
**最近维护情况**：仓库当前可访问，公开页面显示 29 次提交；包含 main.py、requirements、提示词（prompt） templates。  
**主要依赖**：Python；模型调用与 提示词（prompt）-based 置信度诱导（confidence elicitation）。  
**数据准备难度**：低。MedQA、MedMCQA、PubMedQA 都较常见。  
**训练/推理成本**：低到中。核心是 置信度诱导（confidence elicitation） 与重校准，而不是大规模训练。  
**最小复现实验路径**：  
1. 跑一个模型在单一医疗 基准（benchmark） 上的 口头化置信度（verbalized confidence）；  
2. 加入 atypicality-driven 重校准（recalibration）；  
3. 复现 校准误差（calibration error） 改善；  
4. 再扩展到更多模型与更多细粒度切片。  
**适合做 基线（baseline） 的理由**：  
- 非常适合你现在的“不确定性估计 / 校准”主线。  
- 数据简单、系统链条短，容易快速出结果。  
- 后续可以继续接拒答、澄清或检索证据层。  
**不适合的地方**：  
- 仓库更偏研究代码，说明文档不算特别丰满。  
- 方法面向 校准（calibration），任务外延不如 MEDIQ / MedAbstain 宽。

---

## Rank 4. Mind the Ambiguity（关注歧义）

**论文标题**：Mind the Ambiguity（关注歧义）: 偶然不确定性（aleatoric uncertainty） Quantification in LLMs for Safe Medical Question Answering（医疗问答）  
**官方代码链接**：https://github.com/yaokunliu/AU-Med  
**是否官方**：是  
**最近维护情况**：GitHub 仓库可访问，Zenodo 提供了对应软件包，Hugging Face 提供了 CV-MedBench 数据集。  
**主要依赖**：Python 3.11；LM-Polygraph；隐藏状态（hidden states）；预训练 AU-Probe 权重。  
**数据准备难度**：中。数据公开，但需要按 说明文档（README） 放置 probe 权重和配置。  
**训练/推理成本**：中。单次前向估计 AU 的思路很好，但 隐藏状态（hidden state） 管线需要搭起来。  
**最小复现实验路径**：  
1. 下载 CV-MedBench；  
2. 按 说明文档（README） 准备 probe 权重与目录；  
3. 先在单个开源模型上复现 clear / ambiguous 差异；  
4. 再加入 先澄清后回答（clarify-before-answer） 策略。  
**适合做 基线（baseline） 的理由**：  
- 主题与你的“用户输入不确定性 / 澄清前置”高度匹配。  
- 数据公开，后续可与 MEDIQ 路线结合。  
- 创新空间大，尤其适合做“两阶段风险控制”。  
**不适合的地方**：  
- 相比 MEDIQ / Atypical，隐藏状态（hidden state） 与 probe 资产准备更麻烦。  
- 更像输入端风险层，而不是完整 QA 系统主干。

---

## Rank 5. RAG2

**论文标题**：推理依据引导检索（推理依据（rationale）-guided retrieval） Augmented Generation for Medical Question Answering（推理引导的医疗问答检索增强生成）  
**官方代码链接**：https://github.com/dmis-lab/RAG2  
**是否官方**：是  
**最近维护情况**：仓库可访问，公开页面显示 35 stars、2 forks；说明文档（README） 明确说明各组件详细说明会后续补充。  
**主要依赖**：retriever、filtering model、reranker、LLM inference。  
**数据准备难度**：中到高。需要多语料检索环境。  
**训练/推理成本**：中到高。比简单 检索增强生成（RAG） 更重。  
**最小复现实验路径**：  
1. 先只复现 推理依据（rationale） query + retrieval 的一条简化链路；  
2. 再加 平衡检索（balanced retrieval）；  
3. 最后加入 filtering model；  
4. 在单一 基准（benchmark） 上与朴素 检索增强生成（RAG） 对比。  
**适合做 基线（baseline） 的理由**：  
- 若你准备把证据检索作为主线，它是很有代表性的强基线。  
- 方法拆分清楚，便于按模块做 ablation。  
- 后续能自然接 uncertainty-aware retrieval、verification、citation。  
**不适合的地方**：  
- 说明文档（README） 还没有把所有组件写到足够细。  
- 对“快速起跑”来说，复杂度已经开始明显上升。

---

## 为什么首选 MEDIQ

从“起步快”和“扩展空间大”这两个标准一起看，MEDIQ 最均衡。  
它的优势不只在有代码和数据，更在于任务本身非常贴近你后续真正想做的问题：用户信息不完整时，系统到底该答、该问，还是该停。  
你可以先不碰复杂检索，只用它把“澄清—回答—拒答”的动作层跑起来；之后再逐步接入 校准（calibration）、retrieval、证据验证（evidence verification）。  
这会比一开始就冲向重型 图检索增强生成（GraphRAG） 或 验证代理（verification agent） 更稳。

## 为什么 MedAbstain 和 Atypical 更适合作为备选

如果你希望先做**风险控制评测**，MedAbstain 是最合适的备选。  
如果你希望先做**校准与 confidence 基线（baseline）**，Atypical Presentations Recalibration（非典型临床表现重校准） 是最省力的备选。  
这两篇都比 AMG-RAG、RGAR 之类更容易形成短周期实验闭环。

## 不建议作为第一基线的几篇

### AMG-RAG
方法很强，但需要 知识图谱（KG）、外部检索、接口（API）、多模块联动，第一步就上这条线，工程负担太大。

### RGAR
患者事实与概念知识双源检索的思想很好，但 EHR/factual-aware 设定会显著提高复现门槛。

### Mind the Gap（关注差距）
更适合作为评测框架和分析参考，仓库当前仍是 WIP，不太像“拿来即跑”的主系统。

### MedTrust-RAG
证据验证设计很契合你的方向，但目前未核实到明确官方仓库，自己重搭 验证代理（verification agent） 成本高。

### R2C / Explanation-UQ
研究价值高，但离“先搭一个医疗 QA 基线（baseline）”还有一步，适合第二阶段或第三阶段引入。