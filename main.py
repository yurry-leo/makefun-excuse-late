#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes one line (max 120 characters) to /output/entry.txt.

The joke is specific and self-consistent: the keys are not merely
lost, they are mid-bake — and the narrator treats a toy oven's
350 degrees as a binding reason not to leave.
"""

import os

LINE = (
    "Sorry, my toddler hid my keys in her toy oven, and I couldn't "
    "leave until they finished baking at 350 degrees."
)


def main() -> None:
    # Guard the gate: exactly one line, 1-120 characters, not blank.
    # A wording slip should fail loudly here, not at grading time.
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 120, f"entry is {len(line)} chars, gate allows 1-120"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
