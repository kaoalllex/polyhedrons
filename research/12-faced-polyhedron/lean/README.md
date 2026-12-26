# Pilot in Lean

The question "is there a closed polyhedron with n faces, every two of which share an edge?" written in Lean 4 with Mathlib, and a checked proof for n = 4, 7 and 10.

**What a person has to read:** [`Definition.lean`](PairwiseAdjacentFaces/Definition.lean), about 100 lines, and the three statements in [`Solids.lean`](PairwiseAdjacentFaces/Solids.lean).
Lean checks the rest. The proofs use only the three standard axioms of Lean, no `native_decide` and no `sorry`. No person has read the definition yet.

| File | Content |
|---|---|
| `Definition.lean` | the definition, committed before any proof (3fcff02b) and not changed since |
| `Solids.lean` | the tetrahedron, Szilassi's polyhedron, the solid with 10 faces and genus 6 ([witness](../witnesses/s1_10_genus6_polished.json)) |
| `Tests.lean` | does the definition mean what it should? See below |
| `Geometry.lean`, `Checker.lean` | a finite check on integers, and the proof that it is sufficient |
| `Data.lean`, `WrongData.lean` | certificates, written by `generate.py`; nothing in them has to be trusted |

    cd research/12-faced-polyhedron/lean
    lake exe cache get
    lake build

This needs [elan](https://github.com/leanprover/elan) and about 8 GB of disk space; the build itself takes two minutes.

## Tests of the definition

| Clause | Object | Proved in Lean |
|---|---|---|
| inside of a face | a triangle | its inner points are inside |
| `nonempty` | no faces at all | refused; also n >= 3 for every solid |
| `closed` | six upright walls over the six lines between four points | all other clauses hold, `closed` fails |
| `embedded` | two tetrahedra that pass through each other | all other clauses hold, `embedded` fails |
| `PairwiseAdjacent` | a prism with a slanted top | a closed polyhedron, but two faces share no edge |
| `threeAtCorner` | a pyramid over a square | refused by this clause; it breaks `embedded` too |
| `planar`, `properCorners`, `simple` | a skew quadrilateral, a straight corner, a bow tie | refused, tested on single faces only |

## Open points for the reader

* `embedded` lets two faces meet only in common edges, so two faces that touch in one corner are already refused. By a hand argument `threeAtCorner` then follows from the other clauses. It stays, because the question names it.
* The text in [`proofs`](../../../proofs/README.md#the-solids) also says that different faces lie in different planes. The definition does not say it. By a hand argument it follows for pairwise adjacent faces: two faces in one plane force the third face at
  each end of their common edge into the same plane, then all faces, and a closed surface does not fit into a plane. For the three solids here the planes are different.
* The genus is not part of the statement.
