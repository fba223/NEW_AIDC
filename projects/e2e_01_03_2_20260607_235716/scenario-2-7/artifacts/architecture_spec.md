# 技术架构图

## 生成摘要

- 方案标题：场景 2.7：全球安全运营与设备接入风险治理
- 业务场景：全球安全运营与设备接入风险治理
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-7/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-7/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 regeneration completed at 2026-06-08T10:08:07 and replaced fallback architecture.png.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 预测风险或欺诈, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 识别数据模式, 自然语言设备运营分析 | Microsoft Fabric支撑预测风险或欺诈、规则引擎可与实时数据预处理、时序数据沉淀与运营分析等能力。 |
| 2 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 预测风险或欺诈, 安全运营, 实时异常检测与预测性维护, AI诊断与运维助手, 生成上下文文本, 全球统一运维与自动化处置, 对话式智能终端闭环 | Azure AI Foundry支撑预测风险或欺诈、安全运营、实时异常检测与预测性维护等能力。 |
| 3 | Azure Sentinel | Azure Sentinel | 执行闭环与运营 | 预测风险或欺诈 | Azure Sentinel支撑预测风险或欺诈等能力。 |
| 4 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 预测风险或欺诈, 实时异常检测与预测性维护, 识别数据模式 | Azure Machine Learning支撑预测风险或欺诈、实时异常检测与预测性维护、识别数据模式等能力。 |
| 5 | Dynamics 365 Fraud Protection | Dynamics 365 Fraud Protection | 执行闭环与运营 | 预测风险或欺诈 | Dynamics 365 Fraud Protection支撑预测风险或欺诈等能力。 |
| 6 | Microsoft 365 Copilot | Microsoft 365 Copilot | AI 与智能体 | 安全运营, 生成上下文文本 | Microsoft 365 Copilot支撑安全运营、生成上下文文本等能力。 |
| 7 | Microsoft Security Copilot | Microsoft Security Copilot / Microsoft Security Copilt | AI 与智能体 | 安全运营, loT接入安全审计与风险治理, 全球统一运维与自动化处置 | Microsoft Security Copilot支撑安全运营、loT接入安全审计与风险治理等能力。；Microsoft Security Copilt支撑全球统一运维与自动化处置等能力。 |
| 8 | Agent Service | Agent Service | 支撑服务 | 安全运营 | Agent Service支撑安全运营等能力。 |
| 9 | EMQX | EMQX | 设备接入与实时消息 | loT接入安全审计与风险治理, 设备安全接入, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环, 对话式智能终端闭环 | EMQX支撑loT接入安全审计与风险治理、设备安全接入、规则引擎可与实时数据预处理等能力。 |
| 10 | DataLayers | DataLayers | 数据底座与分析 | loT接入安全审计与风险治理, 设备安全接入, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 时序数据沉淀与运营分析, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置, 对话式智能终端闭环 | DataLayers支撑loT接入安全审计与风险治理、设备安全接入、规则引擎可与实时数据预处理等能力。 |
| 11 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | loT接入安全审计与风险治理, 设备安全接入, 全球统一运维与自动化处置 | Microsoft Sentinel支撑loT接入安全审计与风险治理、设备安全接入、全球统一运维与自动化处置等能力。 |
| 12 | FlowMQ | FlowMQ | 设备接入与实时消息 | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 | FlowMQ支撑规则引擎可与实时数据预处理、实时异常检测与预测性维护、全球统一运维与自动化处置等能力。 |
| 13 | Power BI | Power BI | 数据底座与分析 | 时序数据沉淀与运营分析, 自然语言设备运营分析 | Power BI支撑时序数据沉淀与运营分析、自然语言设备运营分析等能力。 |
| 14 | Copilot for Power BI | Copilot for Power BI | 数据底座与分析 | 识别数据模式, 自然语言设备运营分析 | Copilot for Power BI支撑识别数据模式、自然语言设备运营分析等能力。 |
| 15 | Azure AI Search | Azure AI Search | AI 与智能体 | 识别数据模式 | Azure AI Search支撑识别数据模式等能力。 |
| 16 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | AI诊断与运维助手, 生成上下文文本, 告警、工单与业务系统闭环, 对话式智能终端闭环 | Microsoft Copilot Studio支撑AI诊断与运维助手、生成上下文文本、告警、工单与业务系统闭环等能力。 |
| 17 | Azure AI Language | Azure AI Language | AI 与智能体 | 生成上下文文本 | Azure AI Language支撑生成上下文文本等能力。 |
| 18 | Microsoft 365 Agents SDK | Microsoft 365 Agents SDK | 支撑服务 | 生成上下文文本 | Microsoft 365 Agents SDK支撑生成上下文文本等能力。 |
| 20 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | 告警、工单与业务系统闭环 | Dynamics 365支撑告警、工单与业务系统闭环等能力。 |
| 21 | Microsoft Teams | Microsoft Teams | AI 与智能体 | 告警、工单与业务系统闭环 | Microsoft Teams支撑告警、工单与业务系统闭环等能力。 |
| 22 | Azure AI Speech | Azure AI Speech | AI 与智能体 | 对话式智能终端闭环 | Azure AI Speech支撑对话式智能终端闭环等能力。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Microsoft Fabric | 数据底座与分析 |  | 预测风险或欺诈, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 识别数据模式, 自然语言设备运营分析 |
| Azure AI Foundry | AI 与智能体 |  | 预测风险或欺诈, 安全运营, 实时异常检测与预测性维护, AI诊断与运维助手, 生成上下文文本, 全球统一运维与自动化处置, 对话式智能终端闭环 |
| Azure Sentinel | 执行闭环与运营 |  | 预测风险或欺诈 |
| Azure Machine Learning | AI 与智能体 |  | 预测风险或欺诈, 实时异常检测与预测性维护, 识别数据模式 |
| Dynamics 365 Fraud Protection | 执行闭环与运营 |  | 预测风险或欺诈 |
| Microsoft 365 Copilot | AI 与智能体 |  | 安全运营, 生成上下文文本 |
| Microsoft Security Copilot | AI 与智能体 | Microsoft Security Copilot / Microsoft Security Copilt | 安全运营, loT接入安全审计与风险治理, 全球统一运维与自动化处置 |
| Agent Service | 支撑服务 |  | 安全运营 |
| EMQX | 设备接入与实时消息 |  | loT接入安全审计与风险治理, 设备安全接入, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| DataLayers | 数据底座与分析 |  | loT接入安全审计与风险治理, 设备安全接入, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 时序数据沉淀与运营分析, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置, 对话式智能终端闭环 |
| Microsoft Sentinel | 执行闭环与运营 |  | loT接入安全审计与风险治理, 设备安全接入, 全球统一运维与自动化处置 |
| FlowMQ | 设备接入与实时消息 |  | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 |
| Power BI | 数据底座与分析 |  | 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Copilot for Power BI | 数据底座与分析 |  | 识别数据模式, 自然语言设备运营分析 |
| Azure AI Search | AI 与智能体 |  | 识别数据模式 |
| Microsoft Copilot Studio | AI 与智能体 |  | AI诊断与运维助手, 生成上下文文本, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| Azure AI Language | AI 与智能体 |  | 生成上下文文本 |
| Microsoft 365 Agents SDK | 支撑服务 |  | 生成上下文文本 |
| Dynamics 365 | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Microsoft Teams | AI 与智能体 |  | 告警、工单与业务系统闭环 |
| Azure AI Speech | AI 与智能体 |  | 对话式智能终端闭环 |

