#!/usr/bin/env python3
"""Grandma's Funniest One-Liner.

Brief: a single line of at most 120 characters, the funniest
message a grandma would send - her voice, one read, fresh.
Hand-written 2026-12-17; length verified locally (103 chars).
"""
import os
from pathlib import Path

TEXT = (
    "Your cousin bought a house. Anyway, here is a blurry photo "
    "of my thumb and a soup recipe. Love, Grandma"
)


def main():
    assert len(TEXT) <= 120, len(TEXT)
    assert "\n" not in TEXT
    assert TEXT.endswith("Grandma")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # love, Grandma


if __name__ == "__main__":
    main()
