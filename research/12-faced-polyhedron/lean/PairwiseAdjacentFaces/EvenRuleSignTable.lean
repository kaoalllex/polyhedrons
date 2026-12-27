import PairwiseAdjacentFaces.EvenRuleKinds

/-!
# The even rule: the points without sheets, and the whole table
-/

open Filter Topology

namespace PairwiseAdjacentFaces.EvenRule

open Pl

/-- a plane in the coordinates `(LP, LY, LZ)` -/
noncomputable def rowG (k : ℕ) (D : Pl) (x : ℝ × ℝ) : Fin 4 → ℝ :=
  match D with
  | X i => if i < k then ![-1 + x.1 * x.2 ^ (i - 1) * f i, -1 + x.1 * x.2 ^ (i - 1) * (f i + g i),
      -1 - x.1 * x.2 ^ (i - 1) * (1 - f i), 1] else ![-1, -1, -1, 1]
  | Y1 => ![-(x.1 * ((f 1 + g 1) + (1 - f 1))), 1 - x.1 * (f 1 + g 1), x.1 * (f 1 - (f 1 + g 1)), x.1 * (f 1 + g 1)]
  | Y2 => ![0, 1, 0, 0]
  | Z1 => ![x.1 * ((f 1 + g 1) + (1 - f 1)), x.1 * ((1 - f 1) + f 1), 1 + x.1 * (1 - f 1), -(x.1 * (1 - f 1))]
  | Z2 => ![0, 0, 1, 0]
  | P1 => ![1 - x.1 * f 1, -(x.1 * ((1 - f 1) + f 1)), x.1 * ((f 1 + g 1) - f 1), x.1 * f 1]
  | P2 => ![1, 0, 0, 0]

/-- the difference of the two planes of a bundle, divided by `ε` -/
noncomputable def rowM : Pl → Fin 4 → ℝ
  | X _ => 0
  | Y1 | Y2 => ![-((f 1 + g 1) + (1 - f 1)), -(f 1 + g 1), f 1 - (f 1 + g 1), f 1 + g 1]
  | Z1 | Z2 => ![(f 1 + g 1) + (1 - f 1), (1 - f 1) + f 1, 1 - f 1, -(1 - f 1)]
  | P1 | P2 => ![-f 1, -((1 - f 1) + f 1), (f 1 + g 1) - f 1, f 1]

theorem rowG_cont (k : ℕ) (D : Pl) : ContinuousAt (rowG k D) (0, 0) := by
  cases D <;> unfold rowG
  · simp only; split_ifs
    · row_cont
    · exact continuousAt_const
  · row_cont
  · exact continuousAt_const
  · row_cont
  · exact continuousAt_const
  · row_cont
  · exact continuousAt_const

theorem h_rowG (k : ℕ) (D : Pl) (x : ℝ × ℝ) (p : Space) : h k x.1 x.2 D p = ev (rowG k D x) (p 2) (p 0) (p 1) := by
  cases D with
  | X i =>
    by_cases hi : i < k
    · rw [h_X_lt hi, v_apply, LX_apply, LY_apply, LZ_apply, LP_apply]
      simp only [rowG, hi, ite_true, ev, Matrix.cons_val]; ring
    · rw [h_X_last hi, LX_apply]
      simp only [rowG, hi, ite_false, ev, Matrix.cons_val]; ring
  | _ =>
    simp only [h, FunLike.coe_add, FunLike.coe_smul, Pi.add_apply, Pi.smul_apply, smul_eq_mul, v_apply, LX_apply,
      LY_apply, LZ_apply, LP_apply, rowG, ev, Matrix.cons_val]
    ring

theorem h_rowM (k : ℕ) {U V : Pl} (hUV : (U, V) ∈ [(Y1, Y2), (Z1, Z2), (P1, P2)]) (x : ℝ × ℝ) (p : Space) :
    h k x.1 x.2 U p = h k x.1 x.2 V p + x.1 * ev (rowM U) (p 2) (p 0) (p 1) := by
  simp only [List.mem_cons, List.not_mem_nil, or_false, Prod.mk.injEq] at hUV
  rcases hUV with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;>
  · simp only [h, FunLike.coe_add, FunLike.coe_smul, Pi.add_apply, Pi.smul_apply, smul_eq_mul, v_apply, LX_apply,
      LY_apply, LZ_apply, LP_apply, rowM, ev, Matrix.cons_val]
    ring

