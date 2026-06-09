# 技术架构图

## 生成摘要

- 方案标题：场景 2.6：跨语言全球客服与区域协同
- 业务场景：跨语言全球客服与区域协同
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-6/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-6/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 regeneration completed at 2026-06-08T10:06:40 and replaced fallback architecture.png.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 客户服务, 全球客户洞察与精细化运营, 设备日志、故障码与AI数据检索, 了解用户意图, 实时异常检测与预测性维护, 翻译文本, AI诊断与运维助手, 全球统一运维与自动化处置, 对话式智能终端闭环 | 承载多语言意图理解、RAG诊断、智能体编排与处置建议生成。 |
| 2 | Microsoft 365 Copilot | Microsoft 365 Copilot | AI 与智能体 | 客户服务 | 为总部专家、区域团队和客服主管提供统一办公与知识协作入口。 |
| 3 | Agent Service | Agent Service | AI 与智能体 | 客户服务 | 封装客服、诊断、运营协同等业务智能体任务。 |
| 4 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 全球客户洞察与精细化运营, 实时异常检测与预测性维护 | 基于时序特征训练异常检测、故障预测和客户运营模型。 |
| 5 | DataLayers | DataLayers | 数据底座与分析 | 全球客户洞察与精细化运营, 跨域集群与主题级数据互通, 设备日志、故障码与AI数据检索, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 时序数据沉淀与运营分析, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置, 对话式智能终端闭环 | 沉淀设备遥测、日志、故障码、知识检索上下文与闭环回执。 |
| 6 | EMQX | EMQX | 设备接入与实时消息 | 全球客户洞察与精细化运营, 跨域集群与主题级数据互通, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环, 对话式智能终端闭环 | 接入全球设备 MQTT 消息，支持跨域集群、主题互通和控制指令下发。 |
| 7 | Dynamics 365 Supply Chain Management | Dynamics 365 Supply Chain Management | 执行闭环与运营 | 全球客户洞察与精细化运营 | 联动备件、库存、履约和区域服务资源规划。 |
| 8 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 跨域集群与主题级数据互通, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 自然语言设备运营分析 | 承载湖仓、实时分析和跨区域运营数据汇聚。 |
| 9 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 跨域集群与主题级数据互通, 全球统一运维与自动化处置 | 监控设备接入、安全事件、跨域链路和自动化处置风险。 |
| 10 | Azure AI Search | Azure AI Search | AI 与智能体 | 设备日志、故障码与AI数据检索 | 索引产品手册、FAQ、维修记录、客服记录和相似案例。 |
| 11 | FlowMQ | FlowMQ | 设备接入与实时消息 | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 | 承接 Kafka/实时消息流，将告警、事件和业务系统集成解耦。 |
| 12 | Azure AI Bot Service | Azure AI Bot Service | AI 与智能体 | 了解用户意图 | 管理对话入口和会话上下文。 |
| 13 | Azure AI Language | Azure AI Language | AI 与智能体 | 了解用户意图 | 识别语言、实体、意图和上下文语义。 |
| 14 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | 了解用户意图, 翻译文本, AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 | 编排客服助手、运维助手、工单动作和跨系统流程。 |
| 15 | Microsoft 365 Agents SDK | Microsoft 365 Agents SDK | AI 与智能体 | 了解用户意图 | 扩展自定义 agent、工具调用和业务连接能力。 |
| 16 | Power BI | Power BI | 数据底座与分析 | 时序数据沉淀与运营分析, 自然语言设备运营分析 | 展示全球服务质量、设备健康和区域协同指标。 |
| 17 | Azure AI Translator | Azure AI Translator | AI 与智能体 | 翻译文本 | 提供多语言文本实时翻译。 |
| 18 | Microsoft Teams Premium | Microsoft Teams Premium | AI 与智能体 | 翻译文本 | 支撑跨语言会议、会话转写与专家协同。 |
| 19 | Copilot for Power BI | Copilot for Power BI | AI 与智能体 | 自然语言设备运营分析 | 让业务用户用自然语言查询设备运营指标。 |
| 20 | Microsoft Security Copilot | Microsoft Security Copilt | 执行闭环与运营 | 全球统一运维与自动化处置 | 生成安全调查、风险解释和处置建议。 |
| 21 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承接客服、工单、客户和售后闭环流程。 |
| 22 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 推送协同通知，连接总部专家、区域团队和渠道。 |
| 23 | Azure AI Speech | Azure AI Speech | AI 与智能体 | 对话式智能终端闭环 | 语音转写和语音反馈。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Azure AI Foundry | 多语言对话与智能体编排 |  | 客户服务, 全球客户洞察与精细化运营, 设备日志、故障码与AI数据检索, 了解用户意图, 实时异常检测与预测性维护, 翻译文本, AI诊断与运维助手, 全球统一运维与自动化处置, 对话式智能终端闭环 |
| Microsoft 365 Copilot | 用户与协同入口 |  | 客户服务 |
| Agent Service | 多语言对话与智能体编排 |  | 客户服务 |
| Azure Machine Learning | 时序数据、知识与分析底座 |  | 全球客户洞察与精细化运营, 实时异常检测与预测性维护 |
| DataLayers | 时序数据、知识与分析底座 |  | 全球客户洞察与精细化运营, 跨域集群与主题级数据互通, 设备日志、故障码与AI数据检索, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 时序数据沉淀与运营分析, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置, 对话式智能终端闭环 |
| EMQX | 设备接入与实时消息 |  | 全球客户洞察与精细化运营, 跨域集群与主题级数据互通, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| Dynamics 365 Supply Chain Management | 业务闭环与供应链协同 |  | 全球客户洞察与精细化运营 |
| Microsoft Fabric | 时序数据、知识与分析底座 |  | 跨域集群与主题级数据互通, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Microsoft Sentinel | 安全运营与治理 |  | 跨域集群与主题级数据互通, 全球统一运维与自动化处置 |
| Azure AI Search | 时序数据、知识与分析底座 |  | 设备日志、故障码与AI数据检索 |
| FlowMQ | 设备接入与实时消息 |  | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 |
| Azure AI Bot Service | 多语言对话与智能体编排 |  | 了解用户意图 |
| Azure AI Language | 多语言对话与智能体编排 |  | 了解用户意图 |
| Microsoft Copilot Studio | 多语言对话与智能体编排 |  | 了解用户意图, 翻译文本, AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| Microsoft 365 Agents SDK | 多语言对话与智能体编排 |  | 了解用户意图 |
| Power BI | 时序数据、知识与分析底座 |  | 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Azure AI Translator | 多语言对话与智能体编排 |  | 翻译文本 |
| Microsoft Teams Premium | 用户与协同入口 |  | 翻译文本 |
| Copilot for Power BI | 时序数据、知识与分析底座 |  | 自然语言设备运营分析 |
| Microsoft Security Copilot | 安全运营与治理 | Microsoft Security Copilt | 全球统一运维与自动化处置 |
| Dynamics 365 | 业务闭环与供应链协同 |  | 告警、工单与业务系统闭环 |
| Microsoft Teams | 用户与协同入口 |  | 告警、工单与业务系统闭环 |
| Azure AI Speech | 多语言对话与智能体编排 |  | 对话式智能终端闭环 |

