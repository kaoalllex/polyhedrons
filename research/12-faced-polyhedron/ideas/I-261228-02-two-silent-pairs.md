---
id: I-261228-02
title: Two silent pairs - solids with 12 faces and an odd number of holes need two pairs of faces that do not meet on the axis
date: 2026-12-28
status: open
origin: [I-261228-01, E-261227-04]
---

**One line**: with a half-turn, 12 faces and an odd number of holes exactly two of the six pairs of faces (or all six) have no edge across the axis; let the growth allow that, and look for 9 and 7 holes.

**Why** (PROVED-1, [parity](../../../proofs/parity.md), Lemma 5): the axis meets the surface once for every pair whose edge crosses it. With six crossings the number of holes is even, with four or none it is odd. The growth of the night of 2026-12-28 demanded all six, so it could only find 8 and 10.

**Ready** ([page](../reviews/strategy-review-2026-12-28-checks/README.md#12-faces-with-an-odd-number-of-holes)): `silent.patch` for `grow.cpp` (`SILENT=2`, limit of holes `GMAX`). 11 holes come within minutes. With at most 9 holes one orbit of pairs is missing after 32 core-minutes, with at most 7 two; no solid.

**Not covered**: all six pairs silent (the patch refuses it), solids without symmetry. The control with 11 holes shows that the program works, not how likely it is to find 9 or 7.

**Next**: the code on the axis with silent pairs (`RING`, `TYPES`; the patch ignores both), which made the other searches hundreds of times as fast. Codes of the known solids with 11 holes: 2-43-5, 45--22, 55--22, 45--23, 2-5-34, 4-5-33.

**What would kill it**: no solid with 9 or 7 holes in one night whose control finds 11 again and again.
