# Strategy review 2026-12-22 (draft for the owner, step 1 of the cycle)

Labels follow `SPEC.md` §5. Misses of the random search are NUMERICAL evidence, never exclusions. UNSAT-SOLVER is planning only.
"Exact check" means exact arithmetic by a script of this session that `verify_all.py` does not repeat, so it is below the label EXACT.
Tools, logs and objects: [`2026-12-22-joint-annealing/`](2026-12-22-joint-annealing/) (run the scripts from that folder).

## Owner digest

1. **Result: a closed polyhedron with 11 pairwise adjacent faces** (EXACT): genus 8, 50 vertices, 75 edges, a half-turn symmetry, integer
   planes of size at most 5 ([data and scope](../witnesses/README.md#s1-with-11-faces-genus-8-provenance-and-scope)).
2. The searched literature has such solids for 4, 7, 8 and 12 faces only. This is an S1 object, not a solution of the strict 12-face problem.
3. Three programs that share no code accept it. No human has reviewed it. Novelty rests on searches that found nothing.
4. Verdict: change the target. The present one (12 faces, genus at most 10) has 231 of 236 cases UNSAT-SOLVER. The strict problem
   is now claimed impossible by a third party (arXiv:2612.22739v1, CLAIMED).
5. Proposed goal, the **spectrum problem**: for which n does a closed polyhedron with n pairwise adjacent faces exist, genus free?
6. How: a search that changes the planes and the solid together and needs no map. It finds all five older solids from random starts.
7. What failed tonight: 9, 10, 15 and 16 faces. Best near-misses (embedded, exact check): 9 faces with
   35 of 36 pairs, 10 with 44 of 45, 16 with 116 of 120.
8. Decisions needed: (O1) the new target; (O2) publication: merging this branch puts the solid on the public site with a date, a note and a
   human reviewer would follow; (O3) nights for items 2 and 3.
9. First item: the publication package of the 11-face solid. Others search the same question, so an early decision matters.

## Why the last plans gave nothing

* They fixed a map, a genus or an arrangement first and then asked a solver. Each negative closed one small formula.
* They looked for the lowest genus. The solids that exist have high genus: 8 with 11 faces and 11 with 12 faces.
* Planes and cells were never free at the same time. That change gave the result of this review.

## Proposed target text (`STRATEGY.md` §1)

**Current: the spectrum problem (S1 at any n, genus free).** Success is a first solid at a new n (`verify_candidate.py FILE --all-pairs` PASS,
`verify_s1_cells.py` OK, registered in `verify_all.py`), or a proof that excludes an n or a residue class. Order: 9, 10, 15, 16, then
larger n. The sweep at 12 faces and genus at most 10 ends. S0 stays parked; the preprint is recorded, not adopted.

Significance (opinion): the 8-face solids of 2026 were firsts of this kind. A second new n, a theorem on n = 1, 2 (mod 4), or a rule that
gives infinitely many n would each matter at least as much.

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
| 10, half-turn | 1.2e10 | 0 | 44 of 45 pairs, genus 7 and 5 |
| 12, half-turn only | 7.9e9 | 0 | one missing orbit |
| 16, D2 | 4.3e10 | 0 | 116 of 120 pairs, genus 21 |
| 16, S4 | 4.7e9 | 0 | 116 of 120 pairs, genus 17 |
| 15, D3 | 7.6e9 | 0 | one face in two pieces |
| 10, 12 and 13, C3; 12, S4 and D3; 16 and 24, T | 2e8 to 2e9 each | 0 | one orbit, 12 faces |
| 116 classes with forced multiple points | 40 s each | 0 | `deg.log` |

**The 11-face family** (exact check). On the raw planes 16 solids of 10 types exist: one smallest solid plus any choice of four independent edge flips.
All three random hits (seeds 604, 1101, 801) fall into these types, so only one family has been seen.

**Growing a solid by one face failed** (UNSAT-SOLVER at each tested position, all other cells kept). Splitting a face plane in two: about 110,000
positions on 16 eleven-face solids and 193,000 on 16 twelve-face solids. Adding a plane to an 11-face solid: 138,000 positions.
The planes of 109 ten-face and 71 eleven-face near-misses carry no complete solid either, with all cells free.

**12 faces.** The same flips turn P2 into P1. They give seven types on one arrangement, five of them not in our ledgers (exact check). All have genus 11.
In a limit where half of the planes pass nearly through one line and half through another, a run hits about every 0.2 s (NUMERICAL).

**Side result for S0.** S4-symmetric search gives embedded solids with 12 faces, genus 6 and 62 of 66 pairs (exact check). Our best partial object
before was genus 3 with 48 pairs. They are not S0 objects: four pairs are missing and others share several edges.

**Patterns.**

* The known n are 4, 7, 8, 11, 12: exactly the n = 0, 3 (mod 4) up to 12 (n = 3 is impossible). For n = 1, 2 (mod 4) some pair must share an
  even number of edges, and with a half-turn it must be a pair that the turn swaps (PROVED-1, [`notes_parity.md`](2026-12-22-joint-annealing/notes_parity.md)).
* This is no exclusion: 73 of 109 ten-face near-misses satisfy the parity rule and miss another pair.
* If the rate per step fell evenly with n (half-turn: from 8 to 11 faces, D2: from 8 to 12), tonight's steps would have given about 800 hits at
  9 faces, 30 at 10 and 40 at 16. There were none (NUMERICAL, a rough rule). So 16 is also harder than the trend, not only 9 and 10.
* The genus follows the axis: g = c/2 - 1 (mod 2) for a half-turn axis that crosses the surface c times (PROVED-1, all 144 tested objects agree).
* D2 solids have the centre inside or outside. All checked 12-face solids are outside and need an even multiplicity on every axis. The good
  16-face near-misses have odd ones only (exact check, `sw.py`).

## Proposed week plan

| # | Item | Kill rule | Next if it works | Budget | Model |
|---|---|---|---|---|---|
| 1 | **E-261222-01, the 11-face solid as a short note**, from the [draft](2026-12-22-joint-annealing/note-draft-11-faces.md) with all exact coordinates: figure, human check, fresh novelty search | a failed check, or an earlier publication | the owner chooses the reviewer and the place | 2 sessions | Opus high / Codex gpt-6-astra high |
| 2 | **E-261222-02, 10 and 9 faces**, half-turn, two of ten processes on 11 faces as the live control | control below 2 hits: run invalid. No target hit after one night each: park with the measured bound | `candidate-check`, then flips and polishing | 2 nights | Sonnet medium (SAT or hit: high) / Codex gpt-6.1-sol medium |
| 3 | **E-261222-03, 16 faces (D2, centre inside and outside; S4), 15 faces (D3)**, 12 faces as the live control | no hit after two nights: park | `candidate-check`, then 19 and 20 | 2 nights | Sonnet medium (hit: high) / Codex gpt-6.1-sol medium |
| 4 | **E-261222-04, the rule behind 11 and 12**: describe both families by hand, find the step to 15 or 16 | no rule after two sessions | build the next solid directly | 2 sessions | Opus high / Codex gpt-6-astra high |
| 5 | Ledgers: S1 for any n in `SPEC.md`, the S0 preprint, the extra 12-face types, this night's searches | none | none | 1 session | Sonnet medium / Codex gpt-6.1-sol medium |

Order: 1, then 5, then nights 2 and 3; item 4 runs by day. Item 1 is the single first item.

## Scored candidates (T D F G R, jump, cost to the first kill)

| Candidate | Score | Jump | Cost | Decision |
|---|---|---|---|---|
| Note on the 11-face solid | 2 2 2 1 2 | 2 | 1 session | item 1 |
| 9 and 10 faces, joint annealing | 2 2 2 1 2 | 2 | 1 night | item 2 |
| 16 faces, D2 and S4 | 2 2 2 2 2 | 2 | 1 night | item 3 |
| 15 faces, D3 | 1 2 2 1 2 | 2 | 1 night | item 3 |
| Rule behind 11 and 12 | 2 1 1 2 2 | 1 | 2 sessions | item 4 |
| Theorem for n = 1, 2 (mod 4) | 2 2 1 2 2 | 2 | 1 session | inside item 4 |
| Twelve faces, genus at most 10 by joint annealing | 1 1 2 1 2 | 2 | done | no run: with a vertex penalty all 60 checked D2 hits still have genus 11 |
| 9 faces, no symmetry | 1 1 1 1 2 | 2 | over 10 nights | no run (T + D < 3) |
| Five open P1/P2 cases, longer cap | 1 1 2 0 2 | 2 | 0.5 core-h | pause (T + D < 3) |
| Reserve A (I-261212-02) | 1 1 2 1 2 | 2 | 1 session | stays parked |
| C2 (9, 5) remainder | 1 1 2 0 2 | 2 | 1 night | replaced by item 2 |
| Replay of S6 (10, 3), E-261116-08 | 1 1 2 0 2 | 0 | 8 core-h | only with that note |

Serves S0 only, stays parked: E-261101-03 to E-261101-06, -10, -11, -14 to -24. Worth one session after item 5: E-261101-09, compare our 59 formulas
with those of the preprint. E-261101-08 (12 faces, doubled pairs) can close: P1 and P2 answer it.

## New ideas (untested proposals)

1. **A second invariant for n = 1, 2 (mod 4) with a half-turn.** The parity rule alone does not exclude them. Test: compare the ten-face near-misses
   that miss only a swapped pair with the 11-face solids, one session.
2. **Few pieces.** Describe the smallest solids (47 and 70 cells) as unions of a few tetrahedra or wedges, to see what repeats. Test: SAT for the
   fewest pieces.
3. **Lower symmetry repair.** Free the 116-pair solids with 16 faces to one half-turn and restart the walk there. Test: one hour.
4. **Join a split face.** The commonest failure has every pair adjacent, but one plane carries two faces. Test: solver on 200 such plane sets with
   9, 10 and 16 planes, all cells free, one hour.

Tried on 16 faces tonight: five patterns with even multiplicities (centre inside and outside), 2.4e9 steps, nothing better.

## Credences (CONJECTURE)

| Scenario | Old | New | Why |
|---|---|---|---|
| S0 exists (A) / all 59 types excluded (B) / cannot tell (C) | 0.20 / 0.55 / 0.25 | 0.05 / 0.85 / 0.10 | preprint with checked proofs; its reduction is not formalised |
| 9 faces, genus free | 0.28 | 0.15 | 2e10 steps without a hit, parity forces a double adjacency |
| 10 faces, genus free | - | 0.25 | near-misses with 44 of 45 pairs, no hit |
| 15 or 16 faces | - | 0.45 | pattern mod 4, but 16 lies below the trend; near-misses only |
| 8 faces, genus 4 | 0.35 | 0.10 | every classified 8-face hit is one of the two known genus-3 solids |
| 12 faces, genus at most 10 | - | 0.10 | every 12-face hit has genus 11 |

## For the lead
* Five open cases (P1 245, 247; P2 241, 245, 247): pause, they serve the old target. The parking condition (224 of 224) was not met: no
  retry. Reserve A stays parked.

## Audit
* The last four 12-face experiments used 0.50 core-hours in total and 844 lines of review text (`strategy-review-2026-12-09*` to `-12b*`).
* The first engine of this session rejected some valid moves. All of its zero-hit runs were repeated with the corrected one.
* Runs of up to 48 min exceeded the 10 min of this skill, and files outside `reviews/` changed (witness, `verify_all.py`, site block).
  The owner had left the night to this session; `candidate-check` step 5 asks for the registration. Nothing was pushed.
* `verify_all.py` was not run as a whole. The affected checks passed one by one.
* `SPEC.md` still calls the 12-face S1 "untried", although P1 and P2 are registered. Item 5 corrects it.

Not done: Codex cross-review, owner's decisions, idea and experiment files, any change of `ROADMAP.md`, `STATUS.md`, `STRATEGY.md` or `SPEC.md`.
