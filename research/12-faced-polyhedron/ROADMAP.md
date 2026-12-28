# Roadmap: the experiment queue

**Target** (`STRATEGY.md` §1): for which n does a closed polyhedron with n pairwise adjacent faces exist? What is known: `STATUS.md` §0. **Order (owner, 2026-12-28)**: odd n wait for a reason on paper; the second target is the least number of holes of a solid with 12 faces (8 known, 7 open).

An experiment starts only from a row of this file with T + D >= 3 and a committed `PLAN.md`. Compute: the owner's laptop, at most 8 cores by day, 6 or 8 at night, at most 10 for all sessions together. Sampled misses need a measured power; solver answers without checked proofs are no family negatives. Run rules: `PROTOCOL.md`.

Old week plans, the queues for S0, S5 and S6, parked methods with what would reopen them, and the old credence tables are in [ROADMAP-archive.md](ROADMAP-archive.md), unchanged. Read it only when a task names a part of it, or before a parked method is taken up again.

## Scoring (pre-registration)

Each item is scored 0-2 on: **T** theoretical motivation, **D** discriminating power (do different outcomes
change the plan?), **F** cheap falsification test exists, **G** generalisation potential (a lemma for many
types?), **R** reproducibility (exact, archivable). Do not run anything with T + D < 3, however easy to
parallelise. Every item's `PLAN.md` states what SAT / UNSAT / timeout / near-miss would mean **before** it runs.

## Week plan (owner-approved 2026-12-28)

[Review](reviews/strategy-review-2026-12-28.md), its programs and numbers: [checks](reviews/strategy-review-2026-12-28-checks/README.md). Branch `lab/2026-12-28` from `main` after the merge of `lab/2026-12-27`.

| # | Item | Kill rule | Next if it works | Budget | Model |
|---|---|---|---|---|---|
| 1 | **Shorter ledger. Done 2026-12-28**: `STATUS.md` from 116 to 34 KB and `ROADMAP.md` from 105 to 7 KB, the rest moved unchanged into two archive files | | | done | done |
| 2 | **12 faces with 9 and with 7 holes** ([I-261228-02](ideas/I-261228-02-two-silent-pairs.md), H-261228-02; T D F G R 2 2 2 1 2, J 2). PLAN first. Growth from 8 faces with two silent pairs ([`silent.patch`](reviews/strategy-review-2026-12-28-checks/silent.patch)); then codes with silent pairs, each on its own, as in amendments 4 and 10 of [E-261227-04](experiments/E-261227-04-fifteen-from-eleven/PLAN.md). Control in the same run: 11 holes without a limit | fewer than 5 solids with 11 holes in 40 core-minutes (about 13 expected). Neither 9 nor 7 after the day part and one night: open question for the paper, with the measured rate for 11 | 9: witness and viewer; 7: `candidate-check` first, then the least number of holes with 12 faces is 7 (6 is excluded by a preprint, CLAIMED) | 1 session with at most 50 min on 8 cores, then 1 night on 8 cores | Opus high (a plan error costs a night) / Codex gpt-6-astra high; the night Sonnet medium / gpt-6.1-sol medium |
| 3 | **The note, first text** (owner, 2026-12-28: write it now). Pairwise adjacent faces for every even n >= 8, proved in Lean; the table of `STATUS.md` §0 with its labels; the solids with 11, 12 and 16 faces; what is open. Says plainly that AI systems wrote it and no person has reviewed it. [Outline](paper/OUTLINE.md): only C5 to C8 and what they need | none | the owner reads it and decides where it goes | 1 session, no cores | Opus high / gpt-6-astra high |
| 4 | **The second kind with 16 faces, put in order** ([I-261228-01](ideas/I-261228-01-pattern-on-the-axis.md); T D F G R 2 1 2 2 2, J 1): walks from the 31 new solids (do the families of maps join?), then its planes in one description, as was done for 11 faces | no description after one session | a member with 20 or 24 faces, a second rule for even n | 1 session, 50 min on 8 cores | Sonnet medium, the description Opus high / gpt-6.1-sol medium, gpt-6-astra high |
| 5 | **On paper, two questions.** (a) [Law 1](hypotheses/H-261228-01-no-corner-with-three-concave-edges.md): first try to break it on states with few missing pairs, then a proof. (b) Why X cannot touch the second pair on both sides with 15 faces, while it can with 11 ([outlines](reviews/strategy-review-2026-12-28-checks/README.md#15-faces)) | (a) neither after two sessions: it stays a conjecture. (b) no reason after one session: 15 faces with a half-turn is parked, page written | (a) a page in `/proofs`, a clause in every formula. (b) the codes that avoid the conflict get one night | 3 sessions, no cores | Opus max / gpt-6-astra high |

Order: 2, 3, 4, 5; 3 and 5 need no cores and fit beside the night of item 2. **Before item 2, half a session**: a second session checks three claims of the review, instead of a full cross-review (owner): that 7 holes need two silent pairs, the two laws, the three foretold codes.

**In reserve** (T + D = 3, no slot this week): [I-261228-03](ideas/I-261228-03-torn-faces-inside-the-solver.md) torn faces refused inside the solver, for other axes; [I-261222-03](ideas/I-261222-03-second-parity-invariant.md) a half-turn needs n = 0 or 3 (mod 4), after item 5; [E-261101-09](experiments/E-261101-09-encoding-comparison/) only at the owner's word.

## Parked, and what brings it back

| What | State | Back when |
|---|---|---|
| 15 faces, half-turn | LOW-YIELD@60 core-h of growth with a valid control (STATUS 3cr), 112 codes tried (3cs) | item 5 (b) gives a reason, then one night |
| 15 faces, threefold axis or no symmetry | no smaller solid with that axis, no control | a control exists |
| 13 faces | half-turn and threefold axis look empty (STATUS 3cp) | a search without symmetry finds 11 faces |
| Nine faces | complete search, no solid (STATUS 3ci) | only for a certificate |
| Eight faces at genus 4; genus at most ten on P1 and P2 | [archive](ROADMAP-archive.md) | the owner's word |
| S0, S5, S6 | `STRATEGY.md` §1, [archive](ROADMAP-archive.md) | the owner's word, or a method that transfers |

Parked methods are not banned: a new run says in its `PLAN.md` what is different ([table](ROADMAP-archive.md#parked-methods-budget-or-power-limits-not-refuted)).

## Decision point

Spectrum problem (owner, 2026-12-28; all CONJECTURE, planning weights of AI sessions, not evidence). Tables for S0, S5 and S6: [archive](ROADMAP-archive.md#decision-point).

| Case | Credence | Before | Evidence in one line |
|---|---|---|---|
| a solid with 15 pairwise adjacent faces exists | 0.45 | 0.60 | the most natural place for it, a half-turn over 11 or 12 faces, is searched with a valid control |
| a solid with 13 faces exists | 0.35 | 0.45 | 10 faces have no half-turn, 12 no threefold axis: both symmetries of 13 look empty |
| one formula for all odd n from 11 on | 0.15 | 0.30 | no known way leads from 11 to a larger odd number |
| 13 or 15 faces found by the end of January 2027 | 0.07 | 0.25 | no search with a chance is left before item 5 (b) |
| 12 faces with 9 holes exist | 0.50 | none | 8, 10 and 11 exist; 9 came to one missing orbit in half an hour |
| 12 faces with 7 holes exist | 0.20 | none | only six edges to spare |

Exploration: one run in two is an *explore* run (`STRATEGY.md` §2).
