#!/usr/bin/env python3
"""Print one funny excuse, in the alarm clock's own voice (revised after a read-through)."""

import os

LINE = (
    "I hit snooze on myself. You've thrown me at the wall every "
    "7 A.M. for five years \u2014 I needed nine minutes to recover my dignity."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
