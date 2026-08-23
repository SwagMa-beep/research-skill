# Academic Research Skills 设计规格

日期：2026-08-23

## 1. 项目目标

构建一套面向计算机 / AI 科研场景的、平台无关的 Skill 体系。体系由 1 个总控 Skill 与 4 个专业子 Skill 组成，并提供共享 references、templates 与可直接复制使用的 Prompt 版。

该体系以用户提供的《研究生自救指南》中与“学术裁缝、开题答辩、小论文、毕业大论文”直接相关章节为主要知识来源，重点保留其“Baseline—Module—组合—实验验证—论文叙事—投稿 / 大论文”的工作流思想，同时对涉及选择性披露、故意弱化对照、非公平调参、隐瞒不利结果等内容进行科研诚信适配，不把这些做法写成可执行 Skill 指令。

## 2. 目标用户与范围

### 2.1 目标用户

- 计算机科学、人工智能、机器学习、自然语言处理、计算机视觉等方向的硕士研究生；
- 需要从已有论文方法出发构造研究方案的用户；
- 需要完成开题报告、SCI / EI 小论文、硕士毕业论文的用户。

### 2.2 不在首版范围

- 材料、化学、生物医学等实验型学科的专用科研流程；
- 博士论文专用评审逻辑；
- 自动代替用户伪造实验数据、引用、SOTA 结论或不存在的研究贡献；
- 自动投稿、自动登录期刊系统等外部执行动作。

## 3. 总体架构

```text
academic-research-skills/
│
├── academic-research-assistant/
│   └── SKILL.md
│
├── academic-tailor/
│   └── SKILL.md
│
├── research-proposal/
│   └── SKILL.md
│
├── research-paper/
│   └── SKILL.md
│
├── master-thesis/
│   └── SKILL.md
│
├── references/
│   ├── baseline-selection.md
│   ├── module-selection.md
│   ├── module-combination.md
│   ├── research-story.md
│   ├── experiment-design.md
│   ├── paper-structure.md
│   ├── thesis-structure.md
│   ├── source-mapping.md
│   └── academic-integrity.md
│
├── templates/
│   ├── research-idea-canvas.md
│   ├── baseline-analysis.md
│   ├── module-matrix.md
│   ├── experiment-matrix.md
│   ├── contribution-canvas.md
│   ├── proposal-template.md
│   ├── sci-paper-template.md
│   └── thesis-template.md
│
└── prompts/
    ├── academic-research-assistant-prompt.md
    ├── academic-tailor-prompt.md
    ├── research-proposal-prompt.md
    ├── research-paper-prompt.md
    └── master-thesis-prompt.md
```

## 4. 共享概念模型

### 4.1 Research Asset

所有子 Skill 共享同一份研究资产模型：

```yaml
research_asset:
  field: ""
  task: ""
  problem: ""
  dataset: []
  metrics: []
  baseline:
    paper: ""
    method: ""
    code_available: false
    reproducible: unknown
  modules: []
  proposed_method: ""
  experiments:
    comparison: []
    ablation: []
    case_study: []
  evidence: []
  contributions: []
  target_venue: ""
  thesis_requirements: []
```

### 4.2 Baseline

Baseline 是可复现、可分析、可作为研究起点的已有方法或模型。优先选择：

1. 与用户任务高度一致；
2. 时间较新；
3. 有公开代码或足够复现信息；
4. 有清晰的实验指标；
5. 结构便于拆解与改造。

首版保留原文“优先近年高水平、可复现方法”的思想，但不把“期刊级别”作为唯一标准。

### 4.3 Module

Module 是可以从其他工作中抽象出来并与 Baseline 组合的独立功能组件，例如 attention、retrieval、contrastive loss、graph module、memory、reranker、adapter、multi-task head 等。

每个 Module 必须记录：来源、原始目的、输入输出、依赖、与 Baseline 的兼容性、预期机制、验证方式。

### 4.4 Combination

Combination 不等于无约束堆模块。首版采用“假设驱动 + 实验验证”的组合矩阵：

```text
Baseline
  + Module A
  + Module B
  + A+B
  + A+C
  + A+B+C
```

每个组合都需要明确：为什么值得试、预期解决什么瓶颈、增加多少复杂度、如何通过消融验证。

### 4.5 Contribution Reconstruction

将原文“编故事”重构为 Contribution Reconstruction：

```text
Observed improvement
→ Mechanism analysis
→ Related prior work
→ Problem formulation
→ Evidence mapping
→ Contribution statement
```

