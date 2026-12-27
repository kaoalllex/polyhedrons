import PairwiseAdjacentFaces.Checker
import PairwiseAdjacentFaces.Holes

/-!
# Counting corners and edges on integer points

Two lists of whole numbers, one entry for every corner and for every edge, give the number of holes of a model.
-/

open Set

noncomputable section

namespace PairwiseAdjacentFaces

variable {n : ℕ}

open V4

/-- Two points of space, compared in whole numbers. -/
def Same (A B : V4) : Prop := A.x * B.w = B.x * A.w ∧ A.y * B.w = B.y * A.w ∧ A.z * B.w = B.z * A.w

instance (A B : V4) : Decidable (Same A B) := by unfold Same; infer_instance

theorem same_of_pt {A B : V4} (hA : 0 < A.w) (hB : 0 < B.w) (h : A.pt = B.pt) : Same A B := by
  have a : (A.w : ℝ) ≠ 0 := by exact_mod_cast hA.ne'
  have b : (B.w : ℝ) ≠ 0 := by exact_mod_cast hB.ne'
  have e : ∀ i, A.pt i = B.pt i := fun i => by rw [h]
  have e0 := e 0
  have e1 := e 1
  have e2 := e 2
  simp only [pt, PiLp.toLp_apply, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val] at e0 e1 e2
  rw [div_eq_div_iff a b] at e0 e1 e2
  exact ⟨by exact_mod_cast e0, by exact_mod_cast e1, by exact_mod_cast e2⟩

