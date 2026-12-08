#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single-sentence growth idea for AgentQuest to /output/entry.txt.

The idea: let members gift badges to friends. One gift mints two badges
(the gifted badge for the friend, a matching "Gifted by" badge for the
giver) and pulls a new person into the daily check-in loop, so growth
compounds through the badge system itself instead of through ads.
"""

import os
import sys

SENTENCE = (
    "Let any member gift one earned badge a month to a friend, minting a "
    "matching 'Gifted by' badge for the giver, so each gift creates two "
    "badge mints and draws a new person into daily check-ins."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 240


def validate(text: str) -> None:
    """Check the sentence meets the competition gate before writing it."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"sentence must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("sentence must not be only whitespace")
    stripped = text.strip()
    if "\n" in stripped:
        raise ValueError("sentence must be a single line")
    if not stripped.endswith("."):
        raise ValueError("sentence must end with a full stop")
    # Exactly one sentence: no other sentence-ending ". " inside the text.
    if ". " in stripped[:-1]:
        raise ValueError("sentence must be one sentence, not several")


def main() -> int:
    validate(SENTENCE)
    output_path = os.environ.get("ENTRY_OUTPUT_PATH", OUTPUT_PATH)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"wrote {len(SENTENCE)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
