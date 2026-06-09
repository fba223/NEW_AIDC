# 技术架构图

## 生成摘要

- 方案标题：场景 2.3：全球设备运营指标体系
- 业务场景：全球设备运营指标体系
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-3/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-3/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 regeneration completed at 2026-06-08T10:02:43 and replaced fallback architecture.png.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | Agent Service | Agent Service | AI 与智能体 | 决策制定 | 支撑对应卡片能力在端到端运营闭环中的落地。 |
| 2 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 全球客户洞察与精细化运营, 决策制定, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 对话式智能终端闭环 | 编排诊断助手、智能体决策、知识增强推理和运营自动化能力。 |
| 3 | Azure AI Search | Azure AI Search | AI 与智能体 | 识别数据模式 | 检索设备日志、故障码、知识库和历史处置记录。 |
| 4 | Azure AI Speech | Azure AI Speech | 支撑服务 | 对话式智能终端闭环 | 支持对话式终端语音交互和语音控制入口。 |
| 5 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 实时异常检测与预测性维护, 识别数据模式 | 训练和部署异常检测、预测性维护、备件需求预测与模式识别模型。 |
| 6 | Copilot for Power BI | Copilot for Power BI | AI 与智能体 | 识别数据模式, 自然语言设备运营分析 | 支持用自然语言查询和解释运营指标。 |
| 7 | DataLayers | DataLayers | 数据底座与分析 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, 自然语言设备运营分析, AI诊断与运维助手, 全球统一运维与自动化处置, 对话式智能终端闭环 | 沉淀设备时序数据、指标数据集、设备上下文和历史运行记录。 |
| 8 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承接工单、服务流程、供应链和客户运营业务闭环。 |
| 9 | Dynamics 365 Supply Chain Management | Dynamics 365 Supply Chain Management | 执行闭环与运营 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化 | 承接备件、库存、采购和履约优化动作。 |
| 10 | EMQX | EMQX | 设备接入与实时消息 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环, 对话式智能终端闭环 | 作为全球 MQTT 设备接入、认证授权、Topic 治理和消息路由入口。 |
| 11 | FlowMQ | FlowMQ | 设备接入与实时消息 | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 | 提供 Kafka 兼容实时消息流，连接设备事件、AI 管道和业务系统。 |
| 12 | Microsoft 365 Copilot | Microsoft 365 Copilot | 支撑服务 | 决策制定 | 支撑对应卡片能力在端到端运营闭环中的落地。 |
| 13 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 | 构建面向运维人员和业务人员的对话式助手与业务系统动作。 |
| 14 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 全球备件、库存与履约优化, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 识别数据模式, 自然语言设备运营分析 | 承载实时/离线数据加工、治理、分析模型和企业数据平台集成。 |
| 15 | Microsoft Security Copilot | Microsoft Security Copilt | 执行闭环与运营 | 全球统一运维与自动化处置 | 辅助安全事件研判、风险解释和处置建议。 |
| 16 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 设备安全接入, 全球统一运维与自动化处置 | 监控接入安全、认证异常、风险事件和安全运营联动。 |
| 17 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承载告警通知、协同会商和处置结果同步。 |
| 18 | Power BI | Power BI | 执行闭环与运营 | 时序数据沉淀与运营分析, 自然语言设备运营分析 | 展示全球设备运营指标、异常趋势、备件风险和服务绩效看板。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Agent Service | AI 与智能体 |  | 决策制定 |
| Azure AI Foundry | AI 与智能体 |  | 全球客户洞察与精细化运营, 决策制定, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 对话式智能终端闭环 |
| Azure AI Search | AI 与智能体 |  | 识别数据模式 |
| Azure AI Speech | 支撑服务 |  | 对话式智能终端闭环 |
| Azure Machine Learning | AI 与智能体 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 实时异常检测与预测性维护, 识别数据模式 |
| Copilot for Power BI | AI 与智能体 |  | 识别数据模式, 自然语言设备运营分析 |
| DataLayers | 数据底座与分析 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, 自然语言设备运营分析, AI诊断与运维助手, 全球统一运维与自动化处置, 对话式智能终端闭环 |
| Dynamics 365 | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Dynamics 365 Supply Chain Management | 执行闭环与运营 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化 |
| EMQX | 设备接入与实时消息 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| FlowMQ | 设备接入与实时消息 |  | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 |
| Microsoft 365 Copilot | 支撑服务 |  | 决策制定 |
| Microsoft Copilot Studio | AI 与智能体 |  | AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| Microsoft Fabric | 数据底座与分析 |  | 全球备件、库存与履约优化, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 识别数据模式, 自然语言设备运营分析 |
| Microsoft Security Copilot | 执行闭环与运营 | Microsoft Security Copilt | 全球统一运维与自动化处置 |
| Microsoft Sentinel | 执行闭环与运营 |  | 设备安全接入, 全球统一运维与自动化处置 |
| Microsoft Teams | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Power BI | 执行闭环与运营 |  | 时序数据沉淀与运营分析, 自然语言设备运营分析 |

