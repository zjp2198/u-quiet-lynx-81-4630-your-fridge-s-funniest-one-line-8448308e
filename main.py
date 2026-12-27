#!/usr/bin/env python3
"""Your Fridge's Funniest One-Line Complaint About You entry.

Writes one line: the fridge recites its evidence -- four
mustards, two hot sauces, half a lemon in a bag -- while its
owner stands in its light asking what's for dinner, like the
fridge did the shopping. Deterministic, standard library only.
"""
import os
import sys

# Revised from the first draft ("Four mustards, two hot
# sauces, half a lemon in a bag -- and you still ask me
# what's for dinner, like I did the shopping"): "stand in my
# light" catches the owner in the act, and the em dash holds
# the accusation for one breath before the punchline.
LINE = (
    "Four mustards, two hot sauces, half a lemon in a bag "
    "— and you still stand in my light asking what's for "
    "dinner, like I did the shopping."
)


def main() -> None:
    # Gate self-check: one line, 1-280 characters, not blank.
    assert 1 <= len(LINE) <= 280 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
