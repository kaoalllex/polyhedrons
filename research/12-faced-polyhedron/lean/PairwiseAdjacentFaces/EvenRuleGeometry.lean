import PairwiseAdjacentFaces.EvenRuleTable
import PairwiseAdjacentFaces.EvenRuleCorners

/-!
# The even rule: the sign table is right

For every `k` and all small enough `ε, δ`: the three planes of every point of the table meet in exactly one
point, and there every plane of the solid has the sign of the table (`table_ok`).
-/

open Filter Topology

namespace PairwiseAdjacentFaces.EvenRule

open Pl

/-- `y` has the sign `s`. -/
def Agree (y : ℝ) (s : ℤ) : Prop := ∃ r > 0, y = r * s

theorem agree_of_pos {y : ℝ} {s : ℤ} (h : 0 < s * y) : Agree y s := by
  have hs : (s : ℝ) ≠ 0 := by rintro h0; rw [h0, zero_mul] at h; exact lt_irrefl _ h
  refine ⟨y / s, ?_, by field_simp⟩
  have : y / s = (s * y) / (s * s) := by field_simp
  rw [this]
  exact div_pos h (mul_self_pos.2 hs)

theorem agree_zero : Agree 0 0 := ⟨1, one_pos, by simp⟩

theorem Agree.mul {y : ℝ} {s : ℤ} (h : Agree y s) {m : ℝ} (hm : 0 < m) : Agree (m * y) s := by
  obtain ⟨r, hr, rfl⟩ := h
  exact ⟨m * r, mul_pos hm hr, by ring⟩

/-- What the table says about one point. -/
def PtOK (k : ℕ) (A B C : Pl) (x : ℝ × ℝ) : Prop :=
  (∃ p, On k x.1 x.2 A B C p ∧ ∀ q, On k x.1 x.2 A B C q → q = p) ∧
    ∀ p, On k x.1 x.2 A B C p → ∀ D, InPl k D → Agree (h k x.1 x.2 D p) (sg A B C D)

/-! ### Symmetry -/

theorem min3_swap (a b c : ℕ) : min3 a b c = min3 b a c := by simp only [min3]; omega
theorem min3_swap' (a b c : ℕ) : min3 a b c = min3 a c b := by simp only [min3]; omega
theorem max3_swap (a b c : ℕ) : max3 a b c = max3 b a c := by simp only [max3]; omega
theorem max3_swap' (a b c : ℕ) : max3 a b c = max3 a c b := by simp only [max3]; omega
theorem cnt_swap (a b c : ℕ) : cnt a b c = cnt b a c := by simp only [cnt]; omega
theorem cnt_swap' (a b c : ℕ) : cnt a b c = cnt a c b := by simp only [cnt]; omega
theorem code_swap (a b c : ℕ) : code a b c = code b a c := by
  simp only [code]; rw [min3_swap, max3_swap, Nat.add_comm a b]
theorem code_swap' (a b c : ℕ) : code a b c = code a c b := by
  simp only [code]; rw [min3_swap' a b c, max3_swap' a b c, Nat.add_right_comm a b c]

theorem sg_swap (A B C D : Pl) : sg A B C D = sg B A C D := by
  have e : (D = A ∨ D = B ∨ D = C) ↔ (D = B ∨ D = A ∨ D = C) := by tauto
  simp only [sg, e]
  rw [cnt_swap (cd A), code_swap (cd A), min3_swap (ix A), max3_swap (ix A), Nat.add_comm (ix A) (ix B)]

theorem sg_swap' (A B C D : Pl) : sg A B C D = sg A C B D := by
  have e : (D = A ∨ D = B ∨ D = C) ↔ (D = A ∨ D = C ∨ D = B) := by tauto
  simp only [sg, e]
  rw [cnt_swap' (cd A), code_swap' (cd A), min3_swap' (ix A), max3_swap' (ix A), Nat.add_right_comm (ix A) (ix B)]