## 背景区域

- 用户与协同入口: Microsoft Teams, Microsoft Teams Premium, Microsoft 365 Copilot
- 多语言对话与智能体编排: Azure AI Speech, Azure AI Translator, Azure AI Language, Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Azure AI Foundry
- 设备接入与实时消息: EMQX, FlowMQ
- 时序数据、知识与分析底座: DataLayers, Microsoft Fabric, Azure AI Search, Azure Machine Learning, Power BI, Copilot for Power BI
- 业务闭环与供应链协同: Dynamics 365, Dynamics 365 Supply Chain Management
- 安全运营与治理: Microsoft Sentinel, Microsoft Security Copilot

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
| 客户/渠道/区域团队/总部专家 (Microsoft Teams, Microsoft 365 Copilot, Microsoft Teams Premium) | 语音转写与多语言翻译 (Azure AI Speech, Azure AI Translator, Azure AI Language) | 语音、文本、会议转写 | Teams/Chat/语音接口 | 把多语言客服请求转换为统一可理解上下文。 |
| 语音转写与多语言翻译 (Azure AI Speech, Azure AI Translator, Azure AI Language) | 客服与诊断智能体编排 (Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Azure AI Foundry) | 译文、意图、实体、会话上下文 | API/agent orchestration | 驱动客服、诊断和协同智能体。 |
| 全球智能设备与终端 (EMQX) | 跨域 MQTT/Kafka 实时消息链路 (EMQX, FlowMQ) | 遥测、日志、故障码、连接状态、控制回执 | MQTT/Topic/Cluster Linking/Kafka | 接入全球设备并实现区域主题级互通。 |
| 跨域 MQTT/Kafka 实时消息链路 (EMQX, FlowMQ) | 设备时序数据、日志、故障码与知识库 (DataLayers, Microsoft Fabric, Azure AI Search) | 清洗后时序事件、告警、日志和知识回写 | Rule Engine/Connector/Stream | 构建设备上下文底座和 RAG 检索资产。 |
| 设备时序数据、日志、故障码与知识库 (DataLayers, Microsoft Fabric, Azure AI Search) | 异常检测、预测性维护与自然语言分析 (Azure Machine Learning, Power BI, Copilot for Power BI, Azure AI Foundry) | 历史趋势、特征、知识片段、运营指标 | Lakehouse/Search/ML feature pipeline | 生成异常检测、预测性维护和运营洞察。 |
| 异常检测、预测性维护与自然语言分析 (Azure Machine Learning, Power BI, Copilot for Power BI, Azure AI Foundry) | 客服与诊断智能体编排 (Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Azure AI Foundry) | 异常评分、诊断解释、相似案例、推荐动作 | RAG/ML endpoint/tool call | 为客服和专家提供可解释诊断建议。 |
| 客服与诊断智能体编排 (Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Azure AI Foundry) | 客服工单、供应链与协同闭环 (Dynamics 365, Dynamics 365 Supply Chain Management, Microsoft Teams) | 告警摘要、工单、处置建议、协同消息 | Business connector/API/Teams notification | 进入客服、供应链和人工协同闭环。 |
| 客服工单、供应链与协同闭环 (Dynamics 365, Dynamics 365 Supply Chain Management, Microsoft Teams) | 设备时序数据、日志、故障码与知识库 (DataLayers, Microsoft Fabric, Azure AI Search) | 处理结果、维修记录、知识条目、客户反馈 | Event backwrite/knowledge update | 将处理经验回写知识库并优化后续诊断。 |
| 跨域 MQTT/Kafka 实时消息链路 (EMQX, FlowMQ) | 安全监控与自动化风险治理 (Microsoft Sentinel, Microsoft Security Copilot) | 接入日志、认证失败、异常流量、桥接失败 | Security event streaming | 监控跨区域设备接入与消息链路风险。 |
| 安全监控与自动化风险治理 (Microsoft Sentinel, Microsoft Security Copilot) | 客服与诊断智能体编排 (Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Azure AI Foundry) | 安全调查结论、风险约束、处置建议 | Copilot/security workflow | 约束高风险自动化动作并辅助安全响应。 |
| 客服与诊断智能体编排 (Azure AI Bot Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Agent Service, Azure AI Foundry) | 跨域 MQTT/Kafka 实时消息链路 (EMQX, FlowMQ) | 经授权的控制指令与配置动作 | MQTT topic publish/ACL checked command | 形成对话式智能终端执行闭环。 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|
| 区域数据合规边界 | EMQX, DataLayers, Microsoft Fabric | 敏感原始数据本地留存，跨域同步授权主题、聚合指标或脱敏数据。 |
| 设备控制安全边界 | EMQX, Microsoft Copilot Studio, Azure AI Foundry | 控制指令必须经过身份、ACL、权限、风险等级和回执审计。 |
| 安全运营边界 | Microsoft Sentinel, Microsoft Security Copilot | 集中监控认证失败、异常流量、桥接失败和自动化处置风险。 |

