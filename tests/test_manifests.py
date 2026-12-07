#!/usr/bin/env python3
"""Host manifests match the fields those hosts actually accept."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    cursor = json.loads((ROOT / ".cursor-plugin" / "plugin.json").read_text())
    author = cursor.get("author") or {}
    extra = set(author) - {"name", "email"}
    if extra:
        raise SystemExit(f"Cursor author has unsupported fields: {sorted(extra)}")
    codex = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text())
    prompt = (codex.get("interface") or {}).get("defaultPrompt")
    if not isinstance(prompt, list) or not prompt or not all(isinstance(item, str) for item in prompt):
        raise SystemExit(f"Codex defaultPrompt must be a list of strings, got {prompt!r}")
    print("ok: host manifests match Cursor and Codex field shapes")


if __name__ == "__main__":
    main()