/-- the limit of a plane at `(c, a, b)` -/
noncomputable def far0 (c a b : ℝ) : Pl → ℝ
  | X _ => 1 - a - b - c
  | Y1 | Y2 => a
  | Z1 | Z2 => b
  | P1 | P2 => c

/-- the sign of a plane at a point of its partner, in the limit -/
noncomputable def near0 (c a b : ℝ) : Pl → ℝ
  | X _ => 0
  | Y1 => ev (rowM Y1) c a b
  | Y2 => -ev (rowM Y1) c a b
  | Z1 => ev (rowM Z1) c a b
  | Z2 => -ev (rowM Z1) c a b
  | P1 => ev (rowM P1) c a b
  | P2 => -ev (rowM P1) c a b

theorem corner0 {k : ℕ} {A B C : Pl} {T R S : ℝ × ℝ → Fin 4 → ℝ} {c a b : ℝ}
    (hAB : ∀ x : ℝ × ℝ, 0 < x.1 → ∀ p : Space, On k x.1 x.2 A B C p ↔
      (ev (T x) (p 2) (p 0) (p 1) = 0 ∧ ev (R x) (p 2) (p 0) (p 1) = 0 ∧ ev (S x) (p 2) (p 0) (p 1) = 0))
    (cT : ContinuousAt T (0, 0)) (cR : ContinuousAt R (0, 0)) (cS : ContinuousAt S (0, 0))
    (d : T (0, 0) 0 * (R (0, 0) 1 * S (0, 0) 2 - R (0, 0) 2 * S (0, 0) 1)
      - T (0, 0) 1 * (R (0, 0) 0 * S (0, 0) 2 - R (0, 0) 2 * S (0, 0) 0)
      + T (0, 0) 2 * (R (0, 0) 0 * S (0, 0) 1 - R (0, 0) 1 * S (0, 0) 0) ≠ 0)
    (eT : ev (T (0, 0)) c a b = 0) (eR : ev (R (0, 0)) c a b = 0) (eS : ev (S (0, 0)) c a b = 0)
    (hF : ∀ D, D ≠ A → D ≠ B → D ≠ C → 0 < (sg A B C D : ℝ) * far0 c a b D ∨
      ((pr D = A ∨ pr D = B ∨ pr D = C) ∧ 0 < (sg A B C D : ℝ) * near0 c a b D)) :
    ∀ᶠ x in small, PtOK k A B C x := by
  obtain ⟨h1, h2⟩ := perturb' cT cR cS d eT eR eS
  have key : ∀ (D : Pl) (Φ : ℝ × ℝ → Fin 4 → ℝ) (m : ℝ × ℝ → ℝ), ContinuousAt Φ (0, 0) →
      0 < (sg A B C D : ℝ) * ev (Φ (0, 0)) c a b → (∀ x : ℝ × ℝ, 0 < x.1 → 0 < m x) →
      (∀ x : ℝ × ℝ, 0 < x.1 → ∀ p, On k x.1 x.2 A B C p → h k x.1 x.2 D p = m x * ev (Φ x) (p 2) (p 0) (p 1)) →
      ∀ᶠ x in small, ∀ p, On k x.1 x.2 A B C p → Agree (h k x.1 x.2 D p) (sg A B C D) := by
    intro D Φ m cΦ pos hm e
    have := h2 (fun x i => (sg A B C D : ℝ) * Φ x i)
      (continuousAt_pi.2 fun i => continuousAt_const.mul (continuousAt_pi.1 cΦ i)) (by rw [ev_smul]; exact pos)
    filter_upwards [small_pos, this.filter_mono small_le] with x ⟨hε, hδ⟩ hx p hp
    obtain ⟨q1, q2, q3⟩ := (hAB x hε p).1 hp
    rw [e x hε p hp]
    have := hx _ _ _ q1 q2 q3
    rw [ev_smul] at this
    exact (agree_of_pos this).mul (hm x hε)
  have all : ∀ᶠ x in small, ∀ D, InPl k D → ∀ p, On k x.1 x.2 A B C p →
      Agree (h k x.1 x.2 D p) (sg A B C D) := by
    refine eventually_planes fun D hD => ?_
    by_cases h0 : D = A ∨ D = B ∨ D = C
    · refine Eventually.of_forall fun x p ⟨p1, p2, p3⟩ => ?_
      rw [sg_self _ _ _ _ h0]
      rcases h0 with rfl | rfl | rfl
      · rw [p1]; exact agree_zero
      · rw [p2]; exact agree_zero
      · rw [p3]; exact agree_zero
    simp only [not_or] at h0
    obtain ⟨n1, n2, n3⟩ := h0
    rcases hF D n1 n2 n3 with h3 | ⟨hpr, h3⟩
    · refine key D (rowG k D) (fun _ => 1) (rowG_cont k D) ?_ (fun _ _ => one_pos)
        (fun x _ p _ => by rw [one_mul]; exact h_rowG k D x p)
      have e : ev (rowG k D (0, 0)) c a b = far0 c a b D := by
        cases D
        · simp only [rowG, far0]; split_ifs <;> simp [ev] <;> ring
        all_goals simp [ev, rowG, far0]
      rwa [e]
    · have hz : ∀ x : ℝ × ℝ, ∀ p, On k x.1 x.2 A B C p → h k x.1 x.2 (pr D) p = 0 := by
        rintro x p ⟨h1, h2, h4⟩
        rcases hpr with h | h | h <;> rw [h] <;> assumption
      have one : ∀ U, (U, pr U) ∈ [(Y1, Y2), (Z1, Z2), (P1, P2)] → D = U → near0 c a b U = ev (rowM U) c a b →
          ∀ᶠ x in small, ∀ p, On k x.1 x.2 A B C p → Agree (h k x.1 x.2 D p) (sg A B C D) := by
        rintro U hU rfl e
        refine key D (fun _ => rowM D) (fun x => x.1) continuousAt_const (by rwa [← e]) (fun _ h => h) fun x _ p hp => ?_
        rw [h_rowM k hU, hz x p hp, zero_add]
      have two : ∀ U, (U, D) ∈ [(Y1, Y2), (Z1, Z2), (P1, P2)] → pr D = U → near0 c a b D = -ev (rowM U) c a b →
          ∀ᶠ x in small, ∀ p, On k x.1 x.2 A B C p → Agree (h k x.1 x.2 D p) (sg A B C D) := by
        rintro U hU hp' e
        refine key D (fun _ i => -1 * rowM U i) (fun x => x.1) continuousAt_const
          (by rw [ev_smul, neg_one_mul, ← e]; exact h3) (fun _ h => h) fun x _ p hp => ?_
        have h4 := h_rowM k hU x p
        have h5 := hz x p hp
        rw [hp'] at h5
        rw [h5] at h4
        rw [ev_smul]; linarith
      cases D
      · simp [near0] at h3
      · exact one Y1 (by simp [pr]) rfl rfl
      · exact two Y1 (by simp) rfl rfl
      · exact one Z1 (by simp [pr]) rfl rfl
      · exact two Z1 (by simp) rfl rfl
      · exact one P1 (by simp [pr]) rfl rfl
      · exact two P1 (by simp) rfl rfl
  filter_upwards [small_pos, h1.filter_mono small_le, all] with x ⟨hε, hδ⟩ ⟨c, a, b, e, u⟩ h3
  refine ⟨?_, fun p hp D hD => h3 D hD p hp⟩
  refine ⟨!₂[a, b, c], (hAB x hε _).2 (by simpa using e), fun q hq => ?_⟩
  obtain ⟨v1, v2, v3⟩ := (hAB x hε q).1 hq
  obtain ⟨u1, u2, u3⟩ := u _ _ _ v1 v2 v3
  ext i
  fin_cases i
  · simpa using u2
  · simpa using u3
  · simpa using u1

/-! ### The ten points without sheets -/

theorem three_rows (k : ℕ) (A B C : Pl) (x : ℝ × ℝ) (p : Space) : On k x.1 x.2 A B C p ↔
    (ev (rowG k A x) (p 2) (p 0) (p 1) = 0 ∧ ev (rowG k B x) (p 2) (p 0) (p 1) = 0 ∧ ev (rowG k C x) (p 2) (p 0) (p 1) = 0) := by
  simp only [On, h_rowG]

/-- both planes `U, V` of a bundle and a third plane `C` -/
theorem both_rows (k : ℕ) {U V : Pl} (hUV : (U, V) ∈ [(Y1, Y2), (Z1, Z2), (P1, P2)]) (C : Pl) (x : ℝ × ℝ) (hx : 0 < x.1) (p : Space) :
    On k x.1 x.2 U V C p ↔
    (ev (rowM U) (p 2) (p 0) (p 1) = 0 ∧ ev (rowG k V x) (p 2) (p 0) (p 1) = 0 ∧ ev (rowG k C x) (p 2) (p 0) (p 1) = 0) := by
  simp only [On]
  rw [h_rowM k hUV, ← h_rowG, ← h_rowG]
  constructor
  · rintro ⟨e1, e2, e3⟩
    rw [e2, zero_add] at e1
    exact ⟨(mul_eq_zero.1 e1).resolve_left hx.ne', e2, e3⟩
  · rintro ⟨e1, e2, e3⟩
    exact ⟨by rw [e1, e2]; simp, e2, e3⟩

macro "rows0" : tactic => `(tactic| (
  simp only [ev, rowG, rowM, f_one, g_one, Matrix.cons_val]
  try norm_num))

macro "others0" : tactic => `(tactic| (
  intro D n1 n2 n3
  cases D <;> simp [far0, near0, ev, rowM, f_one, g_one, sg, cnt, cd, ix, sgCore, sgZero, code, min3, max3, pr] at n1 n2 n3 ⊢ <;> try norm_num))

theorem kind_V (k : ℕ) {C : Pl} (hC : C = P1 ∨ C = P2) : ∀ᶠ x in small, PtOK k Y2 Z1 C x := by
  rcases hC with rfl | rfl
  · exact corner0 (c := 0) (a := 0) (b := 0) (fun x _ p => three_rows k _ _ _ x p) (rowG_cont _ _) (rowG_cont _ _) (rowG_cont _ _)
      (by rows0) (by rows0) (by rows0) (by rows0) (by others0)
  · exact corner0 (c := 0) (a := 0) (b := 0) (fun x _ p => three_rows k _ _ _ x p) (rowG_cont _ _) (rowG_cont _ _) (rowG_cont _ _)
      (by rows0) (by rows0) (by rows0) (by rows0) (by others0)

theorem kind_YYZ (k : ℕ) {C : Pl} (hC : C = Z1 ∨ C = Z2) : ∀ᶠ x in small, PtOK k Y1 Y2 C x := by
  rcases hC with rfl | rfl
  · exact corner0 (c := 8201 / 9000) (a := 0) (b := 0) (fun x hx p => both_rows k (by simp) _ x hx p) continuousAt_const
      (rowG_cont _ _) (rowG_cont _ _) (by rows0) (by rows0) (by rows0) (by rows0) (by others0)
  · exact corner0 (c := 8201 / 9000) (a := 0) (b := 0) (fun x hx p => both_rows k (by simp) _ x hx p) continuousAt_const
      (rowG_cont _ _) (rowG_cont _ _) (by rows0) (by rows0) (by rows0) (by rows0) (by others0)

theorem kind_YYP (k : ℕ) : ∀ᶠ x in small, PtOK k Y1 Y2 P1 x :=
  corner0 (c := 0) (a := 0) (b := -8201 / 1000) (fun x hx p => both_rows k (by simp) _ x hx p) continuousAt_const
    (rowG_cont _ _) (rowG_cont _ _) (by rows0) (by rows0) (by rows0) (by rows0) (by others0)

theorem kind_ZZY (k : ℕ) {C : Pl} (hC : C = Y1 ∨ C = Y2) : ∀ᶠ x in small, PtOK k Z1 Z2 C x := by
  rcases hC with rfl | rfl
  · exact corner0 (c := 799 / 9000) (a := 0) (b := 0) (fun x hx p => both_rows k (by simp) _ x hx p) continuousAt_const
      (rowG_cont _ _) (rowG_cont _ _) (by rows0) (by rows0) (by rows0) (by rows0) (by others0)
  · exact corner0 (c := 799 / 9000) (a := 0) (b := 0) (fun x hx p => both_rows k (by simp) _ x hx p) continuousAt_const
      (rowG_cont _ _) (rowG_cont _ _) (by rows0) (by rows0) (by rows0) (by rows0) (by others0)

theorem kind_ZZP (k : ℕ) : ∀ᶠ x in small, PtOK k Z1 Z2 P2 x :=
  corner0 (c := 0) (a := 799 / 10000) (b := 0) (fun x hx p => both_rows k (by simp) _ x hx p) continuousAt_const
    (rowG_cont _ _) (rowG_cont _ _) (by rows0) (by rows0) (by rows0) (by rows0) (by others0)

theorem kind_PPZ (k : ℕ) : ∀ᶠ x in small, PtOK k P1 P2 Z2 x :=
  corner0 (c := 0) (a := 9201 / 10000) (b := 0) (fun x hx p => both_rows k (by simp) _ x hx p) continuousAt_const
    (rowG_cont _ _) (rowG_cont _ _) (by rows0) (by rows0) (by rows0) (by rows0) (by others0)

theorem kind_PPY (k : ℕ) : ∀ᶠ x in small, PtOK k P1 P2 Y1 x :=
  corner0 (c := 0) (a := 0) (b := 9201 / 1000) (fun x hx p => both_rows k (by simp) _ x hx p) continuousAt_const
    (rowG_cont _ _) (rowG_cont _ _) (by rows0) (by rows0) (by rows0) (by rows0) (by others0)

/-! ### The whole table -/

/-- the order in which the planes of a point are sorted -/
def le' (A B : Pl) : Prop := cd A < cd B ∨ (cd A = cd B ∧ ix A ≤ ix B)

theorem sort3 {P : Pl → Pl → Pl → Prop} (h1 : ∀ A B C, P A B C → P B A C) (h2 : ∀ A B C, P A B C → P A C B)
    (H : ∀ A B C, le' A B → le' B C → P A B C) (A B C : Pl) : P A B C := by
  have tot : ∀ A B, le' A B ∨ le' B A := by intro A B; unfold le'; omega
  rcases tot A B with a | a <;> rcases tot B C with b | b <;> rcases tot A C with c | c
  · exact H _ _ _ a b
  · exact H _ _ _ a b
  · exact h2 _ _ _ (H _ _ _ c b)
  · exact h2 _ _ _ (h1 _ _ _ (H _ _ _ c a))
  · exact h1 _ _ _ (H _ _ _ a c)
  · exact h1 _ _ _ (h2 _ _ _ (H _ _ _ b c))
  · exact h1 _ _ _ (h2 _ _ _ (h1 _ _ _ (H _ _ _ b a)))
  · exact h1 _ _ _ (h2 _ _ _ (h1 _ _ _ (H _ _ _ b a)))

theorem isPt_3 {k s t u : ℕ} (h1 : s ≤ t) (h2 : t ≤ u) (h : isPt k (X s) (X t) (X u) = true) :
    1 ≤ s ∧ t = s + 1 ∧ t < u ∧ u ≤ k := by
  have e1 : max3 s t u = u := by simp only [max3]; omega
  have e2 : min3 s t u = s := by simp only [min3]; omega
  simp [isPt, cnt, cd, ix, e1, e2] at h
  omega

theorem isPt_2 {k s t : ℕ} {U : Pl} (hU : cd U ≠ 0) (h1 : s ≤ t) (h : isPt k (X s) (X t) U = true) :
    t ≤ k ∧ ((1 ≤ s ∧ t = s + 1 ∧ (s ≠ 1 ∨ (cd U ≠ 3 ∧ cd U ≠ 4))) ∨ (U = Z1 ∧ s = 1 ∧ 2 ≤ t)) := by
  have e1 : max3 s t 0 = t := by simp only [max3]; omega
  have e2 : min3 s t 0 = 0 := by simp only [min3]; omega
  cases U <;> simp [isPt, cnt, cd, ix, e1, e2, code] at hU h ⊢ <;> simp [min3, max3] at h <;> omega

theorem point_ok {k : ℕ} (hk : 1 ≤ k) (A B C : Pl) (h : isPt k A B C = true) : ∀ᶠ x in small, PtOK k A B C x := by
  revert h
  refine sort3 (P := fun A B C => isPt k A B C = true → ∀ᶠ x in small, PtOK k A B C x) ?_ ?_ ?_ A B C
  · intro A B C H h
    rw [isPt_swap] at h
    exact (H h).mono fun x hx => ptOK_swap.1 hx
  · intro A B C H h
    rw [isPt_swap'] at h
    exact (H h).mono fun x hx => ptOK_swap'.1 hx
  intro A B C hAB hBC h
  -- `A` first, second, third
  have r1 : ∀ {A B C : Pl}, (∀ᶠ x in small, PtOK k C A B x) → ∀ᶠ x in small, PtOK k A B C x := fun H =>
    H.mono fun x hx => ptOK_swap'.1 (ptOK_swap.1 hx)
  have r2 : ∀ {A B C : Pl}, (∀ᶠ x in small, PtOK k B A C x) → ∀ᶠ x in small, PtOK k A B C x := fun H =>
    H.mono fun x hx => ptOK_swap.1 hx
  have r3 : ∀ {A B C : Pl}, (∀ᶠ x in small, PtOK k B C A x) → ∀ᶠ x in small, PtOK k A B C x := fun H =>
    H.mono fun x hx => ptOK_swap.1 (ptOK_swap'.1 hx)
  by_cases cC : cd C = 0
  · obtain ⟨u, rfl⟩ : ∃ i, C = X i := by cases C <;> simp [cd] at cC ⊢
    obtain ⟨t, rfl⟩ : ∃ i, B = X i := by cases B <;> simp [cd, le'] at hBC ⊢
    obtain ⟨s, rfl⟩ : ∃ i, A = X i := by cases A <;> simp [cd, le'] at hAB ⊢
    obtain ⟨a1, rfl, a3, a4⟩ := isPt_3 (by simpa [le', cd, ix] using hAB) (by simpa [le', cd, ix] using hBC) h
    exact r1 (kind_3 a1 a3 a4)
  by_cases cB : cd B = 0
  · obtain ⟨t, rfl⟩ : ∃ i, B = X i := by cases B <;> simp [cd] at cB ⊢
    obtain ⟨s, rfl⟩ : ∃ i, A = X i := by cases A <;> simp [cd, le'] at hAB ⊢
    obtain ⟨a1, ⟨a2, rfl, a4⟩ | ⟨rfl, rfl, a4⟩⟩ := isPt_2 cC (by simpa [le', cd, ix] using hAB) h
    · exact r2 (kind_2 a2 a1 cC a4)
    · exact r2 (kind_2' a4 a1)
  by_cases cA : cd A = 0
  · obtain ⟨t, rfl⟩ : ∃ i, A = X i := by cases A <;> simp [cd] at cA ⊢
    cases B <;> simp [cd] at cB <;> cases C <;> simp [cd, le'] at cC hBC <;>
      simp [isPt, cnt, cd, ix, code, min3, max3] at h
    case Y1.Y2 => obtain ⟨-, a, rfl⟩ := h; exact kind_YY a
    case Y1.Z2 => exact kind_Y1Z2 h.2 h.1
    case Y1.P1 => exact kind_YP h.2 h.1 (by simp)
    case Y1.P2 => exact kind_YP h.2 h.1 (by simp)
    case Y2.P2 => exact kind_YP h.2.1 h.1 (by simp)
    case Z1.Z2 => obtain ⟨-, -, rfl⟩ := h; exact kind_ZZ hk
    case Z1.P1 => obtain ⟨-, -, rfl⟩ := h; exact kind_ZP hk (Or.inl rfl)
    case Z2.P1 => obtain ⟨-, -, rfl⟩ := h; exact kind_ZP hk (Or.inr rfl)
    case P1.P2 => exact kind_PP hk h.2.2.symm
  · cases A <;> simp [cd] at cA <;> cases B <;> simp [cd, le'] at cB hAB <;> cases C <;> simp [cd, le'] at cC hBC <;>
      simp [isPt, cnt, cd, ix, code, min3, max3] at h
    case Y1.Y2.Z1 => exact kind_YYZ k (Or.inl rfl)
    case Y1.Y2.Z2 => exact kind_YYZ k (Or.inr rfl)
    case Y1.Y2.P1 => exact kind_YYP k
    case Y1.Z1.Z2 => exact r3 (kind_ZZY k (Or.inl rfl))
    case Y1.P1.P2 => exact r3 (kind_PPY k)
    case Y2.Z1.Z2 => exact r3 (kind_ZZY k (Or.inr rfl))
    case Y2.Z1.P1 => exact kind_V k (Or.inl rfl)
    case Y2.Z1.P2 => exact kind_V k (Or.inr rfl)
    case Z1.Z2.P2 => exact kind_ZZP k
    case Z2.P1.P2 => exact r3 (kind_PPZ k)

/-- **The sign table is right** for all small enough `ε` and `δ`. -/
theorem table_ok {k : ℕ} (hk : 1 ≤ k) : ∀ᶠ x in small, ∀ A, InPl k A → ∀ B, InPl k B → ∀ C, InPl k C →
    isPt k A B C = true → PtOK k A B C x := by
  refine eventually_planes fun A _ => eventually_planes fun B _ => eventually_planes fun C _ => ?_
  exact eventually_imp_distrib_left.2 fun h => point_ok hk A B C h

end PairwiseAdjacentFaces.EvenRule
