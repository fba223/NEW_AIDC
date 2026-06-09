# 技术架构图

## 生成摘要

- 方案标题：场景 1.3：多语言智能客服与售后知识助手
- 业务场景：多语言智能客服与售后知识助手
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-3/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-3/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 regeneration completed at 2026-06-08T09:54:02 and replaced fallback architecture.png.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | Agent Service | Agent Service | 支撑服务 | 客户服务 | 支撑客户服务场景中的智能体生命周期与任务分派。 |
| 2 | Azure AI Bot Service | Azure AI Bot Service | AI 与智能体 | 了解用户意图, 自动回答 | 提供客服机器人会话承载和渠道接入能力。 |
| 3 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 客户服务, 设备日志、故障码与AI数据检索, 了解用户意图, 汇总文本, 翻译文本, 自动回答, AI诊断与运维助手, 对话式智能终端闭环 | 承载多语言客服智能体、意图理解、知识问答和运维助手编排。 |
| 4 | Azure AI Language | Azure AI Language | AI 与智能体 | 了解用户意图, 汇总文本 | 完成用户意图、文本摘要、语言理解和多语言处理。 |
| 5 | Azure AI Search | Azure AI Search | AI 与智能体 | 设备日志、故障码与AI数据检索, 自动回答 | 对产品手册、FAQ、工单和售后经验建立知识检索索引。 |
| 6 | Azure AI Speech | Azure AI Speech | AI 与智能体 | 对话式智能终端闭环 | 支持对话式智能终端的语音交互输入输出。 |
| 7 | Azure AI Translator | Azure AI Translator | AI 与智能体 | 翻译文本 | 实现跨语言文本翻译，复用国内售后知识服务海外客户。 |
| 8 | DataLayers | DataLayers | 设备接入与实时消息 | 设备安全接入, 规则引擎可与实时数据预处理, 设备日志、故障码与AI数据检索, 时序数据沉淀与运营分析, AI诊断与运维助手, 对话式智能终端闭环 | 沉淀设备日志、故障码、售后经验和时序数据，形成可检索数据底座。 |
| 9 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承载客户、工单、服务流程和业务系统闭环。 |
| 10 | EMQX | EMQX | 设备接入与实时消息 | 设备安全接入, 规则引擎可与实时数据预处理, AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 | 连接海外设备、客服系统和消息主题，承载实时消息流。 |
| 11 | FlowMQ | FlowMQ | 设备接入与实时消息 | 规则引擎可与实时数据预处理, 告警、工单与业务系统闭环 | 提供 Kafka 生态实时流集成和告警/工单回写通道。 |
| 12 | Microsoft 365 Agents SDK | Microsoft 365 Agents SDK | AI 与智能体 | 了解用户意图, 汇总文本, 自动回答 | 扩展客服智能体能力并接入企业应用上下文。 |
| 13 | Microsoft 365 Copilot | Microsoft 365 Copilot | AI 与智能体 | 客户服务 | 为客服、售后和运营团队提供办公侧知识复用与协同入口。 |
| 14 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | 了解用户意图, 汇总文本, 翻译文本, 自动回答, AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 | 构建多语言客服 Copilot、自动回答和工单处置流程。 |
| 15 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析 | 汇聚消息流、工单和知识数据，支持分析与治理。 |
| 16 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 设备安全接入 | 监控设备接入与消息流风险，支持安全告警闭环。 |
| 17 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 作为工单告警、升级协同和人工接管通知通道。 |
| 18 | Microsoft Teams Premium | Microsoft Teams Premium | AI 与智能体 | 汇总文本, 翻译文本 | 支持服务团队会议、知识沉淀和复杂问题升级协同。 |
| 19 | Power BI | Power BI | 数据底座与分析 | 时序数据沉淀与运营分析 | 支撑多语言客服与售后知识助手中的相关能力。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Agent Service | 支撑服务 |  | 客户服务 |
| Azure AI Bot Service | AI 与智能体 |  | 了解用户意图, 自动回答 |
| Azure AI Foundry | AI 与智能体 |  | 客户服务, 设备日志、故障码与AI数据检索, 了解用户意图, 汇总文本, 翻译文本, 自动回答, AI诊断与运维助手, 对话式智能终端闭环 |
| Azure AI Language | AI 与智能体 |  | 了解用户意图, 汇总文本 |
| Azure AI Search | AI 与智能体 |  | 设备日志、故障码与AI数据检索, 自动回答 |
| Azure AI Speech | AI 与智能体 |  | 对话式智能终端闭环 |
| Azure AI Translator | AI 与智能体 |  | 翻译文本 |
| DataLayers | 设备接入与实时消息 |  | 设备安全接入, 规则引擎可与实时数据预处理, 设备日志、故障码与AI数据检索, 时序数据沉淀与运营分析, AI诊断与运维助手, 对话式智能终端闭环 |
| Dynamics 365 | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| EMQX | 设备接入与实时消息 |  | 设备安全接入, 规则引擎可与实时数据预处理, AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| FlowMQ | 设备接入与实时消息 |  | 规则引擎可与实时数据预处理, 告警、工单与业务系统闭环 |
| Microsoft 365 Agents SDK | AI 与智能体 |  | 了解用户意图, 汇总文本, 自动回答 |
| Microsoft 365 Copilot | AI 与智能体 |  | 客户服务 |
| Microsoft Copilot Studio | AI 与智能体 |  | 了解用户意图, 汇总文本, 翻译文本, 自动回答, AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| Microsoft Fabric | 数据底座与分析 |  | 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析 |
| Microsoft Sentinel | 执行闭环与运营 |  | 设备安全接入 |
| Microsoft Teams | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Microsoft Teams Premium | AI 与智能体 |  | 汇总文本, 翻译文本 |
| Power BI | 数据底座与分析 |  | 时序数据沉淀与运营分析 |

