# 技术架构图

## 生成摘要

- 方案标题：场景 1.2：设备故障自助与预测性维护
- 业务场景：设备故障自助与预测性维护
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-2/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-2/artifacts/architecture_prompt.txt`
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
| 1 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 实时异常检测与预测性维护 | 训练异常检测、故障预测、备件需求预测模型，并输出风险评分。 |
| 2 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 全球客户洞察与精细化运营, 流程优化, 设备日志、故障码与AI数据检索, 实时异常检测与预测性维护, AI诊断与运维助手, 对话式智能终端闭环 | 编排诊断助手、RAG、智能体与生成式故障解释能力。 |
| 3 | DataLayers | DataLayers | 数据底座与分析 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, 设备日志、故障码与AI数据检索, 实时异常检测与预测性维护, 时序数据沉淀与运营分析, AI诊断与运维助手, 自然语言设备运营分析, 对话式智能终端闭环 | 承载设备时序数据、日志、故障码、知识检索索引与冷热数据分层。 |
| 4 | EMQX | EMQX | 设备接入与实时消息 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, Kafka实时数据流, 实时异常检测与预测性维护, AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 | 统一接入设备 MQTT 遥测、事件、告警和控制回执。 |
| 5 | Dynamics 365 Supply Chain Management | Dynamics 365 Supply Chain Management | 执行闭环与运营 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化 | 承设备件需求、库存、履约和维修资源计划。 |
| 6 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 全球备件、库存与履约优化, Kafka实时数据流, 时序数据沉淀与运营分析, 自然语言设备运营分析 | 汇聚实时流和历史数据，提供湖仓、语义模型和分析基础。 |
| 7 | Microsoft 365 Copilot | Microsoft 365 Copilot | AI 与智能体 | 流程优化 | 帮助运营和管理人员通过办公入口获取流程建议与汇总。 |
| 8 | Agent Service | Agent Service | AI 与智能体 | 流程优化 | 承载跨系统任务分解、调度和流程优化智能体。 |
| 9 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 设备安全接入 | 监控接入安全、认证异常、ACL 风险和安全事件。 |
| 10 | Azure AI Search | Azure AI Search | AI 与智能体 | 设备日志、故障码与AI数据检索 | 提供文档、维修记录、FAQ、工单和故障码的检索与向量召回。 |
| 11 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | Kafka实时数据流, 告警、工单与业务系统闭环 | 承接客服、工单、售后和业务系统闭环。 |
| 12 | FlowMQ | FlowMQ | 设备接入与实时消息 | Kafka实时数据流, 实时异常检测与预测性维护, 告警、工单与业务系统闭环 | 将 MQTT 设备事件转换为 Kafka 主题流，解耦实时消费。 |
| 13 | Power BI | Power BI | 执行闭环与运营 | 时序数据沉淀与运营分析, 自然语言设备运营分析 | 提供设备健康、故障率、库存和运营指标看板。 |
| 14 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 | 构建面向运维、客服和设备控制的对话式助手。 |
| 15 | Copilot for Power BI | Copilot for Power BI | AI 与智能体 | 自然语言设备运营分析 | 支持自然语言查询运营指标和异常趋势。 |
| 16 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承接告警通知、协作处理和工单升级。 |
| 17 | Azure AI Speech | Azure AI Speech | AI 与智能体 | 对话式智能终端闭环 | 支持语音入口、语音指令和设备交互闭环。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Azure Machine Learning | AI 与智能体 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 实时异常检测与预测性维护 |
| Azure AI Foundry | AI 与智能体 |  | 全球客户洞察与精细化运营, 流程优化, 设备日志、故障码与AI数据检索, 实时异常检测与预测性维护, AI诊断与运维助手, 对话式智能终端闭环 |
| DataLayers | 数据底座与分析 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, 设备日志、故障码与AI数据检索, 实时异常检测与预测性维护, 时序数据沉淀与运营分析, AI诊断与运维助手, 自然语言设备运营分析, 对话式智能终端闭环 |
| EMQX | 设备接入与实时消息 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, Kafka实时数据流, 实时异常检测与预测性维护, AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| Dynamics 365 Supply Chain Management | 执行闭环与运营 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化 |
| Microsoft Fabric | 数据底座与分析 |  | 全球备件、库存与履约优化, Kafka实时数据流, 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Microsoft 365 Copilot | AI 与智能体 |  | 流程优化 |
| Agent Service | AI 与智能体 |  | 流程优化 |
| Microsoft Sentinel | 执行闭环与运营 |  | 设备安全接入 |
| Azure AI Search | AI 与智能体 |  | 设备日志、故障码与AI数据检索 |
| Dynamics 365 | 执行闭环与运营 |  | Kafka实时数据流, 告警、工单与业务系统闭环 |
| FlowMQ | 设备接入与实时消息 |  | Kafka实时数据流, 实时异常检测与预测性维护, 告警、工单与业务系统闭环 |
| Power BI | 执行闭环与运营 |  | 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Microsoft Copilot Studio | AI 与智能体 |  | AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| Copilot for Power BI | AI 与智能体 |  | 自然语言设备运营分析 |
| Microsoft Teams | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Azure AI Speech | AI 与智能体 |  | 对话式智能终端闭环 |

## 背景区域

- AI 与智能体: Azure Machine Learning, Azure AI Foundry, Microsoft 365 Copilot, Agent Service, Azure AI Search, Microsoft Copilot Studio, Copilot for Power BI, Azure AI Speech
- 数据底座与分析: DataLayers, Microsoft Fabric
- 设备接入与实时消息: EMQX, FlowMQ
- 执行闭环与运营: Dynamics 365 Supply Chain Management, Microsoft Sentinel, Dynamics 365, Power BI, Microsoft Teams

## 展开的技术调用链路

| Source | Target | Data / Call | Purpose |
|---|---|---|---|
| 智能终端用户 | 智能终端设备 | 语音命令 | 用户向智能终端提出请求。 |
| 智能终端设备 | Azure AI Speech | 音频流 | 语音输入转写。 |
| Microsoft Copilot Studio | Azure AI Foundry | 任务与工具调用 | 调用模型、智能体和推理链路。 |
| Microsoft 365 Copilot | Agent Service | 业务用户请求 | 承载客户服务和决策制定入口。 |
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
| Azure AI Foundry | Dynamics 365 | 工单、告警摘要、处置建议 | 把人工处理事项转入业务系统。 |
| Dynamics 365 | Microsoft Teams | 协作通知 | 通知人工确认和协同处理。 |
| EMQX | Microsoft Sentinel | 接入日志与异常行为 | 集中监控设备安全事件。 |
| FlowMQ | Microsoft Sentinel | 告警事件 | 进入安全运营链路。 |

## 原始 brief 边

| Source | Target | Data | Mode | Purpose |
|---|---|---|---|---|
| 全球设备与传感器 | EMQX | 遥测、状态、事件、错误码、控制回执 | MQTT over TLS, Topic/ACL | 安全接入和设备数据统一入口 |
| EMQX | Microsoft Sentinel | 认证失败、异常连接、ACL 事件 | 安全日志/事件集成 | 接入安全审计与风险监控 |
| EMQX | FlowMQ | 遥测流、告警流、业务事件 | MQTT to Kafka bridge | 形成实时 Kafka 主题流 |
| FlowMQ | Microsoft Fabric | Kafka 主题数据 | 实时流式摄取 | 进入湖仓和实时分析链路 |
| EMQX | DataLayers | 热时序数据、设备日志、故障码 | 流式写入/批量同步 | 沉淀设备历史和查询底座 |
| DataLayers | Azure AI Search | 维修记录、FAQ、手册、工单、日志片段 | 全文检索与向量索引 | 支撑 RAG 与相似故障召回 |
| DataLayers | Azure Machine Learning | 历史时序、错误码、维修标签、设备画像 | 特征管道/模型训练 | 训练异常检测和故障预测模型 |
| Azure Machine Learning | Azure AI Foundry | 风险评分、异常原因、模型结果 | 模型服务调用 | 纳入诊断智能体推理上下文 |
| Azure AI Search | Azure AI Foundry | 知识片段、相似案例、处理建议 | RAG 检索增强 | 生成可解释诊断建议 |
| Azure AI Foundry | Microsoft Copilot Studio | 诊断摘要、推荐动作、问答能力 | Copilot/Agent 编排 | 提供运维和客服对话入口 |
| Azure AI Speech | Microsoft Copilot Studio | 语音指令文本和交互内容 | 语音转文本/对话集成 | 支持对话式智能终端控制 |
| Microsoft Fabric | Power BI | 运营指标、区域故障率、库存趋势 | 语义模型/报表 | 形成设备健康与经营看板 |
| Power BI | Copilot for Power BI | BI 语义模型和指标 | 自然语言分析 | 支持业务人员自然语言查询 |
| Microsoft Copilot Studio | Dynamics 365 | 告警、诊断建议、工单创建请求 | API/业务连接器 | 自动创建和更新售后工单 |
| Dynamics 365 | Microsoft Teams | 工单升级、协作通知、处理状态 | 协作通知/工作流 | 推动客服和维修团队协作 |
| Dynamics 365 | Dynamics 365 Supply Chain Management | 备件需求、区域故障趋势、履约优先级 | 业务系统集成 | 联动备件、库存和服务资源规划 |
| Dynamics 365 | FlowMQ | 工单状态、处理结果、维修反馈 | 事件回写/Kafka 主题 | 将闭环结果回写至消息流 |
| Microsoft Copilot Studio | EMQX | 经授权的控制指令 | Topic 下发/ACL 校验 | 在权限校验后执行设备控制动作 |
| EMQX | DataLayers | 执行回执、失败原因、用户体验事件 | 事件流写入 | 沉淀闭环反馈用于优化模型和知识库 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 全球客户洞察与精细化运营 | 1业务场景区 | 时序数据与AI数据底座 | Azure Machine Learning, Azure AI Foundry, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 把设备行为和售后数据转化为客户运营与服务策略输入。 |
| 全球备件、库存与履约优化 | 1业务场景区 | 时序数据与AI数据底座 | Microsoft Fabric, Azure Machine Learning, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 根据故障趋势联动备件、库存和维修资源计划。 |
| 流程优化 | 1业务场景区 | 智能体 | Azure AI Foundry, Microsoft 365 Copilot, Agent Service | 用智能体协调预测、诊断、工单、通知和履约任务。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 提供设备遥测、状态、事件和错误码的安全统一入口。 |
| 设备日志、故障码与AI数据检索 | 2输入感知区 | 时序数据与AI数据底座 | Azure AI Foundry, DataLayers, Azure AI Search | 把日志、手册、FAQ 和工单变成诊断助手可检索知识。 |
| Kafka实时数据流 | 2输入感知区 | Kafka与实时消息流 | Microsoft Fabric, Dynamics 365, EMQX, FlowMQ | 将设备流、告警流和工单流解耦为实时消息主题。 |
| 实时异常检测与预测性维护 | 3理解分析区 | 时序数据与AI数据底座 | Azure Machine Learning, DataLayers, Azure AI Foundry, FlowMQ, EMQX | 识别异常模式、预测故障风险并生成告警分级。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 沉淀设备健康、故障和运营指标，支撑分析与模型。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 将模型、知识库和上下文转化为故障解释与处理建议。 |
| 自然语言设备运营分析 | 4生成交互区 | 时序数据与AI数据底座 | Copilot for Power BI, Power BI, Microsoft Fabric, DataLayers | 让运维和业务人员用自然语言查询设备健康和故障趋势。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 把异常事件转成工单、协作和供应链动作，并回写消息流。 |
| 对话式智能终端闭环 | 5执行闭环区 | 设备接入与数据治理 | DataLayers, Azure AI Foundry, Azure AI Speech, Microsoft Copilot Studio, EMQX | 连接语音/对话、权限校验、指令下发和执行回执。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。
