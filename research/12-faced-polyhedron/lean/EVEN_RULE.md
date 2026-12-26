# The even rule in Lean: size of the task (2026-12-26)

Goal: `∀ n, Even n → 8 ≤ n → ExistsWithFaces n`, that is [the theorem on even numbers of faces](../../../proofs/even-number-of-faces.md) for the bundles (k, 2, 2, 2), n = k + 6.
Nothing of it is proved in Lean yet. The present checker decides one solid at a time and cannot give it.

**What makes it look possible.** The definition wants the contour of every face as a list of corners. For (k, 2, 2, 2) these lists are explicit: one formula each for the sheets 1, k, even i and odd i of the
large bundle, and one for each of the six other faces ([`even_rule.py`](even_rule.py)). They agree with the exact solids for n = 8, 10, ..., 20 (EXACT); for all k the formulas are read off, not proved (CONJECTURE).

**Steps**

1. Points and planes over a real parameter in place of integers. `Geometry.lean` carries over; the checks become statements instead of computations.
2. Signs: which side of a plane a corner lies on, for all k and small eps, delta. For a fixed k these are finitely many determinants, so "for all small enough" is enough and no bound is needed (Lemma 3 of the text).
   Only the large bundle has a parameter: four, three, two or one of its sheets with none to three of six fixed planes.
3. Contours: `properCorners`, `simple`, `closed`, `threeAtCorner` and `PairwiseAdjacent` from the formulas and the signs.
4. `embedded`: for every two faces a cover of their common line with paths to infinity, as in `Checker.lean`, but for all k. The kinds of pairs are finite: two sheets of the large bundle by the parity of their numbers, a sheet with one of six faces, two of the six.
   The paths have to be found first. **This is the hard step**; the text argues with convex pieces instead.

**First test, one session:** step 2, and step 4 for the pairs of sheets (i, j) with both numbers even. **Kill rule:** no uniform paths for these pairs for k up to 12 after one session. Then the rule stays a written proof.
The whole task is several times larger than the pilot (guess, not measured).
