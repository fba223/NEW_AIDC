# 技术架构图

## 生成摘要

- 方案标题：一套消息底座贯通设备、数据平台与业务系统
- 业务场景：场景 2.2：一套消息底座贯通设备、数据平台与业务系统
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-2/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-2/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 regeneration completed at 2026-06-08T10:00:35 and replaced fallback architecture.png.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 全球客户洞察与精细化运营, 实时异常检测与预测性维护, AI诊断与运维助手, 自动回答, 全球统一运维与自动化处置, 对话式智能终端闭环 | 智能体、诊断助手和生成式 AI 能力编排。 |
| 2 | Azure AI Search | Azure AI Search | AI 与智能体 | 识别数据模式, 自动回答 | 知识库、历史工单和设备文档检索。 |
| 3 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, Kafka生态与企业数据平台集成, 实时异常检测与预测性维护, 识别数据模式 | 异常检测、预测性维护、需求预测和模式识别模型训练与部署。 |
| 4 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | 多协议与多消息模式统一, 告警、工单与业务系统闭环 | 工单、客户服务和业务闭环系统。 |
| 5 | Dynamics 365 Supply Chain Management | Dynamics 365 Supply Chain Management | 执行闭环与运营 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化 | 备件、库存、采购和履约计划的业务执行系统。 |
| 6 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 告警协同、工单通知和跨团队处置。 |
| 7 | Azure AI Bot Service | Azure AI Bot Service | AI 与智能体 | 自动回答 | 自动问答和多渠道机器人承载。 |
| 8 | Azure AI Speech | Azure AI Speech | AI 与智能体 | 对话式智能终端闭环 | 语音输入、语音指令和终端交互能力。 |
| 9 | Copilot for Power BI | Copilot for Power BI | AI 与智能体 | 识别数据模式, 自然语言设备运营分析 | 自然语言数据问答和指标探索。 |
| 10 | Microsoft 365 Agents SDK | Microsoft 365 Agents SDK | AI 与智能体 | 自动回答 | 企业智能体扩展和任务编排开发框架。 |
| 11 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | 多协议与多消息模式统一, AI诊断与运维助手, 自动回答, 告警、工单与业务系统闭环, 对话式智能终端闭环 | 面向运营与服务人员的对话式助手和流程编排入口。 |
| 12 | DataLayers | DataLayers | 数据底座与分析 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 规则引擎可与实时数据预处理, 设备安全接入, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置, 对话式智能终端闭环 | 时序数据沉淀、设备运行数据治理和历史分析底座。 |
| 13 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 全球备件、库存与履约优化, Kafka生态与企业数据平台集成, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 识别数据模式, 自然语言设备运营分析 | 企业数据平台、流式/批式分析、特征工程和 BI 数据集。 |
| 14 | Power BI | Power BI | 数据底座与分析 | 时序数据沉淀与运营分析, 自然语言设备运营分析 | 运营分析看板和管理驾驶舱。 |
| 15 | EMQX | EMQX | 设备接入与实时消息 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 多协议与多消息模式统一, Kafka生态与企业数据平台集成, 规则引擎可与实时数据预处理, 设备安全接入, 实时异常检测与预测性维护, AI诊断与运维助手, 告警、工单与业务系统闭环, 全球统一运维与自动化处置, 对话式智能终端闭环 | 设备 MQTT 接入、Topic 治理、规则引擎和消息桥接核心。 |
| 16 | Microsoft Security Copilot | Microsoft Security Copilt | 执行闭环与运营 | 全球统一运维与自动化处置 | 安全运营智能分析与处置建议。 |
| 17 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 设备安全接入, 全球统一运维与自动化处置 | 连接审计、安全事件检测和威胁响应。 |
| 18 | FlowMQ | FlowMQ | 设备接入与实时消息 | 多协议与多消息模式统一, Kafka生态与企业数据平台集成, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 | 统一消息流的 Kafka/AMQP/MQTT 兼容消息底座和路由枢纽。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Azure AI Foundry | AI 与智能体 |  | 全球客户洞察与精细化运营, 实时异常检测与预测性维护, AI诊断与运维助手, 自动回答, 全球统一运维与自动化处置, 对话式智能终端闭环 |
| Azure AI Search | AI 与智能体 |  | 识别数据模式, 自动回答 |
| Azure Machine Learning | AI 与智能体 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, Kafka生态与企业数据平台集成, 实时异常检测与预测性维护, 识别数据模式 |
| Dynamics 365 | 执行闭环与运营 |  | 多协议与多消息模式统一, 告警、工单与业务系统闭环 |
| Dynamics 365 Supply Chain Management | 执行闭环与运营 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化 |
| Microsoft Teams | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Azure AI Bot Service | AI 与智能体 |  | 自动回答 |
| Azure AI Speech | AI 与智能体 |  | 对话式智能终端闭环 |
| Copilot for Power BI | 数据底座与分析 |  | 识别数据模式, 自然语言设备运营分析 |
| Microsoft 365 Agents SDK | AI 与智能体 |  | 自动回答 |
| Microsoft Copilot Studio | AI 与智能体 |  | 多协议与多消息模式统一, AI诊断与运维助手, 自动回答, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| DataLayers | 数据底座与分析 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 规则引擎可与实时数据预处理, 设备安全接入, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置, 对话式智能终端闭环 |
| Microsoft Fabric | 数据底座与分析 |  | 全球备件、库存与履约优化, Kafka生态与企业数据平台集成, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 识别数据模式, 自然语言设备运营分析 |
| Power BI | 数据底座与分析 |  | 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| EMQX | 设备接入与实时消息 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 多协议与多消息模式统一, Kafka生态与企业数据平台集成, 规则引擎可与实时数据预处理, 设备安全接入, 实时异常检测与预测性维护, AI诊断与运维助手, 告警、工单与业务系统闭环, 全球统一运维与自动化处置, 对话式智能终端闭环 |
| Microsoft Security Copilot | 执行闭环与运营 | Microsoft Security Copilt | 全球统一运维与自动化处置 |
| Microsoft Sentinel | 执行闭环与运营 |  | 设备安全接入, 全球统一运维与自动化处置 |
| FlowMQ | 设备接入与实时消息 |  | 多协议与多消息模式统一, Kafka生态与企业数据平台集成, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 |

