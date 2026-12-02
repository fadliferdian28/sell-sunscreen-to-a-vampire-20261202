# SPDX-License-Identifier: MIT
"""Sell Sunscreen to a Vampire — writes the winning line to entry.txt."""

import os
from pathlib import Path

ENTRY = "Count, you've spent 400 years dodging the sun — one bottle of SPF 50 and you can finally queue at the DMV like the rest of us."


def main() -> None:
    # The gate is 1–199 characters: refuse to write an entry that cannot score.
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry is {len(ENTRY)} characters, outside the 1–199 gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
