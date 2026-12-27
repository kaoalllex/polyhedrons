import PairwiseAdjacentFaces.EvenRuleGeometry

/-!
# The even rule: the points of the table that lie on a sheet
-/

open Filter Topology

namespace PairwiseAdjacentFaces.EvenRule

open Pl

/-! ### The table on sorted points -/

theorem sg_3 {s t : ℕ} (hst : s + 1 < t) {i : ℕ} (h1 : i ≠ t) (h2 : i ≠ s) (h3 : i ≠ s + 1) :
    sg (X t) (X s) (X (s + 1)) (X i) = if i < t then 1 else -1 := by
  have e : max3 t s (s + 1) = t := by simp only [max3]; omega
  simp [sg, cnt, cd, ix, sgCore, h1, h2, h3, e]

theorem sg_3U {s t : ℕ} {D : Pl} (hD : cd D ≠ 0) :
    sg (X t) (X s) (X (s + 1)) D = if cd D ≤ 4 then 1 else -1 := by
  cases D <;> simp [sg, cnt, cd, sgCore] at hD ⊢

theorem sg_2 {s t : ℕ} (hst : s < t) {U : Pl} (hU : cd U ≠ 0) {i : ℕ} (h1 : i ≠ t) (h2 : i ≠ s) :
    sg (X t) (X s) U (X i) = sgTwo (cd U) s t i := by
  cases U <;> simp [sg, cnt, cd, ix, sgCore, h1, h2, code, min3, max3] at hU ⊢ <;>
    simp [max_eq_left hst.le]

theorem sg_2U {s t : ℕ} (hst : s < t) {U D : Pl} (hU : cd U ≠ 0) (hD : cd D ≠ 0) (h : D ≠ U) :
    sg (X t) (X s) U D = sgTwoU (cd U) s (cd D) := by
  cases U <;> simp only [cd, ne_eq, not_true_eq_false, OfNat.ofNat_ne_zero, one_ne_zero, not_false_eq_true] at hU <;>
    cases D <;> simp [cd] at hD <;> first | exact absurd rfl h | simp [sg, cnt, cd, ix, sgCore, code, min3, max3, max_eq_left hst.le]

theorem sg_1 {t : ℕ} {U V : Pl} (hU : cd U ≠ 0) (hV : cd V ≠ 0) {i : ℕ} (h1 : i ≠ t) :
    sg (X t) U V (X i) = sgOne (code 0 (cd U) (cd V)) t i := by
  cases U <;> simp only [cd, ne_eq, not_true_eq_false, OfNat.ofNat_ne_zero, one_ne_zero, not_false_eq_true] at hU <;>
    cases V <;> simp [cd] at hV <;> simp [sg, cnt, cd, ix, sgCore, h1, max3]

theorem sg_1U {t : ℕ} {U V D : Pl} (hU : cd U ≠ 0) (hV : cd V ≠ 0) (hD : cd D ≠ 0) (h1 : D ≠ U) (h2 : D ≠ V) :
    sg (X t) U V D = sgOneU (code 0 (cd U) (cd V)) (cd D) := by
  cases U <;> simp only [cd, ne_eq, not_true_eq_false, OfNat.ofNat_ne_zero, one_ne_zero, not_false_eq_true] at hU <;>
    cases V <;> simp [cd] at hV <;> cases D <;> simp [cd] at hD <;>
      first | exact absurd rfl h1 | exact absurd rfl h2 | simp [sg, cnt, cd, sgCore]

/-! ### Three sheets -/

theorem v_diff {i s : ℕ} {a b : ℝ} (h : f s + g s * a - b = 0) :
    f i + g i * a - b = (g s - g i) * (1 / 5 - (g i + g s) / 100 - a) := by
  simp only [f] at h ⊢; linear_combination h

