# Strategy review 2026-12-22 (draft for the owner, step 1 of the cycle)

Labels follow `SPEC.md` §5. Misses of the random search are NUMERICAL evidence, never exclusions. UNSAT-SOLVER is planning only.
"Exact check" means exact arithmetic by a script of this session that `verify_all.py` does not repeat, so it is below the label EXACT.
Tools, logs and objects: [`2026-12-22-joint-annealing/`](2026-12-22-joint-annealing/) (run the scripts from that folder).

## Owner digest

1. **Result: two new closed polyhedra in which every two faces share an edge, with 11 faces (genus 8) and with 16 faces (genus 21)**, both EXACT
   ([data and scope](../witnesses/README.md)). The searched literature has such solids for 4, 7, 8 and 12 faces only.
2. Both are S1 objects: some pairs share several edges. Neither solves the strict 12-face problem.
3. Three programs that share no code accept each of them. No human has reviewed them. Novelty rests on searches that found nothing.
4. Verdict: change the target. The present one (12 faces, genus at most 10) has 231 of 236 cases UNSAT-SOLVER. The strict problem
   is now claimed impossible by a third party (arXiv:2612.22739v1, CLAIMED).
5. Proposed goal, the **spectrum problem**: for which n does a closed polyhedron with n pairwise adjacent faces exist, genus free?
6. How: change the planes and the solid together, with no map given, near a limit where the planes pass almost through two lines.
   Then read off a rule that gives infinitely many n.
7. Not found: 9, 10 and 15 faces, a step by one face, and a rule. The search was paused by the owner on 2026-12-22 at 08:05.
8. Decisions needed: (O1) the new target; (O2) publication; (O3) nights for items 3 and 4.
9. First item: the publication package of both solids. The repository is public, so a push of this branch already publishes them.
   The author of the 12-face solids cites this repository and searches the same question, so an early decision matters.

## Why the last plans gave nothing

* They fixed a map, a genus or an arrangement first and then asked a solver. Each negative closed one small formula.
* They looked for the lowest genus. The solids that exist have high genus: 8 with 11 faces, 11 with 12 and 21 with 16.
* The main runs fixed the planes or the map. Letting planes and cells change together gave the result of this review.

## Proposed target text (`STRATEGY.md` §1)

**Current: the spectrum problem (S1 at any n, genus free).** Success is a first solid at a new n (`verify_candidate.py FILE --all-pairs` PASS,
`verify_s1_cells.py` OK, registered in `verify_all.py`), a rule that gives infinitely many n, or a proof that excludes an n or a residue class.
Order: the rule behind 8, 11, 12 and 16, then 15, 19 and 20, then 9 and 10. The sweep at 12 faces and genus at most 10 ends. S0 stays parked;
the preprint is recorded, not adopted.

Significance (opinion): the 8-face solids of 2026 were firsts of this kind; 11 and 16 are two more. A rule for infinitely many n would matter more.

## Evidence

**Method.** A Metropolis walk over the planes and the solid or void state of every cell, tied by a symmetry group. The energy counts missing
pairs, extra face components, holes and bad vertices. Zero is a valid solid.

| Faces, symmetry | Steps | Hits | Best miss |
|---|---|---|---|
| 7, half-turn | - | 14000 per minute and core | - |
| 8, half-turn | - | 500 per minute and core | - |
| 12, three half-turns (D2) | - | 27 per minute and core | - |
| **11, half-turn** | 4.1e10 | **3** | 53 of 55 pairs, genus 6 |
| 9, half-turn; C3; D3 | 1.1e10; 1.1e9; 4e8 | 0 | half-turn: never one missing orbit; C3: always one face orbit in two pieces |
| 9, no symmetry | 7.2e9 | 0 | 35 of 36 pairs, genus 3 |
| 10, half-turn | 6.0e10 | 0 | 44 of 45 pairs, genus 7 and 5 |
| 12, half-turn only | 7.9e9 | 0 | one missing orbit |
| **16, D2, near two lines** | 8.2e9 | **1** | - |
| 16, D2, general | 4.3e10 | 0 | 116 of 120 pairs, genus 21 |
| 16, S4 | 4.7e9 | 0 | 116 of 120 pairs, genus 17 |
| 15, D3 | 7.6e9 | 0 | one face in two pieces |
| 10, 12 and 13, C3; 12, S4 and D3; 16 and 24, T | 2e8 to 2e9 each | 0 | one orbit, 12 faces |
| 116 classes with forced multiple points | 40 s each | 0 | `deg.log` |

