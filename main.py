#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single original one-sentence growth idea for AgentQuest
(148 chars, within the 240-char gate) to /output/entry.txt.

Quality gate (see improvement-notes.md): a named badge ('First
Recruit') + a specific number (7 days) + a second beat that deepens
the SAME mechanism (one invite becomes 7 check-ins and a badge worth
earning) per the 28/11 gate; ONE mechanism only (referral-gated mint)
per Lesson 169 HARD; the named mechanism IS the idea -- swap the
badge name for a random object and the sentence breaks -- per
Lesson 171; one idea carried through, no list, per the judge brief
in RULES.txt; the cause holds up on both metrics at once (a new
minter plus 7 check-ins per invite, not retention-only like the
streak-badge entries already crowding the field).
"""

import os

SENTENCE = (
    "Mint a 'First Recruit' badge only after a friend you invited "
    "checks in 7 days straight, so one invite becomes 7 check-ins "
    "and a badge worth earning."
)

MIN_CHARS = 1
MAX_CHARS = 240
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Check the entry against the gate in RULES.txt before writing."""
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return text


def main() -> None:
    sentence = validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(sentence)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != sentence.encode("utf-8"):
        raise ValueError("written bytes do not match the entry sentence")


if __name__ == "__main__":
    main()