theorem kind_3 {k s t : ℕ} (hs : 1 ≤ s) (hst : s + 1 < t) (htk : t ≤ k) :
    ∀ᶠ x in small, PtOK k (X t) (X s) (X (s + 1)) x := by
  have hg := g_lt hs (Nat.lt_succ_self s)
  have gs := g_ge' hs
  have gs1 := g_ge (show 2 ≤ s + 1 by omega)
  have gt := g_lt_top s hs
  have gt1 := g_lt_top (s + 1) (by omega)
  have quad : ∀ i, f i + g i * (1 / 5 - (g s + g (s + 1)) / 100) - (9 / 10 - g s * g (s + 1) / 100) =
      (g i - g s) * (g i - g (s + 1)) / 100 := by intro i; simp only [f]; ring
  have above : ∀ i, s + 1 < i → 0 < (g i - g s) * (g i - g (s + 1)) / 100 := by
    intro i hi
    have h1 := g_lt (by omega) hi
    have := mul_pos (sub_pos.2 (hg.trans h1)) (sub_pos.2 h1)
    linarith
  refine corner2 (by omega) htk (R := rowX t s) (S := rowX t (s + 1))
    (a := 1 / 5 - (g s + g (s + 1)) / 100) (b := 9 / 10 - g s * g (s + 1) / 100) ?_
    (rowX_cont _ _) (rowX_cont _ _) ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_
  · intro x h1 h2 p μ a b r
    rw [r.hX_iff h1 h2 hs (by omega) htk, r.hX_iff h1 h2 (by omega) hst htk]
  · simp [rowX, zero_pow_sub (show s < t by omega)]
  · simp [rowX, zero_pow_sub hst]
  · simp only [rowX, Matrix.cons_val]; linarith
  · simp only [ev, rowX, Matrix.cons_val, f]; ring
  · simp only [ev, rowX, Matrix.cons_val, f]; ring
  · intro i hi hit n1 n2
    have n1 : i ≠ s := fun e => n1 (e ▸ rfl)
    have n2 : i ≠ s + 1 := fun e => n2 (e ▸ rfl)
    rw [sg_3 hst (by omega) n1 n2, quad]
    simp only [hit, ite_true, Int.cast_one, one_mul]
    rcases lt_or_gt_of_ne n1 with c | c
    · have h1 := g_lt hi c
      have := mul_pos_of_neg_of_neg (sub_neg.2 h1) (sub_neg.2 (h1.trans hg))
      linarith
    · exact above i (by omega)
  · intro _ i hi _ n1 n2
    rw [sg_3 hst (by omega) (fun e => n1 (e ▸ rfl)) (fun e => n2 (e ▸ rfl)), quad]
    simp only [show ¬ i < t by omega, ite_false]
    have := above t hst
    push_cast; linarith
  · intro D hD _ _
    left
    rw [sg_3U hD]
    have h1 : (g s + 1 / 10) * (3 / 2 - g (s + 1)) ≥ 0 := mul_nonneg (by linarith) (by linarith)
    have h2 : (3 / 2 - g s) * (g (s + 1) - 1) ≥ 0 := mul_nonneg (by linarith) (by linarith)
    have h3 : (g s + 1 / 10) * (g (s + 1) - 1) ≥ 0 := mul_nonneg (by linarith) (by linarith)
    cases D <;> simp [cd, far] at hD ⊢ <;> nlinarith

/-! ### Two neighbouring sheets and another plane -/

theorem near_Y {a b : ℝ} : near a b Y1 = 9201 / 10000 * b - 799 / 10000 * (1 - a - b) := by
  simp only [near, f_one]; ring
theorem near_Z {a b : ℝ} : near a b Z1 = 8201 / 10000 * (1 - a - b) + 9201 / 10000 * a := by
  simp only [near, f_one, g_one]; ring
theorem near_P {a b : ℝ} : near a b P1 = 8201 / 10000 * b - 799 / 10000 * a := by
  simp only [near, f_one, g_one]; ring
theorem near_two (a b : ℝ) : near a b Y2 = -near a b Y1 ∧ near a b Z2 = -near a b Z1 ∧ near a b P2 = -near a b P1 :=
  ⟨rfl, rfl, rfl⟩

