# E-261223-11: conclusion

* **Result**: the independent program went through the whole list as well, 9,276,595 simple arrangements of nine planes, and **none carries a solid with nine pairwise adjacent faces**, at any genus. Same answer as the first program ([E-261223-10](../E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md)). `run_all.py check`: 928 pieces, COMPLETE, 0 solutions; every arrangement of the recorded list read exactly once.
* **Runs**: 2026-12-24, 05:22 to 15:46, laptop, 4 to 10 processes, restarted six times without loss, idle about two and a half hours in between. 45.3 core-hours in the manifests (budget about 48), 17.6 ms for one arrangement ([records](results)).
* **Controls**: 4,640 of 4,640 relaxed problems right, five before every piece. No arrangement even reached the last test (infinity): `before_infinity` is 0 in all pieces.
* **Prediction vs outcome**: P1 yes. P2 yes, the same answer. P3 yes, 45.3 core-hours.
* **What may be claimed**: UNSAT-SOLVER, two programs: no S1 solid with nine faces, at any genus. The searches are independent (other author, other branching, other face test, other sets of cells).
* **What may NOT be claimed**: a theorem. Both programs read the same list and share `arrangements.hpp` (signs, cells, the extension by infinity); the argument is PROVED-1 at most, no human has read it, and there is no certificate. Nothing follows for solids with more than three faces at a vertex or for other face numbers.
* **Verdict**: nine faces: none in the complete list, two programs (UNSAT-SOLVER@45 core-h, after 58 core-h of the first).
* **Next step**: the owner decides about a written proof for `/proofs` and about the word "open" in the main README and in `/proofs/README.md`. If a text is wanted, first check the shared part (the list and the signs) with a program that shares nothing.
* **Rows updated**: STATUS 3ci, ROADMAP, H-261123-01, `paper/OUTLINE.md`, experiment-log (2026-12-24).
