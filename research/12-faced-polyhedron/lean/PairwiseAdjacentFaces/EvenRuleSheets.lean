import PairwiseAdjacentFaces.EvenRuleCorners
import PairwiseAdjacentFaces.EvenRuleTriples

/-!
# The even rule: two faces of the large bundle have only common edges in common

For every even `k` and all small enough `ε, δ`: the faces of the sheets `i < j` of the bundle of size `k` meet
only in common edges (`sheets_embedded`). The face `j` lies on one side of the sheet `i`.
-/

open Filter Topology Set

namespace PairwiseAdjacentFaces.EvenRule

open Pl

/-! ### Points on three planes -/

section Vertex

variable {k : ℕ} {ε δ : ℝ} {A B C : Pl} {p : Space}

theorem On.rot (h : On k ε δ A B C p) : On k ε δ B C A p := ⟨h.2.1, h.2.2, h.1⟩
theorem On.swap (h : On k ε δ A B C p) : On k ε δ A C B p := ⟨h.1, h.2.2, h.2.1⟩

theorem vertex_swap (A B C : Pl) : vertex k ε δ A B C = vertex k ε δ A C B := by
  unfold vertex; congr 1; ext p; exact ⟨On.swap, On.swap⟩
theorem vertex_rot (A B C : Pl) : vertex k ε δ A B C = vertex k ε δ B C A := by
  unfold vertex; congr 1; ext p; exact ⟨On.rot, fun h => h.rot.rot⟩

theorem vertex_outer (A B C : Pl) : vertex k ε δ A B C = vertex k ε δ C B A := by
  rw [vertex_rot A, vertex_rot C, vertex_swap B]
theorem vertex_inner (A B C : Pl) : vertex k ε δ A B C = vertex k ε δ B A C := by
  rw [vertex_rot B, vertex_swap A]

end Vertex

/-! ### All corners of the sheets -/

/-- The corner of the sheet `j` with the planes `A` and `B` exists, and the earlier sheets are positive there. -/
def Fine (k j : ℕ) (A B : Pl) (x : ℝ × ℝ) : Prop :=
  (∃ p, On k x.1 x.2 (X j) A B p) ∧
    ∀ p, On k x.1 x.2 (X j) A B p → ∀ i, 1 ≤ i → i < j → X i ≠ A → X i ≠ B → 0 < h k x.1 x.2 (X i) p

theorem Fine.symm {k j : ℕ} {A B : Pl} {x : ℝ × ℝ} (h : Fine k j A B x) : Fine k j B A x :=
  ⟨h.1.imp fun _ => On.swap, fun p hp i h1 h2 h3 h4 => h.2 p hp.swap i h1 h2 h4 h3⟩