theorem kind_2 {k s : ℕ} (hs : 1 ≤ s) (hsk : s + 1 ≤ k) {U : Pl} (hU : cd U ≠ 0) (h1 : s ≠ 1 ∨ (cd U ≠ 3 ∧ cd U ≠ 4)) :
    ∀ᶠ x in small, PtOK k (X (s + 1)) (X s) U x := by
  have fb := f_bounds hs
  have gb := g_ge' hs
  have gt := g_lt_top s hs
  have g1 : g s + 1 ≠ 0 := by linarith
  -- all kinds of `U` at once: the limit has `a ≤ 0.17`
  have hR : ∀ {a b : ℝ}, f s + g s * a - b = 0 → far a b U = 0 → a ≤ 17 / 100 →
      g s * rowD (s + 1) U (0, 0) 2 + rowD (s + 1) U (0, 0) 1 ≠ 0 →
      (∀ D, cd D ≠ 0 → D ≠ U → 0 < (sgTwoU (cd U) s (cd D) : ℝ) * far a b D ∨
        (pr D = U ∧ 0 < (sgTwoU (cd U) s (cd D) : ℝ) * near a b D)) →
      ∀ᶠ x in small, PtOK k (X (s + 1)) (X s) U x := by
    intro a b e1 e2 ha hD hF
    have s1 : ∀ i, i ≠ s + 1 → i ≠ s → sg (X (s + 1)) (X s) U (X i) = 1 := by
      intro i h2 h3
      rw [sg_2 (Nat.lt_succ_self s) hU h2 h3, sgTwo]
      rcases h1 with h | h
      · simp [h]
      · simp [h.1]
    refine corner2 (by omega) hsk (R := rowX (s + 1) s) (S := rowD (s + 1) U) (a := a) (b := b) ?_ (rowX_cont _ _)
      (rowD_cont _ _) (by simp [rowX]) ?_ ?_ ?_ ?_ ?_ ?_ ?_
    · intro x h1 h2 p μ a b r
      rw [r.hX_iff h1 h2 hs (by omega) hsk, r.hD hU]
    · cases U <;> simp [rowD, rowY1, rowY2, rowZ1, rowZ2, rowP1, rowP2]
    · simp only [rowX, Matrix.cons_val]
      intro hc; apply hD; linarith
    · simp only [ev, rowX, Matrix.cons_val]; linarith
    · refine Eq.trans ?_ e2
      cases U <;> simp [ev, rowD, far, rowY1, rowY2, rowZ1, rowZ2, rowP1, rowP2, cd] at hU ⊢ <;> ring
    · intro i hi his n1 _
      have n1 : i ≠ s := fun e => n1 (e ▸ rfl)
      rw [s1 i (by omega) n1, Int.cast_one, one_mul]
      exact line_pos hi (by omega) e1 ha
    · intro _ i hi _ _ _
      rw [s1 i (by omega) (by omega), Int.cast_one, one_mul, v_diff e1]
      have h2 := g_lt hs (Nat.lt_succ_self s)
      have h3 := g_lt_top (s + 1) (by omega)
      have : 0 < (g (s + 1) - g s) * (1 / 5 - (g (s + 1) + g s) / 100 - a) := mul_pos (by linarith) (by linarith)
      linarith
    · intro D hD n1 n2
      rw [sg_2U (Nat.lt_succ_self s) hU hD n2]
      rcases hF D hD n2 with h | ⟨h, h'⟩
      · exact Or.inl h
      · exact Or.inr ⟨Or.inr h, h'⟩
  have aZ : 2 ≤ s → -f s / g s < 0 := by
    intro h2
    have := g_ge h2
    rw [div_neg_iff]; right; constructor <;> linarith
  have aP : 0 < (1 - f s) / (g s + 1) ∧ (1 - f s) / (g s + 1) ≤ 17 / 100 := by
    refine ⟨div_pos (by linarith) (by linarith), ?_⟩
    rw [div_le_iff₀ (by linarith)]
    simp only [f]; nlinarith [mul_nonneg (sub_nonneg.2 gb) (sub_nonneg.2 gt.le)]
  cases U
  · exact absurd rfl hU
  · refine hR (a := 0) (b := f s) (by ring) rfl (by norm_num) (by simp [rowD, rowY1]) fun D hD n => ?_
    cases D <;> simp [cd, far, sgTwoU, pr, near_two, near_Y] at hD n ⊢ <;> linarith
  · refine hR (a := 0) (b := f s) (by ring) rfl (by norm_num) (by simp [rowD, rowY2]) fun D hD n => ?_
    cases D <;> simp [cd, far, sgTwoU, pr, near_two, near_Y] at hD n ⊢ <;> linarith
  · have h2 : 2 ≤ s := by simp [cd] at h1; omega
    have g2 := g_ge h2
    have := aZ h2
    have hc : -f s / g s ≥ -1 := by rw [ge_iff_le, le_div_iff₀ (by linarith)]; linarith
    refine hR (a := -f s / g s) (b := 0) (by field_simp; ring) rfl (by linarith) (by simp [rowD, rowZ1]; linarith) fun D hD n => ?_
    have h1 : s ≠ 1 := by omega
    cases D <;> simp [cd, far, sgTwoU, pr, near_two, near_Z, h1] at hD n ⊢ <;> linarith
  · have h2 : 2 ≤ s := by simp [cd] at h1; omega
    have g2 := g_ge h2
    have := aZ h2
    have hc : -f s / g s ≥ -1 := by rw [ge_iff_le, le_div_iff₀ (by linarith)]; linarith
    refine hR (a := -f s / g s) (b := 0) (by field_simp; ring) rfl (by linarith) (by simp [rowD, rowZ2]; linarith) fun D hD n => ?_
    cases D <;> simp [cd, far, sgTwoU, pr, near_two, near_Z] at hD n ⊢ <;> linarith
  · refine hR (a := (1 - f s) / (g s + 1)) (b := 1 - (1 - f s) / (g s + 1)) (by field_simp; ring) (by simp [far]) aP.2
      (by simp [rowD, rowP1]; intro hc; apply g1; linarith) fun D hD n => ?_
    cases D <;> simp [cd, far, sgTwoU, pr, near_two, near_P] at hD n ⊢ <;> linarith [aP.1, aP.2]
  · refine hR (a := (1 - f s) / (g s + 1)) (b := 1 - (1 - f s) / (g s + 1)) (by field_simp; ring) (by simp [far]) aP.2
      (by simp [rowD, rowP2]; intro hc; apply g1; linarith) fun D hD n => ?_
    cases D <;> simp [cd, far, sgTwoU, pr, near_two, near_P] at hD n ⊢ <;> linarith [aP.1, aP.2]

