#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review.

Writes one Yelp-style review, in a dog's voice, to /output/entry.txt.
Deterministic: the same text on every run.
"""
import os

REVIEW = (
    "Floor cheese: \u2605\u2605\u2605\u2605\u2605, inhaled in three seconds flat. "
    "The human who 'cleaned it up' first: zero stars \u2014 "
    "formal complaint filed with the cat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