/-- **Step 2, signs.** For all small enough `ε, δ` all corners of all sheets are in order. -/
theorem fine_kind (k : ℕ) : ∀ᶠ x in small, ∀ j, 1 ≤ j → j ≤ k → ∀ A B, Kind k j A B → Fine k j A B x := by
  have E1 : ∀ᶠ x in small, ∀ s ∈ Iic k, ∀ t ∈ Iic k, 1 ≤ s → s + 1 < t →
      CornerOK k t (X s) (X (s + 1)) (fun i => i ≠ s ∧ i ≠ s + 1) x :=
    (eventually_all_finite (finite_Iic k)).2 fun s _ => (eventually_all_finite (finite_Iic k)).2 fun t ht =>
      eventually_imp_distrib_left.2 fun h1 => eventually_imp_distrib_left.2 fun h2 => corner_XX h1 h2 ht
  have E2 : ∀ᶠ x in small, ∀ s ∈ Iic k, ∀ U ∈ {U | U ∈ [Y1, Y2, Z1, Z2, P1, P2]}, 1 ≤ s → s + 1 ≤ k →
      CornerOK k (s + 1) (X s) U (fun i => i < s) x :=
    (eventually_all_finite (finite_Iic k)).2 fun s _ => (eventually_all_finite (List.finite_toSet _)).2 fun U hU =>
      eventually_imp_distrib_left.2 fun h1 => eventually_imp_distrib_left.2 fun h2 => corner_XU h1 h2 hU
  have E3 : ∀ᶠ x in small, ∀ t ∈ Iic k, 2 ≤ t → CornerOK k t (X 1) Z1 (fun i => i ≠ 1) x :=
    (eventually_all_finite (finite_Iic k)).2 fun t ht => eventually_imp_distrib_left.2 fun h1 => corner_XZ h1 ht
  have E4 : ∀ᶠ x in small, ∀ t ∈ Iic k, ∀ U ∈ {U | U ∈ [(Y1, Z2), (Y1, Y2), (Z2, P1), (P1, Z1), (P1, P2)]},
      CornerOK k t U.1 U.2 (fun _ => True) x :=
    (eventually_all_finite (finite_Iic k)).2 fun t ht =>
      (eventually_all_finite (List.finite_toSet _)).2 fun U hU => corner_UU ht hU
  have E5 : ∀ᶠ x in small, 1 ≤ k → ∀ U ∈ {U | U ∈ [(Y2, P2), (Y1, P2), (Z2, Z1)]},
      CornerOK k 1 U.1 U.2 (fun _ => True) x :=
    eventually_imp_distrib_left.2 fun h1 =>
      (eventually_all_finite (List.finite_toSet _)).2 fun U hU => corner_one h1 hU
  filter_upwards [E1, E2, E3, E4, E5] with x E1 E2 E3 E4 E5 j hj hjk A B hK
  cases hK with
  | sheets s h1 h2 =>
    obtain ⟨a, b⟩ := E1 s (show s ≤ k by omega) j hjk h1 h2
    exact ⟨a, fun p hp i h1 h2 h3 h4 => b p hp i h1 h2 ⟨fun e => h3 (e ▸ rfl), fun e => h4 (e ▸ rfl)⟩⟩
  | before u h1 h2 h3 =>
    obtain ⟨a, b⟩ := E1 (j - 1) (show j - 1 ≤ k by omega) u h3 (by omega) (by omega)
    rw [show j - 1 + 1 = j by omega] at a b
    exact ⟨a.imp fun p hp => ⟨hp.2.2, hp.2.1, hp.1⟩, fun p hp i h4 h5 h6 _ => b p
      ⟨hp.2.2, hp.2.1, hp.1⟩ i h4 (by omega) ⟨fun e => h6 (e ▸ rfl), by omega⟩⟩
  | after u h1 h2 =>
    obtain ⟨a, b⟩ := E1 j (show j ≤ k by omega) u h2 (by omega) (by omega)
    exact ⟨a.imp fun p hp => ⟨hp.2.1, hp.2.2, hp.1⟩, fun p hp i h4 h5 _ _ => b p
      ⟨hp.2.2, hp.1, hp.2.1⟩ i h4 (by omega) ⟨by omega, by omega⟩⟩
  | beforeU _ h1 hU =>
    obtain ⟨a, b⟩ := E2 (j - 1) (show j - 1 ≤ k by omega) B hU (by omega) (by omega)
    rw [show j - 1 + 1 = j by omega] at a b
    refine ⟨a, fun p hp i h4 h5 h6 _ => b p hp i h4 h5 ?_⟩
    have : i ≠ j - 1 := fun e => h6 (e ▸ rfl)
    change i < j - 1
    omega
  | afterU _ h1 hU =>
    obtain ⟨a, b⟩ := E2 j (show j ≤ k by omega) B hU hj h1
    exact ⟨a.imp fun p hp => ⟨hp.2.1, hp.1, hp.2.2⟩, fun p hp i h4 h5 _ _ => b p
      ⟨hp.2.1, hp.1, hp.2.2⟩ i h4 (by omega) h5⟩
  | first h1 =>
    obtain ⟨a, b⟩ := E3 j hjk h1
    exact ⟨a, fun p hp i h4 h5 h6 _ => b p hp i h4 h5 fun e => h6 (e ▸ rfl)⟩
  | one u h1 h2 h3 =>
    subst h1
    obtain ⟨a, b⟩ := E3 u h3 h2
    exact ⟨a.imp fun p hp => ⟨hp.2.1, hp.1, hp.2.2⟩, fun p hp i h4 h5 _ _ => by omega⟩
  | oneU _ _ hU h1 =>
    subst h1
    exact ⟨(E5 hjk (A, B) hU).1, fun p hp i h4 h5 _ _ => by omega⟩
  | two _ _ hU =>
    obtain ⟨a, b⟩ := E4 j hjk (A, B) hU
    exact ⟨a, fun p hp i h4 h5 _ _ => b p hp i h4 h5 trivial⟩

