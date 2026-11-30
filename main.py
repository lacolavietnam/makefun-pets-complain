#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun program/v1 entry.

Writes one line, in a cat's voice, to /output/entry.txt: a very
specific grievance about a human who watches videos of other cats
while an actual cat sits beside her, unwatched.
"""

from pathlib import Path

ENTRY = (
    "She watches videos of other cats on a glowing rectangle while I, "
    "an actual cat, sit right beside her, completely unwatched."
)

OUTPUT_PATH = Path("/output/entry.txt")

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140


def check_gate(text: str) -> None:
    """Fail loudly if the entry would fail the competition's gate:
    UTF-8 text of 1 to 140 characters, not only white space."""
    assert GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS, (
        f"entry is {len(text)} characters, gate wants "
        f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only white space"


def main() -> None:
    check_gate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
