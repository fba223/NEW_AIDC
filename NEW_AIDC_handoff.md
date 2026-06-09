# NEW_AIDC Handoff

Project root: `/Users/zhangpeng/Projects/NEW_AIDC`

## Current State

This session focused on card recognition for scenario images under:

- `/Users/zhangpeng/Projects/NEW_AIDC/artifacts/scenario_images/`

Main work completed:

- Used existing `card-recognition` skill on `scenario-2-2.jpg`; produced a validated 15-card result at `/Users/zhangpeng/Projects/NEW_AIDC/artifacts/cards.json`.
- Created a direct LLM API experiment script:
  - `/Users/zhangpeng/Projects/NEW_AIDC/agents/01card_recognition/llm_api_card_recognition.py`
  - It sends the image plus full `all.json` in the prompt, then validates returned objects.
  - On `scenario-2-2.jpg`, single-pass API produced 14 cards and had known mismatch/missing cards.
- Created a new local skill:
  - `/Users/zhangpeng/Projects/NEW_AIDC/agents/01card_recognition/api-card-recognition/SKILL.md`
  - `/Users/zhangpeng/Projects/NEW_AIDC/agents/01card_recognition/api-card-recognition/scripts/api_card_recognition.py`
  - This skill uses small LLM vision API calls to read visible titles, then locally matches exact objects from the existing catalog.
- Ran the new skill on `scenario-2-2.jpg`; it produced 15 cards and validated exact matches.
- Ran a 15-image benchmark with rolling subagents due platform thread limits.
  - Subagents did not inherit shell API key directly.
  - Runtime commands used `launchctl getenv AZURE_OPENAI_API_KEY` to inject the key without writing it to files or prompts.

## Important Artifacts

Benchmark outputs:

- Machine report: `/Users/zhangpeng/Projects/NEW_AIDC/artifacts/api_card_recognition_benchmark/report.json`
- Human report: `/Users/zhangpeng/Projects/NEW_AIDC/artifacts/api_card_recognition_benchmark/report.md`
- API outputs: `/Users/zhangpeng/Projects/NEW_AIDC/artifacts/api_card_recognition_benchmark/api/`
- Baseline outputs: `/Users/zhangpeng/Projects/NEW_AIDC/artifacts/api_card_recognition_benchmark/baseline/`

Benchmark headline results are already captured in the reports; do not duplicate all rows here. Summary:

- 15/15 images processed.
- 30 total API calls.
- 9/15 exact title-set matches against native/card-recognition baseline.
- Macro precision about 0.9852.
- Macro recall about 0.9621.
- Macro F1 about 0.9726.
- Mean API-recognition elapsed time about 28.08 seconds/image.
- Median about 28.90 seconds/image.
- Slowest about 37.74 seconds/image.

## Key Files And Interfaces

Existing native skill:

- `/Users/zhangpeng/Projects/NEW_AIDC/agents/01card_recognition/card-recognition/SKILL.md`
- Catalog: `/Users/zhangpeng/Projects/NEW_AIDC/agents/01card_recognition/card-recognition/all.json`

New API skill command shape:

```bash
AZURE_OPENAI_API_KEY="$(launchctl getenv AZURE_OPENAI_API_KEY)" \
python3 /Users/zhangpeng/Projects/NEW_AIDC/agents/01card_recognition/api-card-recognition/scripts/api_card_recognition.py \
  --image /Users/zhangpeng/Projects/NEW_AIDC/artifacts/scenario_images/scenario-2-2.jpg \
  --output /Users/zhangpeng/Projects/NEW_AIDC/artifacts/cards.json \
  --debug-dir /Users/zhangpeng/Projects/NEW_AIDC/artifacts/api_card_recognition \
  --max-api-calls 2 \
  --verify always
```

Environment variables used by the scripts:

- `AZURE_OPENAI_API_KEY` or `OPENAI_API_KEY`
- `AZURE_OPENAI_ENDPOINT` or `OPENAI_BASE_URL`
- `AZURE_OPENAI_DEPLOYMENT` or `OPENAI_MODEL`

Defaults in the API skill:

- Endpoint: `https://aiimage23.services.ai.azure.com/openai/v1`
- Model/deployment: `gpt-5.4`

## Security Notes

- An API key was pasted during the session. It must remain redacted in future summaries and artifacts.
- Recommend rotating that key before broader sharing.
- Do not commit or write API keys into repo files, debug outputs, reports, or agent prompts.

## Known Issues / Observations

- The project root is not a git repository; `git status` failed with "not a git repository".
- Subagent platform could not run all 15 agents at once; the agent thread limit forced rolling execution.
- Subagents did not automatically inherit the API key environment variable.
- The API skill is fast but not perfect:
  - Some images had missing or swapped cards versus the native baseline.
  - See `report.md` for false positives/false negatives by image.
- Baseline generation time was not measured precisely. The user asked about it; answer given was that baseline is likely minutes/image and should be benchmarked separately if needed.

## Suggested Next Steps

- If optimizing accuracy: inspect false positives/false negatives in `report.md`, then improve the verification prompt or add targeted third-pass checks for low-recall zones.
- If optimizing benchmark quality: add a first-class benchmark runner script that records baseline elapsed time, API elapsed time, wall-clock time, and writes reports automatically.
- If optimizing operational safety: move API key handling to a proper local secret/environment setup and avoid relying on `launchctl getenv`.

## Suggested Skills

- `api-card-recognition`: use for fast API-based scene card recognition.
- `card-recognition`: use for native/Codex vision baseline or manual-quality recognition.
- `skill-creator`: use if modifying or extending the local skill structure.
- `handoff`: use again when packaging session state for another agent.
