# Strategy review 2026-12-25, final version (step 3 of the cycle): 15 faces first, with a repaired search

Inputs: the [draft](strategy-review-2026-12-25.md), the [cross-review](strategy-review-2026-12-25-cross.md) and the files they cite. New runs: [final checks](2026-12-25-final-checks/README.md), 1.3 core-hours.
NUMERICAL or UNSAT-SOLVER, planning only, unless a label says otherwise. Draft, cross-review and this text come from three sessions of one model (Claude Opus 5.6), so the weight lies on the runs.

## Owner digest

1. **The target and the order stay**: for which n is there a solid with n pairwise adjacent faces; next 15, then 13. No new solid.
2. **The cross-review is right: the search for 15 was nearly blind. The cause is found and repaired.** Every walk began at the same planes. With a random start the control finds a solid with 11 faces about every two core-minutes; the old settings found one in 67 when the cross-review repeated them.
3. **One control of the draft was not blind**: two of its four start solids were cut out of known solids with 12 faces, so it looked four times too good.
4. **The filter "at most 12 exceptions" goes, without a replacement.** It loses all 80 known solids of a sample.
5. **New: first places for 15 faces.** On 494 types with 12 faces the beam can lie exactly as it does in the solids with 11 faces, in 3,952 of 59,280 places. One night visits each of them about 18 times.
6. **First item**: by day the control, then the even rule with 12 faces and a beam (5 + 45 + 30 minutes on 8 cores). Night 1 follows only if the control passes.
7. Unchanged: 13 faces as 10 + 3, the reason behind the gluing, Lean after the nights, Codex reads one page.
8. **Needed from you: yes to the week plan and to the text of `STRATEGY.md`**, both below.

## Points of the cross-review (A accepted, R rejected, U unresolved)

