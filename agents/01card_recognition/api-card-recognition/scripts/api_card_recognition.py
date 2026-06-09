#!/usr/bin/env python3
from __future__ import annotations

import argparse
import base64
import difflib
import json
import mimetypes
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from PIL import Image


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
ZONE_ALIASES = {
    "业务": "1业务场景区",
    "场景": "1业务场景区",
    "输入": "2输入感知区",
    "感知": "2输入感知区",
    "理解": "3理解分析区",
    "分析": "3理解分析区",
    "生成": "4生成交互区",
    "交互": "4生成交互区",
    "执行": "5执行闭环区",
    "闭环": "5执行闭环区",
}


@dataclass(frozen=True)
class Crop:
    zone: str
    path: Path
    data_url: str


@dataclass(frozen=True)
class Recognition:
    zone: str | None
    title_text: str
    visual_order: int
    confidence: str
    source: str


@dataclass(frozen=True)
class Match:
    card: dict[str, Any]
    score: float
    visual_order: int
    source: str
    raw_title: str


def repo_root() -> Path:
    return Path(__file__).resolve().parents[4]


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def normalize_text(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"\s+", "", value)
    value = re.sub(r"[，。、“”‘’：:；;,.!！?？()（）\[\]【】\-_/|·•]", "", value)
    return value


def normalize_zone(value: Any) -> str | None:
    if not isinstance(value, str):
        return None
    text = value.strip()
    if text in ZONE_ORDER:
        return text
    for zone in ZONE_ORDER:
        if zone in text or zone[1:] in text:
            return zone
    for token, zone in ZONE_ALIASES.items():
        if token in text:
            return zone
    return None


def image_to_data_url(path: Path) -> str:
    mime_type, _ = mimetypes.guess_type(path)
    if not mime_type:
        mime_type = "image/jpeg"
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


def save_jpeg(image: Image.Image, path: Path, *, upscale: float = 1.0) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if upscale != 1.0:
        width = int(image.width * upscale)
        height = int(image.height * upscale)
        image = image.resize((width, height), Image.Resampling.LANCZOS)
    image.convert("RGB").save(path, format="JPEG", quality=94, optimize=True)


def create_zone_crops(image_path: Path, debug_dir: Path) -> tuple[Path, list[Crop]]:
    image = Image.open(image_path).convert("RGB")
    width, height = image.size
    crops_dir = debug_dir / "crops"
    full_path = crops_dir / "00_full.jpg"
    save_jpeg(image, full_path)

    # Proportional boxes match the five-column scenario-card template.
    x_ranges = [
        (0.030, 0.202),
        (0.224, 0.392),
        (0.416, 0.586),
        (0.608, 0.780),
        (0.800, 0.970),
    ]
    y_top = int(height * 0.110)
    y_bottom = int(height * 0.920)

    crops: list[Crop] = []
    for index, (zone, (left, right)) in enumerate(zip(ZONE_ORDER, x_ranges), start=1):
        box = (int(width * left), y_top, int(width * right), y_bottom)
        crop_image = image.crop(box)
        crop_path = crops_dir / f"{index:02d}_{zone}.jpg"
        save_jpeg(crop_image, crop_path, upscale=3.0)
        crops.append(Crop(zone=zone, path=crop_path, data_url=image_to_data_url(crop_path)))

    return full_path, crops


def openai_client(*, api_key: str | None, base_url: str | None, timeout: float):
    try:
        from openai import OpenAI
    except ImportError as exc:
        raise SystemExit("Missing dependency: install with `python3 -m pip install openai`.") from exc

    if not api_key:
        raise SystemExit(
            "Missing API key. Set AZURE_OPENAI_API_KEY or OPENAI_API_KEY, "
            "or pass --api-key."
        )

    kwargs: dict[str, str] = {"api_key": api_key}
    if base_url:
        kwargs["base_url"] = base_url
    return OpenAI(**kwargs, timeout=timeout)


def responses_call(
    *,
    model: str,
    api_key: str,
    base_url: str,
    timeout: float,
    instructions: str,
    content: list[dict[str, Any]],
) -> str:
    client = openai_client(api_key=api_key, base_url=base_url, timeout=timeout)
    response = client.responses.create(
        model=model,
        instructions=instructions,
        input=[{"role": "user", "content": content}],
    )
    return response.output_text


