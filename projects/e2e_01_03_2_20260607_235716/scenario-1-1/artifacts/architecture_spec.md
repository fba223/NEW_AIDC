# 技术架构图

## 生成摘要

- 方案标题：场景 1.1：对话式智能终端闭环
- 业务场景：对话式智能终端闭环
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-1/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-1/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 regeneration completed at 2026-06-08T09:52:36 and replaced fallback architecture.png.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 客户服务, 决策制定, 启用语音命令, 了解用户意图, 自动回答, 将文本转换为语音, AI诊断与运维助手, 对话式智能终端闭环, 自动化家庭运营, 全球统一运维与自动化处置 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 2 | Microsoft 365 Copilot | Microsoft 365 Copilot | AI 与智能体 | 客户服务, 决策制定 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 3 | Agent Service | Agent Service | AI 与智能体 | 客户服务, 决策制定 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 4 | Azure AI Language | Azure AI Language | AI 与智能体 | 启用语音命令, 了解用户意图, 将文本转换为语音 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 5 | DataLayers | DataLayers | 数据底座与分析 | 设备安全接入, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, AI诊断与运维助手, 对话式智能终端闭环, 全球统一运维与自动化处置 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 6 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 设备安全接入, 全球统一运维与自动化处置 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 7 | EMQX | EMQX | 设备接入与实时消息 | 设备安全接入, 规则引擎可与实时数据预处理, AI诊断与运维助手, 对话式智能终端闭环, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 8 | FlowMQ | FlowMQ | 设备接入与实时消息 | 规则引擎可与实时数据预处理, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 9 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 10 | Azure AI Bot Service | Azure AI Bot Service | AI 与智能体 | 了解用户意图, 自动回答 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 11 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | 了解用户意图, 自动回答, AI诊断与运维助手, 对话式智能终端闭环, 告警、工单与业务系统闭环 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 12 | Microsoft 365 Agents SDK | Microsoft 365 Agents SDK | AI 与智能体 | 了解用户意图, 自动回答 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 13 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 检测异常 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 14 | Azure Sentinel | Azure Sentinel | 执行闭环与运营 | 检测异常 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 15 | Azure AI Custom Vision | Azure AI Custom Vision | AI 与智能体 | 检测异常 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 16 | Power BI | Power BI | 数据底座与分析 | 时序数据沉淀与运营分析 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 17 | Azure AI Search | Azure AI Search | AI 与智能体 | 自动回答 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 18 | Azure AI Speech | Azure AI Speech | AI 与智能体 | 对话式智能终端闭环 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 19 | Azure Digital Twins | Azure Digital Twins | 执行闭环与运营 | 自动化家庭运营 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 20 | Azure IoT Operations | Azure loT Operations | 执行闭环与运营 | 自动化家庭运营 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 21 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | 告警、工单与业务系统闭环 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 22 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |
| 23 | Microsoft Security Copilot | Microsoft Security Copilt | 执行闭环与运营 | 全球统一运维与自动化处置 | 支撑“对话理解-实时消息-数据分析-执行闭环”中的相关能力。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Azure AI Foundry | AI 与智能体 |  | 客户服务, 决策制定, 启用语音命令, 了解用户意图, 自动回答, 将文本转换为语音, AI诊断与运维助手, 对话式智能终端闭环, 自动化家庭运营, 全球统一运维与自动化处置 |
| Microsoft 365 Copilot | AI 与智能体 |  | 客户服务, 决策制定 |
| Agent Service | AI 与智能体 |  | 客户服务, 决策制定 |
| Azure AI Language | AI 与智能体 |  | 启用语音命令, 了解用户意图, 将文本转换为语音 |
| DataLayers | 数据底座与分析 |  | 设备安全接入, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, AI诊断与运维助手, 对话式智能终端闭环, 全球统一运维与自动化处置 |
| Microsoft Sentinel | 执行闭环与运营 |  | 设备安全接入, 全球统一运维与自动化处置 |
| EMQX | 设备接入与实时消息 |  | 设备安全接入, 规则引擎可与实时数据预处理, AI诊断与运维助手, 对话式智能终端闭环, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 |
| FlowMQ | 设备接入与实时消息 |  | 规则引擎可与实时数据预处理, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 |
| Microsoft Fabric | 数据底座与分析 |  | 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析 |
| Azure AI Bot Service | AI 与智能体 |  | 了解用户意图, 自动回答 |
| Microsoft Copilot Studio | AI 与智能体 |  | 了解用户意图, 自动回答, AI诊断与运维助手, 对话式智能终端闭环, 告警、工单与业务系统闭环 |
| Microsoft 365 Agents SDK | AI 与智能体 |  | 了解用户意图, 自动回答 |
| Azure Machine Learning | AI 与智能体 |  | 检测异常 |
| Azure Sentinel | 执行闭环与运营 |  | 检测异常 |
| Azure AI Custom Vision | AI 与智能体 |  | 检测异常 |
| Power BI | 数据底座与分析 |  | 时序数据沉淀与运营分析 |
| Azure AI Search | AI 与智能体 |  | 自动回答 |
| Azure AI Speech | AI 与智能体 |  | 对话式智能终端闭环 |
| Azure Digital Twins | 执行闭环与运营 |  | 自动化家庭运营 |
| Azure IoT Operations | 执行闭环与运营 | Azure loT Operations | 自动化家庭运营 |
| Dynamics 365 | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Microsoft Teams | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Microsoft Security Copilot | 执行闭环与运营 | Microsoft Security Copilt | 全球统一运维与自动化处置 |