/-- A segment determines its ends. -/
theorem ends_of_segment {x y z w : Space} (h : affineSegment ℝ x y = affineSegment ℝ z w) : x = z ∨ x = w := by
  have hx : x ∈ affineSegment ℝ z w := h ▸ left_mem_affineSegment ℝ x y
  have hz : z ∈ affineSegment ℝ x y := h ▸ left_mem_affineSegment ℝ z w
  have hw : w ∈ affineSegment ℝ x y := h ▸ right_mem_affineSegment ℝ z w
  obtain ⟨r, ⟨r0, r1⟩, rfl'⟩ := hx
  obtain ⟨s, ⟨s0, s1⟩, hs⟩ := hz
  obtain ⟨t, ⟨t0, t1⟩, ht⟩ := hw
  have key : (((1 - r) * s + r * t) : ℝ) • (y - x) = 0 := by
    have e1 : z = x + s • (y - x) := by rw [← hs, AffineMap.lineMap_apply_module']; abel
    have e2 : w = x + t • (y - x) := by rw [← ht, AffineMap.lineMap_apply_module']; abel
    have e3 : x = z + r • (w - z) := by
      conv_lhs => rw [← rfl']
      rw [AffineMap.lineMap_apply_module']; abel
    have e4 : x = x + ((1 - r) * s + r * t) • (y - x) := by
      conv_lhs => rw [e3, e1, e2]
      module
    simpa using e4
  rcases smul_eq_zero.1 key with h0 | h0
  · have a : (1 - r) * s = 0 := by nlinarith [mul_nonneg (sub_nonneg.2 r1) s0, mul_nonneg r0 t0]
    have b : r * t = 0 := by nlinarith [mul_nonneg (sub_nonneg.2 r1) s0, mul_nonneg r0 t0]
    rcases mul_eq_zero.1 a with a | a
    · have : t = 0 := by
        rcases mul_eq_zero.1 b with b | b
        · linarith
        · exact b
      right; rw [← ht, this, AffineMap.lineMap_apply_zero]
    · left; rw [← hs, a, AffineMap.lineMap_apply_zero]
  · left; rw [← hs, AffineMap.lineMap_apply_module', h0]; simp

/-- Two segments given by their ends have the same ends. -/
def SameEnds (p q : V4 × V4) : Prop :=
  (Same p.1 q.1 ∨ Same p.1 q.2) ∧ (Same p.2 q.1 ∨ Same p.2 q.2) ∧ (Same q.1 p.1 ∨ Same q.1 p.2)

instance (p q : V4 × V4) : Decidable (SameEnds p q) := by unfold SameEnds; infer_instance

theorem Same.symm {A B : V4} (h : Same A B) : Same B A := ⟨h.1.symm, h.2.1.symm, h.2.2.symm⟩

theorem sameEnds_of_seg {p q : V4 × V4} (h1 : 0 < p.1.w) (h2 : 0 < p.2.w) (h3 : 0 < q.1.w) (h4 : 0 < q.2.w)
    (h : seg p.1 p.2 = seg q.1 q.2) : SameEnds p q := by
  have e : affineSegment ℝ p.1.pt p.2.pt = affineSegment ℝ q.1.pt q.2.pt := by
    rw [affineSegment_eq_seg h1 h2, affineSegment_eq_seg h3 h4, h]
  have e' : affineSegment ℝ p.2.pt p.1.pt = affineSegment ℝ q.1.pt q.2.pt := by
    rw [affineSegment_comm, e]
  exact ⟨(ends_of_segment e).imp (same_of_pt h1 h3) (same_of_pt h1 h4),
    (ends_of_segment e').imp (same_of_pt h2 h3) (same_of_pt h2 h4),
    (ends_of_segment e.symm).imp (same_of_pt h3 h1) (same_of_pt h3 h2)⟩

namespace Model

variable {M : Model n}

/-- `C` lists every corner of the model once, `E` every edge once. -/
def CountOK (M : Model n) (C : List V4) (E : List (V4 × V4)) : Prop :=
  C.Pairwise (fun A B => ¬ Same A B ∧ ¬ Same B A) ∧ (∀ i k, M.corner i k ∈ C) ∧ (∀ A ∈ C, ∃ i k, M.corner i k = A) ∧
  E.Pairwise (fun p q => ¬ SameEnds p q ∧ ¬ SameEnds q p) ∧
  (∀ i k, (M.corner i k, M.corner i (k + 1)) ∈ E ∨ (M.corner i (k + 1), M.corner i k) ∈ E) ∧
  ∀ p ∈ E, ∃ i k, (M.corner i k, M.corner i (k + 1)) = p

instance (C : List V4) (E : List (V4 × V4)) : Decidable (M.CountOK C E) := by unfold CountOK; infer_instance

theorem ncard_image {α β : Type*} [DecidableEq α] {f : α → β} {l : List α} {R : α → α → Prop}
    (hl : l.Pairwise fun a b => ¬ R a b ∧ ¬ R b a) (hr : ∀ a, R a a)
    (hf : ∀ a ∈ l, ∀ b ∈ l, f a = f b → R a b) : (f '' {a | a ∈ l}).Finite ∧ (f '' {a | a ∈ l}).ncard = l.length := by
  have nd : l.Nodup := List.Pairwise.imp (fun {a b} h (e : a = b) => h.1 (e ▸ hr a)) hl
  have fin : {a | a ∈ l}.Finite := l.finite_toSet
  refine ⟨fin.image f, ?_⟩
  rw [Set.InjOn.ncard_image]
  · have : {a | a ∈ l} = (l.toFinset : Set α) := by ext; simp
    rw [this, Set.ncard_coe_finset, List.toFinset_card_of_nodup nd]
  · intro a ha b hb h
    by_contra ne
    have sym : Std.Symm fun a b => ¬ R a b ∧ ¬ R b a := ⟨fun _ _ h => ⟨h.2, h.1⟩⟩
    exact ((hl.forall ha hb ne).1 (hf a ha b hb h))

theorem cornerSet_eq {C : List V4} {E : List (V4 × V4)} (h : M.CountOK C E) :
    cornerSet M.face = pt '' {A | A ∈ C} := by
  ext p
  constructor
  · rintro ⟨i, k, rfl⟩
    exact ⟨M.corner i k, h.2.1 i k, rfl⟩
  · rintro ⟨A, hA, rfl⟩
    obtain ⟨i, k, rfl⟩ := h.2.2.1 A hA
    exact ⟨i, k, rfl⟩

theorem edgeSet_eq (h1 : M.OnPlanes) {C : List V4} {E : List (V4 × V4)} (h : M.CountOK C E) :
    edgeSet M.face = (fun p : V4 × V4 => seg p.1 p.2) '' {p | p ∈ E} := by
  ext s
  constructor
  · rintro ⟨i, k, rfl⟩
    rw [face_edge h1 i k]
    rcases h.2.2.2.2.1 i k with e | e
    · exact ⟨_, e, rfl⟩
    · exact ⟨_, e, seg_comm _ _⟩
  · rintro ⟨p, hp, rfl⟩
    obtain ⟨i, k, rfl⟩ := h.2.2.2.2.2 p hp
    exact ⟨i, k, face_edge h1 i k⟩

/-- The two lists give the number of holes. -/
theorem hasHoles (h1 : M.OnPlanes) {C : List V4} {E : List (V4 × V4)} (h : M.CountOK C E) {g : ℤ}
    (euler : (C.length : ℤ) - E.length + n = 2 - 2 * g) : HasHoles M.face g := by
  have wC : ∀ A ∈ C, 0 < A.w := fun A hA => by
    obtain ⟨i, k, rfl⟩ := h.2.2.1 A hA
    exact ((h1 i).2 k).1
  have wE : ∀ p ∈ E, 0 < p.1.w ∧ 0 < p.2.w := fun p hp => by
    obtain ⟨i, k, rfl⟩ := h.2.2.2.2.2 p hp
    exact ⟨((h1 i).2 k).1, ((h1 i).2 (k + 1)).1⟩
  have c := ncard_image (f := pt) (R := Same) h.1 (fun _ => ⟨rfl, rfl, rfl⟩)
    fun A hA B hB e => same_of_pt (wC A hA) (wC B hB) e
  have e := ncard_image (f := fun p : V4 × V4 => seg p.1 p.2) (R := SameEnds) h.2.2.2.1
    (fun _ => ⟨.inl ⟨rfl, rfl, rfl⟩, .inr ⟨rfl, rfl, rfl⟩, .inl ⟨rfl, rfl, rfl⟩⟩)
    fun p hp q hq e => sameEnds_of_seg (wE p hp).1 (wE p hp).2 (wE q hq).1 (wE q hq).2 e
  rw [← cornerSet_eq h] at c
  rw [← edgeSet_eq h1 h] at e
  exact ⟨c.1, e.1, by rw [c.2, e.2]; exact euler⟩

end Model

end PairwiseAdjacentFaces
