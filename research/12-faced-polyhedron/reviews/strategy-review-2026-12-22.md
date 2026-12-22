# Strategy review 2026-12-22 (draft, step 1 of the cycle, incomplete)

Labels follow `SPEC.md` §5. Annealing negatives are NUMERICAL evidence, never exclusions. Code, logs, hits and
near-misses: [`2026-12-22-joint-annealing/`](2026-12-22-joint-annealing/) (run the scripts from that folder).

## Owner digest

1. Verdict: `STRATEGY.md` needs a new target. A third party now answers the strict 12-face problem (S0) negatively:
   arXiv:2612.22739v1, CLAIMED. The present target has 231 of 236 orientation orbits UNSAT-SOLVER.
2. Proposed target, the **spectrum problem**: for which n does a closed polyhedron with n pairwise adjacent faces
   exist, genus free? Known: 4, 7, 8, 12. A first n = 9, 10, 11 or n >= 13, or an infinite family, would matter at
   least as much as Mizhaev's solid.
3. How: a new search that needs no map as input (joint annealing). It finds all five known solids from random starts.
4. **Candidate: 11 pairwise adjacent faces, genus 8**, (V, E, F) = (50, 75, 11), half-turn symmetry, integer planes up to 45:
   [`candidate-11-faces.json`](2026-12-22-joint-annealing/hits/candidate-11-faces.json). `verify_candidate.py --all-pairs`
   returns PASS, and `check_cells.py`, which shares no code with it, agrees. It is an S1 object, not S0 or S5. Still open:
   the `adversarial-verifier` re-check, registration in `verify_all.py`, a fresh novelty search.
5. Best near-misses (EXACT, embedded, every face a disk): 16 faces with 114 of 120 pairs; 11 faces with 53 of 55.
6. New lead: the 8- and 12-face solids also exist close to a "two-pencil" arrangement. It suggests n = 4k: 16, then 20.
7. Approvals needed: the new target; item 1 below.
8. First item: finish the check of the 11-face candidate, before any new search.

## Evidence

* **Joint annealing.** A Metropolis walk over the planes and the solid/void state of all cells, tied by a symmetry
  group. Energy = missing pair orbits + extra face components + holes + bad vertices; 0 is a valid solid.
  Every classified hit was one of SZ, RV, MZ, P1, P2 (EXACT). Hits per minute and core: 7 faces about 550,
  8 faces (C2) about 120, 12 faces (D2) 10 to 20.
* **Two-pencil limit.** Half of the planes pass nearly through a line e, the other half nearly through a skew line e'.
  D2, 8 faces: 4856 of 4856 runs hit at deviation 0.3, 3383 of 3397 at 0.03 (NUMERICAL).
  D2, 12 faces: 10, 10 and 9 hits at deviation 0.3, 0.1, 0.03 against 5 unrestricted, one 30 s run each. All 29 are
  P1 (19) or P2 (10), EXACT. That a family 4k exists is an untested hypothesis.
* **Parity rule** (PROVED-1 at most, `notes_parity.md`). If all pairs are adjacent, the number of pairs with an even
  number of common edges is congruent to n(n-3)/2 mod 2. So n = 1, 2 mod 4 needs such a pair; the known n are all
  0 or 3 mod 4. This only ranks cases: 11, 15, 16 first, then 19, 20, 23, 24.

| Class | Steps | Hits | Best |
|---|---|---|---|
| C2, 11 faces | 1.36e10 (two seeds) | 1 | the candidate, found once, by a restart from the pool |
| D2, 16 faces, random starts only | 1.06e10 | 0 | one missing pair orbit in 1 run |
| D2, 16 faces, with restarts | 6.3e9 | 0 | one missing pair orbit in 8 runs |
| D2, 16 faces, near the two-pencil limit | 2.4e9 | 0 | one missing pair orbit in 16 runs, with restarts: about 5 times the rate of the row above |
| C2, 12 faces | 7.9e9 | 0 | one missing pair orbit |
| D3, 15 faces | 7.6e9 | 0 | one face orbit split |
| S4, 16 faces | 3.2e9 | 0 | one face orbit split |
| T, 24 faces | 1.2e9 | 0 | energy 3.2 |
| 116 classes with forced multiple points | 40 s each | 0 | see `deg.log` |

* Merging two faces of a 12-face solid into one: three P2 pairs were tried exactly and all degenerate.
  P1 and the remaining P2 pairs were not tested for a clean merge.

## Proposed week plan

| # | Item | Kill rule | Next if it works | Budget | Model |
|---|---|---|---|---|---|
| 1 | 16 faces near the two-pencil limit (`an9p`, D2) | two nights without a hit: park the class at that step count | `candidate-check`, then 20 faces | 2 nights | Sonnet medium / Codex gpt-6-astra medium |
| 2 | Describe P1 and P2 in the limit; look for the rule from k = 2 to k = 3 | no common rule after two sessions | build k = 4 directly | 2 sessions | Opus high / Codex gpt-6-astra high |
| 3 | 11 faces C2, 15 faces D3, unrestricted | one night each | `candidate-check` | 2 nights | Sonnet medium / Codex gpt-6-astra medium |
| 4 | Record the S0 preprint in the ledgers and literature | none | none | 1 session | Sonnet medium / Codex gpt-6-astra medium |

## For the lead

* Five open orbits (P1 245, 247; P2 241, 245, 247): pause. They serve the old target.
* Reserve A: do not return it; the parking condition was not met.

## Audit of this session

* An acceptance bug in the first engine (`an4`, `an5`) weakens its zero-hit runs: C2 with 9 and 10 faces, C3 with 10, 12
  and 13, S4 and D3 with 12, T with 16. They need a rerun with `an9`. Objects checked exactly are not affected.
* Several checks ran longer than the 10 min this skill allows (up to 45 min), under the owner's overnight permission.

## Not done in this draft

Scored table, credences, new idea files, the full reading of `ROADMAP.md` and of the 12-10 and 12-12 finals.
