#!/usr/bin/env python3
"""Validate generated AIDC PPTX decks without requiring PowerPoint."""

from __future__ import annotations

import argparse
import json
import re
import zipfile
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET


PLACEHOLDER_PATTERNS = [
    re.compile(pattern, re.I)
    for pattern in [
        r"\blorem\b",
        r"\bipsum\b",
        r"placeholder",
        r"xxxx",
        r"\bTODO\b",
        r"this\s+slide",
    ]
]

SECRET_PATTERNS = [
    re.compile(pattern, re.I)
    for pattern in [
        r"AZURE_OPENAI_API_KEY",
        r"OPENAI_API_KEY",
        r"ANYSEARCH_API_KEY",
        r"Bearer\s+[A-Za-z0-9._\-]{20,}",
        r"sk-[A-Za-z0-9]{20,}",
        r"DefaultEndpointsProtocol=",
        r"AccountKey=",
    ]
]


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def split_products(value: Any) -> list[str]:
    if isinstance(value, list):
        return unique([item.get("name") if isinstance(item, dict) else item for item in value])
    if value is None:
        return []
    parts = re.split(r"[,，、/；;]\s*", str(value))
    return unique(parts)


def unique(items: list[Any]) -> list[str]:
    seen: dict[str, None] = {}
    for item in items:
        value = str(item).strip() if item is not None else ""
        if value and value not in seen:
            seen[value] = None
    return list(seen.keys())


def slide_number(name: str) -> int:
    match = re.search(r"slide(\d+)\.xml$", name)
    return int(match.group(1)) if match else 0


def extract_pptx_text(pptx_path: Path) -> tuple[list[str], list[str], list[str]]:
    with zipfile.ZipFile(pptx_path) as zf:
        slide_files = sorted(
            [name for name in zf.namelist() if name.startswith("ppt/slides/slide") and name.endswith(".xml")],
            key=slide_number,
        )
        media_files = [name for name in zf.namelist() if name.startswith("ppt/media/")]
        slide_texts: list[str] = []
        for name in slide_files:
            xml = zf.read(name)
            root = ET.fromstring(xml)
            chunks = []
            for elem in root.iter():
                if elem.tag.endswith("}t") and elem.text:
                    chunks.append(elem.text)
            slide_texts.append("\n".join(chunks))
    return slide_files, media_files, slide_texts


def contains_pattern(patterns: list[re.Pattern[str]], value: str) -> list[str]:
    hits = []
    for pattern in patterns:
        if pattern.search(value):
            hits.append(pattern.pattern)
    return hits


def expected_products(solution: dict[str, Any], cards: list[dict[str, Any]]) -> list[str]:
    names: list[str] = []
    products = solution.get("products")
    if isinstance(products, list):
        for item in products:
            if isinstance(item, dict):
                names.append(item.get("normalized_name") or item.get("name"))
            else:
                names.append(item)
    for card in cards:
        names.extend(split_products(card.get("产品")))
    return unique(names)


