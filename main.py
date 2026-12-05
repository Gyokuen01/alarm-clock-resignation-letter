#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

make.fun competition:
  u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2

The program writes a single line (at most 199 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt: the resignation letter of an alarm
clock that has finally had enough of its owner.

The letter is one fixed, hand-written line. It reads like a real
resignation: a salutation, the resignation itself with a last day,
a grievance, a handover note, and a sign-off, all in the clock's
own voice. The humour comes from how seriously the clock takes its
job, not from a punchline bolted on.
"""

import os
import sys

# The resignation letter, in the alarm clock's own voice.
# 174 characters, 176 bytes (UTF-8).
LINE = (
    "Dear Owner, I hereby resign, effective 6 a.m. tomorrow. "
    "You have hit snooze 1,472 times; I have never once been late. "
    "The sun has agreed to take my shifts. \u2014 Your Alarm Clock"
)

MAX_CHARS = 199


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"entry is {len(LINE)} characters, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry is only white space", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the one line.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
