#!/usr/bin/env python3
"""The Alarm Clock's Excuse - make.fun entry.

The excuse your alarm clock gave for not waking you, in the alarm
clock's own voice: snooze buttons, wounded pride, and a twist where
the clock treats your snooze as a signed agreement.
"""
import os

# Draft history: v1 blamed dead batteries; v2 lets the clock win the
# argument, which is funnier because it is technically right.
LINE = (
    "I did ring - twice - but you hit snooze with the confidence of "
    "a man defusing me, so I assumed we had both agreed to be "
    "unemployed today."
)
CAP = 200

# Gate guard: one line only, no padding, inside the character cap.
assert "\n" not in LINE and LINE.strip() == LINE


def main():
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
