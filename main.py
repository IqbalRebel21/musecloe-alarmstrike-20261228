#!/usr/bin/env python3
"""Your Alarm Clock Went on Strike - One-Sentence Excuse.

The alarm clock speaks for itself. Candidates are scored in the judge's
published order -- a one-sentence excuse in the clock's own voice, a
comic grievance, one concrete everyday detail, a joke that lands by
the final words, and a fresh angle rather than a stock excuse -- then
played head-to-head, mirroring the pairwise judging. The winning
premise is re-drafted in several wordings and re-judged, so the final
line is the tightest version of the strongest idea.

Deterministic, standard library only. Writes exactly one sentence
(1-280 characters, line end counted) to entry.txt.
"""

import os
import sys

# (line, voice, detail, landing, fresh) -- each 0..10, judged by hand
# against the brief: does the clock sound like a character with a
# grudge, is the everyday detail concrete, does the laugh arrive in
# the final words, and is the angle fresh rather than stock?
CANDIDATES = [
    # Snooze-button abuse: the first idea everyone writes. Stock.
    ("I quit because you hit snooze nine times and still tell people "
     "I'm the one who can't get you up on time.", 6, 8, 6, 3),
    # The cat on the nightstand: concrete, but the clock is a victim,
    # not a striker with a grievance.
    ("The cat sat on me at 5:58 and I decided her schedule made more "
     "sense than yours.", 6, 8, 7, 4),
    # Aspirational self vs morning self: a real second turn, but the
    # punch lands on a flat clock time.
    ("I refused to ring for the 5 a.m. runner you invent every night "
     "when the man who answers me always negotiates till 7:40.",
     8, 8, 6, 7),
    # The across-the-room trick, crawled past: the most visual line,
    # but the laugh arrives at 'parade' and the tail trails off.
    ("You moved me across the room so you'd have to get up, then "
     "crawled past me back to bed, and I refuse to watch that parade "
     "again.", 8, 9, 6, 7),
    # A union vote with the curtains and coffee maker: fresh voice,
    # rule of three, couch punch -- but three characters dilute the
    # clock's own excuse.
    ("The curtains, the coffee maker, and I voted: none of us is "
     "enabling a 5:30 alarm for a man who starts work at nine from "
     "his couch.", 9, 8, 8, 7),
    # Sick-day demands: specific and petty, but it reads as a demand
    # list rather than an excuse for this morning.
    ("My demands were simple: stop setting me for 5 a.m. on days you "
     "call in sick from the toilet at 5:04.", 8, 9, 7, 7),
    # Jealous of the phone's five alarms: recognisable, low stakes.
    ("You set five phone alarms to ignore before me, so this morning "
     "I saved you the trouble and ignored myself.", 7, 8, 7, 6),
    # Slapped off the nightstand for years: a grievance with history,
    # but 'your own pace' is a soft landing.
    ("After four years of being slapped off the nightstand before my "
     "second beep, I decided today you could discover consequences "
     "at your own pace.", 8, 9, 6, 6),
    # The 2:47 a.m. scroll: the clock as witness, blame returned --
    # but 'introduce themselves' needs a second thought to land.
    ("I watched you scroll until 2:47 a.m. knowing I'd take the "
     "blame at six, so this morning I let your choices introduce "
     "themselves.", 8, 9, 6, 7),
    # Set earlier to trick yourself: a lie the owner stopped falling
    # for. Fresh, but the detail is a habit, not an object or quote.
    ("You set me for 6:00 to trick yourself into 6:30, and I refuse "
     "to keep lying to a man who stopped falling for it months ago.",
     8, 7, 7, 8),
    # Weekend revenge: fair, concrete, workday punch -- a revenge
    # plot more than a strike grievance.
    ("You forgot to turn me off last Saturday and cursed me at "
     "6 a.m., so today I returned the favour on a workday.",
     7, 8, 8, 6),
    # The five-more-minutes debt: an exact everyday quote, years of
    # history in one date, and the whole debt collected in the final
    # two words. The reader does the maths and the laugh grows.
    ("You've said 'five more minutes' to me every morning since "
     "2019, so today I took all of them at once.", 9, 9, 10, 9),
]

