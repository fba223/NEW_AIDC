# 技术架构图

## 生成摘要

- 方案标题：视觉增强的设备安装、质检与现场诊断端到端方案
- 业务场景：场景 1.4：视觉增强的设备安装、质检与现场诊断
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-4/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-4/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 regeneration completed at 2026-06-08T09:56:04 and replaced fallback architecture.png.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 全球备件、库存与履约优化, 时序数据沉淀与运营分析 | 汇聚跨区域运营、备件、履约与质量数据，支撑湖仓、实时分析与报表。 |
| 2 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 全球备件、库存与履约优化, 全球客户洞察与精细化运营, 实时异常检测与预测性维护 | 训练和部署异常检测、故障预测、备件需求预测与质检模型。 |
| 3 | DataLayers | DataLayers | 数据底座与分析 | 全球备件、库存与履约优化, 全球客户洞察与精细化运营, 视觉增强的安装、质检与现场诊断, 设备安全接入, 设备日志、故障码与AI数据检索, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 对话式智能终端闭环, 全球统一运维与自动化处置 | 沉淀时序数据、设备状态、故障码、知识索引与运维分析数据。 |
| 4 | EMQX | EMQX | 设备接入与实时消息 | 全球备件、库存与履约优化, 全球客户洞察与精细化运营, 视觉增强的安装、质检与现场诊断, 设备安全接入, 实时异常检测与预测性维护, AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环, 全球统一运维与自动化处置 | 承接现场设备 MQTT 接入、遥测上报、事件分发与控制指令下发。 |
| 5 | Dynamics 365 Supply Chain Management | Dynamics 365 Supply Chain Management | 执行闭环与运营 | 全球备件、库存与履约优化, 全球客户洞察与精细化运营 | 驱动备件库存、采购、仓储和履约计划优化。 |
| 6 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 全球客户洞察与精细化运营, 视觉增强的安装、质检与现场诊断, 设备日志、故障码与AI数据检索, 实时异常检测与预测性维护, AI诊断与运维助手, 自动回答, 对话式智能终端闭环, 全球统一运维与自动化处置 | 编排多模态理解、诊断智能体、知识检索增强与模型评估治理。 |
| 7 | Azure AI Vision | Azure AI Vision | AI 与智能体 | 视觉增强的安装、质检与现场诊断 | 解析现场照片、铭牌、安装状态、缺陷图像和质检证据。 |
| 8 | Azure AI Document Intelligence | Azure AI Document Intelligence | AI 与智能体 | 视觉增强的安装、质检与现场诊断 | 抽取票据、维修单、验收单和非结构化表单中的关键字段。 |
| 9 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 设备安全接入, 全球统一运维与自动化处置 | 监控设备接入、数据管道和运维操作安全风险。 |
| 10 | Azure AI Search | Azure AI Search | AI 与智能体 | 设备日志、故障码与AI数据检索, 自动回答 | 索引设备日志、故障码、维修知识和图文文档，用于诊断检索增强。 |
| 11 | Power BI | Power BI | 数据底座与分析 | 时序数据沉淀与运营分析 | 展示设备健康、质量复核、备件预测和履约指标。 |
| 12 | FlowMQ | FlowMQ | 设备接入与实时消息 | 实时异常检测与预测性维护, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 | 将设备事件以 Kafka 兼容方式分发给实时计算、业务系统与闭环处置流程。 |
| 13 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | AI诊断与运维助手, 自动回答, 告警、工单与业务系统闭环, 对话式智能终端闭环 | 构建面向现场工程师和运维人员的诊断、问答与工单助手。 |
| 14 | Azure AI Bot Service | Azure AI Bot Service | AI 与智能体 | 自动回答 | 承载自动问答机器人渠道和对话运行时。 |
| 15 | Microsoft 365 Agents SDK | Microsoft 365 Agents SDK | AI 与智能体 | 自动回答 | 扩展自动回答和协同智能体能力。 |
| 16 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承接工单、客户服务、业务系统闭环与流程状态。 |
| 17 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 推送告警、协同处理和审批通知。 |
| 18 | Azure AI Speech | Azure AI Speech | AI 与智能体 | 对话式智能终端闭环 | 支持现场语音交互、语音指令和设备端闭环对话。 |
| 19 | Microsoft Security Copilot | Microsoft Security Copilt | 执行闭环与运营 | 全球统一运维与自动化处置 | 辅助安全运营人员分析接入异常、威胁与处置建议。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Microsoft Fabric | 数据底座与分析 |  | 全球备件、库存与履约优化, 时序数据沉淀与运营分析 |
| Azure Machine Learning | AI 与智能体 |  | 全球备件、库存与履约优化, 全球客户洞察与精细化运营, 实时异常检测与预测性维护 |
| DataLayers | 数据底座与分析 |  | 全球备件、库存与履约优化, 全球客户洞察与精细化运营, 视觉增强的安装、质检与现场诊断, 设备安全接入, 设备日志、故障码与AI数据检索, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 对话式智能终端闭环, 全球统一运维与自动化处置 |
| EMQX | 设备接入与实时消息 |  | 全球备件、库存与履约优化, 全球客户洞察与精细化运营, 视觉增强的安装、质检与现场诊断, 设备安全接入, 实时异常检测与预测性维护, AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环, 全球统一运维与自动化处置 |
| Dynamics 365 Supply Chain Management | 执行闭环与运营 |  | 全球备件、库存与履约优化, 全球客户洞察与精细化运营 |
| Azure AI Foundry | AI 与智能体 |  | 全球客户洞察与精细化运营, 视觉增强的安装、质检与现场诊断, 设备日志、故障码与AI数据检索, 实时异常检测与预测性维护, AI诊断与运维助手, 自动回答, 对话式智能终端闭环, 全球统一运维与自动化处置 |
| Azure AI Vision | AI 与智能体 |  | 视觉增强的安装、质检与现场诊断 |
| Azure AI Document Intelligence | AI 与智能体 |  | 视觉增强的安装、质检与现场诊断 |
| Microsoft Sentinel | 执行闭环与运营 |  | 设备安全接入, 全球统一运维与自动化处置 |
| Azure AI Search | AI 与智能体 |  | 设备日志、故障码与AI数据检索, 自动回答 |
| Power BI | 数据底座与分析 |  | 时序数据沉淀与运营分析 |
| FlowMQ | 设备接入与实时消息 |  | 实时异常检测与预测性维护, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 |
| Microsoft Copilot Studio | AI 与智能体 |  | AI诊断与运维助手, 自动回答, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| Azure AI Bot Service | AI 与智能体 |  | 自动回答 |
| Microsoft 365 Agents SDK | AI 与智能体 |  | 自动回答 |
| Dynamics 365 | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Microsoft Teams | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Azure AI Speech | AI 与智能体 |  | 对话式智能终端闭环 |
| Microsoft Security Copilot | 执行闭环与运营 | Microsoft Security Copilt | 全球统一运维与自动化处置 |

