# Deck Outline

主题：场景 1.2：设备故障自助与预测性维护

默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。

## 1. 场景 1.2：设备故障自助与预测性维护
- Key message: 以安全设备接入和实时消息流为底座，结合时序数据、机器学习和 Copilot 诊断助手，将故障预测、工单创建、备件规划和设备控制回执串成闭环。
- 场景 1.2：设备故障自助与预测性维护
- 从设备实时遥测中预判故障、自动生成诊断建议并闭环驱动工单与维保动作，将售后模式从“报修后的响应”转为“故障前干预”。
- 围绕识别出的卡片，形成从设备实时遥测到诊断建议、工单处置、维保履约和反馈回写的端到端解决方案。
- Visual: title_system

## 2. 输入卡片与需求摘要
- Key message: 12 张卡片共同构成从业务牵引到执行闭环的 AI workflow。
- 业务牵引: 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 流程优化
- 输入感知: 设备安全接入, 设备日志、故障码与AI数据检索, Kafka实时数据流
- 理解分析: 实时异常检测与预测性维护, 时序数据沉淀与运营分析
- 生成交互: AI诊断与运维助手, 自然语言设备运营分析
- 执行闭环: 告警、工单与业务系统闭环, 对话式智能终端闭环
- Visual: zone_cards

## 3. 当前痛点与转型目标
- Key message: 设备售后链路长期停留在用户报修后的被动响应，导致故障发现滞后、备件和人力计划不准、客服排障依赖个人经验，且处理结果无法反哺设备数据与模型。
- 设备分布全球，接入协议、Topic、身份和安全治理复杂。
- 售后依赖报修后响应，难以及时预测故障和规划备件。
- 故障码、日志、手册、FAQ、维修记录分散，客服和运维排查效率低。
- 实时告警噪声高，固定阈值容易误报，影响处置优先级。
- 工单、供应链、协作和设备控制链路割裂，处理结果难以回写数据流。
- Visual: pain_goal_split

## 4. 方案总览
- Key message: 以安全设备接入和实时消息流为底座，结合时序数据、机器学习和 Copilot 诊断助手，将故障预测、工单创建、备件规划和设备控制回执串成闭环。
- 全球设备安全接入与 Topic 治理
- MQTT 到 Kafka 的实时数据流
- 时序数据沉淀和冷热分层
- 日志、故障码和维修知识检索
- 异常检测与故障风险预测
- Visual: process_flow

## 5. 产品与能力映射
- Key message: 每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。
- 设备接入: EMQX
- 实时消息: FlowMQ
- 数据底座: DataLayers, Microsoft Fabric
- AI 与分析: Azure Machine Learning, Azure AI Foundry, Agent Service, Azure AI Search
- Copilot 交互: Microsoft 365 Copilot, Microsoft Copilot Studio, Copilot for Power BI, Azure AI Speech
- Visual: product_layer_matrix

## 6. 技术架构图
- Key message: 架构以 EMQX 作为设备接入入口，FlowMQ 将实时事件转换为 Kafka 数据流，DataLayers 与 Microsoft Fabric 承载时序和分析底座，Azure Machine Learning、Azure AI Foundry 与 Azure AI Search 生成异常预测和诊断建议，Copilot Studio、Dynamics 365、Teams 与 Dynamics 365 Supply Chain Management 完成工单、协作、备件和反馈回写。
- 方案标题：场景 1.2：设备故障自助与预测性维护
- 业务场景：设备故障自助与预测性维护
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-2/artifacts/architecture.png`
- Visual: /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-2/artifacts/architecture.png

## 7. 实施路径
- Key message: 从 MVP 验证到规模化推广，分阶段降低集成和运营风险。
- 阶段一：接入与数据盘点: 建立设备接入、数据主题、故障码和知识资产清单。
- 阶段二：实时流与数据底座: 打通遥测、告警、工单和运营分析数据流。
- 阶段三：AI 诊断与预测模型: 建立故障风险评分、异常检测和诊断建议能力。
- 阶段四：业务闭环试点: 在重点区域或关键设备型号上闭环工单、备件和协作处理。
- 阶段五：规模化与持续优化: 扩展到更多产品线和区域，并用闭环反馈持续优化模型。
- Visual: roadmap

## 8. 价值总结与下一步
- Key message: 把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。
- 预测命中率与提前预警时间
- 告警误报率下降比例
- 平均诊断时间 MTTA 降低比例
- 平均修复时间 MTTR 降低比例
- 自动生成工单占比
- Visual: value_next_steps

