# 技术架构图

## 生成摘要

- 方案标题：场景 2.10：非结构化运营数据治理与 AI 知识中台
- 业务场景：非结构化运营数据治理与AI知识中台
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-10/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-10/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 command completed and produced a non-empty PNG target.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 生产力, 决策制定, 视觉增强的安装、质检与现场诊断, 设备日志、故障码与AI数据检索, 识别和理解表单, 分析图像, 汇总文本, 了解用户意图, 自动回答, AI诊断与运维助手, 生成上下文文本, 对话式智能终端闭环, 全球统一运维与自动化处置 | 承载多模态理解、智能体编排、RAG推理与诊断生成的核心AI平台。 |
| 2 | Microsoft 365 Copilot | Microsoft 365 Copilot | AI 与智能体 | 生产力, 决策制定, 生成上下文文本 | 为知识工作者提供组织知识入口和办公协同中的智能助手体验。 |
| 3 | Agent Service | Agent Service | AI 与智能体 | 生产力, 决策制定 | 支撑多智能体任务分解、决策制定和流程自动化编排。 |
| 4 | EMQX | EMQX | 设备接入与实时消息 | 视觉增强的安装、质检与现场诊断, AI诊断与运维助手, 对话式智能终端闭环, 全球统一运维与自动化处置 | 接入设备状态、日志、回执和告警事件，支撑实时消息流与控制链路。 |
| 5 | Azure AI Vision | Azure AI Vision | AI 与智能体 | 视觉增强的安装、质检与现场诊断, 分析图像 | 解析现场图片、质检照片、设备铭牌和维修图片中的视觉信息。 |
| 6 | DataLayers | DataLayers | 数据底座与分析 | 视觉增强的安装、质检与现场诊断, 设备日志、故障码与AI数据检索, 时序数据沉淀与运营分析, AI诊断与运维助手, 对话式智能终端闭环, 全球统一运维与自动化处置 | 沉淀时序数据、日志、事件、文档索引与知识资产，提供检索和分析底座。 |
| 7 | Azure AI Document Intelligence | Azure AI Document Intelligence | AI 与智能体 | 视觉增强的安装、质检与现场诊断, 识别和理解表单 | 抽取报修单、维修报告、票据、质检单和说明书中的结构化字段。 |
| 8 | Azure AI Search | Azure AI Search | 数据底座与分析 | 设备日志、故障码与AI数据检索, 识别数据模式, 自动回答 | 提供全文检索、向量检索和混合召回，支撑RAG问答与相似案例检索。 |
| 9 | Azure AI Content Understanding | Azure AI Content Understanding | AI 与智能体 | 识别和理解表单, 分析图像 | 对图片、文本和混合文档进行内容理解与分类抽取。 |
| 10 | Power Platform :A Builder | Power Platform :A Builder | 执行闭环与运营 | 识别和理解表单 | 用于低代码表单识别和业务应用中的AI抽取能力。 |
| 11 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 分析图像, 识别数据模式 | 训练和评估分类、异常检测、模式识别和推荐模型。 |
| 12 | Bing Search API | Bing Search API | 执行闭环与运营 | 分析图像 | 在需要外部公开资料补充时提供受控搜索入口。 |
| 13 | Azure AI Language | Azure AI Language | AI 与智能体 | 汇总文本, 了解用户意图, 生成上下文文本 | 完成文本摘要、意图识别、实体抽取和上下文生成。 |
| 14 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | 汇总文本, 了解用户意图, 自动回答, AI诊断与运维助手, 生成上下文文本, 对话式智能终端闭环 | 构建面向客服、运维和现场工程师的对话式知识助手。 |
| 15 | Microsoft Teams Premium | Microsoft Teams Premium | AI 与智能体 | 汇总文本 | 在会议、协同和服务复盘中沉淀摘要与行动项。 |
| 16 | Microsoft 365 Agents SDK | Microsoft 365 Agents SDK | AI 与智能体 | 汇总文本, 了解用户意图, 自动回答, 生成上下文文本 | 扩展企业智能体能力并接入业务工具。 |
| 17 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 识别数据模式, 时序数据沉淀与运营分析 | 承接运营数据分析、湖仓建模和跨域报表数据集。 |
| 18 | Copilot for Power BI | Copilot for Power BI | 数据底座与分析 | 识别数据模式 | 让业务用户用自然语言分析知识库与运营指标。 |
| 19 | Power BI | Power BI | 数据底座与分析 | 时序数据沉淀与运营分析 | 呈现设备健康、知识复用率、故障趋势和服务效率看板。 |
| 20 | Azure AI Bot Service | Azure AI Bot Service | AI 与智能体 | 了解用户意图, 自动回答 | 提供对话入口和多渠道机器人服务。 |
| 21 | Azure AI Speech | Azure AI Speech | AI 与智能体 | 对话式智能终端闭环 | 支持语音输入、语音命令和终端交互反馈。 |
| 22 | FlowMQ | FlowMQ | 设备接入与实时消息 | 全球统一运维与自动化处置 | 连接Kafka生态和业务系统，承载告警、工单、处置事件的流转。 |
| 23 | Microsoft Security Copilot | Microsoft Security Copilt | 执行闭环与运营 | 全球统一运维与自动化处置 | 对安全告警、接入风险和处置建议进行智能辅助分析。 |
| 24 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 全球统一运维与自动化处置 | 统一监控接入、认证、告警和安全事件。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Azure AI Foundry | AI 与智能体 |  | 生产力, 决策制定, 视觉增强的安装、质检与现场诊断, 设备日志、故障码与AI数据检索, 识别和理解表单, 分析图像, 汇总文本, 了解用户意图, 自动回答, AI诊断与运维助手, 生成上下文文本, 对话式智能终端闭环, 全球统一运维与自动化处置 |
| Microsoft 365 Copilot | AI 与智能体 |  | 生产力, 决策制定, 生成上下文文本 |
| Agent Service | AI 与智能体 |  | 生产力, 决策制定 |
| EMQX | 设备接入与实时消息 |  | 视觉增强的安装、质检与现场诊断, AI诊断与运维助手, 对话式智能终端闭环, 全球统一运维与自动化处置 |
| Azure AI Vision | AI 与智能体 |  | 视觉增强的安装、质检与现场诊断, 分析图像 |
| DataLayers | 数据底座与分析 |  | 视觉增强的安装、质检与现场诊断, 设备日志、故障码与AI数据检索, 时序数据沉淀与运营分析, AI诊断与运维助手, 对话式智能终端闭环, 全球统一运维与自动化处置 |
| Azure AI Document Intelligence | AI 与智能体 |  | 视觉增强的安装、质检与现场诊断, 识别和理解表单 |
| Azure AI Search | 数据底座与分析 |  | 设备日志、故障码与AI数据检索, 识别数据模式, 自动回答 |
| Azure AI Content Understanding | AI 与智能体 |  | 识别和理解表单, 分析图像 |
| Power Platform :A Builder | 执行闭环与运营 |  | 识别和理解表单 |
| Azure Machine Learning | AI 与智能体 |  | 分析图像, 识别数据模式 |
| Bing Search API | 执行闭环与运营 |  | 分析图像 |
| Azure AI Language | AI 与智能体 |  | 汇总文本, 了解用户意图, 生成上下文文本 |
| Microsoft Copilot Studio | AI 与智能体 |  | 汇总文本, 了解用户意图, 自动回答, AI诊断与运维助手, 生成上下文文本, 对话式智能终端闭环 |
| Microsoft Teams Premium | AI 与智能体 |  | 汇总文本 |
| Microsoft 365 Agents SDK | AI 与智能体 |  | 汇总文本, 了解用户意图, 自动回答, 生成上下文文本 |
| Microsoft Fabric | 数据底座与分析 |  | 识别数据模式, 时序数据沉淀与运营分析 |
| Copilot for Power BI | 数据底座与分析 |  | 识别数据模式 |
| Power BI | 数据底座与分析 |  | 时序数据沉淀与运营分析 |
| Azure AI Bot Service | AI 与智能体 |  | 了解用户意图, 自动回答 |
| Azure AI Speech | AI 与智能体 |  | 对话式智能终端闭环 |
| FlowMQ | 设备接入与实时消息 |  | 全球统一运维与自动化处置 |
| Microsoft Security Copilot | 执行闭环与运营 | Microsoft Security Copilt | 全球统一运维与自动化处置 |
| Microsoft Sentinel | 执行闭环与运营 |  | 全球统一运维与自动化处置 |