| Point | Verdict and evidence |
|---|---|
| M1: the control for 11 faces was not repeated | **A, other cause.** Not the depth but the start. In the right places 1 of 1,072 short walks finds a solid from the old start, 7 of 973 from a random one ([table](2026-12-25-final-checks/README.md#the-start)) |
| M1, M2: mix short and deep walks | **R.** With a random start 40 types per walk are enough: about as many solids per second as deep walks for 11 faces, more for 12, and 80 times as many visits |
| M2: for 12 faces short walks are better | **A, explained**: K3 and K4 in `solids-8.txt` are eight planes of known solids with 12 faces. From K1 and K2 the short walks fail as with 11 faces (1 of 1,045; random start 7 of 898) |
| M3: `EXC=12` loses the known types | **A, stronger**: limit 12 loses 80 of 80, limit 32 loses all 40 glued with K3 and K4 only, and it saves time for the even rule only. So no limit anywhere, and one setting for control and search |
| M4: budget and kill rule of item 1 have no meaning | **A.** The unit is now a walk per place, with a measured price (2.4 s in the first places, 0.43 s on average) |
| Kill rule "6 of 8 runs of 5 minutes" | **A, changed.** With the longer list of places it would stop a working search too often. New: about 20 walks with a solid expected in 40 core-minutes, fewer than 8 is a failure (probability 0.1 % if the rate is right, 22 % if it is half) |
| Night 1 in three equal parts | **R.** First places instead: there 95 % of the types pass both filters that all known solids with 11 faces pass, over all places 40 % |
| M5: the pattern "even + 3" rests on 11 alone | **A**, runs repeated (one covering pair; 15 of 169 random triples). Corrected on the blocks page; idea file with this approval |
| M6: K1, K2, K3 are one solid | **A**, repeated with exact signs. It is the reason for the first places |
| M7: the even rule with 12 faces and a beam | **A.** Its 72 core-minutes had the old start and say nothing; repeated first in item 1, because it is cheap and a hit would point to a formula. By the filters its first places are no better than the others (13 and 14 %), so I expect less of it than of the other types |
| Lemma on rotations, planted errors, reports a and b, end of the search "beside it" | **A.** FD15 stays PROVED-1; H-261223-02 loses "except 13 itself" |
| Threefold scan: "as much again would finish" | **U**, of no weight while the scan has low priority |
| Palomar wants a named person | **U**, its rules were not read. Your decision, and only after the pilot has worked |

## Week plan (for `ROADMAP.md`; branch `lab/2026-12-25`)

| # | Item | Kill rule | Next if it works | Budget | Model |
|---|---|---|---|---|---|
| 1a | **15 faces: control, then the even rule with 12 faces and a beam** (E-261225-01, I-261225-01; T D F G R 2 2 2 2 2, jump 2). PLAN and runner on `glue.cpp`: random start (10,000 steps, 30,000 for the rule), 40 types per walk, both filters of 11 faces, walks, types and cut searches recorded for each place. Control: 8 blind runs of 5 min for 11 faces with the command of the night. Then the 8 first places of the rule for 45 min, its other 112 places for 30 min | fewer than 8 walks with a solid with 11 faces: no search for 15 until that is explained | `candidate-check`; without a solid 1b | 1 session, 80 min on 8 cores | Opus high (a plan error costs a night) / Codex gpt-6-astra high |
| 1b | **Night 1**: the 3,952 first places, all equally often. **Night 2** (decided in O2, only if the control of night 1 passes): the other 55,328 places of the 494 types, about 7 walks each. The control runs inside each night | control as in 1a: night invalid. No 15 after both: this form is parked with its walks per place, item 2 is next | `candidate-check`, then 19 faces | 2 nights, 8 h on 6 cores | Sonnet medium, a hit Opus high / Codex gpt-6.1-sol medium, a hit gpt-6-astra high |
| 2 | **13 faces as 10 + 3** (I-261225-02), without symmetry. First the control 8 + 3 = 11 without the half-turn, with random starts, and its price | more than one core-hour for each hit of the control | a night on the solids with 10 faces | 1 session | Opus high / Codex gpt-6-astra high |
| 3 | **Why does the beam fit?** Write the known beam in the coordinates of the even rule with 8 faces (bundles 2, 2, 2, 2). Does the same formula work for 2, 2, 4, 4? After 1a, which says whether a beam fits there at all | no description after two sessions | solids with 15 and 13 faces directly, then a formula for odd n | 2 sessions by day | Opus high / Codex gpt-6-astra high |
| 4 | **Nine faces**: the three new controls (C4 to C6) into both programs, run once | a control fails: the claim about nine faces is on hold | none | half a session | Sonnet medium / Codex gpt-6.1-sol medium |
| 5 | **Pilot in Lean**, after the nights (O3), as in the draft | as in the draft | the even rule as a theorem | 2 sessions | Opus high / Codex gpt-6-astra high |

Order: 1a, night 1, by day 3, 2, 4, night 2 after night 1 has been read, 5 last. Outside the lab, by your word: Codex (gpt-6-astra high) reads the page on [rotations](../../../proofs/rotations.md) and nothing else, when its weekly limit has been renewed. A gap puts FD15 back to open.
**What night 1 can say.** With 11 faces one walk in a hundred at a right place finds a solid. If that also holds for 15 (CONJECTURE), night 1 finds a single right gluing with probability 0.30, four with 0.76, ten with 0.97. A night without a solid is therefore no exclusion.

## Text for `STRATEGY.md`, `CLAUDE.md`, `AGENTS.md`

* §1, current target (O1): "Known: 4, 7, 11 and every even n >= 8 (`/proofs`, PROVED-1). None for 5 and 6 (PROVED-1) and for 9 (complete search with two programs, UNSAT-SOLVER, no theorem). Open: every odd n >= 13. Success is a first solid at a new n (checks as before), a rule for infinitely many **odd** n, or a proof that excludes an odd n or a residue class.
  Order: 15 (a solid with 12 faces and a beam of three planes), then 13 (10 and a beam), by day the reason why the beam fits." Basis: this review. *New against O1: "odd" in the definition of success, since the even case is done.*
* §1, nine faces: "Closed at solver level since 2026-12-24: no solid in the complete list of arrangements (STATUS 3ci); with a symmetry excluded (FD14). The routes of November stay parked."
* §1, compute, new: "at most 8 cores by day, 6 or 8 at night, 7 while another session computes". *These are your rules of 22 and 24 December; so far only the memory of the Claude sessions has them.*
* `CLAUDE.md` and `AGENTS.md`: the same known n in one line, week plan "15 faces first, then 13", without the cancelled night.
* Log: "2026-12-25 (owner's approval of this review, cycle step 3; draft, cross-review and final version by Claude): target unchanged, known n brought up to date, 15 before 13 by gluing with a repaired search, two nights, then a pilot in Lean. Stance and S0 parking unchanged."

## Credences (CONJECTURE, for the table in `ROADMAP.md`)

A solid with 15 faces 0.60, with 13 faces 0.45, one formula for all odd n from 11 on 0.30: as in the draft. 13 or 15 found by the end of January 2027: 0.25, as in the cross-review; the price is known again, but whether 15 is of this form is not.

## Owner's decision

2026-12-25: yes to the week plan and to the text of `STRATEGY.md`, with "odd" in the definition of success and the core limits. Applied the same evening.
