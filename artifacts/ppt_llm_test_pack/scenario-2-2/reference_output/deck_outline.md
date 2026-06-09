# Deck Outline

主题：场景 2.2：一套消息底座贯通设备、数据平台与业务系统

默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。

## 1. 一套消息底座贯通设备、数据平台与业务系统
- Key message: 用 FlowMQ + EMQX 汇聚并治理全球设备消息，再把同一条实时消息流分发给数据分析、AI 诊断、业务工单和设备控制链路。
- 场景 2.2：一套消息底座贯通设备、数据平台与业务系统
- 以 FlowMQ + EMQX 为统一消息底座，用一份消息流同时喂给 Kafka 分析管道、AMQP 业务系统和 MQTT 设备控制链路，终结多套 Broker 并存的碎片化局面。
- 用卡片共创一套端到端方案，说明如何终结多套 Broker 并存、打通设备数据、分析平台和业务闭环。
- Visual: title_system

## 2. 输入卡片与需求摘要
- Key message: 15 张卡片共同构成从业务牵引到执行闭环的 AI workflow。
- 业务牵引: 全球客户洞察与精细化运营, 全球备件、库存与履约优化
- 输入感知: 多协议与多消息模式统一, Kafka生态与企业数据平台集成, 规则引擎可与实时数据预处理
- 理解分析: 时序数据沉淀与运营分析, 实时异常检测与预测性维护, 识别数据模式
- 生成交互: AI诊断与运维助手, 自然语言设备运营分析, 自动回答
- 执行闭环: 告警、工单与业务系统闭环, 全球统一运维与自动化处置, 对话式智能终端闭环
- Visual: zone_cards

## 3. 当前痛点与转型目标
- Key message: 企业同时维护设备接入 Broker、Kafka 分析管道、AMQP 业务消息和 MQTT 控制链路，导致消息重复、状态割裂、故障处置慢、数据治理成本高。
- MQTT、Kafka、AMQP 链路割裂，重复建设连接器和桥接程序。
- 设备遥测、告警、工单和控制指令分散在不同系统，难以形成闭环。
- 全球设备接入需要认证授权、Topic 隔离、连接审计和高可用治理。
- 数据平台、AI 模型和业务系统对实时消息的消费口径不一致。
- 一份设备消息流同时服务分析、业务和控制。
- Visual: pain_goal_split

## 4. 方案总览
- Key message: 用 FlowMQ + EMQX 汇聚并治理全球设备消息，再把同一条实时消息流分发给数据分析、AI 诊断、业务工单和设备控制链路。
- 统一多协议消息底座
- 设备安全接入与连接治理
- 实时规则预处理和消息路由
- 时序数据沉淀与运营分析
- AI 异常检测与预测性维护
- Visual: process_flow

## 5. 产品与能力映射
- Key message: 每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。
- 设备接入: EMQX
- 实时消息: FlowMQ
- 数据底座: DataLayers, Microsoft Fabric, Power BI
- AI 与分析: Azure AI Foundry, Azure AI Search, Azure Machine Learning
- Copilot 交互: Azure AI Bot Service, Azure AI Speech, Copilot for Power BI, Microsoft 365 Agents SDK
- Visual: product_layer_matrix

## 6. 技术架构图
- Key message: 架构以全球设备为源头，经 EMQX 完成安全接入和规则预处理，再进入 FlowMQ 形成统一消息流；同一消息流分别以 Kafka、AMQP、MQTT 模式服务数据平台、业务系统和设备控制，分析与工单结果回写消息流。
- 方案标题：一套消息底座贯通设备、数据平台与业务系统
- 业务场景：场景 2.2：一套消息底座贯通设备、数据平台与业务系统
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-2/artifacts/architecture.png`
- Visual: /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-2/artifacts/architecture.png

## 7. 实施路径
- Key message: 从 MVP 验证到规模化推广，分阶段降低集成和运营风险。
- 阶段 1：消息底座与接入治理: 建立 EMQX + FlowMQ 的统一消息入口。
- 阶段 2：数据平台与实时分析接入: 让 Kafka 分析管道和数据平台直接消费统一消息流。
- 阶段 3：AI 诊断与预测维护: 形成异常检测、预测维护和知识问答能力。
- 阶段 4：业务闭环与自动化处置: 把告警、工单、协同和设备控制接入同一消息回路。
- 阶段 5：全球化推广与治理运营: 扩展到多区域、多产品线和安全运营场景。
- Visual: roadmap

## 8. 价值总结与下一步
- Key message: 把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。
- Broker/连接器数量减少 30%-50%
- 告警到工单创建时延降至分钟级
- 关键设备异常提前识别率提升
- 设备数据进入分析平台的端到端延迟降低
- 工单状态回写完整率达到 95% 以上
- Visual: value_next_steps

