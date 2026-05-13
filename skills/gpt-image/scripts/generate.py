#!/usr/bin/env python3
"""Small GPT Image API helper for this local skill.

This helper intentionally stays minimal. It calls the OpenAI-compatible
images generation endpoint and writes the returned image to disk.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import sys
from pathlib import Path
from urllib import request, error


def load_env_file(path: Path) -> None:
    """Load KEY=VALUE lines without overriding already-set environment vars."""
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


def main() -> int:
    home = Path.home()
    load_env_file(home / ".codex" / "gpt-image.env")
    load_env_file(Path(__file__).resolve().parents[1] / ".env")

    parser = argparse.ArgumentParser(description="Generate an image with an OpenAI-compatible image API.")
    prompt_group = parser.add_mutually_exclusive_group(required=True)
    prompt_group.add_argument("--prompt", help="Image prompt.")
    prompt_group.add_argument("--prompt-file", help="Path to a UTF-8 text file containing the image prompt.")
    parser.add_argument("--output", required=True, help="Output image path, usually .png.")
    parser.add_argument("--model", default=os.environ.get("GPT_IMAGE_MODEL", "gpt-image-2"), help="Image model name.")
    parser.add_argument("--size", default="1536x864", help="Image size, e.g. 1536x864 or 1024x1024.")
    parser.add_argument("--quality", default=None, help="Optional quality value supported by your provider.")
    parser.add_argument("--base-url", default=os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1"))
    parser.add_argument("--api-key", default=os.environ.get("OPENAI_API_KEY"))
    parser.add_argument("--print-config", action="store_true", help="Print effective non-secret config and exit.")
    args = parser.parse_args()

    if args.print_config:
        print(f"model={args.model}")
        print(f"size={args.size}")
        print(f"base_url={args.base_url}")
        print(f"api_key={'set' if args.api_key else 'missing'}")
        return 0

    if not args.api_key:
        print("OPENAI_API_KEY is not set. Export it locally or pass --api-key.", file=sys.stderr)
        return 2

    endpoint = args.base_url.rstrip("/") + "/images/generations"
    prompt = args.prompt
    if args.prompt_file:
        prompt = Path(args.prompt_file).expanduser().read_text(encoding="utf-8")

    payload = {
        "model": args.model,
        "prompt": prompt,
        "size": args.size,
        "n": 1,
    }
    if args.quality:
        payload["quality"] = args.quality

    req = request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {args.api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with request.urlopen(req, timeout=300) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")
        print(f"HTTP {exc.code}: {body}", file=sys.stderr)
        return 1
    except Exception as exc:
        print(f"Request failed: {exc}", file=sys.stderr)
        return 1

    item = data.get("data", [{}])[0]
    out = Path(args.output).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)

    if item.get("b64_json"):
        out.write_bytes(base64.b64decode(item["b64_json"]))
    elif item.get("url"):
        with request.urlopen(item["url"], timeout=300) as img_resp:
            out.write_bytes(img_resp.read())
    else:
        print("No image data found in response.", file=sys.stderr)
        print(json.dumps(data, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1

    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