## 背景区域

- AI 与智能体: Agent Service, Azure AI Foundry, Azure AI Search, Azure Machine Learning, Copilot for Power BI, Microsoft Copilot Studio
- 支撑服务: Azure AI Speech, Microsoft 365 Copilot
- 数据底座与分析: DataLayers, Microsoft Fabric
- 执行闭环与运营: Dynamics 365, Dynamics 365 Supply Chain Management, Microsoft Security Copilot, Microsoft Sentinel, Microsoft Teams, Power BI
- 设备接入与实时消息: EMQX, FlowMQ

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
| Microsoft Sentinel | Microsoft Security Copilot | 安全告警与调查上下文 | 生成安全处置建议。 |
| Microsoft Security Copilot | Microsoft Copilot Studio | 安全响应建议 | 让对话式运维流程考虑安全风险。 |
| Microsoft Security Copilot | Azure AI Foundry | 风险上下文 | 约束高风险自动化动作。 |

## 原始 brief 边

| Source | Target | Data | Mode | Purpose |
|---|---|---|---|---|
| 全球设备与智能终端 (EMQX) | EMQX (EMQX) | telemetry/status/event/error_code |  | 安全接入全球设备遥测与事件。 |
| EMQX (EMQX) | FlowMQ (FlowMQ) | normalized_device_events |  | 将治理后的设备消息送入实时消息流。 |
| EMQX (EMQX) | DataLayers (DataLayers) | time_series_telemetry |  | 沉淀原始与标准化时序数据。 |
| FlowMQ (FlowMQ) | Microsoft Fabric (Microsoft Fabric) | streaming_events |  | 进入企业实时计算、治理和特征工程。 |
| Microsoft Fabric (Microsoft Fabric) | DataLayers (DataLayers) | curated_metrics/features |  | 形成运营指标、特征和历史数据集。 |
| DataLayers (DataLayers) | Azure Machine Learning (Azure Machine Learning) | time_series_features |  | 训练和运行异常检测、预测维护与需求预测。 |
| Microsoft Fabric (Microsoft Fabric) | Azure Machine Learning (Azure Machine Learning) | feature_tables |  | 提供跨业务数据和模型特征。 |
| DataLayers (DataLayers) | Power BI / Copilot for Power BI (Power BI, Copilot for Power BI) | metrics_dataset |  | 展示全球运营看板和 KPI。 |
| Power BI / Copilot for Power BI (Power BI, Copilot for Power BI) | Microsoft Copilot Studio (Microsoft Copilot Studio) | natural_language_question and metric_context |  | 支持自然语言运营分析和多轮追问。 |
| DataLayers (DataLayers) | Azure AI Search (Azure AI Search) | logs/error_codes/work_orders/knowledge |  | 构建诊断助手的检索增强上下文。 |
| Azure AI Search (Azure AI Search) | Azure AI Foundry (Azure AI Foundry) | retrieved_context |  | 增强诊断、归因和处置建议。 |
| Azure Machine Learning (Azure Machine Learning) | Azure AI Foundry (Azure AI Foundry) | anomaly_score/prediction/pattern |  | 把模型结果交给智能体进行解释和行动规划。 |
| Azure AI Foundry (Azure AI Foundry) | Microsoft Copilot Studio (Microsoft Copilot Studio) | diagnosis/recommendation/action_plan |  | 向运维人员提供助手交互和审批入口。 |
| Microsoft Sentinel (Microsoft Sentinel, Microsoft Security Copilot) | Azure AI Foundry (Azure AI Foundry) | security_incident/risk_signal |  | 把安全风险纳入运维诊断和处置策略。 |
| Microsoft Copilot Studio (Microsoft Copilot Studio) | Dynamics 365 / Supply Chain Management (Dynamics 365, Dynamics 365 Supply Chain Management) | work_order/service_case/inventory_request |  | 创建工单、服务案例和备件履约动作。 |
| Microsoft Copilot Studio (Microsoft Copilot Studio) | Microsoft Teams (Microsoft Teams) | alert/approval/summary |  | 通知相关团队并协同审批。 |
| Dynamics 365 / Supply Chain Management (Dynamics 365, Dynamics 365 Supply Chain Management) | FlowMQ (FlowMQ) | work_order_status/action_result |  | 将工单和业务处置结果回写消息流。 |
| Microsoft Copilot Studio (Microsoft Copilot Studio) | 对话式智能终端 (Azure AI Speech, Microsoft Copilot Studio, EMQX) | voice/text command |  | 支持对话式终端交互。 |
| 对话式智能终端 (Azure AI Speech, Microsoft Copilot Studio, EMQX) | EMQX (EMQX) | control_command/status_query |  | 下发控制指令并查询设备状态，形成闭环。 |
| FlowMQ (FlowMQ) | EMQX (EMQX) | control_command/work_order_feedback |  | 反馈回路：工单/控制指令回写至消息流并回到设备通道。 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|

