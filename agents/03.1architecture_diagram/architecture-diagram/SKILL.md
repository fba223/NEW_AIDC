---
name: architecture-diagram
description: Generate a targeted technical architecture diagram spec, image prompt, and PNG from NEW_AIDC solution.json through an image2-compatible backend, with deterministic fallback rendering.
---

# Architecture Diagram Skill

Use this skill for Stage 03.1 architecture diagram generation. The goal is a concrete technical implementation architecture diagram, not a generic business blueprint.

## Inputs

Required:

- `artifacts/solution.json`
- `artifacts/cards.json`

Primary source of truth:

- `solution.architecture_diagram_brief`

Supporting fields:

- `recognized_cards`
- `products`
- `architecture.layers`
- `architecture.data_flows`
- `architecture.integrations`
- `architecture.security_and_governance`
- `assumptions`

Do not modify upstream artifacts.

## Outputs

Produce:

- `artifacts/architecture_spec.md`
- `artifacts/architecture_prompt.txt`
- `artifacts/architecture.png`

## Procedure

Run the bundled script from the project root:

```bash
python3 agents/03.1architecture_diagram/architecture-diagram/scripts/generate_architecture_diagram.py
```

Useful options:

```bash
python3 agents/03.1architecture_diagram/architecture-diagram/scripts/generate_architecture_diagram.py \
  --solution artifacts/solution.json \
  --cards artifacts/cards.json \
  --spec-output artifacts/architecture_spec.md \
  --prompt-output artifacts/architecture_prompt.txt \
  --image-output artifacts/architecture.png \
  --no-image2
```

To use an image2-compatible renderer, pass a command template or set `IMAGE2_COMMAND`:

```bash
IMAGE2_COMMAND='image2 --prompt-file {prompt_file} --output {output_file} --size {size}' \
python3 agents/03.1architecture_diagram/architecture-diagram/scripts/generate_architecture_diagram.py
```

Bundled OpenAI-compatible wrapper:

```bash
set -a
source ./.env
set +a
IMAGE2_COMMAND='python3 agents/03.1architecture_diagram/architecture-diagram/scripts/image2_openai.py --prompt-file {prompt_file} --output {output_file} --size 1024x1024' \
python3 agents/03.1architecture_diagram/architecture-diagram/scripts/generate_architecture_diagram.py
```

Read endpoint and API key from `./.env`; do not hardcode API keys in commands, prompts, logs, or artifacts.

The command template supports:

- `{prompt_file}`: generated prompt path
- `{output_file}`: target PNG path
- `{size}`: requested image size, default `1920x1080`

If image2 is unavailable, disabled, fails, or returns an empty file, the script must generate a deterministic PNG fallback and document the fallback in `architecture_spec.md`.

## Diagram Rules

- Draw a technical implementation architecture diagram titled `技术架构图`.
- Use a 16:9 landscape layout suitable for PPT.
- Use Microsoft Azure architecture diagram style: Azure blue, white, light gray, service icon + service name, clear arrows.
- Every product from `solution.products` must be preserved in the spec and prompt. Use `normalized_name || name` for the diagram label.
- Preserve OCR corrections in notes, for example `Azure loT Operations` -> `Azure IoT Operations` and `Microsoft Security Copilt` -> `Microsoft Security Copilot`.
- Every diagram node must be a concrete service, product, system, user, device, or data store.
- Area labels such as `AI 与智能体`, `数据底座与分析`, `Client Zone`, or `Security & Observability Zone` may only be shallow background groups. They must not be drawn as service nodes.
- Prefer `architecture_diagram_brief.edges` for system flow, then expand grouped nodes into concrete product-to-product edges.
- Show real call and data relationships: voice input, device telemetry, streaming, data platform, knowledge retrieval, agent orchestration, device control, work orders, collaboration, and security operations.

## Prompt Constraints

The generated image prompt must explicitly prohibit:

- abstract business-flow modules such as `用户入口层`, `智能应用层`, `数据支撑层`, `安全治理层`, `业务服务平台`, `AI 能力中心`, `数据中台`, `统一运营平台`
- marketing poster style
- concept art
- generic flowchart-only output
- long explanatory paragraphs inside the diagram
- invented services not present in the spec

## Security

- Do not write API keys, tokens, connection strings, credentials, or secret-bearing command lines to any artifact.
- Do not print environment variables.
