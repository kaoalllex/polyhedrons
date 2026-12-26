import PairwiseAdjacentFaces.Solids
import PairwiseAdjacentFaces.WrongData

/-!
# Tests of the definition

A checked proof says nothing about whether the definition means what it should. Here the definition is
tried on objects whose status is clear: the inside of a triangle, solids that must be accepted, and objects
that must be refused, each for the reason given.
-/

open Set

namespace PairwiseAdjacentFaces

open Model V4

/-! ### The inside of a face -/

/-- The inside of the triangle `(0,0), (1,0), (0,1)` contains every point with positive coordinates and
`x + y < 1`: `Face.inside` is not empty by accident. -/
theorem mem_inside_triangle {n : ℕ} {M : Model n} (h1 : M.OnPlanes) (h2 : M.CornersOK) {i : Fin n}
    (hp : M.plane i = ⟨0, 0, 1, 0⟩)
    (e1 : ∃ k, M.corner i k = ⟨0, 0, 0, 1⟩ ∧ M.corner i (k + 1) = ⟨1, 0, 0, 1⟩)
    (e2 : ∃ k, M.corner i k = ⟨1, 0, 0, 1⟩ ∧ M.corner i (k + 1) = ⟨0, 1, 0, 1⟩)
    (e3 : ∃ k, M.corner i k = ⟨0, 1, 0, 1⟩ ∧ M.corner i (k + 1) = ⟨0, 0, 0, 1⟩)
    {p : Space} (hz : p 2 = 0) (hx : 0 < p 0) (hy : 0 < p 1) (hs : p 0 + p 1 < 1)
    (hc : p ∉ (M.face i).contour) : p ∈ (M.face i).inside := by
  have plane_iff : ∀ q : Space, q ∈ (M.face i).plane ↔ q 2 = 0 := by
    intro q
    rw [plane_eq h1 h2, hp]
    simp [val]
  -- the open triangle and the open outer part cover the plane without the contour
  let T : Set Space := {q | 0 < q 0 ∧ 0 < q 1 ∧ q 0 + q 1 < 1}
  let U : Set Space := {q | q 0 < 0} ∪ ({q | q 1 < 0} ∪ {q | 1 < q 0 + q 1})
  have c : ∀ k, Continuous fun q : Space => q k := fun k => by fun_prop
  have hT : IsOpen T := (isOpen_lt continuous_const (c 0)).and
    ((isOpen_lt continuous_const (c 1)).and (isOpen_lt ((c 0).add (c 1)) continuous_const))
  have hU : IsOpen U := (isOpen_lt (c 0) continuous_const).union
    ((isOpen_lt (c 1) continuous_const).union (isOpen_lt continuous_const ((c 0).add (c 1))))
  have hTU : Disjoint T U := by
    rw [Set.disjoint_left]
    rintro q ⟨a, b, c⟩ (d | d | d) <;> rw [mem_ofPred_eq] at d <;> linarith
  have cover : (M.face i).plane \ (M.face i).contour ⊆ T ∪ U := by
    rintro q ⟨hq, hq'⟩
    rw [plane_iff] at hq
    by_contra h
    simp only [T, U, mem_union, mem_ofPred_eq, not_or, not_and, not_lt] at h
    obtain ⟨h, a, b, c⟩ := h
    apply hq'
    rw [contour_eq h1, mem_iUnion]
    rcases b.eq_or_lt with b0 | b0
    · obtain ⟨k, k1, k2⟩ := e1
      refine ⟨k, ?_⟩
      rw [k1, k2]
      exact ⟨1 - q 0, q 0, by linarith, a, by simp, by simp, by simp [← b0], by simp [hq]⟩
    rcases a.eq_or_lt with a0 | a0
    · obtain ⟨k, k1, k2⟩ := e3
      refine ⟨k, ?_⟩
      rw [k1, k2]
      exact ⟨q 1, 1 - q 1, by linarith, by linarith, by simp, by simp [← a0], by simp, by simp [hq]⟩
    · have := h a0 b0
      obtain ⟨k, k1, k2⟩ := e2
      refine ⟨k, ?_⟩
      rw [k1, k2]
      exact ⟨q 0, q 1, a, b, by push_cast; linarith, by simp, by simp, by simp [hq]⟩
  have hpS : p ∈ (M.face i).plane \ (M.face i).contour := ⟨(plane_iff p).2 hz, hc⟩
  refine ⟨hpS, ?_⟩
  have sub : connectedComponentIn ((M.face i).plane \ (M.face i).contour) p ⊆ T :=
    isPreconnected_connectedComponentIn.subset_left_of_subset_union hT hU hTU
      ((connectedComponentIn_subset _ _).trans cover)
      ⟨p, mem_connectedComponentIn hpS, hx, hy, hs⟩
  refine (Metric.isBounded_closedBall (x := (0 : Space)) (r := 2)).subset ?_
  intro q hq
  have t := sub hq
  have z : q 2 = 0 := (plane_iff q).1 (connectedComponentIn_subset _ _ hq).1
  rw [mem_closedBall_zero_iff, EuclideanSpace.norm_eq, Real.sqrt_le_left (by norm_num)]
  simp only [Fin.sum_univ_three, Real.norm_eq_abs, sq_abs, z]
  obtain ⟨a, b, c⟩ := t
  nlinarith