## 背景区域

- AI 与智能体: Azure AI Foundry, Microsoft 365 Copilot, Agent Service, Azure AI Language, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Azure Machine Learning, Azure AI Custom Vision, Azure AI Search, Azure AI Speech
- 数据底座与分析: DataLayers, Microsoft Fabric, Power BI
- 执行闭环与运营: Microsoft Sentinel, Azure Sentinel, Azure Digital Twins, Azure IoT Operations, Dynamics 365, Microsoft Teams, Microsoft Security Copilot
- 设备接入与实时消息: EMQX, FlowMQ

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
| EMQX | Azure IoT Operations | 设备连接与边缘事件 | 支撑设备运营和控制通道。 |
| FlowMQ | DataLayers | 清洗后的时序事件 | 进入设备数据底座。 |
| DataLayers | Microsoft Fabric | 时序数据与分析数据 | 进入湖仓和实时分析。 |
| Microsoft Fabric | Azure AI Search | 产品文档、FAQ、故障知识 | 构建知识检索索引。 |
| Azure AI Search | Azure AI Foundry | 检索片段 | 为 RAG 回答和诊断提供依据。 |
| Microsoft Fabric | Azure Machine Learning | 特征与历史趋势 | 训练和部署异常检测模型。 |
| Azure Machine Learning | Azure AI Foundry | 异常结论与评分 | 辅助智能体诊断和决策。 |
| 智能终端设备 | Azure AI Custom Vision | 设备图像或状态截图 | 识别视觉类异常。 |
| Azure AI Custom Vision | Azure AI Foundry | 视觉异常结果 | 补充诊断上下文。 |
| Microsoft Fabric | Power BI | 运营指标 | 展示运营、服务质量和闭环执行指标。 |
| Azure AI Foundry | Azure AI Speech | 回答文本 | 把回答转成语音反馈。 |
| Azure AI Speech | 智能终端设备 | 语音反馈 | 向终端用户播报结果。 |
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
| 智能终端/用户语音 | Azure AI Speech | 语音流 |  | 采集语音命令并转换为文本。 |
| Azure AI Speech | Azure AI Language | 文本与语言特征 |  | 进行语言理解和实体抽取。 |
| Azure AI Language | Azure AI Foundry | 意图、上下文、约束 |  | 生成可执行计划并调用检索/诊断能力。 |
| 设备/网关 | EMQX | 遥测、日志、故障码、控制回执 |  | 承载设备实时消息和回执回写。 |
| EMQX | FlowMQ | 主题消息、事件流 |  | 将实时消息分发到分析、告警和业务系统。 |
| EMQX | DataLayers | 时序数据、设备状态 |  | 沉淀设备运行历史和状态上下文。 |
| DataLayers | Microsoft Fabric | 时序与运营数据集 |  | 统一分析、治理和报表。 |
| Microsoft Fabric | Power BI | 指标、趋势、SLA |  | 提供运营可视化与管理洞察。 |
| DataLayers | Azure AI Search | 设备知识、历史事件索引 |  | 为自动回答和诊断提供可追溯知识。 |
| Azure AI Foundry | Azure Machine Learning | 特征、预测请求 |  | 执行异常检测和预测性维护。 |
| Azure AI Foundry | Microsoft Copilot Studio | 答案、动作计划、工具调用 |  | 形成对话式自动回答和人工确认流程。 |
| Microsoft Copilot Studio | Azure IoT Operations | 受控设备动作 |  | 将审批后的控制动作下发到设备侧。 |
| Azure IoT Operations | Azure Digital Twins | 设备状态、执行结果 |  | 更新设备/空间状态并校验动作影响。 |
| Azure IoT Operations | EMQX | 执行回执、状态更新 |  | 把执行结果写回消息流，形成反馈回路。 |
| FlowMQ | Dynamics 365 | 告警、工单、客户服务事件 |  | 触发工单、服务流程和履约闭环。 |
| Dynamics 365 | Microsoft Teams | 协作通知、人工介入请求 |  | 通知运营团队并支持人工审批。 |
| Microsoft Sentinel | Microsoft Security Copilot | 安全事件、审计日志 |  | 识别接入风险并生成处置建议。 |
| Microsoft Security Copilot | Microsoft Copilot Studio | 风险判定、策略建议 |  | 在对话和动作执行前加入安全护栏。 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|

