# Deck Outline

主题：场景 1.4：视觉增强的设备安装、质检与现场诊断

默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。

## 1. 视觉增强的设备安装、质检与现场诊断端到端方案
- Key message: 以EMQX/FlowMQ/DataLayers为实时设备与时序底座，结合Azure视觉、文档理解、AI检索、机器学习和Copilot交互，把现场证据、设备状态、故障知识和业务工单串成可审计的诊断与处置闭环。
- 场景 1.4：视觉增强的设备安装、质检与现场诊断
- 将现场照片、铭牌、票据和维修单等非结构化资料与设备实时状态和历史故障关联，由 AI 视觉和文档理解驱动安装验收、故障诊断、质检复核和维修建议。
- 形成一套可在售后、质检、运维和备件履约团队之间落地的AI增强闭环方案，并支撑后续架构图与售前演示材料。
- Visual: title_system

## 2. 输入卡片与需求摘要
- Key message: 12 张卡片共同构成从业务牵引到执行闭环的 AI workflow。
- 业务牵引: 全球备件、库存与履约优化, 全球客户洞察与精细化运营
- 输入感知: 视觉增强的安装、质检与现场诊断, 设备安全接入, 设备日志、故障码与AI数据检索
- 理解分析: 时序数据沉淀与运营分析, 实时异常检测与预测性维护
- 生成交互: AI诊断与运维助手, 自动回答
- 执行闭环: 告警、工单与业务系统闭环, 对话式智能终端闭环, 全球统一运维与自动化处置
- Visual: zone_cards

## 3. 当前痛点与转型目标
- Key message: 现场资料非结构化、设备数据与业务系统割裂、诊断依赖人工经验，导致安装验收、质检复核、维修建议和备件履约难以规模化。
- 现场照片、铭牌、票据和维修单等非结构化资料难以与设备实时状态、历史故障和工单关联
- 跨区域设备接入、日志、故障码和服务记录分散，导致诊断慢、复核难
- 备件库存和维修资源缺少基于设备健康与故障趋势的预测依据
- 处理结果未稳定回写知识库和消息流，经验难以沉淀复用
- 安装验收自动化辅助
- Visual: pain_goal_split

## 4. 方案总览
- Key message: 以EMQX/FlowMQ/DataLayers为实时设备与时序底座，结合Azure视觉、文档理解、AI检索、机器学习和Copilot交互，把现场证据、设备状态、故障知识和业务工单串成可审计的诊断与处置闭环。
- 现场图像与文档结构化
- 设备安全接入和消息流分发
- 日志/故障码/维修知识检索增强
- 实时异常检测和预测性维护
- 诊断助手与自动回答
- Visual: process_flow

## 5. 产品与能力映射
- Key message: 每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。
- 实时消息: EMQX, FlowMQ
- 数据底座: Microsoft Fabric, DataLayers, Power BI
- AI 与分析: Azure Machine Learning, Azure AI Foundry, Azure AI Vision, Azure AI Document Intelligence
- Copilot 交互: Microsoft Copilot Studio, Azure AI Bot Service, Microsoft 365 Agents SDK
- 业务应用: Dynamics 365 Supply Chain Management, Dynamics 365, Microsoft Teams
- Visual: product_layer_matrix

## 6. 技术架构图
- Key message: 采用边缘设备接入、实时消息流、时序与知识数据底座、AI分析与智能体交互、业务闭环和安全治理六层架构。现场图文资料与设备遥测共同进入数据底座，AI模型和检索增强生成诊断建议，再通过工单、协同消息和设备指令完成闭环。
- 方案标题：视觉增强的设备安装、质检与现场诊断端到端方案
- 业务场景：场景 1.4：视觉增强的设备安装、质检与现场诊断
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-4/artifacts/architecture.png`
- Visual: /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-4/artifacts/architecture.png

## 7. 实施路径
- Key message: 从 MVP 验证到规模化推广，分阶段降低集成和运营风险。
- 阶段1：场景与数据底座梳理: 锁定优先设备类型、现场资料类型、工单字段和闭环边界。
- 阶段2：设备接入与多模态解析试点: 打通现场资料上传、设备状态接入和结构化抽取链路。
- 阶段3：诊断分析与智能体闭环: 上线异常检测、RAG诊断助手、自动问答和工单联动。
- 阶段4：运营优化与规模化推广: 扩展到全球设备、备件预测和自动化处置。
- Visual: roadmap

## 8. 价值总结与下一步
- Key message: 把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。
- 现场资料结构化抽取准确率
- 故障诊断建议采纳率
- 平均修复时间MTTR下降幅度
- 质检复核一次通过率
- 备件缺货率和紧急调拨次数
- Visual: value_next_steps

