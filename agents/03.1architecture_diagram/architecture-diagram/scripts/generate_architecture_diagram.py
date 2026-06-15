#!/usr/bin/env python3
"""Generate NEW_AIDC architecture diagram spec, prompt, and PNG.

The image backend is intentionally an image2 command template. When it is not
configured, a deterministic local PNG is rendered so downstream PPT generation
still has a usable architecture image.
"""

from __future__ import annotations

import argparse
import json
import math
import os
from pathlib import Path
import re
import shlex
import struct
import subprocess
import sys
import textwrap
import zlib
from dataclasses import dataclass, field
from typing import Any


DEFAULT_WIDTH = 2048
DEFAULT_HEIGHT = 1152
DEFAULT_SIZE = f"{DEFAULT_WIDTH}x{DEFAULT_HEIGHT}"

OCR_CORRECTIONS = {
    "Azure loT Operations": "Azure IoT Operations",
    "Azure lOT Operations": "Azure IoT Operations",
    "Azure LOT Operations": "Azure IoT Operations",
    "Azure IOT Operations": "Azure IoT Operations",
    "Microsoft Security Copilt": "Microsoft Security Copilot",
}

LAYER_LABELS = {
    "device_connectivity": "设备接入与实时消息",
    "streaming": "设备接入与实时消息",
    "data_platform": "数据底座与分析",
    "ai_analytics": "AI 与智能体",
    "copilot_interaction": "AI 与智能体",
    "business_application": "执行闭环与运营",
    "security_operations": "执行闭环与运营",
    "other": "支撑服务",
}

FORBIDDEN_ABSTRACT_NODES = [
    "用户入口层",
    "智能应用层",
    "数据支撑层",
    "安全治理层",
    "业务服务平台",
    "AI 能力中心",
    "数据中台",
    "统一运营平台",
]

SECRET_PATTERNS = [
    re.compile(r"(?i)(api[_-]?key|access[_-]?token|bearer)\s*[:=]\s*[^\s,;]+"),
    re.compile(r"(?i)(connection\s*string)\s*[:=]\s*[^\n]+"),
    re.compile(r"sk-[A-Za-z0-9_-]{16,}"),
]


@dataclass
class ProductEntry:
    display_name: str
    original_name: str
    role: str = ""
    layer: str = "other"
    cards: list[str] = field(default_factory=list)
    source_index: int = 0


@dataclass
class ServiceNode:
    name: str
    layer: str
    aliases: list[str] = field(default_factory=list)
    roles: list[str] = field(default_factory=list)
    cards: list[str] = field(default_factory=list)
    source_indices: list[int] = field(default_factory=list)


@dataclass
class DiagramEdge:
    source: str
    target: str
    data: str
    purpose: str


def project_root() -> Path:
    return Path(__file__).resolve().parents[4]


def parse_args() -> argparse.Namespace:
    root = project_root()
    parser = argparse.ArgumentParser(
        description="Generate architecture spec, prompt, and PNG for Stage 03.1."
    )
    parser.add_argument("--solution", default=str(root / "artifacts/solution.json"))
    parser.add_argument("--cards", default=str(root / "artifacts/cards.json"))
    parser.add_argument(
        "--spec-output", default=str(root / "artifacts/architecture_spec.md")
    )
    parser.add_argument(
        "--prompt-output", default=str(root / "artifacts/architecture_prompt.txt")
    )
    parser.add_argument(
        "--image-output", default=str(root / "artifacts/architecture.png")
    )
    parser.add_argument(
        "--image2-command",
        default=os.environ.get("IMAGE2_COMMAND", ""),
        help="Command template with {prompt_file}, {output_file}, and {size}.",
    )
    parser.add_argument("--size", default=DEFAULT_SIZE)
    parser.add_argument("--image2-timeout", type=int, default=300)
    parser.add_argument("--no-image2", action="store_true")
    return parser.parse_args()


def parse_size(size: str) -> tuple[int, int]:
    try:
        width_text, height_text = size.lower().split("x", 1)
        width = int(width_text)
        height = int(height_text)
        if width <= 0 or height <= 0:
            raise ValueError
        return width, height
    except (AttributeError, ValueError):
        return DEFAULT_WIDTH, DEFAULT_HEIGHT


def read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def redact(value: Any) -> str:
    text = "" if value is None else str(value)
    for pattern in SECRET_PATTERNS:
        text = pattern.sub("[REDACTED]", text)
    return text


def md_escape(value: Any) -> str:
    return redact(value).replace("|", "\\|").replace("\n", "<br>")


def normalize_product_name(name: Any) -> str:
    text = redact(name).strip()
    text = re.sub(r"\s+", " ", text)
    return OCR_CORRECTIONS.get(text, text)


