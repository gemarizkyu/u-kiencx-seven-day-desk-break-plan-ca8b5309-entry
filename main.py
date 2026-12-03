#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan -- make.fun entry.

Writes the plan text to /output/entry.txt.

Deterministic by design: no input files, no clock, no randomness,
no network and no model calls. The same bytes come out on every run.
"""

import os

PLAN_LINES = [
    "7-Day Desk-Break Plan: 5 min a day, no equipment. Sit or stand at your desk. Move slowly. Stop if it hurts.",
    "Day 1 (9:30) Neck and eyes: chin tucks x8 (3 sec hold), neck half-circles 4 each way, far gaze 20 sec. Breathe in 4, out 6, x4.",
    "Day 2 (10:30) Shoulders: rolls x10 backward, blade squeeze 5 sec x6, arm circles x8 each way. Box breathe 4-4-4-4, x4.",
    "Day 3 (11:30) Eyes and posture: blink slowly x10, look far 20 sec, sit tall with feet flat 30 sec. Breathe in 4, out 6, x4.",
    "Day 4 (13:30) Back: seated twist 15 sec each side x2, seated cat-cow x8, gentle lean-back 5 sec x3. Breathe in 4, out 6, x4.",
    "Day 5 (14:30) Wrists and hands: wrist circles x10 each way, prayer stretch 15 sec x2, finger spreads x10. Breathe in 4, out 6, x4.",
    "Day 6 (15:30) Legs and hips: march in place 30 sec, calf raises x12, knee lifts x8 each side, ankle circles x10. Breathe in 4, out 6, x4.",
    "Day 7 (16:30) Full reset: favorite move of each day, 30 sec each, far gaze 20 sec, sit tall 30 sec. Breathe in 4, out 6, x6.",
]

PLAN = "\n".join(PLAN_LINES)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
