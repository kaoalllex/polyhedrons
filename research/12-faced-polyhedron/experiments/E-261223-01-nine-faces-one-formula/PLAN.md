# E-261223-01: nine pairwise adjacent faces with a symmetry

Pre-registration. Written after an exploratory pilot (section Pilot) and before the run with proofs.

* **ROADMAP row / scores**: T 2 D 2 F 2 G 2 R 2. Budget: one session, <= 50 min wall, <= 8 cores.
* **Question**: does a solid with nine pairwise adjacent faces (SPEC S1, n = 9, genus free) with a symmetry other than the identity exist?
* **Hypotheses moved**: H-261223-01 (none exists): both formulas UNSAT with checked proofs prove it at the level of SOUNDNESS.md; a verified solid refutes it. H-261123-01 (nine faces exist): the first
  outcome removes the symmetric part and leaves it open; the second proves it.
* **H1**: no such solid. **H0**: one exists, at genus 5 or more.
* **Why this case**: nine is the smallest open number of faces, and by L3 of E-261116-09 a symmetric solid has a rotation of order 3 with three free orbits, or a half-turn with four pairs and one fixed face, or only a mirror.
  Lemma M (SOUNDNESS.md, section 1) removes the mirror by hand.
* **What is different from the parked nine-face runs**: no face map and no genus is fixed; planes and cells are unknown together; the symmetry is inside the formula; "one polygon in every plane" comes from lazy clauses that hold for every type.
* **Method**: `onesat C3 9` and `onesat C2 9` (CaDiCaL 3.0.1 as a library) until "complete"; all clauses, lazy ones included, are written to a CNF. CaDiCaL solves this CNF again from the start and writes an LRAT proof; `lrat-check` checks it.
  Recorded: SHA-256 of both CNFs and proofs, the transcripts of the checker, the counts of clauses by kind. CNFs and proofs are deleted after the check; the CNFs can be rebuilt with the committed program.
* **Proofs**: yes. The negative claim they are for: "no solid with nine pairwise adjacent faces has a symmetry other than the identity", a new row of `STATUS.md` (FD14).
* **Controls**
  * positive: `onesat C2 7` complete has exactly two solutions (Szilassi's solid and its mirror image); `onesat C2 8` complete has eight; every one realized by integer planes and OK by `witnesses/verify_s1_cells.py`.
  * positive for the nine-face formulas themselves: `evaluate.py C3` and `C2` on the two CNFs: random real solids with nine faces and the symmetry violate no clause (adjacency clauses excepted). Any violated clause makes the run invalid.
  * negative: sets of cells that are no solids must violate clauses in `evaluate.py`; the checker must reject a proof with a damaged line.
  * second program: another AI system (Codex) writes its own encoder from the definitions alone, without access to this folder.
* **Pilot** (exploratory, before this plan, 2026-12-23, 01:20 to 02:15; programs in `pilot/` and `onesat.cpp`): C3 complete without solution in 516 s (older program) and 467 s (this one); the half-turn complete without solution in 800 s, and again in 224 parts by the type of
  the first seven planes; the kind "fixed plane through the axis", impossible by SOUNDNESS section 2, also without solution (234 s, and 468 parts). The second program: both cases unsatisfiable (47 s and 212 s). So the outcome is expected; the run adds the proofs and the controls.
* **Predictions**: P1 both proofs accepted (0.95). P2 `evaluate.py` finds no violated clause on at least 200 solids for each case, half of them not convex (0.9). P3 each proof is smaller than 20 GB and checked within the 50 min (0.6; decides whether later cases get proofs in the same way).
* **Grid**: none; the two formulas are complete cases.
* **Power statement**: a complete formula has no power limit; its scope is SOUNDNESS.md. A timeout is no information.
* **Outcomes**
  * both UNSAT, proofs accepted, controls pass: claim FD14 with the label CERTIFIED (computer part) on the written argument (PROVED-1, no human reviewer); the label of the whole statement follows SPEC section 5.
  * SAT: realize the model with integer planes, exact check, then the skill `candidate-check`; tell the owner at once.
  * a proof rejected, a control failed: no claim; report it.
* **Follow-up tree** (allowed without amendment): (a) the same formula for other groups and numbers of faces as a search, UNSAT-SOLVER only; (b) a stronger encoding (faces oriented outward, as in the second program) if it gives the same answers on all controls; (c) nine faces
  without symmetry only as a price test of at most 20 min.
* **Stop rule**: 50 min wall, or both cases certified.
* **Ledger**: UNSAT: STATUS FD14 and a section, H-261223-01 proved (PROVED-1 with certificates), a line in H-261123-01, H-261101-07; SAT: STATUS, witnesses, H-261123-01 proved.

## Amendments

1. **The checker (2026-12-23, 04:50; before any claim was recorded).** `lrat-check` of the drat-trim repository (commit 2e3b2dc, also its current master) accepts a last step whose hints give no conflict: for the satisfiable formula (1 2)(-1 2) it prints VERIFIED for the
   proof `3 0 0`. So the two VERIFIED of the run of 02:16 to 02:45 ([results/run1](results/run1)) prove nothing by themselves. The proofs are made again (the solver is deterministic, so the same SHA-256 is expected) and checked by `cake_lpr` (formally verified in HOL4, repository commit
   2f20b148), which rejects such forged proofs. The claim needs `s VERIFIED UNSAT` for both cases. Extra budget 50 min wall, two processes.
2. **The negative control.** The referee (a second AI system) found it badly stated: the lazy clauses are necessary conditions, and only those that were needed are in the file, so a set of cells that is wrong only in the number of polygons in a plane may pass. New criterion: every
   set of cells that is wrong at a point of three planes or at infinity violates a clause; adjacency clauses fail exactly for the pairs without a common edge. `evaluate.py` is repeated in this form on the rebuilt formulas.