/-! ### Objects without one clause -/

/-- Zero faces are refused by `nonempty` alone: the other clauses say nothing about them. -/
theorem zero_faces_refused : ¬ ExistsWithFaces 0 := fun ⟨_, h, _⟩ => absurd h.nonempty (lt_irrefl 0)

/-- Fewer than three faces are impossible, because three faces meet at a corner. -/
theorem three_le_of_exists {n : ℕ} (h : ExistsWithFaces n) : 3 ≤ n := by
  obtain ⟨F, h, -⟩ := h
  have := h.threeAtCorner ⟨0, h.nonempty⟩ 0
  rw [← this]
  exact (Set.ncard_le_card _).trans (by simp)

/-- Different indices are different faces: `n` counts faces, not repetitions. -/
theorem faces_differ {n : ℕ} {F : Fin n → Face} (h : IsClosedPolyhedron F) : Function.Injective F := by
  intro i j hij
  by_contra hne
  have h3 := h.threeAtCorner i 0
  obtain ⟨c, hc, hcn⟩ : ∃ c ∈ {j | (F i).polygon 0 ∈ range (F j).polygon}, c ∉ ({i, j} : Set (Fin n)) := by
    apply Set.exists_mem_notMem_of_ncard_lt_ncard
    · rw [h3, Set.ncard_pair hne]; norm_num
    · exact Set.toFinite _
  simp only [mem_insert_iff, mem_singleton_iff, not_or] at hcn
  have mem : ∀ (A : Face) (k : Fin A.size), A.polygon k ∈ A.region := fun A k =>
    Or.inl (mem_iUnion.2 ⟨k, left_mem_affineSegment ℝ _ _⟩)
  obtain ⟨m, hm⟩ := hc
  obtain ⟨s, ⟨⟨k, hk⟩, l, hl⟩, -⟩ :=
    h.embedded i c (Ne.symm hcn.1) _ ⟨mem (F i) 0, hm ▸ mem (F c) m⟩
  obtain ⟨d, -, hd⟩ := h.closed i k
  have e1 := hd c ⟨hcn.1, l, by rw [hl, hk]⟩
  have e2 := hd j ⟨Ne.symm hne, by rw [← hij]; exact ⟨k, rfl⟩⟩
  exact hcn.2 (e1.trans e2.symm)

/-- A prism is a closed polyhedron, but two of its faces share no edge. -/
theorem prism_accepted_but_not_adjacent :
    IsClosedPolyhedron prism.face ∧ ¬ PairwiseAdjacent prism.face := by
  have h1 : prism.OnPlanes := by decide +kernel
  refine ⟨isClosedPolyhedron (cert := prismCert) (by norm_num) h1 (by decide +kernel)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel), fun h => ?_⟩
  -- a corner of the bottom would lie in the plane of the top
  obtain ⟨s, ⟨k, hk⟩, l, hl⟩ := h 0 1 (by decide)
  change Fin (prism.corners 0).length at k
  change Fin (prism.corners 1).length at l
  rw [face_edge h1] at hk hl
  have m := pt_mem_seg ((h1 0).2 k).1 (prism.corner 0 (k + 1))
  rw [hk, ← hl] at m
  have v := (val_pt_eq_zero ((h1 0).2 k).1 _).1 (seg_val ((h1 1).2 l).2 ((h1 1).2 (l + 1)).2 m)
  have : ∀ k, dot (prism.plane 1) (prism.corner 0 k) ≠ 0 := by decide +kernel
  exact this k v