## 背景区域

- AI 与智能体: Azure AI Foundry, Microsoft 365 Copilot, Agent Service, Azure AI Vision, Azure AI Document Intelligence, Azure AI Content Understanding, Azure Machine Learning, Azure AI Language, Microsoft Copilot Studio, Microsoft Teams Premium, Microsoft 365 Agents SDK, Azure AI Bot Service, Azure AI Speech
- 设备接入与实时消息: EMQX, FlowMQ
- 数据底座与分析: DataLayers, Azure AI Search, Microsoft Fabric, Copilot for Power BI, Power BI
- 执行闭环与运营: Power Platform :A Builder, Bing Search API, Microsoft Security Copilot, Microsoft Sentinel

## 展开的技术调用链路

| Source | Target | Data / Call | Purpose |
|---|---|---|---|
| 智能终端用户 | 智能终端设备 | 语音命令 | 用户向智能终端提出请求。 |
| 智能终端设备 | Azure AI Speech | 音频流 | 语音输入转写。 |
| Azure AI Speech | Azure AI Language | 文本与上下文 | 识别意图、参数和语言上下文。 |
| Azure AI Language | Azure AI Bot Service | 意图与会话上下文 | 进入对话通道和会话管理。 |
| Azure AI Bot Service | Microsoft Copilot Studio | 会话事件 | 编排对话流程和动作。 |
| Microsoft Copilot Studio | Azure AI Foundry | 任务与工具调用 | 调用模型、智能体和推理链路。 |
| Microsoft 365 Copilot | Agent Service | 业务用户请求 | 承载客户服务和决策制定入口。 |
| Microsoft 365 Agents SDK | Agent Service | 自定义 agent 扩展 | 扩展任务、插件和业务连接能力。 |
| Agent Service | Azure AI Foundry | agent 任务 | 把业务任务交给 AI 中枢执行。 |
| 智能终端设备 | EMQX | MQTT 遥测与事件 | 接入设备状态、日志和控制回执。 |
| EMQX | FlowMQ | 实时消息流 | 路由设备事件和告警。 |
| FlowMQ | DataLayers | 清洗后的时序事件 | 进入设备数据底座。 |
| DataLayers | Microsoft Fabric | 时序数据与分析数据 | 进入湖仓和实时分析。 |
| Microsoft Fabric | Azure AI Search | 产品文档、FAQ、故障知识 | 构建知识检索索引。 |
| Azure AI Search | Azure AI Foundry | 检索片段 | 为 RAG 回答和诊断提供依据。 |
| Microsoft Fabric | Azure Machine Learning | 特征与历史趋势 | 训练和部署异常检测模型。 |
| Azure Machine Learning | Azure AI Foundry | 异常结论与评分 | 辅助智能体诊断和决策。 |
| Microsoft Fabric | Power BI | 运营指标 | 展示运营、服务质量和闭环执行指标。 |
| Azure AI Foundry | Azure AI Speech | 回答文本 | 把回答转成语音反馈。 |
| Azure AI Speech | 智能终端设备 | 语音反馈 | 向终端用户播报结果。 |
| Azure AI Foundry | EMQX | 设备控制指令 | 发布允许自动执行的终端动作。 |
| EMQX | Microsoft Sentinel | 接入日志与异常行为 | 集中监控设备安全事件。 |
| FlowMQ | Microsoft Sentinel | 告警事件 | 进入安全运营链路。 |
| Microsoft Sentinel | Microsoft Security Copilot | 安全告警与调查上下文 | 生成安全处置建议。 |
| Microsoft Security Copilot | Microsoft Copilot Studio | 安全响应建议 | 让对话式运维流程考虑安全风险。 |
| Microsoft Security Copilot | Azure AI Foundry | 风险上下文 | 约束高风险自动化动作。 |

