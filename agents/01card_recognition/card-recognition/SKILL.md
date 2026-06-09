---
name: card-recognition
description: Recognize cards in one or more user-provided scene photos using Codex native vision, match each visible card to the bundled all.json card catalog in this skill directory, infer workflow order from the five predefined card zones, and write artifacts/cards.json. Use when the user needs card photo recognition, scenario image matching, or a matched list of cards without external OCR or external vision services.
---

# Card Recognition Skill

Recognize every visible card in one or more scene photos, match each card to the canonical card catalog, and write the matched card objects to `artifacts/cards.json`.

## Inputs

- Accept any user-provided local image path or attached image.
- If the user does not provide images but asks to use examples, use images from `/Users/zhangpeng/Projects/NEW_AIDC/artifacts/scenario_images/`.
- Use the bundled `all.json` in this skill directory as the only source of truth for card data.
- Read `all.json` from the same directory as this `SKILL.md` at runtime; do not hardcode catalog contents in this skill.

## Recognition Rules

- Use Codex native vision capability to inspect the photos. For local image files, open them with the available image-viewing tool.
- Do not call external OCR services, external vision APIs, or web services.
- Identify every card visible in each photo. If one photo contains multiple cards, process all visible cards.
- Match first by the visible card title against `all.json[*].标题`.
- When the title is partial or unclear, use visible description text, product names, category, and use area to choose the best catalog match.
- Only output cards that can be matched to an object in `all.json`.
- Do not invent, summarize, rewrite, translate, or enrich cards.
- If a card is uncertain or cannot be matched reliably, omit it from the output.
- If the same catalog card appears multiple times across images, include it only once.

## Workflow Relationship Rules

- The workflow relationship is inferred from the five predefined card zones in `all.json[*].使用区`.
- Use this zone order as the business workflow order:
  1. `1业务场景区`
  2. `2输入感知区`
  3. `3理解分析区`
  4. `4生成交互区`
  5. `5执行闭环区`
- Do not require arrows, connectors, handwritten numbers, or exact spatial links in the photo.
- If a photo clearly shows left-to-right or top-to-bottom order within the same zone, preserve that order when possible.
- Otherwise, sort matched cards by the zone order above and leave detailed flow design to the Solution Design Agent.

## Output

- Write `artifacts/cards.json` by default.
- If the user explicitly provides an output path, write there instead.
- The JSON top level must be an array.
- Each array item must be the exact matching object copied from `all.json`.
- Preserve the catalog field names and values exactly:
  - `分类`
  - `标题`
  - `描述`
  - `详细说明`
  - `产品`
  - `使用区`
- Do not include wrapper fields such as `matched_card`, `source_images`, `confidence`, `evidence`, `unmatched_cards`, or `assumptions`.

Example output shape:

```json
[
  {
    "分类": "...",
    "标题": "...",
    "描述": "...",
    "详细说明": "...",
    "产品": "...",
    "使用区": "..."
  }
]
```

## Validation

- Verify `artifacts/cards.json` is valid JSON.
- Verify the top level is an array.
- Verify every output item exists exactly in `all.json`.
- Verify no extra fields appear in any output item.
