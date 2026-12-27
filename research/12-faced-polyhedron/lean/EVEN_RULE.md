# The even rule in Lean: size of the task (2026-12-26)

Goal: `∀ n, Even n → 8 ≤ n → ExistsWithFaces n`, that is [the theorem on even numbers of faces](../../../proofs/even-number-of-faces.md) for the bundles (k, 2, 2, 2), n = k + 6.
The checker of the pilot decides one solid at a time and cannot give it. The first test below is passed; the theorem is not proved in Lean yet.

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

## The first test is passed (2026-12-27)

By an Opus session in 35 minutes; built again and read by the lead session. Checked by Lean without `sorry`, axioms `propext`, `Classical.choice`, `Quot.sound`:

* `sheets_embedded'` in [`EvenRuleSheets.lean`](PairwiseAdjacentFaces/EvenRuleSheets.lean): for every even k there is c > 0 such that for all 0 < eps, delta < c and all sheets i < j of the large bundle, of any parity, every common point of the two faces lies on a common edge. This is the clause `embedded` for these pairs.
* `sheets_adjacent`: every two sheets share an edge. `sheet_corners`: the corners of sheet j lie on their three planes, and every earlier sheet that is not one of them is positive there.

**Why it is easier than expected.** Every corner of sheet j is on the positive side of every earlier sheet i, or on it. So the face j lies on one side of the plane i, and a point of the common line that is not on the contour of j goes to infinity along one ray, away from a corner of j. No list of pieces of the line, nothing that depends on k.

**Left**: the signs of the other planes; `properCorners`, `simple`, `closed`, `threeAtCorner`; the pairs with one of the six other faces. For Y1Y2, Z1Z2, P1P2 and for a sheet with Y2 or Z1 the same one-sided argument works in all cases tried (k up to 16). The other pairs need real paths; one ray for each piece of the line is enough up to k = 12, with one exception in two kinds of pairs, and the number of pieces grows with k.

    lake build PairwiseAdjacentFaces.EvenRuleSheets
