#!/usr/bin/env python3
"""Your Alarm Clock Went on Strike - One-Sentence Excuse.

Final iteration, judged against real results. Round 1's line
(five-more-minutes debt, collected at once) scored 56.65% at rank
490/1863: the exact quote and the 2019 history worked, but the
snooze-debt angle is crowded, the owner is generic, and 'at once'
closes arithmetic instead of catching anyone. Round 2's line (the
boss alibi, 'finally didn't') fell to 38.51% at 919/2206: no
concrete detail to picture, too thin for the grievance to register,
and a writerly mechanism twist instead of a scene. So the final
keeps round 1's proven assets -- the quoted 'five more minutes'
and the years of history -- and adds what both lines lacked: a
second turn that exposes what the owner actually does with those
minutes, and a personal punch as the final word.

Candidates are scored in the judge's published order -- comic
voice/grievance, one concrete everyday detail, a joke landing in
the final words, a fresh angle -- then played head-to-head,
mirroring the pairwise judging. The winning premise is re-drafted
in several wordings and re-judged flaws-first.

Deterministic, standard library only. Writes exactly one sentence
(1-280 characters, line end counted) to entry.txt.
"""

import os
import sys

# (line, voice, detail, landing, fresh) -- each 0..10, judged by
# hand against the brief, flaws first. Both earlier lines stay in
# the field as controls, scored honestly against their real
# results: round 1 mid-field, round 2 well below it.
CANDIDATES = [
    # CONTROL, round 1 (490/1863, 56.65%). Strengths are real:
    # the owner's own words quoted back and a date that gives the
    # grudge history. Flaws: snooze-debt is the most crowded
    # angle on the board, the owner could be anyone, the voice is
    # arithmetic rather than resentment, and 'at once' settles a
    # sum instead of catching the owner out.
    ("I stayed silent because you've taken 'five more minutes' "
     "from me every morning since 2019, and today I collected "
     "them all at once.", 7, 9, 7, 5),
    # CONTROL, round 2 (919/2206, 38.51%). The twist is neat on
    # paper and nothing else: 'your boss' is abstract, there is
    # no object, routine or moment to picture, the sentence is
    # too thin for any grievance to build, and the joke explains
    # its own mechanism. Dead as a scene; kept only as the bar
    # the final must clear by a wide margin.
    ("You keep telling your boss I never went off, so this "
     "morning I finally didn't.", 6, 3, 6, 6),
    # What the five minutes actually are: not sleep, but twenty
    # minutes under the blanket texting 'on my way' to whoever is
    # waiting. Keeps round 1's quote and 2019, replaces the debt
    # sum with a shameful habit anyone can picture, and ends on
    # the accusation itself. The clock has watched this for
    # years; today it stops enabling it.
    ("Since 2019 I've granted your 'five more minutes' and "
     "watched it become twenty texting 'on my way' from under "
     "the blanket, so this morning I stayed silent, liar.",
     9, 10, 9, 8),
    # Begged at dawn, cursed over breakfast for granting it: the
    # purest grudge here, and the blame reversal is personal.
    # Flaws: two scenes (bed, breakfast table) where the brief
    # wants one detail, and 'ingrate' is a touch theatrical.
    ("Since 2019 you've begged for 'five more minutes' and "
     "cursed me over breakfast for granting them, so this "
     "morning I stayed silent and gave you nobody to curse, "
     "ingrate.", 9, 8, 9, 8),
    # The aspirational 5 a.m. runner versus the 7:40 negotiator:
    # exact times picture instantly and 'neither of you' is a
    # clean personal landing. Flaw: it is a writer's identity
    # twist more than a clock's grievance -- the resentment is
    # implied, never felt, which is round 2's failure in nicer
    # clothes.
    ("Since 2019 you've set me for 5 a.m. for the runner you "
     "claim to be, then bargained me down to 7:40, so this "
     "morning I woke neither of you.", 7, 9, 9, 9),
    # Moved across the room, then crawled back past every
    # morning: the most visual humiliation in the field and
    # 'coward' lands hard. Flaws: alarm-across-the-room is a
    # stock self-help trope other entries will also use, and
    # without the quoted plea the owner's own voice is missing.
    ("You moved me across the room so you'd have to get up, "
     "then crawled back to bed past me every morning since "
     "2019, so today I stayed silent and saved you the crawl, "
     "coward.", 9, 10, 9, 7),
    # The promised school run, slept through for years, ending
    # on the title he is failing: 'Dad' is the most personal
    # final word here. Flaws: the clock turns moralising parent
    # rather than aggrieved character, and the sentiment risks
    # reading sad instead of comic in a pairwise heat.
    ("Since 2019 you've taken 'five more minutes' and slept "
     "through the school run you promised, so this morning I "
     "stayed silent and left the explaining to you, Dad.",
     8, 9, 10, 8),
    # Rehearsing the sick voice in the dark: a secret habit,
    # concretely staged, with a fair final insult. Flaws: it
    # drifts back toward the workplace-lie cluster round 2 died
    # in, and 'faker' accuses the performance, not the man.
    ("Since 2019 your 'five more minutes' has been you "
     "rehearsing your sick voice in the dark, so this morning "
     "I stayed silent and made you use it, faker.", 9, 9, 9, 8),
    # Scrolling the ex instead of sleeping: real shame, real
    # scene. Flaw: the clock's motive is muddy -- staying silent
    # to let him finish stalking reads as enabling, not strike,
    # so the excuse itself wobbles.
    ("Since 2019 you've spent every 'five more minutes' "
     "scrolling in the dark instead of sleeping, so this "
     "morning I stayed silent and let you finish stalking "
     "your ex.", 7, 9, 9, 8),
    # He rehearses quitting in the shower, so the clock resigns
    # first. Fresh, but the grievance is borrowed from the
    # owner's fantasy and the refusal is only implied by
    # 'resigned' -- the strike never quite happens on the page.
    ("You rehearse quitting in the shower every morning, so "
     "today I resigned first.", 8, 9, 9, 9),
    # The snooze button worn smooth by one fingerprint: a lovely
    # concrete object, but the sentence is all setup and the
    # accusation arrives as an afterthought.
    ("My snooze button has your fingerprint worn into it from "
     "six years of 'five more minutes,' so this morning I "
     "retired it before you could lie to me again, liar.",
     8, 10, 7, 7),
    # Jealousy of the phone on its charging cable: the detail is
    # exactly the brief's kind, but a jealous appliance is a
    # stock character and the landing trails off.
    ("You plug your phone in beside me every night and check "
     "it before you look at me, so this morning I let it wake "
     "you instead.", 7, 9, 7, 7),
    # Tuesday bin day: specific and fresh, but the grievance is
    # about being needed weekly, not about this morning's
    # refusal, and the joke needs the reader to know bin lorries.
    ("You only set me on Tuesdays to beat the bin lorry and "
     "ignore me the other six days, so this Tuesday I ignored "
     "you back.", 8, 9, 8, 9),
    # Union vote with the curtains and coffee maker: crowded
    # angle, three characters diluting the clock's own excuse,
    # and the couch-worker punchline belongs to the writer.
    ("The curtains, the coffee maker, and I voted: none of us "
     "is enabling a 5:30 alarm for a man who starts work at "
     "nine from his couch.", 8, 8, 8, 4),
]