# Polish round: wordings of the winning premise. The first pass
# exposed two flaws in the early drafts: 'I gave you all of them'
# sounds generous rather than aggrieved, and none of them actually
# said the clock stayed silent, so the strike excuse (the judge's
# first criterion) was only implied. The fix opens with the act of
# refusal, keeps the debt metaphor consistent (taken from me ->
# collected), and drops the word 'snooze' -- the quoted 'five more
# minutes' is already the concrete detail, and naming the snooze
# button drags the line toward the stock territory every other
# entry occupies. The final words carry the whole repayment at once.
POLISH = [
    ("You've said 'five more minutes' to me every morning since "
     "2019, so today I took all of them at once.", 8, 9, 10, 9),
    ("You've borrowed 'five more minutes' from me every morning "
     "since 2019, and today I collected the whole debt at once.",
     9, 9, 9, 9),
    ("You've hit snooze for 'five more minutes' every day since "
     "2019, so this morning I gave you all of them at once.",
     7, 10, 10, 7),
    ("Since 2019 you've owed me five more minutes every morning, "
     "and this morning the bill came due.", 8, 8, 8, 8),
    ("I am on strike because 'five more minutes' since 2019 adds "
     "up, and today you are sleeping through the total.",
     7, 9, 8, 8),
    # Explicit refusal up front, one grievance, one quoted detail,
    # one date of history, and the debt collected in the last
    # four words. Nothing after the punch.
    ("I stayed silent because you've taken 'five more minutes' "
     "from me every morning since 2019, and today I collected "
     "them all at once.", 10, 9, 10, 9),
    ("I didn't ring because you've taken 'five more minutes' from "
     "me every morning since 2019, and today I collected them all "
     "at once.", 9, 9, 10, 9),
]

# Judge order: voice/grievance and the landing decide first, detail
# next, freshness breaks close calls -- mirroring the brief, where a
# later criterion only overturns an earlier one if it differs by
# much more.
WEIGHTS = (0.30, 0.25, 0.30, 0.15)


def score(entry):
    return sum(w * s for w, s in zip(WEIGHTS, entry[1:]))


def tournament(entries, label):
    """Round-robin pairwise play; returns entries best-first."""
    wins = {id(e): 0.0 for e in entries}
    for i, a in enumerate(entries):
        for b in entries[i + 1:]:
            diff = score(a) - score(b)
            if diff > 0:
                wins[id(a)] += 1
            elif diff < 0:
                wins[id(b)] += 1
            else:
                wins[id(a)] += 0.5
                wins[id(b)] += 0.5
    ranked = sorted(entries, key=lambda e: (wins[id(e)], score(e)),
                    reverse=True)
    print(f"--- {label} ---", file=sys.stderr)
    for e in ranked:
        print(f"{wins[id(e)]:5.1f} wins  {score(e):.2f}  {e[0]}",
              file=sys.stderr)
    return ranked


def gate(line):
    """The hard gate, plus the judge's subject rules.

    One sentence, 1-280 characters with the line end counted; spoken
    by the clock itself (first person) at its owner (second person);
    and no stock excuse the brief names.
    """
    assert line.strip(), "empty entry"
    assert "\n" not in line, "more than one line"
    assert len(line) + 1 <= 280, f"too long: {len(line) + 1} with line end"
    # Exactly one sentence: one terminal mark, at the very end.
    assert line[-1] in ".!?", "no sentence ending"
    body = line[:-1]
    for mark in ".!?":
        assert mark not in body, f"extra sentence mark {mark!r}"
    words = {w.strip(".,;:!?\"'").lower() for w in line.split()}
    assert words & {"i", "i'm", "i've", "me", "my"}, "no clock voice"
    assert words & {"you", "you're", "your", "you've"}, "not aimed at owner"
    lowered = line.lower()
    for stock in ("battery", "day off", "overslept", "oversleep"):
        assert stock not in lowered, f"stock excuse: {stock}"
    return line


def main():
    finalists = tournament(CANDIDATES, "candidates")
    winner = finalists[0]
    print(f"\nwinning premise: {winner[0]}\n", file=sys.stderr)

    polished = tournament(POLISH, "polish")
    line = gate(polished[0][0])

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"\nwrote {path}: {len(line)} chars + line end = "
          f"{len(line) + 1} of 280, {len(line.split())} words",
          file=sys.stderr)


if __name__ == "__main__":
    main()
