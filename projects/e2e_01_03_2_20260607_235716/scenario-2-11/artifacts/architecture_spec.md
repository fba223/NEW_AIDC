# 技术架构图

## 生成摘要

- 方案标题：场景 2.11：数据合规、审计与风险预测
- 业务场景：数据合规、审计追踪与风险预测一体化治理
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-11/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-11/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 regeneration completed at 2026-06-08T09:58:32 and replaced fallback architecture.png.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 预测风险或欺诈, Kafka实时数据流, Topic、Schema与设备数据规范治理, 时序数据沉淀与运营分析, 自然语言设备运营分析 | 湖仓建模、运营指标分析、风险画像与 BI 语义层 |
| 2 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 预测风险或欺诈, 安全运营, 实时异常检测与预测性维护, 汇总文本, AI诊断与运维助手, 全球统一运维与自动化处置 | AI 应用、诊断助手与智能体编排能力 |
| 3 | Azure Sentinel | Azure Sentinel | 执行闭环与运营 | 预测风险或欺诈, 检测异常 | 安全事件检测与 SIEM/SOAR 入口 |
| 4 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 预测风险或欺诈, 检测异常, 实时异常检测与预测性维护 | 异常检测、风险预测、告警降噪与模型服务 |
| 5 | Dynamics 365 Fraud Protection | Dynamics 365 Fraud Protection | 执行闭环与运营 | 预测风险或欺诈 | 欺诈风险业务规则与风险评分联动 |
| 6 | Microsoft 365 Copilot | Microsoft 365 Copilot | AI 与智能体 | 安全运营 | 安全运营与知识协作入口 |
| 7 | Microsoft Security Copilot | Microsoft Security Copilt | AI 与智能体 | 安全运营, loT接入安全审计与风险治理, 全球统一运维与自动化处置 | 安全事件研判、威胁摘要、影响范围与处置建议 |
| 8 | Agent Service | Agent Service | AI 与智能体 | 安全运营 | 安全运营智能体运行与任务编排 |
| 9 | DataLayers | DataLayers | 数据底座与分析 | 设备安全接入, loT接入安全审计与风险治理, Topic、Schema与设备数据规范治理, 实时异常检测与预测性维护, 时序数据沉淀与运营分析, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置 | 长期时序审计留存、热温冷数据分层、合规追溯与 AI 检索底座 |
| 10 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 设备安全接入, loT接入安全审计与风险治理, 全球统一运维与自动化处置 | 安全告警汇聚、事件调查与自动化响应 |
| 11 | EMQX | EMQX | 设备接入与实时消息 | 设备安全接入, loT接入安全审计与风险治理, Kafka实时数据流, Topic、Schema与设备数据规范治理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 | 区域化 MQTT 接入控制、Topic/ACL 治理、设备连接与事件入口 |
| 12 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | Kafka实时数据流, 告警、工单与业务系统闭环 | 工单、客服、运营或供应链业务闭环 |
| 13 | FlowMQ | FlowMQ | 设备接入与实时消息 | Kafka实时数据流, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 | 统一 Kafka 事件流，承接遥测、告警、工单与安全事件回写 |
| 14 | Azure AI Custom Vision | Azure AI Custom Vision | AI 与智能体 | 检测异常 | 图像/视觉异常检测能力补充 |
| 15 | Power BI | Power BI | 数据底座与分析 | 时序数据沉淀与运营分析, 自然语言设备运营分析 | 运营合规看板与趋势可视化 |
| 16 | Azure AI Language | Azure AI Language | AI 与智能体 | 汇总文本 | 文本摘要、事件描述理解与报告提炼 |
| 17 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | 汇总文本, AI诊断与运维助手, 告警、工单与业务系统闭环 | 运维助手、自然语言交互与业务流程编排 |
| 18 | Microsoft Teams Premium | Microsoft Teams Premium | AI 与智能体 | 汇总文本 | 安全/审计摘要在协作会议与记录中的沉淀 |
| 19 | Microsoft 365 Agents SDK | Microsoft 365 Agents SDK | AI 与智能体 | 汇总文本 | 面向 M365 协作场景的智能体扩展 |
| 20 | Copilot for Power BI | Copilot for Power BI | 数据底座与分析 | 自然语言设备运营分析 | 自然语言查询运营指标与异常趋势 |
| 21 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 告警协同、工单通知与跨团队处置沟通 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Microsoft Fabric | 数据底座与分析 |  | 预测风险或欺诈, Kafka实时数据流, Topic、Schema与设备数据规范治理, 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Azure AI Foundry | AI 与智能体 |  | 预测风险或欺诈, 安全运营, 实时异常检测与预测性维护, 汇总文本, AI诊断与运维助手, 全球统一运维与自动化处置 |
| Azure Sentinel | 执行闭环与运营 |  | 预测风险或欺诈, 检测异常 |
| Azure Machine Learning | AI 与智能体 |  | 预测风险或欺诈, 检测异常, 实时异常检测与预测性维护 |
| Dynamics 365 Fraud Protection | 执行闭环与运营 |  | 预测风险或欺诈 |
| Microsoft 365 Copilot | AI 与智能体 |  | 安全运营 |
| Microsoft Security Copilot | AI 与智能体 | Microsoft Security Copilt | 安全运营, loT接入安全审计与风险治理, 全球统一运维与自动化处置 |
| Agent Service | AI 与智能体 |  | 安全运营 |
| DataLayers | 数据底座与分析 |  | 设备安全接入, loT接入安全审计与风险治理, Topic、Schema与设备数据规范治理, 实时异常检测与预测性维护, 时序数据沉淀与运营分析, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置 |
| Microsoft Sentinel | 执行闭环与运营 |  | 设备安全接入, loT接入安全审计与风险治理, 全球统一运维与自动化处置 |
| EMQX | 设备接入与实时消息 |  | 设备安全接入, loT接入安全审计与风险治理, Kafka实时数据流, Topic、Schema与设备数据规范治理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 |
| Dynamics 365 | 执行闭环与运营 |  | Kafka实时数据流, 告警、工单与业务系统闭环 |
| FlowMQ | 设备接入与实时消息 |  | Kafka实时数据流, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 |
| Azure AI Custom Vision | AI 与智能体 |  | 检测异常 |
| Power BI | 数据底座与分析 |  | 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Azure AI Language | AI 与智能体 |  | 汇总文本 |
| Microsoft Copilot Studio | AI 与智能体 |  | 汇总文本, AI诊断与运维助手, 告警、工单与业务系统闭环 |
| Microsoft Teams Premium | AI 与智能体 |  | 汇总文本 |
| Microsoft 365 Agents SDK | AI 与智能体 |  | 汇总文本 |
| Copilot for Power BI | 数据底座与分析 |  | 自然语言设备运营分析 |
| Microsoft Teams | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |

