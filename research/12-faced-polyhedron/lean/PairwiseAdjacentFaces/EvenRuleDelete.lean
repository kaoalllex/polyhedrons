import PairwiseAdjacentFaces.EvenRuleConditions

/-!
# The even rule: two neighbouring sheets can be left out

The contours for `k + 2` without the sheets `j, j + 1` are the contours for `k`, but for a few entries in one place.
-/

namespace PairwiseAdjacentFaces.EvenRule

open Pl

/-- The planes for `k` among the planes for `k + 2`, without the sheets `j` and `j + 1`. -/
def up2 (j : ℕ) : Pl → Pl
  | X i => X (if i < j then i else i + 2)
  | D => D

/-- one of the two sheets that are left out -/
def Del (j : ℕ) (A : Pl) : Prop := A = X j ∨ A = X (j + 1)

/-- the two sheets that become neighbours -/
def Pair (j : ℕ) (A B : Pl) : Prop := (A = X (j - 1) ∧ B = X j) ∨ (A = X j ∧ B = X (j - 1))

/-- entry `a` of the long contour corresponds to entry `b` of the short contour of `F` -/
def Rl (j : ℕ) (F a b : Pl) : Prop := a = up2 j b ∨ (Del j a ∧ Pair j F b)

/-- The contour of `F`: entries before `z` stay, entries from `w` on move by `s`. -/
structure Shift (k j : ℕ) (F : Pl) (z w s : ℕ) : Prop where
  hl : len (k + 2) (up2 j F) = len k F + s
  z2 : 2 ≤ z
  zl : z < len k F
  ws : s ≤ w
  wz : w ≤ z + s
  zw : z + s ≤ w + 1
  wl : w + 1 < len k F + s
  lo : ∀ n < z, Rl j F (ent (k + 2) (up2 j F) n) (ent k F n)
  hi : ∀ n, w ≤ n + s → n < len k F → Rl j F (ent (k + 2) (up2 j F) (n + s)) (ent k F n)
  gap : ∀ m, z ≤ m + 2 → m < w → Del j (ent (k + 2) (up2 j F) m) ∨ Del j (ent (k + 2) (up2 j F) (m + 1)) ∨
    Del j (ent (k + 2) (up2 j F) (m + 2))
  gap' : ∀ m, z ≤ m + 2 → m + s < w → X (j - 1) ∈ [F, ent k F m, ent k F (m + 1), ent k F (m + 2)] ∧
    X j ∈ [F, ent k F m, ent k F (m + 1), ent k F (m + 2)]

/-- `gap` from the places `z` and `z + d` of the two sheets that are left out -/
theorem gap_of {k j : ℕ} {F : Pl} {z d : ℕ} (hd : d ≤ 3) (h1 : Del j (ent (k + 2) (up2 j F) z)) (h2 : Del j (ent (k + 2) (up2 j F) (z + d))) :
    ∀ m, z ≤ m + 2 → m < z + d + 1 → Del j (ent (k + 2) (up2 j F) m) ∨ Del j (ent (k + 2) (up2 j F) (m + 1)) ∨
      Del j (ent (k + 2) (up2 j F) (m + 2)) := by
  intro m a b
  have key : ∀ u, Del j (ent (k + 2) (up2 j F) u) → m ≤ u → u ≤ m + 2 → Del j (ent (k + 2) (up2 j F) m) ∨
      Del j (ent (k + 2) (up2 j F) (m + 1)) ∨ Del j (ent (k + 2) (up2 j F) (m + 2)) := by
    intro u hu h3 h4
    rcases (show u = m ∨ u = m + 1 ∨ u = m + 2 by omega) with rfl | rfl | rfl
    exacts [Or.inl hu, Or.inr (Or.inl hu), Or.inr (Or.inr hu)]
  rcases Nat.lt_or_ge z m with h | h
  · exact key _ h2 (by omega) (by omega)
  · exact key _ h1 h (by omega)

theorem mem_three {k : ℕ} {F A : Pl} {m u : ℕ} (h : ent k F u = A) (h1 : m ≤ u) (h2 : u ≤ m + 2) :
    A ∈ [F, ent k F m, ent k F (m + 1), ent k F (m + 2)] := by
  rcases (show u = m ∨ u = m + 1 ∨ u = m + 2 by omega) with rfl | rfl | rfl <;> rw [h] <;> simp

/-- closes `Rl` between explicit entries -/
macro "rl" : tactic => `(tactic| first
  | exact Or.inl rfl
  | (left; simp only [List.getD_cons_succ, List.getD_cons_zero, up2, X.injEq]; split_ifs <;> omega)
  | (right; simp only [List.getD_cons_succ, List.getD_cons_zero, Del, Pair, X.injEq]; first | done | omega)
  | (right; simp [Del, Pair]; done))

theorem up2_lt {j i : ℕ} (h : i < j) : up2 j (X i) = X i := by simp [up2, h]
theorem up2_ge {j i : ℕ} (h : j ≤ i) : up2 j (X i) = X (i + 2) := by simp [up2, show ¬ i < j by omega]

/-- `ent` at an explicit place: the conditions are decided by `omega` -/
macro "at_place" : tactic => `(tactic| (
  first | simp only [ent] | skip
  repeat first
    | rw [ite_eq_left (by omega)]
    | rw [ite_eq_right (by omega)]))

theorem eP1 {k n : ℕ} (h1 : 1 ≤ n) (h2 : n ≤ k) : ent k P1 n = X n := by at_place
theorem eP1' (k r : ℕ) : ent k P1 (k + 1 + r) = [P2, Z2, X k, Z1, Y2, Y1].getD r P1 := by
  at_place; rw [show k + 1 + r - (k + 1) = r by omega]
theorem eP2 {k n : ℕ} (h1 : 1 ≤ n) (h2 : n ≤ k) : ent k P2 n = X n := by at_place
theorem eP2' (k r : ℕ) : ent k P2 (k + 1 + r) = [P1, Z2, Z1, Y2, X 1, Y1].getD r P1 := by
  at_place; rw [show k + 1 + r - (k + 1) = r by omega]
theorem eY2 {k n : ℕ} (h1 : 5 ≤ n) (h2 : n < k + 5) : ent k Y2 n = X (k + 5 - n) := by at_place
theorem eY2' (k r : ℕ) : ent k Y2 (k + 5 + r) = [P2, Z1].getD r P1 := by
  at_place; rw [show k + 5 + r - (k + 5) = r by omega]

