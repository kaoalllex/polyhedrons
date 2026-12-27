import PairwiseAdjacentFaces.EvenRule
import PairwiseAdjacentFaces.Perturb

/-!
# The even rule: signs of the sheets at the corners

On the sheet `t` let `μ = v_t` (and `μ = 0` for `t = k`). With the unknowns `μ, a = LY, b = LZ` the planes of a
corner on the sheet `t` and on earlier sheets or planes of other bundles become three equations that have
a regular limit for `ε, δ → 0`. So the signs for small `ε, δ` are the signs at the limit.
-/

open Filter Topology

namespace PairwiseAdjacentFaces.EvenRule

open Pl

/-- "for all small enough `ε > 0` and `δ > 0`", independently of each other -/
def small : Filter (ℝ × ℝ) := 𝓝[>] 0 ×ˢ 𝓝[>] 0

theorem small_le : small ≤ 𝓝 ((0, 0) : ℝ × ℝ) := by
  rw [nhds_prod_eq]
  exact prod_mono nhdsWithin_le_nhds nhdsWithin_le_nhds

theorem small_pos : ∀ᶠ x in small, 0 < x.1 ∧ 0 < x.2 :=
  (eventually_mem_nhdsWithin (a := (0 : ℝ)) (s := Set.Ioi 0)).prod_mk
    (eventually_mem_nhdsWithin (a := (0 : ℝ)) (s := Set.Ioi 0))

/-! ### The functions of the planes in coordinates -/

theorem LY_apply (p : Space) : LY p = p 0 := rfl
theorem LZ_apply (p : Space) : LZ p = p 1 := rfl
theorem LP_apply (p : Space) : LP p = p 2 := rfl
theorem LX_apply (p : Space) : LX p = 1 - p 0 - p 1 - p 2 := by
  simp [LX, LY_apply, LZ_apply, LP_apply]

theorem v_apply (i : ℕ) (A B C : Space →ᵃ[ℝ] ℝ) (p : Space) :
    v i A B C p = (f i + g i) * A p - (1 - f i) * B p + f i * C p := by
  simp [v]

theorem h_X_lt {k i : ℕ} (hi : i < k) (ε δ : ℝ) (p : Space) :
    h k ε δ (X i) p = LX p + ε * δ ^ (i - 1) * v i LY LZ LP p := by simp [h, hi]

theorem h_X_last {k i : ℕ} (hi : ¬ i < k) (ε δ : ℝ) (p : Space) : h k ε δ (X i) p = LX p := by
  simp [h, hi]

/-! ### The rows -/

section Rows

variable (k t s : ℕ) (x : ℝ × ℝ)

noncomputable def rowT : Fin 4 → ℝ :=
  if t < k then ![f t * (x.1 * x.2 ^ (t - 1)) - 1, g t, -1, f t] else ![1, 0, 0, 0]
noncomputable def rowX : Fin 4 → ℝ := ![f s * (x.1 * x.2 ^ (t - 1)) - x.2 ^ (t - s), g s, -1, f s]
noncomputable def rowY1 : Fin 4 → ℝ := ![x.1 * (-((f 1 + g 1) * (x.1 * x.2 ^ (t - 1))) - (1 - f 1) * (x.1 * x.2 ^ (t - 1))),
  1 + x.1 * (1 - f 1), x.1 * ((1 - f 1) + f 1), -(x.1 * (1 - f 1))]
noncomputable def rowY1' : Fin 4 → ℝ := ![-((f 1 + g 1) * (x.1 * x.2 ^ (t - 1))) - (1 - f 1) * (x.1 * x.2 ^ (t - 1)),
  1 - f 1, (1 - f 1) + f 1, -(1 - f 1)]
noncomputable def rowY2 : Fin 4 → ℝ := ![0, 1, 0, 0]
noncomputable def rowZ1 : Fin 4 → ℝ := ![x.1 * ((f 1 + g 1) * (x.1 * x.2 ^ (t - 1)) + (1 - f 1) * (x.1 * x.2 ^ (t - 1))),
  x.1 * (f 1 - (f 1 + g 1)), 1 - x.1 * (f 1 + g 1), x.1 * (f 1 + g 1)]
noncomputable def rowZ1' : Fin 4 → ℝ := ![(f 1 + g 1) * (x.1 * x.2 ^ (t - 1)) + (1 - f 1) * (x.1 * x.2 ^ (t - 1)),
  f 1 - (f 1 + g 1), -(f 1 + g 1), f 1 + g 1]