## 背景区域

- 设备接入与实时消息: EMQX, FlowMQ
- 数据底座与分析: DataLayers, Microsoft Fabric, Power BI, Copilot for Power BI
- AI 与智能体: Azure Machine Learning, Azure AI Foundry, Azure AI Search, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Azure AI Speech
- 执行闭环与运营: Dynamics 365, Dynamics 365 Supply Chain Management, Microsoft Teams, Microsoft Sentinel, Microsoft Security Copilot

## 展开的技术调用链路

| Source | Target | Data / Call | Purpose |
|---|---|---|---|
| 智能终端用户 | 智能终端设备 | 语音命令 | 用户向智能终端提出请求。 |
| 智能终端设备 | Azure AI Speech | 音频流 | 语音输入转写。 |
| Azure AI Bot Service | Microsoft Copilot Studio | 会话事件 | 编排对话流程和动作。 |
| Microsoft Copilot Studio | Azure AI Foundry | 任务与工具调用 | 调用模型、智能体和推理链路。 |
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
| 全球 IoT 设备/智能终端 (EMQX) | EMQX (EMQX) | 遥测、状态、事件、故障码 |  | 安全接入全球设备并按租户、区域、产品线隔离 Topic。 |
| EMQX (EMQX) | FlowMQ (FlowMQ) | 规范化设备消息 |  | 将设备消息汇入统一消息底座。 |
| FlowMQ (FlowMQ) | Kafka 分析管道 (Microsoft Fabric, Azure Machine Learning) | 实时消息流 |  | 供实时计算、特征工程和数据平台消费。 |
| FlowMQ (FlowMQ) | AMQP 业务系统 (Dynamics 365) | 事件、告警、业务状态 |  | 对接既有业务系统，避免重复 Broker。 |
| FlowMQ (FlowMQ) | MQTT 设备控制链路 (EMQX, FlowMQ) | 设备控制指令 |  | 复用同一消息流下发控制指令。 |
| Kafka 分析管道 (Microsoft Fabric, Azure Machine Learning) | DataLayers (DataLayers) | 时序遥测与事件明细 |  | 沉淀长期设备运行数据。 |
| DataLayers (DataLayers) | Microsoft Fabric (Microsoft Fabric, Power BI, Copilot for Power BI) | 时序数据、设备画像、服务记录 |  | 形成运营分析和 BI 指标。 |
| Microsoft Fabric (Microsoft Fabric, Power BI, Copilot for Power BI) | Azure Machine Learning (Azure Machine Learning) | 训练样本、特征、标签 |  | 训练异常检测、预测维护和备件需求模型。 |
| DataLayers (DataLayers) | Azure AI Foundry (Azure AI Foundry, Azure AI Search, Azure AI Bot Service, Microsoft 365 Agents SDK) | 设备上下文、历史故障、知识索引 |  | 支持诊断助手和自动问答。 |
| Azure AI Foundry (Azure AI Foundry, Azure AI Search, Azure AI Bot Service, Microsoft 365 Agents SDK) | Microsoft Copilot Studio (Microsoft Copilot Studio, Azure AI Speech) | 诊断建议、答案、行动方案 |  | 通过对话入口服务运营和售后人员。 |
| Azure Machine Learning (Azure Machine Learning) | FlowMQ (FlowMQ) | 异常评分、预测性维护告警 |  | 把模型结果回写消息流触发闭环。 |
| FlowMQ (FlowMQ) | Dynamics 365 / SCM (Dynamics 365, Dynamics 365 Supply Chain Management) | 告警、工单、备件需求 |  | 创建工单并联动库存和履约流程。 |
| Dynamics 365 / SCM (Dynamics 365, Dynamics 365 Supply Chain Management) | FlowMQ (FlowMQ) | 工单状态、处置结果、备件履约状态 |  | 将告警/工单回写至消息流，形成反馈回路。 |
| Dynamics 365 / SCM (Dynamics 365, Dynamics 365 Supply Chain Management) | Microsoft Teams (Microsoft Teams) | 处置任务、升级通知 |  | 组织跨团队协同。 |
| EMQX (EMQX) | Microsoft Sentinel / Security Copilot (Microsoft Sentinel, Microsoft Security Copilot) | 连接日志、认证失败、ACL 命中、安全事件 |  | 安全审计和风险治理。 |
| Microsoft Copilot Studio (Microsoft Copilot Studio, Azure AI Speech) | FlowMQ (FlowMQ) | 自然语言控制意图与设备命令 |  | 对话式智能终端闭环。 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|