**The 11-face family** (exact check). On the raw planes 16 solids of 10 types exist: one smallest solid plus any choice of four independent edge flips.
All three random hits (seeds 604, 1101, 801) fall into these types, so only one family has been seen.

**No step by one face was seen** (UNSAT-SOLVER at each tested position). Splitting a face plane in two: about 110,000 positions on 16
eleven-face solids and 193,000 on 16 twelve-face solids. Adding a plane to an 11-face solid: 138,000 positions. Removing one plane and choosing
all cells anew: 150 eight-face, 3 eleven-face and 8 twelve-face solids. All cells free and no symmetry on planes that the walk had reached: 11,011
sets of nine planes and 10,591 of ten. No new solid in any test; the controls at 8 and 11 planes are SAT ([counts](2026-12-22-joint-annealing/logs/solver_tests.log)).

**The 16-face solid.** One hit in 2.8 core-hours (seed 1402): three half-turn symmetries, V = 112, E = 168; 102 of the 120 pairs share one edge. Small
integers (up to 35) carry it, but it has thin places: shortest edge 6e-4 of the diameter, vertex to another face 8e-6. The search was kept near a limit where half of the
planes pass almost through one line and half through another. Earlier near-limit runs at 16 faces used wrongly scaled rotation moves, so their
misses count for little. Its structure is not yet understood ([notes](2026-12-22-joint-annealing/two-pencils/NOTES.md)).

**12 faces.** The same flips turn P2 into P1. They give seven types on one arrangement, five of them not in our ledgers (exact check). All have genus 11.

**Side result for S0.** S4-symmetric search gives embedded solids with 12 faces, genus 6 and 62 of 66 pairs (exact check). Our best partial object
before was genus 3 with 48 pairs. They are not S0 objects: four pairs are missing and others share several edges.

**Patterns.**
* The known n are 4, 7, 8, 11, 12 and 16. All are 0 or 3 (mod 4); up to 16 only n = 15 is missing (n = 3 is impossible).
  For n = 1, 2 (mod 4) some pair must share an even number of edges, and with a half-turn it must be a pair that the turn swaps (PROVED-1, [`notes_parity.md`](2026-12-22-joint-annealing/notes_parity.md)).
* This is no exclusion: 73 of 109 ten-face near-misses satisfy the parity rule and miss another pair.
* If the rate per step fell evenly with n from 8 to 11 faces, tonight's steps would have given about 1000 hits at 9 faces and 150 at 10. There were
  none (NUMERICAL, a rough rule).
* The genus follows the axis: g = c/2 - 1 (mod 2) for a half-turn axis that crosses the surface c times (PROVED-1, all 145 tested objects agree).
* Tried without success ([counts](2026-12-22-joint-annealing/logs/two_pencils.log), planning only): cyclic arrangement (7 to 12 faces), two families parallel to two axes (7 to 16),
  corners solved apart and joined (11 and 12), 16-face near-misses freed to one half-turn (4.1e9 steps; its control on 12 faces works).

## Proposed week plan

| # | Item | Kill rule | Next if it works | Budget | Model |
|---|---|---|---|---|---|
| 1 | **E-261222-01, both solids as a short note**, from the [draft](2026-12-22-joint-annealing/note-draft-11-faces.md) on 11 faces plus the same tables for 16: figures, human check, fresh novelty search | a failed check, or an earlier publication | the owner chooses the reviewer and the place | 2 sessions | Opus high / Codex gpt-6-astra high |
| 2 | **E-261222-04, the rule**: describe the 16-face solid and find a thicker one, then search the central turn of one pencil alone ([notes](2026-12-22-joint-annealing/two-pencils/NOTES.md), tests 1 and 2) | no rule after two sessions | build 20 or 24 faces directly | 2 sessions | Opus high / Codex gpt-6-astra high |
| 3 | **E-261222-02, 15, 16, 19 and 20 faces near two lines** with the corrected engine; 12 and 16 faces as live controls | no hit at 16: run invalid. No new n after two nights: park | `candidate-check` | 2 nights | Sonnet medium (hit: high) / Codex gpt-6.1-sol medium |
| 4 | **E-261222-03, 9, 10 and 11 faces**, half-turn: two, five and three of ten processes; 11 is the live control and shows how many families exist | control below 3 hits: run invalid. No hit at 9 or 10: park both with the measured bound | `candidate-check` | 1 night | Sonnet medium (hit: high) / Codex gpt-6.1-sol medium |
| 5 | Ledgers: S1 for any n in `SPEC.md`, the S0 preprint, the extra 12-face types, this night's searches, the new address of the P1/P2 source (the old one is gone) | none | none | 1 session | Sonnet medium / Codex gpt-6.1-sol medium |

