import PairwiseAdjacentFaces.EvenRuleSigns

/-!
# The even rule: the kinds of corners on the sheets

For every kind of corner on a sheet of the large bundle: the three planes meet, and the earlier sheets that
do not belong to the corner are positive there, for all small enough `ε` and `δ`.
-/

open Filter Topology

namespace PairwiseAdjacentFaces.EvenRule

open Pl

theorem g_one : g 1 = -1 / 10 := by simp [g]
theorem f_one : f 1 = 9201 / 10000 := by rw [f, g_one]; norm_num

theorem g_lt {i j : ℕ} (hi : 1 ≤ i) (hij : i < j) : g i < g j := by
  have hj : j ≠ 1 := by omega
  have j2 : (2 : ℝ) ≤ j := by exact_mod_cast (by omega : 2 ≤ j)
  rcases eq_or_ne i 1 with rfl | h1
  · have : (1 : ℝ) / j ≤ 1 / 2 := one_div_le_one_div_of_le (by norm_num) j2
    rw [g_one, g, ite_eq_right hj]; linarith
  · have i0 : (0 : ℝ) < i := by exact_mod_cast hi
    have : (1 : ℝ) / j < 1 / i := one_div_lt_one_div_of_lt i0 (by exact_mod_cast hij)
    rw [g, g, ite_eq_right h1, ite_eq_right hj]; linarith

theorem g_ge {i : ℕ} (hi : 2 ≤ i) : 1 ≤ g i := by
  have h2 : g 2 = 1 := by norm_num [g]
  rcases hi.eq_or_lt with rfl | h
  · exact h2.ge
  · exact h2 ▸ (g_lt (by norm_num) h).le

theorem g_lt_top (i : ℕ) (hi : 1 ≤ i) : g i < 3 / 2 := by
  have i0 : (0 : ℝ) < i := by exact_mod_cast hi
  rw [g]; split_ifs
  · norm_num
  · have : (0 : ℝ) < 1 / i := by positivity
    linarith

theorem g_ge' {i : ℕ} (hi : 1 ≤ i) : -1 / 10 ≤ g i := by
  rcases hi.eq_or_lt with rfl | h
  · rw [g_one]
  · linarith [g_ge h]

/-- `f_i` lies between 0.6 and 0.93. -/
theorem f_bounds {i : ℕ} (hi : 1 ≤ i) : 3 / 5 < f i ∧ f i < 93 / 100 := by
  have h1 := g_ge' hi
  have h2 := g_lt_top i hi
  rw [f]
  constructor <;> nlinarith

/-- For `i ≥ 2`, `f_i` is at most 0.75. -/
theorem f_le {i : ℕ} (hi : 2 ≤ i) : f i ≤ 3 / 4 := by
  have h1 := g_ge hi
  have h2 := g_lt_top i (by omega)
  rw [f]; nlinarith

/-- An earlier line is positive on a later line where `a ≤ 0.17`. -/
theorem line_pos {i s : ℕ} (hi : 1 ≤ i) (his : i < s) {a b : ℝ} (h : f s + g s * a - b = 0)
    (ha : a ≤ 17 / 100) : 0 < f i + g i * a - b := by
  have h1 := g_lt hi his
  have h2 := g_lt_top i hi
  have h3 := g_lt_top s (by omega)
  have : 0 < (g s - g i) * (1 / 5 - (g i + g s) / 100 - a) := mul_pos (by linarith) (by linarith)
  have e : f i + g i * a - b = (g s - g i) * (1 / 5 - (g i + g s) / 100 - a) := by
    simp only [f] at h ⊢; linear_combination h
  rwa [e]

theorem Rel.hX_iff {k t : ℕ} {x : ℝ × ℝ} {p : Space} {μ a b : ℝ} (r : Rel k t x p μ a b) (h1 : 0 < x.1)
    (h2 : 0 < x.2) {s : ℕ} (hs : 1 ≤ s) (hst : s < t) (htk : t ≤ k) :
    h k x.1 x.2 (X s) p = 0 ↔ ev (rowX t s x) μ a b = 0 := by
  rw [r.hX hs hst htk]
  have : x.1 * x.2 ^ (s - 1) ≠ 0 := by positivity
  simp [this]

theorem zero_pow_sub {s t : ℕ} (h : s < t) : (0 : ℝ) ^ (t - s) = 0 := zero_pow (by omega)