/-! ### The faces -/

theorem two_le_length (k : ℕ) (A : Pl) : 2 ≤ (contour k A).length := by
  cases A <;> simp only [contour] <;> (try split_ifs) <;>
    simp [contourOne, contourOdd, contourEven, contourLast]

theorem rotate_eq' {m : ℕ} [NeZero m] (n : Fin m) : finRotate m n = n + 1 := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (NeZero.ne m)
  exact finRotate_apply n

section Face

variable {k : ℕ} {ε δ : ℝ}

theorem face_polygon (A : Pl) (m : Fin (contour k A).length) : (face k ε δ A).polygon m =
    vertex k ε δ A ((contour k A).get m) ((contour k A).get (m + 1)) := rfl

theorem face_edge' (A : Pl) (m : Fin (contour k A).length) : (face k ε δ A).edge m =
    affineSegment ℝ (vertex k ε δ A ((contour k A).get m) ((contour k A).get (m + 1)))
      (vertex k ε δ A ((contour k A).get (m + 1)) ((contour k A).get (m + 1 + 1))) := by
  have : finRotate (contour k A).length m = m + 1 := rotate_eq' m
  change affineSegment ℝ ((face k ε δ A).polygon m)
    ((face k ε δ A).polygon (finRotate (contour k A).length m)) = _
  rw [this]; rfl

