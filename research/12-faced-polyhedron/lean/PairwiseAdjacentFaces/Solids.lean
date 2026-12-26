import PairwiseAdjacentFaces.Data

/-!
# Solids with 4, 7, 10, 11 and 12 faces

The finite conditions are evaluated by the kernel of Lean (`decide +kernel`), so the theorems rest on the
three standard axioms only. `#print axioms` at the end shows it.
-/

namespace PairwiseAdjacentFaces

open Model

/-- The tetrahedron. -/
theorem exists_with_4_faces : ExistsWithFaces 4 :=
  have h : tetrahedron.OnPlanes := by decide +kernel
  ⟨tetrahedron.face, isClosedPolyhedron (cert := tetrahedronCert) (by norm_num) h
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel), pairwiseAdjacent h (by decide +kernel)⟩

/-- Szilassi's polyhedron. -/
theorem exists_with_7_faces : ExistsWithFaces 7 :=
  have h : szilassi.OnPlanes := by decide +kernel
  ⟨szilassi.face, isClosedPolyhedron (cert := szilassiCert) (by norm_num) h
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel), pairwiseAdjacent h (by decide +kernel)⟩

/-- **There is a closed polyhedron with exactly 10 faces, every two of which share an edge.** -/
theorem exists_with_10_faces : ExistsWithFaces 10 :=
  have h : ten.OnPlanes := by decide +kernel
  ⟨ten.face, isClosedPolyhedron (cert := tenCert) (by norm_num) h
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel), pairwiseAdjacent h (by decide +kernel)⟩

/-- **There is a closed polyhedron with exactly 11 faces, every two of which share an edge.** -/
theorem exists_with_11_faces : ExistsWithFaces 11 :=
  have h : eleven.OnPlanes := by decide +kernel
  ⟨eleven.face, isClosedPolyhedron (cert := elevenCert) (by norm_num) h
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel), pairwiseAdjacent h (by decide +kernel)⟩

/-- **There is a closed polyhedron with exactly 12 faces, every two of which share an edge.** -/
theorem exists_with_12_faces : ExistsWithFaces 12 :=
  have h : twelve.OnPlanes := by decide +kernel
  ⟨twelve.face, isClosedPolyhedron (cert := twelveCert) (by norm_num) h
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel), pairwiseAdjacent h (by decide +kernel)⟩

end PairwiseAdjacentFaces

#print axioms PairwiseAdjacentFaces.exists_with_4_faces
#print axioms PairwiseAdjacentFaces.exists_with_7_faces
#print axioms PairwiseAdjacentFaces.exists_with_10_faces
#print axioms PairwiseAdjacentFaces.exists_with_11_faces
#print axioms PairwiseAdjacentFaces.exists_with_12_faces