## 背景区域

- 数据底座与分析: Microsoft Fabric, DataLayers, Power BI
- AI 与智能体: Azure Machine Learning, Azure AI Foundry, Azure AI Vision, Azure AI Document Intelligence, Azure AI Search, Microsoft Copilot Studio, Azure AI Bot Service, Microsoft 365 Agents SDK, Azure AI Speech
- 设备接入与实时消息: EMQX, FlowMQ
- 执行闭环与运营: Dynamics 365 Supply Chain Management, Microsoft Sentinel, Dynamics 365, Microsoft Teams, Microsoft Security Copilot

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
| 现场设备/铭牌/票据/维修单/照片 | EMQX (EMQX) | 设备遥测、状态、错误码 | MQTT/TLS/ACL | 设备安全接入与事件上报 |
| 现场设备/铭牌/票据/维修单/照片 | Azure AI Vision + Document Intelligence (Azure AI Vision, Azure AI Document Intelligence) | 现场照片、铭牌、票据、维修单 | 移动端上传/API | 多模态解析和字段抽取 |
| EMQX (EMQX) | FlowMQ (FlowMQ) | 设备事件流 | Kafka兼容流 | 复用实时消费和AI数据管道 |
| EMQX (EMQX) | DataLayers (DataLayers) | 时序遥测、连接状态、故障码 | 流式写入 | 统一沉淀设备运行历史 |
| Azure AI Vision + Document Intelligence (Azure AI Vision, Azure AI Document Intelligence) | DataLayers (DataLayers) | 图文元数据、抽取字段、质检证据 | 结构化入库 | 关联现场证据与设备历史 |
| DataLayers (DataLayers) | Azure AI Search (Azure AI Search) | 日志、故障码、维修知识、文档片段 | 索引同步 | 支持诊断RAG检索 |
| DataLayers (DataLayers) | Microsoft Fabric (Microsoft Fabric, Power BI) | 运营、库存、履约、质量数据 | 湖仓同步/实时分析 | 跨域分析与报表 |
| Microsoft Fabric (Microsoft Fabric, Power BI) | Azure Machine Learning + Azure AI Foundry (Azure Machine Learning, Azure AI Foundry) | 特征、训练集、运营指标 | 特征工程/模型训练 | 预测异常、备件需求和维护风险 |
| Azure AI Search (Azure AI Search) | Azure Machine Learning + Azure AI Foundry (Azure Machine Learning, Azure AI Foundry) | 知识检索上下文 | RAG检索 | 增强诊断与问答准确性 |
| Azure Machine Learning + Azure AI Foundry (Azure Machine Learning, Azure AI Foundry) | Copilot Studio / Bot Service / Agents SDK (Microsoft Copilot Studio, Azure AI Bot Service, Microsoft 365 Agents SDK, Azure AI Speech) | 诊断结论、推荐操作、置信度、引用证据 | Agent/API | 面向工程师生成可解释建议 |
| Copilot Studio / Bot Service / Agents SDK (Microsoft Copilot Studio, Azure AI Bot Service, Microsoft 365 Agents SDK, Azure AI Speech) | Dynamics 365 / Supply Chain Management (Dynamics 365, Dynamics 365 Supply Chain Management) | 工单、服务建议、备件需求 | 业务连接器/API | 业务系统闭环 |
| Copilot Studio / Bot Service / Agents SDK (Microsoft Copilot Studio, Azure AI Bot Service, Microsoft 365 Agents SDK, Azure AI Speech) | Microsoft Teams (Microsoft Teams) | 告警通知、协同摘要、审批请求 | 消息推送 | 运维协同处理 |
| Dynamics 365 / Supply Chain Management (Dynamics 365, Dynamics 365 Supply Chain Management) | FlowMQ (FlowMQ) | 处置状态、工单反馈、库存结果 | 事件回写 | 处理结果回写消息流 |
| Copilot Studio / Bot Service / Agents SDK (Microsoft Copilot Studio, Azure AI Bot Service, Microsoft 365 Agents SDK, Azure AI Speech) | EMQX (EMQX) | 安全确认后的控制指令 | 指令Topic/API | 终端对话式控制和自动化处置 |
| EMQX (EMQX) | Microsoft Sentinel + Security Copilot (Microsoft Sentinel, Microsoft Security Copilot) | 接入日志、异常连接、操作审计 | 安全日志转发 | 安全监控和威胁分析 |
| Microsoft Sentinel + Security Copilot (Microsoft Sentinel, Microsoft Security Copilot) | Copilot Studio / Bot Service / Agents SDK (Microsoft Copilot Studio, Azure AI Bot Service, Microsoft 365 Agents SDK, Azure AI Speech) | 安全风险和处置建议 | 安全助手反馈 | 在闭环处置前加入安全约束 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|

