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

# The review, built from its parts so the joke's structure stays visible:
# the setup (every dog already rated this hydrant five stars), the
# punchline (the reviewer leaves a review of his own, by marking), and
# the stars, which are the premise rather than the verdict.
SETUP = "This hydrant smells like every dog in the neighborhood left a five-star review, "
PUNCHLINE = "so I left mine too. "
STARS = "\u2605\u2605\u2605\u2605\u2605"


def build_review() -> str:
    """Assemble the review from its parts and return it."""
    return SETUP + PUNCHLINE + STARS


def validate(text: str) -> str:
    """Enforce the gate (one line, 1-200 chars, non-blank) and return text."""
    if not text.strip():
        raise ValueError("review must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"review must be 1-200 characters, got {len(text)}")
    return text


def main() -> None:
    try:
        review = validate(build_review())
    except ValueError as exc:
        print(f"invalid review: {exc}", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(review)


if __name__ == "__main__":
    main()