## 名称修正记录

- Microsoft Security Copilt -> Microsoft Security Copilot

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 全球客户洞察与精细化运营 | 1业务场景区 | 时序数据与AI数据底座 | Azure Machine Learning, Azure AI Foundry, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 定义设备经营数据如何支撑客户分群、流失预测、续费和区域运营决策。 |
| 全球备件、库存与履约优化 | 1业务场景区 | 时序数据与AI数据底座 | Microsoft Fabric, Azure Machine Learning, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 定义设备故障与服务数据如何驱动备件预测、库存补货和履约排程。 |
| 多协议与多消息模式统一 | 2输入感知区 | Kafka与实时消息流 | Microsoft Copilot Studio, Dynamics 365, EMQX, FlowMQ | 用 FlowMQ + EMQX 统一 MQTT、Kafka、AMQP 等消息模式，减少多 Broker 并存。 |
| Kafka生态与企业数据平台集成 | 2输入感知区 | Kafka与实时消息流 | FlowMQ, EMQX, Microsoft Fabric, Azure Machine Learning | 让 Kafka 消费者、实时计算和数据平台直接复用设备消息流。 |
| 规则引擎可与实时数据预处理 | 2输入感知区 | 设备接入与数据治理 | EMQX, FlowMQ, DataLayers, Microsoft Fabric | 在消息进入下游前完成过滤、路由、字段补齐、Topic 规范化和轻量预聚合。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 提供 MQTT/TLS、认证授权、ACL、租户隔离和连接审计。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 沉淀设备遥测、事件和运行状态，支撑长期趋势分析与运营看板。 |
| 实时异常检测与预测性维护 | 3理解分析区 | 时序数据与AI数据底座 | Azure Machine Learning, DataLayers, Azure AI Foundry, FlowMQ, EMQX | 基于实时流和历史时序特征识别异常、预测故障并触发处置。 |
| 识别数据模式 | 3理解分析区 | 数据和预测分析 | Microsoft Fabric, Copilot for Power BI, Azure Machine Learning, Azure AI Search | 从设备、工单和业务数据中发现故障模式、区域差异和运营机会。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 面向运维团队提供设备诊断、根因分析和处置建议。 |
| 自然语言设备运营分析 | 4生成交互区 | 时序数据与AI数据底座 | Copilot for Power BI, Power BI, Microsoft Fabric, DataLayers | 让运营、售后和管理者用自然语言查询设备指标和故障趋势。 |
| 自动回答 | 4生成交互区 | 交流 | Azure AI Search, Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK | 基于知识库与历史工单自动回答常见设备、故障和服务问题。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 把异常告警转成 Dynamics 365 工单、Teams 协作和业务状态回写。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 将跨区域运维动作、安全事件和自动化策略统一编排并审计。 |
| 对话式智能终端闭环 | 5执行闭环区 | 设备接入与数据治理 | DataLayers, Azure AI Foundry, Azure AI Speech, Microsoft Copilot Studio, EMQX | 支持通过 Copilot/语音对设备查询、诊断、控制，并把结果回写消息流。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。


## Image2 Regeneration

- status: image2_replaced
- generated_at: 2026-06-08T10:00:35
- requested_size: 1792x1008
- image_size: 1792x1008
- deck_media_replaced: ppt/media/image1.png
