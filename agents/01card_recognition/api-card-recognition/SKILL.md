---
name: api-card-recognition
description: Recognize cards in scene photos using a small number of OpenAI-compatible vision API calls, then match visible titles locally against the existing all.json card catalog and write artifacts/cards.json. Use when the user wants faster card photo recognition than Codex-native visual inspection while preserving exact catalog-object output and validation.
---

# API Card Recognition Skill

Use a small number of LLM vision API calls to read visible card titles, then use local deterministic matching to copy exact card objects from `all.json`.

## Inputs

- Accept a user-provided local image path, or default to `/Users/zhangpeng/Projects/NEW_AIDC/artifacts/scenario_images/scenario-2-2.jpg`.
- Use `/Users/zhangpeng/Projects/NEW_AIDC/agents/01card_recognition/card-recognition/all.json` as the only card catalog.
- Do not copy or hardcode catalog contents into prompts. API calls may receive candidate titles only, never full card objects.

## Environment

- Read endpoint and API key from `./.env` first; load it before running the script when shell env is not already set.
- Use `AZURE_OPENAI_API_KEY` or `OPENAI_API_KEY`.
- Use `AZURE_OPENAI_ENDPOINT` or `OPENAI_BASE_URL`; default endpoint is `https://aiimage23.services.ai.azure.com/openai/v1`.
- Use `AZURE_OPENAI_DEPLOYMENT` or `OPENAI_MODEL`; default deployment/model is `gpt-5.4`.
- Never write API keys to code, logs, prompts, debug files, or artifacts.

## Procedure

Run the bundled script:

```bash
python3 /Users/zhangpeng/Projects/NEW_AIDC/agents/01card_recognition/api-card-recognition/scripts/api_card_recognition.py
```

Useful options:

```bash
python3 /Users/zhangpeng/Projects/NEW_AIDC/agents/01card_recognition/api-card-recognition/scripts/api_card_recognition.py \
  --image /path/to/scene.jpg \
  --output /Users/zhangpeng/Projects/NEW_AIDC/artifacts/cards.json \
  --max-api-calls 2 \
  --verify always
```

## Recognition Rules

- First API call: send the full scene image plus five zone crops; ask only for visible titles and zones.
- Local matching: match titles to `all.json` by zone, exact title, then fuzzy title similarity.
- Second API call: when enabled, send the same crops plus candidate title lists by zone; ask the model to select exact visible titles only from candidates.
- Final output must be built by copying exact matching objects from `all.json`; do not use model-generated card objects.

## Output

- Default output: `/Users/zhangpeng/Projects/NEW_AIDC/artifacts/cards.json`.
- Default debug directory: `/Users/zhangpeng/Projects/NEW_AIDC/artifacts/api_card_recognition/`.
- Final JSON top level must be an array.
- Every item must exactly match one object in `all.json`.
- Every item must contain only:
  - `分类`
  - `标题`
  - `描述`
  - `详细说明`
  - `产品`
  - `使用区`

## Validation

- Verify valid JSON.
- Verify top-level array.
- Verify no duplicate titles.
- Verify every output item is an exact object from `all.json`.
