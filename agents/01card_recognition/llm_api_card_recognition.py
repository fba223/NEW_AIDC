#!/usr/bin/env python3
from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
from pathlib import Path
from typing import Any


DEFAULT_BASE_URL = "https://aiimage23.services.ai.azure.com/openai/v1"
DEFAULT_MODEL = "gpt-5.4"
FIELDS = ["分类", "标题", "描述", "详细说明", "产品", "使用区"]
ZONE_ORDER = [
    "1业务场景区",
    "2输入感知区",
    "3理解分析区",
    "4生成交互区",
    "5执行闭环区",
]


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def image_to_data_url(path: Path) -> str:
    mime_type, _ = mimetypes.guess_type(path)
    if not mime_type:
        mime_type = "image/jpeg"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


def build_system_prompt(catalog: list[dict[str, Any]]) -> str:
    catalog_json = json.dumps(catalog, ensure_ascii=False, indent=2)
    fields_json = json.dumps(FIELDS, ensure_ascii=False)
    zones_json = json.dumps(ZONE_ORDER, ensure_ascii=False, indent=2)

    return f"""你是 Card Recognition Agent。你的任务是识别用户提供的场景照片中的每一张可见卡片，并把它们匹配到下方 all.json 卡片目录中的规范对象。

规则：
1. 只能使用 all.json 作为卡片真值来源。
2. 优先根据图片中可见的卡片标题匹配 all.json[*].标题。
3. 如果标题局部模糊，可结合卡片描述、产品、分类、使用区和图片中的五个区块做最佳匹配。
4. 只输出能可靠匹配到 all.json 中某个对象的卡片。
5. 不要发明、改写、翻译、总结或补充卡片内容。
6. 同一张目录卡片如果在图片中重复出现，只输出一次。
7. 输出顺序按业务流程区块排序；同一区块内尽量保持图片从上到下、从左到右的顺序。

业务流程区块顺序：
{zones_json}

输出要求：
1. 只输出 JSON，不要 Markdown，不要解释文字。
2. JSON 顶层必须是数组。
3. 数组里的每一项必须是 all.json 中完全相同的对象。
4. 每个对象只能包含这些字段，字段名和值必须保持目录原样：{fields_json}

all.json：
{catalog_json}
"""


def build_user_prompt(image_path: Path) -> str:
    return f"""请识别这张场景图片中的所有可见卡片。

图片路径：{image_path}

请按 system prompt 的规则，从 all.json 中选择精确匹配对象，返回 JSON 数组。不要输出任何额外说明。"""


def openai_client(*, api_key: str | None, base_url: str | None, timeout: float):
    try:
        from openai import OpenAI
    except ImportError as exc:
        raise SystemExit(
            "Missing dependency: install the OpenAI SDK with `python -m pip install openai`."
        ) from exc

    if not api_key:
        raise SystemExit(
            "Missing API key. Set AZURE_OPENAI_API_KEY or OPENAI_API_KEY, "
            "or pass --api-key."
        )

    kwargs: dict[str, str] = {"api_key": api_key}
    if base_url:
        kwargs["base_url"] = base_url
    return OpenAI(**kwargs, timeout=timeout)


def call_responses_api(
    *,
    model: str,
    api_key: str | None,
    base_url: str | None,
    timeout: float,
    system_prompt: str,
    user_prompt: str,
    image_data_url: str,
) -> str:
    client = openai_client(api_key=api_key, base_url=base_url, timeout=timeout)
    response = client.responses.create(
        model=model,
        instructions=system_prompt,
        input=[
            {
                "role": "user",
                "content": [
                    {"type": "input_text", "text": user_prompt},
                    {"type": "input_image", "image_url": image_data_url},
                ],
            }
        ],
    )
    return response.output_text


def call_chat_completions_api(
    *,
    model: str,
    api_key: str | None,
    base_url: str | None,
    timeout: float,
    system_prompt: str,
    user_prompt: str,
    image_data_url: str,
) -> str:
    client = openai_client(api_key=api_key, base_url=base_url, timeout=timeout)
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": user_prompt},
                    {"type": "image_url", "image_url": {"url": image_data_url}},
                ],
            },
        ],
    )
    content = response.choices[0].message.content
    if content is None:
        raise ValueError("Model returned empty content.")
    return content


def extract_json_array(text: str) -> list[Any]:
    stripped = text.strip()
    if stripped.startswith("```"):
        lines = stripped.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]
        stripped = "\n".join(lines).strip()

    decoder = json.JSONDecoder()
    for index, char in enumerate(stripped):
        if char != "[":
            continue
        try:
            parsed, _ = decoder.raw_decode(stripped[index:])
        except json.JSONDecodeError:
            continue
        if isinstance(parsed, list):
            return parsed

    raise ValueError("Could not find a valid JSON array in the model response.")


