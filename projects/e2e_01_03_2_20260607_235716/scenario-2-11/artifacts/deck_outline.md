# Deck Outline

主题：场景 2.11：数据合规、审计与风险预测

默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。

## 1. 场景 2.11：数据合规、审计与风险预测
- Key message: 构建一条从全球设备安全接入、实时事件流、长期审计留存、AI 异常检测到安全研判和业务处置回写的合规治理闭环。
- 场景 2.11：数据合规、审计与风险预测
- 以 EMQX 区域化接入控制为起点，经 FlowMQ 统一事件流、DataLayers 长期审计留存、Azure ML 异常检测，至 Sentinel/Security Copilot 安全研判与自动化闭环，构建全球数据合规、审计追踪与风险预测一体化治理体系。
- 把可视化卡片转化为可汇报的端到端解决方案、技术架构图和售前演示材料。
- Visual: title_system

## 2. 输入卡片与需求摘要
- Key message: 14 张卡片共同构成从业务牵引到执行闭环的 AI workflow。
- 业务牵引: 预测风险或欺诈, 安全运营
- 输入感知: 设备安全接入, loT接入安全审计与风险治理, Kafka实时数据流
- 理解分析: 检测异常, 实时异常检测与预测性维护, 时序数据沉淀与运营分析
- 生成交互: AI诊断与运维助手, 自然语言设备运营分析
- 执行闭环: 全球统一运维与自动化处置, 告警、工单与业务系统闭环
- Visual: zone_cards

## 3. 当前痛点与转型目标
- Key message: 企业需要在多区域、多产品线 IoT 接入环境下统一接入治理和数据规范，同时满足长期审计、风险预测、安全运营协同和业务系统闭环。
- 跨区域设备接入策略不一致，ACL、Topic、证书和认证失败事件难以统一治理
- 实时消息、长期审计数据与安全运营系统割裂，事件链路难以追溯
- 固定阈值告警误报多，缺少基于历史基线和机器学习的风险预测
- 安全研判、工单处置和处理结果回写缺少闭环
- 统一全球设备接入合规策略
- Visual: pain_goal_split

## 4. 方案总览
- Key message: 构建一条从全球设备安全接入、实时事件流、长期审计留存、AI 异常检测到安全研判和业务处置回写的合规治理闭环。
- 区域化设备身份、认证、ACL 与 Topic 治理
- Kafka 统一事件流和业务解耦
- 时序审计长期留存与合规追溯
- 基于 Azure Machine Learning 的异常检测和风险预测
- Security Copilot 辅助安全研判与处置建议
- Visual: process_flow

## 5. 产品与能力映射
- Key message: 每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。
- 设备接入: EMQX
- 实时消息: FlowMQ
- 数据底座: Microsoft Fabric, DataLayers, Power BI, Copilot for Power BI
- AI 与分析: Azure AI Foundry, Azure Machine Learning, Agent Service, Azure AI Custom Vision
- Copilot 交互: Microsoft 365 Copilot, Microsoft Security Copilot, Microsoft Copilot Studio, Microsoft Teams Premium
- Visual: product_layer_matrix

## 6. 技术架构图
- Key message: 五层架构：全球设备经 EMQX 安全接入，FlowMQ 统一实时事件流，DataLayers 和 Microsoft Fabric 承接审计与分析，Azure ML/Foundry/Copilot 生成风险洞察，Sentinel、Security Copilot、Dynamics 365、Teams 完成处置并回写。
- 方案标题：场景 2.11：数据合规、审计与风险预测
- 业务场景：数据合规、审计追踪与风险预测一体化治理
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-11/artifacts/architecture.png`
- Visual: /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-11/artifacts/architecture.png

## 7. 实施路径
- Key message: 从 MVP 验证到规模化推广，分阶段降低集成和运营风险。
- 阶段一：接入与数据规范基线: 统一设备身份、Topic、Schema、ACL 和审计事件模型。
- 阶段二：实时流与审计留存: 通过 FlowMQ 和 DataLayers 打通实时流与长期留存。
- 阶段三：AI 异常检测与风险预测: 基于历史基线和实时事件生成风险评分与告警降噪。
- 阶段四：安全研判与自动化闭环: 用 Security Copilot 和 Copilot Studio 推动事件研判、工单协作和回写。
- Visual: roadmap

## 8. 价值总结与下一步
- Key message: 把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。
- 认证失败和越权访问识别率
- 审计事件可追溯覆盖率
- 异常检测准确率和误报下降率
- 高危事件平均研判时间 MTTA
- 工单闭环平均处理时间 MTTR
- Visual: value_next_steps