## 原始 brief 边

| Source | Target | Data | Mode | Purpose |
|---|---|---|---|---|
| documents | multimodal (Azure AI Vision, Azure AI Document Intelligence, Azure AI Content Understanding, Azure AI Language) | 图片、PDF、表单、文本、客服记录 |  | 抽取文本、字段、图像标签、实体和摘要。 |
| devices (EMQX) | emqx (EMQX) | 设备日志、故障码、遥测、回执 |  | 安全接入实时设备事件并保留可审计链路。 |
| emqx (EMQX) | datalayers (DataLayers) | 热数据、事件、告警、控制回执 |  | 沉淀时序数据与运行上下文。 |
| multimodal (Azure AI Vision, Azure AI Document Intelligence, Azure AI Content Understanding, Azure AI Language) | datalayers (DataLayers) | 结构化字段、文档切片、元数据、质量标签 |  | 将非结构化资料转为可治理知识资产。 |
| datalayers (DataLayers) | search (Azure AI Search) | 文档切片、向量、全文索引、结构化过滤字段 |  | 支撑RAG、相似案例召回和可追溯检索。 |
| datalayers (DataLayers) | fabric (Microsoft Fabric, Power BI, Copilot for Power BI) | 历史聚合、知识使用指标、设备健康指标 |  | 支撑运营分析、模式识别和管理看板。 |
| search (Azure AI Search) | foundry (Azure AI Foundry, Agent Service, Azure Machine Learning) | 候选知识、相似事件、引用来源 |  | 为诊断、问答和文本生成提供可信上下文。 |
| fabric (Microsoft Fabric, Power BI, Copilot for Power BI) | foundry (Azure AI Foundry, Agent Service, Azure Machine Learning) | 趋势、异常、模式、指标摘要 |  | 让智能体结合运营指标做判断。 |
| users | copilot (Microsoft Copilot Studio, Microsoft 365 Copilot, Azure AI Bot Service, Microsoft 365 Agents SDK, Azure AI Speech, Microsoft Teams Premium) | 自然语言问题、语音命令、处置请求 |  | 提供统一问答、诊断和协同入口。 |
| copilot (Microsoft Copilot Studio, Microsoft 365 Copilot, Azure AI Bot Service, Microsoft 365 Agents SDK, Azure AI Speech, Microsoft Teams Premium) | foundry (Azure AI Foundry, Agent Service, Azure Machine Learning) | 用户意图、会话上下文、权限信息 |  | 进行意图识别、任务分解和答案生成。 |
| foundry (Azure AI Foundry, Agent Service, Azure Machine Learning) | closed_loop (EMQX, FlowMQ, DataLayers, Microsoft Copilot Studio) | 诊断建议、工单建议、控制动作、知识更新草稿 |  | 推动处置执行并形成反馈。 |
| closed_loop (EMQX, FlowMQ, DataLayers, Microsoft Copilot Studio) | datalayers (DataLayers) | 处置结果、经验总结、回执、复盘结论 |  | 持续积累可复用知识资产。 |
| security (Microsoft Sentinel, Microsoft Security Copilot) | emqx (EMQX) | 认证失败、ACL风险、连接异常 |  | 治理接入安全与跨区域运行风险。 |
| security (Microsoft Sentinel, Microsoft Security Copilot) | closed_loop (EMQX, FlowMQ, DataLayers, Microsoft Copilot Studio) | 安全告警、修复建议、审计记录 |  | 把安全事件纳入统一处置闭环。 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|