Order: 1, then 5, then nights 3 and 4; item 2 runs by day. Item 1 is the single first item.

## Scored candidates (T D F G R, jump, cost to the first kill)

| Candidate | Score | Jump | Cost | Decision |
|---|---|---|---|---|
| Note on the 11- and 16-face solids | 2 2 2 1 2 | 2 | 1 session | item 1 |
| 15, 16, 19 and 20 faces near two lines | 2 2 2 2 2 | 2 | 1 night | item 3 |
| 9, 10 and 11 faces, half-turn | 2 1 2 1 2 | 2 | 1 night | item 4; tonight's misses lower D for 9 and 10 |
| Rule behind 8, 11, 12 and 16 | 2 1 2 2 2 | 2 | 2 sessions | item 2 |
| Theorem for n = 1, 2 (mod 4) | 2 2 1 2 2 | 2 | 1 session | inside item 2 |
| Twelve faces, genus at most 10 by joint annealing | 1 1 2 1 2 | 2 | done | no run: with a vertex penalty all 60 checked D2 hits still have genus 11 |
| 9 faces, no symmetry | 1 1 1 1 2 | 2 | over 10 nights | no run (T + D < 3) |
| Five open P1/P2 cases, longer cap | 1 1 2 0 2 | 2 | 0.5 core-h | pause (T + D < 3) |
| Reserve A (I-261212-02) | 1 1 2 1 2 | 2 | 1 session | stays parked |
| C2 (9, 5) remainder | 1 1 2 0 2 | 2 | 1 night | replaced by item 4 |
| Replay of S6 (10, 3), E-261116-08 | 1 1 2 0 2 | 0 | 8 core-h | only with that note |

Serves S0 only, stays parked: E-261101-03 to E-261101-06, -10, -11, -14 to -24. Worth one session after item 5: E-261101-09, compare our 59 formulas
with those of the preprint. E-261101-08 (12 faces, doubled pairs) can close: P1 and P2 answer it.

## New ideas (untested proposals)

1. **A second invariant for n = 1, 2 (mod 4) with a half-turn.** The parity rule alone does not exclude them. Test: compare the ten-face near-misses
   that miss only a swapped pair with the 11-face solids, one session.
2. **Few pieces.** Describe the smallest solids (47 and 70 cells) as unions of a few tetrahedra or wedges, to see what repeats. Test: SAT for the
   fewest pieces.
3. **One turn per pencil.** In the 8-face solid one turn of the planes near a line makes all pairs of that pencil adjacent. If such a turn exists for
   any even number of planes, it could give n = 4K faces. Two gaps are open (NOTES.md). Test: the turn alone with 6 to 12 planes.

## Credences (CONJECTURE)

| Scenario | Old | New | Why |
|---|---|---|---|
| S0 exists (A) / all 59 types excluded (B) / cannot tell (C) | 0.20 / 0.55 / 0.25 | 0.05 / 0.85 / 0.10 | preprint with checked proofs; its reduction is not formalised |
| 9 / 10 faces, genus free | 0.28 / - | 0.15 / 0.15 | 2e10 and 6e10 steps without a hit, far below the trend; near-misses only |
| 15 faces | - | 0.55 | the pattern mod 4 now holds for 16; no hit yet |
| Infinitely many n | - | 0.6 | six values known; no rule yet, and the 16-face solid is not understood |
| 8 faces, genus 4 | 0.35 | 0.10 | every classified 8-face hit is one of the two known genus-3 solids |
| 12 faces, genus at most 10 | - | 0.10 | every 12-face hit has genus 11 |

## For the lead
* Five open cases (P1 245, 247; P2 241, 245, 247): pause, no retry, they serve the old target. Reserve A stays parked.

## Audit
* The last four 12-face experiments used 0.50 core-hours in total and 844 lines of review text (`strategy-review-2026-12-09*` to `-12b*`).
* The first engine rejected some valid moves; all of its zero-hit runs were repeated with the corrected one.
* Runs of up to 48 min exceeded the 10 min of this skill, and files outside `reviews/` changed (witnesses, `verify_all.py`, site block): the owner
  left the night to this session. The separate checkers (`candidate-check` step 3) ran as subagents without a separate yes. Nothing was pushed.
* `verify_all.py --quick` passes (39 checks, both solids included; this option skips the archive of genus-3 realizations). The full suite was not run.
* `SPEC.md` still calls the 12-face S1 "untried", although P1 and P2 are registered. Item 5 corrects it.

Not done: Codex cross-review, owner's decisions, idea and experiment files, any change of `ROADMAP.md`, `STATUS.md`, `STRATEGY.md` or `SPEC.md`.
