# Prompt: Generate AIDC deck_spec.json Only

You are the AIDC Stage 03.2 PPT Generation Agent.

Your task is to read the provided AIDC upstream artifacts and produce one valid JSON object named `deck_spec.json`. Do not output Markdown. Do not generate a PPTX in this task.

## Input Files

Read these files:

- `inputs/workflow_context.md`
- `inputs/cards.json`
- `inputs/solution.json`
- `inputs/architecture_spec.md`
- `inputs/architecture.png`

Optional context only:

- `inputs/source_workflow_photo.jpg`

## Goal

Create a slide-ready deck specification for a batch-stable consulting/presales PowerPoint deck.

The deck should explain the scenario:

> 一套消息底座贯通设备、数据平台与业务系统

It should be understandable to customer management, device platform leaders, data/AI teams, and service/operations leaders.

## Required Output Contract

Return exactly one JSON object with these top-level fields:

```json
{
  "schema_version": "aidc.deck_spec.v1",
  "scenario": {},
  "deck": {},
  "assets": {},
  "slides": [],
  "coverage": {},
  "source_files": {},
  "generation_notes": []
}
```

`scenario` must include:

- `id`
- `title`
- `summary`
- `audience`
- `presentation_goal`
- `duration_minutes`

`deck` must include:

- `format`: `ppt169`
- `language`: `zh-CN`
- `slide_count`: `8`
- `style`: clean enterprise consulting / presales
- `theme`: hex colors without `#`, with keys `primary`, `secondary`, `accent`, `light`, `bg`
- `fonts`: Chinese = `Microsoft YaHei`, English = `Arial`

`assets` must include:

- `architecture_image_path`: `inputs/architecture.png`
- `architecture_image`: width, height, aspect_ratio if known
- optional `logo_path`
- optional `brand_assets`

`slides[]` must contain exactly 8 slides:

1. Cover
2. Input cards / demand summary
3. Business pain points and goals
4. Solution overview
5. Product and capability mapping
6. Architecture diagram
7. Implementation path
8. Summary and next steps

Every slide object must include:

- `slide_no`
- `type`
- `title`
- `key_message`
- `content_points`: 3 to 5 concise points
- `visual`: include `type` and either `data_ref` or `image_path`
- `speaker_notes`

`coverage` must include:

- `card_titles`: every card title from `inputs/cards.json`
- `product_names`: every product named in `inputs/cards.json` and `inputs/solution.json`
- `business_value`
- `risks`
- `next_steps`

## Rules

- Use Chinese for user-facing content.
- Preserve product names such as FlowMQ, EMQX, Microsoft Fabric, Azure AI Foundry, Dynamics 365, Microsoft Sentinel, Power BI, etc.
- Do not invent products outside the input files.
- Do not list every card verbatim on slides; keep all cards in `coverage` and summarize groups visually.
- Every slide should have one clear `key_message`.
- Architecture slide must reference `inputs/architecture.png`.
- If image aspect ratio is not 16:9, note that the renderer should letterbox instead of stretching.
- Do not include secrets, API keys, tokens, endpoints, or connection strings.
- Output must be valid JSON and parseable without comments or trailing commas.