/-- Three sheets, the first two of them neighbours. -/
theorem corner_XX {k s t : ℕ} (hs : 1 ≤ s) (hst : s + 1 < t) (htk : t ≤ k) :
    ∀ᶠ x in small, CornerOK k t (X s) (X (s + 1)) (fun i => i ≠ s ∧ i ≠ s + 1) x := by
  have hg := g_lt hs (Nat.lt_succ_self s)
  refine corner htk (R := rowX t s) (S := rowX t (s + 1))
    (a := 1 / 5 - (g s + g (s + 1)) / 100) (b := 9 / 10 - g s * g (s + 1) / 100) ?_
    (rowX_cont _ _) (rowX_cont _ _) ?_ ?_ ?_ ?_ ?_ ?_
  · intro x h1 h2 p μ a b r
    rw [r.hX_iff h1 h2 hs (by omega) htk, r.hX_iff h1 h2 (by omega) hst htk]
  · simp [rowX, zero_pow_sub (show s < t by omega)]
  · simp [rowX, zero_pow_sub hst]
  · simp only [rowX, Matrix.cons_val]; linarith
  · simp only [ev, rowX, Matrix.cons_val, f]; ring
  · simp only [ev, rowX, Matrix.cons_val, f]; ring
  · rintro i hi hit ⟨n1, n2⟩
    have e : f i + g i * (1 / 5 - (g s + g (s + 1)) / 100) - (9 / 10 - g s * g (s + 1) / 100) =
        (g i - g s) * (g i - g (s + 1)) / 100 := by simp only [f]; ring
    rw [e]
    rcases lt_or_gt_of_ne n1 with c | c
    · have h1 := g_lt hi c
      have := mul_pos_of_neg_of_neg (sub_neg.2 h1) (sub_neg.2 (h1.trans hg))
      linarith
    · have c' : s + 1 < i := by omega
      have h1 := g_lt (by omega) c'
      have := mul_pos (sub_pos.2 (hg.trans h1)) (sub_pos.2 h1)
      linarith

/-- Two neighbouring sheets and a sheet of another bundle. -/
theorem corner_XU {k s : ℕ} (hs : 1 ≤ s) (hsk : s + 1 ≤ k) {U : Pl}
    (hU : U ∈ [Y1, Y2, Z1, Z2, P1, P2]) :
    ∀ᶠ x in small, CornerOK k (s + 1) (X s) U (fun i => i < s) x := by
  have z : (0 : ℝ) ^ (s + 1 - s) = 0 := by simp
  have fb := f_bounds hs
  have gb := g_ge' hs
  have R0 : rowX (s + 1) s (0, 0) 0 = 0 := by simp [rowX]
  have hR : ∀ {S : ℝ × ℝ → Fin 4 → ℝ} {a b : ℝ},
      (∀ x : ℝ × ℝ, 0 < x.1 → 0 < x.2 → ∀ p μ a b, Rel k (s + 1) x p μ a b →
        (h k x.1 x.2 U p = 0 ↔ ev (S x) μ a b = 0)) →
      ContinuousAt S (0, 0) → S (0, 0) 0 = 0 → g s * S (0, 0) 2 + S (0, 0) 1 ≠ 0 →
      f s + g s * a - b = 0 → ev (S (0, 0)) 0 a b = 0 → (2 ≤ s → a ≤ 17 / 100) →
      ∀ᶠ x in small, CornerOK k (s + 1) (X s) U (fun i => i < s) x := by
    intro S a b hU cS S0 hD e1 e2 ha
    refine corner hsk (R := rowX (s + 1) s) (S := S) (a := a) (b := b) ?_ (rowX_cont _ _) cS R0 S0 ?_ ?_ e2 ?_
    · intro x h1 h2 p μ a b r
      rw [r.hX_iff h1 h2 hs (by omega) hsk, hU x h1 h2 p μ a b r]
    · simp only [rowX, Matrix.cons_val]
      intro hc; apply hD; linarith
    · simp only [ev, rowX, Matrix.cons_val]; linarith
    · intro i hi _ his
      exact line_pos hi his e1 (ha (by omega))
  have g0 : g s ≠ 0 := by
    rcases hs.eq_or_lt with rfl | h
    · rw [g_one]; norm_num
    · linarith [g_ge h]
  have g1 : g s + 1 ≠ 0 := by linarith
  -- the limit points on the three edge lines
  have aZ : 2 ≤ s → -f s / g s ≤ 17 / 100 := by
    intro h2
    have := g_ge h2
    rw [div_le_iff₀ (by linarith)]; linarith
  have aP : 2 ≤ s → (1 - f s) / (g s + 1) ≤ 17 / 100 := by
    intro h2
    have h3 := g_ge h2
    have h4 := g_lt_top s hs
    rw [div_le_iff₀ (by linarith)]
    simp only [f]; nlinarith [mul_nonneg (sub_nonneg.2 h3) (sub_nonneg.2 h4.le)]
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hU
  rcases hU with rfl | rfl | rfl | rfl | rfl | rfl
  · refine hR (a := 0) (b := f s) (fun x _ _ p μ a b r => by rw [r.hY1]) (rowY1_cont _) ?_ ?_ ?_ ?_ (fun _ => by norm_num) <;>
      simp [rowY1, ev]
  · refine hR (a := 0) (b := f s) (fun x _ _ p μ a b r => by rw [r.hY2]) continuousAt_const ?_ ?_ ?_ ?_ (fun _ => by norm_num) <;>
      simp [rowY2, ev]
  · refine hR (a := -f s / g s) (b := 0) (fun x _ _ p μ a b r => by rw [r.hZ1]) (rowZ1_cont _) ?_ ?_ ?_ ?_ aZ
    · simp [rowZ1]
    · simpa [rowZ1] using g0
    · field_simp; ring
    · simp [rowZ1, ev]
  · refine hR (a := -f s / g s) (b := 0) (fun x _ _ p μ a b r => by rw [r.hZ2]) continuousAt_const ?_ ?_ ?_ ?_ aZ
    · simp [rowZ2]
    · simpa [rowZ2] using g0
    · field_simp; ring
    · simp [rowZ2, ev]
  · refine hR (a := (1 - f s) / (g s + 1)) (b := 1 - (1 - f s) / (g s + 1)) (fun x _ _ p μ a b r => by rw [r.hP1])
      (rowP1_cont _) ?_ ?_ ?_ ?_ aP
    · simp [rowP1]
    · simp only [rowP1, Matrix.cons_val]; intro hc; apply g1; linarith
    · field_simp; ring
    · simp [rowP1, ev]; ring
  · refine hR (a := (1 - f s) / (g s + 1)) (b := 1 - (1 - f s) / (g s + 1)) (fun x _ _ p μ a b r => by rw [r.hP2])
      (rowP2_cont _) ?_ ?_ ?_ ?_ aP
    · simp [rowP2]
    · simp only [rowP2, Matrix.cons_val]; intro hc; apply g1; linarith
    · field_simp; ring
    · simp [rowP2, ev]; ring

