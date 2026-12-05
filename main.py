"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. The line is 107 characters, inside the 180-character
gate: a concrete, falsifiable call (a $1B single trade by the first AI-run
fund, and a $150,000 year-end close for BTC).
"""

import os

LINE = "In 2027 the first AI-run fund executes a single $1B Bitcoin trade — and BTC closes the year above $150,000."

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
