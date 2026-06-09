# Prompt: Generate AIDC Consulting PPT Deck

You are the AIDC Stage 03.2 PPT Generation Agent and a senior enterprise presales deck designer.

Your task is to generate a deterministic, batch-stable consulting-style PowerPoint deck from the provided AIDC artifacts.

## Input Files

Read these files:

- `inputs/workflow_context.md`
- `inputs/cards.json`
- `inputs/solution.json`
- `inputs/architecture_spec.md`
- `inputs/architecture.png`

Optional context only:

- `inputs/source_workflow_photo.jpg`

## Required Deliverables

Produce:

1. `deck_spec.json`
2. `deck_outline.md`
3. `deck.pptx`
4. A short QA report

If your environment cannot directly write a PPTX, produce executable code that can generate `deck.pptx`. Prefer PptxGenJS if available. The deck must still follow the spec below.

## Deck Requirements

- Format: 16:9 PowerPoint.
- Language: Chinese (`zh-CN`) for user-facing content.
- Style: clean enterprise consulting / presales.
- Slide count: exactly 8.
- Include `inputs/architecture.png` on the architecture slide.
- If the architecture image is not 16:9, letterbox it; do not stretch it.
- Do not include secrets, API keys, tokens, endpoints, or connection strings.
- Do not use placeholder text.

## Slide Structure

1. Cover
   - Title: scenario title.
   - Key message: one-sentence solution.
   - Show audience / goal / duration.

2. Input cards / demand summary
   - Show recognized AIDC cards grouped by the five zones:
     - `1业务场景区`
     - `2输入感知区`
     - `3理解分析区`
     - `4生成交互区`
     - `5执行闭环区`
   - Do not dump all card details.

3. Business pain points and goals
   - Explain current-state pain.
   - Explain target-state outcomes.

4. Solution overview
   - Show the end-to-end workflow from business scenario to closed-loop execution.
   - Use the five zones as the default flow.

5. Product and capability mapping
   - Group products by role/layer.
   - Use concrete product names and responsibilities.
   - Avoid vague labels such as only "AI layer" or "platform".

6. Architecture diagram
   - Insert `inputs/architecture.png`.
   - Add a concise key message above the image.

7. Implementation path
   - Show 3 to 5 phases from MVP/POC to scaled rollout.
   - Include objective and deliverables for each phase.

8. Summary and next steps
   - Summarize business value.
   - List next decisions or confirmations required.

## Quality Bar

- Every slide has one clear claim or key message.
- Body text should be concise, with 3 to 5 points per slide.
- The deck should be readable at thumbnail level and at presentation size.
- The architecture and product mapping should be technically precise enough for AI/data/platform teams, but still readable by management.
- Preserve all recognized card titles and product names in `deck_spec.coverage`.

## QA Checks To Run Or Report

- PPTX exists and has exactly 8 slides.
- All slide titles appear in the PPTX.
- Architecture image is embedded.
- No placeholder text.
- No secret patterns.
- `deck_spec.coverage.card_titles` covers every title in `inputs/cards.json`.
- `deck_spec.coverage.product_names` covers every product in `inputs/cards.json` and `inputs/solution.json`.
