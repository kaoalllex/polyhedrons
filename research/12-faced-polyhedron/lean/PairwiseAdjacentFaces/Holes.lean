import PairwiseAdjacentFaces.Definition

/-!
# The number of holes

`Definition.lean` leaves the genus free. Here the corners and the edges of a closed polyhedron are counted
as points and as segments of space. A connected closed surface with `V` corners, `E` edges and `n` faces, all
of them discs, has `g` holes when `V - E + n = 2 - 2 g` (Euler). Pairwise adjacent faces are connected.
-/

open Set

noncomputable section

namespace PairwiseAdjacentFaces

variable {n : ℕ}

/-- All corners of the faces, as points of space. -/
def cornerSet (F : Fin n → Face) : Set Space := {p | ∃ i, p ∈ range (F i).polygon}

/-- All edges of the faces, as segments of space. -/
def edgeSet (F : Fin n → Face) : Set (Set Space) := {s | ∃ i k, (F i).edge k = s}

/-- Euler's formula with `g` holes. The two sets are finite, so `ncard` counts them. -/
def HasHoles (F : Fin n → Face) (g : ℤ) : Prop :=
  (cornerSet F).Finite ∧ (edgeSet F).Finite ∧
    ((cornerSet F).ncard : ℤ) - (edgeSet F).ncard + n = 2 - 2 * g

/-- There is a closed polyhedron with exactly `n` faces and `g` holes, every two faces of which share an edge. -/
def ExistsWithFacesAndHoles (n : ℕ) (g : ℤ) : Prop :=
  ∃ F : Fin n → Face, IsClosedPolyhedron F ∧ PairwiseAdjacent F ∧ HasHoles F g

end PairwiseAdjacentFaces
