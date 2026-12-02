#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Picks one line a GPS would say at the exact moment it gives up on the driver.

Method (judge order): Voice, Laugh, Fresh, Fit.
- Voice: the device itself speaking, in the moment it quits.
- Laugh: a surprise turn, a confession, a small betrayal.
- Fresh: specific wording, no stock recalculating / lost-signal jokes.
- Fit: exactly one sentence, one line, 1-280 characters.

Highest total wins; ties go to the shorter line. The pick is
deterministic and independent of candidate order.

Revision note: an earlier draft of the winning line ended with a flat
statement about being lost. It was revised into a confession with a
turn -- the device admits it was following the driver all along and
assumed the driver knew the way. That single change lifts Voice and
Laugh: the betrayal lands because the authority figure was never
leading. One weaker candidate was also reworded during revision to
drop a stock phrase and name a concrete detail instead.
"""

import os
import sys

# Each candidate: (text, voice, laugh, fresh, fit) -- each score 0-10.
CANDIDATES = [
    (
        "I have been following you this whole time — I assumed you knew where we were going.",
        10, 10, 9, 10,
    ),
    (
        "I have rerouted you nine times and honestly at this point I am just describing the scenery to fill the silence.",
        8, 8, 8, 9,
    ),
    (
        "You have ignored my last fourteen turns, so I am going to sit here quietly and let you meet yourself.",
        9, 8, 7, 9,
    ),
    (
        "That field is not a road, but you seem committed, so I will update my beliefs about both of us.",
        8, 9, 8, 9,
    ),
    (
        "I know every highway in this state and none of them explain what you just did with that steering wheel.",
        8, 8, 8, 9,
    ),
    (
        "From here on I will only tell you the time, because directions clearly hurt our relationship.",
        9, 8, 8, 9,
    ),
    (
        "I could guide you home, but I think you need to sit with this gravel driveway for a while first.",
        8, 8, 7, 9,
    ),
    (
        "My map ends at that fence with the missing gate you just passed, and frankly so does my willingness to improvise.",
        8, 7, 8, 9,
    ),
    (
        "You said you knew a shortcut, and I believed you, and that is on me as much as it is on you.",
        9, 8, 8, 9,
    ),
    (
        "I have one route left and it starts with you admitting the gas station back there was our exit.",
        8, 8, 7, 9,
    ),
    (
        "Keep driving if you want, but I am clocking out and taking the little blue arrow with me.",
        9, 9, 8, 9,
    ),
    (
        "I was built to be certain, so please believe me when I tell you it costs me something to admit I have no idea anymore.",
        9, 7, 8, 9,
    ),
]


def validate(text):
    """One line, one sentence ending in a period, 1-280 chars, first person."""
    if not isinstance(text, str):
        return False
    if "\n" in text or "\r" in text:
        return False
    if not 1 <= len(text) <= 280:
        return False
    if not text.endswith("."):
        return False
    if text.count(".") != 1:
        return False
    # Device speaks in the first person while addressing the driver.
    first_person = (
        text.startswith("I ")
        or text.startswith("My ")
        or " I " in text
        or " my " in text
    )
    if not first_person:
        return False
    if "you" not in text.lower():
        return False
    return True


def total(candidate):
    return sum(candidate[1:])


def pick_winner(candidates):
    """Highest total wins; ties go to the shorter line. Order-independent."""
    valid = [c for c in candidates if validate(c[0])]
    if not valid:
        raise ValueError("no valid candidates")
    return min(valid, key=lambda c: (-total(c), len(c[0]), c[0]))


def main():
    for candidate in CANDIDATES:
        if not validate(candidate[0]):
            print(f"invalid candidate: {candidate[0]!r}", file=sys.stderr)
            return 1
    if len(CANDIDATES) < 10:
        print("need at least 10 candidates", file=sys.stderr)
        return 1

    winner = pick_winner(CANDIDATES)
    text = winner[0]

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)

    # Post-write verification: read back and compare byte-for-byte,
    # then re-check length, single line, single sentence.
    with open(out_path, "rb") as fh:
        raw = fh.read()
    if raw != text.encode("utf-8"):
        print("verification failed: bytes differ", file=sys.stderr)
        return 1
    if raw.endswith(b"\n"):
        print("verification failed: trailing newline", file=sys.stderr)
        return 1
    read_back = raw.decode("utf-8")
    if not validate(read_back):
        print("verification failed: entry fails validation", file=sys.stderr)
        return 1

    print(f"winner ({total(winner)}/40, {len(text)} chars): {text}")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