## 名称修正记录

- Microsoft Security Copilt -> Microsoft Security Copilot

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 生产力 | 1业务场景区 | 智能体 | Azure AI Foundry, Microsoft 365 Copilot, Agent Service | 定义知识工作提效目标，支撑自动总结、行动项生成和重复任务自动化。 |
| 决策制定 | 1业务场景区 | 智能体 | Microsoft 365 Copilot, Azure AI Foundry, Agent Service | 让智能体基于用户意图、设备状态和检索上下文选择最佳处置路径。 |
| 视觉增强的安装、质检与现场诊断 | 2输入感知区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, Azure AI Vision, DataLayers, Azure AI Document Intelligence | 把现场图片、设备铭牌、质检照片和维修单纳入多模态理解。 |
| 设备日志、故障码与AI数据检索 | 2输入感知区 | 时序数据与AI数据底座 | Azure AI Foundry, DataLayers, Azure AI Search | 把日志、故障码、手册、FAQ和工单转化为RAG可检索数据资产。 |
| 识别和理解表单 | 2输入感知区 | 视觉感知 | Azure AI Document Intelligence, Azure AI Foundry, Azure AI Content Understanding, Power Platform :A Builder | 抽取报修单、维修报告、质检单等表单字段。 |
| 分析图像 | 2输入感知区 | 视觉感知 | Azure AI Vision, Azure AI Foundry, Azure Machine Learning, Azure AI Content Understanding, Bing Search API | 理解图片内容并生成标签、缺陷线索和诊断上下文。 |
| 汇总文本 | 3理解分析区 | 文本处理 | Azure AI Language, Azure AI Foundry, Microsoft Copilot Studio, Microsoft Teams Premium, Microsoft 365 Agents SDK | 对长文档、客服记录和维修报告生成摘要和关键点。 |
| 识别数据模式 | 3理解分析区 | 数据和预测分析 | Microsoft Fabric, Copilot for Power BI, Azure Machine Learning, Azure AI Search | 发现故障、日志和知识使用中的模式与关联。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 承载设备时序数据、历史事件和运营指标分析。 |
| 了解用户意图 | 3理解分析区 | 交流 | Azure AI Bot Service, Azure AI Foundry, Azure AI Language, Microsoft Copilot Studio, Microsoft 365 Agents SDK | 识别客服、运维和现场工程师的问题意图并路由任务。 |
| 自动回答 | 4生成交互区 | 交流 | Azure AI Search, Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK | 基于RAG提供即时、带引用的知识问答。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 生成故障解释、风险摘要和下一步动作建议。 |
| 生成上下文文本 | 4生成交互区 | 文本处理 | Azure AI Foundry, Azure AI Language, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Microsoft 365 Copilot | 生成客服回复、维修说明、复盘摘要和知识条目草稿。 |
| 对话式智能终端闭环 | 5执行闭环区 | 设备接入与数据治理 | DataLayers, Azure AI Foundry, Azure AI Speech, Microsoft Copilot Studio, EMQX | 把自然语言指令、权限、设备状态和执行反馈连接成闭环。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 把跨区域接入治理、安全监控、告警和自动化处置纳入闭环。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。
