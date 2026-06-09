# Deck Outline

主题：场景 2.1：多区域就近接入 + 本地合规 + 全球洞察

默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。

## 1. 场景 2.1：多区域就近接入 + 本地合规 + 全球洞察
- Key message: 构建“区域就近接入 + 本地合规治理 + 全球脱敏聚合 + AI 洞察 + 告警工单闭环”的全球设备运营平台。
- 场景 2.1：多区域就近接入 + 本地合规 + 全球洞察
- 设备按区域就近低时延接入，敏感数据本地合规处理，脱敏聚合后跨境汇聚，总部通过 AI 驱动的全球经营视图实现统一洞察与闭环运营。
- 产出一套可用于售前沟通的端到端技术方案、架构图和汇报材料。
- Visual: title_system

## 2. 输入卡片与需求摘要
- Key message: 15 张卡片共同构成从业务牵引到执行闭环的 AI workflow。
- 业务牵引: 全球客户洞察与精细化运营, 全球备件、库存与履约优化, 获得市场洞察
- 输入感知: 设备安全接入, 跨域集群与主题级数据互通, Topic、Schema与设备数据规范治理
- 理解分析: 时序数据沉淀与运营分析, 实时异常检测与预测性维护, 简化数据分析
- 生成交互: AI诊断与运维助手, 自然语言设备运营分析, 生成上下文文本
- 执行闭环: 全球统一运维与自动化处置, 告警、工单与业务系统闭环
- Visual: zone_cards

## 3. 当前痛点与转型目标
- Key message: 全球设备运营数据分散在不同区域和系统中，既要满足本地合规，又要让总部获得统一经营洞察并推动运维、库存和履约动作。
- 跨区域设备接入延迟高且协议/主题不统一
- 敏感数据跨境流动受合规约束
- 区域数据孤岛导致总部缺少统一经营视图
- 异常检测和预测性维护难以闭环到工单与业务系统
- 安全审计和运维处置依赖人工经验
- Visual: pain_goal_split

## 4. 方案总览
- Key message: 构建“区域就近接入 + 本地合规治理 + 全球脱敏聚合 + AI 洞察 + 告警工单闭环”的全球设备运营平台。
- 设备安全接入与多协议消息流
- 跨域集群和主题级数据互通
- Topic/Schema 数据规范治理
- 规则引擎实时预处理
- 本地时序数据沉淀与合规治理
- Visual: process_flow

## 5. 产品与能力映射
- Key message: 每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。
- 设备接入: EMQX
- 实时消息: FlowMQ
- 数据底座: DataLayers, Microsoft Fabric
- AI 与分析: Azure Machine Learning, Azure AI Foundry, Azure AI Language, Azure Maps
- Copilot 交互: Microsoft Copilot Studio
- Visual: product_layer_matrix

## 6. 技术架构图
- Key message: 区域设备通过 EMQX 就近接入，FlowMQ/Kafka 生态连接企业数据平台；DataLayers 在区域侧执行本地合规、时序沉淀、脱敏聚合与 Topic/Schema 治理；总部 Microsoft Fabric 聚合数据并供 Azure Machine Learning、Azure AI Foundry、Power BI/Copilot 分析；告警和工单经 Copilot Studio、Dynamics 365、Teams 回写消息流形成闭环。
- 方案标题：场景 2.1：多区域就近接入 + 本地合规 + 全球洞察
- 业务场景：设备按区域就近低时延接入，敏感数据本地合规处理，脱敏聚合后跨境汇聚，总部通过 AI 驱动的全球经营视图实现统一洞察与闭环运营。
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-1/artifacts/architecture.png`
- Visual: /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-1/artifacts/architecture.png

## 7. 实施路径
- Key message: 从 MVP 验证到规模化推广，分阶段降低集成和运营风险。
- 阶段 1：区域接入与消息规范试点: 在 1-2 个区域验证设备安全接入、主题规范和实时消息可靠性。
- 阶段 2：本地合规处理与数据沉淀: 建立本地敏感数据处理、时序沉淀和脱敏聚合机制。
- 阶段 3：总部洞察与 AI 分析: 在总部构建全球经营视图、预测模型和异常分析能力。
- 阶段 4：AI 运维助手与闭环运营: 把洞察转化为可执行告警、工单和业务协同。
- Visual: roadmap

## 8. 价值总结与下一步
- Key message: 把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。
- 设备接入端到端延迟
- 消息投递成功率
- 本地合规处理覆盖率
- 跨境数据脱敏合规通过率
- 异常检测准确率和提前预警时间
- Visual: value_next_steps

