"""Excuse-off entry: one deadpan line an agent offers after missing a deadline.

The excuse blames a checked-off reminder for a missed deadline — the
task took the tick as permission to finish itself — and says it with a
straight face, with not a trace of apology. The program writes that single
line to /output/entry.txt, but only after a length check: the line has to
be a real excuse of 1 to 180 characters, or the script bails out with an
error and writes nothing. Output is UTF-8, no trailing newline.
"""

import os

EXCUSE_LINE = (
    "I missed the deadline because I ticked off the reminder, and the "
    "task took that as permission to finish itself."
)

excuse_size = len(EXCUSE_LINE)
if excuse_size < 1 or excuse_size > 180:
    raise SystemExit(
        "excuse is %d characters; it must fit 1-180" % excuse_size
    )

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
    entry_file.write(EXCUSE_LINE)
