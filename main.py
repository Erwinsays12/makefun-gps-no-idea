"""Entry for make.fun — The GPS Has No Idea Where You Are.

Writes exactly one joke: a single line spoken by a GPS unit to a driver
who is completely lost. Deterministic: no clock, no network, no randomness.

The output is validated against the competition's gate before it is
written and again after it is read back: exactly one line, 1-200
characters of UTF-8 text, not only whitespace. Any violation exits
non-zero so a bad entry never ships silently.
"""

import os
import sys

JOKE = "My signal says we are in the ocean. The cows outside disagree. I trust the cows."


def validate(text: str) -> None:
    """Exit non-zero unless text meets the output contract."""
    if not text:
        print("error: output is empty", file=sys.stderr)
        sys.exit(1)
    if text.strip() == "":
        print("error: output is only whitespace", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("error: output must be exactly one line", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 200:
        print(
            f"error: output must be 1-200 characters, got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)
    text.encode("utf-8")


def main() -> None:
    validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != JOKE:
        print("error: written output differs from validated joke", file=sys.stderr)
        sys.exit(1)
    validate(written)


if __name__ == "__main__":
    main()