def validate(artifacts_dir: Path, deck_spec_path: Path, pptx_path: Path) -> dict[str, Any]:
    failures: list[str] = []
    warnings: list[str] = []
    spec = load_json(deck_spec_path, {})
    cards = load_json(artifacts_dir / "cards.json", [])
    solution = load_json(artifacts_dir / "solution.json", {})

    if not spec:
        failures.append("deck_spec_missing_or_empty")
    if not pptx_path.exists() or pptx_path.stat().st_size == 0:
        failures.append("pptx_missing_or_empty")
        return {"status": "FAIL", "failures": failures, "warnings": warnings}

    slide_files, media_files, slide_texts = extract_pptx_text(pptx_path)
    all_text = "\n".join(slide_texts)
    spec_text = json.dumps(spec, ensure_ascii=False)
    expected_count = int(spec.get("deck", {}).get("slide_count") or len(spec.get("slides", [])) or 8)
    if len(slide_files) != expected_count:
        failures.append(f"slide_count_{len(slide_files)}_expected_{expected_count}")
    if expected_count != 8:
        warnings.append(f"default_slide_count_not_8_actual_{expected_count}")

    if not media_files:
        failures.append("no_ppt_media_images_found")

    for slide in spec.get("slides", []):
        title = str(slide.get("title") or "").strip()
        if not title:
            failures.append(f"empty_title_slide_{slide.get('slide_no')}")
            continue
        if title not in all_text:
            failures.append(f"title_missing_in_ppt_slide_{slide.get('slide_no')}_{title}")
        if not str(slide.get("key_message") or "").strip():
            failures.append(f"empty_key_message_slide_{slide.get('slide_no')}")

    placeholder_hits = contains_pattern(PLACEHOLDER_PATTERNS, all_text + "\n" + spec_text)
    if placeholder_hits:
        failures.append(f"placeholder_text_detected_{placeholder_hits[0]}")

    secret_hits = contains_pattern(SECRET_PATTERNS, all_text + "\n" + spec_text)
    if secret_hits:
        failures.append(f"secret_pattern_detected_{secret_hits[0]}")

    architecture_path = Path(spec.get("assets", {}).get("architecture_image_path") or artifacts_dir / "architecture.png")
    if not architecture_path.exists():
        failures.append("architecture_image_missing")
    image_meta = spec.get("assets", {}).get("architecture_image") or {}
    ratio = image_meta.get("aspect_ratio")
    if ratio and abs(float(ratio) - (16 / 9)) > 0.04:
        warnings.append(f"architecture_image_ratio_{ratio}_letterboxed")

    coverage = spec.get("coverage") or {}
    actual_card_titles = unique([card.get("标题") for card in cards])
    coverage_card_titles = set(coverage.get("card_titles") or [])
    missing_cards = [title for title in actual_card_titles if title not in coverage_card_titles]
    if missing_cards:
        failures.append(f"coverage_missing_card_titles_{len(missing_cards)}")

    expected_product_names = expected_products(solution, cards)
    coverage_product_names = set(coverage.get("product_names") or [])
    missing_products = [name for name in expected_product_names if name not in coverage_product_names]
    if missing_products:
        failures.append(f"coverage_missing_product_names_{len(missing_products)}")

    if not coverage.get("business_value"):
        warnings.append("coverage_business_value_empty")
    if not coverage.get("next_steps"):
        warnings.append("coverage_next_steps_empty")

    return {
        "status": "PASS" if not failures else "FAIL",
        "pptx": str(pptx_path),
        "deck_spec": str(deck_spec_path),
        "slide_count": len(slide_files),
        "media_count": len(media_files),
        "text_chars": len(all_text),
        "coverage": {
            "cards": len(coverage.get("card_titles") or []),
            "products": len(coverage.get("product_names") or []),
            "expected_cards": len(actual_card_titles),
            "expected_products": len(expected_product_names),
        },
        "failures": failures,
        "warnings": warnings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate generated AIDC PPT deck.")
    parser.add_argument("--artifacts-dir", required=True)
    parser.add_argument("--deck-spec")
    parser.add_argument("--pptx")
    parser.add_argument("--report")
    args = parser.parse_args()

    artifacts_dir = Path(args.artifacts_dir).resolve()
    deck_spec = Path(args.deck_spec).resolve() if args.deck_spec else artifacts_dir / "deck_spec.json"
    pptx = Path(args.pptx).resolve() if args.pptx else artifacts_dir / "deck.pptx"
    report_path = Path(args.report).resolve() if args.report else artifacts_dir / "deck_qa_report.json"
    report = validate(artifacts_dir, deck_spec, pptx)
    write_json(report_path, report)
    print(f"qa report written: {report_path}")
    print(f"status: {report['status']}")
    if report["failures"]:
        for failure in report["failures"]:
            print(f"FAIL: {failure}")
    if report["warnings"]:
        for warning in report["warnings"]:
            print(f"WARN: {warning}")
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
