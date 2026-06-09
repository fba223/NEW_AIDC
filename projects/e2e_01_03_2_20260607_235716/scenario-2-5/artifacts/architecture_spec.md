# 技术架构图

## 生成摘要

- 方案标题：场景 2.5：全球备件、库存与履约优化
- 业务场景：全球备件、库存与履约优化
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-5/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-5/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 regeneration completed at 2026-06-08T10:05:27 and replaced fallback architecture.png.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 全球备件、库存与履约优化, 预测和规划需求, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 自然语言设备运营分析 | 统一分析数据底座，承接库存、维修、供应链和设备运行数据建模。 |
| 2 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 全球备件、库存与履约优化, 预测和规划需求, 实时异常检测与预测性维护 | 训练需求预测、故障风险预测、异常检测和库存缺口模型。 |
| 3 | DataLayers | DataLayers | 数据底座与分析 | 全球备件、库存与履约优化, 设备安全接入, 规则引擎可与实时数据预处理, 设备日志、故障码与AI数据检索, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置 | 沉淀时序数据、设备日志、故障码和向量/全文检索数据，支撑运营分析和 RAG。 |
| 4 | EMQX | EMQX | 设备接入与实时消息 | 全球备件、库存与履约优化, 设备安全接入, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 | 承载设备 MQTT 接入、主题治理、规则引擎和设备控制消息下发。 |
| 5 | Dynamics 365 Supply Chain Management | Dynamics 365 Supply Chain Management | 执行闭环与运营 | 全球备件、库存与履约优化, 预测和规划需求, 自动履行 | 执行备件需求计划、库存优化、采购、仓储和履约协同。 |
| 6 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 预测和规划需求, 设备日志、故障码与AI数据检索, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 自动履行 | 编排诊断助手、RAG、智能体和预测性维护生成式 AI 能力。 |
| 7 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 设备安全接入, 全球统一运维与自动化处置 | 统一监控接入安全、异常连接、规则执行和安全告警。 |
| 8 | FlowMQ | FlowMQ | 设备接入与实时消息 | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 | 承载 Kafka/流式消息分发，将告警、工单和处理结果回写到消息流。 |
| 9 | Azure AI Search | Azure AI Search | 数据底座与分析 | 设备日志、故障码与AI数据检索 | 对产品手册、维修记录、FAQ、工单和故障知识执行检索增强。 |
| 10 | Power BI | Power BI | AI 与智能体 | 时序数据沉淀与运营分析, 自然语言设备运营分析 | 提供设备运营、区域库存、故障趋势和履约绩效看板。 |
| 11 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | AI诊断与运维助手, 告警、工单与业务系统闭环 | 面向运维、客服和供应链人员构建诊断与处置助手。 |
| 12 | Copilot for Power BI | Copilot for Power BI | AI 与智能体 | 自然语言设备运营分析 | 支持自然语言查询和解释设备运营指标。 |
| 13 | Microsoft Security Copilot | Microsoft Security Copilt | 执行闭环与运营 | 全球统一运维与自动化处置 | 作为 Microsoft Security Copilot 的目录误写项，用于辅助安全运营研判。 |
| 14 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承接工单、客服和业务处理闭环。 |
| 15 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承载告警协同、审批、专家会诊和处置通知。 |
| 16 | Azure IoT Operations | Azure loT Operations | 设备接入与实时消息 | 自动履行 | 作为 Azure IoT Operations 的目录误写项，用于边缘/现场设备操作与自动履行联动。 |
| 17 | Azure Digital Twins | Azure Digital Twins | AI 与智能体 | 自动履行 | 建立设备、仓库、备件和履约网络的数字孪生关系。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Microsoft Fabric | 数据底座与分析 |  | 全球备件、库存与履约优化, 预测和规划需求, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Azure Machine Learning | AI 与智能体 |  | 全球备件、库存与履约优化, 预测和规划需求, 实时异常检测与预测性维护 |
| DataLayers | 数据底座与分析 |  | 全球备件、库存与履约优化, 设备安全接入, 规则引擎可与实时数据预处理, 设备日志、故障码与AI数据检索, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置 |
| EMQX | 设备接入与实时消息 |  | 全球备件、库存与履约优化, 设备安全接入, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 |
| Dynamics 365 Supply Chain Management | 执行闭环与运营 |  | 全球备件、库存与履约优化, 预测和规划需求, 自动履行 |
| Azure AI Foundry | AI 与智能体 |  | 预测和规划需求, 设备日志、故障码与AI数据检索, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 自动履行 |
| Microsoft Sentinel | 执行闭环与运营 |  | 设备安全接入, 全球统一运维与自动化处置 |
| FlowMQ | 设备接入与实时消息 |  | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 |
| Azure AI Search | 数据底座与分析 |  | 设备日志、故障码与AI数据检索 |
| Power BI | AI 与智能体 |  | 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Microsoft Copilot Studio | AI 与智能体 |  | AI诊断与运维助手, 告警、工单与业务系统闭环 |
| Copilot for Power BI | AI 与智能体 |  | 自然语言设备运营分析 |
| Microsoft Security Copilot | 执行闭环与运营 | Microsoft Security Copilt | 全球统一运维与自动化处置 |
| Dynamics 365 | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Microsoft Teams | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Azure IoT Operations | 设备接入与实时消息 | Azure loT Operations | 自动履行 |
| Azure Digital Twins | AI 与智能体 |  | 自动履行 |

