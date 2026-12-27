import PairwiseAdjacentFaces.EvenRuleDelete
import PairwiseAdjacentFaces.EvenRuleSignTable

/-!
# The even rule: the tables do not change when two sheets are left out
-/

namespace PairwiseAdjacentFaces.EvenRule

open Pl

/-! ### Three neighbours of a contour -/

section Move

variable {k j z w s : ℕ} {F : Pl}

theorem en_ent {k m : ℕ} {F : Pl} (h : m < len k F) : en k F m = ent k F m := by simp [en, h]

theorem Shift.en_lo (S : Shift k j F z w s) {n : ℕ} (h : n < z) : Rl j F (en (k + 2) (up2 j F) n) (en k F n) := by
  have := S.zl; have := S.hl
  rw [en_ent (by omega), en_ent (by omega)]; exact S.lo n h

theorem Shift.en_hi (S : Shift k j F z w s) {n : ℕ} (h : w ≤ n + s) (h' : n < len k F + 2) :
    Rl j F (en (k + 2) (up2 j F) (n + s)) (en k F n) := by
  have := S.zl; have hl := S.hl; have := S.z2
  rcases Nat.lt_or_ge n (len k F) with h1 | h1
  · rw [en_ent (by omega), en_ent h1]; exact S.hi n h h1
  · obtain ⟨u, rfl⟩ : ∃ u, n = u + len k F := ⟨n - len k F, by omega⟩
    rw [show u + len k F + s = u + len (k + 2) (up2 j F) by omega, en_wrap (by omega), en_wrap (by omega)]
    exact S.en_lo (by omega)

theorem Rl.eq {j : ℕ} {F a b : Pl} (h : Rl j F a b) (h' : ¬ Del j a) : a = up2 j b := h.resolve_right fun h => h' h.1

/-- Three neighbours without the two sheets are three neighbours of the short contour. -/
theorem Shift.pull (S : Shift k j F z w s) {m : ℕ} (hm : m < len (k + 2) (up2 j F)) (h0 : ¬ Del j (en (k + 2) (up2 j F) m))
    (h1 : ¬ Del j (en (k + 2) (up2 j F) (m + 1))) (h2 : ¬ Del j (en (k + 2) (up2 j F) (m + 2))) :
    ∃ m' < len k F, en (k + 2) (up2 j F) m = up2 j (en k F m') ∧ en (k + 2) (up2 j F) (m + 1) = up2 j (en k F (m' + 1)) ∧
      en (k + 2) (up2 j F) (m + 2) = up2 j (en k F (m' + 2)) ∧ ((m = m' ∧ m + 2 < z) ∨ (m = m' + s ∧ w ≤ m)) := by
  have := S.zl; have hl := S.hl; have := S.wl; have := S.ws
  rcases Nat.lt_or_ge (m + 2) z with h | h
  · exact ⟨m, by omega, (S.en_lo (by omega)).eq h0, (S.en_lo (by omega)).eq h1, (S.en_lo (by omega)).eq h2, Or.inl ⟨rfl, h⟩⟩
  rcases Nat.lt_or_ge m w with h' | h'
  · have := S.gap m h h'
    rw [← en_ent (by omega), ← en_ent (by omega), ← en_ent (by omega)] at this
    tauto
  · obtain ⟨n, rfl⟩ : ∃ n, m = n + s := ⟨m - s, by omega⟩
    refine ⟨n, by omega, (S.en_hi h' (by omega)).eq h0, ?_, ?_, Or.inr ⟨rfl, h'⟩⟩
    · rw [Nat.add_right_comm] at h1 ⊢
      exact (S.en_hi (by omega) (by omega)).eq h1
    · rw [Nat.add_right_comm] at h2 ⊢
      exact (S.en_hi (by omega) (by omega)).eq h2

/-- Three neighbours of the short contour are neighbours of the long one, if they do not touch both sides of the gap. -/
theorem Shift.push (S : Shift k j F z w s) {m : ℕ} (hm : m < len k F)
    (h : ¬ (X (j - 1) ∈ [F, en k F m, en k F (m + 1), en k F (m + 2)] ∧ X j ∈ [F, en k F m, en k F (m + 1), en k F (m + 2)])) :
    ∃ m' < len (k + 2) (up2 j F), en (k + 2) (up2 j F) m' = up2 j (en k F m) ∧
      en (k + 2) (up2 j F) (m' + 1) = up2 j (en k F (m + 1)) ∧ en (k + 2) (up2 j F) (m' + 2) = up2 j (en k F (m + 2)) := by
  have := S.zl; have hl := S.hl; have := S.wl; have := S.ws; have := S.wz; have := S.zw
  have key : ∀ {a b : Pl}, Rl j F a b → b ∈ [en k F m, en k F (m + 1), en k F (m + 2)] → a = up2 j b := by
    intro a b hr hb
    refine hr.resolve_right fun ⟨_, hp⟩ => h ?_
    rcases hp with ⟨e1, e2⟩ | ⟨e1, e2⟩
    · exact ⟨by rw [e1]; simp, by rw [← e2]; exact List.mem_cons_of_mem _ hb⟩
    · exact ⟨by rw [← e2]; exact List.mem_cons_of_mem _ hb, by rw [e1]; simp⟩
  rcases Nat.lt_or_ge (m + 2) z with h1 | h1
  · exact ⟨m, by omega, key (S.en_lo (by omega)) (by simp), key (S.en_lo (by omega)) (by simp), key (S.en_lo (by omega)) (by simp)⟩
  rcases Nat.lt_or_ge (m + s) w with h' | h'
  · have := S.gap' m h1 h'
    rw [← en_ent (by omega), ← en_ent (by omega), ← en_ent (by omega)] at this
    exact absurd this h
  · refine ⟨m + s, by omega, key (S.en_hi h' (by omega)) (by simp), ?_, ?_⟩
    · rw [Nat.add_right_comm]; exact key (S.en_hi (by omega) (by omega)) (by simp)
    · rw [Nat.add_right_comm]; exact key (S.en_hi (by omega) (by omega)) (by simp)

end Move

/-! ### `up2` -/

theorem up2_inj {j : ℕ} {A B : Pl} (h : up2 j A = up2 j B) : A = B := by
  cases A <;> cases B <;> simp only [up2, X.injEq, reduceCtorEq] at h ⊢
  split_ifs at h <;> omega

theorem up2_pre {j : ℕ} {A : Pl} (h : ¬ Del j A) : ∃ B, A = up2 j B := by
  cases A with
  | X i =>
    simp only [Del, X.injEq, not_or] at h
    exact ⟨X (if i < j then i else i - 2), by simp only [up2, X.injEq]; split_ifs <;> omega⟩
  | Y1 => exact ⟨Y1, rfl⟩
  | Y2 => exact ⟨Y2, rfl⟩
  | Z1 => exact ⟨Z1, rfl⟩
  | Z2 => exact ⟨Z2, rfl⟩
  | P1 => exact ⟨P1, rfl⟩
  | P2 => exact ⟨P2, rfl⟩

theorem up2_InPl {k j : ℕ} (h1 : 2 ≤ j) (h2 : j ≤ k) {A : Pl} : InPl (k + 2) (up2 j A) ↔ InPl k A := by
  cases A <;> simp only [up2, InPl]
  split_ifs <;> omega

theorem up2_cd (j : ℕ) (A : Pl) : cd (up2 j A) = cd A := by cases A <;> rfl

/-- the change of a number -/
def pp (j i : ℕ) : ℕ := if i < j then i else i + 2

theorem up2_ix {j : ℕ} (h1 : 2 ≤ j) (A : Pl) : ix (up2 j A) = pp j (ix A) := by
  cases A
  · rfl
  all_goals simp [up2, ix, pp, show 0 < j by omega]

theorem pp_min (j a b c : ℕ) : min3 (pp j a) (pp j b) (pp j c) = pp j (min3 a b c) := by
  simp only [min3, pp, min_def]; split_ifs <;> omega
theorem pp_max (j a b c : ℕ) : max3 (pp j a) (pp j b) (pp j c) = pp j (max3 a b c) := by
  simp only [max3, pp, max_def]; split_ifs <;> omega
theorem pp_mid (j a b c : ℕ) : pp j a + pp j b + pp j c - pp j (min3 a b c) - pp j (max3 a b c) =
    pp j (a + b + c - min3 a b c - max3 a b c) := by
  simp only [max3, min3, pp, max_def, min_def]; split_ifs <;> omega

theorem sgCore_up {j : ℕ} (h1 : 2 ≤ j) (n c s t u : ℕ) (D : Pl) :
    sgCore n c (pp j s) (pp j t) (pp j u) (up2 j D) = sgCore n c s t u D := by
  have hs : (pp j s = 1) = (s = 1) := by simp only [pp, eq_iff_iff]; split_ifs <;> omega
  cases D with
  | X i =>
    have hc : ∀ t, ((if i < j then i else i + 2) < pp j t) = (i < t) := by
      intro t; simp only [pp, eq_iff_iff]; split_ifs <;> omega
    simp only [sgCore, up2, sgTwo, sgOne, hs, hc]
  | _ =>
    simp only [sgCore, up2, sgTwoU]
    by_cases h : s = 1
    · have h' : pp j s = 1 := hs.mpr h
      rw [h, show pp j 1 = 1 from h ▸ h']
      rfl
    · have h' : ¬ pp j s = 1 := fun e => h (hs.mp e)
      simp only [h, h', and_false, ite_false]
      rfl

/-- **The sign table depends only on the order of the sheets.** -/
theorem sg_up {j : ℕ} (h1 : 2 ≤ j) (A B C D : Pl) : sg (up2 j A) (up2 j B) (up2 j C) (up2 j D) = sg A B C D := by
  have e : ∀ A B, (up2 j A = up2 j B) = (A = B) := fun A B => propext ⟨up2_inj, fun h => h ▸ rfl⟩
  simp only [sg, e, up2_cd, up2_ix h1, pp_min, pp_max, pp_mid]
  congr 1
  split_ifs <;> exact sgCore_up h1 _ _ _ _ _ _

theorem isPt_3' {k s u : ℕ} (h1 : 1 ≤ s) (h2 : s + 1 < u) (h3 : u ≤ k) : isPt k (X s) (X (s + 1)) (X u) = true := by
  have e1 : max3 s (s + 1) u = u := by simp only [max3]; omega
  have e2 : min3 s (s + 1) u = s := by simp only [min3]; omega
  simp [isPt, cnt, cd, ix, e1, e2]
  omega

/-- The points of the table, if no two sheets of the point become neighbours. -/
theorem isPt_up {k j : ℕ} (h1 : 2 ≤ j) (h2 : j ≤ k) (A B C : Pl) (hA : A ≠ X (j - 1)) (hB : B ≠ X (j - 1)) (hC : C ≠ X (j - 1))
    (h : isPt k A B C = true) : isPt (k + 2) (up2 j A) (up2 j B) (up2 j C) = true := by
  revert hA hB hC h
  refine sort3 (P := fun A B C => A ≠ X (j - 1) → B ≠ X (j - 1) → C ≠ X (j - 1) → isPt k A B C = true →
    isPt (k + 2) (up2 j A) (up2 j B) (up2 j C) = true) ?_ ?_ ?_ A B C
  · intro A B C H a b c h
    rw [isPt_swap] at h ⊢; exact H b a c h
  · intro A B C H a b c h
    rw [isPt_swap'] at h ⊢; exact H a c b h
  intro A B C hAB hBC hA hB hC h
  by_cases cC : cd C = 0
  · obtain ⟨u, rfl⟩ : ∃ i, C = X i := by cases C <;> simp [cd] at cC ⊢
    obtain ⟨t, rfl⟩ : ∃ i, B = X i := by cases B <;> simp [cd, le'] at hBC ⊢
    obtain ⟨s, rfl⟩ : ∃ i, A = X i := by cases A <;> simp [cd, le'] at hAB ⊢
    obtain ⟨a1, rfl, a3, a4⟩ := isPt_3 (by simpa [le', cd, ix] using hAB) (by simpa [le', cd, ix] using hBC) h
    have hs : s ≠ j - 1 := fun e => hA (e ▸ rfl)
    have g : pp j (s + 1) = pp j s + 1 := by simp only [pp]; split_ifs <;> omega
    change isPt (k + 2) (X (pp j s)) (X (pp j (s + 1))) (X (pp j u)) = true
    rw [g]
    refine isPt_3' ?_ ?_ ?_ <;> simp only [pp] <;> split_ifs <;> omega
  by_cases cB : cd B = 0
  · obtain ⟨t, rfl⟩ : ∃ i, B = X i := by cases B <;> simp [cd] at cB ⊢
    obtain ⟨s, rfl⟩ : ∃ i, A = X i := by cases A <;> simp [cd, le'] at hAB ⊢
    have hs : s ≠ j - 1 := fun e => hA (e ▸ rfl)
    have hst : s ≤ t := by simpa [le', cd, ix] using hAB
    obtain ⟨a1, h'⟩ := isPt_2 cC hst h
    have e1 : pp j s ≤ pp j t := by simp only [pp]; split_ifs <;> omega
    have m1 : max3 (pp j s) (pp j t) 0 = pp j t := by simp only [max3]; omega
    have m2 : min3 (pp j s) (pp j t) 0 = 0 := by simp only [min3]; omega
    have g1 : pp j t ≤ k + 2 := by simp only [pp]; split_ifs <;> omega
    have g2 : (1 ≤ pp j s ∧ pp j t = pp j s + 1 ∧ (pp j s ≠ 1 ∨ (cd C ≠ 3 ∧ cd C ≠ 4))) ∨ (C = Z1 ∧ pp j s = 1 ∧ 2 ≤ pp j t) := by
      rcases h' with ⟨b1, rfl, b3⟩ | ⟨b1, b2, b3⟩
      · left; simp only [pp]; split_ifs <;> omega
      · right; refine ⟨b1, ?_, ?_⟩ <;> simp only [pp] <;> split_ifs <;> omega
    change isPt (k + 2) (X (pp j s)) (X (pp j t)) (up2 j C) = true
    cases C <;> simp [cd] at cC g2 <;> simp [isPt, up2, cnt, cd, ix, m1, m2, code] <;> simp [min3, max3] <;> omega
  by_cases cA : cd A = 0
  · obtain ⟨t, rfl⟩ : ∃ i, A = X i := by cases A <;> simp [cd] at cA ⊢
    change isPt (k + 2) (X (pp j t)) (up2 j B) (up2 j C) = true
    have g1 : (pp j t = 1) = (t = 1) ∧ (pp j t = k + 2) = (t = k) ∧ (pp j t ≤ k + 2) = (t ≤ k) ∧ (1 ≤ pp j t) = (1 ≤ t) := by
      simp only [pp, eq_iff_iff]; split_ifs <;> omega
    obtain ⟨g1, g2, g3, g4⟩ := g1
    cases B <;> simp [cd] at cB <;> cases C <;> simp [cd] at cC <;>
      simp [isPt, up2, cnt, cd, ix, code, min3, max3, g1, g2, g3, g4] at h ⊢ <;> exact h
  · cases A <;> simp [cd] at cA <;> cases B <;> simp [cd] at cB <;> cases C <;> simp [cd] at cC <;>
      simp [isPt, up2, cnt, cd, ix, code, min3, max3] at h ⊢

/-! ### Free places -/

/-- Seven planes leave two neighbouring sheets free. -/
theorem free2 (l : List Pl) (hl : l.length ≤ 7) : ∃ j, 2 ≤ j ∧ j ≤ 16 ∧ ∀ A ∈ l, ¬ Del j A := by
  have hc : (l.map fun A => ix A / 2).toFinset.card < ((Finset.range 8).image (· + 1)).card := by
    have h1 := List.toFinset_card_le (l.map fun A => ix A / 2)
    rw [List.length_map] at h1
    have h2 : ((Finset.range 8).image (· + 1)).card = 8 := by decide
    omega
  obtain ⟨r, hr, hr'⟩ := Finset.exists_mem_notMem_of_card_lt_card hc
  simp only [Finset.mem_image, Finset.mem_range] at hr
  obtain ⟨u, hu, rfl⟩ := hr
  refine ⟨2 * u + 2, by omega, by omega, fun A hA hD => hr' ?_⟩
  rw [List.mem_toFinset, List.mem_map]
  refine ⟨A, hA, ?_⟩
  rcases hD with rfl | rfl <;> simp only [ix] <;> omega

/-- Four planes leave three neighbouring sheets free. -/
theorem free3 (l : List Pl) (hl : l.length ≤ 4) : ∃ j, 3 ≤ j ∧ j ≤ 15 ∧ ∀ A ∈ l, ¬ Del j A ∧ A ≠ X (j - 1) := by
  have hc : (l.map fun A => (ix A + 1) / 3).toFinset.card < ((Finset.range 5).image (· + 1)).card := by
    have h1 := List.toFinset_card_le (l.map fun A => (ix A + 1) / 3)
    rw [List.length_map] at h1
    have h2 : ((Finset.range 5).image (· + 1)).card = 5 := by decide
    omega
  obtain ⟨r, hr, hr'⟩ := Finset.exists_mem_notMem_of_card_lt_card hc
  simp only [Finset.mem_image, Finset.mem_range] at hr
  obtain ⟨u, hu, rfl⟩ := hr
  have key : ∀ A ∈ l, (ix A + 1) / 3 ≠ u + 1 := fun A hA h => hr' (by
    rw [List.mem_toFinset, List.mem_map]; exact ⟨A, hA, h⟩)
  refine ⟨3 * u + 3, by omega, by omega, fun A hA => ⟨?_, ?_⟩⟩
  · rintro (rfl | rfl) <;> have := key _ hA <;> simp only [ix] at this <;> omega
  · rintro rfl; have := key _ hA; simp only [ix] at this; omega

end PairwiseAdjacentFaces.EvenRule