theorem shift_P1 {k j : ℕ} (h1 : 2 ≤ j) (h2 : j ≤ k) : Shift k j P1 j (j + 2) 2 where
  hl := by simp only [up2, len]
  z2 := h1
  zl := by simp only [len]; omega
  ws := by omega
  wz := le_rfl
  zw := by omega
  wl := by simp only [len]; omega
  lo := by
    intro n hn
    change Rl j P1 (ent (k + 2) P1 n) _
    rcases Nat.eq_zero_or_pos n with rfl | h
    · rl
    · rw [eP1 h (by omega), eP1 h (by omega)]; rl
  hi := by
    intro n hn hl
    change Rl j P1 (ent (k + 2) P1 _) _
    simp only [len] at hl
    rcases Nat.lt_or_ge k n with h | h
    · obtain ⟨r, rfl⟩ : ∃ r, n = k + 1 + r := ⟨n - (k + 1), by omega⟩
      have hr : r < 6 := by omega
      rw [show k + 1 + r + 2 = (k + 2) + 1 + r by omega, eP1', eP1']
      interval_cases r <;> rl
    · rw [eP1 (k := k + 2) (n := n + 2) (by omega) (by omega), eP1 (by omega) h]; rl
  gap := gap_of (d := 1) (by omega) (Or.inl (eP1 (by omega) (by omega))) (Or.inr (eP1 (by omega) (by omega)))
  gap' := fun m a b => ⟨mem_three (u := j - 1) (eP1 (by omega) (by omega)) (by omega) (by omega),
    mem_three (u := j) (eP1 (by omega) (by omega)) (by omega) (by omega)⟩

theorem shift_P2 {k j : ℕ} (h1 : 2 ≤ j) (h2 : j ≤ k) : Shift k j P2 j (j + 2) 2 where
  hl := by simp only [up2, len]
  z2 := h1
  zl := by simp only [len]; omega
  ws := by omega
  wz := le_rfl
  zw := by omega
  wl := by simp only [len]; omega
  lo := by
    intro n hn
    change Rl j P2 (ent (k + 2) P2 n) _
    rcases Nat.eq_zero_or_pos n with rfl | h
    · rl
    · rw [eP2 h (by omega), eP2 h (by omega)]; rl
  hi := by
    intro n hn hl
    change Rl j P2 (ent (k + 2) P2 _) _
    simp only [len] at hl
    rcases Nat.lt_or_ge k n with h | h
    · obtain ⟨r, rfl⟩ : ∃ r, n = k + 1 + r := ⟨n - (k + 1), by omega⟩
      have hr : r < 6 := by omega
      rw [show k + 1 + r + 2 = (k + 2) + 1 + r by omega, eP2', eP2']
      interval_cases r <;> rl
    · rw [eP2 (k := k + 2) (n := n + 2) (by omega) (by omega), eP2 (by omega) h]; rl
  gap := gap_of (d := 1) (by omega) (Or.inl (eP2 (by omega) (by omega))) (Or.inr (eP2 (by omega) (by omega)))
  gap' := fun m a b => ⟨mem_three (u := j - 1) (eP2 (by omega) (by omega)) (by omega) (by omega),
    mem_three (u := j) (eP2 (by omega) (by omega)) (by omega) (by omega)⟩

theorem shift_Y2 {k j : ℕ} (h1 : 2 ≤ j) (h2 : j ≤ k) : Shift k j Y2 (k + 6 - j) (k + 8 - j) 2 where
  hl := by simp only [up2, len]
  z2 := by omega
  zl := by simp only [len]; omega
  ws := by omega
  wz := by omega
  zw := by omega
  wl := by simp only [len]; omega
  lo := by
    intro n hn
    change Rl j Y2 (ent (k + 2) Y2 n) _
    rcases Nat.lt_or_ge n 5 with h | h
    · interval_cases n <;> rl
    · rw [eY2 h (by omega), eY2 h (by omega)]; rl
  hi := by
    intro n hn hl
    change Rl j Y2 (ent (k + 2) Y2 _) _
    simp only [len] at hl
    rcases Nat.lt_or_ge n (k + 5) with h | h
    · rw [eY2 (k := k + 2) (n := n + 2) (by omega) (by omega), eY2 (by omega) h]; rl
    · obtain ⟨r, rfl⟩ : ∃ r, n = k + 5 + r := ⟨n - (k + 5), by omega⟩
      have hr : r < 2 := by omega
      rw [show k + 5 + r + 2 = (k + 2) + 5 + r by omega, eY2', eY2']
      interval_cases r <;> rl
  gap := by
    rw [show k + 8 - j = k + 6 - j + 1 + 1 by omega]
    exact gap_of (d := 1) (by omega) (Or.inr ((eY2 (by omega) (by omega)).trans (by congr 1; omega)))
      (Or.inl ((eY2 (by omega) (by omega)).trans (by congr 1; omega)))
  gap' := fun m a b => ⟨mem_three (u := k + 6 - j) ((eY2 (by omega) (by omega)).trans (by congr 1; omega)) (by omega) (by omega),
    mem_three (u := k + 5 - j) ((eY2 (by omega) (by omega)).trans (by congr 1; omega)) (by omega) (by omega)⟩

/-! ### Contours with blocks of three: `Y1`, `Z1`, `Z2` for `k = 2 q` -/

theorem eY1 {q r : ℕ} (h : r + 1 < q) : ent (2 * q) Y1 (4 + 3 * r) = X (2 + 2 * r) ∧ ent (2 * q) Y1 (5 + 3 * r) = X (3 + 2 * r) ∧
    ent (2 * q) Y1 (6 + 3 * r) = Z2 := by
  refine ⟨?_, ?_, ?_⟩ <;> at_place <;> (try congr 1) <;> (try omega)
theorem eY1' (q r : ℕ) (h : 1 ≤ q) : ent (2 * q) Y1 (3 * q + 1 + r) = [X (2 * q), Y2, Z2, Z1, Y2].getD r P1 := by
  at_place; rw [show 3 * q + 1 + r - (3 * (2 * q / 2) + 1) = r by omega]
theorem eZ1 {q r : ℕ} (h : r + 1 < q) : ent (2 * q) Z1 (6 + 3 * r) = X 1 ∧ ent (2 * q) Z1 (7 + 3 * r) = X (2 + 2 * r) ∧
    ent (2 * q) Z1 (8 + 3 * r) = X (3 + 2 * r) := by
  refine ⟨?_, ?_, ?_⟩ <;> at_place <;> (try congr 1) <;> (try omega)
