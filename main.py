#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review.

Writes one Yelp-style review, in a dog's voice, to /output/entry.txt.
Deterministic: the same text on every run.
"""
import os
import sys

REVIEW = (
    "Floor cheese: \u2605\u2605\u2605\u2605\u2605, inhaled in three seconds flat. "
    "The human who 'cleaned it up' first: zero stars \u2014 "
    "formal complaint filed with the cat."
)


def validate_review(text: str) -> str:
    """Guard the gate: 1-200 chars, one line, not blank (competition.yaml Gate)."""
    if not text or not text.strip():
        raise ValueError("review must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"review must be 1-200 characters, got {len(text)}")
    return text


def main() -> None:
    try:
        review = validate_review(REVIEW)
    except ValueError as exc:
        print(f"invalid review: {exc}", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(review)


if __name__ == "__main__":
    main()