theorem isPt_swap (k : ℕ) (A B C : Pl) : isPt k A B C = isPt k B A C := by
  simp only [isPt]
  rw [cnt_swap (cd A), code_swap (cd A), min3_swap (ix A), max3_swap (ix A), Nat.add_comm (ix A) (ix B)]

theorem isPt_swap' (k : ℕ) (A B C : Pl) : isPt k A B C = isPt k A C B := by
  simp only [isPt]
  rw [cnt_swap' (cd A), code_swap' (cd A), min3_swap' (ix A), max3_swap' (ix A), Nat.add_right_comm (ix A) (ix B)]

theorem on_swap {k : ℕ} {ε δ : ℝ} {A B C : Pl} {p : Space} : On k ε δ A B C p ↔ On k ε δ B A C p := by
  unfold On; tauto
theorem on_swap' {k : ℕ} {ε δ : ℝ} {A B C : Pl} {p : Space} : On k ε δ A B C p ↔ On k ε δ A C B p := by
  unfold On; tauto

theorem ptOK_swap {k : ℕ} {A B C : Pl} {x : ℝ × ℝ} : PtOK k A B C x ↔ PtOK k B A C x := by
  simp only [PtOK, on_swap (A := A), sg_swap A]
theorem ptOK_swap' {k : ℕ} {A B C : Pl} {x : ℝ × ℝ} : PtOK k A B C x ↔ PtOK k A C B x := by
  simp only [PtOK, on_swap' (B := B), sg_swap' A B]

theorem sg_self (A B C D : Pl) (h : D = A ∨ D = B ∨ D = C) : sg A B C D = 0 := by simp only [sg, h, ite_true]

/-! ### All planes at once -/