def image_content(label: str, data_url: str) -> list[dict[str, Any]]:
    return [
        {"type": "input_text", "text": label},
        {"type": "input_image", "image_url": data_url, "detail": "high"},
    ]


def extract_json(text: str) -> Any:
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
        if char not in "[{":
            continue
        try:
            parsed, _ = decoder.raw_decode(stripped[index:])
        except json.JSONDecodeError:
            continue
        return parsed
    raise ValueError("No JSON object or array found in model response.")


def parse_recognitions(data: Any, *, source: str) -> list[Recognition]:
    if isinstance(data, dict):
        items = data.get("cards") or data.get("titles") or data.get("result") or []
    else:
        items = data

    recognitions: list[Recognition] = []
    if not isinstance(items, list):
        return recognitions

    for index, item in enumerate(items):
        if isinstance(item, str):
            title_text = item
            zone = None
            visual_order = index + 1
            confidence = "medium"
        elif isinstance(item, dict):
            title_text = (
                item.get("title")
                or item.get("title_text")
                or item.get("visible_title")
                or item.get("selected_title")
                or ""
            )
            zone = normalize_zone(item.get("zone") or item.get("使用区"))
            visual_order = int(item.get("visual_order") or item.get("order") or index + 1)
            confidence = str(item.get("confidence") or "medium")
        else:
            continue

        title_text = str(title_text).strip()
        if title_text and title_text.lower() != "null":
            recognitions.append(
                Recognition(
                    zone=zone,
                    title_text=title_text,
                    visual_order=visual_order,
                    confidence=confidence,
                    source=source,
                )
            )
    return recognitions


