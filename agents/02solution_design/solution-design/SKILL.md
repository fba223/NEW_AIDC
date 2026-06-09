---
name: solution-design
description: Convert recognized AIDC solution cards into a concrete end-to-end solution JSON for the 02 solution design step.
---

# Solution Design Skill

Use this skill when the task is `02solution_design` or when recognized cards plus user discussion context need to become `artifacts/solution.json`.

## Inputs

Required:

1. `artifacts/cards.json`: recognized cards from stage 01.
2. Current conversation context: the user's natural-language industry, scenario, goals, pain points, existing systems, constraints, and workshop intent.

Optional:

- `artifacts/workflow_context.md`
- `artifacts/step_context/solution_design.md`

Use optional files only if they already exist. Do not require the user to write natural-language context into a file.

`cards.json` is an array. Each card usually has these Chinese keys:

- `使用区`
- `分类`
- `标题`
- `描述`
- `详细说明`
- `产品`

If conversation context is thin, still produce a reasonable default solution from the cards and record gaps in `open_questions`. Only stop for clarification when industry/scenario intent is completely absent or a valid solution would be misleading.

## Output Contract

Write one valid, non-empty JSON object to `artifacts/solution.json`. Do not wrap it in Markdown.

The JSON object must include these top-level fields:

```json
{
  "title": "string",
  "summary": "string",
  "context": {},
  "solution": {},
  "recognized_cards": [],
  "products": [],
  "architecture": {},
  "ppt_brief": {},
  "architecture_diagram_brief": {},
  "risks": [],
  "assumptions": [],
  "open_questions": []
}
```

Use Chinese for user-facing values unless the input context clearly asks for another language. Keep object keys in English. Preserve product and proprietary names in their original language.

## Required Semantics

`recognized_cards` must preserve every input card. For each card, include:

- `title`: exact `标题`
- `zone`: exact `使用区`
- `category`: exact `分类`
- `products`: product names split from `产品`
- `solution_role`: how this card contributes to the solution

`context` must summarize the dynamic user input:

- `industry`
- `scenario`
- `workshop_goal`
- `pain_points`
- `desired_outcomes`
- `existing_systems`
- `constraints`

Use `null`, empty arrays, or assumptions when details were not provided.

`solution` must include:

- `one_sentence_solution`
- `business_problem`
- `target_users`
- `business_goals`
- `end_to_end_process`
- `key_capabilities`
- `implementation_plan`
- `success_metrics`

`solution.end_to_end_process` must organize the solution by the five card zones when present:

- `business_scenarios`: cards from `1业务场景区`
- `input_sensing`: cards from `2输入感知区`
- `understanding_analysis`: cards from `3理解分析区`
- `generation_interaction`: cards from `4生成交互区`
- `execution_closed_loop`: cards from `5执行闭环区`

Each process section should include `purpose`, `capabilities`, `card_titles`, and `outputs`.

`products` must list every product mentioned in the cards. For each product, include:

- `name`
- `role`
- `mapped_card_titles`
- `layer`: one of `device_connectivity`, `streaming`, `data_platform`, `ai_analytics`, `copilot_interaction`, `business_application`, `security_operations`, or `other`

Preserve original product names. If a product appears to have an obvious OCR typo, add a `normalized_name` and explain the correction in `assumptions`; do not silently rename it.

`architecture` must include:

- `overview`
- `layers`
- `data_flows`
- `integrations`
- `security_and_governance`
- `success_metrics`

`solution.implementation_plan` must contain 3 to 5 phases. Each phase needs `name`, `objective`, `key_tasks`, `deliverables`, and `dependencies`.

`ppt_brief` supports the next PPT-generation flow for workshop group sharing. Default to 6 slides unless context asks otherwise:

1. 背景与目标
2. 当前痛点
3. 方案总览
4. 关键架构与业务流程
5. 实施路径
6. 价值总结

For each slide, include `slide_no`, `title`, `key_message`, `content_points`, `visual_suggestion`, and `speaker_notes`.

`architecture_diagram_brief` supports the next architecture-diagram agent. It must include enough structured information to draw one end-to-end Microsoft/Azure-style product architecture diagram, but do not write image-generation prompts or visual style instructions. Include:

- `diagram_type`: `end_to_end_product_architecture`
- `products`: every product from the cards
- `layers`: architecture layers and products in each layer
- `nodes`: systems, products, users, devices, data stores, AI services, and business apps
- `edges`: source, target, data type, protocol or integration mode, and purpose
- `external_systems`
- `security_and_governance_boundaries`
- `legend`
- `must_include_card_titles`
- `split_recommendation`: use `single_diagram` by default; explain only if a future agent may split details

`risks` must include concrete mitigations. Prefer risks tied to data quality, global device connectivity, real-time stream reliability, AI accuracy, operational handoff, integration complexity, and security.

## Design Rules

- Build from the recognized cards. Do not add unrelated products or capabilities.
- Prefer a practical architecture over sales language.
- Connect business outcomes to technical capabilities and products.
- Make `solution.json` directly consumable by PPT and architecture-diagram agents.
- Do not mention card-recognition benchmark internals unless context asks for it.
- Do not decide image-generation style, prompt wording, or rendering details for the architecture diagram. Leave that to the next agent.
- Do not expose secrets, API keys, or environment variable values.
- When a choice is uncertain but not blocking, choose a reasonable default and record it in `assumptions`.

## Blocking Clarification

If a decision is truly blocking, do not write `solution.json`. Respond in Markdown with:

```text
NEED_USER_INPUT
```

Then ask the smallest possible set of questions.

## Final Validation

Before finishing:

1. Parse `artifacts/solution.json` as JSON.
2. Confirm it is a non-empty object.
3. Confirm every card title from `artifacts/cards.json` appears in `recognized_cards`.
4. Confirm every product from the cards appears in `products` or is covered by a documented normalization.
5. Confirm `architecture_diagram_brief.products` covers every product from the cards.
6. Confirm `ppt_brief` contains 6 slides unless context explicitly requested a different count.
7. Confirm `risks` and `assumptions` are not empty.
