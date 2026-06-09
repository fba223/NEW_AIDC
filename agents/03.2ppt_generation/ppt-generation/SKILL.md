---
name: ppt-generation
description: Generate a deterministic consulting-style PPT deck from AIDC deck_spec, solution, card, and architecture artifacts.
---

# PPT Generation Skill

Use this skill for Stage 03.2 when AIDC artifacts need to become a batch-stable PowerPoint deck.

## Pipeline

Run the PPT generation as three explicit steps:

1. `deck_spec planner`: normalize upstream artifacts into `artifacts/deck_spec.json`.
2. `PptxGenJS renderer`: render `artifacts/deck.pptx` and derive `artifacts/deck_outline.md` from the spec.
3. `QA validator`: validate slide count, required titles, image presence, coverage, placeholders, and secret patterns.

Do not ask the renderer to infer structure directly from the full `solution.json` or long `architecture_spec.md` when `deck_spec.json` exists.

## Inputs

Preferred:
- `artifacts/deck_spec.json`

Fallback sources used by the planner:
- `artifacts/cards.json`
- `artifacts/solution.json`
- optional `artifacts/workflow_context.md`
- `artifacts/architecture_spec.md`
- `artifacts/architecture.png`

## Outputs

- `artifacts/deck_spec.json`
- `artifacts/deck_outline.md`
- `artifacts/deck.pptx`
- `artifacts/deck_qa_report.json`

## Default Deck

1. Cover
2. Input cards / demand summary
3. Business pain points and goals
4. Solution overview
5. Product and capability mapping
6. Architecture diagram
7. Implementation path
8. Summary and next steps

Default to exactly 8 slides for batch automation unless the user explicitly requests a different count. Include `architecture.png`; if it is not 16:9, letterbox it rather than stretching it.

## Command

From the project root:

```bash
python3 agents/03.2ppt_generation/ppt-generation/scripts/generate_ppt.py \
  --artifacts-dir artifacts \
  --rebuild-deck-spec
```

For an e2e scenario:

```bash
python3 agents/03.2ppt_generation/ppt-generation/scripts/generate_ppt.py \
  --artifacts-dir projects/e2e_01_03_2_20260607_235716/scenario-2-2/artifacts \
  --rebuild-deck-spec
```

For a full e2e run:

```bash
python3 agents/03.2ppt_generation/ppt-generation/scripts/batch_generate_ppt.py \
  --run-dir projects/e2e_01_03_2_20260607_235716 \
  --rebuild-deck-spec
```

## deck_spec Contract

`deck_spec.json` must include:

- `scenario`: `id`, `title`, `summary`, `audience`, `presentation_goal`, `duration_minutes`
- `deck`: `format`, `language`, `slide_count`, `style`, `theme`, `fonts`
- `assets`: `architecture_image_path`, `architecture_image`, optional logo / brand assets
- `slides[]`: `slide_no`, `type`, `title`, `key_message`, `content_points`, `visual`, `speaker_notes`
- `coverage`: `card_titles`, `product_names`, `business_value`, `risks`, `next_steps`

Every slide should have one `key_message`, 3-5 content points, and an explicit `visual.type`.

## QA Rules

The validator must pass before treating the deck as complete:

- PPTX exists and has the expected slide count.
- All slide titles from `deck_spec.json` appear in the PPTX.
- `architecture.png` exists and at least one media item is embedded.
- `coverage.card_titles` covers every title in `cards.json`.
- `coverage.product_names` covers every product from `solution.json` and `cards.json`.
- No placeholder text or obvious secret patterns are present.
- Non-16:9 architecture images are warnings only when the renderer letterboxes them.

## Design Rules

- Use clean enterprise consulting / presales style.
- Keep product labels concrete; do not replace them with vague labels such as "AI layer" or "platform".
- Do not list every card verbatim on slides; preserve all cards in `coverage` and summarize representative card groups visually.
- Do not expose credentials, API keys, provider tokens, or connection strings.
- Prefer deterministic programmatic rendering over one-off AI slide design for batch runs.