## 背景区域

- 数据底座与分析: Microsoft Fabric, DataLayers, Power BI, Copilot for Power BI
- AI 与智能体: Azure AI Foundry, Azure Machine Learning, Microsoft 365 Copilot, Microsoft Security Copilot, Agent Service, Azure AI Custom Vision, Azure AI Language, Microsoft Copilot Studio, Microsoft Teams Premium, Microsoft 365 Agents SDK
- 执行闭环与运营: Azure Sentinel, Dynamics 365 Fraud Protection, Microsoft Sentinel, Dynamics 365, Microsoft Teams
- 设备接入与实时消息: EMQX, FlowMQ

## 展开的技术调用链路

| Source | Target | Data / Call | Purpose |
|---|---|---|---|
| 智能终端用户 | 智能终端设备 | 语音命令 | 用户向智能终端提出请求。 |
| Microsoft Copilot Studio | Azure AI Foundry | 任务与工具调用 | 调用模型、智能体和推理链路。 |
| Microsoft 365 Copilot | Agent Service | 业务用户请求 | 承载客户服务和决策制定入口。 |
| Microsoft 365 Agents SDK | Agent Service | 自定义 agent 扩展 | 扩展任务、插件和业务连接能力。 |
| Agent Service | Azure AI Foundry | agent 任务 | 把业务任务交给 AI 中枢执行。 |
| 智能终端设备 | EMQX | MQTT 遥测与事件 | 接入设备状态、日志和控制回执。 |
| EMQX | FlowMQ | 实时消息流 | 路由设备事件和告警。 |
| FlowMQ | DataLayers | 清洗后的时序事件 | 进入设备数据底座。 |
| DataLayers | Microsoft Fabric | 时序数据与分析数据 | 进入湖仓和实时分析。 |
| Microsoft Fabric | Azure Machine Learning | 特征与历史趋势 | 训练和部署异常检测模型。 |
| Azure Machine Learning | Azure AI Foundry | 异常结论与评分 | 辅助智能体诊断和决策。 |
| 智能终端设备 | Azure AI Custom Vision | 设备图像或状态截图 | 识别视觉类异常。 |
| Azure AI Custom Vision | Azure AI Foundry | 视觉异常结果 | 补充诊断上下文。 |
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
| 全球设备与边缘网关 | EMQX | 遥测、状态、日志、认证与 ACL 事件 |  | 区域化安全接入与接入审计 |
| EMQX | FlowMQ | 设备事件、告警、审计消息 |  | 统一事件流与下游解耦 |
| FlowMQ | DataLayers | 时序遥测、告警、审计流水 |  | 长期留存、合规追溯与历史查询 |
| FlowMQ | Microsoft Fabric | 实时主题与运营事件 |  | 湖仓建模、特征构建和指标分析 |
| DataLayers | Azure Machine Learning | 历史基线、设备指标、故障码与风险标签 |  | 异常检测、风险预测与告警降噪 |
| Microsoft Fabric | Azure Machine Learning | 特征表、风险样本与运营指标 |  | 训练和部署风险预测模型 |
| Azure Machine Learning | Microsoft Sentinel | 风险评分、异常告警、置信度与解释 |  | 安全事件统一研判与响应 |
| Microsoft Sentinel | Microsoft Security Copilot | 安全事件、上下文、威胁情报与影响范围 |  | 生成事件摘要、根因线索和处置建议 |
| DataLayers | Azure AI Foundry | 历史趋势、审计记录、知识上下文 |  | 运维诊断助手和合规问答 |
| Microsoft Fabric | Power BI / Copilot for Power BI | 运营语义模型与合规指标 |  | 自然语言设备运营分析 |
| Microsoft Security Copilot | Microsoft Copilot Studio | 处置建议、工单上下文、通知内容 |  | 触发自动化处置与协作流程 |
| Microsoft Copilot Studio | Dynamics 365 | 告警工单、客户/资产信息、处理状态 |  | 创建与跟踪工单闭环 |
| Microsoft Copilot Studio | Microsoft Teams | 告警摘要、审批与协作通知 |  | 跨团队协作处置 |
| Dynamics 365 | FlowMQ | 工单状态、处置结果、复盘标签 |  | 安全事件/告警回写至消息流，补全闭环 |
| Microsoft Sentinel | FlowMQ | 安全事件状态、自动化响应结果 |  | 把安全结论同步回统一事件流 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|

