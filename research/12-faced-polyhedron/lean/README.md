# Proofs in Lean

The question "is there a closed polyhedron with n faces, every two of which share an edge?" written in Lean 4 with Mathlib, and a checked proof for n = 4, 7, 11 and **every even n >= 8** ([the even rule](EVEN_RULE.md), 2026-12-28); for 10, 11 and 12 faces also with a solid given by numbers. A second statement counts corners and edges and so the holes: 12 faces with 8 holes, 11 with 8, 10 with 6.

**What a person has to read:** [`Definition.lean`](PairwiseAdjacentFaces/Definition.lean), about 100 lines, [`Holes.lean`](PairwiseAdjacentFaces/Holes.lean), 25 lines, and the statements in [`Solids.lean`](PairwiseAdjacentFaces/Solids.lean) and at the end of [`EvenRuleTheorem.lean`](PairwiseAdjacentFaces/EvenRuleTheorem.lean).
Lean checks the rest. The proofs use only the three standard axioms of Lean, no `native_decide` and no `sorry`. The definition uses these notions of Mathlib: `Polygon` with `edgeSet`, `boundary` and
`HasNondegenerateVertices`, `affineSpan`, `Coplanar`, `connectedComponentIn`, `Bornology.IsBounded`.

**Who has read the definition:** a second AI session, on 2026-12-26, without the comments of this page and before seeing the question it should express. It found that the definition says what S1 in [`SPEC.md`](../SPEC.md) says, and nothing wrong. No person has read it yet.

| File | Content |
|---|---|
| `Definition.lean` | the definition, committed before any proof (3fcff02b) and not changed since |
| `Solids.lean` | the tetrahedron, Szilassi's polyhedron, the solids with 10 faces, genus 6 ([witness](../witnesses/s1_10_genus6_polished.json)), 11 faces, genus 8 ([witness](../witnesses/s1_11_genus8_polished.json)), and 12 faces, genus 8 ([witness](../witnesses/s1_12_genus8_polished.json)) |
| `Holes.lean` | corners and edges as sets of points and of segments, Euler's formula with g holes; written on 2026-12-27, after the definition, which it leaves as it is |
| `Tests.lean` | does the definition mean what it should? See below |
| `Geometry.lean`, `Checker.lean`, `Counting.lean` | a finite check on integers, and the proof that it is sufficient |
| `Data.lean`, `WrongData.lean` | certificates, written by `generate.py`; nothing in them has to be trusted |
| `EvenRuleTheorem.lean` and the 16 files it rests on | for every even n >= 8 there is a solid with n faces, by one formula: [the proof in five steps](EVEN_RULE.md) |
| `even_rule.py` | the contours of the formula against exact solids for n = 8 to 20; nothing rests on it |

    cd research/12-faced-polyhedron/lean
    lake exe cache get
    lake build

This needs [elan](https://github.com/leanprover/elan) and about 8 GB of disk space; the build itself takes about seven minutes on one core, half of them for `EvenRuleSmall.lean`.

## Two verified kernels

Lean's own kernel is a large program that nobody has proved right. Two smaller ones are proved never to accept a proof of a contradiction: [con-leche](https://github.com/leanprover/con-leche), written in Lean, and [con-ron](https://github.com/leanprover/con-ron), its port to Rust. Both come with Lean 4.37.1 and accept the three theorems with holes
and everything they rest on, 26,649 declarations (2026-12-27; 25 and 45 seconds). They must report this number: a file without declarations is accepted too. All ten theorems of `Solids.lean` are accepted as well, 26,722 declarations. Both accept the even rule, 26,820 declarations (2026-12-28; the export of `EvenRuleTheorem` with the theorem `even_rule` has 192 MB).

    export PATH="$HOME/.elan/toolchains/leanprover--lean4---v4.37.1/bin:$PATH"
    export P=PairwiseAdjacentFaces
    lake env leanexport $P.Solids -- $P.exists_with_10_faces_6_holes $P.exists_with_11_faces_8_holes $P.exists_with_12_faces_8_holes > solids.ndjson
    con-ron solids.ndjson
    con-leche solids.ndjson

## Tests of the definition

| Clause | Object | Proved in Lean |
|---|---|---|
| inside of a face | a triangle | its inner points are inside |
| `nonempty` | no faces at all | refused; also n >= 3 for every solid, and faces with different numbers are different |
| `closed` | six upright walls over the six lines between four points | all other clauses of `IsClosedPolyhedron` hold, `closed` fails |
| `embedded` | two tetrahedra that pass through each other | all other clauses of `IsClosedPolyhedron` hold, `embedded` fails |
| `PairwiseAdjacent` | a prism with a slanted top | a closed polyhedron, but two faces share no edge |
| `threeAtCorner` | a pyramid over a square | refused by this clause, and by `embedded` as well |
| `planar`, `properCorners`, `simple` | a skew quadrilateral, a straight corner, a bow tie | refused, tested on single faces only |

## Open points for the reader

* `embedded` lets two faces meet only in common edges, so two faces that touch in one corner are already refused. By a hand argument `threeAtCorner` then follows from the other clauses. It stays, because the question names it.
* The text in [`proofs`](../../../proofs/README.md#the-solids) also says that different faces lie in different planes. The definition does not say it. By a hand argument it follows for pairwise adjacent faces: two faces in one plane force the third face at
  each end of their common edge into the same plane, then all faces, and a closed surface does not fit into a plane. For the five solids here the planes are different.
* The definition counts the faces at a corner, not the planes. The plane of a fourth, distant face may pass through a corner, which `SPEC.md` section 3 does not allow. By a hand argument this changes nothing for existence, because the planes can be moved a little. In the five solids here every corner lies on exactly three planes.
* That the inside of a face is right is proved for a triangle only. For other polygons it is the Jordan curve theorem.
* The genus is not part of the definition. `HasHoles` counts corners and edges; that a connected closed surface with V - E + n = 2 - 2g has g holes is the classification of surfaces and not proved here. The surface is connected because every two faces share an edge.
