# E-261223-01: conclusion

* **Result**: **no solid with nine pairwise adjacent faces has a symmetry other than the identity, at any genus** (S1; affine symmetries included). Such a symmetry could only be a rotation by 120 degrees, a half-turn or a mirror; the mirror is excluded by hand (Lemma M), the
  two rotations by one unsatisfiable formula each ([SOUNDNESS](SOUNDNESS.md)).
* **Runs** (2026-12-23, one process per case, no manifests, about one core-hour each): run 1, 02:16 to 02:45, commit a324cf59: both formulas unsatisfiable, but the checker used there is unsound (amendment 1), so it counts for nothing. Run 2, 04:43 to 05:19, commit 35297edf: both
  formulas built again (same SHA-256), solved again (same proofs, same SHA-256), both proofs accepted by `cake_lpr`. Logs with all hashes: [results/run2](results/run2).

| Case | Formula | Solver | LRAT proof | `cake_lpr` |
|---|---|---|---|---|
| rotation by 120 degrees, three orbits | 11,891 variables, 167,126 clauses | unsatisfiable, 5,560,791 conflicts, 11 min | 17.2 GB | `s VERIFIED UNSAT`, 7 min |
| half-turn, four pairs and one fixed face | 14,824 variables, 193,627 clauses | unsatisfiable, 9,156,385 conflicts, 14 min | 14.9 GB | `s VERIFIED UNSAT`, 6 min |

* **Controls**: the complete formula with a half-turn has two solutions for seven faces (Szilassi's solid and its mirror image) and eight for eight faces, all realized and OK by `verify_s1_cells.py`. `evaluate.py`: 227 and 325 real solids with nine faces and the symmetry (172 and 263 not convex)
  violate no clause except the adjacencies they lack; all sets that are wrong at a point (634 and 643) or at infinity (320 and 320) violate one. The checker rejected two forged proofs in each case. A second program by another AI system, with another encoding, gives the same two answers.
* **Prediction vs outcome**: P1 (both proofs accepted, 0.95): yes, in run 2. P2 (no violated clause on 200 solids, half of them not convex, 0.9): yes. P3 (proofs below 20 GB, checked within the 50 min, 0.6): yes. The negative control as first written failed (28 and 49 wrong sets accepted) and was
  replaced (amendment 2).
* **What may be claimed**: the statement above (FD14). Both formulas: CERTIFIED (checked proofs, hashes). The written argument that they and Lemma M cover every solid: PROVED-1 (AI author, [AI referee](REVIEW.md), no human). Lemma M alone: no S1 solid with five or more faces has a mirror symmetry, PROVED-1, by hand.
* **What may NOT be claimed**: that nine faces are impossible. Anything about symmetries of the face map alone, about solids with more than three faces at a vertex, about other numbers of faces (except Lemma M), about S0, S5 or S6.
* **Exploratory** (follow-up tree of the plan, UNSAT-SOLVER at most): [explore/README](explore/README.md). Nine faces without symmetry are out of reach of this method: more than about 1,500 core-hours in the first form, and the faster forms still fail to finish eight faces.
* **Hypotheses**: H-261223-01 proved (at the level above). H-261123-01 (nine faces exist) loses its symmetric part and stays open. H-261101-07: one line.
* **Verdict**: symmetric nine faces REFUTED, with proof; this route is closed. The earlier map census (E-261119-02, up to genus 4) is no longer needed for it.
* **Next step**: for the lead: the night E-261222-03 looks for 9 to 11 faces **with a half-turn**, so its two processes on nine faces cannot succeed any more. Odd n from 13 on, or nine faces without symmetry, need a new idea (I-261223-01, I-261223-02, I-261223-04, I-261223-05). A human reader for SOUNDNESS.
  For the owner: whether to report the error in `lrat-check` to its authors.
* **Rows updated**: STATUS FD14, 3ca and section 0, ROADMAP row, H-261223-01, H-261123-01, H-261101-07, I-261223-01, -03, -04, -05, paper outline C6, experiment-log (2026-12-23).
