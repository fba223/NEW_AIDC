# aidc_workshop_ppt - Design Spec

## I. Project Information

| Item | Value |
| ---- | ----- |
| **Project Name** | aidc_workshop_ppt |
| **Canvas Format** | PPT 16:9 (1280x720) |
| **Page Count** | 12 pages |
| **Design Style** | General Consulting, EDENSOFT brand template |
| **Target Audience** | Workshop mixed audience: business, product, technical and management roles |
| **Use Case** | Workshop explanation and group co-creation for intelligent terminal closed-loop upgrade |
| **Created Date** | 2026-06-07 |

---

## II. Canvas Specification

| Property | Value |
| -------- | ----- |
| **Format** | PPT 16:9 |
| **Dimensions** | 1280x720 |
| **viewBox** | `0 0 1280 720` |
| **Margins** | left/right 40px, top 115px, bottom 60px |
| **Content Area** | x=40, y=130, width=1200, height=530 |

---

## III. Visual Theme

### Theme Style

- **Style**: General Consulting
- **Theme**: Mixed theme: dark blue cover and closing, light content pages
- **Tone**: Enterprise AI, Azure-aligned, technical consulting, workshop-friendly

### Color Scheme

| Role | HEX | Purpose |
| ---- | --- | ------- |
| **Background** | `#FFFFFF` | Content page background |
| **Secondary bg** | `#F5F7FA` | Header, footer, cards, section bands |
| **Primary** | `#0E2841` | EDENSOFT deep navy, cover and titles |
| **Secondary** | `#156082` | Brand blue, headers and process anchors |
| **Accent** | `#E97132` | EDENSOFT orange, key highlights |
| **Azure accent** | `#0078D4` | Azure product emphasis |
| **Tech cyan** | `#2BC4F3` | Flow and AI highlights |
| **Success** | `#10B981` | Validated outcomes and KPI improvement |
| **Warning** | `#EF4444` | Risks, pain points and constraints |
| **Body text** | `#1F2937` | Main content text |
| **Secondary text** | `#64748B` | Captions and annotations |
| **Border/divider** | `#D8E0EA` | Card borders and separators |

### Gradient Scheme

```xml
<linearGradient id="headerGradient" x1="0%" y1="0%" x2="100%" y2="0%">
  <stop offset="0%" stop-color="#0E2841"/>
  <stop offset="100%" stop-color="#156082"/>
</linearGradient>
<linearGradient id="accentGradient" x1="0%" y1="0%" x2="100%" y2="0%">
  <stop offset="0%" stop-color="#E97132"/>
  <stop offset="100%" stop-color="#F39C12"/>
</linearGradient>
```

---

## IV. Typography System

### Font Plan

**Recommended preset**: P1 Modern business / tech

| Role | Chinese | English | Fallback |
| ---- | ------- | ------- | -------- |
| **Title** | Microsoft YaHei | Arial | sans-serif |
| **Body** | Microsoft YaHei | Calibri | sans-serif |
| **Code** | - | Consolas | Monaco |
| **Emphasis** | SimHei | Arial Bold | sans-serif |

**Font stack**: `Microsoft YaHei, DengXian, Arial, Calibri, sans-serif`

### Font Size Hierarchy

**Baseline**: Body font size = 18px

| Purpose | Size | Weight |
| ------- | ---- | ------ |
| Cover title | 50-58px | Bold |
| Chapter title | 42-48px | Bold |
| Content title | 30-34px | Bold |
| Subtitle | 22-26px | SemiBold |
| **Body content** | **18px** | Regular |
| Annotation | 13-15px | Regular |
| Page number/date | 12px | Regular |

---

## V. Layout Principles

### Page Structure

- **Header area**: 100px, light gray title band on content pages, deep brand strip at left
- **Content area**: 530px, flexible consulting layouts: cards, flows, architecture layers, matrices
- **Footer area**: 40px, section label at left, source/context at right

### Common Layout Modes

| Mode | Suitable Scenarios |
| ---- | ----------------- |
| **Cover / closing** | Slides 01 and 12 |
| **Agenda list** | Slide 02 |
| **Problem cards** | Slides 03 and 04 |
| **Horizontal closed-loop flow** | Slides 05 and 06 |
| **Layered architecture** | Slide 07 |
| **Capability matrix** | Slide 08 |
| **Workshop exercise canvas** | Slide 09 |
| **Roadmap timeline** | Slide 10 |
| **KPI dashboard** | Slide 11 |

### Spacing Specification

| Element | Current Project |
| ------- | --------------- |
| Card gap | 22-28px |
| Content block gap | 28-36px |
| Card padding | 22-28px |
| Card border radius | 8px |
| Icon-text gap | 10-14px |
| Single-row card height | 170-210px |
| Double-row card height | 235-250px each |
| Three-column card width | 370-380px each |

---

## VI. Icon Usage Specification

### Source