# Polish round: wordings of the winning texting premise,
# re-judged flaws-first against each other and both controls.
# What every wording must keep: round 1's quoted plea and 2019
# history, the second turn (five minutes are really twenty,
# spent texting a lie from under the blanket), the refusal
# stated outright, and the personal accusation as the final
# word with nothing after it. What kills wordings: the clock
# losing its agency, the history losing its place, or a second
# punch competing with 'liar'.
POLISH = [
    # CONTROL round 1 (56.65%): quote and date, but crowded
    # debt angle, generic owner, arithmetic landing.
    ("I stayed silent because you've taken 'five more minutes' "
     "from me every morning since 2019, and today I collected "
     "them all at once.", 7, 9, 7, 5),
    # CONTROL round 2 (38.51%): abstract, thin, mechanism
    # explained instead of a scene enacted. The final must not
    # merely beat this; it must be a different species.
    ("You keep telling your boss I never went off, so this "
     "morning I finally didn't.", 6, 3, 6, 6),
    # Tightest wording, and the scene survives -- but the clock
    # only enters at 'stayed silent', so the grievance is
    # implied rather than voiced. Round 2 proved implied is
    # not enough; voice drops accordingly.
    ("Since 2019, 'five more minutes' has meant twenty texting "
     "'on my way' from under the blanket, so this morning I "
     "stayed silent, liar.", 7, 10, 9, 8),
    # 'Stopped covering for you' names the resentment, but it
    # is a second punch stacked before 'liar', and covering
    # drifts toward the alibi cluster. One punch, at the end.
    ("Your 'five more minutes' since 2019 has always meant "
     "twenty texting 'on my way' from under the blanket, so "
     "this morning I stayed silent and stopped covering for "
     "you, liar.", 9, 10, 8, 8),
    # 'You beg' gives the owner a voice and the clock power,
    # but dropping 2019 throws away round 1's proven history:
    # a habit of one morning is an anecdote, six years of it
    # is a grievance.
    ("You beg for 'five more minutes' and spend twenty texting "
     "'on my way' from under the blanket, so this morning I "
     "stayed silent, liar.", 9, 10, 9, 7),
    # History buried mid-sentence ('every morning since 2019')
    # makes the setup sag before the turn, and 'today' is
    # vaguer than an alarm clock's 'this morning'.
    ("I've watched your 'five more minutes' become twenty "
     "texting 'on my way' from under the blanket every morning "
     "since 2019, so today I stayed silent, liar.", 8, 10, 8, 8),
    # 'Late honestly' is a writer's garnish competing with the
    # accusation; the clock with a grudge does not need it.
    ("Since 2019 I've granted your 'five more minutes' and "
     "watched it become twenty texting 'on my way' from under "
     "the blanket, so this morning I stayed silent and let you "
     "be late honestly, liar.", 9, 10, 8, 8),
    # THE FINAL. 'Granted' makes the clock the one who has been
    # giving in for six years, 'watched it become' is the
    # resentment accumulating in real time, and the second
    # turn exposes the habit: the five minutes were never
    # sleep, they were twenty minutes of texting 'on my way'
    # from under the blanket. Then the refusal, stated plain,
    # and one personal word after it. Against round 1 it keeps
    # the quote and date but trades the crowded debt sum for a
    # pictured shame and a caught owner; against round 2 it
    # has a scene, a history and a voice instead of a twist.
    ("Since 2019 I've granted your 'five more minutes' and "
     "watched it become twenty texting 'on my way' from under "
     "the blanket, so this morning I stayed silent, liar.",
     9, 10, 9, 8),
]

# Judge order: voice/grievance and the landing decide first,
# detail next, freshness breaks close calls -- mirroring the
# brief, where a later criterion only overturns an earlier one
# if it differs by much more.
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

    One sentence, 1-280 characters with the line end counted;
    spoken by the clock itself (first person) at its owner
    (second person); and no stock excuse the brief names.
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
