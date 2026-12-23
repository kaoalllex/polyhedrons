# E-261223-01: adversarial review of the argument, the program and the tests

* **Reviewer**: Codex (gpt-6.3-astra, effort high), another AI system than the author, 2026-12-23, in two separate sessions: (A) an independent program, written before the session saw anything of this folder; (B) a referee of the
  text, the program and the tests, two rounds. A filter, not a review in the sense of `SPEC.md` §5: no human has read the argument.
* **Claim under review**: no solid with nine pairwise adjacent faces has a symmetry other than the identity. **Scope**: theorem, every genus. Three parts: Lemma M with the list of possible symmetries, "every solid with such a symmetry
  satisfies the formula", "both formulas are unsatisfiable".
* **Evidence received**: (A) the definitions and the two symmetries. (B) SOUNDNESS, the plan, `onesat.cpp`, `evaluate.py`, `certify.sh`, `forced.py`. The referee did not repeat the two complete searches and did not check the proof files.
* **Independent checks run**
  * (A) [second-program](second-program/report.md): `solve.cpp`, another encoding (signs of determinants, order of the points on every line, local pictures, an outward side for every face; no variables for cells). C3 unsatisfiable (433,800 conflicts, 47 s), C2 unsatisfiable
    (1,663,171 conflicts, 212 s): **the same answers as `onesat.cpp`**. Also unsatisfiable if one chosen orbit of pairs need not be adjacent (93 s and 987 s). Controls: solids with 7 and 8 faces found and realized exactly; real solids with nine faces, convex and not, satisfy
    all clauses except the adjacency. No proof files.
  * (B) [referee](referee/report.md): own list of the 96 local pictures, the adjacency clauses of both formulas, the renaming of section 5 on 500 exact configurations for each symmetry (`audit.py`, `edges.py`, `gauge.py`, `controls.py`).
* **Objections, round 1** (version of commit a324cf59; no counterexample, no clause that excludes a solid). Gaps: the definition of the solid also allowed the surface itself; steps of Lemma M, of the general position and of section 5 too short; the list of variables without `edge` and with
  mixed signs; the negative control of the plan badly stated (28 and 49 wrong sets had been accepted, so it failed as written); the test blind to several surfaces and to exchanged adjacencies; `certify.sh` did not stop on a failure. Wording: "two and eight solids" for sign assignments;
  "exactly when" in L0 (i) of E-261116-09.
* **Resolutions**: SOUNDNESS rewritten, the plan amended (amendment 2), `evaluate.py` and `certify.sh` changed and run again, L0 (i) corrected (the converse was not used).
* **Round 2** ([report](referee/report2.md), version of commit 35297edf): "No lost solid found. The intended assignment works." Remaining points, all worked in: a face is not simply "the part of P in its plane"; domain statements in section 3 (shared variables, forced zeros, planes parallel to a line);
  a polygonal path in section 4; the expected adjacencies in `evaluate.py` came from the clauses under test; `certify.sh` could take a stale formula and could count a missing file as a rejection.
* **Found by the author while testing `certify.sh`**: `lrat-check` of the drat-trim repository (commit 2e3b2dc, also the current master) accepts a last step without a conflict. For the satisfiable formula (1 2)(-1 2) it prints VERIFIED for the proof `3 0 0`; the referee reproduced this and found it for the
  formula (1) too. If the hints of a clause give no conflict, it still accepts the clause when the negation of its first literal has never occurred, and for the empty clause this is always so. So the two VERIFIED of run 1 prove nothing. The proofs were made again (same SHA-256) and accepted by
  `cake_lpr`, which is formally verified and rejects such forged proofs. No other experiment here used `lrat-check`. Not reported to its authors: this is up to the owner.
* **Remaining uncertainty**: author and reviewer are AI systems. The changes after round 2 were not read again. The program that writes the formula is tested, not verified.
* **Review status**: ACCEPT by an AI filter; the written argument stays PROVED-1.
