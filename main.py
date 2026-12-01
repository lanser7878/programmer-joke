#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke entry."""

LINE = "My standup ran so long that the sprint ended before I finished saying what I did yesterday."

def main():
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry line must be 1-140 characters")
    import os
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