## 背景区域

- 支撑服务: Agent Service
- AI 与智能体: Azure AI Bot Service, Azure AI Foundry, Azure AI Language, Azure AI Search, Azure AI Speech, Azure AI Translator, Microsoft 365 Agents SDK, Microsoft 365 Copilot, Microsoft Copilot Studio, Microsoft Teams Premium
- 设备接入与实时消息: DataLayers, EMQX, FlowMQ
- 执行闭环与运营: Dynamics 365, Microsoft Sentinel, Microsoft Teams
- 数据底座与分析: Microsoft Fabric, Power BI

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
| Microsoft Fabric | Power BI | 运营指标 | 展示运营、服务质量和闭环执行指标。 |
| Azure AI Foundry | Azure AI Speech | 回答文本 | 把回答转成语音反馈。 |
| Azure AI Speech | 智能终端设备 | 语音反馈 | 向终端用户播报结果。 |
| Azure AI Foundry | EMQX | 设备控制指令 | 发布允许自动执行的终端动作。 |
| Azure AI Foundry | Dynamics 365 | 工单、告警摘要、处置建议 | 把人工处理事项转入业务系统。 |
| Dynamics 365 | Microsoft Teams | 协作通知 | 通知人工确认和协同处理。 |
| EMQX | Microsoft Sentinel | 接入日志与异常行为 | 集中监控设备安全事件。 |
| FlowMQ | Microsoft Sentinel | 告警事件 | 进入安全运营链路。 |

## 原始 brief 边