/-- Six upright walls satisfy every clause of `IsClosedPolyhedron` except `closed`: their upper and lower edges are free, and
three walls meet at every upright edge. -/
theorem walls_only_not_closed :
    (0 < 6 ∧ (∀ i, (walls.face i).Planar) ∧ (∀ i, (walls.face i).ProperCorners) ∧
      (∀ i, (walls.face i).Simple) ∧
      (∀ i k, {j | (walls.face i).polygon k ∈ range (walls.face j).polygon}.ncard = 3) ∧
      ∀ i j, i ≠ j → ∀ p ∈ (walls.face i).region ∩ (walls.face j).region,
        ∃ s, IsCommonEdge (walls.face i) (walls.face j) s ∧ p ∈ s) ∧
    ¬ IsClosedPolyhedron walls.face := by
  have h1 : walls.OnPlanes := by decide +kernel
  have h2 : walls.CornersOK := by decide +kernel
  refine ⟨⟨by norm_num, planar h1 h2, properCorners h1 h2, simple h1 (by decide +kernel),
    threeAtCorner h1 (by decide +kernel), embedded (cert := wallsCert) h1 h2 (by decide +kernel)⟩,
    fun h => ?_⟩
  -- the lower edge of the first wall lies in no other wall
  obtain ⟨j, ⟨hj, l, hl⟩, -⟩ := h.closed 0 (0 : Fin (walls.corners 0).length)
  change Fin (walls.corners j).length at l
  rw [face_edge h1, face_edge h1] at hl
  have m := pt_mem_seg ((h1 0).2 0).1 (walls.corner 0 (0 + 1))
  have m' := pt_mem_seg ((h1 0).2 (0 + 1)).1 (walls.corner 0 0)
  rw [seg_comm] at m'
  rw [← hl] at m m'
  have v := (val_pt_eq_zero ((h1 0).2 _).1 _).1 (seg_val ((h1 j).2 l).2 ((h1 j).2 (l + 1)).2 m)
  have v' := (val_pt_eq_zero ((h1 0).2 _).1 _).1 (seg_val ((h1 j).2 l).2 ((h1 j).2 (l + 1)).2 m')
  have : ∀ j, j ≠ 0 → dot (walls.plane j) (walls.corner 0 0) = 0 →
      dot (walls.plane j) (walls.corner 0 (0 + 1)) ≠ 0 := by decide +kernel
  exact this j hj v v'

/-- Two tetrahedra that pass through each other satisfy every clause of `IsClosedPolyhedron` except
`embedded`. The common point used here is inside a face of the first and on an edge of the second. -/
theorem crossing_only_not_embedded :
    (0 < 8 ∧ (∀ i, (crossing.face i).Planar) ∧ (∀ i, (crossing.face i).ProperCorners) ∧
      (∀ i, (crossing.face i).Simple) ∧
      (∀ i k, ∃! j, j ≠ i ∧ ∃ l, (crossing.face j).edge l = (crossing.face i).edge k) ∧
      ∀ i k, {j | (crossing.face i).polygon k ∈ range (crossing.face j).polygon}.ncard = 3) ∧
    ¬ IsClosedPolyhedron crossing.face := by
  have h1 : crossing.OnPlanes := by decide +kernel
  have h2 : crossing.CornersOK := by decide +kernel
  refine ⟨⟨by norm_num, planar h1 h2, properCorners h1 h2, simple h1 (by decide +kernel),
    closed h1 (by decide +kernel), threeAtCorner h1 (by decide +kernel)⟩, fun h => ?_⟩
  have off : (V4.mk 1 1 0 4).pt ∉ (crossing.face 0).contour := by
    rw [contour_eq h1, mem_iUnion]
    rintro ⟨k, hk⟩
    have key : ∀ k, ∃ g ∈ crossing.helpers, SepClosed g ⟨1, 1, 0, 4⟩ ⟨1, 1, 0, 4⟩
        (crossing.corner 0 k) (crossing.corner 0 (k + 1)) := by decide +kernel
    obtain ⟨g, -, hg⟩ := key k
    exact Set.disjoint_left.1 (sepClosed_disjoint hg) (pt_mem_seg (by norm_num) _) hk
  have mem0 : (V4.mk 1 1 0 4).pt ∈ (crossing.face 0).inside :=
    mem_inside_triangle h1 h2 (by decide +kernel) (by decide +kernel) (by decide +kernel)
      (by decide +kernel) (by simp [pt]) (by simp [pt]) (by simp [pt]) (by simp [pt]; norm_num) off
  have mem4 : (V4.mk 1 1 0 4).pt ∈ (crossing.face 4).contour := by
    rw [contour_eq h1, mem_iUnion]
    refine ⟨(0 : Fin (crossing.corners 4).length), ?_⟩
    rw [show crossing.corner 4 0 = ⟨1, 1, -4, 4⟩ by decide +kernel,
      show crossing.corner 4 (0 + 1) = ⟨1, 1, 20, 4⟩ by decide +kernel]
    refine ⟨5 / 24, 1 / 24, by norm_num, by norm_num, ?_, ?_, ?_, ?_⟩ <;> simp [pt] <;> norm_num
  obtain ⟨s, ⟨⟨k, hk⟩, -⟩, hs⟩ := h.embedded 0 4 (by decide) _ ⟨Or.inr mem0, Or.inl mem4⟩
  exact off (mem_iUnion.2 ⟨k, by rw [← hk] at hs; exact hs⟩)