/-! ### The first sheet, a later sheet and `Z1` -/

theorem kind_2' {k t : ℕ} (ht : 2 ≤ t) (htk : t ≤ k) : ∀ᶠ x in small, PtOK k (X t) (X 1) Z1 x := by
  have s1 : ∀ i, i ≠ t → i ≠ 1 → sg (X t) (X 1) Z1 (X i) = if i < t then 1 else -1 := by
    intro i h2 h3
    rw [sg_2 (by omega) (by simp [cd]) h2 h3]; simp [sgTwo, cd]
  have vp : ∀ i, 2 ≤ i → 0 < f i + g i * (9201 / 1000) - 0 := by
    intro i hi
    have := g_ge hi
    have := (f_bounds (show 1 ≤ i by omega)).1
    linarith
  refine corner2 (by omega) htk (R := rowX t 1) (S := rowZ1 t) (a := 9201 / 1000) (b := 0) ?_
    (rowX_cont _ _) (rowZ1_cont _) ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_
  · intro x h1 h2 p μ a b r
    rw [r.hX_iff h1 h2 le_rfl (by omega) htk, r.hZ1]
  · simp [rowX, zero_pow_sub (show 1 < t by omega)]
  · simp [rowZ1]
  · simp [rowX, rowZ1, g_one]
  · simp only [ev, rowX, Matrix.cons_val, g_one, f_one]; norm_num
  · simp [ev, rowZ1]
  · intro i hi hit n1 _
    have n1 : i ≠ 1 := fun e => n1 (e ▸ rfl)
    rw [s1 i (by omega) n1]
    simpa [hit] using vp i (by omega)
  · intro _ i hi _ n1 _
    rw [s1 i (by omega) (fun e => n1 (e ▸ rfl))]
    simpa [show ¬ i < t by omega] using vp t ht
  · intro D hD n1 n2
    rw [sg_2U (by omega) (by simp [cd]) hD n2]
    cases D <;> simp [cd, far, sgTwoU, pr, near_two, near_Z] at hD n2 ⊢ <;> norm_num

/-! ### One sheet and two planes of other bundles -/