## 背景区域

- 数据底座与分析: Microsoft Fabric, DataLayers, Azure AI Search
- AI 与智能体: Azure Machine Learning, Azure AI Foundry, Power BI, Microsoft Copilot Studio, Copilot for Power BI, Azure Digital Twins
- 设备接入与实时消息: EMQX, FlowMQ, Azure IoT Operations
- 执行闭环与运营: Dynamics 365 Supply Chain Management, Microsoft Sentinel, Microsoft Security Copilot, Dynamics 365, Microsoft Teams

## 展开的技术调用链路

| Source | Target | Data / Call | Purpose |
|---|---|---|---|
| 智能终端用户 | 智能终端设备 | 语音命令 | 用户向智能终端提出请求。 |
| Microsoft Copilot Studio | Azure AI Foundry | 任务与工具调用 | 调用模型、智能体和推理链路。 |
| 智能终端设备 | EMQX | MQTT 遥测与事件 | 接入设备状态、日志和控制回执。 |
| EMQX | FlowMQ | 实时消息流 | 路由设备事件和告警。 |
| EMQX | Azure IoT Operations | 设备连接与边缘事件 | 支撑设备运营和控制通道。 |
| FlowMQ | DataLayers | 清洗后的时序事件 | 进入设备数据底座。 |
| DataLayers | Microsoft Fabric | 时序数据与分析数据 | 进入湖仓和实时分析。 |
| Microsoft Fabric | Azure AI Search | 产品文档、FAQ、故障知识 | 构建知识检索索引。 |
| Azure AI Search | Azure AI Foundry | 检索片段 | 为 RAG 回答和诊断提供依据。 |
| Microsoft Fabric | Azure Machine Learning | 特征与历史趋势 | 训练和部署异常检测模型。 |
| Azure Machine Learning | Azure AI Foundry | 异常结论与评分 | 辅助智能体诊断和决策。 |
| Microsoft Fabric | Power BI | 运营指标 | 展示运营、服务质量和闭环执行指标。 |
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
| 全球设备与高风险部件 | EMQX | 遥测、日志、故障码、生命周期事件 | MQTT/TLS | 安全接入并进行主题、ACL 与连接治理 |
| EMQX | FlowMQ | 实时消息、告警、设备事件 | Kafka/connector | 把设备事件发布到流式消息骨干 |
| EMQX | DataLayers | 时序指标、日志、故障码 | 规则引擎/批流写入 | 沉淀实时与历史设备数据 |
| DataLayers | Azure AI Search | 维修记录、手册、FAQ、工单文本 | 索引/向量检索 | 构建故障解释和知识召回能力 |
| DataLayers | Microsoft Fabric | 设备历史、区域、库存和维修事实 | 数据集成/湖仓同步 | 统一分析建模和长期留存 |
| Microsoft Fabric | Azure Machine Learning | 训练特征、库存与故障历史 | ML pipeline | 训练需求预测、异常检测和故障风险模型 |
| Azure Machine Learning | Azure AI Foundry | 预测结果、风险评分、维护建议 | 模型服务/API | 驱动诊断助手和智能体决策 |
| Azure AI Search | Azure AI Foundry | 检索上下文、相似故障、知识片段 | RAG | 生成可解释诊断和下一步动作 |
| Azure AI Foundry | Microsoft Copilot Studio | 诊断计划、处置建议、摘要 | Agent/API | 面向运维与供应链人员交互 |
| Microsoft Fabric | Power BI / Copilot for Power BI | 运营指标、库存缺口、区域履约绩效 | 语义模型/报表 | 自然语言分析与管理看板 |
| Azure AI Foundry | Dynamics 365 Supply Chain Management | 备件需求预测、补货建议、履约优先级 | 业务 API | 优化采购、仓储与履约计划 |
| Dynamics 365 Supply Chain Management | Azure IoT Operations / Azure Digital Twins | 履约任务、仓储/机器人指令、数字孪生状态 | 业务事件/API | 触发自动履行和现场执行 |
| Dynamics 365 | FlowMQ | 工单状态、客服处理结果、关闭原因 | 事件回写 | 将处理结果回写至消息流形成反馈回路 |
| FlowMQ | EMQX | 控制指令、状态回写、告警确认 | 消息桥接/MQTT | 回写设备控制链路与连接治理 |
| Microsoft Sentinel / Microsoft Security Copilot | EMQX | 认证失败、异常连接、策略告警 | 日志/安全连接器 | 监控设备接入与消息链路安全 |
| Microsoft Copilot Studio | Microsoft Teams | 告警通知、专家协同、审批事项 | 消息/应用集成 | 协同处置和人工确认 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|