/-- A pyramid over a square is refused by `threeAtCorner`: four faces meet at the top. -/
theorem pyramid_refused :
    ¬ ∀ i k, {j | (pyramid.face i).polygon k ∈ range (pyramid.face j).polygon}.ncard = 3 := by
  intro h
  have h1 : pyramid.OnPlanes := by decide +kernel
  have := h 1 (2 : Fin (pyramid.corners 1).length)
  rw [facesAtCorner h1 1 2 (by decide +kernel)] at this
  exact absurd this (by decide +kernel)

/-- The pyramid breaks `embedded` as well: two opposite side faces have only the top in common. -/
theorem pyramid_not_embedded :
    ¬ ∀ i j, i ≠ j → ∀ p ∈ (pyramid.face i).region ∩ (pyramid.face j).region,
      ∃ s, IsCommonEdge (pyramid.face i) (pyramid.face j) s ∧ p ∈ s := by
  intro h
  have h1 : pyramid.OnPlanes := by decide +kernel
  have mem : ∀ (A : Face) (k : Fin A.size), A.polygon k ∈ A.region := fun A k =>
    Or.inl (mem_iUnion.2 ⟨k, left_mem_affineSegment ℝ _ _⟩)
  obtain ⟨m, hm⟩ : ∃ m, pyramid.corner 3 m = pyramid.corner 1 (2 : Fin (pyramid.corners 1).length) := by
    decide +kernel
  have e : (pyramid.face 3).polygon m = (pyramid.face 1).polygon (2 : Fin (pyramid.corners 1).length) :=
    congrArg V4.pt hm
  obtain ⟨s, ⟨⟨k, hk⟩, l, hl⟩, -⟩ := h 1 3 (by decide) _ ⟨mem _ _, e ▸ mem (pyramid.face 3) m⟩
  change Fin (pyramid.corners 1).length at k
  change Fin (pyramid.corners 3).length at l
  rw [face_edge h1] at hk hl
  have a := pt_mem_seg ((h1 1).2 k).1 (pyramid.corner 1 (k + 1))
  have b := pt_mem_seg ((h1 1).2 (k + 1)).1 (pyramid.corner 1 k)
  rw [seg_comm] at b
  rw [hk, ← hl] at a b
  have v := (val_pt_eq_zero ((h1 1).2 _).1 _).1 (seg_val ((h1 3).2 l).2 ((h1 3).2 (l + 1)).2 a)
  have w := (val_pt_eq_zero ((h1 1).2 _).1 _).1 (seg_val ((h1 3).2 l).2 ((h1 3).2 (l + 1)).2 b)
  have key : ∀ k, dot (pyramid.plane 3) (pyramid.corner 1 k) ≠ 0 ∨
    dot (pyramid.plane 3) (pyramid.corner 1 (k + 1)) ≠ 0 := by decide +kernel
  exact (key k).elim (fun f => f v) (fun f => f w)

/-! ### Single faces -/

