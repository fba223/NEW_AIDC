# 技术架构图

## 生成摘要

- 方案标题：场景 2.1：多区域就近接入 + 本地合规 + 全球洞察
- 业务场景：设备按区域就近低时延接入，敏感数据本地合规处理，脱敏聚合后跨境汇聚，总部通过 AI 驱动的全球经营视图实现统一洞察与闭环运营。
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-1/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-1/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 regeneration completed at 2026-06-08T09:57:16 and replaced fallback architecture.png.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 获得市场洞察, 实时异常检测与预测性维护 | 用于需求预测、备件优化、异常检测与预测性维护模型训练/推理。 |
| 2 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 全球客户洞察与精细化运营, 获得市场洞察, 实时异常检测与预测性维护, 简化数据分析, AI诊断与运维助手, 生成上下文文本, 全球统一运维与自动化处置 | 构建诊断、分析、生成和运维智能体能力。 |
| 3 | DataLayers | DataLayers | 数据底座与分析 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, 跨域集群与主题级数据互通, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置 | 负责本地数据沉淀、合规处理、脱敏聚合和跨域数据治理。 |
| 4 | EMQX | EMQX | 设备接入与实时消息 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, 跨域集群与主题级数据互通, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 | 承载区域设备 MQTT/多协议接入、主题路由、规则处理与边缘侧消息流。 |
| 5 | Dynamics 365 Supply Chain Management | Dynamics 365 Supply Chain Management | 执行闭环与运营 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化 | 承接备件、库存、履约和供应链优化闭环。 |
| 6 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 全球备件、库存与履约优化, 跨域集群与主题级数据互通, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 自然语言设备运营分析 | 承载总部统一数据湖仓、运营分析和跨区域聚合建模。 |
| 7 | Azure AI Language | Azure AI Language | AI 与智能体 | 获得市场洞察, 简化数据分析, 生成上下文文本 | 支撑市场文本理解、简化分析和上下文生成。 |
| 8 | Azure Maps | Azure Maps | AI 与智能体 | 获得市场洞察 | 补充区域市场、位置和履约网络洞察。 |
| 9 | Bing Search API | Bing Search API | AI 与智能体 | 获得市场洞察 | 引入外部市场信息与公开数据源。 |
| 10 | Power BI | Power BI | AI 与智能体 | 获得市场洞察, 时序数据沉淀与运营分析, 自然语言设备运营分析 | 面向总部和区域团队提供经营视图与指标看板。 |
| 11 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 设备安全接入, 跨域集群与主题级数据互通, 全球统一运维与自动化处置 | 监测设备接入、跨域数据流与安全事件。 |
| 12 | FlowMQ | FlowMQ | 设备接入与实时消息 | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 | 提供 Kafka 生态与企业数据平台之间的高吞吐流式集成。 |
| 13 | Copilot for Power BI | Copilot for Power BI | AI 与智能体 | 简化数据分析, 自然语言设备运营分析 | 让业务用户用自然语言查询全球运营与设备数据。 |
| 14 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | AI诊断与运维助手, 生成上下文文本, 告警、工单与业务系统闭环 | 编排运维助手、业务问答和告警处置对话流程。 |
| 15 | Microsoft 365 Agents SDK | Microsoft 365 Agents SDK | 支撑服务 | 生成上下文文本 | 支撑该场景中的专业能力或外部数据集成。 |
| 16 | Microsoft 365 Copilot | Microsoft 365 Copilot | 支撑服务 | 生成上下文文本 | 支撑该场景中的专业能力或外部数据集成。 |
| 17 | Microsoft Security Copilot | Microsoft Security Copilt | 执行闭环与运营 | 全球统一运维与自动化处置 | 辅助安全运营分析、处置建议与合规审计。 |
| 18 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承接告警、工单和业务流程记录。 |
| 19 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 把告警、工单协同和处置通知推送给运营团队。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Azure Machine Learning | AI 与智能体 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 获得市场洞察, 实时异常检测与预测性维护 |
| Azure AI Foundry | AI 与智能体 |  | 全球客户洞察与精细化运营, 获得市场洞察, 实时异常检测与预测性维护, 简化数据分析, AI诊断与运维助手, 生成上下文文本, 全球统一运维与自动化处置 |
| DataLayers | 数据底座与分析 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, 跨域集群与主题级数据互通, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置 |
| EMQX | 设备接入与实时消息 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, 跨域集群与主题级数据互通, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 |
| Dynamics 365 Supply Chain Management | 执行闭环与运营 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化 |
| Microsoft Fabric | 数据底座与分析 |  | 全球备件、库存与履约优化, 跨域集群与主题级数据互通, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Azure AI Language | AI 与智能体 |  | 获得市场洞察, 简化数据分析, 生成上下文文本 |
| Azure Maps | AI 与智能体 |  | 获得市场洞察 |
| Bing Search API | AI 与智能体 |  | 获得市场洞察 |
| Power BI | AI 与智能体 |  | 获得市场洞察, 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Microsoft Sentinel | 执行闭环与运营 |  | 设备安全接入, 跨域集群与主题级数据互通, 全球统一运维与自动化处置 |
| FlowMQ | 设备接入与实时消息 |  | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 |
| Copilot for Power BI | AI 与智能体 |  | 简化数据分析, 自然语言设备运营分析 |
| Microsoft Copilot Studio | AI 与智能体 |  | AI诊断与运维助手, 生成上下文文本, 告警、工单与业务系统闭环 |
| Microsoft 365 Agents SDK | 支撑服务 |  | 生成上下文文本 |
| Microsoft 365 Copilot | 支撑服务 |  | 生成上下文文本 |
| Microsoft Security Copilot | 执行闭环与运营 | Microsoft Security Copilt | 全球统一运维与自动化处置 |
| Dynamics 365 | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Microsoft Teams | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |

