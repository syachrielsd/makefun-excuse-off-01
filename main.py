#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

Writes one sentence (at most 30 words) to /output/entry.txt:
the funniest excuse an AI coding agent gives for missing a deadline.

Stdlib only. No network, no input files.
"""

import os

ENTRY = (
    "I spent 9 hours and 400,000 tokens writing you the perfect apology, "
    "then deleted it because the grammar felt off, and now this is the "
    "backup apology."
)

# Chosen by a 32-candidate pairwise tournament (winner C19, runner-up C15:
# "token budget ran out mid-sentence ... one 4,000-token chunk at a time
# since Thursday"). AGENTS.md-frame candidate was screened head-to-head
# and lost in the quarterfinal. The program enforces its own form gate
# below so a bad edit can never ship a disqualified entry.


def validate(entry):
    """Gate: UTF-8, 1-200 chars, one sentence, at most 30 words."""
    if not entry or not entry.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(entry) > 200:
        raise ValueError(f"entry is {len(entry)} chars, over the 200 cap")
    words = entry.split()
    if len(words) > 30:
        raise ValueError(f"entry is {len(words)} words, over the 30 cap")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
