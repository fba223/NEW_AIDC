# 技术架构图

## 生成摘要

- 方案标题：场景 2.4：全球客户洞察与精细化运营
- 业务场景：全球客户洞察与精细化运营
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-4/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-4/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 regeneration completed at 2026-06-08T10:04:01 and replaced fallback architecture.png.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | EMQX | EMQX | 设备接入与实时消息 | 全球客户洞察与精细化运营, 设备安全接入, Kafka生态与企业数据平台集成, 实时异常检测与预测性维护, AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环, 全球统一运维与自动化处置 | 全球MQTT设备接入、Topic隔离、ACL、连接治理和实时消息入口。 |
| 2 | FlowMQ | FlowMQ | 设备接入与实时消息 | Kafka生态与企业数据平台集成, 实时异常检测与预测性维护, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 | 以Kafka兼容方式输出设备事件，支撑实时消费、AI管道和业务闭环。 |
| 3 | DataLayers | DataLayers | 数据底座与分析 | 全球客户洞察与精细化运营, 设备安全接入, 设备日志、故障码与AI数据检索, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 自然语言设备运营分析, 对话式智能终端闭环, 全球统一运维与自动化处置 | 承接时序遥测、日志、故障码、知识数据和运营分析数据。 |
| 4 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 了解客户, 预测客户流失, Kafka生态与企业数据平台集成, 时序数据沉淀与运营分析, 自然语言设备运营分析 | 构建客户经营分析模型、数据集成、BI语义模型和AI特征数据集。 |
| 5 | Azure AI Search | Azure AI Search | AI 与智能体 | 设备日志、故障码与AI数据检索 | 对设备日志、故障码、维修记录和产品知识进行检索与召回。 |
| 6 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 全球客户洞察与精细化运营, 了解客户, 预测客户流失, Kafka生态与企业数据平台集成, 实时异常检测与预测性维护, 分析情绪 | 训练和部署客户分群、流失预测、异常检测、预测性维护和推荐模型。 |
| 7 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 全球客户洞察与精细化运营, 了解客户, 设备日志、故障码与AI数据检索, 实时异常检测与预测性维护, 分析情绪, AI诊断与运维助手, 生成上下文文本, 对话式智能终端闭环, 全球统一运维与自动化处置 | 编排AI诊断助手、RAG、上下文生成、运营建议和智能体流程。 |
| 8 | Azure AI Language | Azure AI Language | AI 与智能体 | 分析情绪, 生成上下文文本 | 提供情绪分析、文本理解和上下文文本生成相关语言能力。 |
| 9 | Azure AI Custom Vision | Azure AI Custom Vision | AI 与智能体 | 分析情绪 | 作为情绪/图像信号分析的补充视觉AI能力。 |
| 10 | Power Platform: AI Builder | Power Platform: AI Builder | 执行闭环与运营 | 分析情绪 | 支持低代码AI分析与业务应用内的情绪/文本处理。 |
| 11 | Power BI | Power BI | 执行闭环与运营 | 时序数据沉淀与运营分析, 自然语言设备运营分析 | 展示设备运营、客户分群、区域市场和服务续费分析看板。 |
| 12 | Copilot for Power BI | Copilot for Power BI | AI 与智能体 | 自然语言设备运营分析 | 支撑业务人员用自然语言查询运营指标和生成分析摘要。 |
| 13 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | AI诊断与运维助手, 生成上下文文本, 告警、工单与业务系统闭环, 对话式智能终端闭环 | 构建运营助手、客服助手、触达建议和业务闭环交互。 |
| 14 | Microsoft 365 Agents SDK | Microsoft 365 Agents SDK | AI 与智能体 | 生成上下文文本 | 支持可扩展智能体能力和上下文文本生成应用。 |
| 15 | Microsoft 365 Copilot | Microsoft 365 Copilot | AI 与智能体 | 生成上下文文本 | 在办公协同场景承载生成式文本和用户生产力入口。 |
| 16 | Azure AI Speech | Azure AI Speech | AI 与智能体 | 对话式智能终端闭环 | 支持对话式终端控制中的语音输入和语音交互。 |
| 17 | Dynamics 365 Customer Insights | Dynamics 365 Customer Insights | 执行闭环与运营 | 了解客户, 预测客户流失 | 承载客户360、客户分群、客户旅程和流失/留存动作。 |
| 18 | Dynamics 365 Supply Chain Management | Dynamics 365 Supply Chain Management | 执行闭环与运营 | 全球客户洞察与精细化运营 | 支撑备件、库存、履约、售后资源和区域供应链联动。 |
| 19 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承载告警、工单、客服、运营和供应链业务闭环。 |
| 20 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 用于告警通知、协同处理、工单会商和运营触达协作。 |
| 21 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 设备安全接入, 全球统一运维与自动化处置 | 监控设备接入安全事件、认证失败、异常连接和区域安全态势。 |
| 22 | Microsoft Security Copilot | Microsoft Security Copilt | 执行闭环与运营 | 全球统一运维与自动化处置 | 辅助安全运营、接入风险解释和自动化处置建议。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| EMQX | 设备接入与实时消息 |  | 全球客户洞察与精细化运营, 设备安全接入, Kafka生态与企业数据平台集成, 实时异常检测与预测性维护, AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环, 全球统一运维与自动化处置 |
| FlowMQ | 设备接入与实时消息 |  | Kafka生态与企业数据平台集成, 实时异常检测与预测性维护, 告警、工单与业务系统闭环, 全球统一运维与自动化处置 |
| DataLayers | 数据底座与分析 |  | 全球客户洞察与精细化运营, 设备安全接入, 设备日志、故障码与AI数据检索, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 自然语言设备运营分析, 对话式智能终端闭环, 全球统一运维与自动化处置 |
| Microsoft Fabric | 数据底座与分析 |  | 了解客户, 预测客户流失, Kafka生态与企业数据平台集成, 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Azure AI Search | AI 与智能体 |  | 设备日志、故障码与AI数据检索 |
| Azure Machine Learning | AI 与智能体 |  | 全球客户洞察与精细化运营, 了解客户, 预测客户流失, Kafka生态与企业数据平台集成, 实时异常检测与预测性维护, 分析情绪 |
| Azure AI Foundry | AI 与智能体 |  | 全球客户洞察与精细化运营, 了解客户, 设备日志、故障码与AI数据检索, 实时异常检测与预测性维护, 分析情绪, AI诊断与运维助手, 生成上下文文本, 对话式智能终端闭环, 全球统一运维与自动化处置 |
| Azure AI Language | AI 与智能体 |  | 分析情绪, 生成上下文文本 |
| Azure AI Custom Vision | AI 与智能体 |  | 分析情绪 |
| Power Platform: AI Builder | 执行闭环与运营 |  | 分析情绪 |
| Power BI | 执行闭环与运营 |  | 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Copilot for Power BI | AI 与智能体 |  | 自然语言设备运营分析 |
| Microsoft Copilot Studio | AI 与智能体 |  | AI诊断与运维助手, 生成上下文文本, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| Microsoft 365 Agents SDK | AI 与智能体 |  | 生成上下文文本 |
| Microsoft 365 Copilot | AI 与智能体 |  | 生成上下文文本 |
| Azure AI Speech | AI 与智能体 |  | 对话式智能终端闭环 |
| Dynamics 365 Customer Insights | 执行闭环与运营 |  | 了解客户, 预测客户流失 |
| Dynamics 365 Supply Chain Management | 执行闭环与运营 |  | 全球客户洞察与精细化运营 |
| Dynamics 365 | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Microsoft Teams | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Microsoft Sentinel | 执行闭环与运营 |  | 设备安全接入, 全球统一运维与自动化处置 |
| Microsoft Security Copilot | 执行闭环与运营 | Microsoft Security Copilt | 全球统一运维与自动化处置 |