## 名称修正记录

- Microsoft Security Copilt -> Microsoft Security Copilot

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 预测风险或欺诈 | 1业务场景区 | 数据和预测分析 | Microsoft Fabric, Azure AI Foundry, Azure Sentinel, Azure Machine Learning, Dynamics 365 Fraud Protection | 定义以风险预测和欺诈识别为核心的业务治理目标。 |
| 安全运营 | 1业务场景区 | 智能体 | Microsoft 365 Copilot, Azure AI Foundry, Microsoft Security Copilot, Agent Service | 将安全团队工作升级为智能体辅助的威胁研判与响应。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 建立区域化、可审计的设备接入入口。 |
| loT接入安全审计与风险治理 | 2输入感知区 | 设备接入与数据治理 | EMQX, Microsoft Security Copilot, DataLayers, Microsoft Sentinel | 采集接入安全事件并形成审计与风险处置闭环。 |
| Kafka实时数据流 | 2输入感知区 | Kafka与实时消息流 | Microsoft Fabric, Dynamics 365, EMQX, FlowMQ | 把设备、告警和工单事件统一进入实时流。 |
| Topic、Schema与设备数据规范治理 | 2输入感知区 | 设备接入与数据治理 | Microsoft Fabric, DataLayers, EMQX | 用统一数据规范保证后续分析、审计和模型训练质量。 |
| 检测异常 | 3理解分析区 | 数据和预测分析 | Azure Machine Learning, Azure Sentinel, Azure AI Custom Vision | 提供跨数据流的异常模式检测能力。 |
| 实时异常检测与预测性维护 | 3理解分析区 | 时序数据与AI数据底座 | Azure Machine Learning, DataLayers, Azure AI Foundry, FlowMQ, EMQX | 将实时流、历史时序和机器学习结合做风险预测。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 沉淀长期审计数据并形成运营分析底座。 |
| 汇总文本 | 3理解分析区 | 文本处理 | Azure AI Language, Azure AI Foundry, Microsoft Copilot Studio, Microsoft Teams Premium, Microsoft 365 Agents SDK | 把告警、审计记录和事件报告提炼为安全研判摘要。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 面向运维与安全人员生成诊断解释和处置建议。 |
| 自然语言设备运营分析 | 4生成交互区 | 时序数据与AI数据底座 | Copilot for Power BI, Power BI, Microsoft Fabric, DataLayers | 用自然语言查询合规、风险和运营指标。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 把策略模板、监控指标和处置动作标准化到全球区域。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 将安全事件、工单状态和处理结果回写消息流形成闭环。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。


## Image2 Regeneration

- status: image2_replaced
- generated_at: 2026-06-08T09:58:32
- requested_size: 1792x1008
- image_size: 1792x1008
- deck_media_replaced: ppt/media/image1.png