## 名称修正记录

- Microsoft Security Copilt -> Microsoft Security Copilot

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 全球备件、库存与履约优化 | 1业务场景区 | 时序数据与AI数据底座 | Microsoft Fabric, Azure Machine Learning, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 定义售后、备件、库存、客户运营和履约优化的业务目标。 |
| 全球客户洞察与精细化运营 | 1业务场景区 | 时序数据与AI数据底座 | Azure Machine Learning, Azure AI Foundry, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 定义售后、备件、库存、客户运营和履约优化的业务目标。 |
| 视觉增强的安装、质检与现场诊断 | 2输入感知区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, Azure AI Vision, DataLayers, Azure AI Document Intelligence | 采集并结构化现场图文资料、设备遥测、日志和故障码。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 采集并结构化现场图文资料、设备遥测、日志和故障码。 |
| 设备日志、故障码与AI数据检索 | 2输入感知区 | 时序数据与AI数据底座 | Azure AI Foundry, DataLayers, Azure AI Search | 采集并结构化现场图文资料、设备遥测、日志和故障码。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 沉淀时序数据并进行异常检测、质检复核和预测性维护分析。 |
| 实时异常检测与预测性维护 | 3理解分析区 | 时序数据与AI数据底座 | Azure Machine Learning, DataLayers, Azure AI Foundry, FlowMQ, EMQX | 沉淀时序数据并进行异常检测、质检复核和预测性维护分析。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 生成诊断建议、自动问答和面向运维人员的交互入口。 |
| 自动回答 | 4生成交互区 | 交流 | Azure AI Search, Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK | 生成诊断建议、自动问答和面向运维人员的交互入口。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 联动工单、协同消息、安全运营与设备自动化处置。 |
| 对话式智能终端闭环 | 5执行闭环区 | 设备接入与数据治理 | DataLayers, Azure AI Foundry, Azure AI Speech, Microsoft Copilot Studio, EMQX | 联动工单、协同消息、安全运营与设备自动化处置。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 联动工单、协同消息、安全运营与设备自动化处置。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。


## Image2 Regeneration

- status: image2_replaced
- generated_at: 2026-06-08T09:56:04
- requested_size: 1792x1008
- image_size: 1792x1008
- deck_media_replaced: ppt/media/image1.png
