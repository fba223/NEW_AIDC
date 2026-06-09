# Deck Outline

主题：场景 2.3：全球设备运营指标体系

默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。

## 1. 场景 2.3：全球设备运营指标体系
- Key message: 建设一套从 EMQX 安全接入到 DataLayers/Fabric 时序分析、Azure AI 异常诊断、Power BI 自然语言看板以及 Dynamics 365/Teams/设备控制回写的全球设备运营闭环平台。
- 场景 2.3：全球设备运营指标体系
- 以设备遥测数据为起点，经安全接入、规则治理、时序沉淀、异常检测和自然语言分析，最终形成数据驱动的全球运营看板与自动化处置闭环。
- 基于卡片工作流形成可落地的端到端技术方案、架构图和售前汇报材料。
- Visual: title_system

## 2. 输入卡片与需求摘要
- Key message: 14 张卡片共同构成从业务牵引到执行闭环的 AI workflow。
- 业务牵引: 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 决策制定
- 输入感知: 设备安全接入, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理
- 理解分析: 时序数据沉淀与运营分析, 实时异常检测与预测性维护, 识别数据模式
- 生成交互: 自然语言设备运营分析, AI诊断与运维助手
- 执行闭环: 全球统一运维与自动化处置, 告警、工单与业务系统闭环, 对话式智能终端闭环
- Visual: zone_cards

## 3. 当前痛点与转型目标
- Key message: 企业缺少统一、实时、可解释、可闭环的全球设备运营指标体系，导致异常发现滞后、备件与服务计划被动、运维经验难复制、业务处置无法形成数据反馈。
- 设备接入分散且跨区域安全治理复杂
- Topic、Schema 和指标口径不统一，难以横向比较
- 时序数据与业务系统割裂，异常无法快速转化为行动
- 运维诊断依赖专家经验，响应和复盘效率低
- 工单、控制指令和处置结果缺少回写闭环
- Visual: pain_goal_split

## 4. 方案总览
- Key message: 建设一套从 EMQX 安全接入到 DataLayers/Fabric 时序分析、Azure AI 异常诊断、Power BI 自然语言看板以及 Dynamics 365/Teams/设备控制回写的全球设备运营闭环平台。
- 全球设备 MQTT 安全接入与连接治理
- Topic/Schema/指标口径标准化
- 规则引擎实时预处理和 Kafka 兼容消息流
- 时序数据沉淀、特征工程和运营指标建模
- 异常检测、预测性维护和模式识别
- Visual: process_flow

## 5. 产品与能力映射
- Key message: 每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。
- 设备接入: EMQX
- 实时消息: FlowMQ
- 数据底座: DataLayers, Microsoft Fabric
- AI 与分析: Agent Service, Azure AI Foundry, Azure AI Search, Azure Machine Learning
- Copilot 交互: Copilot for Power BI, Microsoft Copilot Studio
- Visual: product_layer_matrix

## 6. 技术架构图
- Key message: 架构采用设备接入、实时消息、时序与数据平台、AI 分析、Copilot 交互、业务闭环和安全治理分层。数据从全球设备通过 EMQX 接入，经 FlowMQ/Fabric/DataLayers 形成实时与历史指标，再由 Azure ML/AI Foundry/AI Search 生成异常、预测和诊断，最终通过 Power BI、Copilot Studio、Dynamics 365、Teams 与设备控制通道闭环。
- 方案标题：场景 2.3：全球设备运营指标体系
- 业务场景：全球设备运营指标体系
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-3/artifacts/architecture.png`
- Visual: /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-3/artifacts/architecture.png

## 7. 实施路径
- Key message: 从 MVP 验证到规模化推广，分阶段降低集成和运营风险。
- 阶段一：指标与接入基线: 定义全球设备运营指标、设备身份和接入治理基线。
- 阶段二：实时数据与时序底座: 打通从设备消息到实时流、时序存储和分析数据集的链路。
- 阶段三：AI 分析与自然语言体验: 上线异常检测、预测性维护、模式识别和自然语言分析能力。
- 阶段四：自动化闭环与规模化运营: 把告警、工单、协同和控制指令纳入闭环，并扩展到全球区域。
- Visual: roadmap

## 8. 价值总结与下一步
- Key message: 把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。
- 设备接入成功率 >= 99%
- 关键遥测端到端延迟满足运营 SLA
- 异常平均发现时间下降 50%
- 重复故障平均诊断时间下降 40%
- 高风险备件缺货率下降 20%
- Visual: value_next_steps

