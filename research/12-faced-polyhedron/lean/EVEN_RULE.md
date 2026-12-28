# The even rule in Lean

**Proved, 2026-12-28.** For every even n >= 8 there is a closed polyhedron with exactly n faces, every two of which share an edge:

    theorem PairwiseAdjacentFaces.even_rule (n : ℕ) (hn : Even n) (h8 : 8 ≤ n) : ExistsWithFaces n

It is the statement of [the written theorem](../../../proofs/even-number-of-faces.md) for the bundles (k, 2, 2, 2), n = k + 6, without its numbers of corners, edges and holes. No `sorry`, no `native_decide`, axioms `propext`, `Classical.choice`, `Quot.sound`.

**What a person has to read:** [`Definition.lean`](PairwiseAdjacentFaces/Definition.lean) (what `ExistsWithFaces` means; the same file as for the single solids, frozen before any proof) and the statement above. Lean checks the rest, about 5,500 lines.

**Who made and checked it:** an Opus session wrote the proof in two sittings of the night of 2026-12-27; the lead session read the statement and the chain, searched the text for ways around the kernel, built it again from nothing in a separate folder and proved the statement once more from it, written out with the words of the definition. Two further kernels, both proved sound, accept it ([con-leche and con-ron](README.md#two-verified-kernels)). No person has read it.

## The proof

The planes are those of `rule.py` with k sheets X_1, ..., X_k in the large bundle and six more planes Y1, Y2, Z1, Z2, P1, P2; they depend on two small numbers eps and delta.

1. **Contours by a formula.** `EvenRuleTable.lean` says for every k which corners a face has and in which order, and for every corner on which side of every plane it lies (a table of signs).
2. **The table is right** (`table_ok`, in `EvenRuleSignTable.lean`): for every k >= 1 and all small enough eps and delta, at every point of the table the three planes meet in exactly one point, and every plane of the solid has the sign that the table gives. This is the only geometry; no bound for eps and delta is claimed, it depends on k.
3. **The rest is finite** (`exists_of_comb`, in `EvenRuleSound.lean`): a list `Comb k` of conditions on contours and signs implies a closed polyhedron with k + 6 pairwise adjacent faces.
   For `embedded`, the hard clause, one point of the plane is enough for each pair of faces and each gap between their common edges: the ray from it through a common point leaves the face without meeting the contour.
4. **From k to k + 2 by leaving out** (`chk_step`, in `EvenRuleInduction.lean`): every condition speaks of a few sheets only. With k >= 18 two neighbouring sheets are not among them. Without these two the condition for k + 2 is the condition for k, because the table depends only on the order of the numbers.
5. **Small k by computation** (`EvenRuleSmall.lean`): k = 2, 4, ..., 18, checked by the kernel of Lean. This takes three and a half of the five minutes of the build.

Not claimed: that the common edges, V, E and the genus are those of the written theorem; a bound for eps and delta.

    lake build PairwiseAdjacentFaces.EvenRuleTheorem

`even_rule.py` compares the contours with the exact solids for n = 8, 10, ..., 20. It was the first step and nothing in the proof rests on it.
