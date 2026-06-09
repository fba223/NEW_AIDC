# Deck Outline

主题：场景 1.1：对话式智能终端闭环

默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。

## 1. 场景 1.1：对话式智能终端闭环
- Key message: 构建以EMQX/FlowMQ为实时消息底座、DataLayers/Fabric为数据底座、Azure AI Foundry/Copilot Studio为对话与智能体编排、Dynamics 365/Teams/Sentinel为运营闭环的对话式智能终端解决方案。
- 场景 1.1：对话式智能终端闭环
- 让设备从“能听懂”升级为“能安全可靠地完成动作”
- 基于识别卡片形成端到端售前方案、技术架构图和汇报材料。
- Visual: title_system

## 2. 输入卡片与需求摘要
- Key message: 15 张卡片共同构成从业务牵引到执行闭环的 AI workflow。
- 业务牵引: 客户服务, 决策制定
- 输入感知: 启用语音命令, 设备安全接入, 规则引擎可与实时数据预处理
- 理解分析: 了解用户意图, 检测异常, 时序数据沉淀与运营分析
- 生成交互: 自动回答, 将文本转换为语音, AI诊断与运维助手
- 执行闭环: 对话式智能终端闭环, 自动化家庭运营, 告警、工单与业务系统闭环
- Visual: zone_cards

## 3. 当前痛点与转型目标
- Key message: 设备侧语音和智能问答能力已经具备，但从用户意图到安全控制、执行反馈、告警工单和持续运营之间缺少统一闭环。
- 终端能听懂指令但缺少安全可控的动作闭环。
- 设备接入、消息流、AI分析和业务工单系统割裂。
- 异常检测、人工确认、执行回执缺乏统一链路。
- 用户可通过自然语言触发设备动作。
- 系统能在动作前完成意图、风险和状态校验。
- Visual: pain_goal_split

## 4. 方案总览
- Key message: 构建以EMQX/FlowMQ为实时消息底座、DataLayers/Fabric为数据底座、Azure AI Foundry/Copilot Studio为对话与智能体编排、Dynamics 365/Teams/Sentinel为运营闭环的对话式智能终端解决方案。
- 语音命令识别与自然语言理解
- 设备安全接入与主题治理
- 实时规则处理与消息流集成
- 时序数据沉淀、异常检测和运营分析
- 检索增强自动回答与语音播报
- Visual: process_flow

## 5. 产品与能力映射
- Key message: 每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。
- 设备接入: EMQX
- 实时消息: FlowMQ
- 数据底座: DataLayers, Microsoft Fabric, Power BI
- AI 与分析: Azure AI Foundry, Azure AI Language, Azure AI Bot Service, Azure Machine Learning
- Copilot 交互: Microsoft 365 Copilot, Agent Service, Microsoft Copilot Studio, Microsoft 365 Agents SDK
- Visual: product_layer_matrix

## 6. 技术架构图
- Key message: 架构以智能终端和设备网关为入口，通过EMQX/FlowMQ承载遥测、命令和回执；DataLayers/Fabric沉淀时序和运营数据；Azure AI Foundry、Speech、Language、Search、Machine Learning和Copilot Studio完成对话理解、检索增强、异常检测和动作编排；Azure IoT Operations、Digital Twins、Dynamics 365、Teams和安全运营产品完成执行、协作、审计和回写闭环。
- 方案标题：场景 1.1：对话式智能终端闭环
- 业务场景：对话式智能终端闭环
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-1/artifacts/architecture.png`
- Visual: /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-1/artifacts/architecture.png

## 7. 实施路径
- Key message: 从 MVP 验证到规模化推广，分阶段降低集成和运营风险。
- 阶段1：场景与接入基线: 确认核心语音指令、设备类型、主题规范和安全接入策略。
- 阶段2：实时消息与数据底座: 打通EMQX、FlowMQ、DataLayers和Microsoft Fabric的数据链路。
- 阶段3：AI理解与交互编排: 实现语音命令、意图识别、自动回答和AI诊断助手。
- 阶段4：执行闭环与安全运营: 将批准动作下发到设备，并联动工单、协作、安全和回执回写。
- 阶段5：试点运营与规模化: 以真实设备和用户群验证可靠性、体验和运营价值。
- Visual: roadmap

## 8. 价值总结与下一步
- Key message: 把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。
- 语音意图识别准确率 >= 90%
- 高频请求自动回答率 >= 60%
- 可自动执行动作成功率 >= 95%
- 异常到工单创建时延 < 1分钟
- 执行回执回写成功率 >= 99%
- Visual: value_next_steps