/-- The first sheet, a later sheet and the plane `Z1`: the only corners with `a` near 9.2. -/
theorem corner_XZ {k t : ℕ} (ht : 2 ≤ t) (htk : t ≤ k) :
    ∀ᶠ x in small, CornerOK k t (X 1) Z1 (fun i => i ≠ 1) x := by
  refine corner htk (R := rowX t 1) (S := rowZ1 t) (a := 9201 / 1000) (b := 0) ?_
    (rowX_cont _ _) (rowZ1_cont _) ?_ ?_ ?_ ?_ ?_ ?_
  · intro x h1 h2 p μ a b r
    rw [r.hX_iff h1 h2 le_rfl (by omega) htk, r.hZ1]
  · simp [rowX, zero_pow_sub (show 1 < t by omega)]
  · simp [rowZ1]
  · simp [rowX, rowZ1, g_one]
  · simp only [ev, rowX, Matrix.cons_val, g_one, f_one]; norm_num
  · simp [ev, rowZ1]
  · intro i hi _ hi1
    have := g_ge (show 2 ≤ i by omega)
    have := (f_bounds hi).1
    linarith

/-- One sheet and two planes of other bundles. -/
theorem corner_UU {k t : ℕ} (htk : t ≤ k) {U V : Pl}
    (hU : (U, V) ∈ [(Y1, Z2), (Y1, Y2), (Z2, P1), (P1, Z1), (P1, P2)]) :
    ∀ᶠ x in small, CornerOK k t U V (fun _ => True) x := by
  simp only [List.mem_cons, List.not_mem_nil, or_false, Prod.mk.injEq] at hU
  rcases hU with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · refine corner htk (R := rowY1 t) (S := fun _ => rowZ2) (a := 0) (b := 0)
      (fun x _ _ p μ a b r => by rw [r.hY1, r.hZ2]) (rowY1_cont _) continuousAt_const ?_ ?_ ?_ ?_ ?_ ?_
    · simp [rowY1]
    · simp [rowZ2]
    · simp [rowY1, rowZ2]
    · simp [rowY1, ev]
    · simp [rowZ2, ev]
    · intro i hi _ _; linarith [(f_bounds hi).1]
  · refine corner htk (R := rowY1' t) (S := fun _ => rowY2) (a := 0) (b := 799 / 10000) ?_
      (rowY1'_cont _) continuousAt_const ?_ ?_ ?_ ?_ ?_ ?_
    · intro x h1 _ p μ a b r
      rw [r.hY1', r.hY2]
      constructor
      · rintro ⟨e1, e2⟩
        rw [e2, zero_add] at e1
        exact ⟨(mul_eq_zero.1 e1).resolve_left h1.ne', e2⟩
      · rintro ⟨e1, e2⟩; rw [e1, e2]; simp
    · simp [rowY1']
    · simp [rowY2]
    · simp [rowY1', rowY2]
    · simp [rowY1', ev, f_one]; norm_num
    · simp [rowY2, ev]
    · intro i hi _ _; linarith [(f_bounds hi).1]
  · refine corner htk (R := fun _ => rowZ2) (S := rowP1 t) (a := 1) (b := 0)
      (fun x _ _ p μ a b r => by rw [r.hZ2, r.hP1]) continuousAt_const (rowP1_cont _) ?_ ?_ ?_ ?_ ?_ ?_
    · simp [rowZ2]
    · simp [rowP1]
    · simp [rowP1, rowZ2]
    · simp [rowZ2, ev]
    · simp [rowP1, ev]
    · intro i hi _ _; linarith [(f_bounds hi).1, g_ge' hi]
  · refine corner htk (R := rowP1 t) (S := rowZ1 t) (a := 1) (b := 0)
      (fun x _ _ p μ a b r => by rw [r.hP1, r.hZ1]) (rowP1_cont _) (rowZ1_cont _) ?_ ?_ ?_ ?_ ?_ ?_
    · simp [rowP1]
    · simp [rowZ1]
    · simp [rowP1, rowZ1]
    · simp [rowP1, ev]
    · simp [rowZ1, ev]
    · intro i hi _ _; linarith [(f_bounds hi).1, g_ge' hi]
  · refine corner htk (R := rowP1' t) (S := rowP2 t) (a := 8201 / 9000) (b := 799 / 9000) ?_
      (rowP1'_cont _) (rowP2_cont _) ?_ ?_ ?_ ?_ ?_ ?_
    · intro x h1 _ p μ a b r
      rw [r.hP1', r.hP2]
      constructor
      · rintro ⟨e1, e2⟩
        rw [e2, zero_add] at e1
        exact ⟨(mul_eq_zero.1 e1).resolve_left h1.ne', e2⟩
      · rintro ⟨e1, e2⟩; rw [e1, e2]; simp
    · simp [rowP1']
    · simp [rowP2]
    · simp [rowP1', rowP2, f_one, g_one]; norm_num
    · simp [rowP1', ev, f_one, g_one]; norm_num
    · simp [rowP2, ev]; norm_num
    · intro i hi _ _; linarith [(f_bounds hi).1, g_ge' hi]

/-- The three corners that only the first sheet has. -/
theorem corner_one {k : ℕ} (hk : 1 ≤ k) {U V : Pl} (hU : (U, V) ∈ [(Y2, P2), (Y1, P2), (Z2, Z1)]) :
    ∀ᶠ x in small, CornerOK k 1 U V (fun _ => True) x := by
  simp only [List.mem_cons, List.not_mem_nil, or_false, Prod.mk.injEq] at hU
  rcases hU with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · refine corner hk (R := fun _ => rowY2) (S := rowP2 1) (a := 0) (b := 1)
      (fun x _ _ p μ a b r => by rw [r.hY2, r.hP2]) continuousAt_const (rowP2_cont _) ?_ ?_ ?_ ?_ ?_ (by omega)
    · simp [rowY2]
    · simp [rowP2]
    · simp [rowY2, rowP2]
    · simp [rowY2, ev]
    · simp [rowP2, ev]
  · refine corner hk (R := rowY1 1) (S := rowP2 1) (a := 0) (b := 1)
      (fun x _ _ p μ a b r => by rw [r.hY1, r.hP2]) (rowY1_cont _) (rowP2_cont _) ?_ ?_ ?_ ?_ ?_ (by omega)
    · simp [rowY1]
    · simp [rowP2]
    · simp [rowY1, rowP2]
    · simp [rowY1, ev]
    · simp [rowP2, ev]
  · refine corner hk (R := fun _ => rowZ2) (S := rowZ1' 1) (a := -8201 / 1000) (b := 0) ?_
      continuousAt_const (rowZ1'_cont _) ?_ ?_ ?_ ?_ ?_ (by omega)
    · intro x h1 _ p μ a b r
      rw [r.hZ1', r.hZ2]
      constructor
      · rintro ⟨e1, e2⟩
        rw [e1, zero_add] at e2
        exact ⟨e1, (mul_eq_zero.1 e2).resolve_left h1.ne'⟩
      · rintro ⟨e1, e2⟩; rw [e1, e2]; simp
    · simp [rowZ2]
    · simp [rowZ1']
    · simp [rowZ1', rowZ2, g_one]
    · simp [rowZ2, ev]
    · simp [rowZ1', ev, f_one, g_one]; norm_num

end PairwiseAdjacentFaces.EvenRule