## 名称修正记录

- Microsoft Security Copilt -> Microsoft Security Copilot

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 客户服务 | 1业务场景区 | 智能体 | Azure AI Foundry, Microsoft 365 Copilot, Agent Service | 定义跨语言客服与专家协同的核心业务场景。 |
| 全球客户洞察与精细化运营 | 1业务场景区 | 时序数据与AI数据底座 | Azure Machine Learning, Azure AI Foundry, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 把全球设备与售后数据转化为客户运营和服务策略依据。 |
| 跨域集群与主题级数据互通 | 2输入感知区 | 设备接入与数据治理 | EMQX, DataLayers, Microsoft Fabric, Microsoft Sentinel | 实现区域自治下的全球主题级数据共享。 |
| 设备日志、故障码与AI数据检索 | 2输入感知区 | 时序数据与AI数据底座 | Azure AI Foundry, DataLayers, Azure AI Search | 为诊断助手提供日志、故障码、文档和历史案例检索底座。 |
| 规则引擎可与实时数据预处理 | 2输入感知区 | 设备接入与数据治理 | EMQX, FlowMQ, DataLayers, Microsoft Fabric | 对设备消息进行过滤、富化、路由和告警前置处理。 |
| 了解用户意图 | 3理解分析区 | 交流 | Azure AI Bot Service, Azure AI Foundry, Azure AI Language, Microsoft Copilot Studio, Microsoft 365 Agents SDK | 识别客户、渠道和专家的多语言服务请求意图。 |
| 实时异常检测与预测性维护 | 3理解分析区 | 时序数据与AI数据底座 | Azure Machine Learning, DataLayers, Azure AI Foundry, FlowMQ, EMQX | 发现设备异常、预测故障风险并形成维护建议。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 沉淀全球设备时序数据并输出运营分析指标。 |
| 翻译文本 | 4生成交互区 | 文本处理 | Microsoft Copilot Studio, Azure AI Foundry, Azure AI Translator, Microsoft Teams Premium | 为跨语言工单、聊天和知识内容提供实时翻译。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 生成故障解释、下一步动作和人工协同建议。 |
| 自然语言设备运营分析 | 4生成交互区 | 时序数据与AI数据底座 | Copilot for Power BI, Power BI, Microsoft Fabric, DataLayers | 支持业务与运维人员用自然语言查询区域设备健康。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 标准化区域接入模板、监控阈值和自动化处置动作。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 把设备异常转成工单、协同通知和业务系统闭环。 |
| 对话式智能终端闭环 | 5执行闭环区 | 设备接入与数据治理 | DataLayers, Azure AI Foundry, Azure AI Speech, Microsoft Copilot Studio, EMQX | 连接用户对话、权限校验、设备控制和执行回执。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。


## Image2 Regeneration

- status: image2_replaced
- generated_at: 2026-06-08T10:06:40
- requested_size: 1792x1008
- image_size: 1792x1008
- deck_media_replaced: ppt/media/image1.png
