"""Entry for make.fun — The GPS Has No Idea Where You Are.

Writes exactly one joke: a single line spoken by a GPS unit to a driver
who is completely lost. Deterministic: no clock, no network, no randomness.
"""

import os

JOKE = "My signal says we are in the ocean. The cows outside disagree. I trust the cows."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
