# SPDX-License-Identifier: MIT
"""Write one Yelp-style review line to /output/entry.txt.

Deterministic and offline: the line is a fixed string, validated
against the 1-199 character gate before it is written.
"""

import os

LINE = (
    "★★☆☆☆ I swore to smite evil, not to die to a sewer rat while he "
    "hoards 99 elixirs 'for the final boss' — apparently my oath had "
    "a savings clause."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Fallback for local runs outside the grading sandbox.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