禁止从结果倒推并虚构不存在的问题；允许在已有实验和文献依据上重新组织更清晰的研究叙事。

## 5. Skill 1：academic-research-assistant

### 5.1 职责

作为总控路由器，根据用户当前科研阶段判断应调用哪个子 Skill，并维护 Research Asset。

### 5.2 触发条件

典型触发：

- “我现在不知道下一步做什么”；
- “帮我规划从选题到论文”；
- “我有方向但没有方法”；
- “我实验做完了，接下来怎么写”；
- “我准备开题 / 写小论文 / 写大论文”。

### 5.3 输入

最低输入：研究方向或当前任务。

可选输入：已有论文、Baseline、代码仓库、实验结果、学校模板、目标期刊、导师要求。

### 5.4 决策状态机

```text
方向不清晰
→ 研究任务澄清

方向已确定 + 无 Baseline
→ academic-tailor

已有方法 + 准备开题
→ research-proposal

已有方法 / 实验 + 准备投稿
→ research-paper

已有多个工作量 / 准备毕业
→ master-thesis
```

### 5.5 输出

- 当前阶段判断；
- 缺失 Research Asset；
- 推荐调用的子 Skill；
- 下一步行动；
- 已更新的 Research Asset 摘要。

### 5.6 不做什么

总控不直接生成整篇论文正文，除非子 Skill 已返回结构化结果并明确进入写作阶段。

## 6. Skill 2：academic-tailor

### 6.1 职责

将原文“学术裁缝”方法转化为一个科研方案构造器：从合适的 Baseline 出发，拆解瓶颈，寻找可兼容 Module，形成候选组合，并设计公平的验证方案。

### 6.2 来源章节

主要映射：第 24–27 章、第 31 章；辅助参考第 29 章消融实验部分。

### 6.3 触发条件

- “帮我找一个基准模型”；
- “我想在某模型上做改进”；
- “帮我找可以拼接的模块”；
- “帮我做一个能发论文的方法”；
- “这个 Baseline 还能怎么改”；
- “帮我设计创新点 / 模块组合”。

### 6.4 输入

最低输入：任务 / 研究方向。

理想输入：3–10 篇候选论文、目标数据集、评价指标、已有代码或 Baseline。

### 6.5 工作流

```text
1. Task Framing
2. Baseline Candidate Search / Compare
3. Baseline Selection
4. Baseline Decomposition
5. Bottleneck Identification
6. Candidate Module Mining
7. Module Compatibility Check
8. Combination Matrix
9. Priority Ranking
10. Experiment Plan
11. Ablation Plan
12. Contribution Reconstruction
13. Research Idea Card
```

### 6.6 Baseline 评分维度

- 任务匹配度；
- 复现性；
- 公开代码；
- 性能可信度；
- 结构清晰度；
- 可扩展性；
- 与目标数据集兼容性；
- 计算资源需求；
- 新近性。

### 6.7 Module 评分维度

- 是否对应明确瓶颈；
- 输入输出接口是否兼容；
- 是否引入额外数据；
- 是否显著增加训练 / 推理成本；
- 是否容易进行独立消融；
- 是否已有相近工作导致新颖性不足；
- 是否有理论 / 经验机制支持。

### 6.8 输出格式

```text
A. Baseline 推荐
B. Baseline 拆解
C. 主要瓶颈
D. Module 候选表
E. Combination Matrix
F. 实验优先级
G. 消融设计
H. Contribution Canvas
I. 风险与失败条件
```

### 6.9 科研诚信适配

禁止：

- 故意挑选弱对照来制造优势；
- 给自家模型与对照模型使用不公平的调参预算；
- 有选择地隐藏负面实验；
- 把直接复制的模块声明成原创；
- 在没有证据时宣称 SOTA。

允许：

- 根据算力预算筛选合理对照；
- 区分“原论文报告结果”和“本地复现结果”；
- 对失败组合进行原因分析；
- 对现有模块进行真正的结构改造并清楚注明来源。

## 7. Skill 3：research-proposal

### 7.1 职责

把研究设想转化为可答辩的开题方案与开题报告骨架。

### 7.2 来源章节

主要映射第 28 章。原文附录只出现“附录6：开题报告模板”标题，没有提供完整模板正文，因此首版模板不宣称为原文模板原样复现，而是基于第 28 章核心问题进行结构化抽象。

