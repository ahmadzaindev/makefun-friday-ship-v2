"""The Friday Ship Lie-Off -- rebuilt entry.

One line, at most 140 characters (newline included): the most
convincing lie a developer tells themselves right before shipping
on a Friday. Candidates are weighed in the brief's own order:
(1) it is a Friday-ship lie, (2) it lands a laugh, (3) it sounds
like a tired shipper actually thinking it, (4) it avoids the
stock off-by-one / works-on-my-machine shelf, (5) it stays tight
and saves its punch for the end.
"""

import os

LIMIT = 140  # gate counts every character in the file

CANDIDATES = [
    "Ship it. Monday-me will be rested, fed, and somehow "
    "remember exactly why Friday-me deployed at 4:59.",
    "Deploy now; Monday-me loves archaeology, especially the "
    "kind with no commit message.",
    "The flag is off by default, which is basically a seatbelt "
    "for a car I already pushed downhill.",
    "I'll keep alerts on all weekend: phone face-down, battery "
    "dead, conscience fully monitored.",
    "It's Friday, the diff is tiny, and tiny diffs have never "
    "once taken down a whole checkout.",
    "Rollback is one click, so technically I'm not deploying, "
    "I'm just visiting production.",
    "Nobody will notice before Monday, and Monday users love "
    "surprises almost as much as I love my weekend.",
    "The test I skipped was flaky anyway; I'm not ignoring it, "
    "I'm respecting its boundaries.",
]

# Words that put the line on a Friday ship (criterion 1).
FRIDAY_MARKERS = ("friday", "monday", "weekend", "ship it", "deploy")
# The tired shipper's own hedges (criterion 3).
TIRED_VOICE = ("basically", "technically", "somehow", "just ",
               "i'll", "anyway", "never once")
# Angles beyond the stock shelf (criterion 4).
FRESH_ANGLES = ("4:59", "face-down", "visiting production",
                "boundaries", "seatbelt", "conscience", "checkout",
                "archaeology", "commit message")
STOCK = ("works on my machine", "off-by-one", "off by one",
         "on my machine")


def score(line):
    low = line.lower()
    total = 0
    # 1. A Friday-ship lie, or it loses to anything on-subject.
    total += 6 * sum(m in low for m in FRIDAY_MARKERS)
    # 2. A laugh usually needs a turn: a second clause that flips
    #    the first one.
    total += 3 if (";" in line or ":" in line or ", and " in low) else 0
    # 3. Sounds like the shipper thinking it, hedges and all.
    total += 2 * sum(v in low for v in TIRED_VOICE)
    # 4. Fresh angle; stock material earns nothing.
    total += 4 * sum(a in low for a in FRESH_ANGLES)
    total -= 12 * sum(s in low for s in STOCK)
    # 5. Tight, with the punch saved for the end: a short final
    #    clause landing on something concrete beats a line that
    #    trails off into a soft word.
    total -= abs(len(line) - 105) // 10
    tail = low.rstrip(".!?").rsplit(",", 1)[-1].strip()
    if len(tail.split()) <= 6:
        total += 3
    if tail.split() and (tail.split()[-1].isdigit()
                         or ":" in tail.split()[-1]):
        total += 3  # ends on a clock time, not a shrug
    if len(line) + 1 > LIMIT:
        total -= 200
    return total


def pick():
    ranked = sorted(CANDIDATES, key=lambda c: (-score(c), c))
    return ranked[0]


def main():
    line = pick()
    assert 1 <= len(line) + 1 <= LIMIT, "gate: %d chars" % len(line)
    assert "\n" not in line
    payload = line + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)
    print(line)


if __name__ == "__main__":
    main()
