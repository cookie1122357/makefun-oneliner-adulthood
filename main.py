"""Adulthood, Reviewed in One Sentence.

Writes a single one-star product review of being an adult to entry.txt.
The entry is a fixed string: a plain-text, single-line review of at most
25 words and 160 characters, in the voice of a disappointed online buyer.
"""

import os

ENTRY = "★★☆☆☆ Would not recommend. Arrived with no manual, runs entirely on bills, and the warranty expired the day I turned 18."

LIMIT = 160
WORD_LIMIT = 25


def run() -> None:
    """Validate the entry against the competition caps and write it out."""
    assert 1 <= len(ENTRY) <= LIMIT, (
        f"entry is {len(ENTRY)} characters, but the gate allows only 1-{LIMIT}"
    )
    words = ENTRY.split()
    assert len(words) <= WORD_LIMIT, (
        f"entry is {len(words)} words, but the competition caps it at {WORD_LIMIT}"
    )
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    run()