## 背景区域

- 数据底座与分析: Microsoft Fabric, DataLayers, Power BI, Copilot for Power BI
- AI 与智能体: Azure AI Foundry, Azure Machine Learning, Microsoft 365 Copilot, Microsoft Security Copilot, Azure AI Search, Microsoft Copilot Studio, Azure AI Language, Microsoft Teams, Azure AI Speech
- 执行闭环与运营: Azure Sentinel, Dynamics 365 Fraud Protection, Microsoft Sentinel, Dynamics 365
- 支撑服务: Agent Service, Microsoft 365 Agents SDK
- 设备接入与实时消息: EMQX, FlowMQ

## 展开的技术调用链路

| Source | Target | Data / Call | Purpose |
|---|---|---|---|
| 智能终端用户 | 智能终端设备 | 语音命令 | 用户向智能终端提出请求。 |
| 智能终端设备 | Azure AI Speech | 音频流 | 语音输入转写。 |
| Azure AI Speech | Azure AI Language | 文本与上下文 | 识别意图、参数和语言上下文。 |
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
| 全球 IoT 设备 | EMQX | 连接、认证、遥测、控制事件 | MQTT/Topic | 设备安全接入与审计 |
| EMQX | FlowMQ | 实时消息流与规则预处理结果 | Kafka/流式桥接 | 进入企业实时数据平台 |
| EMQX | DataLayers | 时序数据与设备日志 | 流式写入 | 沉淀设备风险数据 |
| FlowMQ | Microsoft Fabric | 安全事件与业务事件 | Kafka/Fabric 集成 | 统一分析与报表 |
| DataLayers | Azure Machine Learning | 时序特征与故障码 | 模型训练/推理 | 实时异常检测与预测性维护 |
| Microsoft Fabric | Copilot for Power BI | 运营指标与风险趋势 | 语义模型查询 | 自然语言设备运营分析 |
| DataLayers | Azure AI Search | 日志、处置记录、安全知识 | 索引检索 | 诊断助手知识增强 |
| Azure AI Search | Azure AI Foundry | 检索上下文 | RAG | 生成上下文文本和诊断建议 |
| Microsoft Sentinel | Microsoft Security Copilot | 告警、调查证据、风险评分 | 安全 Copilot 集成 | 安全研判与处置建议 |
| Azure AI Foundry | Microsoft Copilot Studio | 诊断结果与操作建议 | Agent/插件集成 | AI 诊断与运维助手 |
| Microsoft Copilot Studio | Microsoft Teams | 通知、对话、审批 | Teams 应用 | 协同处理安全事件 |
| Microsoft Copilot Studio | Dynamics 365 | 告警工单与处置状态 | 业务系统连接器 | 工单闭环 |
| Dynamics 365 | FlowMQ | 处置结果回写事件 | 事件发布 | 反馈回路回写至消息流 |
| Microsoft Teams | EMQX | 人工确认后的控制/隔离指令 | 审批后指令下发 | 自动化处置执行 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|

