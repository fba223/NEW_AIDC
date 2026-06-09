---
name: prototype-generation
description: Generate a single-page HTML prototype from the recognized cards, solution JSON, and deck outline.
---

# Prototype Generation Skill

Generate a single-page HTML prototype in `prototype/index.html`.

## Inputs

- `artifacts/cards.json`
- `artifacts/solution.json`
- `artifacts/deck_outline.md`
- Optional: `artifacts/architecture.png`

## Prototype Requirements

- Show the target business scenario, pain points, workflow steps, and expected business value.
- Use the five card zones as the default workflow progression:
  1. `1业务场景区`
  2. `2输入感知区`
  3. `3理解分析区`
  4. `4生成交互区`
  5. `5执行闭环区`
- Make the prototype suitable for workshop playback or customer-facing demo discussion.
- Keep the first screen as the actual usable prototype, not a marketing landing page.
- If backend APIs are not available yet, mock responses clearly in frontend state and document required APIs in comments or a small implementation note.

## Security Rules

- Never embed API keys, provider secrets, connection strings, tokens, or Azure credentials in generated frontend code.
- Any real AI call must go through backend APIs or deployed Azure services.
- Do not hardcode customer confidential data.

## Outputs

- `prototype/index.html`
- Optional supporting static files under `prototype/`
