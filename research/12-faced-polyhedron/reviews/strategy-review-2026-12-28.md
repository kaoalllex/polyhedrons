# Strategy review 2026-12-28 (step 1 of the cycle: draft; the owner's decisions go to the end)

Labels follow `SPEC.md` §5; *seen* and *counted* mean NUMERICAL, planning only, and a search without a hit excludes nothing. Programs and numbers of this review: [checks](strategy-review-2026-12-28-checks/README.md), about four core-hours. *Code*: [the code on the axis](../ideas/I-261228-01-pattern-on-the-axis.md). *Orbit*: a pair of faces and its image under the half-turn.

## Owner digest

1. **Verdict: the target stays, the way changes.** 15 faces by growth with a half-turn is used up: 60 core-hours without a solid, while 16 faces come in 4. I propose to park it until there is a reason on paper. 13 faces stay parked.
2. **The night's search for 12 faces with 7 holes could not succeed.** It demanded that all six pairs of faces meet on the axis; then the number of holes is always even (our own lemma). The program is changed and finds what the night's rule could not see: 12 faces with 11 holes, one solid in about three core-minutes.
3. **First look with it, one core-hour: no solid with 9 or 7 holes.** At 9 holes one orbit of pairs is missing, at 7 two. Too short to say anything, and the fastest method, a given code, is not built for this case yet.
4. **New: three codes with 16 faces were foretold by a rule and all three carry solids**, 31 face maps that are in none of our lists (both exact checks passed). So the new solids with 16 faces are a kind of their own, built from independent switches.
5. **New: two laws without an exception in 751 solids.** No corner has three concave edges; and on the axis the shape of an edge follows from where it ends. They cut the codes for 15 faces from 143 to 2.7 million. No proof yet.
6. **Why 15 faces stop at 103 of 105 pairs**: in both dead ends the face on the axis can touch the second pair above it or the second pair below it, never both. Not a proof, but a precise question for paper.
7. **First item of the week: 12 faces with 9 and 7 holes**, one session, then one night.
8. **Needed from you**: yes or no to the four [questions](#questions-for-the-owner) at the end.

## Verdict on the strategy

The evidence supports the target (for which n is there a solid with n pairwise adjacent faces) and speaks against its order "15, then 13".

* **For**: every even n >= 8 is a theorem in Lean; a second kind of solids with 16 faces; tools that find a known size in seconds to minutes.
* **Against going on with 15 by growth**: the clean comparison of the night (same list, same time) gives three codes with solids for 16 faces and none for 15 in three places of X. This review added 112 codes made after the pattern of the real ones: at best 4 missing orbits, where a right code with 16 faces shows 3 or fewer within seconds.
* **What the week taught**: the jumps came from mathematics, not from hours. The rule of the axis gave a factor of 10, the code 90, the switches three new codes in minutes.
* **What would change the verdict**: a reason for the conflict at X (then the codes that avoid it get a night), a solid with an odd number of faces that is not grown from 7, or a proof that a half-turn needs n = 0 or 3 (mod 4).

## Week plan (ready for `ROADMAP.md`; branch `lab/2026-12-28` from `main`)

| # | Item | Kill rule | Next if it works | Budget | Model |
|---|---|---|---|---|---|
| 1 | **12 faces with 9 and with 7 holes** (new idea A; T D F G R 2 2 2 1 2, J 2). Growth from 8 faces with two silent pairs ([`silent.patch`](strategy-review-2026-12-28-checks/silent.patch)); then codes with silent pairs, each on its own, as in amendments 4 and 10 of E-261227-04. Control in the same run: 11 holes without a limit | fewer than 5 solids with 11 holes in 40 core-minutes (about 13 expected). Neither 9 nor 7 after the day part and one night: the question goes into the paper as open, with the measured rate for 11 | 9: witness and viewer; 7: `candidate-check` first, then the least number of holes with 12 faces is 7 (6 is excluded by a preprint, CLAIMED) | 1 session with at most 50 min on 8 cores, then 1 night on 8 cores | Opus high (a plan error costs a night) / Codex gpt-6-astra high; the night Sonnet medium / gpt-6.1-sol medium |
| 2 | **The second kind with 16 faces, put in order**: the 31 new solids into the registry, the three missing codes into I-261228-01, walks from them (do the families of maps join?), then its planes in one description, as was done for 11 faces | no description after one session | is there a member with 20 or 24 faces? a second rule for even n | 1 session, 50 min on 8 cores | Sonnet medium, the description Opus high / gpt-6.1-sol medium, gpt-6-astra high |
| 3 | **Law 1 on paper** (new idea B): no corner with three concave edges. First try to break it on states with few missing pairs, then a proof | neither after two sessions: it stays a conjecture | a page in `/proofs`, one clause more in every formula; then law 2 | 2 sessions, no cores | Opus max / gpt-6-astra high |
| 4 | **15 faces: the conflict at X on paper**, then a closing page. With 11 faces X touches the second pair on both sides, nearly side by side; in the dead ends with 15 it never touches both. Compare the drawings of the plane of X ([outlines](strategy-review-2026-12-28-checks/README.md#15-faces)) | no reason after one session: 15 with a half-turn is parked, page written | the codes that avoid the conflict get one night | 1 session, no cores | Opus max / gpt-6-astra high |
| 5 | **Shorter ledger**: STATUS 3c to 3bu (49 KB) and the old plans of ROADMAP (72 KB) into archive files, links checked with `trace.py`; the corrections of the audit below | none | none | half a session | Sonnet medium / gpt-6.1-sol medium |

Order: 1, 2, 3, 4, 5. **Single first item: 1.** Items 3 and 4 need no cores and fit beside the night of item 1.

## Answers to the seven questions

1. **Which codes are possible, and why does X miss a pair?** Two laws are found, not proved; codes behave like independent switches. The dead ends 3546435 and 2461354 are two sides of one conflict: force X to touch the second pair below it and it loses the second pair above it, and the other way round, with four more orbits (32 families; 29 at the price of six). 5 of 9 codes with two missing orbits lack one of these two pairs as well. A solver cannot close codes one by one: it refuses a wrong code with 11 faces in 16 s but does not find the right one in 40 s.
2. **15 faces with a threefold axis or without symmetry: parked.** With that axis none exist for 7, 9, 10 and 12 faces (complete or nearly complete lists), so there is neither a start nor a control. Without symmetry two thirds of the searches end undecided and the control 8 + 3 = 11 fails.
3. **Missing pairs are a poor guide, yes.** Better: missing pairs, edges and convex corners together. With 11 faces all 23 good states of the right code have 63 edges and 6 convex corners, wrong codes in a quarter of the cases. I also tried the price of forcing the missing pair: it fails its control with 11 faces. For 15 faces no guide helps, because the best states already look right.
4. **12 faces with 6 or 7 holes.** 6 with a half-turn is impossible (FD5, CERTIFIED). 7 needs two silent pairs. The night's rule forbade them; the free growth of 2026-12-27 allowed them without aiming at them (26 core-minutes, two missing orbits). With silent pairs, 32 core-minutes each: at most 9 holes comes to one missing orbit, at most 7 to two, no solid.
5. **A second rule behind the new solids?** Yes, as a kind of its own: three switches, eight codes, all eight with solids; its halves do not fit those of the old family (8 of 8 mixed codes fail). No sign of odd numbers in it, and it is no better start for 15: the night tried its inner solids.
6. **Programs that evolve a rule: close it.** Mutated codes did 25 times worse than met ones, and reading the codes gave in one hour what the evolution should have found. The even rule needs no second discovery.
7. **The next factor of speed** is not where the lack is. Known codes extended by switches give a new face map with 16 faces about once in a core-minute. For 15 faces the missing thing is a reason, not hours.

## Scored candidates (T D F G R, jump, cost to the first kill)

| Candidate | Score | J | Cost | Decision |
|---|---|---|---|---|
| A: two silent pairs, 12 faces with 9 or 7 holes (new) | 2 2 2 1 2 | 2 | 1 session, 7 core-h | item 1 |
| I-261228-01 code on the axis, with the switches | 2 1 2 2 2 | 1 | 1 session | item 2 |
| B: no corner with three concave edges (new) | 2 2 1 2 2 | 1 | 2 sessions | item 3 |
| H-261222-01, 15 faces: the conflict at X | 2 2 1 1 2 | 2 | 1 session | item 4, then parked |
| I-261222-03 a half-turn needs n = 0, 3 (mod 4) | 2 1 1 2 2 | 2 | 2 sessions | open, after item 3 |
| C: torn faces refused inside the solver, other axes (new; I-261227-14) | 1 2 1 1 2 | 1 | 1 session | reserve |
| I-261227-08 balance of forces (planes for the three full maps with 16 faces) | 1 1 2 1 1 | 0 | half a session | open, low |
| H-261223-02, 13 faces | 1 1 0 1 2 | 2 | no control | parked with 15 |
| H-261223-03 odd bundles; I-261223-02 dividing a face; I-261223-18 planes instead of faces | 1 1 1 1 2 | 2 | 1 night | park |
| I-261227-05 guessed outlines; -06 water; -09 hot and cold copies; -11 water level | 1 1 1 1 1 | 0 | 1 session | park: about 1,350 guesses for 15 faces without a hit, the rest unlikely by their own pages |
| I-261029-06 programs that evolve a rule (ROADMAP 13) | 1 1 1 1 1 | 2 | 1 session | close |
| I-261225-01, -02, -03, -04; I-261226-01 to -05; I-261227-12, -15 | | | | set to *tried*: each was run or became part of a program |
| E-261101-09 comparison with the encoding of a third party (strict problem) | 1 2 2 1 2 | 0 | 1 session | stays planned, only at the owner's word |

## New ideas (untested unless said)

* **A, two silent pairs**: a half-turn solid with 12 faces and an odd number of holes has exactly two pairs (or all six) whose edges miss the axis (PROVED-1, [parity](../../../proofs/parity.md) Lemma 5). Tested: the growth finds 11 holes within minutes.
* **B, no concave corner** (CONJECTURE, 751 solids): in a solid with pairwise adjacent faces no corner has three concave edges. Cheapest test: a closed polyhedron with few missing pairs that has one, and what stops it.
* **C, torn faces inside the solver**: [`formula.cpp`](strategy-review-2026-12-28-checks/formula.cpp) refuses faces in several pieces while it runs, about 250 a second with 11 faces, before 100 a minute with 15. Cheapest test: 15 faces with an axis of order 5, where a list of planes already says none; the answer would then hold without a list.
* **D, two different halves for one X** (CONJECTURE): an odd solid is half a code, X, and another half; with 11 faces the upper half is that of 8 faces with one pair more. For 15 faces 64 such codes failed; worth a second look only with a reason from item 4.

## Audit

* **A run that could not succeed**: `experiments/E-261227-04-fifteen-from-eleven/PLAN.md:152-157` looks for 7 holes under the rule of the axis, against `proofs/parity.md:48` and `ROADMAP.md:112`, which had it right. `CONCLUSION.md:20` blames the control; one line is to be added. Its control with 8 holes was also cut short (200 of 4,941 codes). Lesson: a plan for a number of holes names its number of crossings.
* **Thirteen amendments in one night** against at most two (`PROTOCOL.md:218`). They were committed before their runs and each named its reason, so nothing is wrong with the result; the rule does not fit a night that the owner hands over (question 4).
* **`SPEC.md:36` is out of date**: it still calls every n >= 9 except 11, 12, 16 and 24 open.
* **Follow-up chains that should stop**: the last pair of handles for 15 faces (32,527 maps refused, none open), guesses of outlines, tournaments of codes for 15.
* **Good, to be kept**: the clean comparison (same list, same time, a size that is known) made the negative of the night mean something.
* **Cost**: every session reads a ledger in which about 120 KB belong to parked targets (item 5).

## Credences (CONJECTURE, for the table in `ROADMAP.md`)

| Case | Old | New | Why |
|---|---|---|---|
| a solid with 15 faces exists | 0.60 | 0.45 | the most natural place for it, a half-turn over 11 or 12 faces, is searched with a valid control |
| a solid with 13 faces exists | 0.45 | 0.35 | 10 faces have no half-turn, 12 no threefold axis: both symmetries of 13 look empty |
| one formula for all odd n from 11 on | 0.30 | 0.15 | no known way leads from 11 to a larger odd number |
| 13 or 15 found by the end of January 2027 | 0.25 | 0.07 | no search with a chance is left before item 4 |
| 12 faces with 9 holes exist; with 7 holes | none | 0.50; 0.20 | 8, 10 and 11 exist; 9 came to one missing orbit in half an hour; 7 leaves only six edges to spare |

## Text for `STRATEGY.md` §1 (only with your yes)

"Order: odd n wait for a reason on paper (why X cannot touch the second pair on both sides); no growth for 15 or 13 faces before that. Second target since 2026-12-28: the least number of holes of a solid with 12 pairwise adjacent faces; 8 is known, 7 is open." The same line replaces "15 faces first, then 13" in `CLAUDE.md` and `AGENTS.md`.

## Questions for the owner

* **O1**: park 15 faces with a half-turn after item 4, and 13 with it?
* **O2**: 12 faces with fewer holes as second target, with one night for item 1?
* **O3**: write the note now? The even rule is proved in Lean and complete, the odd side waits. My advice: yes, one session for a first text, you decide later where it goes.
* **O4**: rules: in a night that you hand over, amendments are free if each is committed before its run; the row S1 in `SPEC.md` brought up to date; instead of a full cross-review a second session checks three claims only (7 holes and parity, the two laws, the three foretold codes)?

## The three things to do first

1. The day part of item 1 with its control. 2. The new solids with 16 faces into the registry. 3. Your word on O1 to O4; then the final version of this review and the plan in `ROADMAP.md`.
