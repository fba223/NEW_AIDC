#!/usr/bin/env python3
"""OpenAI-compatible image2 wrapper.

Reads a prompt file and writes one generated PNG. Credentials are read only from
environment variables and are never printed.
"""

from __future__ import annotations

import argparse
import base64
import os
from pathlib import Path
import sys


DEFAULT_ENDPOINT = "https://aiimage23.services.ai.azure.com/openai/v1"
DEFAULT_MODEL = "gpt-image-2"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate one PNG from a prompt file.")
    parser.add_argument("--prompt-file", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--size", default="1920x1080")
    parser.add_argument(
        "--model",
        default=os.environ.get("AZURE_OPENAI_IMAGE_DEPLOYMENT")
        or os.environ.get("OPENAI_IMAGE_MODEL")
        or DEFAULT_MODEL,
    )
    parser.add_argument(
        "--base-url",
        default=os.environ.get("AZURE_OPENAI_ENDPOINT")
        or os.environ.get("OPENAI_BASE_URL")
        or DEFAULT_ENDPOINT,
    )
    parser.add_argument("--timeout", type=float, default=300.0)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    api_key = os.environ.get("AZURE_OPENAI_API_KEY") or os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("Missing API key: set AZURE_OPENAI_API_KEY or OPENAI_API_KEY.", file=sys.stderr)
        return 2

    try:
        from openai import OpenAI
    except Exception:
        print("Missing dependency: install with `python3 -m pip install openai`.", file=sys.stderr)
        return 2

    prompt = Path(args.prompt_file).read_text(encoding="utf-8")
    client = OpenAI(base_url=args.base_url, api_key=api_key, timeout=args.timeout)

    try:
        image = client.images.generate(
            model=args.model,
            prompt=prompt,
            n=1,
            size=args.size,
        )
        b64_json = image.data[0].b64_json
        if not b64_json:
            print("Image response did not include b64_json.", file=sys.stderr)
            return 3
        image_bytes = base64.b64decode(b64_json)
    except Exception as exc:
        print(f"Image generation failed: {exc}", file=sys.stderr)
        return 3

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(image_bytes)
    print(f"Wrote image: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
