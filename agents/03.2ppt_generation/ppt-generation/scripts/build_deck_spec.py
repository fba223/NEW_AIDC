#!/usr/bin/env python3
"""Build a slide-ready deck_spec.json for AIDC PPT generation."""

from __future__ import annotations

import argparse
import json
import re
import struct
from collections import OrderedDict, defaultdict
from pathlib import Path
from typing import Any


ZONE_ORDER = [
    "1业务场景区",
    "2输入感知区",
    "3理解分析区",
    "4生成交互区",
    "5执行闭环区",
]

ZONE_LABELS = {
    "1业务场景区": "业务牵引",
    "2输入感知区": "输入感知",
    "3理解分析区": "理解分析",
    "4生成交互区": "生成交互",
    "5执行闭环区": "执行闭环",
}

PROCESS_KEYS = [
    ("business_scenarios", "1业务场景区"),
    ("input_sensing", "2输入感知区"),
    ("understanding_analysis", "3理解分析区"),
    ("generation_interaction", "4生成交互区"),
    ("execution_closed_loop", "5执行闭环区"),
]

LAYER_LABELS = {
    "device_connectivity": "设备接入",
    "streaming": "实时消息",
    "data_platform": "数据底座",
    "ai_analytics": "AI 与分析",
    "copilot_interaction": "Copilot 交互",
    "business_application": "业务应用",
    "security_operations": "安全运营",
    "other": "其他能力",
}

DEFAULT_THEME = {
    "primary": "14213D",
    "secondary": "0F766E",
    "accent": "F59E0B",
    "light": "E0F2F1",
    "bg": "F8FAFC",
}


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def text(value: Any, fallback: str = "") -> str:
    if value is None:
        return fallback
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, list):
        return "；".join(text(item) for item in value if text(item))
    if isinstance(value, dict):
        for key in ("title", "name", "summary", "description", "objective", "role"):
            if text(value.get(key)):
                return text(value.get(key))
        return json.dumps(value, ensure_ascii=False)
    return str(value).strip()


def get_path(data: Any, path: list[str], default: Any = None) -> Any:
    cur = data
    for key in path:
        if not isinstance(cur, dict) or key not in cur:
            return default
        cur = cur[key]
    return cur


def unique(items: list[Any]) -> list[str]:
    seen: OrderedDict[str, None] = OrderedDict()
    for item in items:
        value = text(item)
        if value and value not in seen:
            seen[value] = None
    return list(seen.keys())


def split_products(value: Any) -> list[str]:
    if isinstance(value, list):
        return unique([text(item.get("name") if isinstance(item, dict) else item) for item in value])
    raw = text(value)
    if not raw:
        return []
    parts = re.split(r"[,，、/；;]\s*", raw)
    return unique(parts)


def clean_points(items: Any, max_items: int = 5, fallback: list[str] | None = None) -> list[str]:
    if isinstance(items, dict):
        values = list(items.values())
    elif isinstance(items, list):
        values = items
    elif items:
        values = [items]
    else:
        values = fallback or []
    points = []
    for item in values:
        if isinstance(item, dict):
            if item.get("name") and item.get("objective"):
                points.append(f"{text(item.get('name'))}: {text(item.get('objective'))}")
            else:
                points.append(text(item))
        else:
            points.append(text(item))
    return unique(points)[:max_items]


def parse_workflow_context(path: Path) -> dict[str, str]:
    result: dict[str, str] = {}
    if not path.exists():
        return result
    raw = path.read_text(encoding="utf-8")
    for key in ("scenario_id", "source_image"):
        match = re.search(rf"^{key}:\s*(.+)$", raw, re.MULTILINE)
        if match:
            result[key] = match.group(1).strip()
    sections = re.split(r"^##\s+", raw, flags=re.MULTILINE)
    for section in sections[1:]:
        title_line, _, body = section.partition("\n")
        heading = title_line.strip()
        value = body.strip()
        if heading == "标题":
            result["title"] = value.splitlines()[0].strip() if value else ""
        elif heading == "简介":
            result["summary"] = re.sub(r"\s+", " ", value)
        elif heading == "反馈回路":
            result["feedback_loop"] = re.sub(r"\s+", " ", value)
    return result


