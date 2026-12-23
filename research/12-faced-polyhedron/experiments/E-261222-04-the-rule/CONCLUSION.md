# E-261222-04: conclusion

* **Runs**: two sessions, 2026-12-22 and 2026-12-23, at most two cores beside night 1 of E-261222-02, short jobs without manifests, so no total of core-hours is given. No multi-hour run.
* **Result**: one explicit formula gives a closed polyhedron with n = k0 + k1 + k2 + k3 pairwise adjacent faces for all even kX >= 2, so **for every even n >= 8** ([rule](README.md#the-rule), [proof](PROOF.md)). V = n(n - 2)/2, genus (n - 2)(n - 4)/8.
* **Controls**: C(2, 2), C(4, 4) and C(2, 4) of the plan came out as predicted (amendments 1 and 2). For the rule: sizes with an odd k fail, as section "Why the rule needs even sizes" of the proof says.
* **Prediction vs outcome**: a solid at a new n (7%): yes, 24 faces in session 1; 10, 12 at genus 10, 14, 18 and more in session 2. The frame pattern at six lines (30%): no. 32 faces by annealing (50% within an hour): not finished, no longer needed.
* **Exact verification**: `rule.py battery 24` (all 81 sizes from 2, 4, 6 with 8 to 24 faces, `verify_s1_cells.py`), `proof_check.py` (the lists of the proof for the same sizes and three larger ones), `local_check.py`, `reviewer/referee.py` (625 sizes, by a second AI system).
  Two solids are registered with polished copies: [10 faces, genus 6, and 12 faces, genus 10](../../witnesses/README.md#s1-with-10-and-12-faces-from-the-rule-provenance-and-scope).
* **What may be claimed**: the theorem, PROVED-1 ([review](REVIEW.md) by a second AI system, no human). The registered solids and each checked size, EXACT.
* **What may NOT be claimed**: anything about S0, S5 or S6 (many pairs share several edges). Anything about odd n. That the result is new: four literature searches (2026-12-23) found no infinite family, that is all. That the genus is the smallest possible.
* **Odd n** (exploratory, not in the plan): [no hit](README.md#odd-numbers-of-faces-exploratory) from the solids of the rule or the known 7- and 11-face solids. Every UNSAT holds for one sample only.
* **Hypotheses**: H-261222-04 (infinitely many n) and H-261222-05 (every multiple of 8) are proved at PROVED-1; H-261222-03 (ten faces) is proved, EXACT. The pattern "0 or 3 after division by 4" of the known counts is gone (10, 14, 18).
* **Verdict**: the focus target of STRATEGY §1 is reached in its second form, a rule for infinitely many n. PROVED-1.
* **Next step**: for the lead: odd n as the new focus (I-261223-01, I-261223-02), what the planned nights on 9 to 11 and 15, 16, 20 faces should still do, a human reader for the proof. For the owner: the two polished solids in the viewer.
* **Rows updated**: STATUS FD13 and 3by, ROADMAP week item 4 and row, H-261222-03, -04, -05, I-261222-02, -03, -05, paper outline C5, experiment-log (2026-12-23).
