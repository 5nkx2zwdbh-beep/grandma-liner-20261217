#!/usr/bin/env python3
"""Grandma's funniest one-liner, at most 120 characters. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = 'Your cousin bought a house. Anyway, here is a blurry photo of my thumb and a soup recipe. Love, Grandma'


def main():
    assert len(TEXT) <= 120 and chr(10) not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
