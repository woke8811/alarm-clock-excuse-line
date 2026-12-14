#!/usr/bin/env python3
"""The Alarm Clock's Excuse - make.fun entry.

Writes one line (<= 200 chars) to /output/entry.txt.
The excuse your alarm clock gave for not waking you, in the alarm clock's own voice.
"""
import os

LINE = 'I did ring - twice - but you hit snooze with the confidence of a man defusing me, so I assumed we had both agreed to be unemployed today.'
CAP = 200


# Revision guard: the gate caps this entry at 200 characters, one line.
assert "\n" not in LINE, "entry must stay a single line"
assert LINE.strip() == LINE, "no padding around the line"


def main():
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
