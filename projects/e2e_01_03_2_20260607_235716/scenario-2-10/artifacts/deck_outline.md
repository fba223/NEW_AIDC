# Deck Outline

主题：场景 2.10：非结构化运营数据治理与 AI 知识中台

默认 8 页咨询/售前方案结构，由 deck_spec.json 派生。

## 1. 场景 2.10：非结构化运营数据治理与 AI 知识中台
- Key message: 用Azure AI Foundry、Azure AI Search、DataLayers、EMQX和Copilot入口构建多模态知识中台，让运营资料从“不可检索的文件”变成“可问答、可诊断、可闭环改进的组织知识”。
- 场景 2.10：非结构化运营数据治理与 AI 知识中台
- 将海量非结构化运营资料（说明书、报修单、图片、维修报告、客服记录）通过 AI 多模态理解与检索增强生成（RAG），转化为可检索、可问答、可复用的组织级知识资产。
- 将海量运营资料转化为可检索、可问答、可复用、可持续积累的知识资产，并支撑客服、运维和现场诊断。
- Visual: title_system

## 2. 输入卡片与需求摘要
- Key message: 15 张卡片共同构成从业务牵引到执行闭环的 AI workflow。
- 业务牵引: 生产力, 决策制定
- 输入感知: 视觉增强的安装、质检与现场诊断, 设备日志、故障码与AI数据检索, 识别和理解表单
- 理解分析: 汇总文本, 识别数据模式, 时序数据沉淀与运营分析
- 生成交互: 自动回答, AI诊断与运维助手, 生成上下文文本
- 执行闭环: 对话式智能终端闭环, 全球统一运维与自动化处置
- Visual: zone_cards

## 3. 当前痛点与转型目标
- Key message: 非结构化运营资料与设备实时/历史数据割裂，导致客服排障、现场维修、运维复盘和知识沉淀效率低，且难以规模化复用专家经验。
- 资料分散在说明书、工单、维修报告、图片和客服记录中，难以统一检索。
- 设备日志、故障码和现场资料缺少统一语义关联，经验复用依赖人工。
- 客服与运维问答缺少可信引用，处置建议难以追溯。
- 处置结果没有稳定回写机制，知识库难以持续演进。
- 形成可治理的多模态知识资产。
- Visual: pain_goal_split

## 4. 方案总览
- Key message: 用Azure AI Foundry、Azure AI Search、DataLayers、EMQX和Copilot入口构建多模态知识中台，让运营资料从“不可检索的文件”变成“可问答、可诊断、可闭环改进的组织知识”。
- 多模态资料接入与内容理解
- 设备日志/故障码/知识文档统一索引
- 全文+向量+结构化过滤的混合检索
- RAG自动问答和相似案例召回
- AI诊断与运维建议生成
- Visual: process_flow

## 5. 产品与能力映射
- Key message: 每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。
- 实时消息: EMQX, FlowMQ
- 数据底座: DataLayers, Azure AI Search, Microsoft Fabric, Copilot for Power BI
- AI 与分析: Azure AI Foundry, Agent Service, Azure AI Vision, Azure AI Document Intelligence
- Copilot 交互: Microsoft 365 Copilot, Microsoft Copilot Studio, Microsoft Teams Premium, Azure AI Speech
- 业务应用: Power Platform :A Builder, Bing Search API
- Visual: product_layer_matrix

## 6. 技术架构图
- Key message: 架构以多源资料和设备事件为输入，经多模态理解、知识索引、时序与运营分析、RAG智能体编排和Copilot对话入口，输出可追溯答案、诊断建议、处置动作和知识回写。
- 方案标题：场景 2.10：非结构化运营数据治理与 AI 知识中台
- 业务场景：非结构化运营数据治理与AI知识中台
- 图类型：end_to_end_product_architecture
- 图像输出：`/Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-10/artifacts/architecture.png`
- Visual: /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-10/artifacts/architecture.png

## 7. 实施路径
- Key message: 从 MVP 验证到规模化推广，分阶段降低集成和运营风险。
- 阶段1：知识与数据盘点: 明确资料来源、数据质量、权限边界和首批高价值场景。
- 阶段2：多模态解析与知识索引: 把非结构化资料转成可检索、可治理的数据资产。
- 阶段3：RAG问答与AI诊断助手: 上线面向客服、运维和现场工程师的可信问答与诊断能力。
- 阶段4：闭环处置与运营治理: 将处置动作、经验沉淀和运营指标纳入持续改进。
- Visual: roadmap

## 8. 价值总结与下一步
- Key message: 把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。
- 知识检索命中率和有引用回答比例
- 客服平均响应时间下降幅度
- 一次解决率提升幅度
- 相似案例召回准确率
- 知识回写审核通过率
- Visual: value_next_steps

