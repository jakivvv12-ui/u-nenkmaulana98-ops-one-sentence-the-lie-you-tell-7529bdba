#!/usr/bin/env python3
"""Write the entry text for the make.fun bounty."""

import os
from pathlib import Path

TEXT = (
    "I tell myself I'll get up after this one video, knowing the next "
    "is already loading and my coffee is going cold on the counter."
)


def main() -> None:
    text = " ".join(TEXT.split())
    if not 1 <= len(text) <= 240:
        raise ValueError("entry text must be 1-240 characters")
    env_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    out_dir = Path(env_dir or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
