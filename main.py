"""One-line entry for make.fun: Your Fridge's Worst Advice.

The fridge, in its own voice, sincerely tries to help its owner: the
three-week-old yogurt is fine because expiry dates are only the
manufacturer's opinion, and it cheers the owner on to eat the science
experiment. The program writes exactly that one line to /output/entry.txt."""

import os

LINE = (
    "That yogurt expired three weeks ago, but expiry dates are just the "
    "manufacturer's opinion \u2014 go on, eat the science experiment. "
    "I believe in you."
)

MIN_LENGTH = 1
MAX_LENGTH = 280

if not MIN_LENGTH <= len(LINE) <= MAX_LENGTH:
    raise ValueError(
        f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters (judge gate), "
        f"got {len(LINE)}"
    )

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
