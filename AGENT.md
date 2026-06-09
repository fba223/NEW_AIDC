# AI Workflow Workshop Multi-Agent 业务语义文档

## 1. 项目背景

这是一个面向线下 workshop 的多 agent 系统。

参与者会基于预先设计好的卡片，在现场围绕自己的业务问题搭建一个 AI workflow。系统接收两类用户输入：

- 一张用户搭建出来的工作流照片
- 一段用户用自然语言描述的业务场景、业务痛点、背景信息

系统需要把照片里的卡片识别成结构化数据，再结合业务描述生成解决方案、架构图、PPT、可演示原型，并最终在 Microsoft Azure 上部署真实服务。

## 2. 核心业务对象

### 2.1 Workshop Card

卡片是 workshop 的核心建模单元。

已知前置条件：

- 卡片数据已经提前处理好，主数据文件是 `/Users/zhangpeng/Projects/NEW_AIDC/artifacts/card_ocr_json/all.json`
- 卡片已经分成 5 个分区：`1业务场景区`、`2输入感知区`、`3理解分析区`、`4生成交互区`、`5执行闭环区`
- 用户搭 workflow 时会从这些卡片中选择若干张
- 卡片识别结果必须回到预处理卡牌数据中的标准记录

当前 `all.json` 是数组结构，共 74 张卡。标准字段为：

- `分类`: 卡片分类，例如 `Content creation`
- `标题`: 卡片标题，例如 `个性化营销`
- `描述`: 卡片简述
- `详细说明`: 业务用法和示例说明
- `产品`: 关联的 Microsoft / Azure 产品
- `使用区`: 所属分区，例如 `1业务场景区`

当前 `分类` 有 12 类：

- `Content creation`
- `数据和预测分析`
- `智能体`
- `时序数据与AI数据底座`
- `语音识别`
- `视觉感知`
- `设备接入与数据治理`
- `Kafka与实时消息流`
- `文本处理`
- `交流`
- `导航与控制`
- `产品开发模块`

系统内部可派生标准化字段，但不能丢失原始字段：

- `card_id`: 如原始数据无 ID，可用稳定规则生成
- `name`: 映射自 `标题`
- `zone`: 映射自 `使用区`
- `type`: 映射自 `分类`
- `description`: 映射自 `描述`
- `detail`: 映射自 `详细说明`
- `related_products`: 映射自 `产品`
- `raw_card`: 保留完整原始卡片记录

### 2.2 User Workflow Photo

用户上传的线下照片。

业务含义：

- 表示用户在 workshop 现场搭建出的 AI workflow 草图
- 照片中出现的卡片顺序、空间位置、连接关系可能暗示工作流逻辑
- 第一阶段必须尽量从照片中恢复“用户实际用了哪些卡片”

当前示例图片目录：

- `/Users/zhangpeng/Projects/NEW_AIDC/artifacts/scenario_images/`
- 示例文件包括 `scenario-1-1.jpg` 到 `scenario-1-4.jpg`，以及 `scenario-2-1.jpg` 到 `scenario-2-11.jpg`

### 2.3 Business Scenario

用户自然语言输入的业务场景。

业务含义：

- 当前业务痛点
- 所属行业、部门、角色、流程背景
- 期望被 AI workflow 改善的业务问题
- 用户搭建该 workflow 的意图

后续所有方案设计、架构图、PPT、部署都必须服务于这个业务场景。

### 2.4 AI Workflow

用户卡片组合出来的目标工作流。

业务含义：

- 不是单纯的技术链路
- 是一个能解决具体业务痛点的 AI 业务流程
- 需要说明“没有它时业务如何运行”和“有它后带来什么价值”

## 3. 六个 Agent 阶段

主链路以 `/Users/zhangpeng/Projects/NEW_AIDC/agents/` 目录命名为准：

