"""The Friday Ship Lie-Off.

One line, at most 140 characters: the most convincing lie a
developer tells themselves right before shipping on a Friday.
The program weighs candidates the way the brief does: a Friday
ship lie first, then a real laugh, then self-deception you can
picture thinking in a tired shipper's exact words, then
freshness beyond off-by-one and works-on-my-machine, then
tightness with the punch at the end.
"""

import os

LIMIT = 140

CANDIDATES = [
    "It works on my machine, so production is basically my "
    "machine with more witnesses.",
    "The tests are green, and green has never lied to anyone "
    "on a Friday afternoon before.",
    "Nobody uses that feature on weekends anyway, and if they "
    "do, they will think the outage is a limited-time event.",
    "I will just watch the dashboard for ten minutes, then "
    "close the laptop like a person who trusts the dashboard.",
    "The rollback button is right there, which makes pressing "
    "deploy feel like a reversible personality trait.",
    "It's one line; if it breaks, Monday-me is a rested senior "
    "engineer who will definitely remember why I did this.",
]

# Fresh angles: Monday-me, the dashboard ritual, the weekend alibi.
FRESH = ("monday-me", "limited-time event", "dashboard",
         "rollback button", "witnesses", "senior engineer")
# Stock material earns nothing.
STOCK = ("works on my machine", "off-by-one", "off by one")


def score(text):
    low = text.lower()
    points = 0
    points += 5 * sum(w in low for w in FRESH)
    if any(w in low for w in STOCK):
        points -= 10
    if "friday" in low or "monday" in low or "weekend" in low:
        points += 4                        # the Friday of it all
    if text.count(".") == 1:
        points += 3
    if len(text) > LIMIT:
        points -= 100
    points -= abs(len(text) - 112) // 16
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
