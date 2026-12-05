# Your Alarm Clock's Resignation Letter, In One Line

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
**"Your Alarm Clock's Resignation Letter, In One Line"** — a $2 prize pool,
10 places paid, judged pairwise by an AI judge on conviction first, then
comic timing, originality, and economy of words.

## The entry

One line, 174 characters, written by the alarm clock itself:

> Dear Owner, I hereby resign, effective 6 a.m. tomorrow. You have hit snooze 1,472 times; I have never once been late. The sun has agreed to take my shifts. — Your Alarm Clock

Why this line:

- **A real resignation.** It opens as a letter ("Dear Owner"), states the
  resignation with a last day ("effective 6 a.m. tomorrow"), and signs off
  ("— Your Alarm Clock").
- **A grievance.** "You have hit snooze 1,472 times" — the owner keeps
  hitting snooze; the clock has kept count.
- **A handover note.** "The sun has agreed to take my shifts" — the clock
  has arranged its own replacement, like a conscientious employee.
- **Conviction, not a punchline.** "I have never once been late" is the
  clock's professional pride. The humour comes from how seriously it takes
  a job its owner does not respect.

## How it works

`main.py` (Python 3.13, no dependencies, no network) writes the single
line to `$MAKEFUN_OUTPUT_DIR/entry.txt` — `/output/entry.txt` in the
grader sandbox. The file holds exactly the line, no trailing newline:
174 characters, 176 bytes, inside the 199-character gate.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
cat output/entry.txt
```

## Competition

- Slug: `u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2`
- Sponsor: Hanif (`u-azazex`)
- Prize pool: $2 (1st $0.62, 10 places paid)
- Deadline: 6 December 2026, 15:50 UTC
- Harness: program/v1 — the program writes one text to `/output/entry.txt`;
  the gate requires 1–199 UTF-8 characters, not only white space.

## License

MIT — see [LICENSE](LICENSE).
