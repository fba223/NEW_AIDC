# 技术架构图

## 生成摘要

- 方案标题：场景 2.8：接入-治理-存储-分析一条链
- 业务场景：设备接入即完成数据标准化与治理，经时序分层存储直达AI分析与业务闭环。
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-8/artifacts/architecture.png`
- 提示词输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-8/artifacts/architecture_prompt.txt`
- 生成模式：image2
- 生成说明：image2 regeneration completed at 2026-06-08T10:09:28 and replaced fallback architecture.png.

## 绘图原则

- 这是技术实现架构图，不是业务流程图或宣传海报。
- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。
- 使用产品真实名称和技术调用链路，优先保留卡片产品。
- 图片为 16:9 横版，标题为“技术架构图”。

## 产品条目

| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |
|---|---|---|---|---|---|
| 1 | Azure Machine Learning | Azure Machine Learning | AI 与智能体 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 实时异常检测与预测性维护, 预测事件和结果 | 训练异常检测、故障预测、客户分群和备件需求预测模型。 |
| 2 | Azure AI Foundry | Azure AI Foundry | AI 与智能体 | 全球客户洞察与精细化运营, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 对话式智能终端闭环 | 编排AI诊断助手、智能体、预测推理和终端控制意图处理。 |
| 3 | DataLayers | DataLayers | 数据底座与分析 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置, 对话式智能终端闭环 | 沉淀高吞吐时序数据、历史指标、设备状态和AI上下文。 |
| 4 | EMQX | EMQX | 设备接入与实时消息 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环, 对话式智能终端闭环 | 承载MQTT设备接入、Topic隔离、规则引擎、告警事件与控制指令回写。 |
| 5 | Dynamics 365 Supply Chain Management | Dynamics 365 Supply Chain Management | 执行闭环与运营 | 全球客户洞察与精细化运营, 全球备件、库存与履约优化 | 联动备件库存、采购、仓储和履约计划。 |
| 6 | Microsoft Fabric | Microsoft Fabric | 数据底座与分析 | 全球备件、库存与履约优化, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 预测事件和结果, 自然语言设备运营分析 | 构建设备运营与供应链分析模型，并与BI和机器学习联动。 |
| 7 | Microsoft Sentinel | Microsoft Sentinel | 执行闭环与运营 | 设备安全接入, 全球统一运维与自动化处置 | 监控接入安全、认证失败、异常连接和安全事件。 |
| 8 | FlowMQ | FlowMQ | 设备接入与实时消息 | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 | 承接Kafka实时消息流和跨系统事件分发。 |
| 9 | Power BI | Power BI | 数据底座与分析 | 时序数据沉淀与运营分析, 自然语言设备运营分析 | 呈现运营、健康、区域和产品线看板。 |
| 10 | Microsoft Copilot Studio | Microsoft Copilot Studio | AI 与智能体 | AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 | 搭建运维助手、对话入口和业务系统协作交互。 |
| 11 | Copilot for Power BI | Copilot for Power BI | AI 与智能体 | 自然语言设备运营分析 | 提供面向业务和运维人员的自然语言数据问答。 |
| 12 | Microsoft Security Copilot | Microsoft Security Copilt | 执行闭环与运营 | 全球统一运维与自动化处置 | 辅助安全运营研判、处置建议和跨区域治理。 |
| 13 | Dynamics 365 | Dynamics 365 | 执行闭环与运营 | 告警、工单与业务系统闭环 | 承接工单、客服、运营和业务处理闭环。 |
| 14 | Microsoft Teams | Microsoft Teams | 执行闭环与运营 | 告警、工单与业务系统闭环 | 推送告警协作、工单通知和跨团队处置沟通。 |
| 15 | Azure AI Speech | Azure AI Speech | AI 与智能体 | 对话式智能终端闭环 | 支持语音入口与对话式终端控制。 |

## 去重后的服务节点

