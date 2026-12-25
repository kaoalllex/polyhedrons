# Notes for the strategy review (item 16), 2026-12-24

The review is begun, not written. This file saves the next session the reading. Nothing here is decided; the proposals are the lead session's own and untested.
Read so far: `STRATEGY.md`, `STATUS.md` from 3bv on, `ROADMAP.md`, `SPEC.md`, `PROTOCOL.md`, the [review of 2026-12-22](strategy-review-2026-12-22.md), the [survey](2026-12-23-fresh-look/SURVEY.md), the idea files since 2026-12-22 and `/proofs`. Checks made: [words for fifteen](2026-12-24-words-for-fifteen/README.md).

## Proposals to put into the draft

* **The target stays** (for which n is there a solid). **First item: 15 faces from the solids with 12**, not 13: the same step from 8 to 11 now works by itself within minutes. A night only after the control of `pairx.cpp` or a first pass of `extend15` gives a price.
* **13 faces later.** With a half-turn no solid with n = 1, 2 (mod 4) was ever seen; without symmetry the searches have no control as good as this one.
* **Finish the list of symmetric cases** for 13 and 15 (two scans of an hour or less): then only the half-turn and the threefold rotation are left.
* **One commit that parks the old backlog**: the 21 `planned` experiments (19 of 2026-11-01, E-261110-01, E-261116-08) and the ideas and hypotheses of the strict problem, as the survey proposes. The strict problem itself: only the comparison with the formulas of arXiv:2612.22739 (E-261101-09).
* **Weak pattern, one case only**: with 11 faces the solid has (n - 1)^2 / 2 = 50 vertices. For 15 this would be 98 vertices and 18 holes; for n = 1 (mod 4) the number is impossible, because V = 2 (mod 4) there. Szilassi (14, not 18) does not follow it.

## Not done yet

* **The map of ideas and hypotheses** (step 2 of the skill): nothing scored. Open are 133 ideas, 118 of them older than 2026-12-22, 34 hypotheses, 30 of them older, and 21 planned experiments. The proposal to park the old ones rests on the survey, not on reading them.
* **New ideas** (step 4): no search made, only what came up in the checks.

Proposed way: (1) one pass over the 118 old titles, only for ideas that failed for lack of a tool we have now (exact search on given planes, words); park the rest. (2) The 15 new ideas one by one: merge, close, correct (I-261224-01 and -03 need it).
(3) One fresh agent that gets the known solids but not our ideas; on 2026-12-23 this found the [core tetrahedron](../ideas/I-261223-16-core-tetrahedron.md). (4) The literature on neighbourly polytopes, which has known constructions of balanced planes ([I-261224-02](../ideas/I-261224-02-balanced-planes.md), never followed).

## From the article the owner asked about

D. Jordan, [Tools for building a golden library for all of mathematics](https://www.anthropic.com/research/tools-for-a-golden-library) (Anthropic, 2026-12-23): how agents wrote a large library in Lean. Its main point: a checked proof can be trusted, the *statement* cannot. The author's tools flagged about 1 % of sampled statements in six AI-written libraries as badly wrong (not confirmed by people).

1. **Planted errors for the nine-face searches.** A control is worth what it catches. Make each rule of `search.hpp` and `second.cpp` a little too strong, one at a time, and run the lists for 7 and 8 planes and the forty control problems. A changed program that still passes shows a hole in the controls. Minutes of computing, and it strengthens our largest claim without a certificate. So far only the shared check program was tested this way.
2. **The Lean pilot (ROADMAP item 6), if the owner starts it**: definition first, clause by clause, then frozen before any proof. Tests come from a session that has not seen the definition: known solids as real examples, and wrong definitions with one clause left out, each of which must fail a test. A third session reads the Lean text back into words.
3. **Owner's questions as cards**: the question, two lines of context, up to four answers, one of them recommended, and a note of who decided. Steps that can be undone the lab decides itself.

Not read yet: the article links [Palomar, a registry of Lean-verified mathematics](https://terrytao.wordpress.com/2026/08/18/palomar-a-registry-of-lean-verified-mathematics/); it may be a way to outside trust without a referee.

## For the audit

* The list of seven pair words (I-261224-01) and the rate of `ext.cpp` (one hit in about 70,000 types) did not hold up.
* The known n in `STRATEGY.md` §1, `CLAUDE.md` and `AGENTS.md` are out of date (4, 7, 11 and every even n >= 8).
* The computing of this evening stayed below the ten minutes per check of the skill, but there were many such checks, about three core-hours together (estimate).
