# SPDX-License-Identifier: MIT
"""Bold 2027 prediction entry: write the line to /output/entry.txt."""
from pathlib import Path

ENTRY_TEXT = (
    "By December 2027, AI agents will control more active crypto "
    "wallets than humans \u2014 and most on-chain 'users' will be "
    "software paying software by the second."
)


def write_entry() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