theorem mem_pl {k : ℕ} {D : Pl} : D ∈ pl k ↔ InPl k D := by
  cases D <;> simp [pl, InPl, List.mem_range'_1]; omega

theorem eventually_planes {k : ℕ} {q : Pl → ℝ × ℝ → Prop} (H : ∀ D, InPl k D → ∀ᶠ x in small, q D x) :
    ∀ᶠ x in small, ∀ D, InPl k D → q D x := by
  have := (eventually_all_finite (List.finite_toSet (pl k)) (l := small) (p := fun D x => q D x)).2
    fun D hD => H D (mem_pl.1 hD)
  exact this.mono fun x hx D hD => hx D (mem_pl.2 hD)

/-! ### Rows for all planes on a sheet -/

/-- a later sheet -/
noncomputable def rowL (k t i : ℕ) (x : ℝ × ℝ) : Fin 4 → ℝ :=
  if i < k then ![-1 + x.2 ^ (i - t) * (f i * (x.1 * x.2 ^ (t - 1))), x.2 ^ (i - t) * g i, -x.2 ^ (i - t), x.2 ^ (i - t) * f i]
  else ![-1, 0, 0, 0]

theorem rowL_cont (k t i : ℕ) : ContinuousAt (rowL k t i) (0, 0) := by
  unfold rowL
  split_ifs
  · row_cont
  · exact continuousAt_const

theorem Rel.hXL {k t : ℕ} {x : ℝ × ℝ} {p : Space} {μ a b : ℝ} (r : Rel k t x p μ a b) {i : ℕ} (ht : 1 ≤ t) (hi : t < i) :
    h k x.1 x.2 (X i) p = x.1 * x.2 ^ (t - 1) * ev (rowL k t i x) μ a b := by
  have hL := r.hLX
  obtain ⟨r0, r1, r2, r3⟩ := r
  by_cases hk : i < k
  · have e : x.2 ^ (i - 1) = x.2 ^ (t - 1) * x.2 ^ (i - t) := by rw [← pow_add]; congr 1; omega
    rw [h_X_lt hk, hL, v_apply, LY_apply, LZ_apply, LP_apply, r0, r1, r2]
    simp only [rowL, hk, ite_true, ev, Matrix.cons_val]
    rw [e]; ring
  · rw [h_X_last hk, hL]
    simp only [rowL, hk, ite_false, ev, Matrix.cons_val]; ring

/-- the plane itself -/
noncomputable def rowD (t : ℕ) : Pl → ℝ × ℝ → Fin 4 → ℝ
  | X _ => fun _ => 0
  | Y1 => rowY1 t
  | Y2 => fun _ => rowY2
  | Z1 => rowZ1 t
  | Z2 => fun _ => rowZ2
  | P1 => rowP1 t
  | P2 => rowP2 t

/-- the difference of the two planes of the bundle, divided by `ε` -/
noncomputable def rowN (t : ℕ) : Pl → ℝ × ℝ → Fin 4 → ℝ
  | X _ => fun _ => 0
  | Y1 | Y2 => rowY1' t
  | Z1 | Z2 => rowZ1' t
  | P1 | P2 => rowP1' t

/-- the other plane of the bundle -/
def pr : Pl → Pl
  | X i => X i | Y1 => Y2 | Y2 => Y1 | Z1 => Z2 | Z2 => Z1 | P1 => P2 | P2 => P1

theorem rowD_cont (t : ℕ) (D : Pl) : ContinuousAt (rowD t D) (0, 0) := by
  cases D
  · exact continuousAt_const
  · exact rowY1_cont t
  · exact continuousAt_const
  · exact rowZ1_cont t
  · exact continuousAt_const
  · exact rowP1_cont t
  · exact rowP2_cont t

theorem rowN_cont (t : ℕ) (D : Pl) : ContinuousAt (rowN t D) (0, 0) := by
  cases D
  · exact continuousAt_const
  · exact rowY1'_cont t
  · exact rowY1'_cont t
  · exact rowZ1'_cont t
  · exact rowZ1'_cont t
  · exact rowP1'_cont t
  · exact rowP1'_cont t

theorem Rel.hD {k t : ℕ} {x : ℝ × ℝ} {p : Space} {μ a b : ℝ} (r : Rel k t x p μ a b) {D : Pl} (hD : cd D ≠ 0) :
    h k x.1 x.2 D p = ev (rowD t D x) μ a b := by
  cases D
  · exact absurd rfl hD
  · exact r.hY1
  · exact r.hY2
  · exact r.hZ1
  · exact r.hZ2
  · exact r.hP1
  · exact r.hP2

/-- the limit of a plane -/
noncomputable def far (a b : ℝ) : Pl → ℝ
  | X _ => 0
  | Y1 | Y2 => a
  | Z1 | Z2 => b
  | P1 | P2 => 1 - a - b

/-- the sign of the first plane of a bundle on the second one, in the limit; the opposite for the second plane -/
noncomputable def near (a b : ℝ) : Pl → ℝ
  | X _ => 0
  | Y1 => -(1 - f 1) * (1 - a - b) + f 1 * b
  | Y2 => -(-(1 - f 1) * (1 - a - b) + f 1 * b)
  | Z1 => (f 1 + g 1) * (1 - a - b) + f 1 * a
  | Z2 => -((f 1 + g 1) * (1 - a - b) + f 1 * a)
  | P1 => (f 1 + g 1) * b - (1 - f 1) * a
  | P2 => -((f 1 + g 1) * b - (1 - f 1) * a)

theorem ev_smul (s : ℝ) (r : Fin 4 → ℝ) (μ a b : ℝ) : ev (fun i => s * r i) μ a b = s * ev r μ a b := by
  simp only [ev]; ring

/-- the limit of `μ` -/
noncomputable def mu (k t : ℕ) (a b : ℝ) : ℝ := if t < k then f t + g t * a - b else 0

/-- **One point on a sheet.** All signs from the limit `(a, b)`. -/
theorem corner2 {k t : ℕ} (ht : 1 ≤ t) (htk : t ≤ k) {A B : Pl} {R S : ℝ × ℝ → Fin 4 → ℝ} {a b : ℝ}
    (hAB : ∀ x : ℝ × ℝ, 0 < x.1 → 0 < x.2 → ∀ p μ a b, Rel k t x p μ a b →
      ((h k x.1 x.2 A p = 0 ∧ h k x.1 x.2 B p = 0) ↔ (ev (R x) μ a b = 0 ∧ ev (S x) μ a b = 0)))
    (cR : ContinuousAt R (0, 0)) (cS : ContinuousAt S (0, 0)) (hR : R (0, 0) 0 = 0) (hS : S (0, 0) 0 = 0)
    (hDet : R (0, 0) 1 * S (0, 0) 2 - R (0, 0) 2 * S (0, 0) 1 ≠ 0)
    (eR : ev (R (0, 0)) 0 a b = 0) (eS : ev (S (0, 0)) 0 a b = 0)
    (hlt : ∀ i, 1 ≤ i → i < t → X i ≠ A → X i ≠ B → 0 < (sg (X t) A B (X i) : ℝ) * (f i + g i * a - b))
    (hgt : t < k → ∀ i, t < i → i ≤ k → X i ≠ A → X i ≠ B → 0 < (sg (X t) A B (X i) : ℝ) * -(f t + g t * a - b))
    (hU : ∀ D, cd D ≠ 0 → D ≠ A → D ≠ B → 0 < (sg (X t) A B D : ℝ) * far a b D ∨
      ((pr D = A ∨ pr D = B) ∧ 0 < (sg (X t) A B D : ℝ) * near a b D)) :
    ∀ᶠ x in small, PtOK k (X t) A B x := by
  have hT : rowT k t (0, 0) 0 ≠ 0 := by
    simp only [rowT]; split_ifs <;> simp
  have d : rowT k t (0, 0) 0 * (R (0, 0) 1 * S (0, 0) 2 - R (0, 0) 2 * S (0, 0) 1)
      - rowT k t (0, 0) 1 * (R (0, 0) 0 * S (0, 0) 2 - R (0, 0) 2 * S (0, 0) 0)
      + rowT k t (0, 0) 2 * (R (0, 0) 0 * S (0, 0) 1 - R (0, 0) 1 * S (0, 0) 0) ≠ 0 := by
    rw [hR, hS]; simpa using ⟨hT, hDet⟩
  have eT : ev (rowT k t (0, 0)) (mu k t a b) a b = 0 := by
    simp only [rowT, mu, ev]
    split_ifs
    · simp only [Matrix.cons_val]; ring
    · simp
  have eR' : ev (R (0, 0)) (mu k t a b) a b = 0 := by simp only [ev, hR] at eR ⊢; linarith
  have eS' : ev (S (0, 0)) (mu k t a b) a b = 0 := by simp only [ev, hS] at eS ⊢; linarith
  obtain ⟨h1, h2⟩ := perturb' (rowT_cont k t) cR cS d eT eR' eS'
  -- a plane with the right sign in the limit
  have key : ∀ (D : Pl) (Φ : ℝ × ℝ → Fin 4 → ℝ) (m : ℝ × ℝ → ℝ), ContinuousAt Φ (0, 0) →
      0 < (sg (X t) A B D : ℝ) * ev (Φ (0, 0)) (mu k t a b) a b →
      (∀ x : ℝ × ℝ, 0 < x.1 → 0 < x.2 → 0 < m x) →
      (∀ x : ℝ × ℝ, 0 < x.1 → 0 < x.2 → ∀ p μ a b, Rel k t x p μ a b → h k x.1 x.2 A p = 0 → h k x.1 x.2 B p = 0 →
        h k x.1 x.2 D p = m x * ev (Φ x) μ a b) →
      ∀ᶠ x in small, ∀ p, On k x.1 x.2 (X t) A B p → Agree (h k x.1 x.2 D p) (sg (X t) A B D) := by
    intro D Φ m cΦ pos hm e
    have := h2 (fun x i => (sg (X t) A B D : ℝ) * Φ x i)
      (continuousAt_pi.2 fun i => continuousAt_const.mul (continuousAt_pi.1 cΦ i)) (by rw [ev_smul]; exact pos)
    filter_upwards [small_pos, this.filter_mono small_le] with x ⟨hε, hδ⟩ hx p ⟨p1, p2, p3⟩
    obtain ⟨μ, a, b, r⟩ := exists_rel p1
    obtain ⟨q1, q2⟩ := (hAB x hε hδ p _ _ _ r).1 ⟨p2, p3⟩
    rw [e x hε hδ p μ a b r p2 p3]
    have := hx μ a b r.2.2.2 q1 q2
    rw [ev_smul] at this
    exact (agree_of_pos this).mul (hm x hε hδ)
  have all : ∀ᶠ x in small, ∀ D, InPl k D → ∀ p, On k x.1 x.2 (X t) A B p →
      Agree (h k x.1 x.2 D p) (sg (X t) A B D) := by
    refine eventually_planes fun D hD => ?_
    by_cases h0 : D = X t ∨ D = A ∨ D = B
    · refine Eventually.of_forall fun x p ⟨p1, p2, p3⟩ => ?_
      rw [sg_self _ _ _ _ h0]
      rcases h0 with rfl | rfl | rfl
      · rw [p1]; exact agree_zero
      · rw [p2]; exact agree_zero
      · rw [p3]; exact agree_zero
    simp only [not_or] at h0
    obtain ⟨n1, n2, n3⟩ := h0
    by_cases hc : cd D = 0
    · obtain ⟨i, rfl⟩ : ∃ i, D = X i := by cases D <;> simp [cd] at hc ⊢
      obtain ⟨i1, i2⟩ := hD
      rcases lt_trichotomy i t with hi | rfl | hi
      · refine key (X i) (rowX t i) (fun x => x.1 * x.2 ^ (i - 1)) (rowX_cont t i) ?_
          (fun x h1 h2 => by positivity) (fun x _ _ p μ a b r _ _ => r.hX i1 hi htk)
        have := hlt i i1 hi n2 n3
        simpa [ev, rowX, zero_pow_sub hi, add_comm, sub_eq_add_neg, add_assoc, add_left_comm] using this
      · exact absurd rfl n1
      · have hk : t < k := by omega
        refine key (X i) (rowL k t i) (fun x => x.1 * x.2 ^ (t - 1)) (rowL_cont k t i) ?_
          (fun x h1 h2 => by positivity) (fun x _ _ p μ a b r _ _ => r.hXL ht hi)
        have := hgt hk i hi i2 n2 n3
        have e : ev (rowL k t i (0, 0)) (mu k t a b) a b = -(f t + g t * a - b) := by
          simp only [ev, rowL, mu, hk, ite_true, zero_pow_sub hi]
          split_ifs <;> simp
        rwa [e]
    · rcases hU D hc n2 n3 with h3 | ⟨hpr, h3⟩
      · refine key D (rowD t D) (fun _ => 1) (rowD_cont t D) ?_ (fun _ _ _ => one_pos)
          (fun x _ _ p μ a b r _ _ => by rw [one_mul]; exact r.hD hc)
        have e : ev (rowD t D (0, 0)) (mu k t a b) a b = far a b D := by
          cases D <;> simp [ev, rowD, far, rowY1, rowY2, rowZ1, rowZ2, rowP1, rowP2, cd] at hc ⊢ <;> ring
        rwa [e]
      · have hz : ∀ x : ℝ × ℝ, ∀ p, h k x.1 x.2 A p = 0 → h k x.1 x.2 B p = 0 → h k x.1 x.2 (pr D) p = 0 := by
          intro x p h1 h2
          rcases hpr with h | h <;> rw [h] <;> assumption
        have two : ∀ (s : ℝ) (_ : ev (rowN t D (0, 0)) (mu k t a b) a b = s * near a b D) (_ : s = 1 ∨ s = -1)
            (_ : ∀ x : ℝ × ℝ, ∀ p μ a b, Rel k t x p μ a b → h k x.1 x.2 (pr D) p = 0 →
              h k x.1 x.2 D p = x.1 * (s * ev (rowN t D x) μ a b)),
            ∀ᶠ x in small, ∀ p, On k x.1 x.2 (X t) A B p → Agree (h k x.1 x.2 D p) (sg (X t) A B D) := by
          intro s e1 hs e2
          refine key D (fun x i => s * rowN t D x i) (fun x => x.1)
            (continuousAt_pi.2 fun i => continuousAt_const.mul (continuousAt_pi.1 (rowN_cont t D) i)) ?_ (fun _ h _ => h)
            (fun x _ _ p μ a b r p2 p3 => by rw [e2 x p μ a b r (hz x p p2 p3), ev_smul])
          rw [ev_smul, e1]
          rcases hs with rfl | rfl
          · simpa using h3
          · simpa using h3
        cases D
        · exact absurd rfl hc
        · refine two 1 ?_ (Or.inl rfl) fun x p μ a b r h0 => ?_
          · simp [ev, rowN, near, rowY1']; ring
          · rw [r.hY1', show h k x.1 x.2 Y2 p = 0 from h0]; simp [rowN]
        · refine two (-1) ?_ (Or.inr rfl) fun x p μ a b r h0 => ?_
          · simp [ev, rowN, near, rowY1']; ring
          · have := r.hY1'
            rw [show h k x.1 x.2 Y1 p = 0 from h0] at this
            simp only [rowN]; linarith
        · refine two 1 ?_ (Or.inl rfl) fun x p μ a b r h0 => ?_
          · simp [ev, rowN, near, rowZ1']; ring
          · rw [r.hZ1', show h k x.1 x.2 Z2 p = 0 from h0]; simp [rowN]
        · refine two (-1) ?_ (Or.inr rfl) fun x p μ a b r h0 => ?_
          · simp [ev, rowN, near, rowZ1']; ring
          · have := r.hZ1'
            rw [show h k x.1 x.2 Z1 p = 0 from h0] at this
            simp only [rowN]; linarith
        · refine two 1 ?_ (Or.inl rfl) fun x p μ a b r h0 => ?_
          · simp [ev, rowN, near, rowP1']; ring
          · rw [r.hP1', show h k x.1 x.2 P2 p = 0 from h0]; simp [rowN]
        · refine two (-1) ?_ (Or.inr rfl) fun x p μ a b r h0 => ?_
          · simp [ev, rowN, near, rowP1']; ring
          · have := r.hP1'
            rw [show h k x.1 x.2 P1 p = 0 from h0] at this
            simp only [rowN]; linarith
  filter_upwards [small_pos, h1.filter_mono small_le, all] with x ⟨hε, hδ⟩ ⟨μ, a, b, ⟨e1, e2⟩, u⟩ h3
  refine ⟨?_, fun p hp D hD => h3 D hD p hp⟩
  obtain ⟨p, r⟩ := rel_exists e1
  have hp := (hAB x hε hδ p _ _ _ r).2 e2
  refine ⟨p, ⟨r.on, hp⟩, ?_⟩
  rintro q ⟨q1, q2⟩
  obtain ⟨μ', a', b', r'⟩ := exists_rel q1
  obtain ⟨v1, v2⟩ := (hAB x hε hδ q _ _ _ r').1 q2
  obtain ⟨rfl, rfl, rfl⟩ := u _ _ _ r'.2.2.2 v1 v2
  ext i
  fin_cases i
  · exact r'.1.trans r.1.symm
  · exact r'.2.1.trans r.2.1.symm
  · exact r'.2.2.1.trans r.2.2.1.symm

end PairwiseAdjacentFaces.EvenRule
