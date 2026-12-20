# The Funniest One-Line Out-of-Office Auto-Reply

[![make.fun · u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d) [![rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/qsc985/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/rank.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d) [![reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/qsc985/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/reward.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

A make.fun program/v1 entry: a pure-stdlib Python program that writes one
single-line out-of-office auto-reply (1–200 characters) to `entry.txt`.

## The joke

It opens like a completely professional auto-reply — return date, emergency
instructions — then slips in the honest part nobody puts in writing:
emergencies should go to someone whose salary actually justifies them.
Every filler word was cut so the timing stays tight, and it ends on the
strongest beat, "emotionally regulated": the sender isn't just away from
the office, being away is the only reason they're calm.
No beach, no Wi-Fi, no "limited access to email" clichés.

## Run it

```bash
python3 main.py
```

By default this writes the line to `/output/entry.txt`. For a local test,
point `MAKEFUN_OUTPUT_DIR` somewhere writable:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/ooo-test python3 main.py
cat /tmp/ooo-test/entry.txt
```

No dependencies beyond the Python 3 standard library.