theorem eZ1' (q r : ℕ) (h : 1 ≤ q) : ent (2 * q) Z1 (3 * q + 3 + r) = [X 1, X (2 * q), P1].getD r P1 := by
  at_place; rw [show 3 * q + 3 + r - (3 * (2 * q / 2) + 3) = r by omega]
theorem eZ1a {q r : ℕ} (h : r < q) : ent (2 * q) Z1 (6 + 3 * r) = X 1 := by
  rcases Nat.lt_or_ge (r + 1) q with h1 | h1
  · exact (eZ1 h1).1
  · rw [show 6 + 3 * r = 3 * q + 3 + 0 by omega, eZ1' q 0 (by omega)]; rfl
theorem eZ2 {q r : ℕ} (h : r + 1 < q) : ent (2 * q) Z2 (8 + 3 * r) = X (2 + 2 * r) ∧ ent (2 * q) Z2 (9 + 3 * r) = X (3 + 2 * r) ∧
    ent (2 * q) Z2 (10 + 3 * r) = Y1 := by
  refine ⟨?_, ?_, ?_⟩ <;> at_place <;> (try congr 1) <;> (try omega)
theorem eZ2' (q : ℕ) (h : 1 ≤ q) : ent (2 * q) Z2 (3 * q + 5) = X (2 * q) := by at_place

/-- the sheets of `Y1`, with their places -/
theorem eY1x {q i n : ℕ} (h1 : 2 ≤ i) (h2 : i ≤ 2 * q) (hn : n = 3 * (i / 2) + 1 + i % 2) : ent (2 * q) Y1 n = X i := by
  obtain ⟨r, rfl | rfl⟩ : ∃ r, i = 2 + 2 * r ∨ i = 3 + 2 * r := ⟨(i - 2) / 2, by omega⟩
  · rcases Nat.lt_or_ge (r + 1) q with h | h
    · rw [show n = 4 + 3 * r by omega]; exact (eY1 h).1
    · rw [show n = 3 * q + 1 + 0 by omega, eY1' q 0 (by omega)]; change X _ = _; congr 1; omega
  · rw [show n = 5 + 3 * r by omega]; exact (eY1 (by omega)).2.1
theorem eZ1x {q i n : ℕ} (h1 : 2 ≤ i) (h2 : i ≤ 2 * q) (hn : n = 3 * (i / 2) + 4 + i % 2) : ent (2 * q) Z1 n = X i := by
  obtain ⟨r, rfl | rfl⟩ : ∃ r, i = 2 + 2 * r ∨ i = 3 + 2 * r := ⟨(i - 2) / 2, by omega⟩
  · rcases Nat.lt_or_ge (r + 1) q with h | h
    · rw [show n = 7 + 3 * r by omega]; exact (eZ1 h).2.1
    · rw [show n = 3 * q + 3 + 1 by omega, eZ1' q 1 (by omega)]; change X _ = _; congr 1; omega
  · rw [show n = 8 + 3 * r by omega]; exact (eZ1 (by omega)).2.2
theorem eZ2x {q i n : ℕ} (h1 : 2 ≤ i) (h2 : i ≤ 2 * q) (hn : n = 3 * (i / 2) + 5 + i % 2) : ent (2 * q) Z2 n = X i := by
  obtain ⟨r, rfl | rfl⟩ : ∃ r, i = 2 + 2 * r ∨ i = 3 + 2 * r := ⟨(i - 2) / 2, by omega⟩
  · rcases Nat.lt_or_ge (r + 1) q with h | h
    · rw [show n = 8 + 3 * r by omega]; exact (eZ2 h).1
    · rw [show n = 3 * q + 5 by omega, eZ2' q (by omega)]; congr 1; omega
  · rw [show n = 9 + 3 * r by omega]; exact (eZ2 (by omega)).2.1

theorem shift_Y1 {q j : ℕ} (h1 : 2 ≤ j) (h2 : j ≤ 2 * q) :
    Shift (2 * q) j Y1 (3 * (j / 2) + 1 + j % 2) (3 * (j / 2) + 3 + 2 * (j % 2)) 3 where
  hl := by simp only [up2, len]; omega
  z2 := by omega
  zl := by simp only [len]; omega
  ws := by omega
  wz := by omega
  zw := by omega
  wl := by simp only [len]; omega
  lo := by
    intro n hn
    change Rl j Y1 (ent (2 * (q + 1)) Y1 n) _
    rcases Nat.lt_or_ge n 4 with h | h
    · interval_cases n <;> first | exact Or.inl rfl | exact Or.inl (up2_lt (i := 1) (j := j) (by omega)).symm
    · obtain ⟨r, rfl | rfl | rfl⟩ : ∃ r, n = 4 + 3 * r ∨ n = 5 + 3 * r ∨ n = 6 + 3 * r := ⟨(n - 4) / 3, by omega⟩
      · rw [(eY1 (q := q + 1) (r := r) (by omega)).1, (eY1 (q := q) (r := r) (by omega)).1]; rl
      · rw [(eY1 (q := q + 1) (r := r) (by omega)).2.1, (eY1 (q := q) (r := r) (by omega)).2.1]; rl
      · rw [(eY1 (q := q + 1) (r := r) (by omega)).2.2, (eY1 (q := q) (r := r) (by omega)).2.2]; rl
  hi := by
    intro n hn hl
    change Rl j Y1 (ent (2 * (q + 1)) Y1 _) _
    simp only [len] at hl
    rcases Nat.lt_or_ge n (3 * q + 1) with h | h
    · skip
      rcases (show n = 3 ∨ 4 ≤ n by omega) with rfl | hb
      · rw [show 3 + 3 = 6 + 3 * 0 by omega, (eY1 (q := q + 1) (r := 0) (by omega)).2.2]; rl
      · obtain ⟨r, rfl | rfl | rfl⟩ : ∃ r, n = 4 + 3 * r ∨ n = 5 + 3 * r ∨ n = 6 + 3 * r := ⟨(n - 4) / 3, by omega⟩
        · rw [show 4 + 3 * r + 3 = 4 + 3 * (r + 1) by omega, (eY1 (q := q + 1) (r := r + 1) (by omega)).1, (eY1 (q := q) (r := r) (by omega)).1]; rl
        · rw [show 5 + 3 * r + 3 = 5 + 3 * (r + 1) by omega, (eY1 (q := q + 1) (r := r + 1) (by omega)).2.1, (eY1 (q := q) (r := r) (by omega)).2.1]; rl
        · rw [show 6 + 3 * r + 3 = 6 + 3 * (r + 1) by omega, (eY1 (q := q + 1) (r := r + 1) (by omega)).2.2, (eY1 (q := q) (r := r) (by omega)).2.2]; rl
    · obtain ⟨r, rfl⟩ : ∃ r, n = 3 * q + 1 + r := ⟨n - (3 * q + 1), by omega⟩
      have hr : r < 5 := by omega
      rw [show 3 * q + 1 + r + 3 = 3 * (q + 1) + 1 + r by omega, eY1' _ _ (by omega), eY1' _ _ (by omega)]
      interval_cases r <;> rl
  gap := by
    rw [show 3 * (j / 2) + 3 + 2 * (j % 2) = 3 * (j / 2) + 1 + j % 2 + (1 + j % 2) + 1 by omega]
    exact gap_of (by omega) (Or.inl (eY1x (q := q + 1) h1 (by omega) rfl)) (Or.inr (eY1x (q := q + 1) (by omega) (by omega) (by omega)))
  gap' := by
    intro m a b
    refine ⟨?_, mem_three (eY1x h1 h2 rfl) (by omega) (by omega)⟩
    rcases h1.eq_or_lt with rfl | h
    · exact mem_three (u := 2) (by rfl) (by omega) (by omega)
    · exact mem_three (u := 3 * ((j - 1) / 2) + 1 + (j - 1) % 2) (eY1x (by omega) (by omega) rfl) (by omega) (by omega)

theorem shift_Z1 {q j : ℕ} (h1 : 2 ≤ j) (h2 : j ≤ 2 * q) :
    Shift (2 * q) j Z1 (3 * (j / 2) + 4 + j % 2) (3 * (j / 2) + 6 + 2 * (j % 2)) 3 where
  hl := by simp only [up2, len]; omega
  z2 := by omega
  zl := by simp only [len]; omega
  ws := by omega
  wz := by omega
  zw := by omega
  wl := by simp only [len]; omega
  lo := by
    intro n hn
    change Rl j Z1 (ent (2 * (q + 1)) Z1 n) _
    rcases Nat.lt_or_ge n 6 with h | h
    · interval_cases n <;> first | exact Or.inl rfl | exact Or.inl (up2_lt (i := 1) (j := j) (by omega)).symm
    · obtain ⟨r, rfl | rfl | rfl⟩ : ∃ r, n = 6 + 3 * r ∨ n = 7 + 3 * r ∨ n = 8 + 3 * r := ⟨(n - 6) / 3, by omega⟩
      · rw [eZ1a (q := q + 1) (r := r) (by omega), eZ1a (q := q) (r := r) (by omega)]; rl
      · rw [(eZ1 (q := q + 1) (r := r) (by omega)).2.1, (eZ1 (q := q) (r := r) (by omega)).2.1]; rl
      · rw [(eZ1 (q := q + 1) (r := r) (by omega)).2.2, (eZ1 (q := q) (r := r) (by omega)).2.2]; rl
  hi := by
    intro n hn hl
    change Rl j Z1 (ent (2 * (q + 1)) Z1 _) _
    simp only [len] at hl
    rcases Nat.lt_or_ge n (3 * q + 3) with h | h
    · skip
      have hb : 6 ≤ n := by omega
      obtain ⟨r, rfl | rfl | rfl⟩ : ∃ r, n = 6 + 3 * r ∨ n = 7 + 3 * r ∨ n = 8 + 3 * r := ⟨(n - 6) / 3, by omega⟩
      · rw [show 6 + 3 * r + 3 = 6 + 3 * (r + 1) by omega, eZ1a (q := q + 1) (r := r + 1) (by omega), eZ1a (q := q) (r := r) (by omega)]; rl
      · rw [show 7 + 3 * r + 3 = 7 + 3 * (r + 1) by omega, (eZ1 (q := q + 1) (r := r + 1) (by omega)).2.1, (eZ1 (q := q) (r := r) (by omega)).2.1]; rl
      · rw [show 8 + 3 * r + 3 = 8 + 3 * (r + 1) by omega, (eZ1 (q := q + 1) (r := r + 1) (by omega)).2.2, (eZ1 (q := q) (r := r) (by omega)).2.2]; rl
    · obtain ⟨r, rfl⟩ : ∃ r, n = 3 * q + 3 + r := ⟨n - (3 * q + 3), by omega⟩
      have hr : r < 3 := by omega
      rw [show 3 * q + 3 + r + 3 = 3 * (q + 1) + 3 + r by omega, eZ1' _ _ (by omega), eZ1' _ _ (by omega)]
      interval_cases r <;> rl
  gap := by
    rw [show 3 * (j / 2) + 6 + 2 * (j % 2) = 3 * (j / 2) + 4 + j % 2 + (1 + j % 2) + 1 by omega]
    exact gap_of (by omega) (Or.inl (eZ1x (q := q + 1) h1 (by omega) rfl)) (Or.inr (eZ1x (q := q + 1) (by omega) (by omega) (by omega)))
  gap' := by
    intro m a b
    refine ⟨?_, mem_three (eZ1x h1 h2 rfl) (by omega) (by omega)⟩
    rcases h1.eq_or_lt with rfl | h
    · exact mem_three (u := 6) (eZ1a (q := q) (r := 0) (by omega)) (by omega) (by omega)
    · exact mem_three (u := 3 * ((j - 1) / 2) + 4 + (j - 1) % 2) (eZ1x (by omega) (by omega) rfl) (by omega) (by omega)

theorem shift_Z2 {q j : ℕ} (h1 : 2 ≤ j) (h2 : j ≤ 2 * q) :
    Shift (2 * q) j Z2 (3 * (j / 2) + 5 + j % 2) (3 * (j / 2) + 7 + 2 * (j % 2)) 3 where
  hl := by simp only [up2, len]; omega
  z2 := by omega
  zl := by simp only [len]; omega
  ws := by omega
  wz := by omega
  zw := by omega
  wl := by simp only [len]; omega
  lo := by
    intro n hn
    change Rl j Z2 (ent (2 * (q + 1)) Z2 n) _
    rcases Nat.lt_or_ge n 8 with h | h
    · interval_cases n <;> first | exact Or.inl rfl | exact Or.inl (up2_lt (i := 1) (j := j) (by omega)).symm
    · obtain ⟨r, rfl | rfl | rfl⟩ : ∃ r, n = 8 + 3 * r ∨ n = 9 + 3 * r ∨ n = 10 + 3 * r := ⟨(n - 8) / 3, by omega⟩
      · rw [(eZ2 (q := q + 1) (r := r) (by omega)).1, (eZ2 (q := q) (r := r) (by omega)).1]; rl
      · rw [(eZ2 (q := q + 1) (r := r) (by omega)).2.1, (eZ2 (q := q) (r := r) (by omega)).2.1]; rl
      · rw [(eZ2 (q := q + 1) (r := r) (by omega)).2.2, (eZ2 (q := q) (r := r) (by omega)).2.2]; rl
  hi := by
    intro n hn hl
    change Rl j Z2 (ent (2 * (q + 1)) Z2 _) _
    simp only [len] at hl
    rcases Nat.lt_or_ge n (3 * q + 5) with h | h
    · skip
      rcases (show n = 7 ∨ 8 ≤ n by omega) with rfl | hb
      · rw [show 7 + 3 = 10 + 3 * 0 by omega, (eZ2 (q := q + 1) (r := 0) (by omega)).2.2]; rl
      · obtain ⟨r, rfl | rfl | rfl⟩ : ∃ r, n = 8 + 3 * r ∨ n = 9 + 3 * r ∨ n = 10 + 3 * r := ⟨(n - 8) / 3, by omega⟩
        · rw [show 8 + 3 * r + 3 = 8 + 3 * (r + 1) by omega, (eZ2 (q := q + 1) (r := r + 1) (by omega)).1, (eZ2 (q := q) (r := r) (by omega)).1]; rl
        · rw [show 9 + 3 * r + 3 = 9 + 3 * (r + 1) by omega, (eZ2 (q := q + 1) (r := r + 1) (by omega)).2.1, (eZ2 (q := q) (r := r) (by omega)).2.1]; rl
        · rw [show 10 + 3 * r + 3 = 10 + 3 * (r + 1) by omega, (eZ2 (q := q + 1) (r := r + 1) (by omega)).2.2, (eZ2 (q := q) (r := r) (by omega)).2.2]; rl
    · obtain rfl : n = 3 * q + 5 := by omega
      rw [show 3 * q + 5 + 3 = 3 * (q + 1) + 5 by omega, eZ2' _ (by omega), eZ2' _ (by omega)]; rl
  gap := by
    rw [show 3 * (j / 2) + 7 + 2 * (j % 2) = 3 * (j / 2) + 5 + j % 2 + (1 + j % 2) + 1 by omega]
    exact gap_of (by omega) (Or.inl (eZ2x (q := q + 1) h1 (by omega) rfl)) (Or.inr (eZ2x (q := q + 1) (by omega) (by omega) (by omega)))
  gap' := by
    intro m a b
    refine ⟨?_, mem_three (eZ2x h1 h2 rfl) (by omega) (by omega)⟩
    rcases h1.eq_or_lt with rfl | h
    · exact mem_three (u := 6) (by rfl) (by omega) (by omega)
    · exact mem_three (u := 3 * ((j - 1) / 2) + 5 + (j - 1) % 2) (eZ2x (by omega) (by omega) rfl) (by omega) (by omega)

/-! ### The sheets -/

macro "at_placeX" : tactic => `(tactic| (
  simp only [ent, entX, ite_true]
  repeat first
    | rw [ite_eq_left (by omega)]
    | rw [ite_eq_right (by omega)]))

theorem eA (k r : ℕ) : ent k (X 1) (9 + 4 * r) = X (3 + 2 * r) ∧ ent k (X 1) (10 + 4 * r) = Z1 ∧
    ent k (X 1) (11 + 4 * r) = X (4 + 2 * r) ∧ ent k (X 1) (12 + 4 * r) = X 2 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> at_placeX <;> (try congr 1) <;> (try omega)
theorem eA' {k n : ℕ} (h : n < 9) : ent k (X 1) n = [P1, P2, X 2, Y2, P2, Y1, Z2, Z1, X 2].getD n P1 := by at_placeX

theorem eK' {k n : ℕ} (hk : k ≠ 1) (h : n < 8) : ent k (X k) n = [P1, P2, X (k - 1), Y2, Y1, Z2, P1, Z1].getD n P1 := by at_placeX
theorem eK {k n : ℕ} (hk : k ≠ 1) (h : 8 ≤ n) : ent k (X k) n = X (n - 7) := by at_placeX

section Middle

variable {k i n : ℕ} (h1 : i ≠ 1) (h2 : i ≠ k)
include h1 h2

theorem eM0 (hi : i % 2 = 0) (h : n < 10) :
    ent k (X i) n = [P1, X (i + 1), P2, X (i - 1), Y2, X (i + 1), Y1, Z2, X (i + 1), Z1].getD n P1 := by at_placeX
theorem eM1 (hi : i % 2 = 1) (h : n < 10) :
    ent k (X i) n = [P1, X (i - 1), P2, X (i + 1), Y2, X (i - 1), Y1, Z2, X (i - 1), Z1].getD n P1 := by at_placeX
theorem eMu (h : 10 ≤ n) (h' : n < 9 + i) : ent k (X i) n = X (n - 9) := by at_placeX
theorem eMb (hi : 1 ≤ i) : ent k (X i) (9 + i) = X (i + 1) := by at_placeX
theorem eMz (hi : 1 ≤ i) (r : ℕ) : ent k (X i) (10 + i + 4 * r) = X (i + 2 + 2 * r) ∧ ent k (X i) (11 + i + 4 * r) = X (i - 1) ∧
    ent k (X i) (12 + i + 4 * r) = X (i + 3 + 2 * r) ∧ ent k (X i) (13 + i + 4 * r) = X (i + 1) := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> at_placeX <;> (try congr 1) <;> (try omega)

end Middle

theorem shift_X1 {k j : ℕ} (h1 : 2 ≤ j) (h2 : j < k) : ∃ z w s, Shift k j (X 1) z w s := by
  have hu : up2 j (X 1) = X 1 := up2_lt (by omega)
  have hl : ∀ k, len k (X 1) = 2 * k + 5 := fun k => by simp [len]
  rcases h1.eq_or_lt with rfl | h3
  · refine ⟨9, 13, 4, ⟨by rw [hu, hl, hl]; omega, by omega, by rw [hl]; omega, by omega, by omega, by omega, by rw [hl]; omega, ?_, ?_, ?_, ?_⟩⟩
    · intro n hn
      rw [hu, eA' hn, eA' hn]
      interval_cases n <;> rl
    · intro n hn hl
      rw [hu]
      obtain ⟨r, rfl | rfl | rfl | rfl⟩ : ∃ r, n = 9 + 4 * r ∨ n = 10 + 4 * r ∨ n = 11 + 4 * r ∨ n = 12 + 4 * r := ⟨(n - 9) / 4, by omega⟩
      · rw [show 9 + 4 * r + 4 = 9 + 4 * (r + 1) by omega, (eA _ _).1, (eA _ _).1]; rl
      · rw [show 10 + 4 * r + 4 = 10 + 4 * (r + 1) by omega, (eA _ _).2.1, (eA _ _).2.1]; rl
      · rw [show 11 + 4 * r + 4 = 11 + 4 * (r + 1) by omega, (eA _ _).2.2.1, (eA _ _).2.2.1]; rl
      · rw [show 12 + 4 * r + 4 = 12 + 4 * (r + 1) by omega, (eA _ _).2.2.2, (eA _ _).2.2.2]; rl
    · exact gap_of (d := 3) (by omega) (Or.inr (by rw [hu]; exact (eA _ 0).1)) (Or.inl (by rw [hu]; exact (eA _ 0).2.2.2))
    · intro m a b
      exact ⟨by simp, mem_three (u := 8) (eA' (by omega)) (by omega) (by omega)⟩
  · have pl : ∀ k i, 3 ≤ i → ent k (X 1) (2 * i + 3) = X i := by
      intro k i hi
      obtain ⟨r, rfl | rfl⟩ : ∃ r, i = 3 + 2 * r ∨ i = 4 + 2 * r := ⟨(i - 3) / 2, by omega⟩
      · rw [show 2 * (3 + 2 * r) + 3 = 9 + 4 * r by omega, (eA _ _).1]
      · rw [show 2 * (4 + 2 * r) + 3 = 11 + 4 * r by omega, (eA _ _).2.2.1]
    refine ⟨2 * j + 3, 2 * j + 6, 4, ⟨by rw [hu, hl, hl]; omega, by omega, by rw [hl]; omega, by omega, by omega, by omega, by rw [hl]; omega, ?_, ?_, ?_, ?_⟩⟩
    · intro n hn
      rw [hu]
      rcases Nat.lt_or_ge n 9 with h | h
      · rw [eA' h, eA' h]
        interval_cases n <;> rl
      obtain ⟨r, rfl | rfl | rfl | rfl⟩ : ∃ r, n = 9 + 4 * r ∨ n = 10 + 4 * r ∨ n = 11 + 4 * r ∨ n = 12 + 4 * r := ⟨(n - 9) / 4, by omega⟩
      · rw [(eA _ _).1, (eA _ _).1]; rl
      · rw [(eA _ _).2.1, (eA _ _).2.1]; rl
      · rw [(eA _ _).2.2.1, (eA _ _).2.2.1]; rl
      · rw [(eA _ _).2.2.2, (eA _ _).2.2.2]; rl
    · intro n hn hl
      rw [hu]
      rcases (show n = 8 ∨ 9 ≤ n by omega) with rfl | h
      · rw [show 8 + 4 = 12 + 4 * 0 by omega, (eA _ _).2.2.2, eA' (by omega)]; rl
      obtain ⟨r, rfl | rfl | rfl | rfl⟩ : ∃ r, n = 9 + 4 * r ∨ n = 10 + 4 * r ∨ n = 11 + 4 * r ∨ n = 12 + 4 * r := ⟨(n - 9) / 4, by omega⟩
      · rw [show 9 + 4 * r + 4 = 9 + 4 * (r + 1) by omega, (eA _ _).1, (eA _ _).1]; rl
      · rw [show 10 + 4 * r + 4 = 10 + 4 * (r + 1) by omega, (eA _ _).2.1, (eA _ _).2.1]; rl
      · rw [show 11 + 4 * r + 4 = 11 + 4 * (r + 1) by omega, (eA _ _).2.2.1, (eA _ _).2.2.1]; rl
      · rw [show 12 + 4 * r + 4 = 12 + 4 * (r + 1) by omega, (eA _ _).2.2.2, (eA _ _).2.2.2]; rl
    · exact gap_of (d := 2) (by omega) (Or.inl (by rw [hu]; exact pl _ _ (by omega)))
        (Or.inr (by rw [hu]; exact pl _ (j + 1) (by omega)))
    · intro m a b
      refine ⟨?_, mem_three (pl _ j (by omega)) (by omega) (by omega)⟩
      rcases (show j = 3 ∨ 4 ≤ j by omega) with rfl | h
      · exact mem_three (u := 8) (eA' (by omega)) (by omega) (by omega)
      · exact mem_three (u := 2 * (j - 1) + 3) (pl _ (j - 1) (by omega)) (by omega) (by omega)

theorem shift_Xk {k j : ℕ} (h1 : 2 ≤ j) (h2 : j + 1 < k) : Shift k j (X k) (j + 7) (j + 9) 2 := by
  have hu : up2 j (X k) = X (k + 2) := up2_ge (by omega)
  have hl : ∀ k, k ≠ 1 → len k (X k) = k + 7 := fun k hk => by simp [len, hk]
  refine ⟨by rw [hu, hl (k + 2) (by omega), hl k (by omega)]; try omega, by omega, by rw [hl _ (by omega)]; omega, by omega, by omega, by omega,
    by rw [hl k (by omega)]; omega, ?_, ?_, ?_, ?_⟩
  · intro n hn
    rw [hu]
    rcases Nat.lt_or_ge n 8 with h | h
    · rw [eK' (k := k + 2) (by omega) h, eK' (k := k) (by omega) h]
      interval_cases n <;> rl
    · rw [eK (k := k + 2) (by omega) h, eK (k := k) (by omega) h]; rl
  · intro n hn _
    rw [hu, eK (k := k + 2) (n := n + 2) (by omega) (by omega), eK (k := k) (n := n) (by omega) (by omega)]; rl
  · exact gap_of (d := 1) (by omega) (Or.inl (by rw [hu, eK (by omega) (by omega)]; congr 1))
      (Or.inr (by rw [hu, eK (by omega) (by omega)]; congr 1))
  · intro m a b
    exact ⟨mem_three (u := j + 6) ((eK (by omega) (by omega)).trans (by congr 1)) (by omega) (by omega),
      mem_three (u := j + 7) ((eK (by omega) (by omega)).trans (by congr 1)) (by omega) (by omega)⟩

/-- the sheets between the first and the last one -/
theorem shift_Xm {k i j : ℕ} (hi : 2 ≤ i) (hik : i < k) (h1 : 2 ≤ j) (h2 : j + 1 < k) : ∃ z w s, Shift k j (X i) z w s := by
  have hl : ∀ k, i ≠ k → len k (X i) = 2 * k + 8 - i := fun k h => by simp [len, h, show i ≠ 1 by omega]
  have i1 : i ≠ 1 := by omega
  have ik : i ≠ k := by omega
  have ik' : i ≠ k + 2 := by omega
  -- the places of an entry after the sheet `i + 1`
  have blocks : ∀ n, 10 + i ≤ n → ∃ r, n = 10 + i + 4 * r ∨ n = 11 + i + 4 * r ∨ n = 12 + i + 4 * r ∨ n = 13 + i + 4 * r :=
    fun n h => ⟨(n - 10 - i) / 4, by omega⟩
  rcases Nat.lt_or_ge i j with hij | hij
  · have hu : up2 j (X i) = X i := up2_lt hij
    have hj' : i + 1 = j ∨ i + 1 < j := by omega
    have head : ∀ n < 10, Rl j (X i) (ent (k + 2) (X i) n) (ent k (X i) n) := by
      intro n hn
      rcases Nat.mod_two_eq_zero_or_one i with h | h
      · rw [eM0 i1 ik' h hn, eM0 i1 ik h hn]
        interval_cases n <;> rcases hj' with rfl | hj' <;> rl
      · rw [eM1 i1 ik' h hn, eM1 i1 ik h hn]
        interval_cases n <;> rcases hj' with rfl | hj' <;> rl
    have front : ∀ n < 10 + i, Rl j (X i) (ent (k + 2) (X i) n) (ent k (X i) n) := by
      intro n hn
      rcases Nat.lt_or_ge n 10 with h | h
      · exact head n h
      rcases (show n = 9 + i ∨ n < 9 + i by omega) with rfl | h'
      · rw [eMb i1 ik' (by omega), eMb i1 ik (by omega)]; rcases hj' with rfl | hj' <;> rl
      · rw [eMu i1 ik' h h', eMu i1 ik h h']; rl
    have back : ∀ n, 10 + i ≤ n → (∀ r, n = 10 + i + 4 * r → j ≤ i + 2 + 2 * r) → (∀ r, n = 12 + i + 4 * r → j ≤ i + 3 + 2 * r) →
        Rl j (X i) (ent (k + 2) (X i) (n + 4)) (ent k (X i) n) := by
      intro n hn b1 b2
      obtain ⟨r, rfl | rfl | rfl | rfl⟩ := blocks n hn
      · have := b1 r rfl
        rw [show 10 + i + 4 * r + 4 = 10 + i + 4 * (r + 1) by omega, (eMz i1 ik' (by omega) _).1, (eMz i1 ik (by omega) _).1]; rl
      · rw [show 11 + i + 4 * r + 4 = 11 + i + 4 * (r + 1) by omega, (eMz i1 ik' (by omega) _).2.1, (eMz i1 ik (by omega) _).2.1]; rl
      · have := b2 r rfl
        rw [show 12 + i + 4 * r + 4 = 12 + i + 4 * (r + 1) by omega, (eMz i1 ik' (by omega) _).2.2.1, (eMz i1 ik (by omega) _).2.2.1]; rl
      · rw [show 13 + i + 4 * r + 4 = 13 + i + 4 * (r + 1) by omega, (eMz i1 ik' (by omega) _).2.2.2, (eMz i1 ik (by omega) _).2.2.2]; rcases hj' with rfl | hj' <;> rl
    rcases (show j = i + 1 ∨ i + 2 ≤ j by omega) with rfl | hj
    · refine ⟨10 + i, 14 + i, 4, ⟨by rw [hu, hl _ ik, hl _ ik']; omega, by omega, by rw [hl _ ik]; omega, by omega, by omega, by omega,
        by rw [hl _ ik]; omega, ?_, ?_, ?_, ?_⟩⟩
      · intro n hn; rw [hu]; exact front n hn
      · intro n hn _; rw [hu]; exact back n (by omega) (fun r _ => by omega) (fun r _ => by omega)
      · rw [show 14 + i = 10 + i + 3 + 1 by omega]
        exact gap_of (d := 3) (by omega) (Or.inr (by rw [hu]; exact (eMz i1 ik' (by omega) 0).1))
          (Or.inl (by rw [hu, show 10 + i + 3 = 13 + i + 4 * 0 by omega]; exact (eMz i1 ik' (by omega) 0).2.2.2))
      · intro m a b
        exact ⟨by simp, mem_three (u := 9 + i) (eMb i1 ik (by omega)) (by omega) (by omega)⟩
    · have pl : ∀ k t, i ≠ k → i + 2 ≤ t → ent k (X i) (2 * t + 6 - i) = X t := by
        intro k t hk ht
        obtain ⟨r, rfl | rfl⟩ : ∃ r, t = i + 2 + 2 * r ∨ t = i + 3 + 2 * r := ⟨(t - i - 2) / 2, by omega⟩
        · rw [show 2 * (i + 2 + 2 * r) + 6 - i = 10 + i + 4 * r by omega, (eMz i1 hk (by omega) _).1]
        · rw [show 2 * (i + 3 + 2 * r) + 6 - i = 12 + i + 4 * r by omega, (eMz i1 hk (by omega) _).2.2.1]
      refine ⟨2 * j + 6 - i, 2 * j + 9 - i, 4, ⟨by rw [hu, hl _ ik, hl _ ik']; omega, by omega, by rw [hl _ ik]; omega, by omega, by omega, by omega,
        by rw [hl _ ik]; omega, ?_, ?_, ?_, ?_⟩⟩
      · intro n hn
        rw [hu]
        rcases Nat.lt_or_ge n (10 + i) with h | h
        · exact front n h
        obtain ⟨r, rfl | rfl | rfl | rfl⟩ := blocks n h
        · rw [(eMz i1 ik' (by omega) _).1, (eMz i1 ik (by omega) _).1]; rl
        · rw [(eMz i1 ik' (by omega) _).2.1, (eMz i1 ik (by omega) _).2.1]; rl
        · rw [(eMz i1 ik' (by omega) _).2.2.1, (eMz i1 ik (by omega) _).2.2.1]; rl
        · rw [(eMz i1 ik' (by omega) _).2.2.2, (eMz i1 ik (by omega) _).2.2.2]; rl
      · intro n hn _
        rw [hu]
        rcases (show n = 9 + i ∨ 10 + i ≤ n by omega) with rfl | h
        · rw [show 9 + i + 4 = 13 + i + 4 * 0 by omega, (eMz i1 ik' (by omega) _).2.2.2, eMb i1 ik (by omega)]; rl
        · exact back n h (fun r _ => by omega) (fun r _ => by omega)
      · rw [show 2 * j + 9 - i = 2 * j + 6 - i + 2 + 1 by omega]
        exact gap_of (d := 2) (by omega) (Or.inl (by rw [hu]; exact pl _ _ ik' hj))
          (Or.inr (by rw [hu, show 2 * j + 6 - i + 2 = 2 * (j + 1) + 6 - i by omega]; exact pl _ _ ik' (by omega)))
      · intro m a b
        refine ⟨?_, mem_three (pl _ j ik hj) (by omega) (by omega)⟩
        rcases (show j = i + 2 ∨ i + 3 ≤ j by omega) with rfl | h
        · exact mem_three (u := 9 + i) (eMb i1 ik (by omega)) (by omega) (by omega)
        · exact mem_three (u := 2 * (j - 1) + 6 - i) (pl _ (j - 1) ik (by omega)) (by omega) (by omega)
  · have hu : up2 j (X i) = X (i + 2) := up2_ge hij
    have hl' : len (k + 2) (X (i + 2)) = 2 * (k + 2) + 8 - (i + 2) := by simp [len, show i ≠ k by omega]
    have j1 : i + 2 ≠ 1 := by omega
    have jk : i + 2 ≠ k + 2 := by omega
    refine ⟨j + 9, j + 11, 2, ⟨by rw [hu, hl _ ik, hl']; omega, by omega, by rw [hl _ ik]; omega, by omega, by omega, by omega,
      by rw [hl _ ik]; omega, ?_, ?_, ?_, ?_⟩⟩
    · intro n hn
      rw [hu]
      rcases Nat.lt_or_ge n 10 with h | h
      · rcases Nat.mod_two_eq_zero_or_one i with h' | h'
        · rw [eM0 j1 jk (by omega) h, eM0 i1 ik h' h]
          rcases hij.eq_or_lt with rfl | hij <;> interval_cases n <;> rl
        · rw [eM1 j1 jk (by omega) h, eM1 i1 ik h' h]
          rcases hij.eq_or_lt with rfl | hij <;> interval_cases n <;> rl
      · rw [eMu j1 jk h (by omega), eMu i1 ik h (by omega)]; rl
    · intro n hn _
      rw [hu]
      rcases Nat.lt_or_ge n (9 + i) with h | h
      · rw [eMu (n := n + 2) j1 jk (by omega) (by omega), eMu i1 ik (by omega) h]; rl
      rcases h.eq_or_lt with rfl | h
      · rw [show 9 + i + 2 = 9 + (i + 2) by omega, eMb j1 jk (by omega), eMb i1 ik (by omega)]; rl
      obtain ⟨r, rfl | rfl | rfl | rfl⟩ := blocks n (by omega)
      · rw [show 10 + i + 4 * r + 2 = 10 + (i + 2) + 4 * r by omega, (eMz j1 jk (by omega) _).1, (eMz i1 ik (by omega) _).1]; rl
      · rw [show 11 + i + 4 * r + 2 = 11 + (i + 2) + 4 * r by omega, (eMz j1 jk (by omega) _).2.1, (eMz i1 ik (by omega) _).2.1]; rcases hij.eq_or_lt with rfl | hij <;> rl
      · rw [show 12 + i + 4 * r + 2 = 12 + (i + 2) + 4 * r by omega, (eMz j1 jk (by omega) _).2.2.1, (eMz i1 ik (by omega) _).2.2.1]; rl
      · rw [show 13 + i + 4 * r + 2 = 13 + (i + 2) + 4 * r by omega, (eMz j1 jk (by omega) _).2.2.2, (eMz i1 ik (by omega) _).2.2.2]; rl
    · exact gap_of (d := 1) (by omega) (Or.inl (by rw [hu, eMu j1 jk (by omega) (by omega)]; congr 1))
        (Or.inr (by rw [hu, eMu j1 jk (by omega) (by omega)]; congr 1))
    · intro m a b
      refine ⟨mem_three (u := j + 8) ((eMu i1 ik (by omega) (by omega)).trans (by congr 1)) (by omega) (by omega), ?_⟩
      rcases hij.eq_or_lt with rfl | h
      · simp
      · exact mem_three (u := j + 9) ((eMu i1 ik (by omega) (by omega)).trans (by congr 1)) (by omega) (by omega)

/-- **All faces.** -/
theorem shift_all {k j : ℕ} (hk : k % 2 = 0) (h1 : 2 ≤ j) (h2 : j + 1 < k) {F : Pl} (hF : InPl k F) : ∃ z w s, Shift k j F z w s := by
  obtain ⟨q, rfl⟩ : ∃ q, k = 2 * q := ⟨k / 2, by omega⟩
  cases F with
  | X i =>
    obtain ⟨i1, i2⟩ := hF
    rcases i1.eq_or_lt with rfl | i1
    · exact shift_X1 h1 (by omega)
    rcases i2.eq_or_lt with rfl | i2
    · exact ⟨_, _, _, shift_Xk h1 h2⟩
    · exact shift_Xm i1 i2 h1 h2
  | Y1 => exact ⟨_, _, _, shift_Y1 h1 (by omega)⟩
  | Y2 => exact ⟨_, _, _, shift_Y2 h1 (by omega)⟩
  | Z1 => exact ⟨_, _, _, shift_Z1 h1 (by omega)⟩
  | Z2 => exact ⟨_, _, _, shift_Z2 h1 (by omega)⟩
  | P1 => exact ⟨_, _, _, shift_P1 h1 (by omega)⟩
  | P2 => exact ⟨_, _, _, shift_P2 h1 (by omega)⟩

end PairwiseAdjacentFaces.EvenRule
