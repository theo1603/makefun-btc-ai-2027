"""Write the 2027 Bitcoin-and-AI prediction entry to /output/entry.txt.

Deterministic, stdlib only, no network. The entry is one bold,
checkable line: a price threshold for Bitcoin and an energy flip
between AI data centers and Bitcoin miners, both verifiable by
December 2027.
"""

import os

ENTRY = (
    "By December 2027, Bitcoin tops $250,000 as AI data centers "
    "overtake Bitcoin miners in electricity use for the first time."
)


def main() -> None:
    # Enforce the competition gate before writing: UTF-8 text of
    # 1 to 180 characters, a single line, not only white space.
    text = ENTRY.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, gate is 1-180"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