/-- The rows of two other planes and their common limit. -/
theorem kind_1 {k t : ℕ} (ht : 1 ≤ t) (htk : t ≤ k) {U V : Pl} {R S : ℝ × ℝ → Fin 4 → ℝ} {a b : ℝ} (hU : cd U ≠ 0) (hV : cd V ≠ 0)
    (hAB : ∀ x : ℝ × ℝ, 0 < x.1 → 0 < x.2 → ∀ p μ a b, Rel k t x p μ a b →
      ((h k x.1 x.2 U p = 0 ∧ h k x.1 x.2 V p = 0) ↔ (ev (R x) μ a b = 0 ∧ ev (S x) μ a b = 0)))
    (cR : ContinuousAt R (0, 0)) (cS : ContinuousAt S (0, 0)) (hR : R (0, 0) 0 = 0) (hS : S (0, 0) 0 = 0)
    (hDet : R (0, 0) 1 * S (0, 0) 2 - R (0, 0) 2 * S (0, 0) 1 ≠ 0)
    (eR : ev (R (0, 0)) 0 a b = 0) (eS : ev (S (0, 0)) 0 a b = 0)
    (hlt : ∀ i, 1 ≤ i → i < t → 0 < (sgOne (code 0 (cd U) (cd V)) t i : ℝ) * (f i + g i * a - b))
    (hgt : t < k → ∀ i, t < i → 0 < (sgOne (code 0 (cd U) (cd V)) t i : ℝ) * -(f t + g t * a - b))
    (hF : ∀ D, cd D ≠ 0 → D ≠ U → D ≠ V → 0 < (sgOneU (code 0 (cd U) (cd V)) (cd D) : ℝ) * far a b D ∨
      ((pr D = U ∨ pr D = V) ∧ 0 < (sgOneU (code 0 (cd U) (cd V)) (cd D) : ℝ) * near a b D)) :
    ∀ᶠ x in small, PtOK k (X t) U V x := by
  refine corner2 ht htk hAB cR cS hR hS hDet eR eS (fun i hi hit _ _ => ?_) (fun hk i hi _ _ _ => ?_) fun D hD n1 n2 => ?_
  · rw [sg_1 hU hV (by omega)]; exact hlt i hi hit
  · rw [sg_1 hU hV (by omega)]; exact hgt hk i hi
  · rw [sg_1U hU hV hD n1 n2]; exact hF D hD n1 n2

/-- closes the equations of the rows -/
macro "rows" : tactic => `(tactic| (
  simp only [ev, rowD, rowN, rowY1, rowY1', rowY2, rowZ1, rowZ1', rowZ2, rowP1, rowP1', rowP2, f_one, g_one, Matrix.cons_val]
  try norm_num))

/-- closes the signs of the other bundles -/
macro "others" : tactic => `(tactic| (
  intro D hD n1 n2
  cases D <;> simp [cd, far, sgOneU, code, min3, max3, pr, near_two, near_Y, near_Z, near_P] at hD n1 n2 ⊢ <;> norm_num))

theorem two_rows {k t : ℕ} {U V : Pl} (hU : cd U ≠ 0) (hV : cd V ≠ 0) (x : ℝ × ℝ) (p : Space) (μ a b : ℝ) (r : Rel k t x p μ a b) :
    (h k x.1 x.2 U p = 0 ∧ h k x.1 x.2 V p = 0) ↔ (ev (rowD t U x) μ a b = 0 ∧ ev (rowD t V x) μ a b = 0) := by
  rw [r.hD hU, r.hD hV]

theorem kind_Y1Z2 {k t : ℕ} (ht : 1 ≤ t) (htk : t ≤ k) : ∀ᶠ x in small, PtOK k (X t) Y1 Z2 x := by
  refine kind_1 ht htk (R := rowD t Y1) (S := rowD t Z2) (a := 0) (b := 0) (by simp [cd]) (by simp [cd])
    (fun x _ _ p μ a b r => two_rows (by simp [cd]) (by simp [cd]) x p μ a b r) (rowD_cont _ _) (rowD_cont _ _)
    (by rows) (by rows) (by rows) (by rows) (by rows) ?_ ?_ (by others)
  · intro i hi hit
    have := (f_bounds hi).1
    simp [sgOne, cd, code, min3, max3, hit]; linarith
  · intro _ i hi
    have := (f_bounds ht).1
    simp [sgOne, cd, code, min3, max3, show ¬ i < t by omega]; linarith