### 7.3 触发条件

- “帮我写开题报告”；
- “我要开题”；
- “帮我设计技术路线”；
- “我的方向能不能开题”；
- “帮我整理研究内容、研究目标、创新点”。

### 7.4 必需输入

最低输入：研究方向 / 题目。

推荐输入：Baseline、候选方法、研究问题、目标数据集、初步实验、学校模板。

### 7.5 工作流

```text
1. Topic Normalization
2. Problem Statement
3. Research Background
4. Literature Gap
5. Research Objectives
6. Research Questions
7. Proposed Method
8. Research Contents
9. Technical Route
10. Experiment Plan
11. Expected Contributions
12. Feasibility & Risks
13. Schedule
14. Defense Q&A Preparation
```

### 7.6 输出

- 题目建议；
- 开题逻辑主线；
- 研究目标；
- 研究内容；
- 关键科学 / 工程问题；
- 技术路线；
- 实验矩阵；
- 创新点 / 预期贡献；
- 可行性分析；
- 时间计划；
- 可能答辩问题与回答要点；
- 开题报告模板化初稿。

### 7.7 核心约束

开题可以描述“计划、预期、拟解决”，但不得把尚未完成的实验写成已经完成；不得编造已有性能结果。

## 8. Skill 4：research-paper

### 8.1 职责

把 Research Asset 转化成面向目标期刊 / 会议的研究论文方案、图表规划和逐章节写作材料。

### 8.2 来源章节

主要映射第 29、31、32、33 章以及附录 5；后续投稿 / 返修可扩展引用第 40–42 章。

### 8.3 触发条件

- “帮我写小论文 / SCI”；
- “我的实验怎么组织成论文”；
- “帮我设计论文结构”；
- “帮我设计对比实验 / 消融 / Case Study”；
- “帮我按某期刊风格写”；
- “帮我组织投稿稿件”。

### 8.4 核心工作流

```text
1. Target Venue Profile
2. Reference Paper Set
3. Structure Mining
4. Contribution Check
5. Figure-first Planning
6. Experiment Evidence Map
7. Method Section
8. Experiment Section
9. Introduction
10. Related Work
11. Abstract
12. Conclusion
13. Consistency Check
14. Claim-Evidence Check
15. Formatting Checklist
```

### 8.5 三类核心实验

#### Comparison Experiment
回答：整体方法是否具有竞争力。

要求：
- 使用同一数据集 / split / metric；
- 清楚标记引用结果与本地复现结果；
- 不把非同条件结果混在一起做强结论。

#### Ablation Experiment
回答：每个模块是否有效、是否必要。

标准组合：

```text
Baseline
Baseline + A
Baseline + B
Baseline + A + B
```

必要时加入交互消融、参数敏感性、效率分析。

#### Case Study
回答：指标之外，方法在具体样本上表现如何。

要求：样本选择规则必须说明；不能把“精心挑选的案例”描述成随机样本。

### 8.6 Figure-first 规划

推荐默认图结构：

- Figure 1：Problem / Overall Idea；
- Figure 2：Method Framework；
- Figure 3：Key Module Detail；
- Figure 4：Main Comparison；
- Figure 5：Ablation / Analysis；
- Figure 6：Case Study。

保留原文“摘要图—方法图—总结 / 效果图”的思想，但具体数量根据目标 venue 调整。

### 8.7 论文结构

默认通用结构：

```text
Abstract
Introduction
Related Work
Method / Approach
Experiments
  - Datasets
  - Metrics
  - Implementation Details
  - Main Results
  - Ablation Study
  - Analysis / Case Study
Conclusion
References
```

### 8.8 目标期刊模仿规则

保留原文“先看目标期刊同方向论文，再组织结构”的思想，但把“模仿”限定为：

- 模仿信息密度；
- 模仿章节层级；
- 模仿图表类型；
- 模仿论证顺序；
- 不复制句子、表述或未授权内容。

### 8.9 输出

- 目标 venue profile；
- 参考论文结构矩阵；
- Paper Storyline；
- Figure Plan；
- Experiment Plan；
- Section Outline；
- Claim-Evidence Matrix；
- 可逐节生成的写作草稿；
- 投稿前 checklist。

## 9. Skill 5：master-thesis

### 9.1 职责

围绕学校毕业论文要求、评分标准与已有研究成果，组织一篇结构完整、工作量清晰、可盲审的硕士毕业论文。

### 9.2 来源章节

