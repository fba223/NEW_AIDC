# Deck Outline

主题：场景 2.5：全球备件、库存与履约优化

默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。

## 1. 场景 2.5：全球备件、库存与履约优化
- Key message: 通过 EMQX/FlowMQ/DataLayers/Fabric 打通设备与供应链数据，用 Azure AI 与 Dynamics 365 将预测、诊断、履约和工单回写闭环自动化。
- 场景 2.5：全球备件、库存与履约优化
- 以设备故障趋势驱动备件需求预测，联动全球库存与履约网络，实现从故障感知到供应链闭环的智能优化。
- 把故障感知、备件需求预测、库存优化、履约执行和告警/工单回写串成可落地的端到端方案。
- Visual: title_system

## 2. 输入卡片与需求摘要
- Key message: 12 张卡片共同构成从业务牵引到执行闭环的 AI workflow。
- 业务牵引: 全球备件、库存与履约优化, 预测和规划需求
- 输入感知: 设备安全接入, 规则引擎可与实时数据预处理, 设备日志、故障码与AI数据检索
- 理解分析: 时序数据沉淀与运营分析, 实时异常检测与预测性维护
- 生成交互: AI诊断与运维助手, 自然语言设备运营分析
- 执行闭环: 全球统一运维与自动化处置, 告警、工单与业务系统闭环, 自动履行
- Visual: zone_cards

## 3. 当前痛点与转型目标
- Key message: 全球设备故障趋势无法稳定转化为备件需求、库存调拨和履约动作，导致缺件、过量库存、维修延迟和服务体验波动。
- 设备故障码、维修记录、库存和履约数据分散，难以提前预测备件需求。
- 跨区域库存水位、维修负载和供应链履约计划缺少统一优化。
- 告警、工单、业务系统和设备控制链路之间反馈不及时。
- 运维人员需要依赖专家经验解释故障并决定下一步处置。
- 提前识别高风险部件和区域备件缺口。
- Visual: pain_goal_split

## 4. 方案总览
- Key message: 通过 EMQX/FlowMQ/DataLayers/Fabric 打通设备与供应链数据，用 Azure AI 与 Dynamics 365 将预测、诊断、履约和工单回写闭环自动化。
- 设备安全接入与连接治理
- 规则引擎和实时数据预处理
- 时序数据沉淀、检索和运营分析
- 异常检测、需求预测和预测性维护
- AI 诊断助手与自然语言 BI
- Visual: process_flow

## 5. 产品与能力映射
- Key message: 每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。
- 设备接入: EMQX, Azure IoT Operations
- 实时消息: FlowMQ
- 数据底座: Microsoft Fabric, DataLayers, Azure AI Search
- AI 与分析: Azure Machine Learning, Azure AI Foundry, Azure Digital Twins
- Copilot 交互: Power BI, Microsoft Copilot Studio, Copilot for Power BI
- Visual: product_layer_matrix

## 6. 技术架构图
- Key message: 设备通过安全 MQTT 接入 EMQX，消息经规则引擎和 FlowMQ 分发至 DataLayers、Fabric 与业务系统；AI 层基于时序、知识和供应链数据完成预测、诊断与助手编排；执行层联动 Dynamics 365、Teams、IoT Operations 和设备控制链路，并把告警/工单结果回写至消息流。
- 方案标题：场景 2.5：全球备件、库存与履约优化
- 业务场景：全球备件、库存与履约优化
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-5/artifacts/architecture.png`
- Visual: /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-5/artifacts/architecture.png

## 7. 实施路径
- Key message: 从 MVP 验证到规模化推广，分阶段降低集成和运营风险。
- 阶段一：数据与接入基线: 建立全球设备安全接入、主题规范、规则引擎和数据落地基线。
- 阶段二：分析与预测模型: 构建异常检测、故障风险、备件需求和库存缺口预测能力。
- 阶段三：AI 助手与业务闭环: 把预测和诊断结果转化为可执行的工单、履约和协同动作。
- 阶段四：全球化推广与自动优化: 将区域模板、安全监控和自动履行扩展到全球多区域运营。
- Visual: roadmap

## 8. 价值总结与下一步
- Key message: 把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。
- 关键备件缺货率下降
- 预测性维护命中率提升
- 平均维修等待时间缩短
- 告警到工单创建时延降低
- 工单处理结果回写率提升
- Visual: value_next_steps