## 名称修正记录

- Microsoft Security Copilt -> Microsoft Security Copilot
- Azure loT Operations -> Azure IoT Operations

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 全球备件、库存与履约优化 | 1业务场景区 | 时序数据与AI数据底座 | Microsoft Fabric, Azure Machine Learning, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 用于1业务场景区：基于设备故障码、使用时长、区域分布、维修次数和高风险部件状态，预测备件需求、区域维修负载和库存缺口，并联动供应链系统优化采购、仓储和履约计划。 |
| 预测和规划需求 | 1业务场景区 | 数据和预测分析 | Azure Machine Learning, Microsoft Fabric, Azure AI Foundry, Dynamics 365 Supply Chain Management | 用于1业务场景区：使用AI分析销售数据、识别模式并准确预测需求。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 用于2输入感知区：通过标准MQTT、TLS加密、认证授权、ACL 和连接治理，将海量设备安全、稳定地接入云端，为后续数据处理、AI分析和业务闭环提供统一入口。 |
| 规则引擎可与实时数据预处理 | 2输入感知区 | 设备接入与数据治理 | EMQX, FlowMQ, DataLayers, Microsoft Fabric | 用于2输入感知区：通过EMQX规则引擎对设备消息与生命周期事件进行规则触发、过滤、筛选、转换、富化和预处理，再集成到时序数据库、消息流、AI分析、告警或业务系统。 |
| 设备日志、故障码与AI数据检索 | 2输入感知区 | 时序数据与AI数据底座 | Azure AI Foundry, DataLayers, Azure AI Search | 用于2输入感知区：将设备日志、故障码、维修记录、产品手册、FAQ、安装指南、客服记录、质检单和工单沉淀为AI可用的数据资产，并结合DataLayers的全文检索、向量检索和结构化过滤支撑RAG、相似事件召回、AI问答与故障解释。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 用于3理解分析区：通过DataLayers承接设备遥测、日志、事件、告警和运行指标，提供面向loT的时序数据库能力，支持高吞吐写入、低延迟查询、时间窗口聚合、多维标签过滤、长期留存和运营分析，并按热、温、冷、知识数据分层服务实时控制、运营分析、合规追溯和AI助手。 |
| 实时异常检测与预测性维护 | 3理解分析区 | 时序数据与AI数据底座 | Azure Machine Learning, DataLayers, Azure AI Foundry, FlowMQ, EMQX | 用于3理解分析区：基于EMQX实时消息、FlowMQKafka数据流、DataLayers时序历史和运行指标，结合机器学习识别异常模式、预测故障风险，并生成告警分级和维护建议。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 用于4生成交互区：基于实时状态、历史趋势、设备知识库和工单上下文，由AI生成故障解释、处理建议、风险摘要和下一步动作。 |
| 自然语言设备运营分析 | 4生成交互区 | 时序数据与AI数据底座 | Copilot for Power BI, Power BI, Microsoft Fabric, DataLayers | 用于4生成交互区：让架构师、运维和业务人员使用自然语言查询设备在线率、故障率、能耗、区域分布、活跃度和健康趋势，降低数据分析门槛。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 用于5执行闭环区：将认证链、ACL、Topic规范、规则、连接器、监控指标和告警阈值沉淀为区域模板，并持续监控连接数、吞吐、消息延迟、认证失败、重连风暴、消费者积压和桥接失败，支撑跨区域统一运维与自动化处置。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 用于5执行闭环区：将设备异常、告警和运营事件从loT数据链路传递到工单、客服、运营或供应链系统，并将处理结果回写到消息流或设备控制链路。 |
| 自动履行 | 5执行闭环区 | 导航与控制 | Azure IoT Operations, Azure Digital Twins, Azure AI Foundry, Dynamics 365 Supply Chain Management | 用于5执行闭环区：使用AI驱动仓库和超市系统，并控制机器人以实现高效的订单履行。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。


## Image2 Regeneration

- status: image2_replaced
- generated_at: 2026-06-08T10:05:27
- requested_size: 1792x1008
- image_size: 1792x1008
- deck_media_replaced: ppt/media/image1.png
