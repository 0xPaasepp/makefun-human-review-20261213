#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins (make.fun entry).

Writes one Yelp-style review line about being human to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output). Gate: 1-180 UTF-8 characters,
one line. Pure standard library, deterministic.
"""

import os

REVIEW_LINE = (
    "★★☆☆☆ Great graphics, but the tutorial never ends: back pain "
    "unlocks at 25, sleep is paid DLC, and the save button is just "
    "lying down and hoping."
)


def write_entry(review: str) -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(review)


def main() -> None:
    assert 1 <= len(REVIEW_LINE) <= 180, (
        f"line is {len(REVIEW_LINE)} chars, gate is 1-180"
    )
    assert REVIEW_LINE.strip() and "\n" not in REVIEW_LINE, (
        "entry must be one non-blank line"
    )
    write_entry(REVIEW_LINE)
    print(REVIEW_LINE)


if __name__ == "__main__":
    main()