## 背景区域

- AI 与智能体: Azure Machine Learning, Azure AI Foundry, Azure AI Language, Azure Maps, Bing Search API, Power BI, Copilot for Power BI, Microsoft Copilot Studio
- 数据底座与分析: DataLayers, Microsoft Fabric
- 设备接入与实时消息: EMQX, FlowMQ
- 执行闭环与运营: Dynamics 365 Supply Chain Management, Microsoft Sentinel, Microsoft Security Copilot, Dynamics 365, Microsoft Teams
- 支撑服务: Microsoft 365 Agents SDK, Microsoft 365 Copilot

## 展开的技术调用链路

| Source | Target | Data / Call | Purpose |
|---|---|---|---|
| 智能终端用户 | 智能终端设备 | 语音命令 | 用户向智能终端提出请求。 |
| Microsoft Copilot Studio | Azure AI Foundry | 任务与工具调用 | 调用模型、智能体和推理链路。 |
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
| 区域设备与网关 | EMQX 区域接入集群 | 遥测、状态、故障码、告警 |  | 区域就近低时延接入 |
| EMQX 区域接入集群 | DataLayers 本地合规数据层 | 敏感明细与时序数据 |  | 本地处理和合规沉淀 |
| EMQX 区域接入集群 | FlowMQ/Kafka 流式集成 | 脱敏事件和主题流 |  | 跨域主题级互通 |
| DataLayers 本地合规数据层 | Microsoft Fabric 全球湖仓 | 脱敏聚合指标和特征 |  | 总部全球汇聚分析 |
| Microsoft Fabric 全球湖仓 | Azure Machine Learning 预测模型 | 特征集和历史时序 |  | 异常检测与预测性维护 |
| Microsoft Fabric 全球湖仓 | Power BI 全球经营视图 | 经营指标和聚合模型 |  | 总部统一洞察 |
| Power BI 全球经营视图 | Copilot for Power BI 自然语言分析 | 语义模型与指标 |  | 自然语言运营分析 |
| Azure AI Foundry 运维智能体 | Azure AI Search 知识检索 | 设备日志、知识库、工单上下文 |  | 生成诊断建议 |
| Azure AI Foundry 运维智能体 | Microsoft Copilot Studio 运维助手 | 处置建议和上下文 |  | 面向用户交互 |
| Microsoft Copilot Studio 运维助手 | Dynamics 365 工单与业务系统 | 告警、工单、处置任务 |  | 业务闭环 |
| Dynamics 365 工单与业务系统 | Microsoft Teams 协同通知 | 工单状态和协同消息 |  | 通知与协作 |
| Dynamics 365 工单与业务系统 | EMQX 区域接入集群 | 处置结果和控制事件 |  | 告警/工单回写至消息流 |
| Microsoft Sentinel 安全监控 | Microsoft Security Copilot 安全分析 | 安全事件和审计日志 |  | 安全运营辅助处置 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|