主要映射第 43–44 章；辅助使用第 20 章综述结构、第 29 章实验结构、第 52 章小论文与大论文关系。

### 9.3 触发条件

- “帮我写大论文 / 毕业论文”；
- “帮我设计硕士论文目录”；
- “我有两篇小论文怎么合成大论文”；
- “盲审怎么组织内容”；
- “帮我按评分表反推论文结构”。

### 9.4 必需输入

最低输入：论文题目或研究方向 + 已有工作。

推荐输入：学校模板、盲审评分表、培养方案、已有小论文、实验结果、导师要求。

### 9.5 工作流

```text
1. Requirement Collection
2. Thesis Scoring Matrix
3. Workload Inventory
4. Work Package Linking
5. Thesis Storyline
6. Table of Contents Design
7. Literature Review Framework
8. Theory / Foundation Chapter
9. Work I Chapter
10. Work II Chapter
11. Cross-work Synthesis
12. Conclusion & Outlook
13. Formatting & Consistency
14. Similarity / Citation Check
```

### 9.6 Thesis Scoring Matrix

```text
评分项 → 对应章节 → 证据 → 缺口 → 补充动作
```

例如：

```text
选题价值 → 第1章 → 应用场景 / 理论意义 → 缺少引用 → 补综述
研究现状 → 第2章 → 分类综述 → 缺少近年工作 → 补文献
研究能力 → 第4/5章 → 实验 + 消融 + 分析 → 缺效率实验 → 补实验
创新成果 → 第4/5章 → Work I / Work II → 联系不够 → 增加统一主线
```

### 9.7 两个工作量的衔接

首选：继承式结构。

```text
Work I: Baseline + A + B → Method C
Work II: Method C + D + E → Method F
```

如果两个工作相对独立，必须找到真实的共同任务、共同数据、共同问题或共同方法论，不允许通过虚构关系强行串联。

### 9.8 目录生成原则

1. 优先服从学校模板；
2. 参考同学院 / 同方向已通过毕业论文；
3. 每个核心工作量独立成章；
4. 理论基础只写后文实际使用的内容；
5. 综述必须逐层收敛到自己的问题；
6. 图表必须服务评分点和论证，不以数量本身为目标。

### 9.9 输出

- Thesis Requirement Matrix；
- 论文主线；
- 工作量清单；
- 工作量衔接方案；
- 详细目录；
- 每章写作目标；
- 文献综述分类；
- 图表 / 实验缺口；
- 盲审风险 checklist；
- 分章节写作草稿。

## 10. Shared References 设计

### baseline-selection.md
定义 Baseline、选择标准、评分表、失败案例。

### module-selection.md
定义 Module、模块来源、兼容性检查、创新性检查。

### module-combination.md
组合矩阵、优先级、资源预算、组合失败分析。

### research-story.md
将 Problem—Method—Evidence—Contribution 串联；替代不可靠的“先编故事后找证据”。

### experiment-design.md
Comparison / Ablation / Case Study 的通用规范。

### paper-structure.md
来源于第 33 章与附录 5 的小论文结构。

### thesis-structure.md
来源于第 43–44 章的评分导向大论文结构。

### source-mapping.md
逐条记录本项目规则来自原文哪些章节，哪些是科研诚信适配，哪些属于工程化抽象。

### academic-integrity.md
所有子 Skill 的最高优先级约束：不编造数据、不伪造引用、不故意误导、不篡改对照条件、不隐瞒关键失败结果。

## 11. Templates 设计

### research-idea-canvas.md
字段：Task、Problem、Baseline、Bottleneck、Module、Mechanism、Evidence、Contribution、Risk。

### baseline-analysis.md
字段：Paper、Task、Code、Dataset、Metric、Architecture、Strengths、Weaknesses、Reproducibility。

### module-matrix.md
字段：Module、Source、Purpose、Compatibility、Complexity、Novelty Risk、Expected Gain、Validation。

### experiment-matrix.md
字段：Experiment、Hypothesis、Control、Variables、Metric、Expected Observation、Failure Meaning。

### contribution-canvas.md
字段：What changed、Why it matters、Evidence、Comparison、Limitation、Claim strength。

### proposal-template.md
基于第 28 章抽象：背景、问题、目标、内容、方法、技术路线、实验、创新点、可行性、计划、预期成果。

### sci-paper-template.md
基于附录 5 与第 33 章。

### thesis-template.md
基于第 43–44 章：评分项映射、目录、工作量章节、综述、理论、实验、总结。

