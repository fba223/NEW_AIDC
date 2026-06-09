# 技术架构图

## 生成摘要

- 方案标题：智能终端从听得懂到能执行的闭环升级方案
- 业务场景：智能终端升级，从听得懂到能执行的闭环
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/artifacts/architecture_prompt.txt`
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
| 1 | Agent Service | Agent Service | AI 与智能体 | 客户服务, 决策制定 | 承载客户服务和决策制定中的智能体任务执行。 |
| 2 | Azure AI Bot Service | Azure AI Bot Service | AI 与智能体 | 了解用户意图, 自动回答 | 提供对话入口、会话管理和机器人通道能力。 |
| 3 | Azure AI Custom Vision | Azure AI Custom Vision | AI 与智能体 | 检测异常 | 补充视觉类设备状态、故障或异常识别能力。 |
| 4 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 客户服务, 决策制定, 启用语音命令, 了解用户意图, 自动回答, 将文本转换为语音, AI诊断与运维助手, 对话式智能终端闭环, 自动化家庭运营, 全球统一运维与自动化处置 | 作为生成式 AI、智能体编排、诊断推理和动作决策中枢。 |
| 5 | Azure AI Language | Azure AI Language | AI 与智能体 | 启用语音命令, 了解用户意图, 将文本转换为语音 | 支持自然语言理解、意图识别和文本处理。 |
| 6 | Azure AI Search | Azure AI Search | AI 与智能体 | 自动回答 | 为自动回答提供知识检索和 RAG 检索入口。 |
| 7 | Azure AI Speech | Azure AI Speech | AI 与智能体 | 对话式智能终端闭环 | 支撑对话式终端闭环中的语音输入输出能力。 |
| 8 | Azure Digital Twins | Azure Digital Twins | 设备接入与实时消息 | 自动化家庭运营 | 表达智能终端、空间、设备关系和可执行动作的数字孪生状态。 |
| 9 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 检测异常 | 训练和部署设备异常检测、预测分析模型。 |
| 10 | Microsoft Sentinel | Azure Sentinel / Microsoft Sentinel | 执行闭环与运营 | 检测异常, 设备安全接入, 全球统一运维与自动化处置 | 用于异常和安全事件检测场景中的安全运营能力。；负责设备接入安全、威胁检测、告警监控和安全运营闭环。 |
| 11 | Azure IoT Operations | Azure loT Operations | 设备接入与实时消息 | 自动化家庭运营 | 用于边缘侧设备运营、控制和场景自动化执行。 |
| 12 | DataLayers | DataLayers | 数据底座与分析 | 设备安全接入, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, AI诊断与运维助手, 对话式智能终端闭环, 全球统一运维与自动化处置 | 承接设备数据治理、时序数据沉淀和运维分析数据底座。 |
| 13 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承接告警、服务请求和现场服务工单。 |
| 14 | EMQX | EMQX | 设备接入与实时消息 | 设备安全接入, 规则引擎可与实时数据预处理, AI诊断与运维助手, 对话式智能终端闭环, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 | 提供智能终端 MQTT 接入、消息路由和设备事件通道。 |
| 15 | FlowMQ | FlowMQ | 设备接入与实时消息 | 规则引擎可与实时数据预处理, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 | 承担实时消息流、Kafka 生态集成和告警事件分发。 |
| 16 | Microsoft 365 Agents SDK | Microsoft 365 Agents SDK | AI 与智能体 | 了解用户意图, 自动回答 | 扩展自定义智能体能力，把问答、动作和业务系统集成到 agent 流程。 |
| 17 | Microsoft 365 Copilot | Microsoft 365 Copilot | AI 与智能体 | 客户服务, 决策制定 | 为业务和管理用户提供服务、决策和协作入口。 |
| 18 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | 了解用户意图, 自动回答, AI诊断与运维助手, 对话式智能终端闭环, 告警、工单与业务系统闭环 | 编排面向用户和运维人员的对话流程、插件动作和业务闭环。 |
| 19 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析 | 承接实时数据、湖仓分析和跨系统数据加工。 |
| 20 | Microsoft Security Copilot | Microsoft Security Copilt | 执行闭环与运营 | 全球统一运维与自动化处置 | 辅助安全运营、告警解释和自动化处置建议。 |
| 22 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承接人工确认、告警通知、协同处理和工单沟通。 |
| 23 | Power BI | Power BI | 执行闭环与运营 | 时序数据沉淀与运营分析 | 展示终端运营、异常趋势、服务质量和闭环执行指标。 |
| 24 | Azure Sentinel | Azure Sentinel | 支撑服务 |  |  |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Agent Service | AI 与智能体 |  | 客户服务, 决策制定 |
| Azure AI Bot Service | AI 与智能体 |  | 了解用户意图, 自动回答 |
| Azure AI Custom Vision | AI 与智能体 |  | 检测异常 |
| Azure AI Foundry | AI 与智能体 |  | 客户服务, 决策制定, 启用语音命令, 了解用户意图, 自动回答, 将文本转换为语音, AI诊断与运维助手, 对话式智能终端闭环, 自动化家庭运营, 全球统一运维与自动化处置 |
| Azure AI Language | 用户与终端 |  | 启用语音命令, 了解用户意图, 将文本转换为语音 |
| Azure AI Search | 数据底座与分析 |  | 自动回答 |
| Azure AI Speech | 用户与终端 |  | 对话式智能终端闭环 |
| Azure Digital Twins | 执行闭环与运营 |  | 自动化家庭运营 |
| Azure Machine Learning | AI 与智能体 |  | 检测异常 |
| Microsoft Sentinel | 执行闭环与运营 | Azure Sentinel / Microsoft Sentinel | 检测异常, 设备安全接入, 全球统一运维与自动化处置 |
| Azure IoT Operations | 设备接入与实时消息 | Azure loT Operations | 自动化家庭运营 |
| DataLayers | 数据底座与分析 |  | 设备安全接入, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, AI诊断与运维助手, 对话式智能终端闭环, 全球统一运维与自动化处置 |
| Dynamics 365 | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| EMQX | 设备接入与实时消息 |  | 设备安全接入, 规则引擎可与实时数据预处理, AI诊断与运维助手, 对话式智能终端闭环, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 |
| FlowMQ | 设备接入与实时消息 |  | 规则引擎可与实时数据预处理, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 |
| Microsoft 365 Agents SDK | AI 与智能体 |  | 了解用户意图, 自动回答 |
| Microsoft 365 Copilot | AI 与智能体 |  | 客户服务, 决策制定 |
| Microsoft Copilot Studio | AI 与智能体 |  | 了解用户意图, 自动回答, AI诊断与运维助手, 对话式智能终端闭环, 告警、工单与业务系统闭环 |
| Microsoft Fabric | 数据底座与分析 |  | 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析 |
| Microsoft Security Copilot | 执行闭环与运营 | Microsoft Security Copilt | 全球统一运维与自动化处置 |
| Microsoft Teams | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Power BI | 数据底座与分析 |  | 时序数据沉淀与运营分析 |
| Azure Sentinel | 执行闭环与运营 |  |  |

## 背景区域

- 用户与终端: Azure AI Speech, Azure AI Language
- 设备接入与实时消息: EMQX, FlowMQ, Azure IoT Operations
- 数据底座与分析: DataLayers, Microsoft Fabric, Power BI, Azure AI Search
- AI 与智能体: Azure AI Foundry, Azure AI Bot Service, Azure Machine Learning, Azure AI Custom Vision, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Microsoft 365 Copilot
- 执行闭环与运营: Azure Digital Twins, Dynamics 365, Microsoft Teams, Microsoft Sentinel, Azure Sentinel, Microsoft Security Copilot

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
| EMQX | Azure IoT Operations | 设备连接与边缘事件 | 支撑设备运营和控制通道。 |
| FlowMQ | DataLayers | 清洗后的时序事件 | 进入设备数据底座。 |
| DataLayers | Microsoft Fabric | 时序数据与分析数据 | 进入湖仓和实时分析。 |
| Microsoft Fabric | Azure AI Search | 产品文档、FAQ、故障知识 | 构建知识检索索引。 |
| Azure AI Search | Azure AI Foundry | 检索片段 | 为 RAG 回答和诊断提供依据。 |
| Microsoft Fabric | Azure Machine Learning | 特征与历史趋势 | 训练和部署异常检测模型。 |
| Azure Machine Learning | Azure AI Foundry | 异常结论与评分 | 辅助智能体诊断和决策。 |
| 智能终端设备 | Azure AI Custom Vision | 设备图像或状态截图 | 识别视觉类异常。 |
| Azure AI Custom Vision | Azure AI Foundry | 视觉异常结果 | 补充诊断上下文。 |
| Microsoft Fabric | Power BI | 运营指标 | 展示运营、服务质量和闭环执行指标。 |
| Azure AI Foundry | Azure AI Speech | 回答文本 | 把回答转成语音反馈。 |
| Azure AI Speech | 智能终端设备 | 语音反馈 | 向终端用户播报结果。 |
| Azure AI Foundry | Azure Digital Twins | 状态查询与控制意图 | 校验设备状态和可执行动作。 |
| Azure Digital Twins | Azure IoT Operations | 目标状态 | 进入设备运营执行链路。 |
| Azure AI Foundry | EMQX | 设备控制指令 | 发布允许自动执行的终端动作。 |
| Azure IoT Operations | 智能终端设备 | 执行命令与回执 | 完成边缘侧执行闭环。 |
| Azure AI Foundry | Dynamics 365 | 工单、告警摘要、处置建议 | 把人工处理事项转入业务系统。 |
| Dynamics 365 | Microsoft Teams | 协作通知 | 通知人工确认和协同处理。 |
| EMQX | Microsoft Sentinel | 接入日志与异常行为 | 集中监控设备安全事件。 |
| FlowMQ | Microsoft Sentinel | 告警事件 | 进入安全运营链路。 |
| Microsoft Sentinel | Microsoft Security Copilot | 安全告警与调查上下文 | 生成安全处置建议。 |
| Microsoft Security Copilot | Microsoft Copilot Studio | 安全响应建议 | 让对话式运维流程考虑安全风险。 |
| Microsoft Security Copilot | Azure AI Foundry | 风险上下文 | 约束高风险自动化动作。 |

## 原始 brief 边

| Source | Target | Data | Mode | Purpose |
|---|---|---|---|---|
| 智能终端用户 | 智能终端设备 | 语音命令 | voice interaction | 用户向智能终端提出请求。 |
| 智能终端设备 | 语音与语言理解 (Azure AI Speech, Azure AI Language) | 音频、文本、语言上下文 | speech-to-text / language understanding | 把语音转化为可分析意图。 |
| 智能终端设备 | 设备接入与消息流 (EMQX, FlowMQ, Azure IoT Operations) | 设备遥测、事件、日志、控制回执 | MQTT / streaming | 接入设备实时数据。 |
| 设备接入与消息流 (EMQX, FlowMQ, Azure IoT Operations) | 设备数据与时序底座 (DataLayers, Microsoft Fabric) | 清洗后的设备事件、时序数据 | stream processing / data ingestion | 沉淀设备数据并支撑治理。 |
| 设备数据与时序底座 (DataLayers, Microsoft Fabric) | 异常检测与运营分析 (Azure Machine Learning, Azure AI Custom Vision, Power BI) | 特征、历史趋势、视觉状态 | batch and real-time analytics | 检测异常并生成运营洞察。 |
| 知识检索 (Azure AI Search) | 智能体编排中枢 (Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Microsoft 365 Copilot) | 知识片段、FAQ、处理手册 | retrieval augmented generation | 为自动回答和诊断建议提供依据。 |
| 语音与语言理解 (Azure AI Speech, Azure AI Language) | 智能体编排中枢 (Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Microsoft 365 Copilot) | 意图、参数、上下文 | agent orchestration | 让智能体理解用户请求并选择下一步动作。 |
| 异常检测与运营分析 (Azure Machine Learning, Azure AI Custom Vision, Power BI) | 智能体编排中枢 (Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Microsoft 365 Copilot) | 异常结论、健康评分、运营指标 | AI decision context | 辅助智能体诊断和决策。 |
| 智能体编排中枢 (Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Microsoft 365 Copilot) | 智能终端设备 | 回答文本、语音反馈 | bot response / text-to-speech | 向用户解释结果。 |
| 智能体编排中枢 (Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Microsoft 365 Copilot) | 设备状态与控制模型 (Azure Digital Twins) | 设备状态查询、目标状态、控制意图 | digital twin API | 校验设备状态和可执行动作。 |
| 智能体编排中枢 (Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Microsoft 365 Copilot) | 设备接入与消息流 (EMQX, FlowMQ, Azure IoT Operations) | 设备控制指令 | command publish / MQTT | 执行允许自动化的终端动作。 |
| 智能体编排中枢 (Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Microsoft 365 Copilot) | 工单与协作闭环 (Dynamics 365, Microsoft Teams) | 工单、告警摘要、处置建议 | business connector / workflow | 把需要人工处理的问题转入业务闭环。 |
| 设备接入与消息流 (EMQX, FlowMQ, Azure IoT Operations) | 安全监控与统一运维 (Microsoft Sentinel, Azure Sentinel, Microsoft Security Copilot) | 安全事件、接入日志、异常行为 | security monitoring | 支撑安全运营和统一运维。 |
| 安全监控与统一运维 (Microsoft Sentinel, Azure Sentinel, Microsoft Security Copilot) | 智能体编排中枢 (Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Microsoft 365 Copilot) | 安全告警、调查结论、响应建议 | security investigation workflow | 让智能体在运维处置中考虑安全风险。 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|
| 设备接入安全边界 | 智能终端设备, EMQX, Azure IoT Operations, Microsoft Sentinel | 保护设备身份、连接、消息和命令通道。 |
| 数据治理边界 | DataLayers, Microsoft Fabric, Power BI | 管理设备数据、时序数据、分析数据和权限。 |
| AI 执行控制边界 | Azure AI Foundry, Microsoft Copilot Studio, Azure Digital Twins, Dynamics 365 | 限制高风险自动化动作，记录模型判断和执行结果。 |
| 安全运营边界 | Microsoft Sentinel, Azure Sentinel, Microsoft Security Copilot | 集中监控安全事件、告警调查和自动化处置。 |

## 名称修正记录

- Azure Sentinel / Microsoft Sentinel -> Microsoft Sentinel
- Azure loT Operations -> Azure IoT Operations
- Microsoft Security Copilt -> Microsoft Security Copilot

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 客户服务 | 1业务场景区 | 智能体 | Azure AI Foundry, Microsoft 365 Copilot, Agent Service | 作为智能终端升级的服务入口，支撑面向用户的问答、问题受理和服务建议。 |
| 决策制定 | 1业务场景区 | 智能体 | Microsoft 365 Copilot, Azure AI Foundry, Agent Service | 把设备状态、异常趋势和服务数据汇总为可解释的运营与处置决策。 |
| 启用语音命令 | 2输入感知区 | 语音识别 | Azure AI Foundry, Azure AI Language | 让终端接收自然语言命令，作为从听得懂到能执行的第一入口。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 确保终端身份、连接、消息和安全事件可管控。 |
| 规则引擎可与实时数据预处理 | 2输入感知区 | 设备接入与数据治理 | EMQX, FlowMQ, DataLayers, Microsoft Fabric | 在设备数据进入分析和智能体之前完成过滤、清洗、路由和规则判断。 |
| 了解用户意图 | 3理解分析区 | 交流 | Azure AI Bot Service, Azure AI Foundry, Azure AI Language, Microsoft Copilot Studio, Microsoft 365 Agents SDK | 把语音文本转化为可执行意图、参数和上下文。 |
| 检测异常 | 3理解分析区 | 数据和预测分析 | Azure Machine Learning, Azure Sentinel, Azure AI Custom Vision | 识别设备运行、视觉状态和安全事件中的异常，触发诊断或处置。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 沉淀设备时序数据，支撑趋势分析、服务评估和运营看板。 |
| 自动回答 | 4生成交互区 | 交流 | Azure AI Search, Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK | 结合知识库、设备状态和上下文生成可追溯的回答。 |
| 将文本转换为语音 | 4生成交互区 | 交流 | Azure AI Foundry, Azure AI Language | 把系统回答和执行结果转回自然语音，形成终端用户体验闭环。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 把异常、日志、时序数据和知识库汇总为诊断结论和处置建议。 |
| 对话式智能终端闭环 | 5执行闭环区 | 设备接入与数据治理 | DataLayers, Azure AI Foundry, Azure AI Speech, Microsoft Copilot Studio, EMQX | 通过对话确认意图并下发可控设备动作，完成端侧执行。 |
| 自动化家庭运营 | 5执行闭环区 | 导航与控制 | Azure AI Foundry, Azure Digital Twins, Azure IoT Operations | 将智能终端动作扩展到场景自动化和设备状态联动。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 把异常告警和用户问题流转到工单、协作和业务系统。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 支撑多区域设备的统一监控、安全运营和自动化处置。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。