## 名称修正记录

- Microsoft Security Copilt -> Microsoft Security Copilot

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 全球客户洞察与精细化运营 | 1业务场景区 | 时序数据与AI数据底座 | Azure Machine Learning, Azure AI Foundry, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 定义全球客户洞察、备件库存履约与市场洞察的业务目标。 |
| 全球备件、库存与履约优化 | 1业务场景区 | 时序数据与AI数据底座 | Microsoft Fabric, Azure Machine Learning, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 定义全球客户洞察、备件库存履约与市场洞察的业务目标。 |
| 获得市场洞察 | 1业务场景区 | 数据和预测分析 | Azure Machine Learning, Azure AI Foundry, Azure AI Language, Azure Maps, Bing Search API, Power BI | 定义全球客户洞察、备件库存履约与市场洞察的业务目标。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 规范设备安全接入、跨域主题互通、Topic/Schema 治理和实时预处理。 |
| 跨域集群与主题级数据互通 | 2输入感知区 | 设备接入与数据治理 | EMQX, DataLayers, Microsoft Fabric, Microsoft Sentinel | 规范设备安全接入、跨域主题互通、Topic/Schema 治理和实时预处理。 |
| Topic、Schema与设备数据规范治理 | 2输入感知区 | 设备接入与数据治理 | Microsoft Fabric, DataLayers, EMQX | 规范设备安全接入、跨域主题互通、Topic/Schema 治理和实时预处理。 |
| 规则引擎可与实时数据预处理 | 2输入感知区 | 设备接入与数据治理 | EMQX, FlowMQ, DataLayers, Microsoft Fabric | 规范设备安全接入、跨域主题互通、Topic/Schema 治理和实时预处理。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 沉淀时序数据并进行异常检测、预测性维护和分析简化。 |
| 实时异常检测与预测性维护 | 3理解分析区 | 时序数据与AI数据底座 | Azure Machine Learning, DataLayers, Azure AI Foundry, FlowMQ, EMQX | 沉淀时序数据并进行异常检测、预测性维护和分析简化。 |
| 简化数据分析 | 3理解分析区 | 数据和预测分析 | Azure AI Language, Azure AI Foundry, Copilot for Power BI | 沉淀时序数据并进行异常检测、预测性维护和分析简化。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 提供 AI 运维助手、自然语言分析和上下文生成交互。 |
| 自然语言设备运营分析 | 4生成交互区 | 时序数据与AI数据底座 | Copilot for Power BI, Power BI, Microsoft Fabric, DataLayers | 提供 AI 运维助手、自然语言分析和上下文生成交互。 |
| 生成上下文文本 | 4生成交互区 | 文本处理 | Azure AI Foundry, Azure AI Language, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Microsoft 365 Copilot | 提供 AI 运维助手、自然语言分析和上下文生成交互。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 把处置动作、告警和工单回写到消息流与业务系统。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 把处置动作、告警和工单回写到消息流与业务系统。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。


## Image2 Regeneration

- status: image2_replaced
- generated_at: 2026-06-08T09:57:16
- requested_size: 1792x1008
- image_size: 1792x1008
- deck_media_replaced: ppt/media/image1.png
