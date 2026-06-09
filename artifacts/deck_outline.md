# Deck Outline

主题：智能终端从听得懂到能执行的闭环升级方案

默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。

## 1. 智能终端从听得懂到能执行的闭环升级方案
- Key message: 构建一个以 Azure AI Foundry 和 Microsoft Copilot Studio 为智能体中枢、以 EMQX/FlowMQ/DataLayers/Microsoft Fabric 为设备与数据底座、以 Dynamics 365/Microsoft Teams/Azure IoT Operations 为执行通道的智能终端闭环系统。
- 为小组 workshop 分享生成可讲解、可画架构图、可继续生成 PPT 的解决方案内容。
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
- Key message: 智能终端升级不能只停留在语音识别层面，需要把用户意图、设备状态、异常分析、业务流程和执行动作串成可控闭环。
- 终端可以接收语音，但对用户真实意图、设备状态和业务规则理解不足。
- 语音交互、设备数据、告警、工单和运维动作割裂，难以形成闭环。
- 设备规模扩大后，安全接入、实时消息、异常检测和统一运维压力上升。
- 客户服务和运维决策依赖人工经验，响应慢且一致性不足。
- 让智能终端能识别自然语言命令，并理解用户意图。
- Visual: pain_goal_split

## 4. 方案总览
- Key message: 构建一个以 Azure AI Foundry 和 Microsoft Copilot Studio 为智能体中枢、以 EMQX/FlowMQ/DataLayers/Microsoft Fabric 为设备与数据底座、以 Dynamics 365/Microsoft Teams/Azure IoT Operations 为执行通道的智能终端闭环系统。
- 语音输入到意图识别
- 设备安全接入和实时事件处理
- 时序数据沉淀和异常检测
- 知识检索增强自动回答
- 智能体编排和诊断建议
- Visual: process_flow

## 5. 产品与能力映射
- Key message: 每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。
- 设备接入: Azure Digital Twins, Azure IoT Operations
- 实时消息: EMQX, FlowMQ
- 数据底座: DataLayers, Microsoft Fabric
- AI 与分析: Azure AI Custom Vision, Azure AI Foundry, Azure AI Language, Azure AI Search
- Copilot 交互: Agent Service, Azure AI Bot Service, Azure AI Speech, Microsoft 365 Agents SDK
- Visual: product_layer_matrix

## 6. 技术架构图
- Key message: 架构从智能终端和用户语音开始，经过语音识别、设备接入、实时消息、数据沉淀、意图理解、异常检测和智能体编排，最终进入设备控制、家庭自动化、工单、Teams 协作和统一运维闭环。
- 方案标题：智能终端从听得懂到能执行的闭环升级方案
- 业务场景：智能终端升级，从听得懂到能执行的闭环
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/artifacts/architecture.png`
- Visual: /Users/zhangpeng/Projects/NEW_AIDC/artifacts/architecture.png

## 7. 实施路径
- Key message: 从 MVP 验证到规模化推广，分阶段降低集成和运营风险。
- 阶段 1：语音交互与意图理解 MVP: 验证终端从语音输入到意图识别、自动回答的核心体验。
- 阶段 2：设备接入与数据底座: 让终端数据安全、实时、可治理地进入后端系统。
- 阶段 3：异常检测与 AI 诊断: 基于设备状态和历史数据识别异常，并生成诊断建议。
- 阶段 4：执行闭环与业务系统联动: 把回答、建议和诊断转化为设备控制、工单和协作动作。
- 阶段 5：统一运维与规模化推广: 支持多区域、多型号、多终端规模化运行和安全运维。
- Visual: roadmap

## 8. 价值总结与下一步
- Key message: 把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。
- 语音命令识别和意图理解准确率
- 自动回答命中率和用户满意度
- 设备异常发现提前量
- 自动执行成功率
- 告警到工单创建耗时
- Visual: value_next_steps

