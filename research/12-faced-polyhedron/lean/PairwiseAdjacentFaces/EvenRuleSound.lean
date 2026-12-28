import PairwiseAdjacentFaces.EvenRuleConditions
import PairwiseAdjacentFaces.EvenRuleSignTable

/-!
# The even rule: the finite conditions suffice

If `Comb k` holds and the sign table is right for `ε, δ`, then the `k + 6` faces form a closed polyhedron with
pairwise adjacent faces.
-/

open Set

namespace PairwiseAdjacentFaces.EvenRule

open Pl

/-! ### Signs -/

theorem sgCore_ne (n c s t u : ℕ) (D : Pl) : sgCore n c s t u D ≠ 0 := by
  cases D <;> simp only [sgCore] <;> split_ifs <;>
    (try simp only [sgTwo, sgOne, sgZero, sgTwoU, sgOneU]) <;> (try split_ifs) <;> norm_num

theorem sg_eq_zero {A B C D : Pl} : sg A B C D = 0 ↔ D = A ∨ D = B ∨ D = C := by
  constructor
  · intro h
    by_contra hc
    simp only [sg, hc, ite_false] at h
    exact sgCore_ne _ _ _ _ _ _ h
  · exact sg_self A B C D

theorem Agree.eq_zero {y : ℝ} {s : ℤ} (h : Agree y s) : y = 0 ↔ s = 0 := by
  obtain ⟨r, hr, rfl⟩ := h
  simp [hr.ne']

/-- multiplying by an integer keeps the sign -/
theorem Agree.nonpos {y : ℝ} {s : ℤ} (h : Agree y s) {f : ℤ} (hf : f * s ≤ 0) : (f : ℝ) * y ≤ 0 := by
  obtain ⟨r, hr, rfl⟩ := h
  have : ((f * s : ℤ) : ℝ) ≤ 0 := by exact_mod_cast hf
  push_cast at this
  nlinarith
theorem Agree.nonneg {y : ℝ} {s : ℤ} (h : Agree y s) {f : ℤ} (hf : 0 ≤ f * s) : 0 ≤ (f : ℝ) * y := by
  have := h.nonpos (f := -f) (by linarith)
  push_cast at this; linarith
theorem Agree.pos {y : ℝ} {s : ℤ} (h : Agree y s) {f : ℤ} (hf : 0 < f * s) : 0 < (f : ℝ) * y := by
  obtain ⟨r, hr, rfl⟩ := h
  have : (0 : ℝ) < ((f * s : ℤ) : ℝ) := by exact_mod_cast hf
  push_cast at this
  have := mul_pos hr this
  linarith
theorem Agree.neg {y : ℝ} {s : ℤ} (h : Agree y s) {f : ℤ} (hf : f * s < 0) : (f : ℝ) * y < 0 := by
  have := h.pos (f := -f) (by linarith)
  push_cast at this; linarith

/-! ### Cyclic contours -/

variable {k : ℕ}

theorem Comb.pos (C : Comb k) {F : Pl} (hF : InPl k F) : NeZero (len k F) :=
  ⟨by have := C.two F hF; omega⟩

open Fin.CommRing in
theorem fin_two {n : ℕ} [NeZero n] (m : Fin n) : m + 2 = m + 1 + 1 := by ring

section Cyclic

variable {F : Pl} [NeZero (len k F)]

/-- entry `m` of the cyclic contour -/
def e (k : ℕ) (F : Pl) (m : Fin (len k F)) : Pl := en k F m.val

theorem e_add_one (h : 3 ≤ len k F) (m : Fin (len k F)) : en k F (m.val + 1) = e k F (m + 1) := by
  have h1 : (m + 1).val = (m.val + 1) % len k F := by
    rw [Fin.val_add, Fin.val_one', Nat.add_mod_mod]
  unfold e
  rw [h1]
  rcases Nat.lt_or_ge (m.val + 1) (len k F) with h2 | h2
  · rw [Nat.mod_eq_of_lt h2]
  · have h3 : m.val + 1 = 0 + len k F := by have := m.2; omega
    rw [h3, en_wrap (by omega), Nat.zero_add, Nat.mod_self]

theorem e_add_two (h : 3 ≤ len k F) (m : Fin (len k F)) : en k F (m.val + 2) = e k F (m + 1 + 1) := by
  rw [← e_add_one h]
  have h1 : (m + 1).val = (m.val + 1) % len k F := by
    rw [Fin.val_add, Fin.val_one', Nat.add_mod_mod]
  rw [h1]
  rcases Nat.lt_or_ge (m.val + 1) (len k F) with h2 | h2
  · rw [Nat.mod_eq_of_lt h2]
  · have h3 : m.val + 1 = len k F := by have := m.2; omega
    rw [h3, Nat.mod_self, show m.val + 2 = 1 + len k F by omega, en_wrap (by omega)]

end Cyclic

/-! ### The faces -/

/-- The faces. -/
noncomputable def fc (k : ℕ) (x : ℝ × ℝ) (F : Pl) (h : NeZero (len k F)) : Face where
  size := len k F
  polygon := ⟨fun m => vertex k x.1 x.2 F (e k F m) (e k F (m + 1))⟩

/-- Corner `m` of the face `F`. -/
noncomputable def cr (k : ℕ) (x : ℝ × ℝ) (F : Pl) [NeZero (len k F)] (m : Fin (len k F)) : Space :=
  vertex k x.1 x.2 F (e k F m) (e k F (m + 1))

/-- The conditions and the sign table for one pair `ε, δ`. -/
structure Good' (k : ℕ) (x : ℝ × ℝ) : Prop where
  comb : Comb k
  table : ∀ A, InPl k A → ∀ B, InPl k B → ∀ C, InPl k C → isPt k A B C = true → PtOK k A B C x

section Main

variable {x : ℝ × ℝ} (G : Good' k x)
include G

theorem vertex_on {A B C : Pl} (hA : InPl k A) (hB : InPl k B) (hC : InPl k C) (h : isPt k A B C = true) :
    On k x.1 x.2 A B C (vertex k x.1 x.2 A B C) := by
  obtain ⟨⟨p, hp, _⟩, _⟩ := G.table A hA B hB C hC h
  exact Classical.epsilon_spec ⟨p, hp⟩

theorem vertex_unique {A B C : Pl} (hA : InPl k A) (hB : InPl k B) (hC : InPl k C) (h : isPt k A B C = true) {q : Space}
    (hq : On k x.1 x.2 A B C q) : q = vertex k x.1 x.2 A B C := by
  obtain ⟨⟨p, _, u⟩, _⟩ := G.table A hA B hB C hC h
  rw [u q hq, u _ (vertex_on G hA hB hC h)]

theorem vertex_sign {A B C D : Pl} (hA : InPl k A) (hB : InPl k B) (hC : InPl k C) (h : isPt k A B C = true) (hD : InPl k D) :
    Agree (EvenRule.h k x.1 x.2 D (vertex k x.1 x.2 A B C)) (sg A B C D) :=
  (G.table A hA B hB C hC h).2 _ (vertex_on G hA hB hC h) D hD

variable {F : Pl} (hF : InPl k F)
include hF

/-- What is known about corner `m`. -/
theorem corner_pt (inst : NeZero (len k F)) (m : Fin (len k F)) :
    InPl k (e k F m) ∧ isPt k F (e k F m) (e k F (m + 1)) = true := by
  have h2 := G.comb.two F hF
  have := G.comb.pt F hF m m.2
  rw [e_add_one h2] at this
  exact ⟨G.comb.pl F hF m m.2, this⟩

theorem corner_on (inst : NeZero (len k F)) (m : Fin (len k F)) :
    On k x.1 x.2 F (e k F m) (e k F (m + 1)) (cr k x F m) :=
  vertex_on G hF (corner_pt G hF inst m).1 (corner_pt G hF inst (m + 1)).1 (corner_pt G hF inst m).2

theorem corner_sign (inst : NeZero (len k F)) (m : Fin (len k F)) {D : Pl} (hD : InPl k D) :
    Agree (EvenRule.h k x.1 x.2 D (cr k x F m)) (sg F (e k F m) (e k F (m + 1)) D) :=
  vertex_sign G hF (corner_pt G hF inst m).1 (corner_pt G hF inst (m + 1)).1 (corner_pt G hF inst m).2 hD

theorem corner_zero (inst : NeZero (len k F)) (m : Fin (len k F)) {D : Pl} (hD : InPl k D) :
    EvenRule.h k x.1 x.2 D (cr k x F m) = 0 ↔ D = F ∨ D = e k F m ∨ D = e k F (m + 1) := by
  rw [(corner_sign G hF inst m hD).eq_zero, sg_eq_zero]

theorem cyc_ne (inst : NeZero (len k F)) (m : Fin (len k F)) :
    e k F m ≠ F ∧ e k F m ≠ e k F (m + 1) ∧ e k F m ≠ e k F (m + 1 + 1) := by
  have h2 := G.comb.two F hF
  have := G.comb.ne F hF m m.2
  rwa [e_add_one h2, e_add_two h2] at this

omit G hF in
theorem fc_edge (inst : NeZero (len k F)) (m : Fin (len k F)) : (fc k x F inst).edge m =
    affineSegment ℝ (cr k x F m) (cr k x F (m + 1)) := by
  have : finRotate (len k F) m = m + 1 := rotate_eq' m
  change affineSegment ℝ (cr k x F m) (cr k x F (finRotate (len k F) m)) = _
  rw [this]

/-! ### Planar faces with proper corners -/

theorem fc_proper (inst : NeZero (len k F)) : (fc k x F inst).ProperCorners := by
  intro (m : Fin (len k F))
  change AffineIndependent ℝ ![cr k x F m, cr k x F (m + 1), cr k x F ((m : Fin (len k F)) + (2 : Fin (len k F)))]
  rw [fin_two]
  set P := cr k x F
  have hB := (corner_pt G hF inst (m + 1)).1
  have b0 : EvenRule.h k x.1 x.2 (e k F (m + 1)) (P m) = 0 := (corner_zero G hF inst m hB).2 (Or.inr (Or.inr rfl))
  have b1 : EvenRule.h k x.1 x.2 (e k F (m + 1)) (P (m + 1)) = 0 := (corner_zero G hF inst (m + 1) hB).2 (Or.inr (Or.inl rfl))
  have b2 : EvenRule.h k x.1 x.2 (e k F (m + 1)) (P (m + 1 + 1)) ≠ 0 := by
    intro hc
    obtain ⟨n1, n2, n3⟩ := cyc_ne G hF inst (m + 1)
    rcases (corner_zero G hF inst (m + 1 + 1) hB).1 hc with h | h | h
    · exact n1 h
    · exact n2 h
    · exact n3 h
  have hne : P m ≠ P (m + 1) := by
    intro hc
    have hA := (corner_pt G hF inst m).1
    have a0 : EvenRule.h k x.1 x.2 (e k F m) (P m) = 0 := (corner_zero G hF inst m hA).2 (Or.inr (Or.inl rfl))
    rw [hc] at a0
    obtain ⟨n1, n2, n3⟩ := cyc_ne G hF inst m
    rcases (corner_zero G hF inst (m + 1) hA).1 a0 with h | h | h
    · exact n1 h
    · exact n2 h
    · exact n3 h
  exact affineIndependent_of_side _ hne b0 b1 b2

/-- Every point of the plane of the face lies in the span of three neighbouring corners. -/
theorem plane_span (inst : NeZero (len k F)) (m : Fin (len k F)) {p : Space} (hp : EvenRule.h k x.1 x.2 F p = 0) :
    p ∈ affineSpan ℝ {cr k x F m, cr k x F (m + 1), cr k x F (m + 1 + 1)} := by
  set P := cr k x F
  set φ := EvenRule.h k x.1 x.2 (e k F m) with hφ
  set ψ := EvenRule.h k x.1 x.2 (e k F (m + 1)) with hψ
  set χ := EvenRule.h k x.1 x.2 F with hχ
  have hA := (corner_pt G hF inst m).1
  have hB := (corner_pt G hF inst (m + 1)).1
  obtain ⟨n1, n2, n3⟩ := cyc_ne G hF inst m
  obtain ⟨n4, n5, n6⟩ := cyc_ne G hF inst (m + 1)
  have x0 : ∀ m, χ (P m) = 0 := fun m => (corner_on G hF inst m).1
  have a0 : φ (P m) = 0 := (corner_on G hF inst m).2.1
  have b0 : ψ (P m) = 0 := (corner_on G hF inst m).2.2
  have b1 : ψ (P (m + 1)) = 0 := (corner_on G hF inst (m + 1)).2.1
  have a1 : φ (P (m + 1)) ≠ 0 := by
    intro hc
    rcases (corner_zero G hF inst (m + 1) hA).1 hc with h | h | h
    exacts [n1 h, n2 h, n3 h]
  have b2 : ψ (P (m + 1 + 1)) ≠ 0 := by
    intro hc
    rcases (corner_zero G hF inst (m + 1 + 1) hB).1 hc with h | h | h
    exacts [n4 h, n5 h, n6 h]
  set β := ψ p / ψ (P (m + 1 + 1)) with hβ
  set α := (φ p - β * φ (P (m + 1 + 1))) / φ (P (m + 1)) with hα
  set q := α • (P (m + 1) - P m) + (β • (P (m + 1 + 1) - P m) + P m) with hq
  have key : (1 : ℝ) • (p - q) + P m = P m := by
    refine (vertex_unique G hF hA hB (corner_pt G hF inst m).2 ?_).trans
      (vertex_unique G hF hA hB (corner_pt G hF inst m).2 (corner_on G hF inst m)).symm
    refine ⟨?_, ?_, ?_⟩
    · rw [aff_val, hq, aff_val, aff_val, ← hχ, x0, x0, x0, hp]; ring
    · rw [aff_val, hq, aff_val, aff_val, ← hφ, a0, hα]; field_simp; ring
    · rw [aff_val, hq, aff_val, aff_val, ← hψ, b0, b1, hβ]; field_simp; ring
  have : p = q := by
    rw [one_smul] at key
    have := add_eq_right.1 key
    exact sub_eq_zero.1 this
  rw [this, hq]
  have m0 : P m ∈ affineSpan ℝ {P m, P (m + 1), P (m + 1 + 1)} := subset_affineSpan ℝ _ (by simp)
  have m1 : P (m + 1) ∈ affineSpan ℝ {P m, P (m + 1), P (m + 1 + 1)} := subset_affineSpan ℝ _ (by simp)
  have m2 : P (m + 1 + 1) ∈ affineSpan ℝ {P m, P (m + 1), P (m + 1 + 1)} := subset_affineSpan ℝ _ (by simp)
  exact AffineSubspace.smul_vsub_vadd_mem _ α m1 m0 (AffineSubspace.smul_vsub_vadd_mem _ β m2 m0 m0)

theorem fc_plane (inst : NeZero (len k F)) {p : Space} : p ∈ (fc k x F inst).plane ↔ EvenRule.h k x.1 x.2 F p = 0 := by
  constructor
  · exact span_zero _ (by rintro _ ⟨m, rfl⟩; exact (corner_on G hF inst m).1)
  · intro hp
    refine affineSpan_mono ℝ ?_ (plane_span G hF inst 0 hp)
    rintro q (rfl | rfl | rfl) <;> exact ⟨_, rfl⟩

theorem fc_planar (inst : NeZero (len k F)) : (fc k x F inst).Planar := by
  have h1 : Coplanar ℝ {cr k x F (0 : Fin (len k F)), cr k x F (0 + 1), cr k x F (0 + 1 + 1)} :=
    coplanar_triple ℝ _ _ _
  have h2 : Coplanar ℝ (affineSpan ℝ {cr k x F (0 : Fin (len k F)), cr k x F (0 + 1),
      cr k x F (0 + 1 + 1)} : Set Space) := by
    unfold Coplanar at h1 ⊢
    rwa [← direction_affineSpan, AffineSubspace.affineSpan_coe, direction_affineSpan]
  refine h2.subset ?_
  rintro _ ⟨m, rfl⟩
  exact plane_span G hF inst 0 (corner_on G hF inst m).1

/-! ### The contour does not cross itself -/

omit G hF in
theorem sep_disjoint {A B C D : Space} (φ : Space →ᵃ[ℝ] ℝ) {a b c d : ℤ} (h1 : Agree (φ A) a) (h2 : Agree (φ B) b)
    (h3 : Agree (φ C) c) (h4 : Agree (φ D) d) (hs : Sep a b c d) :
    Disjoint (affineSegment ℝ A B) (affineSegment ℝ C D) := by
  rw [Set.disjoint_left]
  intro p hp hq
  obtain ⟨s, s0, s1, -, e1⟩ := affineSegment_val φ hp
  obtain ⟨t, t0, t1, -, e2⟩ := affineSegment_val φ hq
  -- the values with a factor `f = ± 1`
  have weak : ∀ (f : ℤ) {u v : ℝ} {a b : ℤ}, Agree u a → Agree v b → 0 ≤ f * a → 0 ≤ f * b → ∀ s : ℝ, 0 ≤ s → s ≤ 1 →
      0 ≤ (f : ℝ) * ((1 - s) * u + s * v) := by
    intro f u v a b hu hv ha hb s s0 s1
    have := mul_nonneg (sub_nonneg.2 s1) (hu.nonneg ha)
    have := mul_nonneg s0 (hv.nonneg hb)
    linarith
  have strict : ∀ (f : ℤ) {u v : ℝ} {a b : ℤ}, Agree u a → Agree v b → 0 < f * a → 0 < f * b → ∀ s : ℝ, 0 ≤ s → s ≤ 1 →
      0 < (f : ℝ) * ((1 - s) * u + s * v) := by
    intro f u v a b hu hv ha hb s s0 s1
    have h1 := hu.pos ha
    have h2 := hv.pos hb
    rcases s0.eq_or_lt with rfl | s0
    · linarith
    · have := mul_nonneg (sub_nonneg.2 s1) h1.le
      have := mul_pos s0 h2
      linarith
  rcases hs with ⟨a1, a2, a3, a4⟩ | ⟨a1, a2, a3, a4⟩ | ⟨a1, a2, a3, a4⟩ | ⟨a1, a2, a3, a4⟩
  · have u := weak 1 h1 h2 (by omega) (by omega) s s0 s1
    have v := strict (-1) h3 h4 (by omega) (by omega) t t0 t1
    rw [← e1] at u; rw [← e2] at v; push_cast at u v; linarith
  · have u := weak (-1) h1 h2 (by omega) (by omega) s s0 s1
    have v := strict 1 h3 h4 (by omega) (by omega) t t0 t1
    rw [← e1] at u; rw [← e2] at v; push_cast at u v; linarith
  · have u := strict 1 h1 h2 (by omega) (by omega) s s0 s1
    have v := weak (-1) h3 h4 (by omega) (by omega) t t0 t1
    rw [← e1] at u; rw [← e2] at v; push_cast at u v; linarith
  · have u := strict (-1) h1 h2 (by omega) (by omega) s s0 s1
    have v := weak 1 h3 h4 (by omega) (by omega) t t0 t1
    rw [← e1] at u; rw [← e2] at v; push_cast at u v; linarith

/-- The same two planes at two places of the contour: the same place. -/
theorem cyc_inj (inst : NeZero (len k F)) (m l : Fin (len k F)) (h : Same (e k F m) (e k F (m + 1)) (e k F l) (e k F (l + 1))) :
    m = l := by
  have h2 := G.comb.two F hF
  apply Fin.ext
  refine G.comb.inj F hF m m.2 l l.2 ?_
  rwa [e_add_one h2, e_add_one h2]

theorem fc_simple (inst : NeZero (len k F)) : (fc k x F inst).Simple := by
  intro (m : Fin (len k F)) (l : Fin (len k F)) n1 n2 n3
  have h2 := G.comb.two F hF
  rw [fc_edge, fc_edge]
  obtain ⟨D, hD, hs⟩ := G.comb.sep F hF m m.2 l l.2
    (by rw [e_add_one h2, e_add_one h2]; exact fun h => n1 (cyc_inj G hF inst m l h).symm)
    (by rw [e_add_one h2, e_add_one h2, e_add_two h2]; exact fun h => n3 (cyc_inj G hF inst m (l + 1) h))
    (by rw [e_add_one h2, e_add_one h2, e_add_two h2]; exact fun h => n2 (cyc_inj G hF inst (m + 1) l h).symm)
    (by rw [e_add_one h2, e_add_one h2, e_add_two h2, e_add_two h2]
        exact fun h => n1 (add_right_cancel (cyc_inj G hF inst (m + 1) (l + 1) h)).symm)
  have hD := mem_pl.1 hD
  simp only [cs] at hs
  rw [show (m : ℕ) + 1 + 1 = m + 2 by omega, show (l : ℕ) + 1 + 1 = l + 2 by omega,
    e_add_one h2, e_add_one h2, e_add_two h2, e_add_two h2] at hs
  exact sep_disjoint _ (corner_sign G hF inst m hD) (corner_sign G hF inst (m + 1) hD) (corner_sign G hF inst l hD)
    (corner_sign G hF inst (l + 1) hD) hs

/-! ### Common edges -/

/-- The other face at an edge: the same segment with the same ends. -/
theorem partner (inst : NeZero (len k F)) (m : Fin (len k F)) (inst' : NeZero (len k (e k F (m + 1)))) :
    ∃ n : Fin (len k (e k F (m + 1))), (fc k x (e k F (m + 1)) inst').edge n = (fc k x F inst).edge m ∧
      ((cr k x (e k F (m + 1)) n = cr k x F m ∧ cr k x (e k F (m + 1)) (n + 1) = cr k x F (m + 1)) ∨
        (cr k x (e k F (m + 1)) n = cr k x F (m + 1) ∧ cr k x (e k F (m + 1)) (n + 1) = cr k x F m)) := by
  have h2 := G.comb.two F hF
  have hB := (corner_pt G hF inst (m + 1)).1
  have h2' := G.comb.two _ hB
  obtain ⟨n, hn, h⟩ := G.comb.edge F hF m m.2
  rw [e_add_one h2, e_add_two h2] at h
  rw [e_add_one h2] at hn
  have h1 : en k (e k F (m + 1)) (n + 1) = e k (e k F (m + 1)) (⟨n, hn⟩ + 1) := e_add_one h2' ⟨n, hn⟩
  have h3 : en k (e k F (m + 1)) (n + 2) = e k (e k F (m + 1)) (⟨n, hn⟩ + 1 + 1) := e_add_two h2' ⟨n, hn⟩
  rw [h1, h3] at h
  obtain ⟨a1, ⟨a2, a3⟩ | ⟨a2, a3⟩⟩ := h
  · have a2 : e k (e k F (m + 1)) ⟨n, hn⟩ = e k F m := a2
    have p1 : cr k x (e k F (m + 1)) ⟨n, hn⟩ = cr k x F m := by
      change vertex k x.1 x.2 _ _ _ = vertex k x.1 x.2 _ _ _
      rw [a1, a2, vertex_outer]
    have p2 : cr k x (e k F (m + 1)) (⟨n, hn⟩ + 1) = cr k x F (m + 1) := by
      change vertex k x.1 x.2 _ _ _ = vertex k x.1 x.2 _ _ _
      rw [a1, a3, vertex_inner]
    exact ⟨⟨n, hn⟩, by rw [fc_edge, fc_edge, p1, p2], Or.inl ⟨p1, p2⟩⟩
  · have a2 : e k (e k F (m + 1)) ⟨n, hn⟩ = e k F (m + 1 + 1) := a2
    have p1 : cr k x (e k F (m + 1)) ⟨n, hn⟩ = cr k x F (m + 1) := by
      change vertex k x.1 x.2 _ _ _ = vertex k x.1 x.2 _ _ _
      rw [a1, a2, vertex_rot F]
    have p2 : cr k x (e k F (m + 1)) (⟨n, hn⟩ + 1) = cr k x F m := by
      change vertex k x.1 x.2 _ _ _ = vertex k x.1 x.2 _ _ _
      rw [a1, a3, vertex_rot _ F, vertex_swap F]
      exact vertex_swap _ _ _
    exact ⟨⟨n, hn⟩, by rw [fc_edge, fc_edge, p1, p2, affineSegment_comm], Or.inr ⟨p1, p2⟩⟩

/-- An edge on the plane `B` is a common edge with the face `B`. -/
theorem common (inst : NeZero (len k F)) (m : Fin (len k F)) {B : Pl} (hB : e k F (m + 1) = B) (inst' : NeZero (len k B)) :
    IsCommonEdge (fc k x F inst) (fc k x B inst') ((fc k x F inst).edge m) := by
  subst hB
  obtain ⟨n, hn, _⟩ := partner G hF inst m inst'
  exact ⟨⟨m, rfl⟩, n, hn⟩

/-! ### One face on one side of a plane -/

theorem side_sound (inst : NeZero (len k F)) {B : Pl} (hB : InPl k B) (inst' : NeZero (len k B)) (hs : Side k F B)
    {p : Space} (pF : p ∈ (fc k x F inst).region) (pB : p ∈ (fc k x B inst').region) :
    ∃ s, IsCommonEdge (fc k x F inst) (fc k x B inst') s ∧ p ∈ s := by
  have h2 := G.comb.two F hF
  have p0 : EvenRule.h k x.1 x.2 B p = 0 := region_zero _ (fun m => (corner_on G hB inst' m).1) pB
  obtain ⟨h1, m₀, hm₀, h3⟩ := hs
  have sgn : ∀ m : Fin (len k F), cs k F m B = sg F (e k F m) (e k F (m + 1)) B := by
    intro m; simp only [cs]; rw [e_add_one h2]; rfl
  have nonneg : ∀ m : Fin (len k F), 0 ≤ EvenRule.h k x.1 x.2 B (cr k x F m) := by
    intro m
    have := (corner_sign G hF inst m hB).nonneg (f := 1) (by rw [one_mul, ← sgn]; exact h1 m m.2)
    simpa using this
  have pos : 0 < EvenRule.h k x.1 x.2 B (cr k x F (⟨m₀, hm₀⟩ : Fin (len k F))) := by
    have := (corner_sign G hF inst ⟨m₀, hm₀⟩ hB).pos (f := 1) (by rw [one_mul, ← sgn]; exact h3)
    simpa using this
  have hc := mem_contour_of_side (F := fc k x F inst) _ nonneg pos pF p0
  have hne : B ≠ F := by
    rintro rfl
    rw [(corner_on G hF inst ⟨m₀, hm₀⟩).1] at pos
    exact lt_irrefl _ pos
  have zero : ∀ m : Fin (len k F), EvenRule.h k x.1 x.2 B (cr k x F m) = 0 → e k F m = B ∨ e k F (m + 1) = B := by
    intro m hm
    rcases (corner_zero G hF inst m hB).1 hm with h | h | h
    · exact absurd h hne
    · exact Or.inl h.symm
    · exact Or.inr h.symm
  have fin : ∀ m : Fin (len k F), e k F (m + 1) = B → p ∈ (fc k x F inst).edge m →
      ∃ s, IsCommonEdge (fc k x F inst) (fc k x B inst') s ∧ p ∈ s :=
    fun m hm hp => ⟨_, common G hF inst m hm inst', hp⟩
  obtain ⟨(m : Fin (len k F)), hm⟩ := mem_contour.1 hc
  have hm' := hm
  rw [fc_edge] at hm'
  rcases edge_zero _ (nonneg m) (nonneg (m + 1)) hm' p0 with ⟨a, b⟩ | ⟨a, b⟩ | ⟨a, b⟩
  · by_cases hh : e k F (m + 1) = B
    · exact fin m hh hm
    · have h1 := (zero m a).resolve_right hh
      have h2 := (zero (m + 1) b).resolve_left hh
      exact absurd (h1.trans h2.symm) (cyc_ne G hF inst m).2.2
  · rcases zero m a with h | h
    · refine fin (m - 1) (by rwa [sub_add_cancel]) ?_
      rw [fc_edge, sub_add_cancel, b]
      exact right_mem_affineSegment ℝ _ _
    · exact fin m h hm
  · rcases zero (m + 1) a with h | h
    · exact fin m h hm
    · refine fin (m + 1) h ?_
      rw [fc_edge, b]
      exact left_mem_affineSegment ℝ _ _

/-! ### Certificates -/

/-- **A certificate is a ray that misses the contour.** -/
theorem cert_sound (inst : NeZero (len k F)) {f : Pl → ℤ} {q1 q2 : Pl} (hC : Cert k F f q1 q2) {p : Space}
    (hp : ∀ D, InPl k D → f D ≠ 0 → 0 < (f D : ℝ) * EvenRule.h k x.1 x.2 D p) : p ∉ (fc k x F inst).region := by
  intro hr
  have h2 := G.comb.two F hF
  obtain ⟨i1, i2, i3, hC⟩ := hC
  have p0 := (fc_plane G hF inst).1 (region_subset_plane _ hr)
  set q := vertex k x.1 x.2 F q1 q2 with hq
  have q0 := (vertex_on G hF i1 i2 i3).1
  have qs : ∀ {D : Pl}, InPl k D → Agree (EvenRule.h k x.1 x.2 D q) (sg F q1 q2 D) := fun hD => vertex_sign G hF i1 i2 i3 hD
  have val : ∀ (D : Pl) (t : ℝ), EvenRule.h k x.1 x.2 D (p + t • (p - q)) =
      (1 + t) * EvenRule.h k x.1 x.2 D p - t * EvenRule.h k x.1 x.2 D q := by
    intro D t
    rw [add_comm, aff_val]; ring
  -- the ray misses the contour
  have miss : ∀ t : ℝ, 0 ≤ t → p + t • (p - q) ∉ (fc k x F inst).contour := by
    intro t ht hm
    obtain ⟨(m : Fin (len k F)), hm⟩ := mem_contour.1 hm
    rw [fc_edge] at hm
    obtain ⟨D, hD, f0, f1, f2, f3⟩ := hC m m.2
    have hD := mem_pl.1 hD
    simp only [cs] at f2 f3
    rw [show (m : ℕ) + 1 + 1 = m + 2 by omega, e_add_one h2, e_add_two h2] at f3
    rw [e_add_one h2] at f2
    obtain ⟨s, s0, s1, -, e1⟩ := affineSegment_val (EvenRule.h k x.1 x.2 D) hm
    have u1 := (corner_sign G hF inst m hD).nonpos f2
    have u2 := (corner_sign G hF inst (m + 1) hD).nonpos f3
    have u3 := (qs hD).nonpos f1
    have u4 := hp D hD f0
    have v1 := mul_nonneg (sub_nonneg.2 s1) (neg_nonneg.2 u1)
    have v2 := mul_nonneg s0 (neg_nonneg.2 u2)
    have v3 := mul_nonneg ht (neg_nonneg.2 u3)
    have v4 := mul_nonneg ht u4.le
    rw [val] at e1
    have : (f D : ℝ) * ((1 + t) * EvenRule.h k x.1 x.2 D p - t * EvenRule.h k x.1 x.2 D q) =
      (f D : ℝ) * ((1 - s) * EvenRule.h k x.1 x.2 D (cr k x F m) +
        s * EvenRule.h k x.1 x.2 D (cr k x F (m + 1))) := by rw [e1]
    linarith
  have hd : p - q ≠ 0 := by
    intro h0
    obtain ⟨D, hD, f0, f1, -⟩ := hC 0 (by omega)
    have hD := mem_pl.1 hD
    have u3 := (qs hD).nonpos f1
    have u4 := hp D hD f0
    rw [sub_eq_zero.1 h0] at u4
    linarith
  have hi : p ∈ (fc k x F inst).inside := hr.resolve_left (by simpa using miss 0 le_rfl)
  refine ray_not_bounded' (p := p) hd (hi.2.subset ?_)
  refine IsPreconnected.subset_connectedComponentIn ?_ ⟨0, self_mem_Ici, by simp⟩ ?_
  · exact (isPreconnected_Ici).image _ (by fun_prop)
  · rintro _ ⟨t, ht, rfl⟩
    exact ⟨(fc_plane G hF inst).2 (by rw [val, p0, q0]; ring), miss t ht⟩

/-! ### The common line of two faces -/

section Line

variable {B : Pl} (hB : InPl k B)
include hB

/-- A point of the line is found by its value for a third plane `c`. -/
theorem line_eq {c : Pl} (hc : InPl k c) (h : isPt k F B c = true) {p w : Space} (p1 : EvenRule.h k x.1 x.2 F p = 0)
    (p2 : EvenRule.h k x.1 x.2 B p = 0) (w1 : EvenRule.h k x.1 x.2 F w = 0) (w2 : EvenRule.h k x.1 x.2 B w = 0)
    (w3 : EvenRule.h k x.1 x.2 c w ≠ 0) :
    p = (EvenRule.h k x.1 x.2 c p / EvenRule.h k x.1 x.2 c w) • (w - vertex k x.1 x.2 F B c) + vertex k x.1 x.2 F B c := by
  obtain ⟨v1, v2, v3⟩ := vertex_on G hF hB hc h
  set V := vertex k x.1 x.2 F B c
  set s := EvenRule.h k x.1 x.2 c p / EvenRule.h k x.1 x.2 c w with hs
  have key : (1 : ℝ) • (p - (s • (w - V) + V)) + V = V := by
    refine vertex_unique G hF hB hc h ⟨?_, ?_, ?_⟩
    · rw [aff_val, aff_val, p1, w1, v1]; ring
    · rw [aff_val, aff_val, p2, w2, v2]; ring
    · rw [aff_val, aff_val, v3, hs]; field_simp; ring
  rw [one_smul] at key
  exact sub_eq_zero.1 (add_eq_right.1 key)

variable (inst : NeZero (len k F)) (inst' : NeZero (len k B)) {p : Space} (pF : p ∈ (fc k x F inst).region) (pB : p ∈ (fc k x B inst').region)
include pF pB

theorem out_sound {f : Pl → ℤ} (hO : Out k F B f) (hp : ∀ D, InPl k D → f D ≠ 0 → 0 < (f D : ℝ) * EvenRule.h k x.1 x.2 D p) : False := by
  obtain ⟨A, q1, q2, rfl | rfl, hC⟩ := hO
  · exact cert_sound G hF inst hC hp pF
  · exact cert_sound G hB inst' hC hp pB

theorem on_line : EvenRule.h k x.1 x.2 F p = 0 ∧ EvenRule.h k x.1 x.2 B p = 0 :=
  ⟨(fc_plane G hF inst).1 (region_subset_plane _ pF), (fc_plane G hB inst').1 (region_subset_plane _ pB)⟩

/-- The point is not beyond `b`. -/
theorem beyond_sound {a b : Pl} (hb : InPl k b) (hb' : isPt k F B b = true) (hO : Beyond k F B a b)
    (hp : (sg F B a b : ℝ) * EvenRule.h k x.1 x.2 b p < 0) : False := by
  obtain ⟨w, hw, hw', h1, hO⟩ := hO
  obtain ⟨p1, p2⟩ := on_line G hF hB inst inst' pF pB
  obtain ⟨w1, w2, -⟩ := vertex_on G hF hB hw hw'
  have sw := fun {D} (hD : InPl k D) => vertex_sign G hF hB hw hw' hD
  have sb := fun {D} (hD : InPl k D) => vertex_sign G hF hB hb hb' hD
  set W := vertex k x.1 x.2 F B w
  set V := vertex k x.1 x.2 F B b
  have hW : 0 < (sg F B a b : ℝ) * EvenRule.h k x.1 x.2 b W := (sw hb).pos (by linarith [mul_comm (sg F B w b) (sg F B a b)])
  have w3 : EvenRule.h k x.1 x.2 b W ≠ 0 := by intro h0; rw [h0] at hW; simp at hW
  have e1 := line_eq G hF hB hb hb' p1 p2 w1 w2 w3
  set s := EvenRule.h k x.1 x.2 b p / EvenRule.h k x.1 x.2 b W with hs
  have s0 : s < 0 := by
    have : s = ((sg F B a b : ℝ) * EvenRule.h k x.1 x.2 b p) / ((sg F B a b : ℝ) * EvenRule.h k x.1 x.2 b W) := by
      have : (sg F B a b : ℝ) ≠ 0 := by intro h0; rw [h0] at hW; simp at hW
      rw [hs]; field_simp
    rw [this]; exact div_neg_of_neg_of_pos hp hW
  refine out_sound G hF hB inst inst' pF pB hO fun D hD hf => ?_
  have v : EvenRule.h k x.1 x.2 D p = (1 - s) * EvenRule.h k x.1 x.2 D V + s * EvenRule.h k x.1 x.2 D W := by
    rw [e1, aff_val]; ring
  rw [v]
  simp only [bey] at hf ⊢
  split_ifs at hf ⊢ with c1 c2
  · have u1 := (sb hD).pos (f := sg F B b D) (mul_self_pos.2 c2)
    have u2 := (sw hD).nonpos (f := sg F B b D) c1
    have := mul_pos (show 0 < 1 - s by linarith) u1
    have := mul_nonneg (neg_nonneg.2 s0.le) (neg_nonneg.2 u2)
    linarith
  · simp only [not_not] at c2
    have u1 := ((sb hD).eq_zero).2 c2
    have hf' : sg F B w D ≠ 0 := fun h => hf (by rw [h]; rfl)
    have u2 := (sw hD).pos (f := sg F B w D) (mul_self_pos.2 hf')
    have := mul_pos (neg_pos.2 s0) u2
    rw [u1]; push_cast; linarith
  · exact absurd rfl hf

/-- The point is not between `b` and `c`. -/
theorem between_sound {b c : Pl} (hb : InPl k b) (hb' : isPt k F B b = true) (hc : InPl k c) (hc' : isPt k F B c = true)
    (hO : Out k F B (bet F B b c)) (hp1 : 0 < (sg F B c b : ℝ) * EvenRule.h k x.1 x.2 b p)
    (hp2 : 0 < (sg F B b c : ℝ) * EvenRule.h k x.1 x.2 c p) : False := by
  obtain ⟨p1, p2⟩ := on_line G hF hB inst inst' pF pB
  obtain ⟨w1, w2, w0⟩ := vertex_on G hF hB hc hc'
  obtain ⟨v1, v2, v0⟩ := vertex_on G hF hB hb hb'
  have sw := fun {D} (hD : InPl k D) => vertex_sign G hF hB hc hc' hD
  have sb := fun {D} (hD : InPl k D) => vertex_sign G hF hB hb hb' hD
  set W := vertex k x.1 x.2 F B c
  set V := vertex k x.1 x.2 F B b
  have n1 : sg F B c b ≠ 0 := by intro h0; rw [h0] at hp1; simp at hp1
  have n2 : sg F B b c ≠ 0 := by intro h0; rw [h0] at hp2; simp at hp2
  have hW : 0 < (sg F B c b : ℝ) * EvenRule.h k x.1 x.2 b W := (sw hb).pos (mul_self_pos.2 n1)
  have hV : 0 < (sg F B b c : ℝ) * EvenRule.h k x.1 x.2 c V := (sb hc).pos (mul_self_pos.2 n2)
  have w3 : EvenRule.h k x.1 x.2 b W ≠ 0 := by intro h0; rw [h0] at hW; simp at hW
  have e1 := line_eq G hF hB hb hb' p1 p2 w1 w2 w3
  set s := EvenRule.h k x.1 x.2 b p / EvenRule.h k x.1 x.2 b W with hs
  have v : ∀ D, EvenRule.h k x.1 x.2 D p = (1 - s) * EvenRule.h k x.1 x.2 D V + s * EvenRule.h k x.1 x.2 D W := by
    intro D; rw [e1, aff_val]; ring
  have s0 : 0 < s := by
    have : s = ((sg F B c b : ℝ) * EvenRule.h k x.1 x.2 b p) / ((sg F B c b : ℝ) * EvenRule.h k x.1 x.2 b W) := by
      have : (sg F B c b : ℝ) ≠ 0 := by exact_mod_cast n1
      rw [hs]; field_simp
    rw [this]; exact div_pos hp1 hW
  have s1 : 0 < 1 - s := by
    rw [v, w0, mul_zero, add_zero] at hp2
    have : 0 < (1 - s) * ((sg F B b c : ℝ) * EvenRule.h k x.1 x.2 c V) := by linarith
    exact (mul_pos_iff_of_pos_right hV).1 this
  refine out_sound G hF hB inst inst' pF pB hO fun D hD hf => ?_
  rw [v]
  simp only [bet] at hf ⊢
  split_ifs at hf ⊢ with c1 c2
  · have u1 := (sb hD).pos (f := sg F B b D) (mul_self_pos.2 c2)
    have u2 := (sw hD).nonneg (f := sg F B b D) c1
    have := mul_pos s1 u1
    have := mul_nonneg s0.le u2
    linarith
  · simp only [not_not] at c2
    have u1 := ((sb hD).eq_zero).2 c2
    have u2 := (sw hD).pos (f := sg F B c D) (mul_self_pos.2 hf)
    have := mul_pos s0 u2
    rw [u1]; linarith
  · exact absurd rfl hf

omit pF pB hB in
theorem edge_pts {a b : Pl} (hE : Edge k F B a b) : (InPl k a ∧ isPt k F B a = true) ∧ (InPl k b ∧ isPt k F B b = true) ∧ a ≠ b ∧
    b ≠ F ∧ b ≠ B ∧ a ≠ F ∧ a ≠ B := by
  have inst := G.comb.pos hF
  have h2 := G.comb.two F hF
  obtain ⟨m, hm, h1, h3⟩ := hE
  have e1 : en k F (m + 1) = e k F ((⟨m, hm⟩ : Fin (len k F)) + 1) := e_add_one h2 ⟨m, hm⟩
  have e2 : en k F (m + 2) = e k F ((⟨m, hm⟩ : Fin (len k F)) + 1 + 1) := e_add_two h2 ⟨m, hm⟩
  have e0 : en k F m = e k F ⟨m, hm⟩ := rfl
  rw [e1] at h1
  rw [e0, e2] at h3
  set n : Fin (len k F) := ⟨m, hm⟩
  obtain ⟨c1, c2⟩ := corner_pt G hF inst n
  obtain ⟨c3, c4⟩ := corner_pt G hF inst (n + 1)
  obtain ⟨n1, n2, n3⟩ := cyc_ne G hF inst n
  obtain ⟨n4, n5, n6⟩ := cyc_ne G hF inst (n + 1)
  have c5 := (corner_pt G hF inst (n + 1 + 1)).1
  have n7 := (cyc_ne G hF inst (n + 1 + 1)).1
  rw [h1] at c2 c4 n2 n5
  rw [isPt_swap'] at c2
  rcases h3 with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact ⟨⟨c1, c2⟩, ⟨c5, c4⟩, n3, n7, n5.symm, n1, n2⟩
  · exact ⟨⟨c5, c4⟩, ⟨c1, c2⟩, n3.symm, n1, n2, n7, n5.symm⟩

/-- Between the ends of a common edge the point is on this edge. -/
theorem edge_sound {a b : Pl} (hE : Edge k F B a b) (hp1 : 0 ≤ (sg F B b a : ℝ) * EvenRule.h k x.1 x.2 a p)
    (hp2 : 0 ≤ (sg F B a b : ℝ) * EvenRule.h k x.1 x.2 b p) :
    ∃ s, IsCommonEdge (fc k x F inst) (fc k x B inst') s ∧ p ∈ s := by
  obtain ⟨p1, p2⟩ := on_line G hF hB inst inst' pF pB
  obtain ⟨⟨a1, a2⟩, ⟨b1, b2⟩, hab, bF, bB, aF, aB⟩ := edge_pts G hF hE
  have h2 := G.comb.two F hF
  obtain ⟨w1, w2, w0⟩ := vertex_on G hF hB b1 b2
  have sw := fun {D} (hD : InPl k D) => vertex_sign G hF hB b1 b2 hD
  have sb := fun {D} (hD : InPl k D) => vertex_sign G hF hB a1 a2 hD
  have n1 : sg F B b a ≠ 0 := by rw [Ne, sg_eq_zero]; tauto
  have n2 : sg F B a b ≠ 0 := by rw [Ne, sg_eq_zero]; exact fun h => by rcases h with h | h | h; exacts [bF h, bB h, hab h.symm]
  have hW : 0 < (sg F B b a : ℝ) * EvenRule.h k x.1 x.2 a (vertex k x.1 x.2 F B b) := (sw a1).pos (mul_self_pos.2 n1)
  have hV : 0 < (sg F B a b : ℝ) * EvenRule.h k x.1 x.2 b (vertex k x.1 x.2 F B a) := (sb b1).pos (mul_self_pos.2 n2)
  have w3 : EvenRule.h k x.1 x.2 a (vertex k x.1 x.2 F B b) ≠ 0 := by intro h0; rw [h0] at hW; simp at hW
  have e1 := line_eq G hF hB a1 a2 p1 p2 w1 w2 w3
  set s := EvenRule.h k x.1 x.2 a p / EvenRule.h k x.1 x.2 a (vertex k x.1 x.2 F B b) with hs
  have s0 : 0 ≤ s := by
    have : s = ((sg F B b a : ℝ) * EvenRule.h k x.1 x.2 a p) / ((sg F B b a : ℝ) * EvenRule.h k x.1 x.2 a (vertex k x.1 x.2 F B b)) := by
      have : (sg F B b a : ℝ) ≠ 0 := by exact_mod_cast n1
      rw [hs]; field_simp
    rw [this]; exact div_nonneg hp1 hW.le
  have s1 : s ≤ 1 := by
    rw [e1, aff_val, w0] at hp2
    have : 0 ≤ (1 - s) * ((sg F B a b : ℝ) * EvenRule.h k x.1 x.2 b (vertex k x.1 x.2 F B a)) := by linarith
    have := (mul_nonneg_iff_of_pos_right hV).1 this
    linarith
  have hseg : p ∈ affineSegment ℝ (vertex k x.1 x.2 F B a) (vertex k x.1 x.2 F B b) :=
    ⟨s, ⟨s0, s1⟩, by rw [AffineMap.lineMap_apply]; exact e1.symm⟩
  obtain ⟨m, hm, h1, h3⟩ := hE
  have e1 : en k F (m + 1) = e k F ((⟨m, hm⟩ : Fin (len k F)) + 1) := e_add_one h2 ⟨m, hm⟩
  have e2 : en k F (m + 2) = e k F ((⟨m, hm⟩ : Fin (len k F)) + 1 + 1) := e_add_two h2 ⟨m, hm⟩
  have e0 : en k F m = e k F ⟨m, hm⟩ := rfl
  rw [e1] at h1
  rw [e0, e2] at h3
  refine ⟨_, common G hF inst ⟨m, hm⟩ h1 inst', ?_⟩
  rw [fc_edge]
  change p ∈ affineSegment ℝ (vertex k x.1 x.2 F _ _) (vertex k x.1 x.2 F _ _)
  rw [h1, vertex_swap F _ B]
  rcases h3 with ⟨h3, h4⟩ | ⟨h3, h4⟩
  · rwa [h3, h4]
  · rw [h3, h4, affineSegment_comm]; exact hseg

theorem walk_sound {a b : Pl} (hW : Walk k F B a b) (hE : Edge k F B a b)
    (hp : (sg F B a b : ℝ) * EvenRule.h k x.1 x.2 b p < 0) :
    ∃ s, IsCommonEdge (fc k x F inst) (fc k x B inst') s ∧ p ∈ s := by
  induction hW with
  | stop hO =>
    obtain ⟨_, ⟨b1, b2⟩, _⟩ := edge_pts G hF hE
    exact (beyond_sound G hF hB inst inst' pF pB b1 b2 hO hp).elim
  | @step a b c d hE' h1 h2 hO _ ih =>
    obtain ⟨_, ⟨b1, b2⟩, _⟩ := edge_pts G hF hE
    obtain ⟨⟨c1, c2⟩, ⟨d1, d2⟩, _⟩ := edge_pts G hF hE'
    have flip : ∀ {u v : ℤ} {y : ℝ}, u * v < 0 → (u : ℝ) * y < 0 → 0 < (v : ℝ) * y := by
      intro u v y h h'
      have h : ((u * v : ℤ) : ℝ) < 0 := by exact_mod_cast h
      push_cast at h
      rcases lt_trichotomy (u : ℝ) 0 with hu | hu | hu <;> rcases lt_trichotomy y 0 with hy | hy | hy <;>
        first | nlinarith | (rw [hu] at h; simp at h)
    have flip' : ∀ {u v : ℤ} {y : ℝ}, u * v < 0 → (u : ℝ) * y ≤ 0 → 0 ≤ (v : ℝ) * y := by
      intro u v y h h'
      rcases h'.eq_or_lt with h0 | h0
      · have hu : (u : ℝ) ≠ 0 := by rintro hu; have : u = 0 := by exact_mod_cast hu
                                    rw [this] at h; simp at h
        rw [(mul_eq_zero.1 h0).resolve_left hu, mul_zero]
      · exact (flip h h0).le
    have q1 := flip h1 hp
    rcases lt_or_ge 0 ((sg F B b c : ℝ) * EvenRule.h k x.1 x.2 c p) with q2 | q2
    · exact (between_sound G hF hB inst inst' pF pB b1 b2 c1 c2 hO q1 q2).elim
    have q3 := flip' h2 q2
    rcases lt_or_ge ((sg F B c d : ℝ) * EvenRule.h k x.1 x.2 d p) 0 with q4 | q4
    · exact ih hE' q4
    · exact edge_sound G hF hB inst inst' pF pB hE' q3 q4

theorem pair_sound {a b : Pl} (hE : Edge k F B a b) (h1 : Beyond k F B b a) (h2 : Walk k F B a b) :
    ∃ s, IsCommonEdge (fc k x F inst) (fc k x B inst') s ∧ p ∈ s := by
  obtain ⟨⟨a1, a2⟩, ⟨b1, b2⟩, _⟩ := edge_pts G hF hE
  rcases lt_or_ge ((sg F B b a : ℝ) * EvenRule.h k x.1 x.2 a p) 0 with q1 | q1
  · exact (beyond_sound G hF hB inst inst' pF pB a1 a2 h1 q1).elim
  rcases lt_or_ge ((sg F B a b : ℝ) * EvenRule.h k x.1 x.2 b p) 0 with q2 | q2
  · exact walk_sound G hF hB inst inst' pF pB h2 hE q2
  · exact edge_sound G hF hB inst inst' pF pB hE q1 q2

end Line

end Main

/-! ### All faces -/

/-- The planes in one row. -/
def pn (k : ℕ) (i : Fin (k + 6)) : Pl :=
  if i.val < k then X (i.val + 1) else [Y1, Y2, Z1, Z2, P1, P2].getD (i.val - k) Y1

theorem pn_mem (k : ℕ) (i : Fin (k + 6)) : InPl k (pn k i) := by
  unfold pn
  split_ifs with h
  · exact ⟨by omega, h⟩
  · obtain ⟨j, hj⟩ : ∃ j, i.val - k = j := ⟨_, rfl⟩
    have : j < 6 := by have := i.2; omega
    rw [hj]
    interval_cases j <;> trivial

theorem pn_six {k j : ℕ} (hj : j < 6) : pn k ⟨k + j, by omega⟩ = [Y1, Y2, Z1, Z2, P1, P2].getD j Y1 := by
  simp [pn]

theorem pn_surj {k : ℕ} {D : Pl} (h : InPl k D) : ∃ i, pn k i = D := by
  cases D with
  | X i => exact ⟨⟨i - 1, by have := h.2; omega⟩, by
      have h1 := h.1; have h2 := h.2
      simp only [pn, show i - 1 < k by omega, ite_true, show i - 1 + 1 = i by omega]⟩
  | Y1 => exact ⟨_, pn_six (j := 0) (by omega)⟩
  | Y2 => exact ⟨_, pn_six (j := 1) (by omega)⟩
  | Z1 => exact ⟨_, pn_six (j := 2) (by omega)⟩
  | Z2 => exact ⟨_, pn_six (j := 3) (by omega)⟩
  | P1 => exact ⟨_, pn_six (j := 4) (by omega)⟩
  | P2 => exact ⟨_, pn_six (j := 5) (by omega)⟩

/-- the place of a plane in the row -/
def np (k : ℕ) : Pl → ℕ
  | X i => i - 1
  | D => k + cd D - 1

theorem pn_inj {k : ℕ} {i j : Fin (k + 6)} (h : pn k i = pn k j) : i = j := by
  have key : ∀ i : Fin (k + 6), np k (pn k i) = i.val := by
    intro i
    by_cases hi : i.val < k
    · simp [pn, hi, np]
    · obtain ⟨j, hj⟩ : ∃ j, i.val = k + j := ⟨i.val - k, by omega⟩
      have h6 : j < 6 := by have := i.2; omega
      simp only [pn, hj, Nat.add_sub_cancel_left]
      interval_cases j <;> simp [np, cd]
  exact Fin.ext (by rw [← key i, ← key j, h])

theorem partner' {x : ℝ × ℝ} (G : Good' k x) {F B : Pl} (hF : InPl k F) (inst : NeZero (len k F)) (m : Fin (len k F)) (hB : e k F (m + 1) = B)
    (inst' : NeZero (len k B)) : ∃ n : Fin (len k B), (fc k x B inst').edge n = (fc k x F inst).edge m ∧
      ((cr k x B n = cr k x F m ∧ cr k x B (n + 1) = cr k x F (m + 1)) ∨
        (cr k x B n = cr k x F (m + 1) ∧ cr k x B (n + 1) = cr k x F m)) := by
  subst hB
  exact partner G hF inst m inst'

/-- **The conditions suffice.** -/
theorem polyhedron {x : ℝ × ℝ} (G : Good' k x) : ExistsWithFaces (k + 6) := by
  have inst : ∀ i, NeZero (len k (pn k i)) := fun i => G.comb.pos (pn_mem k i)
  -- the planes through a corner
  have on : ∀ (i j : Fin (k + 6)) (m : Fin (len k (pn k i))), cr k x (pn k i) m ∈ (fc k x (pn k j) (inst j)).plane →
      pn k j = pn k i ∨ pn k j = e k (pn k i) m ∨ pn k j = e k (pn k i) (m + 1) := fun i j m h =>
    (corner_zero G (pn_mem k i) (inst i) m (pn_mem k j)).1 ((fc_plane G (pn_mem k j) (inst j)).1 h)
  have onPlane : ∀ (j : Fin (k + 6)) (l : Fin (len k (pn k j))), (fc k x (pn k j) (inst j)).edge l ⊆ (fc k x (pn k j) (inst j)).plane :=
    fun j l p hp => contour_subset_plane _ (mem_contour.2 ⟨l, hp⟩)
  have emb : ∀ i j, i ≠ j → ∀ p, p ∈ (fc k x (pn k i) (inst i)).region → p ∈ (fc k x (pn k j) (inst j)).region →
      ∃ s, IsCommonEdge (fc k x (pn k i) (inst i)) (fc k x (pn k j) (inst j)) s ∧ p ∈ s := by
    intro i j hij p pi' pj'
    have hi := pn_mem k i
    have hj := pn_mem k j
    have flip : (∃ s, IsCommonEdge (fc k x (pn k j) (inst j)) (fc k x (pn k i) (inst i)) s ∧ p ∈ s) →
        ∃ s, IsCommonEdge (fc k x (pn k i) (inst i)) (fc k x (pn k j) (inst j)) s ∧ p ∈ s :=
      fun ⟨s, h, hp⟩ => ⟨s, ⟨h.2, h.1⟩, hp⟩
    rcases G.comb.emb _ hi _ hj (fun h => hij (pn_inj h)) with h | h | ⟨a, b, h1, h2, h3⟩ | ⟨a, b, h1, h2, h3⟩
    · exact side_sound G hi (inst i) hj (inst j) h pi' pj'
    · exact flip (side_sound G hj (inst j) hi (inst i) h pj' pi')
    · exact pair_sound G hi hj (inst i) (inst j) pi' pj' h1 h2 h3
    · exact flip (pair_sound G hj hi (inst j) (inst i) pj' pi' h1 h2 h3)
  refine ⟨fun i => fc k x (pn k i) (inst i), ⟨by omega, fun i => fc_planar G (pn_mem k i) (inst i),
    fun i => fc_proper G (pn_mem k i) (inst i), fun i => fc_simple G (pn_mem k i) (inst i), ?_, ?_,
    fun i j hij p hp => emb i j hij p hp.1 hp.2⟩, ?_⟩
  · -- closed
    intro i (m : Fin (len k (pn k i)))
    have hi := pn_mem k i
    obtain ⟨j, hj⟩ := pn_surj (corner_pt G hi (inst i) (m + 1)).1
    obtain ⟨n, hn, -⟩ := partner' G hi (inst i) m hj.symm (inst j)
    obtain ⟨n1, n2, n3⟩ := cyc_ne G hi (inst i) (m + 1)
    refine ⟨j, ⟨?_, n, hn⟩, ?_⟩
    · rintro rfl; exact n1 hj.symm
    · rintro j' ⟨hne, l, hl⟩
      have h1 := on i j' m (onPlane j' l (by rw [hl, fc_edge]; exact left_mem_affineSegment ℝ _ _))
      have h2 := on i j' (m + 1) (onPlane j' l (by rw [hl, fc_edge]; exact right_mem_affineSegment ℝ _ _))
      apply pn_inj
      rw [hj]
      rcases h1 with h1 | h1 | h1
      · exact absurd (pn_inj h1) hne
      · rcases h2 with h2 | h2 | h2
        · exact absurd (pn_inj h2) hne
        · exact h2
        · exact absurd (h1.symm.trans h2) (cyc_ne G hi (inst i) m).2.2
      · exact h1
  · -- three faces at a corner
    intro i (m : Fin (len k (pn k i)))
    have hi := pn_mem k i
    obtain ⟨n1, n2, n3⟩ := cyc_ne G hi (inst i) m
    have n4 := (cyc_ne G hi (inst i) (m + 1)).1
    obtain ⟨a, ha⟩ := pn_surj (corner_pt G hi (inst i) m).1
    obtain ⟨b, hb⟩ := pn_surj (corner_pt G hi (inst i) (m + 1)).1
    refine Set.ncard_eq_three.2 ⟨i, a, b, ?_, ?_, ?_, ?_⟩
    · rintro rfl; exact n1 ha.symm
    · rintro rfl; exact n4 hb.symm
    · rintro rfl; exact n2 (ha.symm.trans hb)
    ext j
    simp only [mem_ofPred_eq, mem_insert_iff, mem_singleton_iff]
    constructor
    · rintro ⟨l, hl⟩
      have := on i j m (by
        change cr k x (pn k j) l = cr k x (pn k i) m at hl
        rw [← hl]; exact subset_affineSpan ℝ _ ⟨l, rfl⟩)
      rcases this with h | h | h
      · exact Or.inl (pn_inj h)
      · exact Or.inr (Or.inl (pn_inj (h.trans ha.symm)))
      · exact Or.inr (Or.inr (pn_inj (h.trans hb.symm)))
    · rintro (rfl | rfl | rfl)
      · exact ⟨m, rfl⟩
      · obtain ⟨n, -, h | h⟩ := partner' G hi (inst i) (m - 1) (by rw [sub_add_cancel]; exact ha.symm) (inst j)
        · exact ⟨(n + 1 : Fin (len k (pn k j))), by rw [sub_add_cancel] at h; exact h.2⟩
        · exact ⟨n, by rw [sub_add_cancel] at h; exact h.1⟩
      · obtain ⟨n, -, h | h⟩ := partner' G hi (inst i) m hb.symm (inst j)
        · exact ⟨n, h.1⟩
        · exact ⟨(n + 1 : Fin (len k (pn k j))), h.2⟩
  · -- every two faces share an edge
    intro i j hij
    have hi := pn_mem k i
    obtain ⟨m, hm, h⟩ := G.comb.adj _ hi _ (pn_mem k j) fun h => hij (pn_inj h)
    have := inst i
    rw [show m = (⟨m, hm⟩ : Fin (len k (pn k i))).val from rfl, e_add_one (G.comb.two _ hi)] at h
    exact ⟨_, common G hi (inst i) ⟨m, hm⟩ h (inst j)⟩

/-- For every `k` the finite conditions give the solid. -/
theorem exists_of_comb {k : ℕ} (hk : 1 ≤ k) (C : Comb k) : ExistsWithFaces (k + 6) := by
  have : ∀ᶠ x in small, ExistsWithFaces (k + 6) := (table_ok hk).mono fun x hx => polyhedron ⟨C, hx⟩
  have ne : small.NeBot := by unfold small; infer_instance
  exact this.exists.choose_spec

end PairwiseAdjacentFaces.EvenRule