def catalog_by_zone(catalog: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    result = {zone: [] for zone in ZONE_ORDER}
    for card in catalog:
        zone = card.get("使用区")
        if zone in result:
            result[zone].append(card)
    return result


def candidate_titles_by_zone(catalog: list[dict[str, Any]]) -> dict[str, list[str]]:
    grouped = catalog_by_zone(catalog)
    return {zone: [card["标题"] for card in cards] for zone, cards in grouped.items()}


def title_similarity(left: str, right: str) -> float:
    left_norm = normalize_text(left)
    right_norm = normalize_text(right)
    if not left_norm or not right_norm:
        return 0.0
    if left_norm == right_norm:
        return 1.0
    if left_norm in right_norm or right_norm in left_norm:
        return 0.92
    return difflib.SequenceMatcher(None, left_norm, right_norm).ratio()


def match_title(
    recognition: Recognition,
    catalog: list[dict[str, Any]],
    grouped: dict[str, list[dict[str, Any]]],
) -> Match | None:
    candidates = grouped.get(recognition.zone or "", []) if recognition.zone else catalog
    if not candidates:
        candidates = catalog

    scored = sorted(
        (
            (title_similarity(recognition.title_text, str(card["标题"])), card)
            for card in candidates
        ),
        key=lambda item: item[0],
        reverse=True,
    )
    if not scored:
        return None

    best_score, best_card = scored[0]
    second_score = scored[1][0] if len(scored) > 1 else 0.0
    confidence_bonus = 0.03 if recognition.confidence.lower() == "high" else 0.0
    threshold = 0.70

    if best_score >= 1.0 or (best_score + confidence_bonus >= threshold and best_score - second_score >= 0.04):
        return Match(
            card=best_card,
            score=min(best_score + confidence_bonus, 1.0),
            visual_order=recognition.visual_order,
            source=recognition.source,
            raw_title=recognition.title_text,
        )
    return None


def dedupe_matches(matches: list[Match]) -> list[Match]:
    best_by_title: dict[str, Match] = {}
    for match in matches:
        title = match.card["标题"]
        current = best_by_title.get(title)
        if current is None or (match.score, -match.visual_order) > (current.score, -current.visual_order):
            best_by_title[title] = match

    def sort_key(match: Match) -> tuple[int, int, str]:
        zone = str(match.card["使用区"])
        zone_index = ZONE_ORDER.index(zone) if zone in ZONE_ORDER else 999
        return (zone_index, match.visual_order, str(match.card["标题"]))

    return sorted(best_by_title.values(), key=sort_key)


def build_first_pass_content(full_path: Path, crops: list[Crop]) -> list[dict[str, Any]]:
    user_text = """请读取场景图中的所有可见卡片标题。

要求：
1. 只转录图片中真正可见的卡片标题，不要从语义推断标题。
2. 按五个区块识别：1业务场景区、2输入感知区、3理解分析区、4生成交互区、5执行闭环区。
3. 对每张卡输出 zone、title_text、visual_order、confidence。
4. 只输出 JSON，不要 Markdown。

JSON 格式：
{"cards":[{"zone":"1业务场景区","title_text":"可见标题","visual_order":1,"confidence":"high|medium|low"}]}"""
    content = [{"type": "input_text", "text": user_text}]
    content += image_content("整图，用于理解五个区块位置。", image_to_data_url(full_path))
    for crop in crops:
        content += image_content(f"区块裁剪图：{crop.zone}。请读取该区内所有卡片标题。", crop.data_url)
    return content


def build_verification_content(
    full_path: Path,
    crops: list[Crop],
    catalog: list[dict[str, Any]],
    first_pass_titles: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    candidates = candidate_titles_by_zone(catalog)
    prompt = f"""请基于图片裁剪图进行候选标题校正。

你只能从 candidate_titles_by_zone 中选择标题。不要输出候选列表之外的标题。
如果某个候选标题没有清楚出现在对应区块图片里，不要选择它。
请按图片中的上下顺序输出每个区块可见卡片标题。

candidate_titles_by_zone:
{json.dumps(candidates, ensure_ascii=False, indent=2)}

first_pass_titles:
{json.dumps(first_pass_titles, ensure_ascii=False, indent=2)}

输出 JSON，格式必须是：
{{"cards":[{{"zone":"1业务场景区","title":"候选标题原文","visual_order":1}}]}}
"""
    content = [{"type": "input_text", "text": prompt}]
    content += image_content("整图，用于确认区块与整体顺序。", image_to_data_url(full_path))
    for crop in crops:
        content += image_content(f"区块裁剪图：{crop.zone}。只能选择该区候选标题。", crop.data_url)
    return content


def should_verify(args: argparse.Namespace, first_matches: list[Match], first_recognitions: list[Recognition]) -> bool:
    if args.max_api_calls < 2 or args.verify == "never":
        return False
    if args.verify == "always":
        return True
    if not first_matches or len(first_matches) != len(first_recognitions):
        return True
    if len({match.card["标题"] for match in first_matches}) != len(first_matches):
        return True
    return any(match.score < 0.86 for match in first_matches)


def validate_cards(cards: list[dict[str, Any]], catalog: list[dict[str, Any]]) -> None:
    catalog_objects = {json.dumps(item, ensure_ascii=False, sort_keys=True) for item in catalog}
    seen_titles: set[str] = set()
    expected_keys = set(FIELDS)
    for index, card in enumerate(cards):
        if set(card.keys()) != expected_keys:
            raise ValueError(f"Output item {index} has invalid fields: {sorted(card.keys())}")
        serialized = json.dumps(card, ensure_ascii=False, sort_keys=True)
        if serialized not in catalog_objects:
            raise ValueError(f"Output item {index} is not an exact all.json object: {card.get('标题')}")
        title = str(card["标题"])
        if title in seen_titles:
            raise ValueError(f"Duplicate output title: {title}")
        seen_titles.add(title)


def parse_args() -> argparse.Namespace:
    root = repo_root()
    parser = argparse.ArgumentParser(
        description="Recognize scene cards with small LLM vision API calls and local all.json matching."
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
        default=root / "artifacts/cards.json",
        help="Final cards JSON path.",
    )
    parser.add_argument(
        "--debug-dir",
        type=Path,
        default=root / "artifacts/api_card_recognition",
        help="Debug artifact directory.",
    )
    parser.add_argument(
        "--model",
        default=os.environ.get("AZURE_OPENAI_DEPLOYMENT")
        or os.environ.get("OPENAI_MODEL")
        or DEFAULT_MODEL,
        help="Model/deployment name.",
    )
    parser.add_argument(
        "--base-url",
        default=os.environ.get("AZURE_OPENAI_ENDPOINT")
        or os.environ.get("OPENAI_BASE_URL")
        or DEFAULT_BASE_URL,
        help="OpenAI-compatible base URL.",
    )
    parser.add_argument(
        "--api-key",
        default=os.environ.get("AZURE_OPENAI_API_KEY") or os.environ.get("OPENAI_API_KEY"),
        help="API key. Prefer environment variables instead of this flag.",
    )
    parser.add_argument(
        "--max-api-calls",
        type=int,
        choices=[1, 2],
        default=2,
        help="Maximum API calls. Use 1 for fastest mode.",
    )
    parser.add_argument(
        "--verify",
        choices=["always", "auto", "never"],
        default="always",
        help="Whether to run candidate-title verification when max API calls allows it.",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=180.0,
        help="Request timeout in seconds.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    image_path = args.image.resolve()
    catalog_path = args.catalog.resolve()
    output_path = args.output.resolve()
    debug_dir = args.debug_dir.resolve()

    if not args.api_key:
        raise SystemExit(
            "Missing API key. Set AZURE_OPENAI_API_KEY or OPENAI_API_KEY, "
            "or pass --api-key."
        )
    if not image_path.exists():
        raise SystemExit(f"Image not found: {image_path}")
    if not catalog_path.exists():
        raise SystemExit(f"Catalog not found: {catalog_path}")

    catalog = load_json(catalog_path)
    if not isinstance(catalog, list):
        raise SystemExit(f"Catalog top level must be an array: {catalog_path}")

    debug_dir.mkdir(parents=True, exist_ok=True)
    full_path, crops = create_zone_crops(image_path, debug_dir)
    grouped = catalog_by_zone(catalog)

    instructions = (
        "You are a precise vision transcription assistant for Chinese card titles. "
        "Read visible printed titles only. Return valid JSON only."
    )
    first_raw = responses_call(
        model=args.model,
        api_key=args.api_key,
        base_url=args.base_url,
        timeout=args.timeout,
        instructions=instructions,
        content=build_first_pass_content(full_path, crops),
    )
    (debug_dir / "01_first_pass_raw.txt").write_text(first_raw, encoding="utf-8")
    first_data = extract_json(first_raw)
    write_json(debug_dir / "01_first_pass.json", first_data)
    first_recognitions = parse_recognitions(first_data, source="first_pass")
    first_matches = [
        match
        for recognition in first_recognitions
        if (match := match_title(recognition, catalog, grouped)) is not None
    ]

    final_matches = first_matches
    verification_used = False
    if should_verify(args, first_matches, first_recognitions):
        first_pass_titles = [
            {
                "zone": recognition.zone,
                "title_text": recognition.title_text,
                "visual_order": recognition.visual_order,
                "confidence": recognition.confidence,
            }
            for recognition in first_recognitions
        ]
        verify_raw = responses_call(
            model=args.model,
            api_key=args.api_key,
            base_url=args.base_url,
            timeout=args.timeout,
            instructions=instructions,
            content=build_verification_content(full_path, crops, catalog, first_pass_titles),
        )
        verification_used = True
        (debug_dir / "02_verification_raw.txt").write_text(verify_raw, encoding="utf-8")
        verify_data = extract_json(verify_raw)
        write_json(debug_dir / "02_verification.json", verify_data)
        verify_recognitions = parse_recognitions(verify_data, source="verification")
        verify_matches = [
            match
            for recognition in verify_recognitions
            if (match := match_title(recognition, catalog, grouped)) is not None
        ]
        if verify_matches:
            final_matches = verify_matches

    final_matches = dedupe_matches(final_matches)
    cards = [match.card for match in final_matches]
    validate_cards(cards, catalog)

    write_json(
        debug_dir / "matches.json",
        {
            "image": str(image_path),
            "catalog": str(catalog_path),
            "model": args.model,
            "base_url": args.base_url,
            "api_calls_used": 2 if verification_used else 1,
            "first_pass_recognitions": [recognition.__dict__ for recognition in first_recognitions],
            "final_matches": [
                {
                    "title": match.card["标题"],
                    "zone": match.card["使用区"],
                    "score": match.score,
                    "visual_order": match.visual_order,
                    "source": match.source,
                    "raw_title": match.raw_title,
                }
                for match in final_matches
            ],
        },
    )
    write_json(output_path, cards)
    print(f"Wrote {len(cards)} cards to {output_path}")
    print(f"Debug artifacts: {debug_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