def validate_cards(cards: list[Any], catalog: list[dict[str, Any]]) -> None:
    catalog_objects = {json.dumps(item, ensure_ascii=False, sort_keys=True) for item in catalog}
    seen = set()

    for index, card in enumerate(cards):
        if not isinstance(card, dict):
            raise ValueError(f"Item {index} is not an object.")

        keys = set(card.keys())
        expected_keys = set(FIELDS)
        if keys != expected_keys:
            extra = sorted(keys - expected_keys)
            missing = sorted(expected_keys - keys)
            raise ValueError(
                f"Item {index} has invalid fields. Extra={extra}, missing={missing}."
            )

        serialized = json.dumps(card, ensure_ascii=False, sort_keys=True)
        if serialized not in catalog_objects:
            title = card.get("标题", "<missing title>")
            raise ValueError(f"Item {index} is not an exact object from all.json: {title}")

        title = card["标题"]
        if title in seen:
            raise ValueError(f"Duplicate card title in output: {title}")
        seen.add(title)


def parse_args() -> argparse.Namespace:
    root = repo_root()
    parser = argparse.ArgumentParser(
        description="Call an LLM vision API to recognize scene cards against all.json."
    )
    parser.add_argument(
        "--image",
        type=Path,
        default=root / "artifacts/scenario_images/scenario-2-2.jpg",
        help="Scene image path.",
    )
    parser.add_argument(
        "--catalog",
        type=Path,
        default=root / "agents/01card_recognition/card-recognition/all.json",
        help="Card catalog JSON path.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=root / "artifacts/cards_llm_api.json",
        help="Output JSON path.",
    )
    parser.add_argument(
        "--model",
        default=os.environ.get("AZURE_OPENAI_DEPLOYMENT")
        or os.environ.get("OPENAI_MODEL")
        or DEFAULT_MODEL,
        help=(
            "Model/deployment name. Defaults to AZURE_OPENAI_DEPLOYMENT, "
            "OPENAI_MODEL, then gpt-5.4."
        ),
    )
    parser.add_argument(
        "--base-url",
        default=os.environ.get("AZURE_OPENAI_ENDPOINT")
        or os.environ.get("OPENAI_BASE_URL")
        or DEFAULT_BASE_URL,
        help=(
            "OpenAI-compatible base URL. Defaults to AZURE_OPENAI_ENDPOINT, "
            "OPENAI_BASE_URL, then the configured Azure v1 endpoint."
        ),
    )
    parser.add_argument(
        "--api-key",
        default=os.environ.get("AZURE_OPENAI_API_KEY") or os.environ.get("OPENAI_API_KEY"),
        help="API key. Prefer AZURE_OPENAI_API_KEY or OPENAI_API_KEY instead of this flag.",
    )
    parser.add_argument(
        "--api",
        choices=["responses", "chat"],
        default="responses",
        help="OpenAI API surface to call.",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=180.0,
        help="Request timeout in seconds.",
    )
    parser.add_argument(
        "--raw-output",
        type=Path,
        default=None,
        help="Optional path to save the raw model text before parsing.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    image_path = args.image.resolve()
    catalog_path = args.catalog.resolve()
    output_path = args.output.resolve()

    if not image_path.exists():
        raise SystemExit(f"Image not found: {image_path}")
    if not catalog_path.exists():
        raise SystemExit(f"Catalog not found: {catalog_path}")

    catalog = load_json(catalog_path)
    if not isinstance(catalog, list):
        raise SystemExit(f"Catalog top level must be an array: {catalog_path}")

    system_prompt = build_system_prompt(catalog)
    user_prompt = build_user_prompt(image_path)
    image_data_url = image_to_data_url(image_path)

    if args.api == "responses":
        raw_text = call_responses_api(
            model=args.model,
            api_key=args.api_key,
            base_url=args.base_url,
            timeout=args.timeout,
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            image_data_url=image_data_url,
        )
    else:
        raw_text = call_chat_completions_api(
            model=args.model,
            api_key=args.api_key,
            base_url=args.base_url,
            timeout=args.timeout,
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            image_data_url=image_data_url,
        )

    if args.raw_output:
        raw_output_path = args.raw_output.resolve()
        raw_output_path.parent.mkdir(parents=True, exist_ok=True)
        raw_output_path.write_text(raw_text, encoding="utf-8")

    cards = extract_json_array(raw_text)
    validate_cards(cards, catalog)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(cards, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"Wrote {len(cards)} cards to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