## 名称修正记录

- Microsoft Security Copilot / Microsoft Security Copilt -> Microsoft Security Copilot

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 预测风险或欺诈 | 1业务场景区 | 数据和预测分析 | Microsoft Fabric, Azure AI Foundry, Azure Sentinel, Azure Machine Learning, Dynamics 365 Fraud Protection | 预测风险或欺诈用于1业务场景区，支撑使用AI检测可疑活动并实时预测潜在威胁。 |
| 安全运营 | 1业务场景区 | 智能体 | Microsoft 365 Copilot, Azure AI Foundry, Microsoft Security Copilot, Agent Service | 安全运营用于1业务场景区，支撑智能体式人工智能通过规模化自动化威胁检测、情报整理和漏洞响应，强化安全团队能力。 |
| loT接入安全审计与风险治理 | 2输入感知区 | 设备接入与数据治理 | EMQX, Microsoft Security Copilot, DataLayers, Microsoft Sentinel | loT接入安全审计与风险治理用于2输入感知区，支撑采集认证失败、异常连接、Topic越权、证书风险、异常重连和可疑指令等事件，形成loT接入安全监控、审计和处置闭环。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 设备安全接入用于2输入感知区，支撑通过标准MQTT、TLS加密、认证授权、ACL 和连接治理，将海量设备安全、稳定地接入云端，为后续数据处理、AI分析和业务闭环提供统一入口。 |
| 规则引擎可与实时数据预处理 | 2输入感知区 | 设备接入与数据治理 | EMQX, FlowMQ, DataLayers, Microsoft Fabric | 规则引擎可与实时数据预处理用于2输入感知区，支撑通过EMQX规则引擎对设备消息与生命周期事件进行规则触发、过滤、筛选、转换、富化和预处理，再集成到时序数据库、消息流、AI分析、告警或业务系统。 |
| 实时异常检测与预测性维护 | 3理解分析区 | 时序数据与AI数据底座 | Azure Machine Learning, DataLayers, Azure AI Foundry, FlowMQ, EMQX | 实时异常检测与预测性维护用于3理解分析区，支撑基于EMQX实时消息、FlowMQKafka数据流、DataLayers时序历史和运行指标，结合机器学习识别异常模式、预测故障风险，并生成告警分级和维护建议。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 时序数据沉淀与运营分析用于3理解分析区，支撑通过DataLayers承接设备遥测、日志、事件、告警和运行指标，提供面向loT的时序数据库能力，支持高吞吐写入、低延迟查询、时间窗口聚合、多维标签过滤、长期留存和运营分析，并按热、温、冷、知识数据分层服务实时控制、运营分析、合规追溯和AI助手。 |
| 识别数据模式 | 3理解分析区 | 数据和预测分析 | Microsoft Fabric, Copilot for Power BI, Azure Machine Learning, Azure AI Search | 识别数据模式用于3理解分析区，支撑使用AI检测数据中的模式、连接和关联。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | AI诊断与运维助手用于4生成交互区，支撑基于实时状态、历史趋势、设备知识库和工单上下文，由AI生成故障解释、处理建议、风险摘要和下一步动作。 |
| 生成上下文文本 | 4生成交互区 | 文本处理 | Azure AI Foundry, Azure AI Language, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Microsoft 365 Copilot | 生成上下文文本用于4生成交互区，支撑使用AI生成上下文相关的个性化文本，从而增强用户体验和工作效率。 |
| 自然语言设备运营分析 | 4生成交互区 | 时序数据与AI数据底座 | Copilot for Power BI, Power BI, Microsoft Fabric, DataLayers | 自然语言设备运营分析用于4生成交互区，支撑让架构师、运维和业务人员使用自然语言查询设备在线率、故障率、能耗、区域分布、活跃度和健康趋势，降低数据分析门槛。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 全球统一运维与自动化处置用于5执行闭环区，支撑将认证链、ACL、Topic规范、规则、连接器、监控指标和告警阈值沉淀为区域模板，并持续监控连接数、吞吐、消息延迟、认证失败、重连风暴、消费者积压和桥接失败，支撑跨区域统一运维与自动化处置。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 告警、工单与业务系统闭环用于5执行闭环区，支撑将设备异常、告警和运营事件从loT数据链路传递到工单、客服、运营或供应链系统，并将处理结果回写到消息流或设备控制链路。 |
| 对话式智能终端闭环 | 5执行闭环区 | 设备接入与数据治理 | DataLayers, Azure AI Foundry, Azure AI Speech, Microsoft Copilot Studio, EMQX | 对话式智能终端闭环用于5执行闭环区，支撑将用户自然语言指令、设备实时状态、历史上下文和控制权限连接起来，形成从意图理解、权限校验、指令下发到执行反馈的闭环，让智能终端不只是“听懂指令”，而是能判断设备当前能不能执行、是否应该执行以及执行是否成功。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。


## Image2 Regeneration

- status: image2_replaced
- generated_at: 2026-06-08T10:08:07
- requested_size: 1792x1008
- image_size: 1792x1008
- deck_media_replaced: ppt/media/image-6-1.png