- `01card_recognition`
- `02solution_design`
- `03.1architecture_diagram`
- `03.2ppt_generation`
- `04prototype_generation`
- `05deploy`

### Stage 01: 卡片识别 Agent

别名：

- 卡片识别阶段
- Card Recognition Agent
- Agent 1

职责：

- 读取用户上传的工作流照片
- 基于预处理好的卡牌数据进行匹配
- 识别照片中实际使用了哪些卡片
- 尽可能恢复卡片的位置、顺序、分区、置信度
- 输出结构化 JSON，供下游使用

输入：

- `workflow_photo`: 用户上传的照片
- `card_catalog`: `/Users/zhangpeng/Projects/NEW_AIDC/artifacts/card_ocr_json/all.json`
- 可选：用户业务描述，用于辅助消歧

输出：

```json
[
  {
    "分类": "string",
    "标题": "string",
    "描述": "string",
    "详细说明": "string",
    "产品": "string",
    "使用区": "string"
  }
]
```

关键判断标准：

- 识别结果必须能映射回标准卡牌数据
- 主输出 `artifacts/cards.json` 必须是数组，每个元素必须是 `all.json` 中的原始卡片对象
- 不确定或无法可靠匹配的卡片不进入主输出
- 不要凭空创造卡片
- workflow 关系默认按 5 个 `使用区` 从 `1业务场景区` 到 `5执行闭环区` 推导

当前 manifest / skill 位置：

- `/Users/zhangpeng/Projects/NEW_AIDC/agents/01card_recognition/01card_recognition.md`
- `/Users/zhangpeng/Projects/NEW_AIDC/agents/01card_recognition/card-recognition/SKILL.md`

当前 skill 约束：

- 使用 Codex 原生视觉能力识别图片
- 不使用外部 OCR、Azure AI Vision 或本地 CV 工具，除非 skill 明确要求
- 匹配依据以 `all.json[*].标题` 为第一优先级
- 只能输出匹配到 `all.json` 的卡片
- 当前 agent 写出目标为 `artifacts/cards.json`

### Stage 02: 解决方案设计 Agent

别名：

- 方案设计阶段
- Solution Design Agent
- Agent 2

职责：

- 读取用户业务场景
- 读取 Stage 01 输出的匹配卡片
- 设计完整 AI workflow 解决方案
- 突出业务价值，而不只是技术功能
- 说明当前没有该 workflow 时的业务状态
- 说明引入该 workflow 后能解决什么痛点、带来什么价值
- 映射到可能使用的产品、服务、能力

输入：

- `business_scenario`: 用户自然语言业务描述
- `matched_cards`: Stage 01 输出
- `card_catalog_metadata`: 卡片原始业务语义

输出建议：

```json
{
  "solution_title": "string",
  "business_context": "string",
  "current_state_without_workflow": "string",
  "target_state_with_workflow": "string",
  "pain_points": [],
  "workflow_design": {
    "steps": [],
    "agents_or_components": [],
    "data_flow": [],
    "human_in_the_loop": []
  },
  "business_value": [],
  "products_and_services": [],
  "risks_and_assumptions": [],
  "implementation_notes": []
}
```

关键判断标准：

- 方案必须绑定用户的真实业务场景
- 必须解释“为什么这些卡片组合起来有意义”
- 必须讲清楚业务改善，而不只是罗列 AI 能力

当前 manifest / skill 位置：

- `/Users/zhangpeng/Projects/NEW_AIDC/agents/02solution_design/02solution_design.md`
- `/Users/zhangpeng/Projects/NEW_AIDC/agents/02solution_design/solution-design/SKILL.md`

当前 agent 读取：

- `artifacts/cards.json`
- `artifacts/workflow_context.md`
- `artifacts/step_context/solution_design.md`

当前 agent 写出：

- `artifacts/solution.json`

### Stage 03.1: 架构图生成 Agent

别名：

- 架构图阶段
- Architecture Diagram Agent
- Agent 3

职责：