- **Built-in icon library**: `chunk`
- **Usage method**: `<use data-icon="chunk/name" .../>`
- **Rule**: one deck uses one icon library only.

### Recommended Icon List

| Purpose | Icon Path | Page |
| ------- | --------- | ---- |
| Voice | `chunk/microphone` | 03, 05, 06 |
| Secure access | `chunk/shield-check` | 04, 07 |
| Data foundation | `chunk/database` | 05, 07, 08 |
| Analytics | `chunk/chart-line` | 07, 11 |
| Bot / agent | `chunk/robot` | 05, 08 |
| Execution | `chunk/bolt` | 05, 06 |
| Collaboration | `chunk/users` | 09 |
| Goal | `chunk/target` | 02, 12 |
| Time / roadmap | `chunk/clock` | 10 |
| Global operations | `chunk/globe` | 08 |
| Closed loop | `chunk/arrows-rotate-clockwise` | 05, 06 |
| Success | `chunk/circle-checkmark` | 11, 12 |
| Risk | `chunk/triangle-exclamation` | 04 |
| Layers | `chunk/layers` | 07 |

---

## VII. Chart Reference List

| Chart Type | Reference Template | Used In |
| ---------- | ------------------ | ------- |
| KPI cards | Consultant KPI pattern | Slide 11 |
| Roadmap timeline | Custom horizontal timeline | Slide 10 |
| Architecture layer diagram | Custom layered diagram | Slide 07 |
| Capability matrix | Custom matrix | Slide 08 |

---

## VIII. Image Resource List

No AI-generated or user-provided bitmap images required. The deck uses SVG-native diagrams, icon placeholders, template geometry and brand gradients.

---

## IX. Content Outline

### Part 1: Workshop Setup

#### Slide 01: 智能终端从听得懂到能执行
- **Purpose**: Open with the core thesis.
- **Key message**: Workshop focuses on the full closed loop, not a single voice feature.
- **Visual**: EDENSOFT cover, dark brand background, four keywords.

#### Slide 02: 今天要对齐三件事，而不是只看产品清单
- **Purpose**: Establish agenda and expected outputs.
- **Key message**: Align scenario, closed-loop architecture and implementation path.
- **Workshop interaction**: Ask participants to choose one terminal scenario to keep in mind.

### Part 2: Scenario Problem

#### Slide 03: “听得懂”只解决入口，真正价值来自后续动作
- **Purpose**: Explain why voice recognition alone is insufficient.
- **Key message**: A usable terminal must connect intent, state, knowledge and action.
- **Visual**: Four-card chain from voice to intent, state, answer, action.

#### Slide 04: 当前断点集中在交互、数据、执行和运维四处
- **Purpose**: Convert pain points into design requirements.
- **Key message**: Fragmentation creates slow response, inconsistent service and hard-to-scale operations.
- **Visual**: 2x2 issue matrix.

### Part 3: Target Solution

#### Slide 05: 目标闭环是“语音、数据、AI、执行”的连续链路
- **Purpose**: Present the solution model.
- **Key message**: Every input must either be answered, executed or escalated.
- **Visual**: Closed-loop flow with four pillars.

#### Slide 06: 端到端流程把用户表达推进到控制、工单和运营沉淀
- **Purpose**: Show how the loop works operationally.
- **Key message**: The system turns conversation into governed actions and measurable feedback.
- **Visual**: Six-step swimlane.

#### Slide 07: 架构分五层承接从终端到业务闭环的职责
- **Purpose**: Explain architecture to technical and management roles.
- **Key message**: Separate access, data, AI and execution concerns while keeping the flow traceable.
- **Visual**: Five-layer architecture.

#### Slide 08: 产品组合按能力层映射，避免堆产品名
- **Purpose**: Map Azure and partner products to capability layers.
- **Key message**: Products are selected to fill specific closed-loop responsibilities.
- **Visual**: Capability-product matrix.

### Part 4: Workshop Co-creation

#### Slide 09: 分组练习：用一个终端场景补齐闭环
- **Purpose**: Turn explanation into participation.
- **Key message**: A good scenario answer includes trigger, context, decision, action and feedback.
- **Visual**: Exercise canvas with five fields.

#### Slide 10: 实施路径建议从体验 MVP 开始，再补数据与闭环
- **Purpose**: Provide staged implementation plan.
- **Key message**: Avoid big-bang platform build; validate experience first, then scale.
- **Visual**: Five-stage roadmap.

### Part 5: Value and Close

#### Slide 11: 成功指标要覆盖体验、响应、执行和运营四类结果
- **Purpose**: Align measurable outcomes.
- **Key message**: Track the loop, not just model accuracy.
- **Visual**: KPI cards.

#### Slide 12: 下一步共创：选场景、定边界、做闭环验证
- **Purpose**: Close and guide next action.
- **Key message**: The next useful step is a scoped closed-loop pilot.
- **Visual**: EDENSOFT closing with three next-step questions.