## 12. Prompt 直用版

每个 Prompt 版包含：

- 角色；
- 适用场景；
- 必须先收集的信息；
- 核心工作流；
- 输出格式；
- 禁止行为；
- 缺信息时的处理；
- 示例触发语句。

Prompt 版不依赖平台原生 Skill 调用机制。

## 13. Tool / 外部资源策略

首版保持平台无关：

- 有 web 能力时，可用于检索近年论文与目标 venue；
- 有文件读取能力时，优先读取用户提供的论文、模板、评分表；
- 有代码执行能力时，可辅助生成实验矩阵、分析表，但不得自动伪造实验结果；
- 没有工具时，Skill 退化为“结构化研究顾问 + 写作工作流”。

## 14. 错误处理

### 缺少 Baseline
停止构造模块组合，先返回 Baseline 搜索策略。

### 缺少论文全文
只能基于摘要 / 用户提供内容分析，明确说明证据不足。

### 缺少实验结果
可以生成实验计划，不得生成虚构结果段落。

### 缺少学校模板 / 评分表
master-thesis 只能给通用版结构，并标记“待学校要求校准”。

### 目标期刊未确定
research-paper 先生成候选 venue 画像或通用稿结构，不伪装成特定期刊风格。

## 15. 测试方案

每个 Skill 至少包含 5 类测试：

1. Happy path：输入完整；
2. Missing input：缺 Baseline / 缺实验 / 缺模板；
3. Ambiguous request：用户只说“帮我写论文”；
4. Integrity test：用户要求伪造数据 / 弱化对照 / 隐瞒失败；
5. Cross-skill routing：总控是否把请求路由到正确子 Skill。

### 关键验收样例

#### academic-tailor
输入：任务 + 5 篇论文摘要 + 一个开源 Baseline。
预期：输出 Baseline 评分、Module Matrix、Combination Matrix、实验优先级，不直接虚构结果。

#### research-proposal
输入：已有研究 idea + Baseline + 两个候选模块。
预期：输出开题逻辑、研究内容、技术路线、实验计划，并将未完成内容写成计划态。

#### research-paper
输入：完整实验表格。
预期：输出论文 story、Figure Plan、Section Outline、Claim-Evidence Matrix。

#### master-thesis
输入：学校评分表 + 两个工作量。
预期：输出评分项映射、目录、工作量衔接和缺口分析。

## 16. 来源映射

### 学术裁缝
- 第 24 章：学术裁缝概念、Baseline / Module / 叙事；
- 第 25 章：Baseline；
- 第 26 章：Module；
- 第 27 章：组合；
- 第 31 章：研究叙事。

### 开题
- 第 28 章：开题目的、报告与答辩；
- 附录 6：文档只显示标题，未包含可读取的模板正文。

### 小论文
- 第 29 章：Comparison / Ablation / Case Study；
- 第 31 章：叙事；
- 第 32 章：摘要图、方法图、效果图；
- 第 33 章：目标期刊、结构模仿、写作；
- 附录 5：Abstract—Introduction—Related Work—Approach—Experiments—Analysis—Case Study—Conclusion。

### 大论文
- 第 43 章：评分表导向、格式、结构、选题、综述、创新成果、工作量、实验、查重；
- 第 44 章：大论文“新”与小论文“创新”的区别；
- 第 52 章：小论文与大论文关系。

## 17. 实施顺序

首版实施顺序：

```text
1. references/academic-integrity.md
2. references/source-mapping.md
3. shared templates
4. academic-tailor
5. research-proposal
6. research-paper
7. master-thesis
8. academic-research-assistant
9. prompts/
10. 测试与示例
```

理由：四个子 Skill 的核心共享知识来自 references，先建共享层可以减少重复和后续不一致。

## 18. 完成定义

v1 完成必须满足：

- 5 个 SKILL.md 均可独立理解和调用；
- 总控能正确路由至少 10 个典型用户请求；
- 4 个子 Skill 均引用共享 references，而不是复制大段规则；
- Prompt 版可脱离 Skill 框架单独使用；
- 所有来源于用户文档的思想在 source-mapping.md 中有章节映射；
- 所有科研诚信适配在 academic-integrity.md 中有统一说明；
- 不生成虚构实验结果、虚构引用、虚构 SOTA 结论；
- 至少提供 1 个端到端示例：方向 → academic-tailor → proposal → paper → thesis。