- 根据 Stage 02 的解决方案，生成服务架构图
- 使用生图模型或图像生成能力绘制完整服务架构
- 表达用户、业务系统、AI 服务、数据、集成、部署资源之间的关系
- 产出可插入 PPT 的架构图图片

输入：

- `solution_design`: Stage 02 输出
- 可选：企业架构规范、品牌样式、图标规范

输出：

```json
{
  "architecture_image_path": "string",
  "architecture_prompt": "string",
  "diagram_elements": [],
  "diagram_notes": []
}
```

关键判断标准：

- 架构图必须服务于方案表达
- 不只是好看，还要能说明服务如何协作
- 需要适合放入 PPT

当前 manifest / skill 位置：

- `/Users/zhangpeng/Projects/NEW_AIDC/agents/03.1architecture_diagram/03.1architecture_diagram.md`
- `/Users/zhangpeng/Projects/NEW_AIDC/agents/03.1architecture_diagram/architecture-diagram/SKILL.md`

当前 agent 写出：

- `artifacts/architecture_spec.md`
- `artifacts/architecture.png`

当前 skill 约束：

- 使用 image2 生成图
- 如果 image2 未配置，生成可用 PNG fallback，并在 `architecture_spec.md` 记录 fallback
- 不在输出中写入密钥或凭据

### Stage 03.2: PPT 生成 Agent

别名：

- PPT 阶段
- Presentation Agent
- Agent 4

职责：

- 根据 Stage 02 的解决方案和 Stage 03.1 的架构图生成 PPT
- 使用 `ppt-generation` skill 产出 PPT 文件
- 把架构图插入合适页
- 用面向业务汇报的方式组织内容

输入：

- `solution_design`: Stage 02 输出
- `architecture_image_path`: Stage 03.1 输出
- 可选：品牌模板、客户名称、演讲对象、页数要求

输出：

```json
{
  "ppt_path": "string",
  "slide_outline": [],
  "generation_notes": []
}
```

推荐 PPT 结构：

- 封面：方案名称、业务场景
- 当前挑战：没有 workflow 时的业务现状
- 目标方案：AI workflow 总览
- 核心流程：卡片映射出的流程步骤
- 架构图：插入 Stage 03.1 图片
- 业务价值：效率、质量、成本、体验、风险控制
- 落地路径：部署和后续迭代

关键判断标准：

- PPT 面向业务方能听懂
- 架构图必须插入并解释
- 不是技术堆料，而是方案故事

当前 manifest / skill 位置：

- `/Users/zhangpeng/Projects/NEW_AIDC/agents/03.2ppt_generation/03.2ppt_generation.md`
- `/Users/zhangpeng/Projects/NEW_AIDC/agents/03.2ppt_generation/ppt-generation/SKILL.md`

当前 agent 写出：

- `artifacts/deck_outline.md`
- `artifacts/deck.pptx`

当前 skill 默认 8 页结构：

- Cover
- Input cards / demand summary
- Business pain points and goals
- Solution overview
- Product and capability mapping
- Architecture diagram
- Implementation path
- Summary and next steps

### Stage 04: Prototype Generation Agent

别名：

- 原型生成阶段
- Prototype Generation Agent
- Agent 5

职责：

- 根据 Stage 02 的解决方案和 Stage 03.2 的 PPT 叙事，生成可演示的单页 HTML 原型
- 输出 `prototype/index.html`
- 把方案中的核心用户旅程、输入输出、AI workflow 状态展示出来
- 不在前端嵌入 provider key
- 所有 AI 调用必须经由后端 API 或部署后的受控服务

输入：

- `solution_design`: Stage 02 输出
- `deck_outline`: Stage 03.2 输出
- 可选：架构图、品牌样式、目标演示对象

输出：

```json
{
  "prototype_path": "prototype/index.html",
  "prototype_scope": "string",
  "ui_flows": [],
  "backend_api_requirements": [],
  "security_notes": []
}
```

