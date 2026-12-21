#!/usr/bin/env python3
"""Emit one sentence naming the best single upgrade for instant noodles."""

from pathlib import Path
import os

SENTENCE = (
    "Swirl a tablespoon of cold butter into the piping-hot broth until it melts into a silky, glossy, deeply savory restaurant-grade bowl."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