/-- An edge of the sheet `j` on the earlier sheet `i` is a common edge. -/
theorem common_of_adj {i j : ℕ} (m : Fin (contour k (X j)).length) (hm : (contour k (X j)).get (m + 1) = X i)
    (h : Adj k i j ((contour k (X j)).get m) ((contour k (X j)).get (m + 1 + 1))) :
    IsCommonEdge (face k ε δ (X i)) (face k ε δ (X j)) ((face k ε δ (X j)).edge m) := by
  refine ⟨?_, m, rfl⟩
  rw [face_edge', hm]
  rcases h with h | h <;> obtain ⟨n, h1, h2, h3⟩ := infix_get (two_le_length k _) h
  · refine ⟨n, ?_⟩
    rw [face_edge', h1, h2, h3, vertex_outer (X i), vertex_inner (X i)]
  · refine ⟨n, ?_⟩
    rw [face_edge', h1, h2, h3, affineSegment_comm, vertex_rot (X i) (X j), vertex_rot (X j) (X i)]

/-- Every contour of a later sheet has a corner on `Y1` and `Z2`. -/
theorem exists_free (hk : k % 2 = 0) {j : ℕ} (hj : 2 ≤ j) (hjk : j ≤ k) :
    ∃ C, [Y1, Z2, C] <:+: cl (contour k (X j)) := by
  rcases hjk.eq_or_lt with rfl | hjk
  · rw [contour_last hj]; exact ⟨P1, [P1, P2, X (j - 1), Y2], _, rfl⟩
  rcases Nat.mod_two_eq_zero_or_one j with h | h
  · obtain ⟨m, rfl⟩ := even_eq hk h hjk
    rw [contour_even h]; exact ⟨X (j + 1), [P1, X (j + 1), P2, X (j - 1), Y2, X (j + 1)], _, rfl⟩
  · obtain ⟨m, rfl⟩ := odd_eq hk h hjk
    rw [contour_odd h (by omega)]; exact ⟨X (j - 1), [P1, X (j - 1), P2, X (j + 1), Y2, X (j - 1)], _, rfl⟩

end Face

/-- **Step 4 for two sheets of the large bundle.** For every even `k` and all small enough `ε, δ > 0` the faces
of any two sheets have no common points except those of their common edges. -/
theorem sheets_embedded {k : ℕ} (hk : k % 2 = 0) : ∀ᶠ x in small, ∀ i j, 1 ≤ i → i < j → j ≤ k →
    ∀ p ∈ (face k x.1 x.2 (X i)).region ∩ (face k x.1 x.2 (X j)).region,
      ∃ s, IsCommonEdge (face k x.1 x.2 (X i)) (face k x.1 x.2 (X j)) s ∧ p ∈ s := by
  filter_upwards [fine_kind k] with x hx i j hi hij hjk p ⟨mi, mj⟩
  -- the corners
  have T : ∀ j, 1 ≤ j → j ≤ k → ∀ m : Fin (contour k (X j)).length,
      Good k j ((contour k (X j)).get m) ((contour k (X j)).get (m + 1)) ((contour k (X j)).get (m + 1 + 1)) :=
    fun j h1 h2 m => tri_of_all (two_le_length k _) (good hk h1 h2) m
  have F : ∀ j, 1 ≤ j → j ≤ k → ∀ m : Fin (contour k (X j)).length,
      Fine k j ((contour k (X j)).get m) ((contour k (X j)).get (m + 1)) x := by
    intro j h1 h2 m
    rcases (T j h1 h2 m).1 with h | h
    · exact hx j h1 h2 _ _ h
    · exact (hx j h1 h2 _ _ h).symm
  have O : ∀ j, 1 ≤ j → j ≤ k → ∀ m : Fin (contour k (X j)).length,
      On k x.1 x.2 (X j) ((contour k (X j)).get m) ((contour k (X j)).get (m + 1)) ((face k x.1 x.2 (X j)).polygon m) :=
    fun j h1 h2 m => Classical.epsilon_spec (F j h1 h2 m).1
  set L := contour k (X j) with hL
  set φ := h k x.1 x.2 (X i) with hφ
  have hj : 1 ≤ j := by omega
  have pos : ∀ m : Fin L.length, L.get m = X i ∨ L.get (m + 1) = X i ∨ 0 < φ ((face k x.1 x.2 (X j)).polygon m) := by
    intro m
    by_cases h1 : L.get m = X i
    · exact Or.inl h1
    by_cases h2 : L.get (m + 1) = X i
    · exact Or.inr (Or.inl h2)
    · exact Or.inr (Or.inr ((F j hj hjk m).2 _ (O j hj hjk m) i hi hij (Ne.symm h1) (Ne.symm h2)))
  have nonneg : ∀ m : Fin L.length, 0 ≤ φ ((face k x.1 x.2 (X j)).polygon m) := by
    intro m
    have o := O j hj hjk m
    rcases pos m with h | h | h
    · have := o.2.1; rw [h] at this; exact this.ge
    · have := o.2.2; rw [h] at this; exact this.ge
    · exact h.le
  have zero : ∀ m : Fin L.length, φ ((face k x.1 x.2 (X j)).polygon m) = 0 → L.get m = X i ∨ L.get (m + 1) = X i := by
    intro m hm
    rcases pos m with h | h | h
    · exact Or.inl h
    · exact Or.inr h
    · exact absurd hm h.ne'
  -- `p` is on the sheet `i`, so it is on the contour of the face `j`
  have p0 : φ p = 0 := region_zero φ (fun m => (O i hi (by omega) m).1) mi
  have hc : p ∈ (face k x.1 x.2 (X j)).contour := by
    obtain ⟨C, hC⟩ := exists_free hk (by omega) hjk
    obtain ⟨m, h1, h2, -⟩ := infix_get (two_le_length k _) hC
    refine mem_contour_of_side φ nonneg (m₀ := m) ?_ mj p0
    rcases pos m with h | h | h
    · rw [h1] at h; cases h
    · rw [h2] at h; cases h
    · exact h
  -- the edge
  have fin : ∀ m : Fin L.length, L.get (m + 1) = X i → p ∈ (face k x.1 x.2 (X j)).edge m →
      ∃ s, IsCommonEdge (face k x.1 x.2 (X i)) (face k x.1 x.2 (X j)) s ∧ p ∈ s :=
    fun m hm hp => ⟨_, common_of_adj m hm ((T j hj hjk m).2.2 i hi hij hm), hp⟩
  obtain ⟨(m : Fin L.length), hm⟩ := mem_contour.1 hc
  have hm' := hm
  rw [face_edge'] at hm'
  rcases edge_zero φ (nonneg m) (nonneg (m + 1)) hm' p0 with ⟨a, b⟩ | ⟨a, b⟩ | ⟨a, b⟩
  · by_cases hB : L.get (m + 1) = X i
    · exact fin m hB hm
    · have h1 := (zero m a).resolve_right hB
      have h2 := (zero (m + 1) b).resolve_left hB
      exact absurd (h1.trans h2.symm) (T j hj hjk m).2.1
  · rcases zero m a with h | h
    · refine fin (m - 1) (by rwa [sub_add_cancel]) ?_
      rw [face_edge', sub_add_cancel, b]
      exact right_mem_affineSegment ℝ _ _
    · exact fin m h hm
  · rcases zero (m + 1) a with h | h
    · exact fin m h hm
    · refine fin (m + 1) h ?_
      rw [face_edge', b]
      exact left_mem_affineSegment ℝ _ _

/-- The corners are what they should be: every corner of every sheet lies on its three planes, and every earlier
sheet that is not one of them is positive there. -/
theorem sheet_corners {k : ℕ} (hk : k % 2 = 0) : ∀ᶠ x in small, ∀ j, 1 ≤ j → j ≤ k →
    ∀ m : Fin (contour k (X j)).length,
      On k x.1 x.2 (X j) ((contour k (X j)).get m) ((contour k (X j)).get (m + 1)) ((face k x.1 x.2 (X j)).polygon m) ∧
      ∀ i, 1 ≤ i → i < j → X i ≠ (contour k (X j)).get m → X i ≠ (contour k (X j)).get (m + 1) →
        0 < h k x.1 x.2 (X i) ((face k x.1 x.2 (X j)).polygon m) := by
  filter_upwards [fine_kind k] with x hx j h1 h2 m
  have F : Fine k j ((contour k (X j)).get m) ((contour k (X j)).get (m + 1)) x := by
    rcases (tri_of_all (two_le_length k _) (good hk h1 h2) m).1 with h | h
    · exact hx j h1 h2 _ _ h
    · exact (hx j h1 h2 _ _ h).symm
  exact ⟨Classical.epsilon_spec F.1, F.2 _ (Classical.epsilon_spec F.1)⟩

/-- Any two sheets have a common edge (for all `ε, δ`: a statement about the lists). -/
theorem sheets_adjacent {k : ℕ} (hk : k % 2 = 0) (ε δ : ℝ) {i j : ℕ} (hi : 1 ≤ i) (hij : i < j) (hjk : j ≤ k) :
    ∃ s, IsCommonEdge (face k ε δ (X i)) (face k ε δ (X j)) s := by
  have mem : X i ∈ contour k (X j) := by
    have hu : X i ∈ up 1 (j - 1) := by simp [up, List.mem_range'_1]; omega
    simp only [contour]
    rw [ite_eq_right (by omega)]
    split_ifs
    · simp [contourLast, show j = k by omega] at hu ⊢; simp [hu]
    · simp [contourEven, hu]
    · simp [contourOdd, hu]
  obtain ⟨m, hm⟩ := List.mem_iff_get.1 mem
  have T := tri_of_all (two_le_length k _) (good hk (by omega) hjk) (m - 1)
  have hm' : (contour k (X j)).get (m - 1 + 1) = X i := by rw [sub_add_cancel]; exact hm
  exact ⟨_, common_of_adj (m - 1) hm' (T.2.2 i hi hij hm')⟩

theorem small_iff {q : ℝ × ℝ → Prop} (hq : ∀ᶠ x in small, q x) :
    ∃ c > 0, ∀ ε δ : ℝ, 0 < ε → ε < c → 0 < δ → δ < c → q (ε, δ) := by
  obtain ⟨c, hc, hs⟩ := ((nhdsGT_basis (0 : ℝ)).prod_self).eventually_iff.1 hq
  exact ⟨c, hc, fun ε δ h1 h2 h3 h4 => hs (show (ε, δ) ∈ Ioo 0 c ×ˢ Ioo 0 c from ⟨⟨h1, h2⟩, h3, h4⟩)⟩

/-- The same with a bound: some `c > 0`, depending on `k`, is small enough. -/
theorem sheets_embedded' (k : ℕ) (hk : Even k) : ∃ c > 0, ∀ ε δ : ℝ, 0 < ε → ε < c → 0 < δ → δ < c →
    ∀ i j, 1 ≤ i → i < j → j ≤ k → ∀ p ∈ (face k ε δ (X i)).region ∩ (face k ε δ (X j)).region,
      ∃ s, IsCommonEdge (face k ε δ (X i)) (face k ε δ (X j)) s ∧ p ∈ s :=
  small_iff (sheets_embedded (Nat.even_iff.1 hk))

end PairwiseAdjacentFaces.EvenRule