| Node | Background Zone | Aliases / OCR Notes | Card Titles |
|---|---|---|---|
| Azure Machine Learning | AI 与智能体 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 实时异常检测与预测性维护, 预测事件和结果 |
| Azure AI Foundry | AI 与智能体 |  | 全球客户洞察与精细化运营, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 对话式智能终端闭环 |
| DataLayers | 数据底座与分析 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 实时异常检测与预测性维护, AI诊断与运维助手, 自然语言设备运营分析, 全球统一运维与自动化处置, 对话式智能终端闭环 |
| EMQX | 设备接入与实时消息 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 设备安全接入, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, AI诊断与运维助手, 全球统一运维与自动化处置, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| Dynamics 365 Supply Chain Management | 执行闭环与运营 |  | 全球客户洞察与精细化运营, 全球备件、库存与履约优化 |
| Microsoft Fabric | 数据底座与分析 |  | 全球备件、库存与履约优化, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理, 时序数据沉淀与运营分析, 预测事件和结果, 自然语言设备运营分析 |
| Microsoft Sentinel | 执行闭环与运营 |  | 设备安全接入, 全球统一运维与自动化处置 |
| FlowMQ | 设备接入与实时消息 |  | 规则引擎可与实时数据预处理, 实时异常检测与预测性维护, 全球统一运维与自动化处置, 告警、工单与业务系统闭环 |
| Power BI | 数据底座与分析 |  | 时序数据沉淀与运营分析, 自然语言设备运营分析 |
| Microsoft Copilot Studio | AI 与智能体 |  | AI诊断与运维助手, 告警、工单与业务系统闭环, 对话式智能终端闭环 |
| Copilot for Power BI | AI 与智能体 |  | 自然语言设备运营分析 |
| Microsoft Security Copilot | 执行闭环与运营 | Microsoft Security Copilt | 全球统一运维与自动化处置 |
| Dynamics 365 | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Microsoft Teams | 执行闭环与运营 |  | 告警、工单与业务系统闭环 |
| Azure AI Speech | AI 与智能体 |  | 对话式智能终端闭环 |

## 背景区域

- AI 与智能体: Azure Machine Learning, Azure AI Foundry, Microsoft Copilot Studio, Copilot for Power BI, Azure AI Speech
- 数据底座与分析: DataLayers, Microsoft Fabric, Power BI
- 设备接入与实时消息: EMQX, FlowMQ
- 执行闭环与运营: Dynamics 365 Supply Chain Management, Microsoft Sentinel, Microsoft Security Copilot, Dynamics 365, Microsoft Teams

## 展开的技术调用链路

| Source | Target | Data / Call | Purpose |
|---|---|---|---|
| 智能终端用户 | 智能终端设备 | 语音命令 | 用户向智能终端提出请求。 |
| 智能终端设备 | Azure AI Speech | 音频流 | 语音输入转写。 |
| Microsoft Copilot Studio | Azure AI Foundry | 任务与工具调用 | 调用模型、智能体和推理链路。 |
| 智能终端设备 | EMQX | MQTT 遥测与事件 | 接入设备状态、日志和控制回执。 |
| EMQX | FlowMQ | 实时消息流 | 路由设备事件和告警。 |
| FlowMQ | DataLayers | 清洗后的时序事件 | 进入设备数据底座。 |
| DataLayers | Microsoft Fabric | 时序数据与分析数据 | 进入湖仓和实时分析。 |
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
| 智能终端/IoT设备 | EMQX | 遥测、状态、事件、故障码、控制回执 |  | 安全接入全球设备并统一身份与主题规范 |
| EMQX | Topic/Schema规范 | 设备消息字段、时间戳、单位、错误码、事件类型 |  | 在入口完成数据标准化与质量治理 |
| EMQX | FlowMQ | 异常事件、生命周期事件、高价值运营事件 |  | 将实时事件分发给分析、告警和业务系统 |
| EMQX | DataLayers | 热时序数据、设备状态、日志、告警 |  | 承接高吞吐设备数据并支持低延迟查询 |
| DataLayers | Microsoft Fabric | 历史聚合、标签维度、长期留存数据 |  | 构建设备运营和供应链分析模型 |
| Microsoft Fabric | Power BI | 运营指标、健康趋势、区域/产品线模型 |  | 提供经营和运维看板 |
| DataLayers | Azure Machine Learning | 历史时序、错误码、维修记录、使用强度 |  | 异常检测、故障预测、客户分群和备件预测 |
| Azure Machine Learning | Azure AI Foundry | 风险评分、预测结果、异常标签 |  | 让智能体基于模型结果生成诊断和处置建议 |
| DataLayers | Azure AI Foundry | 设备上下文、历史趋势、知识检索上下文 |  | 支撑AI诊断与运维助手 |
| Power BI | Copilot for Power BI | BI语义模型和可视化指标 |  | 支持业务人员查询设备运营状态 |
| Azure AI Speech | Microsoft Copilot Studio | 语音指令文本与用户意图 |  | 形成对话式终端控制入口 |
| Microsoft Copilot Studio | Azure AI Foundry | 用户意图、权限上下文、设备状态查询 |  | 判断是否允许并生成设备控制动作 |
| Azure AI Foundry | EMQX | 控制指令、配置下发、处置动作 |  | 将处理结果和控制指令回写至消息流 |
| FlowMQ | Dynamics 365 | 告警、工单、服务事件、备件需求 |  | 触发客服、售后和供应链闭环 |
| Dynamics 365 | EMQX | 处理结果、工单状态、控制授权 |  | 把业务处理结果反馈到设备事件链路 |
| Microsoft Sentinel | Microsoft Security Copilot | 认证失败、异常重连、ACL违规、安全事件 |  | 支撑安全研判和自动化治理建议 |
| Microsoft Teams | 运维/客服/供应链团队 | 通知、协作消息、处置确认 |  | 把处置任务同步给相关团队 |

