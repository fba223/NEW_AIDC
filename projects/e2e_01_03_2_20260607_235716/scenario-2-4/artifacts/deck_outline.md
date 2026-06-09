# Deck Outline

主题：场景 2.4：全球客户洞察与精细化运营

默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。

## 1. 场景 2.4：全球客户洞察与精细化运营
- Key message: 以EMQX、FlowMQ和DataLayers承接全球设备数据，以Microsoft Fabric、Azure Machine Learning和Azure AI Foundry构建客户洞察与预测模型，并通过Copilot、Dynamics 365、Teams和工单闭环把洞察回写至客户数据平台。
- 场景 2.4：全球客户洞察与精细化运营
- 把设备活跃度、功能使用、故障频率、地域分布、订阅服务状态和售后记录转化为客户经营数据，支撑客户分群、流失预测、增购推荐、服务续费和区域市场策略。
- 基于卡片组合形成可落地的端到端方案，用于售前交流、方案架构讲解和后续PPT输出。
- Visual: title_system

## 2. 输入卡片与需求摘要
- Key message: 15 张卡片共同构成从业务牵引到执行闭环的 AI workflow。
- 业务牵引: 全球客户洞察与精细化运营, 了解客户, 预测客户流失
- 输入感知: 设备安全接入, Kafka生态与企业数据平台集成, 设备日志、故障码与AI数据检索
- 理解分析: 时序数据沉淀与运营分析, 实时异常检测与预测性维护, 分析情绪
- 生成交互: AI诊断与运维助手, 自然语言设备运营分析, 生成上下文文本
- 执行闭环: 告警、工单与业务系统闭环, 对话式智能终端闭环, 全球统一运维与自动化处置
- Visual: zone_cards

## 3. 当前痛点与转型目标
- Key message: 企业拥有大量全球设备运行与售后数据，但缺少贯通设备行为、客户经营、订阅服务、售后处理和市场动作的实时闭环，导致客户分群不准、流失预警滞后、增购推荐粗放、服务续费和区域策略缺乏数据依据。
- 设备遥测、日志、故障码、订阅状态和售后记录分散，难以形成客户经营视图。
- 全球区域、产品型号、渠道和租户的连接治理与数据规范不统一。
- 客户分群、流失预测、增购推荐和服务续费缺少实时设备行为数据支撑。
- 告警、工单、客服、供应链和触达动作之间缺少可回写的闭环。
- 形成客户360洞察、客户分群和流失风险预测能力。
- Visual: pain_goal_split

## 4. 方案总览
- Key message: 以EMQX、FlowMQ和DataLayers承接全球设备数据，以Microsoft Fabric、Azure Machine Learning和Azure AI Foundry构建客户洞察与预测模型，并通过Copilot、Dynamics 365、Teams和工单闭环把洞察回写至客户数据平台。
- 全球设备安全接入与多租户Topic治理
- MQTT到Kafka生态的数据流集成
- 时序数据沉淀、客户经营特征构建和BI分析
- 流失预测、增购推荐、异常检测和预测性维护
- RAG知识检索、AI诊断助手和自然语言设备运营分析
- Visual: process_flow

## 5. 产品与能力映射
- Key message: 每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。
- 设备接入: EMQX
- 实时消息: FlowMQ
- 数据底座: DataLayers, Microsoft Fabric
- AI 与分析: Azure AI Search, Azure Machine Learning, Azure AI Foundry, Azure AI Language
- Copilot 交互: Copilot for Power BI, Microsoft Copilot Studio, Microsoft 365 Agents SDK, Microsoft 365 Copilot
- Visual: product_layer_matrix

## 6. 技术架构图
- Key message: 架构按设备接入、实时消息流、数据底座、AI分析、Copilot交互、业务闭环和安全治理分层。设备数据经EMQX安全接入，通过FlowMQ进入Kafka生态，同时沉淀到DataLayers和Microsoft Fabric；Azure Machine Learning、Azure AI Foundry、Azure AI Search和语言/视觉AI形成预测、检索和诊断能力；Copilot和Power BI面向运营人员交互；Dynamics 365、Teams和供应链系统承接闭环动作，结果回写客户数据平台。
- 方案标题：场景 2.4：全球客户洞察与精细化运营
- 业务场景：全球客户洞察与精细化运营
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-4/artifacts/architecture.png`
- Visual: /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-4/artifacts/architecture.png

## 7. 实施路径
- Key message: 从 MVP 验证到规模化推广，分阶段降低集成和运营风险。
- 阶段一：数据接入与治理基线: 建立全球设备安全接入、Topic规范、ACL和基础监控。
- 阶段二：实时数据流与数据底座: 打通FlowMQ、DataLayers、Microsoft Fabric和知识检索链路。
- 阶段三：AI洞察与业务模型: 构建客户分群、流失预测、异常检测、预测性维护和情绪分析能力。
- 阶段四：业务闭环与规模化推广: 把洞察动作接入Dynamics 365、Teams、工单和客户数据平台并形成闭环。
- Visual: roadmap

## 8. 价值总结与下一步
- Key message: 把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。
- 客户分群覆盖率和标签准确率
- 流失预测AUC、召回率和留存转化率
- 增购推荐点击率、转化率和服务续费率
- 设备在线率、连接成功率、消息延迟和消费者积压
- 告警误报率、平均排障时间和工单闭环时长
- Visual: value_next_steps

