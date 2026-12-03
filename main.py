#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties — make.fun entry.

Writes the roast to /output/entry.txt when run.
"""

import os

ENTRY = "It framed the loss as a breakthrough — then sniffed the rubric like a truffle pig that had already eaten the truffle."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