def image_size(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"exists": False, "width": None, "height": None, "aspect_ratio": None}
    with path.open("rb") as handle:
        header = handle.read(32)
        if header.startswith(b"\x89PNG\r\n\x1a\n") and len(header) >= 24:
            width, height = struct.unpack(">II", header[16:24])
            ratio = round(width / height, 4) if height else None
            return {"exists": True, "width": width, "height": height, "aspect_ratio": ratio}
        if header[:6] in (b"GIF87a", b"GIF89a") and len(header) >= 10:
            width, height = struct.unpack("<HH", header[6:10])
            ratio = round(width / height, 4) if height else None
            return {"exists": True, "width": width, "height": height, "aspect_ratio": ratio}
    return {"exists": True, "width": None, "height": None, "aspect_ratio": None}


def product_names_from_cards(cards: list[dict[str, Any]]) -> list[str]:
    names: list[str] = []
    for card in cards:
        names.extend(split_products(card.get("产品")))
    return unique(names)


def normalize_products(solution: dict[str, Any], cards: list[dict[str, Any]]) -> list[dict[str, Any]]:
    products = solution.get("products")
    if isinstance(products, list) and products:
        normalized = []
        for item in products:
            if isinstance(item, dict):
                normalized.append(
                    {
                        "name": text(item.get("normalized_name") or item.get("name")),
                        "role": text(item.get("role")),
                        "layer": text(item.get("layer"), "other") or "other",
                        "mapped_card_titles": clean_points(item.get("mapped_card_titles"), 12),
                    }
                )
            elif text(item):
                normalized.append({"name": text(item), "role": "", "layer": "other", "mapped_card_titles": []})
        return [item for item in normalized if item["name"]]
    return [{"name": name, "role": "", "layer": "other", "mapped_card_titles": []} for name in product_names_from_cards(cards)]


