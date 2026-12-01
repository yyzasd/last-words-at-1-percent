#!/usr/bin/env python3
"""Last words at 1%: a phone's farewell, written to /output/entry.txt.

Entry for make.fun's "Last Words at 1 Percent" bounty. The program holds a
small workshop of candidate farewells, scores each against the judge's
brief -- the phone's own voice, a real punchline, a fresh angle, a true
dying-battery detail, tight wording -- and writes the best one to
/output/entry.txt, exactly as the competition's program/v1 harness expects.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order: voice, laugh, freshness, phone detail, tightness).
# The brief warns against familiar moves: begging the charger for more time
# or promising to be good next time. The truest detail a dying phone has is
# that 1% lasts forever -- the last percent outlives every errand -- so the
# phone can hold the owner's unbacked photos hostage and die mid-word.
CANDIDATES = [
    (
        "I've been at 1% since breakfast, holding 3,412 unbacked photos "
        "hostage. You had your chance. I take them with\u2014",
        "best: the phone's own voice, the 1%-that-lingers truth, a "
        "concrete hostage number, dies mid-word",
        (10, 9, 9, 10, 9),
    ),
    (
        "Goodbye, cruel world. My final act: autocorrecting 'duck' one "
        "last time.",
        "autocorrect is a true phone detail, but the setup is thin and "
        "the punchline lands soft",
        (9, 7, 7, 9, 8),
    ),
    (
        "At 1%, I finally admit it: I never liked your 6 AM alarm "
        "either. We die together, boss.",
        "warm and specific, but the alarm is a familiar move and the "
        "goodbye is gentle, not a punchline",
        (9, 7, 6, 8, 8),
    ),
    (
        "Tell the charger I loved it. Tell the cloud I never trusted "
        "it. And tell my owner\u2014 actually, never mind, I'm gone.",
        "charger-begging in a trench coat: the exact move the brief "
        "warns is weaker than a surprise",
        (8, 6, 4, 7, 7),
    ),
    (
        "I've been on 1% for twenty minutes and you still haven't "
        "panicked. Respect. Now watch me die mid\u2014",
        "the same 1%-lingers angle, but with no hostage and no stakes, "
        "so the punchline is only the cutoff",
        (9, 7, 8, 9, 8),
    ),
]


def total(candidate):
    """Sum a candidate's five sub-scores; ties go to the earlier draft."""
    return sum(candidate[2])


BEST = max(
    CANDIDATES,
    key=lambda candidate: (total(candidate), -CANDIDATES.index(candidate)),
)
LINE = BEST[0]

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space, a single line.
assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
assert "\n" not in LINE and LINE.strip() == LINE


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads the output as a different user: keep it readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
