"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold, specific, checkable prediction for crypto and AI in
2027 to /output/entry.txt. Gate: UTF-8 text, 1-200 characters.
"""

import os

LINE = "By mid-2027, AI agents will trade more on-chain volume than all human traders combined, and Solana's richest wallet will belong to a bot."


def main():
    # Gate self-check: the sealed scorer requires 1-200 UTF-8 characters.
    assert 1 <= len(LINE.encode("utf-8")) <= 200, "entry.txt gate: 1-200 chars"
    assert LINE.strip(), "entry.txt gate: not only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
