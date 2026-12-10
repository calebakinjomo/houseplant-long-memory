"""The Houseplant's Long Memory — make.fun entry.

Writes one line, the note a neglected houseplant leaves for the person
who forgot to water it, to /output/entry.txt.

Deterministic: no network, no randomness, no wall-clock. The entry is a
fixed string, and a small self-check enforces the competition gate
(1-200 characters, not only whitespace) before writing.
"""

import os

ENTRY = "No rush \u2014 I've only dropped one leaf a day since Tuesday, and I'm sure that's normal."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 200) or not text.strip():
        raise SystemExit("entry fails the 1-200 character gate")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        if f.read() != text + "\n":
            raise SystemExit("entry.txt failed its read-back check")


if __name__ == "__main__":
    main()
