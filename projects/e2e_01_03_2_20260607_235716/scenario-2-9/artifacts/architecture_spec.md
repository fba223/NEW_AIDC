# 技术架构图

## 生成摘要

- 方案标题：场景 2.9：全球统一运维与自动化处置
- 业务场景：全球统一运维与自动化处置
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-9/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-9/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 regeneration completed at 2026-06-08T10:10:51 and replaced fallback architecture.png.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | Microsoft 365 Copilot | Microsoft 365 Copilot | AI 与智能体 | 安全运营, 流程优化 | 面向运维、安全和管理人员提供协同式智能体入口。 |
| 2 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 安全运营, 流程优化, 预测风险或欺诈, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置 | 编排根因分析、诊断助手、处置建议和智能体工作流。 |
| 3 | Microsoft Security Copilot | Microsoft Security Copilot | 执行闭环与运营 | 安全运营, loT接入安全审计与风险治理, 全球统一运维与自动化处置 | 生成安全事件摘要、影响范围、根因线索和处置建议。 |
| 4 | Agent Service | Agent Service | AI 与智能体 | 安全运营, 流程优化 | 承载流程优化和安全运营场景中的任务分派、调度与自动化协同。 |
| 5 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 预测风险或欺诈, 跨域集群与主题级数据互通, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 自然语言设备运营分析 | 汇聚跨区域聚合数据，支持湖仓分析、运营指标建模和特征工程。 |
| 6 | Azure Sentinel | Azure Sentinel | 执行闭环与运营 | 预测风险或欺诈 | 作为安全监控与威胁检测能力纳入风险预测场景。 |
| 7 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 预测风险或欺诈, 实时异常检测与预测性维护 | 训练和运行异常检测、预测性维护和风险评分模型。 |
| 8 | Dynamics 365 Fraud Protection | Dynamics 365 Fraud Protection | 执行闭环与运营 | 预测风险或欺诈 | 为风险或欺诈预测提供业务风险防护能力。 |
| 9 | DataLayers | DataLayers | 数据底座与分析 | 设备安全接入, 跨域集群与主题级数据互通, 规则引擎可与实时数据预处理, loT接入安全审计与风险治理, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置 | 沉淀设备时序数据、日志、告警和运营指标，支撑分析、追溯和 AI 上下文。 |
| 10 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 设备安全接入, 跨域集群与主题级数据互通, loT接入安全审计与风险治理, 全球统一运维与自动化处置 | 集中监控接入日志、告警、认证失败、桥接失败和安全事件。 |
| 11 | EMQX | EMQX | 设备接入与实时消息 | 设备安全接入, 跨域集群与主题级数据互通, 规则引擎可与实时数据预处理, loT接入安全审计与风险治理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 | 承载多区域 MQTT 设备接入、Topic 治理、规则引擎、跨域集群互通与控制回执。 |
| 12 | FlowMQ | FlowMQ | 设备接入与实时消息 | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 | 提供 Kafka 生态实时消息流，将告警、事件和工单状态在平台与业务系统之间传递。 |
| 13 | Power BI | Power BI | AI 与智能体 | 时序数据沉淀与运营分析, 自然语言设备运营分析 | 呈现统一运维、区域健康、告警趋势和闭环执行看板。 |
| 14 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | AI诊断与运维助手, 告警、工单与业务系统闭环 | 提供运维助手会话入口和业务动作编排。 |
| 15 | Copilot for Power BI | Copilot for Power BI | AI 与智能体 | 自然语言设备运营分析 | 支持自然语言查询设备运营指标与异常趋势。 |
| 16 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承接工单、客服、供应链和业务闭环流程。 |
| 17 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 推送告警协作通知、人工确认和跨团队沟通。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Microsoft 365 Copilot | AI 分析与智能体 |  | 安全运营, 流程优化 |
| Azure AI Foundry | AI 分析与智能体 |  | 安全运营, 流程优化, 预测风险或欺诈, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置 |
| Microsoft Security Copilot | 安全运营与治理 |  | 安全运营, loT接入安全审计与风险治理, 全球统一运维与自动化处置 |
| Agent Service | AI 分析与智能体 |  | 安全运营, 流程优化 |
| Microsoft Fabric | 数据底座与运营分析 |  | 预测风险或欺诈, 跨域集群与主题级数据互通, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Azure Sentinel | 安全运营与治理 |  | 预测风险或欺诈 |
| Azure Machine Learning | AI 分析与智能体 |  | 预测风险或欺诈, 实时异常检测与预测性维护 |
| Dynamics 365 Fraud Protection | 安全运营与治理 |  | 预测风险或欺诈 |
| DataLayers | 数据底座与运营分析 |  | 设备安全接入, 跨域集群与主题级数据互通, 规则引擎可与实时数据预处理, loT接入安全审计与风险治理, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置 |
| Microsoft Sentinel | 安全运营与治理 |  | 设备安全接入, 跨域集群与主题级数据互通, loT接入安全审计与风险治理, 全球统一运维与自动化处置 |
| EMQX | 设备接入与实时消息 |  | 设备安全接入, 跨域集群与主题级数据互通, 规则引擎可与实时数据预处理, loT接入安全审计与风险治理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 |
| FlowMQ | 设备接入与实时消息 |  | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 |
| Power BI | 数据底座与运营分析 |  | 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Microsoft Copilot Studio | AI 分析与智能体 |  | AI诊断与运维助手, 告警、工单与业务系统闭环 |
| Copilot for Power BI | 数据底座与运营分析 |  | 自然语言设备运营分析 |
| Dynamics 365 | 执行闭环与业务协同 |  | 告警、工单与业务系统闭环 |
| Microsoft Teams | 执行闭环与业务协同 |  | 告警、工单与业务系统闭环 |

