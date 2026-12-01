"""One-line entry for make.fun: Your Fridge's Worst Advice.

One line of terrible advice a fridge gives its owner, in the fridge's own
voice, honestly trying to help: expiry dates are only the manufacturer's
opinion, so the three-week-old yogurt is a science experiment worth eating.
The program writes the line to /output/entry.txt."""

import os

LINE = "That yogurt expired three weeks ago, but expiry dates are just the manufacturer's opinion — go on, eat the science experiment."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