/-- A contour that crosses itself is not simple. -/
theorem bowTie_refused : ¬ (bowTie.face 0).Simple := by
  intro h
  have h1 : bowTie.OnPlanes := by decide +kernel
  have := h (0 : Fin (bowTie.corners 0).length) (2 : Fin (bowTie.corners 0).length)
    (show (2 : Fin (bowTie.corners 0).length) ≠ 0 by decide +kernel)
    (show (2 : Fin (bowTie.corners 0).length) ≠ 0 + 1 by decide +kernel)
    (show (0 : Fin (bowTie.corners 0).length) ≠ 2 + 1 by decide +kernel)
  rw [face_edge h1, face_edge h1, Set.disjoint_left] at this
  refine this (a := (V4.mk 1 1 0 2).pt) ?_ ?_
  · rw [show bowTie.corner 0 0 = ⟨0, 0, 0, 1⟩ by decide +kernel,
      show bowTie.corner 0 (0 + 1) = ⟨1, 1, 0, 1⟩ by decide +kernel]
    refine ⟨1 / 2, 1 / 2, by norm_num, by norm_num, ?_, ?_, ?_, ?_⟩ <;> simp [pt]; norm_num
  · rw [show bowTie.corner 0 2 = ⟨1, 0, 0, 1⟩ by decide +kernel,
      show bowTie.corner 0 (2 + 1) = ⟨0, 1, 0, 1⟩ by decide +kernel]
    refine ⟨1 / 2, 1 / 2, by norm_num, by norm_num, ?_, ?_, ?_, ?_⟩ <;> simp [pt]; norm_num

/-- A straight corner is refused. -/
theorem straight_refused : ¬ (straight.face 0).ProperCorners := by
  intro h
  have h := h (0 : Fin (straight.corners 0).length)
  change AffineIndependent ℝ ![(V4.mk 0 0 0 1).pt, (V4.mk 1 0 0 1).pt, (V4.mk 2 0 0 1).pt] at h
  rw [affineIndependent_iff_not_collinear_set] at h
  apply h
  rw [collinear_iff_of_mem (p₀ := (V4.mk 0 0 0 1).pt) (by simp)]
  refine ⟨!₂[1, 0, 0], ?_⟩
  simp only [mem_insert_iff, mem_singleton_iff, forall_eq_or_imp, forall_eq]
  refine ⟨⟨0, ?_⟩, ⟨1, ?_⟩, ⟨2, ?_⟩⟩ <;> ext i <;> fin_cases i <;> simp [pt]

/-- Four corners that do not lie in one plane are refused. -/
theorem skew_refused :
    ¬ (Face.mk 4 ⟨![!₂[0, 0, 0], !₂[1, 0, 0], !₂[0, 1, 0], !₂[0, 0, 1]]⟩).Planar := by
  intro h
  rw [Face.Planar, coplanar_iff_finrank_le_two] at h
  have top : vectorSpan ℝ (range (![!₂[0, 0, 0], !₂[1, 0, 0], !₂[0, 1, 0], !₂[0, 0, 1]] :
      Fin 4 → Space)) = ⊤ := by
    rw [eq_top_iff]
    intro v _
    have m : ∀ k : Fin 4, (![!₂[0, 0, 0], !₂[1, 0, 0], !₂[0, 1, 0], !₂[0, 0, 1]] : Fin 4 → Space) k -
        !₂[0, 0, 0] ∈ vectorSpan ℝ (range (![!₂[0, 0, 0], !₂[1, 0, 0], !₂[0, 1, 0], !₂[0, 0, 1]] :
          Fin 4 → Space)) := fun k => vsub_mem_vectorSpan ℝ ⟨k, rfl⟩ ⟨0, rfl⟩
    have e : v = v 0 • ((!₂[1, 0, 0] : Space) - !₂[0, 0, 0]) + v 1 • ((!₂[0, 1, 0] : Space) - !₂[0, 0, 0])
        + v 2 • ((!₂[0, 0, 1] : Space) - !₂[0, 0, 0]) := by
      ext i; fin_cases i <;> simp
    rw [e]
    exact Submodule.add_mem _ (Submodule.add_mem _ (Submodule.smul_mem _ _ (m 1))
      (Submodule.smul_mem _ _ (m 2))) (Submodule.smul_mem _ _ (m 3))
  change Module.finrank ℝ (vectorSpan ℝ (range (![!₂[0, 0, 0], !₂[1, 0, 0], !₂[0, 1, 0], !₂[0, 0, 1]] :
      Fin 4 → Space))) ≤ 2 at h
  rw [top, finrank_top] at h
  simp at h

end PairwiseAdjacentFaces
