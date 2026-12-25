# Strategy review 2026-12-25 (step 1 of the cycle: draft; the owner's decisions are at the end)

Labels follow `SPEC.md` §5. Everything called *seen* or *counted* is NUMERICAL or UNSAT-SOLVER, planning only; a search without a hit excludes nothing.
Reading and first proposals: [notes of 2026-12-24](strategy-review-2026-12-24-notes.md). Checks of this review with programs and commands: [2026-12-25-blocks](2026-12-25-blocks/README.md).

## Owner digest

1. **Verdict: the target stays** (for which n is there a solid with n pairwise adjacent faces). Next number: 15, then 13. No new solid was found while this was written.
2. **New: how the known solids are built.** A solid with 11 faces is one with 8 and one with 7 faces laid over each other with four common planes: 8 + 7 - 4 = 11. In the same way 8 + 8 - 4 = 12 and 12 + 8 - 4 = 16.
   Three planes that turn 8 into 11 are a thin beam along the crossing of two plates. Two other sessions that saw the solids but not our ideas found the same by themselves.
3. **It fits what exists and what does not**: 7 = 4 + 3 and 11 = 8 + 3 exist, 5 = 2 + 3 and 9 = 6 + 3 do not, because no solid has 2 or 6 faces. Next would be 15 = 12 + 3 and 13 = 10 + 3. 15 comes first because its search is fast: it can use a half-turn, and its controls work blindly.
4. **New lemma ([PROVED-1](../../../proofs/rotations.md)): a rotation of order k >= 4 needs n divisible by k and n >= 2k.** For 13 faces only the half-turn and the threefold rotation remain. This settles one of the two open symmetry scans; the other (15 faces, threefold with half-turns) is about half done, no solid so far.
5. **Planted errors** in the two nine-face programs: the old controls catch 44 of 50, three new ones the other six, and the real programs pass all of them. The claim about nine faces stands on better ground ([page](2026-12-25-planted-errors/README.md)).
6. **Found and repaired**: a control of 2026-12-24 passed only by luck of its seed, and one sentence about solids with 11 faces was wrong. No published statement is touched.
7. First item of the week: **15 faces by gluing**, one session of preparation, then at most two nights. The same program must find 11 and 12 faces blindly in the same night.
8. The old backlog is parked as agreed: 118 ideas, 30 hypotheses and 20 experiments, each with one line why.
9. **Decided by the owner on 2026-12-25: yes to all four** [cards](#questions-for-the-owner): (O1) the text of `STRATEGY.md` §1; (O2) the two nights; (O3) the pilot in Lean, after the nights; (O4) the lemma in `/proofs`, done.
10. Not done yet: the cross-review (step 2 of the cycle).

## Verdict

The evidence since 2026-12-22 supports the target. Even n >= 8 are done (PROVED-1), nine has no solid in two complete searches, 11 is one family. What was missing is a reason why 7 and 11 exist and 9 does not. Gluing gives a pattern, not yet a reason: every odd solid known is an even one with a beam of three planes.
What would change the verdict: a search by gluing that finds 11 and 12 faces blindly in the same run but no 15 after ten thousand balanced types in every class of places. Then 13 = 10 + 3 comes first.

## Week plan (ready for `ROADMAP.md`)

| # | Item | Kill rule | Next if it works | Budget | Model |
|---|---|---|---|---|---|
| 1 | **15 faces by gluing** ([I-261225-01](../ideas/I-261225-01-growth-by-four.md)). PLAN and runner on `glue.cpp`: first a beam on all 3,350 types with 12 faces (12 + 7 - 4), then 11 with 8 faces over the nine quadruples that allow balance; every class of places gets the same number of balanced types. Blind controls in the same run: 11 and 12 faces | fewer than 10 types with 11 or 60 with 12 faces per core-hour: run invalid. No 15 after 10,000 balanced types per class: park this form with the measured rate | `candidate-check`, then 19 faces with the same program | 1 session, 2 nights | Opus high (a plan error costs a night) / Codex gpt-6-astra high; the night itself Sonnet medium / gpt-6.1-sol medium |
| 2 | **13 faces as 10 + 3** ([I-261225-02](../ideas/I-261225-02-beam-on-ten-faces.md)), without symmetry: first the control, a beam on a solid with 8 faces found again without the half-turn | the control needs more than an hour per hit on one core | a night on the solids with 10 faces | 1 session | Opus high / gpt-6-astra high |
| 3 | **Why gluing works**: from the integer planes describe what happens at the four common planes; is there a formula for a beam on every solid of the even rule? Then all odd n from 11 on would be settled at once | no description after two sessions | build 15 and 13 faces directly | 2 sessions by day | Opus high / gpt-6-astra high |
| 4 | **Nine faces, stronger controls**: put the cases that the planted errors showed into both programs' controls, run them once; the lemma as a page in `/proofs` | a control fails: the claim about nine faces is on hold until it is explained | none | 1 session | Opus medium (claims about our largest result) / gpt-6-astra medium |
| 5 | **Pilot in Lean**, only after the owner's yes (O3): the definition, clause by clause, frozen before any proof; known solids as true examples, definitions with one clause left out as false ones; then the solid with 10 faces | no definition that a second session reads back correctly after two sessions | the even rule as a theorem in Lean, entered in the registry Palomar | 2 sessions | Opus high / gpt-6-astra high |

Order: 1, by day 2 to 4. Item 1 is the single first item.

## Scored candidates (T D F G R, jump, cost to the first kill)

| Candidate | Score | Jump | Cost | Decision |
|---|---|---|---|---|
| 15 faces by gluing (I-261225-01, H-261222-01) | 2 2 2 2 2 | 2 | 10 to 40 core-h | item 1 |
| Formula behind the gluing | 2 1 1 2 2 | 2 | 2 sessions | item 3 |
| 13 faces as 10 + 3 (I-261225-02, H-261223-02) | 2 2 2 2 2 | 2 | 1 session | item 2 |
| 16 faces blindly, as control of the same size | 1 2 2 1 2 | 0 | over 30 core-h | not now: one exact search takes 3 s |
| Pilot in Lean | 2 1 2 2 2 | 0 | 2 sessions | item 5, owner |
| Threefold rotation, 13 and 15 faces | 1 1 2 1 2 | 2 | 7 core-h | no run: T + D < 3, except for the tetrahedron no known solid has a rotation of odd order |
| Sides first (I-261225-03) | 1 1 2 2 2 | 1 | 1 session | no run yet, T + D < 3 |
| Planes with two faces (I-261223-18) | 1 1 2 1 2 | 1 | 1 core-h | stays open, no run |
| Second parity invariant (I-261222-03) | 1 1 1 2 2 | 2 | 1 session | stays open |
| Dividing a face with 2n - 4 edges (I-261223-02) | 1 1 1 1 2 | 2 | 1 session | stays open, low |
| Odd bundles near a tetrahedron (H-261223-03) | 1 1 1 1 2 | 2 | 1 night | stays open, low: every test so far was negative |
| More families with 16 faces (H-261222-02) | 1 1 1 1 2 | 0 | 1 night | stays open |
| Twelve faces, strict problem: comparison with arXiv:2612.22739 (E-261101-09) | 1 2 2 1 2 | 0 | 1 session | stays planned, only at the owner's word |

Parked on 2026-12-25 by title, not by reading: 42 old ideas that had been tried, 76 that had not, 30 hypotheses, 20 experiments, almost all for the strict problem with 12 faces. None of the 118 titles described an idea that failed for lack of a tool that exists now and serves the present target.
The 15 ideas since 2026-12-22, one by one: eight are done, three parked, four stay open.

## New ideas

* **[I-261225-01](../ideas/I-261225-01-growth-by-four.md)**: growth by gluing, see above. Cheapest test: item 1.
* **[I-261225-02](../ideas/I-261225-02-beam-on-ten-faces.md)**: 13 faces as a solid with 10 faces and a beam. Cheapest test: item 2.
* **[I-261225-03](../ideas/I-261225-03-sides-first.md)**: choose the inner sides first, then fill cells by the monotone rule (from a fresh session).
* **[I-261225-04](../ideas/I-261225-04-symmetry-as-a-filter.md)**: which symmetries are left for odd n, as a filter for every search (proved, needs no run).
* Literature: balanced planes are the Gale dual of neighbourly polytopes. The books have constructions, but no lists for 12, 14 or 16 planes and no result about the number of holes. Five rows added to [`literature/README.md`](../literature/README.md).

## Answers to the questions for the lead

* **Known n in the guiding texts** are out of date in `STRATEGY.md` §1, `CLAUDE.md` and `AGENTS.md`. Proposed text: see O1.
* **`lrat-check` accepts an empty clause without a conflict**: known upstream since September (issue 42 and pull request 43 of drat-trim). Nothing to report.
* **The 21 experiments shown as planned**: 20 are parked, E-261101-09 stays planned.

## Audit

* **A control with one seed is no control.** `scan.cpp` found 0 to 3 of the expected types depending on the seed; the page of 2026-12-24 quotes the seed that gave 3. The cause was an incomplete name of a type; it is repaired, and the odd cases were not affected ([details](2026-12-25-blocks/README.md#rotation-groups)). Rule for the plans: a blind control runs with at least three seeds, and the expected number is stated before.
* **"One and the same type"** for the ten planes inside a solid with 11 faces was wrong: one complex, 12 arrangements. Corrected in the page, two idea files and one program.
* **Blind runs**: all runs of `pairx.cpp` on 2026-12-24 had a limit below the value of the known solids. Rule: a filter is first applied to all known solids.
* **Prices**: the scan with a threefold rotation and half-turns for 15 was priced at five core-hours. After 5.3 it holds 3.7 million types, none with a solid, and one random set in eight is still new; about as much again would finish it.
* **Compute of this review**: about 25 core-hours (estimate, with the three helper sessions) in the background, by the owner's order of 2026-12-24; the skill allows ten minutes per check otherwise.

## Credences (guesses of one session; not adopted before)

| Statement | Proposed | One line |
|---|---|---|
| a solid with 15 faces exists | 0.60 | fits both patterns, 12 + 3 and 11 + 4; six kinds of search missed it, all far from complete |
| a solid with 13 faces exists | 0.45 | fits 10 + 3; never searched in this way |
| one formula for all odd n from 11 on | 0.30 | two cases of the pattern, 4 + 3 and 8 + 3 |
| found by the end of January 2027: 13 or 15 faces | 0.30 | the blind controls of the method pass at 11 and 12 faces |

## Questions for the owner

* **O1, text of the strategy.** Replace in `STRATEGY.md` §1 "Known: 4, 7, 8, 11, 12 and 16" by "Known: 4, 7, 11 and every even n >= 8 (`/proofs`, PROVED-1); none for 5 and 6 (PROVED-1) and for 9 (complete search, UNSAT-SOLVER). Open: odd n >= 13", and "Order: 15 faces and new 16-face families, then 9 and 10, ..." by "Order: 15 (12 + 3), then 13 (10 + 3), by gluing". The same facts in one line each in `CLAUDE.md` and `AGENTS.md`, without the cancelled night. *Recommended: yes.* Others: change nothing; discuss first.
* **O2, two nights for 15 faces** (six cores, eight hours each) after the plan is committed. *Recommended: yes*, the second only if the control passes in the first. Others: one night; none.
* **O3, pilot in Lean.** There is now a goal: the public registry Palomar takes statements proved in Lean 4 without a referee, also proofs written by an AI. The even rule could go there; the nine-face search could not, because the registry forbids the needed kind of computation. *Recommended: yes, item 5, after the nights.* Others: not now; never.
* **O4, the lemma on rotations as a page in `/proofs`** (a short proof, one page). *Recommended: yes.* Others: keep it in the research folder.

## Three things to do first

1. Cross-review of this draft. 2. The final version, which applies O1 to `STRATEGY.md`, `ROADMAP.md` and `STATUS.md`. 3. PLAN for item 1.

## Owner's decisions

2026-12-24, before this draft: agreed to 15 before 13, the two open symmetry scans, planted errors for the nine-face searches, the order of work for Lean if it is started, and the clean-up; a fresh session was approved.
2026-12-25, on this draft: yes to O1, O2 (the second night only if the control of the first passes), O3 (after the nights) and O4. O1 is applied with the final version, as the cycle says. The owner also asked whether a Claude model may write the cross-review instead of Codex.