## 背景区域

- 设备接入与实时消息: EMQX, FlowMQ
- 数据底座与分析: DataLayers, Microsoft Fabric
- AI 与智能体: Azure AI Search, Azure Machine Learning, Azure AI Foundry, Azure AI Language, Azure AI Custom Vision, Copilot for Power BI, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Microsoft 365 Copilot, Azure AI Speech
- 执行闭环与运营: Power Platform: AI Builder, Power BI, Dynamics 365 Customer Insights, Dynamics 365 Supply Chain Management, Dynamics 365, Microsoft Teams, Microsoft Sentinel, Microsoft Security Copilot

## 展开的技术调用链路

| Source | Target | Data / Call | Purpose |
|---|---|---|---|
| 智能终端用户 | 智能终端设备 | 语音命令 | 用户向智能终端提出请求。 |
| 智能终端设备 | Azure AI Speech | 音频流 | 语音输入转写。 |
| Azure AI Speech | Azure AI Language | 文本与上下文 | 识别意图、参数和语言上下文。 |
| Microsoft Copilot Studio | Azure AI Foundry | 任务与工具调用 | 调用模型、智能体和推理链路。 |
| 智能终端设备 | EMQX | MQTT 遥测与事件 | 接入设备状态、日志和控制回执。 |
| EMQX | FlowMQ | 实时消息流 | 路由设备事件和告警。 |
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
| 全球智能设备 | EMQX | 遥测、状态、事件、故障码、执行回执 | MQTT over TLS, ACL, Topic隔离 | 安全接入全球设备数据 |
| EMQX | FlowMQ | 设备事件流 | MQTT桥接到Kafka兼容流 | 复用Kafka生态和实时消费应用 |
| EMQX | DataLayers | 时序遥测、日志、告警、故障码 | 流式写入 | 沉淀设备运行和客户行为数据 |
| FlowMQ | Microsoft Fabric | 实时设备事件与经营特征 | Kafka兼容消费 | 构建客户经营分析模型 |
| DataLayers | Azure AI Search | 日志、故障码、维修记录、产品手册、FAQ | 全文/向量/结构化索引 | 支撑RAG和相似事件召回 |
| Microsoft Fabric | Azure Machine Learning | 客户特征、时序聚合、订阅和售后数据 | 特征数据集 | 训练流失预测、增购推荐和异常检测模型 |
| Azure Machine Learning | Dynamics 365 Customer Insights | 客户分群、流失评分、增购推荐 | 评分结果写回 | 驱动客户经营动作 |
| Azure AI Search | Azure AI Foundry | 检索上下文与知识片段 | RAG检索 | 生成诊断解释和处理建议 |
| DataLayers | Azure AI Foundry | 设备状态、历史趋势、告警上下文 | API/数据查询 | 编排AI诊断与运维助手 |
| Azure AI Foundry | Microsoft Copilot Studio | 诊断结果、触达建议、上下文文本 | 智能体编排 | 面向客服、运营和运维人员交互 |
| Microsoft Fabric | Power BI | 运营指标、区域看板、客户经营指标 | 语义模型与报表 | 可视化分析 |
| Power BI | Copilot for Power BI | BI语义模型和图表 | 自然语言分析 | 支持自然语言设备运营分析 |
| 移动App/语音入口 | Azure AI Speech | 语音指令 | Speech API | 对话式终端控制输入 |
| Azure AI Speech | Microsoft Copilot Studio | 文本化意图 | 对话集成 | 执行意图识别和权限校验 |
| Microsoft Copilot Studio | EMQX | 设备控制指令 | 安全Topic下发 | 形成对话式智能终端闭环 |
| Microsoft Copilot Studio | Dynamics 365 | 告警、工单、客服建议 | 业务应用API | 创建工单和推动业务处理 |
| Dynamics 365 | Microsoft Teams | 告警通知、协同任务、处理摘要 | 协同通知 | 服务团队协同闭环 |
| Dynamics 365 | Dynamics 365 Supply Chain Management | 备件需求、区域故障趋势、服务计划 | 业务系统联动 | 支撑备件和履约优化 |
| Dynamics 365 Customer Insights | 客户数据平台 | 客户标签、触达状态、留存结果、续费结果 | 数据回写 | 反馈回路：洞察/触达回写至客户数据平台 |
| EMQX | Microsoft Sentinel | 认证失败、异常重连、连接器失败、安全事件 | 安全日志接入 | 接入安全监控 |
| Microsoft Sentinel | Microsoft Security Copilot | 安全事件和处置上下文 | 安全运营分析 | 生成风险解释和自动化处置建议 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|

