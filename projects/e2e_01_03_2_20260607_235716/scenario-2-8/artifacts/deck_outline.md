# Deck Outline

主题：场景 2.8：接入-治理-存储-分析一条链

默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。

## 1. 场景 2.8：接入-治理-存储-分析一条链
- Key message: 以EMQX/FlowMQ承载安全接入和实时消息流，以DataLayers、Microsoft Fabric和Power BI沉淀时序与运营分析，以Azure AI Foundry、Azure Machine Learning和Copilot能力完成预测诊断，并把工单、协作和控制指令回写至消息流。
- 场景 2.8：接入-治理-存储-分析一条链
- 从设备接入即完成数据标准化与治理，经时序分层存储直达 AI 分析与业务闭环，构建全球 IoT 数据底座的一站式链路，避免后期反复补管道。
- 为场景2.8产出可讲解、可落地的端到端解决方案、架构图和售前PPT。
- Visual: title_system

## 2. 输入卡片与需求摘要
- Key message: 13 张卡片共同构成从业务牵引到执行闭环的 AI workflow。
- 业务牵引: 全球客户洞察与精细化运营, 全球备件、库存与履约优化
- 输入感知: 设备安全接入, Topic、Schema与设备数据规范治理, 规则引擎可与实时数据预处理
- 理解分析: 时序数据沉淀与运营分析, 实时异常检测与预测性维护, 预测事件和结果
- 生成交互: AI诊断与运维助手, 自然语言设备运营分析
- 执行闭环: 全球统一运维与自动化处置, 告警、工单与业务系统闭环, 对话式智能终端闭环
- Visual: zone_cards

## 3. 当前痛点与转型目标
- Key message: 全球设备运营需要在接入初期完成数据治理和分析闭环，否则后续每增加一个区域、产品线或业务场景都要重复补接入规范、清洗逻辑、数据管道和处置流程。
- 多区域设备接入规范不一致，Topic、字段、单位和错误码口径分散
- 设备数据先接入后治理导致后期反复补管道
- 时序数据、告警、工单和供应链系统割裂
- 固定阈值告警误报多，预测性维护和备件规划滞后
- AI分析结果缺少回写到消息流和业务系统的闭环
- Visual: pain_goal_split

## 4. 方案总览
- Key message: 以EMQX/FlowMQ承载安全接入和实时消息流，以DataLayers、Microsoft Fabric和Power BI沉淀时序与运营分析，以Azure AI Foundry、Azure Machine Learning和Copilot能力完成预测诊断，并把工单、协作和控制指令回写至消息流。
- MQTT/TLS安全接入、认证授权和ACL治理
- Topic、Schema、设备身份和消息语义统一
- 规则引擎过滤、转换、富化与多路分发
- DataLayers时序热/温/冷分层存储和低延迟查询
- Fabric/Power BI运营建模与自然语言分析
- Visual: process_flow

## 5. 产品与能力映射
- Key message: 每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。
- 实时消息: EMQX, FlowMQ
- 数据底座: DataLayers, Microsoft Fabric, Power BI
- AI 与分析: Azure Machine Learning, Azure AI Foundry
- Copilot 交互: Microsoft Copilot Studio, Copilot for Power BI, Azure AI Speech
- 业务应用: Dynamics 365 Supply Chain Management, Dynamics 365, Microsoft Teams
- Visual: product_layer_matrix

## 6. 技术架构图
- Key message: 架构采用从设备接入、消息治理、时序存储、AI分析、生成交互到业务闭环的端到端链路，核心反馈回路是处理结果和控制指令经业务系统或智能体回写至EMQX消息流。
- 方案标题：场景 2.8：接入-治理-存储-分析一条链
- 业务场景：设备接入即完成数据标准化与治理，经时序分层存储直达AI分析与业务闭环。
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-8/artifacts/architecture.png`
- Visual: /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-8/artifacts/architecture.png

## 7. 实施路径
- Key message: 从 MVP 验证到规模化推广，分阶段降低集成和运营风险。
- 阶段1：接入标准与安全基线: 统一全球设备接入、Topic命名、身份认证和安全监控。
- 阶段2：实时治理与时序底座: 在入口完成数据质量治理并沉淀可复用时序数据。
- 阶段3：运营分析与预测模型: 建立设备健康、客户运营和备件预测分析能力。
- 阶段4：AI诊断与业务闭环: 把预测和诊断结果接入运维助手、工单系统和控制回写链路。
- 阶段5：全球复制与持续运营: 将接入、治理、监控和处置模板复制到更多区域和产品线。
- Visual: roadmap

## 8. 价值总结与下一步
- Key message: 把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。
- 设备接入成功率和在线率提升
- Schema校验通过率和消息质量提升
- 异常发现到工单创建时长下降
- 误报告警比例下降
- 预测性维护命中率提升
- Visual: value_next_steps