## 边界与治理

| Boundary | Covers | Purpose |
|---|---|---|

## 名称修正记录

- Microsoft Security Copilt -> Microsoft Security Copilot

## 卡片上下文

| Card | Zone | Category | Products | Role |
|---|---|---|---|---|
| 全球客户洞察与精细化运营 | 1业务场景区 | 时序数据与AI数据底座 | Azure Machine Learning, Azure AI Foundry, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 定义业务目标和价值衡量。 |
| 全球备件、库存与履约优化 | 1业务场景区 | 时序数据与AI数据底座 | Microsoft Fabric, Azure Machine Learning, DataLayers, EMQX, Dynamics 365 Supply Chain Management | 定义业务目标和价值衡量。 |
| 设备安全接入 | 2输入感知区 | 设备接入与数据治理 | DataLayers, Microsoft Sentinel, EMQX | 提供接入、治理和实时分流能力。 |
| Topic、Schema与设备数据规范治理 | 2输入感知区 | 设备接入与数据治理 | Microsoft Fabric, DataLayers, EMQX | 提供接入、治理和实时分流能力。 |
| 规则引擎可与实时数据预处理 | 2输入感知区 | 设备接入与数据治理 | EMQX, FlowMQ, DataLayers, Microsoft Fabric | 提供接入、治理和实时分流能力。 |
| 时序数据沉淀与运营分析 | 3理解分析区 | 时序数据与AI数据底座 | DataLayers, Microsoft Fabric, Power BI | 提供时序存储、预测分析和AI判断。 |
| 实时异常检测与预测性维护 | 3理解分析区 | 时序数据与AI数据底座 | Azure Machine Learning, DataLayers, Azure AI Foundry, FlowMQ, EMQX | 提供时序存储、预测分析和AI判断。 |
| 预测事件和结果 | 3理解分析区 | 数据和预测分析 | Microsoft Fabric, Azure Machine Learning | 提供时序存储、预测分析和AI判断。 |
| AI诊断与运维助手 | 4生成交互区 | 时序数据与AI数据底座 | EMQX, Azure AI Foundry, DataLayers, Microsoft Copilot Studio | 将分析结果转为自然语言洞察和运维建议。 |
| 自然语言设备运营分析 | 4生成交互区 | 时序数据与AI数据底座 | Copilot for Power BI, Power BI, Microsoft Fabric, DataLayers | 将分析结果转为自然语言洞察和运维建议。 |
| 全球统一运维与自动化处置 | 5执行闭环区 | 设备接入与数据治理 | FlowMQ, EMQX, DataLayers, Microsoft Security Copilot, Azure AI Foundry, Microsoft Sentinel | 完成告警、工单、业务联动和设备控制回写。 |
| 告警、工单与业务系统闭环 | 5执行闭环区 | Kafka与实时消息流 | FlowMQ, EMQX, Dynamics 365, Microsoft Teams, Microsoft Copilot Studio | 完成告警、工单、业务联动和设备控制回写。 |
| 对话式智能终端闭环 | 5执行闭环区 | 设备接入与数据治理 | DataLayers, Azure AI Foundry, Azure AI Speech, Microsoft Copilot Studio, EMQX | 完成告警、工单、业务联动和设备控制回写。 |

## 不画成节点的抽象模块

`用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`

## 凭据处理

- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。


## Image2 Regeneration

- status: image2_replaced
- generated_at: 2026-06-08T10:09:28
- requested_size: 1792x1008
- image_size: 1792x1008
- deck_media_replaced: ppt/media/image1.png
