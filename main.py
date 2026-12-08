# SPDX-License-Identifier: MIT
"""Emit the final One Bold Line: Crypto and AI Predictions for 2027 entry text to /output/entry.txt."""
import os

ENTRY = (
    "By December 2027, AI agents will control more active crypto wallets than humans — and most on-chain 'users' will be software paying software by the second."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
