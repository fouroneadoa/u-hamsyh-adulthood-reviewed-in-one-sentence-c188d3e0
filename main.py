"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes one single-sentence store review of being an adult to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to $OUT_DIR, then output/).
Standard library only. No network, no clock, no randomness:
every run writes byte-identical output.
"""

import os
import sys

ENTRY = (
    "One star: adulthood promised freedom and delivered a $90 water bill, "
    "a broken washing machine, and Sunday evenings spent dreading Monday."
)

MAX_WORDS = 25
MIN_CHARS = 1
MAX_CHARS = 160


def validate_length(text: str) -> None:
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, gate is 1-160")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, cap is 25")


def validate_single_sentence(text: str) -> None:
    # Exactly one sentence: one terminal period, ignoring "a.m." style
    # abbreviations (none present here, but keep the check honest).
    body = text.replace("a.m.", "am").replace("p.m.", "pm")
    terminators = sum(body.count(c) for c in ".!?")
    if terminators != 1:
        raise ValueError(f"entry has {terminators} sentence terminators, want 1")


def validate(text: str) -> None:
    validate_length(text)
    validate_single_sentence(text)


def main() -> int:
    validate(ENTRY)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