noncomputable def rowZ2 : Fin 4 → ℝ := ![0, 0, 1, 0]
noncomputable def rowP1 : Fin 4 → ℝ := ![x.1 * x.2 ^ (t - 1) - x.1 * (f 1 * (x.1 * x.2 ^ (t - 1))),
  -1 - x.1 * (1 - f 1), -1 + x.1 * (f 1 + g 1), 1]
noncomputable def rowP1' : Fin 4 → ℝ := ![-(f 1 * (x.1 * x.2 ^ (t - 1))), -(1 - f 1), f 1 + g 1, 0]
noncomputable def rowP2 : Fin 4 → ℝ := ![x.1 * x.2 ^ (t - 1), -1, -1, 1]

/-- `μ, a, b` belong to the point `p` of the sheet `t`. -/
def Rel (p : Space) (μ a b : ℝ) : Prop :=
  p 0 = a ∧ p 1 = b ∧ p 2 = 1 + x.1 * x.2 ^ (t - 1) * μ - a - b ∧ ev (rowT k t x) μ a b = 0

end Rows

macro "row_cont" : tactic =>
  `(tactic| (refine continuousAt_pi.2 fun i => ?_
             fin_cases i <;> simp <;> fun_prop))

section Rel

variable {k t : ℕ} {x : ℝ × ℝ} {p : Space} {μ a b : ℝ}

theorem Rel.hLX (r : Rel k t x p μ a b) : LX p = -(x.1 * x.2 ^ (t - 1) * μ) := by
  obtain ⟨r0, r1, r2, -⟩ := r
  rw [LX_apply, r0, r1, r2]; ring

theorem Rel.on (r : Rel k t x p μ a b) : h k x.1 x.2 (X t) p = 0 := by
  have hL := r.hLX
  obtain ⟨r0, r1, r2, r3⟩ := r
  by_cases ht : t < k
  · rw [h_X_lt ht, hL, v_apply, LY_apply, LZ_apply, LP_apply, r0, r1, r2]
    simp only [rowT, ht, ite_true, ev, Matrix.cons_val] at r3
    linear_combination x.1 * x.2 ^ (t - 1) * r3
  · rw [h_X_last ht, hL]
    simp only [rowT, ht, ite_false, ev, Matrix.cons_val] at r3
    have : μ = 0 := by linarith
    simp [this]

theorem exists_rel (hp : h k x.1 x.2 (X t) p = 0) : ∃ μ a b, Rel k t x p μ a b := by
  by_cases ht : t < k
  · rw [h_X_lt ht, v_apply, LX_apply, LY_apply, LZ_apply, LP_apply] at hp
    refine ⟨(f t + g t) * p 0 - (1 - f t) * p 1 + f t * p 2, p 0, p 1, rfl, rfl, by linarith, ?_⟩
    simp only [rowT, ht, ite_true, ev, Matrix.cons_val]
    linear_combination f t * hp
  · rw [h_X_last ht, LX_apply] at hp
    refine ⟨0, p 0, p 1, rfl, rfl, by linarith, ?_⟩
    simp [rowT, ht, ev]

theorem rel_exists (r : ev (rowT k t x) μ a b = 0) : ∃ p, Rel k t x p μ a b :=
  ⟨!₂[a, b, 1 + x.1 * x.2 ^ (t - 1) * μ - a - b], by simp, by simp, by simp, r⟩

theorem Rel.hX (r : Rel k t x p μ a b) {s : ℕ} (hs : 1 ≤ s) (hst : s < t) (htk : t ≤ k) :
    h k x.1 x.2 (X s) p = x.1 * x.2 ^ (s - 1) * ev (rowX t s x) μ a b := by
  have hL := r.hLX
  obtain ⟨r0, r1, r2, r3⟩ := r
  have e : x.2 ^ (t - 1) = x.2 ^ (s - 1) * x.2 ^ (t - s) := by rw [← pow_add]; congr 1; omega
  rw [h_X_lt (by omega), hL, v_apply, LY_apply, LZ_apply, LP_apply, r0, r1, r2]
  simp only [rowX, ev, Matrix.cons_val]
  rw [e]; ring

theorem Rel.hY2 (r : Rel k t x p μ a b) : h k x.1 x.2 Y2 p = ev rowY2 μ a b := by
  simp [h, LY_apply, r.1, rowY2, ev]
theorem Rel.hZ2 (r : Rel k t x p μ a b) : h k x.1 x.2 Z2 p = ev rowZ2 μ a b := by
  simp [h, LZ_apply, r.2.1, rowZ2, ev]
theorem Rel.hP2 (r : Rel k t x p μ a b) : h k x.1 x.2 P2 p = ev (rowP2 t x) μ a b := by
  simp only [h, LP_apply, r.2.2.1, rowP2, ev, Matrix.cons_val]; ring
theorem Rel.hY1' (r : Rel k t x p μ a b) :
    h k x.1 x.2 Y1 p = h k x.1 x.2 Y2 p + x.1 * ev (rowY1' t x) μ a b := by
  have hL := r.hLX
  obtain ⟨r0, r1, r2, r3⟩ := r
  simp only [h, FunLike.coe_add, FunLike.coe_smul, Pi.add_apply, Pi.smul_apply, smul_eq_mul, v_apply, hL,
    LY_apply, LZ_apply, LP_apply, r0, r1, r2, rowY1', ev, Matrix.cons_val]
  ring
theorem Rel.hP1' (r : Rel k t x p μ a b) :
    h k x.1 x.2 P1 p = h k x.1 x.2 P2 p + x.1 * ev (rowP1' t x) μ a b := by
  have hL := r.hLX
  obtain ⟨r0, r1, r2, r3⟩ := r
  simp only [h, FunLike.coe_add, FunLike.coe_smul, Pi.add_apply, Pi.smul_apply, smul_eq_mul, v_apply, hL,
    LY_apply, LZ_apply, LP_apply, r0, r1, r2, rowP1', ev, Matrix.cons_val]
  ring
theorem Rel.hY1 (r : Rel k t x p μ a b) : h k x.1 x.2 Y1 p = ev (rowY1 t x) μ a b := by
  rw [r.hY1', r.hY2]; simp only [rowY1, rowY1', rowY2, ev, Matrix.cons_val]; ring
theorem Rel.hP1 (r : Rel k t x p μ a b) : h k x.1 x.2 P1 p = ev (rowP1 t x) μ a b := by
  rw [r.hP1', r.hP2]; simp only [rowP1, rowP1', rowP2, ev, Matrix.cons_val]; ring
theorem Rel.hZ1' (r : Rel k t x p μ a b) :
    h k x.1 x.2 Z1 p = h k x.1 x.2 Z2 p + x.1 * ev (rowZ1' t x) μ a b := by
  have hL := r.hLX
  obtain ⟨r0, r1, r2, r3⟩ := r
  simp only [h, FunLike.coe_add, FunLike.coe_smul, Pi.add_apply, Pi.smul_apply, smul_eq_mul, v_apply, hL,
    LY_apply, LZ_apply, LP_apply, r0, r1, r2, rowZ1', ev, Matrix.cons_val]
  ring
theorem Rel.hZ1 (r : Rel k t x p μ a b) : h k x.1 x.2 Z1 p = ev (rowZ1 t x) μ a b := by
  have hL := r.hLX
  obtain ⟨r0, r1, r2, r3⟩ := r
  simp only [h, FunLike.coe_add, FunLike.coe_smul, Pi.add_apply, Pi.smul_apply, smul_eq_mul, v_apply, hL,
    LY_apply, LZ_apply, LP_apply, r0, r1, r2, rowZ1, ev, Matrix.cons_val]
  ring

end Rel

/-! ### One corner -/

theorem rowT_cont (k t : ℕ) : ContinuousAt (rowT k t) (0, 0) := by
  unfold rowT
  split_ifs
  · row_cont
  · exact continuousAt_const
theorem rowX_cont (t s : ℕ) : ContinuousAt (rowX t s) (0, 0) := by unfold rowX; row_cont
theorem rowY1_cont (t : ℕ) : ContinuousAt (rowY1 t) (0, 0) := by unfold rowY1; row_cont
theorem rowY1'_cont (t : ℕ) : ContinuousAt (rowY1' t) (0, 0) := by unfold rowY1'; row_cont
theorem rowZ1_cont (t : ℕ) : ContinuousAt (rowZ1 t) (0, 0) := by unfold rowZ1; row_cont
theorem rowZ1'_cont (t : ℕ) : ContinuousAt (rowZ1' t) (0, 0) := by unfold rowZ1'; row_cont
theorem rowP1_cont (t : ℕ) : ContinuousAt (rowP1 t) (0, 0) := by unfold rowP1; row_cont
theorem rowP1'_cont (t : ℕ) : ContinuousAt (rowP1' t) (0, 0) := by unfold rowP1'; row_cont
theorem rowP2_cont (t : ℕ) : ContinuousAt (rowP2 t) (0, 0) := by unfold rowP2; row_cont

/-- The three planes meet, and at every common point the sheets `i < t` with `Q i` are positive. -/
def CornerOK (k t : ℕ) (A B : Pl) (Q : ℕ → Prop) (x : ℝ × ℝ) : Prop :=
  (∃ p, On k x.1 x.2 (X t) A B p) ∧
    ∀ p, On k x.1 x.2 (X t) A B p → ∀ i, 1 ≤ i → i < t → Q i → 0 < h k x.1 x.2 (X i) p

/-- The signs at a corner from the limit `(a, b)`. -/
theorem corner {k t : ℕ} (htk : t ≤ k) {A B : Pl} {R S : ℝ × ℝ → Fin 4 → ℝ} {Q : ℕ → Prop} {a b : ℝ}
    (hAB : ∀ x : ℝ × ℝ, 0 < x.1 → 0 < x.2 → ∀ p μ a b, Rel k t x p μ a b →
      ((h k x.1 x.2 A p = 0 ∧ h k x.1 x.2 B p = 0) ↔ (ev (R x) μ a b = 0 ∧ ev (S x) μ a b = 0)))
    (cR : ContinuousAt R (0, 0)) (cS : ContinuousAt S (0, 0)) (hR : R (0, 0) 0 = 0) (hS : S (0, 0) 0 = 0)
    (hD : R (0, 0) 1 * S (0, 0) 2 - R (0, 0) 2 * S (0, 0) 1 ≠ 0)
    (eR : ev (R (0, 0)) 0 a b = 0) (eS : ev (S (0, 0)) 0 a b = 0)
    (pos : ∀ i, 1 ≤ i → i < t → Q i → 0 < f i + g i * a - b) :
    ∀ᶠ x in small, CornerOK k t A B Q x := by
  have hT : rowT k t (0, 0) 0 ≠ 0 := by
    simp only [rowT]; split_ifs <;> simp
  obtain ⟨h1, h2⟩ := perturb (rowT_cont k t) cR cS hT hR hS hD eR eS
  have h3 : ∀ᶠ x in small, ∀ i, i ∈ Finset.range t → 1 ≤ i → Q i → ∀ μ a b, ev (rowT k t x) μ a b = 0 →
      ev (R x) μ a b = 0 → ev (S x) μ a b = 0 → 0 < ev (rowX t i x) μ a b := by
    refine Filter.Eventually.filter_mono small_le ?_
    refine (Filter.eventually_all_finset _).2 fun i hi => ?_
    rw [Finset.mem_range] at hi
    by_cases hc : 1 ≤ i ∧ Q i
    · have z : (0 : ℝ) ^ (t - i) = 0 := zero_pow (by omega)
      refine (h2 (rowX t i) (rowX_cont t i) (by simp [rowX, z]) ?_).mono fun x hx _ _ => hx
      have := pos i hc.1 hi hc.2
      simp only [ev, rowX, Matrix.cons_val]
      linarith
    · exact Eventually.of_forall fun x h1 h2 => absurd ⟨h1, h2⟩ hc
  filter_upwards [small_pos, h1.filter_mono small_le, h3] with x ⟨hε, hδ⟩ ⟨μ, a, b, e1, e2⟩ h3
  constructor
  · obtain ⟨p, r⟩ := rel_exists e1
    exact ⟨p, r.on, (hAB x hε hδ p _ _ _ r).2 e2⟩
  · rintro p ⟨p1, p2⟩ i hi hit hQ
    obtain ⟨μ, a, b, r⟩ := exists_rel p1
    obtain ⟨q1, q2⟩ := (hAB x hε hδ p _ _ _ r).1 p2
    rw [r.hX hi hit htk]
    exact mul_pos (by positivity) (h3 i (Finset.mem_range.2 hit) hi hQ μ a b r.2.2.2 q1 q2)

end PairwiseAdjacentFaces.EvenRule