当前 manifest / skill 位置：

- `/Users/zhangpeng/Projects/NEW_AIDC/agents/04prototype_generation/04prototype_generation.md`
- `/Users/zhangpeng/Projects/NEW_AIDC/agents/04prototype_generation/prototype-generation/SKILL.md`

当前 skill 约束：

- 目标是生成 `prototype/index.html`
- 不允许在前端嵌入 provider key
- AI 调用必须经由后端 API

### Stage 05: Azure 部署 Agent

别名：

- 部署阶段
- Azure Deployment Agent
- Agent 6

职责：

- 根据 Stage 02 解决方案和 Stage 04 原型，在 Microsoft Azure 上部署真实服务
- 使用 Azure MCP 或相关自动化工具拉起资源
- 将方案中的 AI 服务、数据服务、集成服务部署或配置出来
- 输出部署结果、资源清单、访问方式、注意事项

输入：

- `solution_design`: Stage 02 输出
- `prototype_path`: Stage 04 输出，如存在
- `products_and_services`: 方案中选定的 Azure 产品
- 可选：Azure 订阅、资源组、区域、命名规则、权限边界

输出：

```json
{
  "deployment_status": "string",
  "azure_resources": [],
  "endpoints": [],
  "credentials_handling_notes": [],
  "deployment_logs_summary": [],
  "manual_actions_required": []
}
```

关键判断标准：

- 真实部署优先遵守 Azure 权限、安全和成本边界
- 不在文档或代码中写入明文密钥
- 部署动作前应明确订阅、区域、资源组、成本影响

当前 manifest / skill 位置：

- `/Users/zhangpeng/Projects/NEW_AIDC/agents/05deploy/05deploy.md`
- `/Users/zhangpeng/Projects/NEW_AIDC/agents/05deploy/deploy/SKILL.md`

当前状态：

- 已确认目标语义为 Azure MCP 真实部署
- 不再按本地静态预览占位理解
- 真实部署前必须确认 Azure 订阅、资源组、区域、权限和成本边界

## 4. 端到端数据流

```mermaid
flowchart LR
  A[用户上传工作流照片] --> B[Stage 01 卡片识别 Agent]
  C[用户输入业务场景] --> D[Stage 02 解决方案设计 Agent]
  E[预处理卡牌数据] --> B
  B --> D
  D --> F[Stage 03.1 架构图生成 Agent]
  F --> G[Stage 03.2 PPT 生成 Agent]
  D --> G
  G --> H[Stage 04 Prototype Generation Agent]
  D --> H
  H --> I[Stage 05 Azure 部署 Agent]
  D --> I
```

## 5. 后续对话引用规则

之后用户提到以下说法时，按本节语义理解：

- “第一步”、“识别卡片”、“卡片识别” = Stage 01
- “第二步”、“方案设计”、“解决方案” = Stage 02
- “架构图”、“生图”、“画图” = Stage 03.1
- “PPT”、“deck”、“汇报材料”、“ppt gen skill” = Stage 03.2
- “原型”、“prototype”、“HTML demo” = Stage 04
- “部署”、“Azure MCP”、“上云”、“拉服务” = Stage 05
- “输入物” = 用户照片、业务场景、卡牌数据、上游 agent 输出
- “输出 JSON” = agent 间传递的结构化契约
- “业务价值” = 没有 workflow 的现状、引入 workflow 后解决的痛点、量化或定性的收益
- “流程关系” = 默认按 5 个使用区从 `1业务场景区` 到 `5执行闭环区` 推导，不强依赖照片里的连线或箭头

## 6. 当前待确认问题

- Stage 03.1 架构图是否必须使用特定图标体系或品牌规范
- Stage 05 允许部署的 Azure 服务范围、订阅、区域、成本上限和权限边界是什么
- Azure MCP 的具体可用工具、认证方式和部署权限是什么
