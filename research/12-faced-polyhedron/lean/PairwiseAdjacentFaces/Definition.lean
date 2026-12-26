import Mathlib.Geometry.Polygon.Basic
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.LinearAlgebra.AffineSpace.FiniteDimensional

/-!
# Closed polyhedra with pairwise adjacent faces: the definition

For which `n` is there a closed polyhedral surface in ordinary space with exactly `n` faces, each a
planar simple polygon, exactly three of them at every corner, such that every two faces share an edge?
This file says what the question means and proves nothing. It is target S1 of `SPEC.md`.

Two faces may share several edges, and the genus of the surface is free.
-/

open Set

noncomputable section

namespace PairwiseAdjacentFaces

/-- Ordinary space. -/
abbrev Space := EuclideanSpace ℝ (Fin 3)

/-- A face is given by its corners in cyclic order. Until the clauses below are required, this is any
closed chain of points. -/
structure Face where
  /-- The number of corners. -/
  size : ℕ
  [size_ne_zero : NeZero size]
  /-- The corners; `polygon k` and `polygon (k + 1)` are neighbours, and the last corner is followed by
  the first one. -/
  polygon : Polygon Space size

attribute [instance] Face.size_ne_zero

namespace Face

variable (A : Face)

/-- The `k`-th edge: the closed segment from corner `k` to the next corner. -/
def edge (k : Fin A.size) : Set Space := A.polygon.edgeSet ℝ k

/-- The contour: the union of the edges. -/
def contour : Set Space := A.polygon.boundary ℝ

/-- The plane of the face (for a face that satisfies `Planar` and `ProperCorners`). -/
def plane : Set Space := affineSpan ℝ (range A.polygon)

/-- The points inside the contour: those points of the plane, off the contour, that cannot escape to
infinity in the plane without crossing the contour. -/
def inside : Set Space :=
  {p ∈ A.plane \ A.contour | Bornology.IsBounded (connectedComponentIn (A.plane \ A.contour) p)}

/-- The face as a piece of surface: the contour and everything inside it. -/
def region : Set Space := A.contour ∪ A.inside

/-- All corners lie in one plane. -/
def Planar : Prop := Coplanar ℝ (range A.polygon)

/-- Three consecutive corners never lie on one line: no edge has length zero, and no corner is straight
or folded back. -/
def ProperCorners : Prop := A.polygon.HasNondegenerateVertices ℝ

/-- The contour does not touch or cross itself: two edges that are not neighbours have no common point.
(Neighbouring edges meet only in their common corner because of `ProperCorners`.) -/
def Simple : Prop :=
  ∀ k l : Fin A.size, l ≠ k → l ≠ k + 1 → k ≠ l + 1 → Disjoint (A.edge k) (A.edge l)

end Face

variable {n : ℕ}

/-- The segment `s` is an edge of both faces. -/
def IsCommonEdge (A B : Face) (s : Set Space) : Prop := (∃ k, A.edge k = s) ∧ ∃ l, B.edge l = s

/-- The faces `F 0, ..., F (n - 1)` form a closed polyhedral surface, embedded in space, with exactly
three faces at every corner. The surface may still have several connected parts. -/
structure IsClosedPolyhedron (F : Fin n → Face) : Prop where
  /-- There is at least one face. -/
  nonempty : 0 < n
  /-- Every face is planar ... -/
  planar : ∀ i, (F i).Planar
  /-- ... with proper corners ... -/
  properCorners : ∀ i, (F i).ProperCorners
  /-- ... and its contour is a simple polygon. -/
  simple : ∀ i, (F i).Simple
  /-- Closed: every edge of a face is an edge of exactly one other face. -/
  closed : ∀ i k, ∃! j, j ≠ i ∧ ∃ l, (F j).edge l = (F i).edge k
  /-- Every corner of a face is a corner of exactly three faces, this one included. -/
  threeAtCorner : ∀ i k, {j | (F i).polygon k ∈ range (F j).polygon}.ncard = 3
  /-- Embedded: two different faces have no common points except those of their common edges. -/
  embedded : ∀ i j, i ≠ j → ∀ p ∈ (F i).region ∩ (F j).region,
    ∃ s, IsCommonEdge (F i) (F j) s ∧ p ∈ s

/-- Every two faces share an edge. This also makes the surface connected. -/
def PairwiseAdjacent (F : Fin n → Face) : Prop :=
  ∀ i j, i ≠ j → ∃ s, IsCommonEdge (F i) (F j) s

/-- There is a closed polyhedron with exactly `n` faces, every two of which share an edge. -/
def ExistsWithFaces (n : ℕ) : Prop :=
  ∃ F : Fin n → Face, IsClosedPolyhedron F ∧ PairwiseAdjacent F

end PairwiseAdjacentFaces
