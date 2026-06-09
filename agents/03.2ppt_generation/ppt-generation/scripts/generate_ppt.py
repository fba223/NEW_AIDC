#!/usr/bin/env python3
"""Run the AIDC Stage 03.2 planner -> renderer -> QA pipeline."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


def run(cmd: list[str], cwd: Path | None = None) -> None:
    print("+ " + " ".join(cmd))
    subprocess.run(cmd, cwd=str(cwd) if cwd else None, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate deck_spec.json, deck_outline.md, deck.pptx, and QA report.")
    parser.add_argument("--artifacts-dir", required=True)
    parser.add_argument("--rebuild-deck-spec", action="store_true", help="Rebuild deck_spec.json even if it already exists.")
    parser.add_argument("--node", default=os.environ.get("NODE", "node"))
    parser.add_argument("--python", default=sys.executable)
    parser.add_argument("--skip-render", action="store_true")
    parser.add_argument("--skip-qa", action="store_true")
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    artifacts_dir = Path(args.artifacts_dir).resolve()
    deck_spec = artifacts_dir / "deck_spec.json"
    deck = artifacts_dir / "deck.pptx"
    outline = artifacts_dir / "deck_outline.md"
    report = artifacts_dir / "deck_qa_report.json"

    if args.rebuild_deck_spec or not deck_spec.exists():
        run([args.python, str(script_dir / "build_deck_spec.py"), "--artifacts-dir", str(artifacts_dir), "--output", str(deck_spec)])
    else:
        print(f"using existing deck_spec: {deck_spec}")

    if not args.skip_render:
        run([args.node, str(script_dir / "render_deck.js"), "--deck-spec", str(deck_spec), "--output", str(deck), "--outline", str(outline)])

    if not args.skip_qa:
        run([args.python, str(script_dir / "validate_deck.py"), "--artifacts-dir", str(artifacts_dir), "--deck-spec", str(deck_spec), "--pptx", str(deck), "--report", str(report)])

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