## 背景区域

- 设备接入与实时消息: EMQX, FlowMQ
- 数据底座与运营分析: DataLayers, Microsoft Fabric, Power BI, Copilot for Power BI
- AI 分析与智能体: Azure AI Foundry, Azure Machine Learning, Microsoft 365 Copilot, Microsoft Copilot Studio, Agent Service
- 安全运营与治理: Microsoft Sentinel, Azure Sentinel, Microsoft Security Copilot, Dynamics 365 Fraud Protection
- 执行闭环与业务协同: Dynamics 365, Microsoft Teams

## 展开的技术调用链路

| Source | Target | Data / Call | Purpose |
|---|---|---|---|
| 智能终端用户 | 智能终端设备 | 语音命令 | 用户向智能终端提出请求。 |
| Microsoft Copilot Studio | Azure AI Foundry | 任务与工具调用 | 调用模型、智能体和推理链路。 |
| Microsoft 365 Copilot | Agent Service | 业务用户请求 | 承载客户服务和决策制定入口。 |
| Agent Service | Azure AI Foundry | agent 任务 | 把业务任务交给 AI 中枢执行。 |
| 智能终端设备 | EMQX | MQTT 遥测与事件 | 接入设备状态、日志和控制回执。 |
| EMQX | FlowMQ | 实时消息流 | 路由设备事件和告警。 |
| FlowMQ | DataLayers | 清洗后的时序事件 | 进入设备数据底座。 |
| DataLayers | Microsoft Fabric | 时序数据与分析数据 | 进入湖仓和实时分析。 |
| Microsoft Fabric | Azure Machine Learning | 特征与历史趋势 | 训练和部署异常检测模型。 |
| Azure Machine Learning | Azure AI Foundry | 异常结论与评分 | 辅助智能体诊断和决策。 |
| Microsoft Fabric | Power BI | 运营指标 | 展示运营、服务质量和闭环执行指标。 |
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
| 全球设备与区域 EMQX 集群 (EMQX) | EMQX (EMQX) | MQTT 遥测、生命周期事件、认证日志 | MQTT/TLS | 多区域设备按统一 Topic、ACL 和证书规范安全接入 |
| EMQX (EMQX) | FlowMQ (FlowMQ) | 过滤后的事件、告警与业务消息 | 规则引擎 / Kafka bridge | 将高价值事件送入实时消息流和业务消费链路 |
| EMQX (EMQX) | DataLayers (DataLayers) | 时序遥测、日志、错误码、连接指标 | 规则引擎写入 | 沉淀设备运营、审计和追溯数据 |
| FlowMQ (FlowMQ) | Microsoft Fabric (Microsoft Fabric) | 实时事件与聚合指标 | Kafka / lakehouse ingestion | 形成跨区域运营分析与模型特征 |
| DataLayers (DataLayers) | Microsoft Fabric (Microsoft Fabric) | 历史趋势、标签与聚合数据 | 批流一体同步 | 支撑全球看板和机器学习建模 |
| Microsoft Fabric (Microsoft Fabric) | Azure Machine Learning (Azure Machine Learning) | 特征、历史故障与维修记录 | ML pipeline | 训练异常检测和预测性维护模型 |
| Azure Machine Learning (Azure Machine Learning) | Azure AI Foundry (Azure AI Foundry) | 异常评分、风险预测和维护建议 | 模型调用 | 为 AI 诊断助手提供推理结果 |
| DataLayers (DataLayers) | Azure AI Foundry (Azure AI Foundry) | 实时状态、历史趋势和知识上下文 | RAG / API 查询 | 生成故障解释、影响范围和处置建议 |
| EMQX (EMQX) | Microsoft Sentinel / Azure Sentinel (Microsoft Sentinel, Azure Sentinel) | 接入日志、认证失败、越权 Topic、重连风暴 | 日志连接器 / 告警流 | 集中安全监控和审计 |
| Microsoft Sentinel / Azure Sentinel (Microsoft Sentinel, Azure Sentinel) | Microsoft Security Copilot (Microsoft Security Copilot) | 安全告警、实体、调查上下文 | Security Copilot 插件 / API | 生成安全根因、风险摘要和响应建议 |
| Azure AI Foundry (Azure AI Foundry) | Microsoft Copilot Studio (Microsoft Copilot Studio) | 诊断结果、建议动作和问答上下文 | Agent / Copilot action | 面向运维人员提供对话式助手 |
| Power BI (Power BI) | Copilot for Power BI (Copilot for Power BI) | 运营指标语义模型 | Copilot 查询 | 支持自然语言设备运营分析 |
| Azure AI Foundry (Azure AI Foundry) | Dynamics 365 (Dynamics 365, Dynamics 365 Fraud Protection) | 工单草稿、处置建议、影响范围 | 业务连接器 / API | 将需人工处理的告警转入工单系统 |
| Dynamics 365 (Dynamics 365, Dynamics 365 Fraud Protection) | Microsoft Teams (Microsoft Teams) | 工单通知、审批、协作消息 | Teams connector | 通知区域运维、安全和业务团队协同处理 |
| Dynamics 365 (Dynamics 365, Dynamics 365 Fraud Protection) | FlowMQ (FlowMQ) | 工单状态、处理结果、根因标签 | 事件回写 / Kafka topic | 把闭环结果回写到消息流 |
| FlowMQ (FlowMQ) | EMQX (EMQX) | 处置状态、灰度回滚或配置变更事件 | 消息路由 / 规则引擎 | 驱动平台自动化处置并更新区域模板 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|
| 区域自治与跨域同步边界 | EMQX, FlowMQ, DataLayers, Microsoft Fabric | 原始敏感数据区域留存，跨域仅同步脱敏、聚合或指定主题数据。 |
| 安全监控与审计边界 | Microsoft Sentinel, Azure Sentinel, Microsoft Security Copilot, EMQX | 统一采集接入安全事件、认证失败、越权访问和异常行为。 |
| 自动化处置控制边界 | Azure AI Foundry, Microsoft Copilot Studio, Dynamics 365, FlowMQ, EMQX | 高风险动作需审批、灰度、回滚和全链路审计。 |

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 安全运营 | 1业务场景区 | 智能体 | Microsoft 365 Copilot, Azure AI Foundry, Microsoft Security Copilot, Agent Service | 支撑1业务场景区中的“安全运营”能力：智能体式人工智能通过规模化自动化威胁检测、情报整理和漏洞响应，强化安全团队能力。 |
| 流程优化 | 1业务场景区 | 智能体 | Azure AI Foundry, Microsoft 365 Copilot, Agent Service | 支撑1业务场景区中的“流程优化”能力：智能体式人工智能通过自主协调、分配和调度复杂工作流中的任务，提升运营效率。 |
| 预测风险或欺诈 | 1业务场景区 | 数据和预测分析 | Microsoft Fabric, Azure AI Foundry, Azure Sentinel, Azure Machine Learning, Dynamics 365 Fraud Protection | 支撑1业务场景区中的“预测风险或欺诈”能力：使用AI检测可疑活动并实时预测潜在威胁。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 支撑2输入感知区中的“设备安全接入”能力：通过标准MQTT、TLS加密、认证授权、ACL 和连接治理，将海量设备安全、稳定地接入云端，为后续数据处理、AI分析和业务闭环提供统一入口。 |
| 跨域集群与主题级数据互通 | 2输入感知区 | 设备接入与数据治理 | EMQX, DataLayers, Microsoft Fabric, Microsoft Sentinel | 支撑2输入感知区中的“跨域集群与主题级数据互通”能力：通过EMQX Cluster Linking和跨域集群能力，让多个国家、地区或业务域的EMQX集群按指定主题实现数据互通，在保持区域自治的同时支持全球设备运营协同。 |
| 规则引擎可与实时数据预处理 | 2输入感知区 | 设备接入与数据治理 | EMQX, FlowMQ, DataLayers, Microsoft Fabric | 支撑2输入感知区中的“规则引擎可与实时数据预处理”能力：通过EMQX规则引擎对设备消息与生命周期事件进行规则触发、过滤、筛选、转换、富化和预处理，再集成到时序数据库、消息流、AI分析、告警或业务系统。 |
| loT接入安全审计与风险治理 | 2输入感知区 | 设备接入与数据治理 | EMQX, Microsoft Security Copilot, DataLayers, Microsoft Sentinel | 支撑2输入感知区中的“loT接入安全审计与风险治理”能力：采集认证失败、异常连接、Topic越权、证书风险、异常重连和可疑指令等事件，形成loT接入安全监控、审计和处置闭环。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 支撑3理解分析区中的“时序数据沉淀与运营分析”能力：通过DataLayers承接设备遥测、日志、事件、告警和运行指标，提供面向loT的时序数据库能力，支持高吞吐写入、低延迟查询、时间窗口聚合、多维标签过滤、长期留存和运营分析，并按热、温、冷、知识数据分层服务实时控制、运营分析、合规追溯和AI助手。 |
| 实时异常检测与预测性维护 | 3理解分析区 | 时序数据与AI数据底座 | Azure Machine Learning, DataLayers, Azure AI Foundry, FlowMQ, EMQX | 支撑3理解分析区中的“实时异常检测与预测性维护”能力：基于EMQX实时消息、FlowMQKafka数据流、DataLayers时序历史和运行指标，结合机器学习识别异常模式、预测故障风险，并生成告警分级和维护建议。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 支撑4生成交互区中的“AI诊断与运维助手”能力：基于实时状态、历史趋势、设备知识库和工单上下文，由AI生成故障解释、处理建议、风险摘要和下一步动作。 |
| 自然语言设备运营分析 | 4生成交互区 | 时序数据与AI数据底座 | Copilot for Power BI, Power BI, Microsoft Fabric, DataLayers | 支撑4生成交互区中的“自然语言设备运营分析”能力：让架构师、运维和业务人员使用自然语言查询设备在线率、故障率、能耗、区域分布、活跃度和健康趋势，降低数据分析门槛。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 支撑5执行闭环区中的“全球统一运维与自动化处置”能力：将认证链、ACL、Topic规范、规则、连接器、监控指标和告警阈值沉淀为区域模板，并持续监控连接数、吞吐、消息延迟、认证失败、重连风暴、消费者积压和桥接失败，支撑跨区域统一运维与自动化处置。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 支撑5执行闭环区中的“告警、工单与业务系统闭环”能力：将设备异常、告警和运营事件从loT数据链路传递到工单、客服、运营或供应链系统，并将处理结果回写到消息流或设备控制链路。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。


## Image2 Regeneration

- status: image2_replaced
- generated_at: 2026-06-08T10:10:51
- requested_size: 1792x1008
- image_size: 1792x1008
- deck_media_replaced: ppt/media/image-6-1.png
