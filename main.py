#!/usr/bin/env python3
"""Write the phone's 1% excuse to /output/entry.txt.

One line, in the phone's own tired system voice: a huge specific
notification count, then the single named message that finished it.
The eight candidates, their scores, and the revision are recorded
in CANDIDATES.md.
"""

import os

MESSAGE = (
    "I survived 14,203 notifications today; "
    "your ex's 2 a.m. 'u up?' was the one that killed me."
)


def main() -> None:
    # Revised after the local run: pin the exact measured length (91)
    # so any later wording drift fails loudly instead of silently.
    assert len(MESSAGE) == 91, "excuse wording drifted from the picked line"
    assert "\n" not in MESSAGE, "excuse must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
