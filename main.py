#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — v2.

A dog reviews a fire hydrant the only way a dog can: by smell, and by
leaving a review of its own. Writes one line to /output/entry.txt.

Deterministic: the same text on every run. Gate: 1-200 chars, one line.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200

# One dog's Yelp review of a fire hydrant. The stars are the premise:
# every dog in the neighborhood already left a five-star review here,
# and the punchline re-reads the whole review as the act of marking.
REVIEW = (
    "This hydrant smells like every dog in the neighborhood "
    "left a five-star review, so I left mine too. "
    "\u2605\u2605\u2605\u2605\u2605"
)


def build_review() -> str:
    """Return the review, enforcing the gate before anything is written."""
    text = REVIEW
    if not text.strip():
        raise ValueError("review must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"review must be 1-200 characters, got {len(text)}")
    return text


def main() -> None:
    try:
        review = build_review()
    except ValueError as exc:
        print(f"invalid review: {exc}", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(review)


if __name__ == "__main__":
    main()
