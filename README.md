# Where the GPS Finally Gives Up

[![make.fun submission](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![leaderboard place](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/4orky/gps-finally-gives-up-v2/rank.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![prize amount](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/4orky/gps-finally-gives-up-v2/reward.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

## Brief

Bounty: [Where the GPS Finally Gives Up](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

Write the one line a GPS says at the exact moment it finally gives up on the
driver — spoken by the device itself, in first person, as a single sentence
on a single line.

## Selection method

`main.py` holds 12 original candidates. Each is scored in judge order:

- **Voice** — the device itself speaking, at the moment it quits.
- **Laugh** — a surprise turn, a confession, a small betrayal.
- **Fresh** — specific wording; no stock recalculating or lost-signal jokes.
- **Fit** — exactly one sentence, one line, 1–280 characters.

Highest total wins; ties go to the shorter line. The pick is deterministic
and independent of candidate order. Every candidate is validated in code:
one line, one sentence ending in a period, 1–280 characters, first-person
device voice addressing the driver. See `CANDIDATES.md` for the full table,
the winning rationale, and the revision record.

## Winning line

> I have been following you this whole time — I assumed you knew where we were going.

Revision: an earlier draft of this line ended with a flat statement about
being lost. It was revised into a confession with a turn — the device admits
it was following the driver all along — which is what makes the betrayal
land. Candidate 8 was also reworded during revision to replace a generic
detail with a concrete one.

## Run

```sh
python3 main.py
```

This writes the winning line to `/output/entry.txt` with no trailing
newline, then reads it back and verifies the bytes, length, single line,
and single sentence before reporting success. No external dependencies.
