#!/usr/bin/env python3
"""make.fun bounty entry: One-Line Office Joke Laugh-Off.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network calls, deterministic output.
One line, 192 characters, within the 200-character gate.
"""
import os
from pathlib import Path

ENTRY = "I spent three hours pretending to take meeting minutes while refreshing market trends instead of drafting my OKR report, and now my boss wants the key takeaways I definitely didn't write down."


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