## 名称修正记录

- Azure loT Operations -> Azure IoT Operations
- Microsoft Security Copilt -> Microsoft Security Copilot

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 客户服务 | 1业务场景区 | 智能体 | Azure AI Foundry, Microsoft 365 Copilot, Agent Service | 定义智能终端面向用户服务、咨询和问题解决的主业务入口。 |
| 决策制定 | 1业务场景区 | 智能体 | Microsoft 365 Copilot, Azure AI Foundry, Agent Service | 把实时设备状态、用户意图和策略约束转化为可审计的执行决策。 |
| 启用语音命令 | 2输入感知区 | 语音识别 | Azure AI Foundry, Azure AI Language | 提供终端侧语音指令入口，将自然语言请求转成可处理的文本和意图线索。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 为终端、网关和消息通道建立身份认证、权限控制和安全审计。 |
| 规则引擎可与实时数据预处理 | 2输入感知区 | 设备接入与数据治理 | EMQX, FlowMQ, DataLayers, Microsoft Fabric | 在消息流中完成协议适配、规则过滤、字段标准化和低延迟预处理。 |
| 了解用户意图 | 3理解分析区 | 交流 | Azure AI Bot Service, Azure AI Foundry, Azure AI Language, Microsoft Copilot Studio, Microsoft 365 Agents SDK | 识别用户命令背后的任务、对象、范围和约束条件。 |
| 检测异常 | 3理解分析区 | 数据和预测分析 | Azure Machine Learning, Azure Sentinel, Azure AI Custom Vision | 识别设备状态、传感器指标和执行反馈中的异常风险。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 沉淀设备遥测、日志和执行历史，支撑运营分析和趋势洞察。 |
| 自动回答 | 4生成交互区 | 交流 | Azure AI Search, Azure AI Foundry, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK | 根据知识库、设备状态和业务规则生成可追溯的答复。 |
| 将文本转换为语音 | 4生成交互区 | 交流 | Azure AI Foundry, Azure AI Language | 把系统回复和执行结果转换为可播报语音，形成自然交互闭环。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 结合实时数据与历史知识给出故障诊断、处置建议和运维协同。 |
| 对话式智能终端闭环 | 5执行闭环区 | 设备接入与数据治理 | DataLayers, Azure AI Foundry, Azure AI Speech, Microsoft Copilot Studio, EMQX | 串联对话理解、设备控制、状态回执和消息流回写。 |
| 自动化家庭运营 | 5执行闭环区 | 导航与控制 | Azure AI Foundry, Azure Digital Twins, Azure IoT Operations | 把已批准动作下发到设备或数字孪生环境，实现自动化执行。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 将异常、执行失败和人工介入事项同步到工单、协作与业务系统。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 支撑跨区域设备运营、自动处置、安全联动和统一可观测。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。


## Image2 Regeneration

- status: image2_replaced
- generated_at: 2026-06-08T09:52:36
- requested_size: 1792x1008
- image_size: 1792x1008
- deck_media_replaced: ppt/media/image1.png