theorem kind_YP {k t : ℕ} (ht : 1 ≤ t) (htk : t ≤ k) {U V : Pl} (hUV : (U, V) ∈ [(Y1, P1), (Y1, P2), (Y2, P2)]) :
    ∀ᶠ x in small, PtOK k (X t) U V x := by
  have hc : cd U ≠ 0 ∧ cd V ≠ 0 ∧ (code 0 (cd U) (cd V) = 15 ∨ code 0 (cd U) (cd V) = 16 ∨ code 0 (cd U) (cd V) = 26) := by
    simp only [List.mem_cons, List.not_mem_nil, or_false, Prod.mk.injEq] at hUV
    rcases hUV with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> decide
  have s1 : ∀ i, sgOne (code 0 (cd U) (cd V)) t i = if i < t then -1 else 1 := by
    intro i; rcases hc.2.2 with h | h | h <;> rw [h] <;> simp [sgOne]
  have main : ∀ (_ : rowD t U (0, 0) 0 = 0) (_ : rowD t V (0, 0) 0 = 0)
      (_ : rowD t U (0, 0) 1 * rowD t V (0, 0) 2 - rowD t U (0, 0) 2 * rowD t V (0, 0) 1 ≠ 0)
      (_ : ev (rowD t U (0, 0)) 0 0 1 = 0) (_ : ev (rowD t V (0, 0)) 0 0 1 = 0)
      (_ : ∀ D, cd D ≠ 0 → D ≠ U → D ≠ V → 0 < (sgOneU (code 0 (cd U) (cd V)) (cd D) : ℝ) * far 0 1 D ∨
        ((pr D = U ∨ pr D = V) ∧ 0 < (sgOneU (code 0 (cd U) (cd V)) (cd D) : ℝ) * near 0 1 D)),
      ∀ᶠ x in small, PtOK k (X t) U V x := by
    intro a1 a2 a3 a4 a5 a6
    refine kind_1 ht htk (a := 0) (b := 1) hc.1 hc.2.1
      (fun x _ _ p μ a b r => two_rows hc.1 hc.2.1 x p μ a b r) (rowD_cont _ _) (rowD_cont _ _) a1 a2 a3 a4 a5 ?_ ?_ a6
    · intro i hi hit
      have := (f_bounds hi).2
      rw [s1]; simp [hit]; linarith
    · intro _ i hi
      have := (f_bounds ht).2
      rw [s1]; simp [show ¬ i < t by omega]; linarith
  simp only [List.mem_cons, List.not_mem_nil, or_false, Prod.mk.injEq] at hUV
  rcases hUV with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact main (by rows) (by rows) (by rows) (by rows) (by rows) (by others)
  · exact main (by rows) (by rows) (by rows) (by rows) (by rows) (by others)
  · exact main (by rows) (by rows) (by rows) (by rows) (by rows) (by others)

