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
    # Round 1's line, kept in the field as the bar to beat. Flaws
    # first: the five-more-minutes debt is a crowded angle (snooze
    # entries fill the board), the owner could be anyone -- no
    # personal punch -- and the clock's voice is arithmetic, not a
    # grudge. The quote and the date are its real strengths.
    ("I stayed silent because you've taken 'five more minutes' "
     "from me every morning since 2019, and today I collected "
     "them all at once.", 7, 9, 8, 5),
    # Union vote with the curtains: the other crowded angle on the
    # board, and three characters dilute the clock's own excuse.
    ("The curtains, the coffee maker, and I voted: none of us is "
     "enabling a 5:30 alarm for a man who starts work at nine from "
     "his couch.", 8, 8, 8, 4),
    # The owner rehearses quitting in the shower, so the clock
    # resigns first. Fresh and the landing is clean, but the
    # grievance is borrowed: the clock copies the owner's fantasy
    # instead of holding a grudge of its own, and the silence
    # itself is only implied by 'resigned'.
    ("You rehearse quitting in the shower every morning, so today "
     "I resigned first.", 8, 9, 9, 9),
    # Same premise, softer landing: 'beat you to it' is personal
    # but says less than 'resigned first' and leaves the strike
    # vaguer still.
    ("You practice quitting your job in the shower every morning, "
     "so today I beat you to it.", 8, 9, 7, 9),
    # The clock as the owner's alibi, first draft. The grievance
    # is real -- blamed to the boss for the owner's own lateness --
    # but Monday is an arbitrary constraint, and 'one honest
    # excuse' explains the mechanism instead of enacting it.
    ("Every Monday you tell your boss I never went off, so today "
     "I finally gave you one honest excuse.", 9, 8, 8, 9),
    # Alibi again, mechanism spelled out: 'made it true' is a
    # neat twist, but the clock narrates its own joke, and the
    # refusal itself never quite happens on the page.
    ("You keep telling your boss I never went off, so today I "
     "made it true.", 9, 8, 9, 9),
    # Villain framing: strong voice, but 'a true one' is a soft,
    # abstract landing and the sentence carries two metaphors
    # (villain, story) where one concrete act would do.
    ("I'm done being the villain in the story you tell your "
     "boss, so today I gave you a true one.", 8, 8, 6, 8),
    # Covering for the owner: personal final word, but no concrete
    # detail survives -- no boss, no routine, nothing to picture.
    ("I just stopped covering for you.", 8, 4, 8, 8),
    # Snoozing everything else in life: a real second turn, but
    # the list crams three clauses into the setup and 'the list'
    # is a weak final word.
    ("You hit snooze on the gym, the diet, and the novel, so "
     "today I joined the list.", 7, 8, 6, 7),
    # The alibi premise with the act enacted, not explained: a
    # habitual lie to a named person (the boss), a grudge with
    # history in 'keep telling', and the whole strike delivered
    # as one deadpan final word. The owner is caught, personally,
    # in the last syllable -- and nothing follows the punch.
    ("You keep telling your boss I never went off, so this "
     "morning I finally didn't.", 9, 8, 10, 9),
]

# Polish round: wordings of the winning alibi premise, judged
# flaws-first against each other and against round 1's line.
# 'Honest excuse' and 'made it true' both explain the joke's
# mechanism; the winner enacts it instead -- the clock simply,
# finally, does the thing it was always accused of. 'Keep
# telling' carries the history of the grudge without a date or
# a day of the week to defend, 'your boss' is the one concrete
# everyday detail, and the sentence ends on the punch itself.
POLISH = [
    # Round 1's line as the control: concrete quote and date, but
    # a crowded snooze angle, no personal accusation, and a
    # landing ('at once') that closes the arithmetic rather than
    # catching the owner out.
    ("I stayed silent because you've taken 'five more minutes' "
     "from me every morning since 2019, and today I collected "
     "them all at once.", 7, 9, 8, 5),
    # Monday draft: the day adds routine but also an arbitrary
    # constraint, and 'one honest excuse' narrates the twist.
    ("Every Monday you tell your boss I never went off, so today "
     "I finally gave you one honest excuse.", 9, 8, 8, 9),
    # Mechanism spelled out: neat, but the clock explains itself
    # and the refusal stays abstract.
    ("You keep telling your boss I never went off, so today I "
     "made it true.", 9, 8, 9, 9),
    # Years of history up front: the grudge is explicit, but the
    # front-loaded setup reads writerly and delays the scene.
    ("For years you've told your boss I never went off, so this "
     "morning I finally didn't.", 8, 8, 10, 9),
    # 'Today' instead of 'this morning': one word shorter, but an
    # alarm clock strikes in the morning, and the plainer word
    # loses a little of the scene.
    ("You keep telling your boss I never went off, so today I "
     "finally didn't.", 9, 7, 10, 9),
    # The winner: habitual lie, named victim of the lie, grudge
    # in 'keep' and 'finally', and the strike itself as the
    # final word. Short enough that nothing dilutes it.
    ("You keep telling your boss I never went off, so this "
     "morning I finally didn't.", 9, 8, 10, 9),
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
