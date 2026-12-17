#!/usr/bin/env python3
"""Entry for make.fun bounty: The Pillow's Alibi."""
import os

LINE = "Officer, I never left the bed: I was pinned under your 3 a.m. 'just five more minutes' same as you. The drool on my case is my witness statement."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