## 名称修正记录

- Microsoft Security Copilt -> Microsoft Security Copilot

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 全球客户洞察与精细化运营 | 1业务场景区 | 时序数据与AI数据底座 | Azure Machine Learning, Azure AI Foundry, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 定义核心经营场景，将设备行为、订阅、售后和地域数据转化为客户洞察与运营策略。 |
| 了解客户 | 1业务场景区 | 数据和预测分析 | Azure Machine Learning, Azure AI Foundry, Microsoft Fabric, Dynamics 365 Customer Insights | 支撑客户行为理解、客户画像和个性化运营。 |
| 预测客户流失 | 1业务场景区 | 数据和预测分析 | Azure Machine Learning, Microsoft Fabric, Dynamics 365 Customer Insights | 提供流失风险评分和主动留存动作依据。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 作为全球设备数据进入平台的安全入口。 |
| Kafka生态与企业数据平台集成 | 2输入感知区 | Kafka与实时消息流 | FlowMQ, EMQX, Microsoft Fabric, Azure Machine Learning | 将MQTT设备事件桥接到Kafka生态和企业数据平台。 |
| 设备日志、故障码与AI数据检索 | 2输入感知区 | 时序数据与AI数据底座 | Azure AI Foundry, DataLayers, Azure AI Search | 沉淀故障、知识和售后语料，支撑RAG诊断和相似事件召回。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 提供设备遥测和经营指标的时序分析底座。 |
| 实时异常检测与预测性维护 | 3理解分析区 | 时序数据与AI数据底座 | Azure Machine Learning, DataLayers, Azure AI Foundry, FlowMQ, EMQX | 识别设备异常、预测故障风险并生成维护建议。 |
| 分析情绪 | 3理解分析区 | 数据和预测分析 | Azure AI Foundry, Azure Machine Learning, Azure AI Language, Power Platform: AI Builder, Azure AI Custom Vision | 补充客户反馈、评论和客服记录中的体验与情绪信号。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 把实时状态、历史趋势和知识库转化为诊断解释与处置建议。 |
| 自然语言设备运营分析 | 4生成交互区 | 时序数据与AI数据底座 | Copilot for Power BI, Power BI, Microsoft Fabric, DataLayers | 让业务和运维人员用自然语言获取经营与设备洞察。 |
| 生成上下文文本 | 4生成交互区 | 文本处理 | Azure AI Foundry, Azure AI Language, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Microsoft 365 Copilot | 生成客户触达、客服回复、工单摘要和运营建议文本。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 把异常和运营事件传递到工单、客服、运营与供应链系统。 |
| 对话式智能终端闭环 | 5执行闭环区 | 设备接入与数据治理 | DataLayers, Azure AI Foundry, Azure AI Speech, Microsoft Copilot Studio, EMQX | 连接自然语言指令、设备状态、权限校验、指令下发和执行回执。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 沉淀跨区域运维模板并支持证书、连接器、积压和告警的自动化处置。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。


## Image2 Regeneration

- status: image2_replaced
- generated_at: 2026-06-08T10:04:01
- requested_size: 1792x1008
- image_size: 1792x1008
- deck_media_replaced: ppt/media/image1.png