| Source | Target | Data | Mode | Purpose |
|---|---|---|---|---|
| 出海设备与终端 | EMQX | 设备遥测、故障码、对话事件 | MQTT/消息主题 | 安全接入海外设备数据 |
| EMQX | FlowMQ | 预处理事件与告警主题 | Kafka-compatible streaming | 实时流转客服和运维事件 |
| FlowMQ | DataLayers | 日志、故障码、工单事件 | 流式写入 | 沉淀售后知识和时序数据 |
| DataLayers | Microsoft Fabric | 时序数据、服务运营指标 | 数据集成/湖仓分析 | 运营分析与质量度量 |
| DataLayers | Azure AI Search | 手册、FAQ、工单摘要、故障码知识 | 索引同步 | 构建可检索知识底座 |
| 海外客户/客服坐席 | Azure AI Bot Service | 多语言咨询文本或语音转写 | Web/APP/客服渠道 | 接入客户问题 |
| Azure AI Bot Service | Azure AI Language / Translator | 用户问题文本 | API 调用 | 识别意图、摘要和翻译 |
| Azure AI Language / Translator | Azure AI Foundry | 意图、语言、上下文 | Agent orchestration | 生成回答或诊断任务 |
| Azure AI Foundry | Azure AI Search | 检索查询 | RAG 检索 | 引用产品手册、FAQ 与工单经验 |
| Azure AI Foundry | Microsoft Copilot Studio | 答案、诊断建议、操作建议 | Copilot action/plugin | 向客服与客户交互输出 |
| Microsoft Copilot Studio | Dynamics 365 | 工单创建、状态更新、客户记录 | 业务连接器/API | 执行业务闭环 |
| Dynamics 365 | FlowMQ | 工单状态、告警处置结果 | 事件回写 | 按反馈回路回写至消息流 |
| Microsoft Copilot Studio | Microsoft Teams / Teams Premium | 升级通知、专家协作摘要 | Teams 消息/会议 | 人工接管和服务协同 |
| EMQX | Microsoft Sentinel | 接入审计、异常连接、告警 | 日志/安全事件 | 安全运营与风险治理 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 客户服务 | 1业务场景区 | 智能体 | Azure AI Foundry, Microsoft 365 Copilot, Agent Service | 定义多语言智能客服与售后知识助手的业务入口和目标用户。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 保障海外设备、客户终端和服务数据进入知识底座前的可信接入。 |
| 规则引擎可与实时数据预处理 | 2输入感知区 | 设备接入与数据治理 | EMQX, FlowMQ, DataLayers, Microsoft Fabric | 在消息流中完成规则过滤、字段标准化和客服事件预处理。 |
| 设备日志、故障码与AI数据检索 | 2输入感知区 | 时序数据与AI数据底座 | Azure AI Foundry, DataLayers, Azure AI Search | 把设备日志、故障码和售后经验转成可检索知识。 |
| 了解用户意图 | 3理解分析区 | 交流 | Azure AI Bot Service, Azure AI Foundry, Azure AI Language, Microsoft Copilot Studio, Microsoft 365 Agents SDK | 识别客户问题意图、语言和售后上下文。 |
| 汇总文本 | 3理解分析区 | 文本处理 | Azure AI Language, Azure AI Foundry, Microsoft Copilot Studio, Microsoft Teams Premium, Microsoft 365 Agents SDK | 将 FAQ、工单、手册和历史对话摘要成可复用知识条目。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 分析设备状态和售后趋势，辅助客服与运维判断。 |
| 翻译文本 | 4生成交互区 | 文本处理 | Microsoft Copilot Studio, Azure AI Foundry, Azure AI Translator, Microsoft Teams Premium | 支持国内售后知识向海外多语言服务复用。 |
| 自动回答 | 4生成交互区 | 交流 | Azure AI Search, Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK | 基于检索增强和上下文生成客户可用答案。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 结合设备数据和知识库给出诊断建议。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 把告警和工单结果回写消息流、Dynamics 365 和 Teams。 |
| 对话式智能终端闭环 | 5执行闭环区 | 设备接入与数据治理 | DataLayers, Azure AI Foundry, Azure AI Speech, Microsoft Copilot Studio, EMQX | 支持终端侧语音/对话反馈和闭环执行。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。


## Image2 Regeneration

- status: image2_replaced
- generated_at: 2026-06-08T09:54:02
- requested_size: 1792x1008
- image_size: 1792x1008
- deck_media_replaced: ppt/media/image1.png