def split_products(value: Any) -> list[str]:
    if isinstance(value, list):
        return [normalize_product_name(v) for v in value if str(v).strip()]
    if not value:
        return []
    parts = re.split(r"[,，;；、/\n]+", str(value))
    return [normalize_product_name(p) for p in parts if p.strip()]


def uniq(items: list[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for item in items:
        key = item.lower()
        if item and key not in seen:
            seen.add(key)
            out.append(item)
    return out


def collect_products(solution: dict[str, Any]) -> list[ProductEntry]:
    products = solution.get("products") or []
    entries: list[ProductEntry] = []

    if isinstance(products, list):
        for index, item in enumerate(products, start=1):
            if isinstance(item, dict):
                original = redact(item.get("name") or item.get("normalized_name") or "")
                display = normalize_product_name(item.get("normalized_name") or original)
                cards = [redact(c) for c in item.get("mapped_card_titles") or []]
                entries.append(
                    ProductEntry(
                        display_name=display,
                        original_name=original,
                        role=redact(item.get("role") or ""),
                        layer=redact(item.get("layer") or "other"),
                        cards=cards,
                        source_index=index,
                    )
                )
            elif str(item).strip():
                original = redact(item)
                entries.append(
                    ProductEntry(
                        display_name=normalize_product_name(original),
                        original_name=original,
                        source_index=index,
                    )
                )

    # Fallback: include products present only in architecture_diagram_brief.
    known = {e.display_name.lower() for e in entries}
    brief_products = (
        solution.get("architecture_diagram_brief", {}).get("products") or []
    )
    for name in brief_products:
        original = redact(name)
        display = normalize_product_name(original)
        key = display.lower()
        if original and key not in known:
            entries.append(
                ProductEntry(
                    display_name=display,
                    original_name=original,
                    source_index=len(entries) + 1,
                )
            )
            known.add(key)

    merged: dict[str, ProductEntry] = {}
    for entry in entries:
        key = entry.display_name.lower()
        if key not in merged:
            merged[key] = entry
            continue
        existing = merged[key]
        existing.original_name = " / ".join(
            uniq([existing.original_name, entry.original_name])
        )
        existing.role = "；".join(uniq([existing.role, entry.role]))
        existing.cards = uniq(existing.cards + entry.cards)
        if existing.layer == "other" and entry.layer != "other":
            existing.layer = entry.layer

    return list(merged.values())


def collect_card_context(solution: dict[str, Any], cards_json: Any) -> list[dict[str, Any]]:
    recognized = solution.get("recognized_cards") or []
    if recognized:
        return [
            {
                "title": redact(card.get("title")),
                "zone": redact(card.get("zone")),
                "category": redact(card.get("category")),
                "products": [normalize_product_name(p) for p in card.get("products", [])],
                "role": redact(card.get("solution_role")),
            }
            for card in recognized
            if isinstance(card, dict)
        ]

    cards = cards_json if isinstance(cards_json, list) else cards_json.get("cards", [])
    return [
        {
            "title": redact(card.get("标题") or card.get("title")),
            "zone": redact(card.get("使用区") or card.get("zone")),
            "category": redact(card.get("分类") or card.get("category")),
            "products": split_products(card.get("产品") or card.get("products")),
            "role": redact(card.get("描述") or card.get("description")),
        }
        for card in cards
        if isinstance(card, dict)
    ]


def layer_map_from_brief(brief: dict[str, Any]) -> dict[str, str]:
    result: dict[str, str] = {}
    for layer in brief.get("layers") or []:
        if not isinstance(layer, dict):
            continue
        layer_name = redact(layer.get("name") or "")
        for raw_name in layer.get("nodes") or []:
            result[normalize_product_name(raw_name)] = layer_name
    return result


def collect_service_nodes(
    product_entries: list[ProductEntry], brief: dict[str, Any]
) -> dict[str, ServiceNode]:
    brief_layers = layer_map_from_brief(brief)
    nodes: dict[str, ServiceNode] = {}
    for entry in product_entries:
        if not entry.display_name:
            continue
        layer = brief_layers.get(entry.display_name) or LAYER_LABELS.get(
            entry.layer, LAYER_LABELS["other"]
        )
        node = nodes.setdefault(entry.display_name, ServiceNode(entry.display_name, layer))
        node.aliases = uniq(node.aliases + [entry.original_name])
        node.roles = uniq(node.roles + ([entry.role] if entry.role else []))
        node.cards = uniq(node.cards + entry.cards)
        node.source_indices = node.source_indices + [entry.source_index]
    return nodes


def build_zones(
    service_nodes: dict[str, ServiceNode], brief: dict[str, Any]
) -> list[dict[str, Any]]:
    zones: list[dict[str, Any]] = []
    assigned: set[str] = set()

    for layer in brief.get("layers") or []:
        if not isinstance(layer, dict):
            continue
        layer_name = redact(layer.get("name") or "支撑服务")
        names: list[str] = []
        for raw_name in layer.get("nodes") or []:
            name = normalize_product_name(raw_name)
            if name in service_nodes and name not in assigned:
                names.append(name)
                assigned.add(name)
        if names:
            zones.append({"name": layer_name, "nodes": names})

    for node in service_nodes.values():
        if node.name in assigned:
            continue
        zone_name = node.layer or "支撑服务"
        match = next((z for z in zones if z["name"] == zone_name), None)
        if not match:
            match = {"name": zone_name, "nodes": []}
            zones.append(match)
        match["nodes"].append(node.name)
        assigned.add(node.name)

    return zones


def endpoint_names(solution: dict[str, Any]) -> list[str]:
    brief = solution.get("architecture_diagram_brief") or {}
    names = ["智能终端用户", "智能终端设备"]
    for name in brief.get("external_systems") or []:
        if name not in names:
            names.append(redact(name))
    return uniq(names)


def add_edge(
    edges: list[DiagramEdge],
    all_nodes: set[str],
    source: str,
    target: str,
    data: str,
    purpose: str,
) -> None:
    source = normalize_product_name(source) if source not in all_nodes else source
    target = normalize_product_name(target) if target not in all_nodes else target
    if source not in all_nodes or target not in all_nodes or source == target:
        return
    key = (source.lower(), target.lower(), data.lower())
    existing = {(e.source.lower(), e.target.lower(), e.data.lower()) for e in edges}
    if key not in existing:
        edges.append(DiagramEdge(source, target, data, purpose))


def build_expanded_edges(
    solution: dict[str, Any], service_nodes: dict[str, ServiceNode]
) -> list[DiagramEdge]:
    endpoints = set(endpoint_names(solution))
    all_nodes = set(service_nodes) | endpoints
    edges: list[DiagramEdge] = []

    planned = [
        ("智能终端用户", "智能终端设备", "语音命令", "用户向智能终端提出请求。"),
        ("智能终端设备", "Azure AI Speech", "音频流", "语音输入转写。"),
        ("Azure AI Speech", "Azure AI Language", "文本与上下文", "识别意图、参数和语言上下文。"),
        ("Azure AI Language", "Azure AI Bot Service", "意图与会话上下文", "进入对话通道和会话管理。"),
        ("Azure AI Bot Service", "Microsoft Copilot Studio", "会话事件", "编排对话流程和动作。"),
        ("Microsoft Copilot Studio", "Azure AI Foundry", "任务与工具调用", "调用模型、智能体和推理链路。"),
        ("Microsoft 365 Copilot", "Agent Service", "业务用户请求", "承载客户服务和决策制定入口。"),
        ("Microsoft 365 Agents SDK", "Agent Service", "自定义 agent 扩展", "扩展任务、插件和业务连接能力。"),
        ("Agent Service", "Azure AI Foundry", "agent 任务", "把业务任务交给 AI 中枢执行。"),
        ("智能终端设备", "EMQX", "MQTT 遥测与事件", "接入设备状态、日志和控制回执。"),
        ("EMQX", "FlowMQ", "实时消息流", "路由设备事件和告警。"),
        ("EMQX", "Azure IoT Operations", "设备连接与边缘事件", "支撑设备运营和控制通道。"),
        ("FlowMQ", "DataLayers", "清洗后的时序事件", "进入设备数据底座。"),
        ("DataLayers", "Microsoft Fabric", "时序数据与分析数据", "进入湖仓和实时分析。"),
        ("Microsoft Fabric", "Azure AI Search", "产品文档、FAQ、故障知识", "构建知识检索索引。"),
        ("Azure AI Search", "Azure AI Foundry", "检索片段", "为 RAG 回答和诊断提供依据。"),
        ("Microsoft Fabric", "Azure Machine Learning", "特征与历史趋势", "训练和部署异常检测模型。"),
        ("Azure Machine Learning", "Azure AI Foundry", "异常结论与评分", "辅助智能体诊断和决策。"),
        ("智能终端设备", "Azure AI Custom Vision", "设备图像或状态截图", "识别视觉类异常。"),
        ("Azure AI Custom Vision", "Azure AI Foundry", "视觉异常结果", "补充诊断上下文。"),
        ("Microsoft Fabric", "Power BI", "运营指标", "展示运营、服务质量和闭环执行指标。"),
        ("Azure AI Foundry", "Azure AI Speech", "回答文本", "把回答转成语音反馈。"),
        ("Azure AI Speech", "智能终端设备", "语音反馈", "向终端用户播报结果。"),
        ("Azure AI Foundry", "Azure Digital Twins", "状态查询与控制意图", "校验设备状态和可执行动作。"),
        ("Azure Digital Twins", "Azure IoT Operations", "目标状态", "进入设备运营执行链路。"),
        ("Azure AI Foundry", "EMQX", "设备控制指令", "发布允许自动执行的终端动作。"),
        ("Azure IoT Operations", "智能终端设备", "执行命令与回执", "完成边缘侧执行闭环。"),
        ("Azure AI Foundry", "Dynamics 365", "工单、告警摘要、处置建议", "把人工处理事项转入业务系统。"),
        ("Dynamics 365", "Microsoft Teams", "协作通知", "通知人工确认和协同处理。"),
        ("EMQX", "Microsoft Sentinel", "接入日志与异常行为", "集中监控设备安全事件。"),
        ("FlowMQ", "Microsoft Sentinel", "告警事件", "进入安全运营链路。"),
        ("Microsoft Sentinel", "Microsoft Security Copilot", "安全告警与调查上下文", "生成安全处置建议。"),
        ("Microsoft Security Copilot", "Microsoft Copilot Studio", "安全响应建议", "让对话式运维流程考虑安全风险。"),
        ("Microsoft Security Copilot", "Azure AI Foundry", "风险上下文", "约束高风险自动化动作。"),
    ]

    for source, target, data, purpose in planned:
        add_edge(edges, all_nodes, source, target, data, purpose)

    return edges


def original_brief_edges(solution: dict[str, Any]) -> list[dict[str, str]]:
    brief = solution.get("architecture_diagram_brief") or {}
    brief_nodes = {
        item.get("id"): item
        for item in brief.get("nodes") or []
        if isinstance(item, dict) and item.get("id")
    }

    def describe_endpoint(raw: str) -> str:
        item = brief_nodes.get(raw)
        if not item:
            return redact(raw)
        products = [normalize_product_name(p) for p in item.get("products") or []]
        label = redact(item.get("label") or raw)
        if products:
            return f"{label} ({', '.join(products)})"
        return label

    result: list[dict[str, str]] = []
    for edge in brief.get("edges") or []:
        if not isinstance(edge, dict):
            continue
        result.append(
            {
                "source": describe_endpoint(redact(edge.get("source"))),
                "target": describe_endpoint(redact(edge.get("target"))),
                "data": redact(edge.get("data_type")),
                "mode": redact(edge.get("protocol_or_integration_mode")),
                "purpose": redact(edge.get("purpose")),
            }
        )
    return result


def normalized_boundaries(solution: dict[str, Any]) -> list[dict[str, Any]]:
    brief = solution.get("architecture_diagram_brief") or {}
    out: list[dict[str, Any]] = []
    for boundary in brief.get("security_and_governance_boundaries") or []:
        if not isinstance(boundary, dict):
            continue
        out.append(
            {
                "name": redact(boundary.get("name")),
                "covers": [normalize_product_name(c) for c in boundary.get("covers") or []],
                "purpose": redact(boundary.get("purpose")),
            }
        )
    return out


def correction_notes(product_entries: list[ProductEntry]) -> list[str]:
    notes: list[str] = []
    for entry in product_entries:
        if entry.original_name and entry.original_name != entry.display_name:
            notes.append(f"{entry.original_name} -> {entry.display_name}")
    return uniq(notes)


def build_spec(
    solution: dict[str, Any],
    cards_context: list[dict[str, Any]],
    product_entries: list[ProductEntry],
    service_nodes: dict[str, ServiceNode],
    zones: list[dict[str, Any]],
    edges: list[DiagramEdge],
    generation_status: str,
    generation_note: str,
    prompt_output: Path,
    image_output: Path,
) -> str:
    brief = solution.get("architecture_diagram_brief") or {}
    lines: list[str] = [
        "# 技术架构图",
        "",
        "## 生成摘要",
        "",
        f"- 方案标题：{md_escape(solution.get('title'))}",
        f"- 业务场景：{md_escape(solution.get('context', {}).get('scenario'))}",
        f"- 图类型：{md_escape(brief.get('diagram_type') or 'end_to_end_product_architecture')}",
        f"- 图像输出：`{md_escape(image_output)}`",
        f"- 提示词输出：`{md_escape(prompt_output)}`",
        f"- 生成模式：{md_escape(generation_status)}",
        f"- 生成说明：{md_escape(generation_note)}",
        "",
        "## 绘图原则",
        "",
        "- 这是技术实现架构图，不是业务流程图或宣传海报。",
        "- 区域背景只用于分组；所有节点必须是具体服务、产品、系统、用户、设备或数据源。",
        "- 使用产品真实名称和技术调用链路，优先保留卡片产品。",
        "- 图片为 16:9 横版，标题为“技术架构图”。",
        "",
        "## 产品条目",
        "",
        "| # | Diagram Label | Original Card Text | Layer | Mapped Cards | Role |",
        "|---|---|---|---|---|---|",
    ]

    for entry in product_entries:
        lines.append(
            "| {idx} | {label} | {original} | {layer} | {cards} | {role} |".format(
                idx=entry.source_index,
                label=md_escape(entry.display_name),
                original=md_escape(entry.original_name),
                layer=md_escape(LAYER_LABELS.get(entry.layer, entry.layer)),
                cards=md_escape(", ".join(entry.cards)),
                role=md_escape(entry.role),
            )
        )

    lines += [
        "",
        "## 去重后的服务节点",
        "",
        "| Node | Background Zone | Aliases / OCR Notes | Card Titles |",
        "|---|---|---|---|",
    ]

    for node in service_nodes.values():
        alias_text = ", ".join(a for a in node.aliases if a and a != node.name)
        lines.append(
            f"| {md_escape(node.name)} | {md_escape(node.layer)} | "
            f"{md_escape(alias_text)} | {md_escape(', '.join(node.cards))} |"
        )

    lines += [
        "",
        "## 背景区域",
        "",
    ]

    for zone in zones:
        lines.append(
            f"- {md_escape(zone['name'])}: {md_escape(', '.join(zone['nodes']))}"
        )

    lines += [
        "",
        "## 展开的技术调用链路",
        "",
        "| Source | Target | Data / Call | Purpose |",
        "|---|---|---|---|",
    ]
    for edge in edges:
        lines.append(
            f"| {md_escape(edge.source)} | {md_escape(edge.target)} | "
            f"{md_escape(edge.data)} | {md_escape(edge.purpose)} |"
        )

    lines += [
        "",
        "## 原始 brief 边",
        "",
        "| Source | Target | Data | Mode | Purpose |",
        "|---|---|---|---|---|",
    ]
    for edge in original_brief_edges(solution):
        lines.append(
            f"| {md_escape(edge['source'])} | {md_escape(edge['target'])} | "
            f"{md_escape(edge['data'])} | {md_escape(edge['mode'])} | "
            f"{md_escape(edge['purpose'])} |"
        )

    lines += [
        "",
        "## 边界与治理",
        "",
        "| Boundary | Covers | Purpose |",
        "|---|---|---|",
    ]
    for boundary in normalized_boundaries(solution):
        lines.append(
            f"| {md_escape(boundary['name'])} | "
            f"{md_escape(', '.join(boundary['covers']))} | "
            f"{md_escape(boundary['purpose'])} |"
        )

    notes = correction_notes(product_entries)
    if notes:
        lines += ["", "## 名称修正记录", ""]
        for note in notes:
            lines.append(f"- {md_escape(note)}")

    lines += [
        "",
        "## 卡片上下文",
        "",
        "| Card | Zone | Category | Products | Role |",
        "|---|---|---|---|---|",
    ]
    for card in cards_context:
        lines.append(
            f"| {md_escape(card['title'])} | {md_escape(card['zone'])} | "
            f"{md_escape(card['category'])} | "
            f"{md_escape(', '.join(card['products']))} | "
            f"{md_escape(card['role'])} |"
        )

    lines += [
        "",
        "## 不画成节点的抽象模块",
        "",
        ", ".join(f"`{item}`" for item in FORBIDDEN_ABSTRACT_NODES),
        "",
        "## 凭据处理",
        "",
        "- 产物只包含方案、产品、链路和绘图说明；不包含凭据值。",
        "",
    ]
    return "\n".join(lines)


def build_prompt(
    solution: dict[str, Any],
    cards_context: list[dict[str, Any]],
    product_entries: list[ProductEntry],
    service_nodes: dict[str, ServiceNode],
    zones: list[dict[str, Any]],
    edges: list[DiagramEdge],
) -> str:
    brief = solution.get("architecture_diagram_brief") or {}
    boundaries = normalized_boundaries(solution)
    notes = correction_notes(product_entries)

    lines: list[str] = [
        "请生成一张 16:9 横版企业级云原生 AI 应用技术架构图。",
        "",
        "图标题必须是：技术架构图",
        "",
        "这不是逻辑架构图，也不是业务流程图。每个可见节点都必须代表明确的技术服务、云服务、产品、系统、用户、设备或数据源。",
        "使用 Microsoft Azure Architecture Diagram 风格：Azure 蓝、白色、浅灰色，服务图标 + 服务名称，清晰箭头，少文字。",
        "产品图标请尽量使用官方 Azure/Microsoft/产品图标风格；若无法精确使用官方图标，用接近的云服务图标或简洁技术图标，但服务名称必须准确。",
        "",
        f"业务场景：{redact(solution.get('context', {}).get('scenario'))}",
        f"方案摘要：{redact(solution.get('summary'))}",
        "",
        "必须画出的具体服务节点（去重后，每个节点画一次）：",
    ]

    for node in service_nodes.values():
        alias_text = ", ".join(a for a in node.aliases if a and a != node.name)
        suffix = f"；原始卡片文字/别名：{alias_text}" if alias_text else ""
        lines.append(f"- {node.name}（区域：{node.layer}{suffix}）")

    lines += [
        "",
        "必须保留的卡片产品条目（用于确保所有卡片产品都被映射进图，不要丢失）：",
    ]
    for entry in product_entries:
        alias = (
            f"；原始文字：{entry.original_name}"
            if entry.original_name != entry.display_name
            else ""
        )
        cards = f"；卡片：{', '.join(entry.cards)}" if entry.cards else ""
        lines.append(f"- {entry.display_name}{alias}{cards}")

    if notes:
        lines += ["", "名称/OCR 修正必须体现在图例或小注中："]
        for note in notes:
            lines.append(f"- {note}")

    lines += [
        "",
        "浅色背景区域（只能作为分组背景，不能画成服务节点）：",
    ]
    for zone in zones:
        lines.append(f"- {zone['name']}: {', '.join(zone['nodes'])}")

    lines += [
        "",
        "请按从左到右的技术调用链路布局：用户/终端 -> 语音与设备接入 -> 消息流与数据底座 -> AI/智能体 -> 执行闭环与安全运维。",
        "",
        "真实技术调用与数据流箭头如下，必须用箭头表现：",
    ]
    for edge in edges:
        lines.append(
            f"- {edge.source} -> {edge.target}: {edge.data}；{edge.purpose}"
        )

    original_edges = original_brief_edges(solution)
    if original_edges:
        lines += [
            "",
            "原始 architecture_diagram_brief 边用于补充语义，必要时可作为箭头标签依据：",
        ]
        for edge in original_edges:
            lines.append(
                f"- {edge['source']} -> {edge['target']}: {edge['data']} / {edge['mode']}"
            )

    if boundaries:
        lines += ["", "安全、治理、运维边界用浅色虚线或细边框表示："]
        for boundary in boundaries:
            lines.append(
                f"- {boundary['name']} covers {', '.join(boundary['covers'])}: {boundary['purpose']}"
            )

    if cards_context:
        lines += ["", "卡片到产品上下文（不要把卡片标题画成抽象模块，只用于理解服务角色）："]
        for card in cards_context:
            products = ", ".join(card["products"])
            lines.append(
                f"- {card['title']} / {card['zone']} / {card['category']}: {products}"
            )

    lines += [
        "",
        "禁止事项：",
    ]
    for item in FORBIDDEN_ABSTRACT_NODES:
        lines.append(f"- 不要画“{item}”这种抽象模块。")
    lines += [
        "- 不要生成宣传海报风格。",
        "- 不要生成概念图、业务蓝图或只有抽象层级的流程图。",
        "- 不要使用大段文字说明。",
        "- 不要发明未列出的服务。",
        "- 不要把背景区域名当作节点。",
        "",
        "最终图像应该适合直接放入企业汇报 PPT，重点体现云服务之间的调用、数据流、部署关系和安全边界。",
    ]

    return "\n".join(redact(line) for line in lines)


def load_font(size: int):
    from PIL import ImageFont

    candidates = [
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Light.ttc",
        "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
        "/Library/Fonts/Arial Unicode.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


def text_width(draw: Any, text: str, font: Any) -> float:
    try:
        return draw.textlength(text, font=font)
    except Exception:
        return float(len(text) * 8)


def wrap_for_box(draw: Any, text: str, font: Any, max_width: int) -> list[str]:
    if not text:
        return [""]
    words = text.split(" ")
    if len(words) == 1:
        lines: list[str] = []
        current = ""
        for char in text:
            test = current + char
            if current and text_width(draw, test, font) > max_width:
                lines.append(current)
                current = char
            else:
                current = test
        if current:
            lines.append(current)
        return lines[:2]

    lines = []
    current = ""
    for word in words:
        test = word if not current else f"{current} {word}"
        if current and text_width(draw, test, font) > max_width:
            lines.append(current)
            current = word
        else:
            current = test
    if current:
        lines.append(current)
    return lines[:2]


def node_color(name: str) -> tuple[int, int, int]:
    if name.startswith("Azure"):
        return (0, 120, 212)
    if name.startswith("Microsoft"):
        return (16, 124, 16)
    if name in {"EMQX", "FlowMQ"}:
        return (91, 45, 145)
    if name in {"DataLayers", "Microsoft Fabric", "Power BI"}:
        return (0, 153, 166)
    if name in {"智能终端用户", "智能终端设备"}:
        return (80, 80, 80)
    return (60, 100, 170)


def initials(name: str) -> str:
    skip = {"Azure", "Microsoft", "AI", "365"}
    parts = [p for p in re.split(r"[\s/-]+", name) if p and p not in skip]
    if not parts:
        parts = re.split(r"[\s/-]+", name)
    return "".join(p[0] for p in parts[:3]).upper()


def draw_arrow(draw: Any, start: tuple[float, float], end: tuple[float, float]) -> None:
    sx, sy = start
    ex, ey = end
    color = (95, 111, 128)
    draw.line((sx, sy, ex, ey), fill=color, width=3)
    angle = math.atan2(ey - sy, ex - sx)
    size = 10
    p1 = (ex - size * math.cos(angle - math.pi / 6), ey - size * math.sin(angle - math.pi / 6))
    p2 = (ex - size * math.cos(angle + math.pi / 6), ey - size * math.sin(angle + math.pi / 6))
    draw.polygon([end, p1, p2], fill=color)


def render_fallback_png(
    image_output: Path,
    solution: dict[str, Any],
    zones: list[dict[str, Any]],
    service_nodes: dict[str, ServiceNode],
    edges: list[DiagramEdge],
    size: str = DEFAULT_SIZE,
) -> str:
    width, height = parse_size(size)
    try:
        from PIL import Image, ImageDraw
    except Exception as exc:
        write_minimal_png(image_output, width, height)
        return f"Pillow unavailable; wrote minimal PNG fallback ({exc})."

    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    title_font = load_font(42)
    zone_font = load_font(25)
    node_font = load_font(20)
    small_font = load_font(15)
    icon_font = load_font(16)

    draw.rectangle((0, 0, width, 76), fill=(245, 248, 252))
    draw.text((64, 21), "技术架构图", fill=(24, 40, 56), font=title_font)
    scenario = redact(solution.get("context", {}).get("scenario") or solution.get("title") or "")
    draw.text((360, 34), scenario[:80], fill=(82, 97, 112), font=small_font)

    if not zones:
        zones = [{"name": "技术服务", "nodes": list(service_nodes)}]

    first_zone = zones[0]["name"] if zones else "用户与终端"
    endpoint_items = ["智能终端用户", "智能终端设备"]
    zone_items: list[tuple[dict[str, Any], list[str]]] = []
    for idx, zone in enumerate(zones):
        items = list(zone["nodes"])
        if idx == 0:
            items = endpoint_items + items
        zone_items.append((zone, items))

    margin_x = 48
    top = 104
    bottom = 1030
    gap = 18
    count = len(zone_items)
    col_w = (width - margin_x * 2 - gap * (count - 1)) / max(count, 1)
    rects: dict[str, tuple[float, float, float, float]] = {}

    for idx, (zone, items) in enumerate(zone_items):
        x1 = margin_x + idx * (col_w + gap)
        x2 = x1 + col_w
        draw.rounded_rectangle(
            (x1, top, x2, bottom),
            radius=18,
            fill=(248, 250, 253),
            outline=(214, 224, 235),
            width=2,
        )
        draw.text((x1 + 20, top + 18), zone["name"], fill=(35, 55, 75), font=zone_font)
        available = bottom - top - 86
        item_count = max(len(items), 1)
        node_h = min(64, max(42, int((available - 10 * (item_count - 1)) / item_count)))
        y = top + 66
        for item in items:
            rect = (x1 + 18, y, x2 - 18, y + node_h)
            rects[item] = rect
            y += node_h + 10

    # Edges behind nodes.
    for edge in edges:
        if edge.source not in rects or edge.target not in rects:
            continue
        sx1, sy1, sx2, sy2 = rects[edge.source]
        tx1, ty1, tx2, ty2 = rects[edge.target]
        if sx2 <= tx1:
            start = (sx2, (sy1 + sy2) / 2)
            end = (tx1, (ty1 + ty2) / 2)
        elif tx2 <= sx1:
            start = (sx1, (sy1 + sy2) / 2)
            end = (tx2, (ty1 + ty2) / 2)
        else:
            start = ((sx1 + sx2) / 2, sy2)
            end = ((tx1 + tx2) / 2, ty1)
        draw_arrow(draw, start, end)

    for name, rect in rects.items():
        x1, y1, x2, y2 = rect
        color = node_color(name)
        draw.rounded_rectangle(
            rect,
            radius=8,
            fill=(255, 255, 255),
            outline=(185, 199, 214),
            width=2,
        )
        icon = (x1 + 10, y1 + 10, x1 + 42, y1 + 42)
        draw.rounded_rectangle(icon, radius=6, fill=color)
        icon_text = initials(name)[:3]
        draw.text((x1 + 16, y1 + 17), icon_text, fill="white", font=icon_font)
        label_lines = wrap_for_box(draw, name, node_font, int(x2 - x1 - 64))
        text_y = y1 + 10
        for line in label_lines:
            draw.text((x1 + 52, text_y), line, fill=(26, 38, 52), font=node_font)
            text_y += 23

    notes = correction_notes(
        [
            ProductEntry(
                display_name=node.name,
                original_name=alias,
                source_index=0,
            )
            for node in service_nodes.values()
            for alias in node.aliases
            if alias != node.name
        ]
    )
    if notes:
        note = "名称修正: " + "；".join(notes[:4])
        draw.text((64, height - 34), note, fill=(83, 94, 108), font=small_font)

    ensure_parent(image_output)
    image.save(image_output, format="PNG")
    return "image2 not used; rendered deterministic local PNG fallback."


def write_minimal_png(
    path: Path, width: int = DEFAULT_WIDTH, height: int = DEFAULT_HEIGHT
) -> None:
    ensure_parent(path)
    row = b"\x00" + bytes([245, 248, 252]) * width
    raw = row * height

    def chunk(tag: bytes, data: bytes) -> bytes:
        return (
            struct.pack(">I", len(data))
            + tag
            + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    path.write_bytes(png)


def run_image2_or_fallback(
    args: argparse.Namespace,
    solution: dict[str, Any],
    zones: list[dict[str, Any]],
    service_nodes: dict[str, ServiceNode],
    edges: list[DiagramEdge],
    prompt_output: Path,
    image_output: Path,
) -> tuple[str, str]:
    if args.no_image2:
        note = render_fallback_png(
            image_output, solution, zones, service_nodes, edges, args.size
        )
        return "fallback", note

    command_template = (args.image2_command or "").strip()
    if not command_template:
        note = render_fallback_png(
            image_output, solution, zones, service_nodes, edges, args.size
        )
        return "fallback", "IMAGE2_COMMAND not configured. " + note

    try:
        command = command_template.format(
            prompt_file=str(prompt_output),
            output_file=str(image_output),
            size=args.size,
        )
    except KeyError as exc:
        note = render_fallback_png(
            image_output, solution, zones, service_nodes, edges, args.size
        )
        return "fallback", f"image2 command template missing placeholder {exc}. {note}"

    try:
        ensure_parent(image_output)
        completed = subprocess.run(
            shlex.split(command),
            cwd=str(project_root()),
            text=True,
            capture_output=True,
            timeout=args.image2_timeout,
            check=False,
        )
    except Exception as exc:
        note = render_fallback_png(
            image_output, solution, zones, service_nodes, edges, args.size
        )
        return "fallback", f"image2 command failed before completion: {exc}. {note}"

    if completed.returncode == 0 and image_output.exists() and image_output.stat().st_size > 1024:
        return "image2", "image2 command completed and produced a non-empty PNG target."

    note = render_fallback_png(
        image_output, solution, zones, service_nodes, edges, args.size
    )
    return (
        "fallback",
        f"image2 returned code {completed.returncode} or empty output. {note}",
    )


def main() -> int:
    args = parse_args()
    solution_path = Path(args.solution).resolve()
    cards_path = Path(args.cards).resolve()
    spec_output = Path(args.spec_output).resolve()
    prompt_output = Path(args.prompt_output).resolve()
    image_output = Path(args.image_output).resolve()

    solution = read_json(solution_path)
    cards_json = read_json(cards_path)
    brief = solution.get("architecture_diagram_brief") or {}

    product_entries = collect_products(solution)
    cards_context = collect_card_context(solution, cards_json)
    service_nodes = collect_service_nodes(product_entries, brief)
    zones = build_zones(service_nodes, brief)
    edges = build_expanded_edges(solution, service_nodes)

    prompt = build_prompt(
        solution,
        cards_context,
        product_entries,
        service_nodes,
        zones,
        edges,
    )
    ensure_parent(prompt_output)
    prompt_output.write_text(prompt, encoding="utf-8")

    generation_status, generation_note = run_image2_or_fallback(
        args,
        solution,
        zones,
        service_nodes,
        edges,
        prompt_output,
        image_output,
    )

    spec = build_spec(
        solution,
        cards_context,
        product_entries,
        service_nodes,
        zones,
        edges,
        generation_status,
        generation_note,
        prompt_output,
        image_output,
    )
    ensure_parent(spec_output)
    spec_output.write_text(spec, encoding="utf-8")

    summary = {
        "spec": str(spec_output),
        "prompt": str(prompt_output),
        "image": str(image_output),
        "mode": generation_status,
        "product_entries": len(product_entries),
        "service_nodes": len(service_nodes),
        "expanded_edges": len(edges),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