/-- The last sheet with `P1` and one of `Z1, Z2`. -/
theorem kind_ZP {k : ℕ} (hk : 1 ≤ k) {U : Pl} (hU : U = Z1 ∨ U = Z2) : ∀ᶠ x in small, PtOK k (X k) U P1 x := by
  have hl : ∀ i, 1 ≤ i → 0 < f i + g i * 1 - 0 := fun i hi => by linarith [(f_bounds hi).1, g_ge' hi]
  rcases hU with rfl | rfl
  · refine kind_1 hk le_rfl (R := rowD k Z1) (S := rowD k P1) (a := 1) (b := 0) (by simp [cd]) (by simp [cd])
      (fun x _ _ p μ a b r => two_rows (by simp [cd]) (by simp [cd]) x p μ a b r) (rowD_cont _ _) (rowD_cont _ _)
      (by rows) (by rows) (by rows) (by rows) (by rows) ?_ (fun h => absurd h (lt_irrefl _)) (by others)
    intro i hi _
    simpa [sgOne, cd, code, min3, max3] using hl i hi
  · refine kind_1 hk le_rfl (R := rowD k Z2) (S := rowD k P1) (a := 1) (b := 0) (by simp [cd]) (by simp [cd])
      (fun x _ _ p μ a b r => two_rows (by simp [cd]) (by simp [cd]) x p μ a b r) (rowD_cont _ _) (rowD_cont _ _)
      (by rows) (by rows) (by rows) (by rows) (by rows) ?_ (fun h => absurd h (lt_irrefl _)) (by others)
    intro i hi _
    simpa [sgOne, cd, code, min3, max3] using hl i hi

/-- Both planes of a bundle: the equation of the difference. -/
theorem both {k t : ℕ} {U V : Pl} (hUV : (U, V) ∈ [(Y1, Y2), (Z1, Z2), (P1, P2)]) (x : ℝ × ℝ) (hx : 0 < x.1) (p : Space) (μ a b : ℝ)
    (r : Rel k t x p μ a b) :
    (h k x.1 x.2 U p = 0 ∧ h k x.1 x.2 V p = 0) ↔ (ev (rowN t U x) μ a b = 0 ∧ ev (rowD t V x) μ a b = 0) := by
  have key : ∀ (_ : cd V ≠ 0) (_ : h k x.1 x.2 U p = h k x.1 x.2 V p + x.1 * ev (rowN t U x) μ a b),
      ((h k x.1 x.2 U p = 0 ∧ h k x.1 x.2 V p = 0) ↔ (ev (rowN t U x) μ a b = 0 ∧ ev (rowD t V x) μ a b = 0)) := by
    intro hV e
    rw [← r.hD hV]
    constructor
    · rintro ⟨e1, e2⟩
      rw [e, e2, zero_add] at e1
      exact ⟨(mul_eq_zero.1 e1).resolve_left hx.ne', e2⟩
    · rintro ⟨e1, e2⟩
      rw [e, e1, e2]; simp
  simp only [List.mem_cons, List.not_mem_nil, or_false, Prod.mk.injEq] at hUV
  rcases hUV with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact key (by simp [cd]) r.hY1'
  · exact key (by simp [cd]) r.hZ1'
  · exact key (by simp [cd]) r.hP1'

theorem kind_YY {k : ℕ} (hk : 1 ≤ k) : ∀ᶠ x in small, PtOK k (X k) Y1 Y2 x := by
  refine kind_1 hk le_rfl (R := rowN k Y1) (S := rowD k Y2) (a := 0) (b := 799 / 10000) (by simp [cd]) (by simp [cd])
    (fun x hx _ p μ a b r => both (by simp) x hx p μ a b r) (rowN_cont _ _) (rowD_cont _ _)
    (by rows) (by rows) (by rows) (by rows) (by rows) ?_ (fun h => absurd h (lt_irrefl _)) (by others)
  intro i hi _
  have := (f_bounds hi).1
  simp [sgOne, cd, code, min3, max3]; linarith

theorem kind_ZZ {k : ℕ} (hk : 1 ≤ k) : ∀ᶠ x in small, PtOK k (X 1) Z1 Z2 x := by
  refine kind_1 le_rfl hk (R := rowN 1 Z1) (S := rowD 1 Z2) (a := -8201 / 1000) (b := 0) (by simp [cd]) (by simp [cd])
    (fun x hx _ p μ a b r => both (by simp) x hx p μ a b r) (rowN_cont _ _) (rowD_cont _ _)
    (by rows) (by rows) (by rows) (by rows) (by rows) (fun i h1 h2 => by omega) ?_ (by others)
  intro _ i hi
  simp [sgOne, cd, code, min3, max3, f_one, g_one]; norm_num

theorem kind_PP {k t : ℕ} (hk : 1 ≤ k) (ht : t = 1 ∨ t = k) : ∀ᶠ x in small, PtOK k (X t) P1 P2 x := by
  refine kind_1 (by omega) (by omega) (R := rowN t P1) (S := rowD t P2) (a := 8201 / 9000) (b := 799 / 9000) (by simp [cd]) (by simp [cd])
    (fun x hx _ p μ a b r => both (by simp) x hx p μ a b r) (rowN_cont _ _) (rowD_cont _ _)
    (by rows) (by rows) (by rows) (by rows) (by rows) ?_ ?_ (by others)
  · intro i hi hit
    have := (f_bounds hi).1
    have := g_ge' hi
    simp [sgOne, cd, code, min3, max3, hit]; linarith
  · intro h i hi
    have ht : t = 1 := by omega
    subst ht
    simp [sgOne, cd, code, min3, max3, show ¬ i < 1 by omega, f_one, g_one]; norm_num

end PairwiseAdjacentFaces.EvenRule