def group_cards(cards: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for card in cards:
        grouped[text(card.get("使用区"), "未分区")].append(card)
    return grouped


def group_products(products: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[str]] = defaultdict(list)
    roles: dict[str, list[str]] = defaultdict(list)
    for product in products:
        layer = product.get("layer") or "other"
        grouped[layer].append(product["name"])
        if product.get("role"):
            roles[layer].append(product["role"])
    ordered_layers = [
        "device_connectivity",
        "streaming",
        "data_platform",
        "ai_analytics",
        "copilot_interaction",
        "business_application",
        "security_operations",
        "other",
    ]
    result = []
    for layer in ordered_layers:
        names = unique(grouped.get(layer, []))
        if not names:
            continue
        result.append(
            {
                "layer": layer,
                "label": LAYER_LABELS.get(layer, layer),
                "products": names,
                "role": text(unique(roles.get(layer, []))[:2]),
            }
        )
    return result


def build_spec(artifacts_dir: Path) -> dict[str, Any]:
    cards = load_json(artifacts_dir / "cards.json", [])
    solution = load_json(artifacts_dir / "solution.json", {})
    workflow = parse_workflow_context(artifacts_dir / "workflow_context.md")
    architecture_spec = (artifacts_dir / "architecture_spec.md").read_text(encoding="utf-8") if (artifacts_dir / "architecture_spec.md").exists() else ""

    products = normalize_products(solution, cards)
    product_groups = group_products(products)
    cards_by_zone = group_cards(cards)
    title = text(solution.get("title") or workflow.get("title") or "AI Workflow 解决方案")
    summary = text(solution.get("summary") or workflow.get("summary") or get_path(solution, ["solution", "one_sentence_solution"]))
    context = solution.get("context") if isinstance(solution.get("context"), dict) else {}
    audience = text(get_path(solution, ["ppt_brief", "audience"]) or "客户管理层、业务负责人、IT/数据/AI 团队")
    goal = text(context.get("workshop_goal") or "用 workshop 卡片共创结果生成可讲解、可复用、可批量生产的方案汇报")
    architecture_image_path = artifacts_dir / "architecture.png"
    image_meta = image_size(architecture_image_path)

    zone_items = []
    for zone in ZONE_ORDER:
        zone_cards = cards_by_zone.get(zone, [])
        zone_items.append(
            {
                "zone": zone,
                "label": ZONE_LABELS.get(zone, zone),
                "count": len(zone_cards),
                "card_titles": [text(card.get("标题")) for card in zone_cards],
            }
        )

    pain_points = clean_points(context.get("pain_points"), 5)
    desired_outcomes = clean_points(context.get("desired_outcomes"), 5)
    if not desired_outcomes:
        desired_outcomes = clean_points(get_path(solution, ["solution", "business_goals"]), 5)

    process_items = []
    process = get_path(solution, ["solution", "end_to_end_process"], {})
    if isinstance(process, dict):
        for process_key, zone in PROCESS_KEYS:
            section = process.get(process_key) or {}
            process_items.append(
                {
                    "zone": zone,
                    "label": ZONE_LABELS.get(zone, zone),
                    "purpose": text(section.get("purpose") if isinstance(section, dict) else ""),
                    "card_titles": clean_points(section.get("card_titles") if isinstance(section, dict) else [], 4)
                    or [text(card.get("标题")) for card in cards_by_zone.get(zone, [])[:4]],
                    "outputs": clean_points(section.get("outputs") if isinstance(section, dict) else [], 3),
                }
            )
    if not any(item["purpose"] or item["card_titles"] for item in process_items):
        process_items = [
            {
                "zone": item["zone"],
                "label": item["label"],
                "purpose": f"{item['label']}承接 {item['count']} 张卡片能力",
                "card_titles": item["card_titles"][:4],
                "outputs": [],
            }
            for item in zone_items
        ]

    implementation_plan = get_path(solution, ["solution", "implementation_plan"], [])
    phases = []
    for index, phase in enumerate(implementation_plan if isinstance(implementation_plan, list) else [], start=1):
        phases.append(
            {
                "phase_no": index,
                "name": text(phase.get("name"), f"阶段 {index}") if isinstance(phase, dict) else f"阶段 {index}",
                "objective": text(phase.get("objective")) if isinstance(phase, dict) else text(phase),
                "deliverables": clean_points(phase.get("deliverables") if isinstance(phase, dict) else [], 3),
            }
        )
    if not phases:
        phases = [
            {"phase_no": 1, "name": "场景确认与范围收敛", "objective": "确认业务目标、用户旅程和成功指标。", "deliverables": ["需求清单", "MVP 范围"]},
            {"phase_no": 2, "name": "数据与系统接入", "objective": "打通输入、数据底座和核心系统。", "deliverables": ["数据链路", "系统接口"]},
            {"phase_no": 3, "name": "AI 能力与闭环验证", "objective": "验证分析、生成交互和执行闭环。", "deliverables": ["演示原型", "验收报告"]},
        ]

    success_metrics = clean_points(get_path(solution, ["solution", "success_metrics"]), 5)
    if not success_metrics:
        success_metrics = desired_outcomes[:5]
    risks = clean_points(solution.get("risks"), 5)
    open_questions = clean_points(solution.get("open_questions"), 5)
    next_steps = clean_points(open_questions or [phase.get("objective") for phase in phases[:3]], 4)

    slides = [
        {
            "slide_no": 1,
            "type": "cover",
            "title": title,
            "key_message": text(get_path(solution, ["solution", "one_sentence_solution"]) or summary),
            "content_points": clean_points([workflow.get("title"), workflow.get("summary"), goal], 3),
            "visual": {"type": "title_system", "data_ref": "scenario"},
            "speaker_notes": f"开场先对齐场景和目标：{summary}",
        },
        {
            "slide_no": 2,
            "type": "demand_summary",
            "title": "输入卡片与需求摘要",
            "key_message": f"{len(cards)} 张卡片共同构成从业务牵引到执行闭环的 AI workflow。",
            "content_points": [f"{item['label']}: {', '.join(item['card_titles'][:3])}" for item in zone_items if item["card_titles"]][:5],
            "visual": {"type": "zone_cards", "data_ref": "recognized_cards_by_zone", "items": zone_items},
            "speaker_notes": "这一页不逐张解释卡片，而是说明卡片组合出来的业务路径。",
        },
        {
            "slide_no": 3,
            "type": "pain_goals",
            "title": "当前痛点与转型目标",
            "key_message": text(get_path(solution, ["solution", "business_problem"]) or "当前链路割裂，目标是形成可观测、可执行、可回写的闭环。"),
            "content_points": clean_points(pain_points + desired_outcomes, 5),
            "visual": {"type": "pain_goal_split", "data_ref": "context", "pain_points": pain_points, "desired_outcomes": desired_outcomes},
            "speaker_notes": "用业务现状解释为什么需要这套 workflow，而不是直接进入产品堆叠。",
        },
        {
            "slide_no": 4,
            "type": "solution_overview",
            "title": "方案总览",
            "key_message": text(get_path(solution, ["solution", "one_sentence_solution"]) or summary),
            "content_points": clean_points(get_path(solution, ["solution", "key_capabilities"]), 5, fallback=[item["purpose"] for item in process_items]),
            "visual": {"type": "process_flow", "data_ref": "solution.end_to_end_process", "items": process_items},
            "speaker_notes": "按五个使用区讲清从输入到闭环的端到端流向。",
        },
        {
            "slide_no": 5,
            "type": "product_mapping",
            "title": "产品与能力映射",
            "key_message": "每个产品承担明确层次职责，让方案围绕业务闭环展开，而不是泛化堆叠。",
            "content_points": [f"{item['label']}: {', '.join(item['products'][:4])}" for item in product_groups[:5]],
            "visual": {"type": "product_layer_matrix", "data_ref": "products", "items": product_groups},
            "speaker_notes": "把产品映射到职责层，强调保留卡片产品和实际落地角色。",
        },
        {
            "slide_no": 6,
            "type": "architecture",
            "title": "技术架构图",
            "key_message": text(get_path(solution, ["architecture", "overview"]) or "架构图展示用户、设备、数据、AI 服务和业务系统如何协同。"),
            "content_points": clean_points([line.strip("- ") for line in architecture_spec.splitlines() if line.startswith("- ")], 4),
            "visual": {"type": "architecture_image", "image_path": str(architecture_image_path), "data_ref": "architecture.png"},
            "speaker_notes": "架构图页只讲关键连接、边界和反馈回路，避免逐节点朗读。",
        },
        {
            "slide_no": 7,
            "type": "roadmap",
            "title": "实施路径",
            "key_message": "从 MVP 验证到规模化推广，分阶段降低集成和运营风险。",
            "content_points": [f"{phase['name']}: {phase['objective']}" for phase in phases[:5]],
            "visual": {"type": "roadmap", "data_ref": "solution.implementation_plan", "items": phases},
            "speaker_notes": "强调每个阶段的可验证交付物和依赖关系。",
        },
        {
            "slide_no": 8,
            "type": "summary_next_steps",
            "title": "价值总结与下一步",
            "key_message": "把 AI workflow 从一次共创结果推进到可验证、可部署、可运营的闭环方案。",
            "content_points": clean_points(success_metrics + next_steps, 5),
            "visual": {"type": "value_next_steps", "data_ref": "success_metrics_and_open_questions", "metrics": success_metrics, "next_steps": next_steps},
            "speaker_notes": "用指标和下一步收束，明确后续需要确认的业务与技术边界。",
        },
    ]

    card_titles = [text(card.get("标题")) for card in cards if text(card.get("标题"))]
    product_names = unique([product["name"] for product in products] + product_names_from_cards(cards))
    spec = {
        "schema_version": "aidc.deck_spec.v1",
        "scenario": {
            "id": workflow.get("scenario_id"),
            "title": workflow.get("title") or title,
            "summary": workflow.get("summary") or summary,
            "audience": audience,
            "presentation_goal": goal,
            "duration_minutes": 20,
        },
        "deck": {
            "format": "ppt169",
            "language": "zh-CN",
            "slide_count": 8,
            "style": "clean enterprise consulting / presales",
            "theme": DEFAULT_THEME,
            "fonts": {"zh": "Microsoft YaHei", "en": "Arial"},
        },
        "assets": {
            "architecture_image_path": str(architecture_image_path),
            "architecture_image": image_meta,
            "logo_path": None,
            "brand_assets": [],
        },
        "slides": slides,
        "coverage": {
            "card_titles": card_titles,
            "product_names": product_names,
            "business_value": success_metrics,
            "risks": risks,
            "next_steps": next_steps,
        },
        "source_files": {
            "cards": str(artifacts_dir / "cards.json"),
            "solution": str(artifacts_dir / "solution.json"),
            "workflow_context": str(artifacts_dir / "workflow_context.md"),
            "architecture_spec": str(artifacts_dir / "architecture_spec.md"),
            "architecture_image": str(architecture_image_path),
        },
        "generation_notes": [
            "deck_spec is the canonical slide-ready contract for Stage 03.2.",
            "Renderer should letterbox non-16:9 architecture images rather than stretching them.",
            "Coverage lists preserve all recognized cards and products; slides use representative summaries to avoid text overflow.",
        ],
    }
    return spec


def main() -> int:
    parser = argparse.ArgumentParser(description="Build AIDC deck_spec.json from Stage 01-03.1 artifacts.")
    parser.add_argument("--artifacts-dir", required=True, help="Directory containing cards.json, solution.json, architecture artifacts.")
    parser.add_argument("--output", help="Output deck_spec path. Defaults to <artifacts-dir>/deck_spec.json.")
    args = parser.parse_args()

    artifacts_dir = Path(args.artifacts_dir).resolve()
    output = Path(args.output).resolve() if args.output else artifacts_dir / "deck_spec.json"
    spec = build_spec(artifacts_dir)
    write_json(output, spec)
    print(f"deck_spec written: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
