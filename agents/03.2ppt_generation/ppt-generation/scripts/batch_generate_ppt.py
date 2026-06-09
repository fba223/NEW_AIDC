#!/usr/bin/env python3
"""Batch-generate AIDC PPT decks for scenario artifact directories."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate PPT decks for all scenario-* artifact folders under a run directory.")
    parser.add_argument("--run-dir", required=True)
    parser.add_argument("--rebuild-deck-spec", action="store_true")
    parser.add_argument("--python", default=sys.executable)
    parser.add_argument("--node", default="node")
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    run_dir = Path(args.run_dir).resolve()
    scenarios = sorted(path for path in run_dir.glob("scenario-*") if (path / "artifacts").is_dir())
    results = []
    for scenario_dir in scenarios:
        artifacts_dir = scenario_dir / "artifacts"
        required = ["cards.json", "solution.json", "architecture.png"]
        missing = [name for name in required if not (artifacts_dir / name).exists()]
        if missing:
            results.append({"scenario": scenario_dir.name, "status": "SKIP", "missing": missing})
            continue
        cmd = [
            args.python,
            str(script_dir / "generate_ppt.py"),
            "--artifacts-dir",
            str(artifacts_dir),
            "--node",
            args.node,
        ]
        if args.rebuild_deck_spec:
            cmd.append("--rebuild-deck-spec")
        print(f"## {scenario_dir.name}")
        print("+ " + " ".join(cmd))
        proc = subprocess.run(cmd)
        report_path = artifacts_dir / "deck_qa_report.json"
        report = {}
        if report_path.exists():
            report = json.loads(report_path.read_text(encoding="utf-8"))
        results.append(
            {
                "scenario": scenario_dir.name,
                "status": report.get("status", "FAIL" if proc.returncode else "PASS"),
                "returncode": proc.returncode,
                "warnings": report.get("warnings", []),
                "failures": report.get("failures", []),
                "deck": str(artifacts_dir / "deck.pptx"),
                "deck_spec": str(artifacts_dir / "deck_spec.json"),
            }
        )
    summary = {
        "run_dir": str(run_dir),
        "total": len(results),
        "pass": sum(1 for item in results if item["status"] == "PASS"),
        "skip": sum(1 for item in results if item["status"] == "SKIP"),
        "fail": sum(1 for item in results if item["status"] not in ("PASS", "SKIP")),
        "results": results,
    }
    output = run_dir / "ppt_generation_batch_report.json"
    write_json(output, summary)
    print(f"batch report written: {output}")
    print(f"PASS {summary['pass']}/{summary['total']} | SKIP {summary['skip']} | FAIL {summary['fail']}")
    return 0 if summary["fail"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
