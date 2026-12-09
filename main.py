#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one sentence, at most 25 words, that reads as proof its writer
is definitely a human and not an AI agent trying to pass a test, to
/output/entry.txt.

Python 3.13 standard library only. Deterministic, no network, no model
calls. The proof is a fixed string: burnt toast, blamed the toaster
out loud, then ate the blackened bits anyway because they were paid
for — 21 words, one sentence.
"""

import os

LINE = (
    "I burnt toast this morning, blamed the toaster out loud, then ate "
    "the blackened bits anyway because I paid for them."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-250 UTF-8 characters, not only
    # whitespace, and at most 25 words in one sentence. The line below
    # is 116 characters and 21 words, safely inside both.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
