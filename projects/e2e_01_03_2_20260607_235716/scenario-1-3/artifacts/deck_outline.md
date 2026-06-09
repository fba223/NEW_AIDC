# Deck Outline

主题：场景 1.3：多语言智能客服与售后知识助手

默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。

## 1. 场景 1.3：多语言智能客服与售后知识助手
- Key message: 建设以 EMQX/FlowMQ/DataLayers 为实时数据与知识输入、Azure AI Foundry/Azure AI Search/Copilot Studio 为智能客服核心、Dynamics 365/Teams 为执行闭环的多语言售后知识助手。
- 场景 1.3：多语言智能客服与售后知识助手
- 将产品手册、FAQ、工单和售后经验沉淀为可复用的多语言智能客服知识底座，帮助出海品牌降低海外客服成本、统一服务质量、快速复用国内售后知识。
- 基于识别卡片设计从设备与知识输入、理解分析、生成交互到执行闭环的端到端售前方案。
- Visual: title_system

## 2. 输入卡片与需求摘要
- Key message: 12 张卡片共同构成从业务牵引到执行闭环的 AI workflow。
- 业务牵引: 客户服务
- 输入感知: 设备安全接入, 规则引擎可与实时数据预处理, 设备日志、故障码与AI数据检索
- 理解分析: 了解用户意图, 汇总文本, 时序数据沉淀与运营分析
- 生成交互: 翻译文本, 自动回答, AI诊断与运维助手
- 执行闭环: 告警、工单与业务系统闭环, 对话式智能终端闭环
- Visual: zone_cards

## 3. 当前痛点与转型目标
- Key message: 出海品牌面对多地区、多语言、多设备型号的售后服务，需要在降低客服成本的同时保持一致回答质量，并把设备告警、故障码与工单经验持续沉淀。
- 海外客服成本高且语言覆盖难
- 国内售后知识难以快速复用到海外市场
- 产品手册、FAQ、工单、设备日志分散
- 告警与工单处理结果未形成统一反馈回路
- 多语言自动问答与翻译
- Visual: pain_goal_split

## 4. 方案总览
- Key message: 建设以 EMQX/FlowMQ/DataLayers 为实时数据与知识输入、Azure AI Foundry/Azure AI Search/Copilot Studio 为智能客服核心、Dynamics 365/Teams 为执行闭环的多语言售后知识助手。
- 设备与消息安全接入
- 实时规则预处理与 Kafka 流集成
- 产品手册/FAQ/工单/故障码知识检索
- 用户意图识别和文本汇总
- 多语言翻译与自动回答
- Visual: process_flow

## 5. 产品与能力映射
- Key message: 每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。
- 设备接入: DataLayers, EMQX
- 实时消息: FlowMQ
- 数据底座: Microsoft Fabric, Power BI
- AI 与分析: Azure AI Bot Service, Azure AI Foundry, Azure AI Language, Azure AI Search
- Copilot 交互: Microsoft 365 Agents SDK, Microsoft 365 Copilot, Microsoft Copilot Studio, Microsoft Teams Premium
- Visual: product_layer_matrix

## 6. 技术架构图
- Key message: 海外设备与客服渠道通过 EMQX、FlowMQ 和 Bot Service 接入，DataLayers/Fabric/Azure AI Search 构成数据与知识底座，Azure AI Foundry、Language、Translator 和 Copilot Studio 提供多语言问答、诊断和智能体编排，Dynamics 365、Teams 与消息流完成工单反馈闭环。
- 方案标题：场景 1.3：多语言智能客服与售后知识助手
- 业务场景：多语言智能客服与售后知识助手
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-3/artifacts/architecture.png`
- Visual: /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-3/artifacts/architecture.png

## 7. 实施路径
- Key message: 从 MVP 验证到规模化推广，分阶段降低集成和运营风险。
- 阶段 1：知识与数据盘点: 明确客服知识来源、设备数据主题和工单闭环边界。
- 阶段 2：接入与知识底座建设: 搭建设备消息、工单数据和知识检索底座。
- 阶段 3：智能体与多语言交互: 实现意图理解、翻译、自动回答和诊断助手。
- 阶段 4：业务闭环与运营优化: 将告警、工单和人工协同结果回写消息流并持续评估。
- Visual: roadmap

## 8. 价值总结与下一步
- Key message: 把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。
- 自动回答解决率
- 人工转接率
- 平均首次响应时间
- 平均工单处理时长
- 多语言知识复用率
- Visual: value_next_steps