## 名称修正记录

- Microsoft Security Copilt -> Microsoft Security Copilot

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 全球客户洞察与精细化运营 | 1业务场景区 | 时序数据与AI数据底座 | Azure Machine Learning, Azure AI Foundry, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 定义全球设备运营指标体系的客户经营目标，将活跃度、故障频率、地域分布与售后记录转化为可运营指标。 |
| 全球备件、库存与履约优化 | 1业务场景区 | 时序数据与AI数据底座 | Microsoft Fabric, Azure Machine Learning, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 将设备故障和区域维修负载映射到备件预测、库存缺口和履约计划，连接运营指标与供应链行动。 |
| 决策制定 | 1业务场景区 | 智能体 | Microsoft 365 Copilot, Azure AI Foundry, Agent Service | 为运营团队提供基于上下文和自然语言指令的智能体决策能力，支撑自动处置策略选择。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 通过 MQTT、TLS、认证授权、ACL 与连接治理统一接入全球设备遥测。 |
| Topic、Schema与设备数据规范治理 | 2输入感知区 | 设备接入与数据治理 | Microsoft Fabric, DataLayers, EMQX | 治理 Topic、Schema、设备模型和字段口径，确保跨区域、跨型号指标可比。 |
| 规则引擎可与实时数据预处理 | 2输入感知区 | 设备接入与数据治理 | EMQX, FlowMQ, DataLayers, Microsoft Fabric | 在消息入口执行过滤、富化、路由和规则处理，沉淀可消费的实时数据流。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 承载设备时序数据、运营宽表和指标聚合，形成全球运营分析底座。 |
| 实时异常检测与预测性维护 | 3理解分析区 | 时序数据与AI数据底座 | Azure Machine Learning, DataLayers, Azure AI Foundry, FlowMQ, EMQX | 对遥测和故障码进行实时异常检测、预测性维护评分和告警触发。 |
| 识别数据模式 | 3理解分析区 | 数据和预测分析 | Microsoft Fabric, Copilot for Power BI, Azure Machine Learning, Azure AI Search | 发现跨区域、型号、批次和使用行为中的模式，为运营指标解释和优化提供依据。 |
| 自然语言设备运营分析 | 4生成交互区 | 时序数据与AI数据底座 | Copilot for Power BI, Power BI, Microsoft Fabric, DataLayers | 让业务和运维人员用自然语言查询设备健康、区域异常、库存风险和服务趋势。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 结合设备上下文、日志、知识检索和模型推理生成诊断建议及处置步骤。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 承载统一运维看板、告警编排、自动化处置和安全协同。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 把异常、预测结果和处置建议转成工单、通知和业务系统动作，并将结果回写消息流。 |
| 对话式智能终端闭环 | 5执行闭环区 | 设备接入与数据治理 | DataLayers, Azure AI Foundry, Azure AI Speech, Microsoft Copilot Studio, EMQX | 通过对话式交互向设备或终端发起控制指令、状态查询和自动化闭环。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。


## Image2 Regeneration

- status: image2_replaced
- generated_at: 2026-06-08T10:02:43
- requested_size: 1792x1008
- image_size: 1792x1008
- deck_media_replaced: ppt/media/image1.png
