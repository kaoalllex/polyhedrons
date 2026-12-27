import PairwiseAdjacentFaces.EvenRule

/-!
# The even rule: the contours of the sheets

Two facts about the explicit lists, for every even `k`: which pairs of planes are the corners of a sheet,
and that an edge of the sheet `j` on an earlier sheet `i` is an edge of the sheet `i` on the sheet `j`.
-/

namespace PairwiseAdjacentFaces.EvenRule

open Pl

/-! ### Consecutive entries of cyclic lists -/

/-- The list followed by its first two entries. -/
def cl (L : List Pl) : List Pl := L ++ L.take 2

theorem cl_get {L : List Pl} (hL : 2 ≤ L.length) {n : ℕ} (hn : n < (cl L).length) :
    (cl L)[n] = L[n % L.length]'(Nat.mod_lt _ (by omega)) := by
  have hn' : n < L.length + 2 := by simpa [cl, hL] using hn
  simp only [cl, List.getElem_append]
  split_ifs with h
  · congr 1; exact (Nat.mod_eq_of_lt h).symm
  · rw [List.getElem_take]
    congr 1
    rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]

/-- `T` holds for every three consecutive entries. -/
def AllTri (T : Pl → Pl → Pl → Prop) : List Pl → Prop
  | A :: B :: C :: r => T A B C ∧ AllTri T (B :: C :: r)
  | _ => True

variable {T : Pl → Pl → Pl → Prop}

@[simp] theorem allTri_cons {A B C : Pl} {r : List Pl} :
    AllTri T (A :: B :: C :: r) ↔ T A B C ∧ AllTri T (B :: C :: r) := Iff.rfl
@[simp] theorem allTri_two {A B : Pl} : AllTri T [A, B] := trivial

theorem allTri_append {x y : Pl} {r : List Pl} (h : AllTri T (x :: y :: r)) :
    ∀ l : List Pl, AllTri T (l ++ [x, y]) → AllTri T (l ++ x :: y :: r)
  | [], _ => h
  | [_], h' => ⟨h'.1, h⟩
  | [_, _], h' => ⟨h'.1, h'.2.1, h⟩
  | _ :: B :: C :: l, h' => ⟨h'.1, allTri_append h (B :: C :: l) h'.2⟩

theorem allTri_get : ∀ (l : List Pl) (_ : AllTri T l) (n : ℕ) (h : n + 2 < l.length),
    T (l[n]) (l[n + 1]) (l[n + 2])
  | [], _, _, h => by simp at h
  | [_], _, _, h => by simp at h
  | [_, _], _, _, h => by simp at h
  | _ :: _ :: _ :: _, h', 0, _ => h'.1
  | _ :: B :: C :: r, h', n + 1, h => allTri_get (B :: C :: r) h'.2 n (by simpa using h)

theorem fin_add_val {n : ℕ} [NeZero n] (m : Fin n) (c : ℕ) : (m + Fin.ofNat n c).val = (m.val + c) % n := by
  simp [Fin.val_add]

/-- From the closed list to the cyclic list. -/
theorem tri_of_all {L : List Pl} [NeZero L.length] (hL : 2 ≤ L.length) (h : AllTri T (cl L)) (m : Fin L.length) :
    T (L.get m) (L.get (m + 1)) (L.get (m + 1 + 1)) := by
  have hc : (cl L).length = L.length + 2 := by simp [cl, hL]
  have := allTri_get _ h m.val (by omega)
  rw [cl_get hL, cl_get hL, cl_get hL] at this
  convert this using 2 <;> simp [Fin.val_add, Nat.mod_eq_of_lt m.2, Nat.add_assoc]

theorem infix_get {L : List Pl} [NeZero L.length] (hL : 2 ≤ L.length) {A B C : Pl} (h : [A, B, C] <:+: cl L) :
    ∃ m : Fin L.length, L.get m = A ∧ L.get (m + 1) = B ∧ L.get (m + 1 + 1) = C := by
  have hc : (cl L).length = L.length + 2 := by simp [cl, hL]
  obtain ⟨s, t, e⟩ := h
  have hl := congrArg List.length e
  simp only [List.length_append, List.length_cons, List.length_nil, hc] at hl
  have hs : s.length < L.length := by omega
  have key : ∀ n (hn : n < 3), (cl L)[s.length + n]'(by omega) = [A, B, C][n] := by
    intro n hn
    simp only [← e]
    rw [List.getElem_append_left (by simp; omega), List.getElem_append_right (by omega)]
    simp
  refine ⟨⟨s.length, hs⟩, ?_, ?_, ?_⟩
  · have := key 0 (by omega)
    rw [cl_get hL] at this
    rw [show A = [A, B, C][0] from rfl, ← this]
    simp [Nat.mod_eq_of_lt hs]
  · have := key 1 (by omega)
    rw [cl_get hL] at this
    rw [show B = [A, B, C][1] from rfl, ← this]
    simp [Fin.val_add]
  · have := key 2 (by omega)
    rw [cl_get hL] at this
    rw [show C = [A, B, C][2] from rfl, ← this]
    simp [Fin.val_add, Nat.add_assoc]

/-! ### The building blocks -/

theorem up_succ (s n : ℕ) : up s (n + 1) = X s :: up (s + 1) n := by simp [up, List.range'_succ]
theorem up_zero (s : ℕ) : up s 0 = [] := rfl

theorem allTri_up {w b : Pl} : ∀ (n s : ℕ), (n = 0 → T w (X s) b) → (0 < n → T w (X s) (X (s + 1))) →
    (∀ r, s ≤ r → r + 2 ≤ s + n → T (X r) (X (r + 1)) (X (r + 2))) →
    (0 < n → T (X (s + n - 1)) (X (s + n)) b) → AllTri T (w :: up s (n + 1) ++ [b])
  | 0, s, h0, _, _, _ => by simpa [up_succ, up_zero] using h0 rfl
  | n + 1, s, _, h1, h2, h3 => by
    have ih := allTri_up (w := X s) (b := b) n (s + 1) (by
        rintro rfl; exact h3 (by omega)) (fun hn => h2 s le_rfl (by omega))
      (fun r hr hr' => h2 r (by omega) (by omega))
      (fun hn => by have := h3 (by omega); convert this using 2 <;> omega)
    rw [up_succ] at ih ⊢
    exact ⟨h1 (by omega), ih⟩

theorem allTri_zig {a b y z : Pl} : ∀ (m c : ℕ) (w : Pl), (m = 0 → T w b y) → (0 < m → T w b (X c)) →
    (∀ r < m, T b (X (c + 2 * r)) a ∧ T (X (c + 2 * r)) a (X (c + 2 * r + 1)) ∧ T a (X (c + 2 * r + 1)) b) →
    (∀ r, r + 1 < m → T (X (c + 2 * r + 1)) b (X (c + 2 * r + 2))) →
    (0 < m → T (X (c + 2 * m - 1)) b y) → T b y z → AllTri T (w :: b :: (zig a b c m ++ [y, z]))
  | 0, c, w, h0, _, _, _, _, h5 => ⟨h0 rfl, h5, trivial⟩
  | m + 1, c, w, _, h1, h2, h3, h4, h5 => by
    have ih := allTri_zig (a := a) (b := b) (y := y) (z := z) m (c + 2) (X (c + 1)) (by
        rintro rfl; exact h4 (by omega)) (fun hm => h3 0 (by omega))
      (fun r hr => by rw [show c + 2 + 2 * r = c + 2 * (r + 1) by omega]; exact h2 (r + 1) (by omega))
      (fun r hr => by rw [show c + 2 + 2 * r = c + 2 * (r + 1) by omega]; exact h3 (r + 1) (by omega))
      (fun hm => by have := h4 (by omega); convert this using 2; omega) h5
    obtain ⟨a1, a2, a3⟩ := h2 0 (by omega)
    exact ⟨h1 (by omega), a1, a2, a3, ih⟩

theorem zig_infix {a b : Pl} : ∀ (m c r : ℕ), r < m →
    ∃ l, b :: zig a b c m = l ++ b :: X (c + 2 * r) :: a :: X (c + 2 * r + 1) :: b :: zig a b (c + 2 * r + 2) (m - r - 1)
  | 0, _, _, h => by omega
  | m + 1, c, 0, _ => ⟨[], by simp [zig]⟩
  | m + 1, c, r + 1, h => by
    obtain ⟨l, e⟩ := zig_infix (a := a) (b := b) m (c + 2) r (by omega)
    refine ⟨b :: X c :: a :: X (c + 1) :: l, ?_⟩
    rw [zig, e]
    have e1 : c + 2 + 2 * r = c + 2 * (r + 1) := by omega
    have e2 : m - r - 1 = m + 1 - (r + 1) - 1 := by omega
    simp [e1, e2]

theorem up_infix : ∀ (n s r : ℕ), s ≤ r → r + 1 < s + n → [X r, X (r + 1)] <:+: up s n
  | 0, _, _, _, _ => by omega
  | 1, _, _, _, _ => by omega
  | n + 2, s, r, h1, h2 => by
    rcases h1.eq_or_lt with rfl | h
    · rw [up_succ, up_succ]; exact ⟨[], _, rfl⟩
    · rw [up_succ]; exact (up_infix (n + 1) (s + 1) r h (by omega)).trans (List.suffix_cons _ _).isInfix

theorem zig_last {a b : Pl} : ∀ (m c : ℕ), ∃ l, b :: zig a b c m = l ++ [b]
  | 0, _ => ⟨[], rfl⟩
  | m + 1, c => by
    obtain ⟨l, e⟩ := zig_last (a := a) (b := b) m (c + 2)
    exact ⟨b :: X c :: a :: X (c + 1) :: l, by rw [zig, e]; rfl⟩

theorem up_last (s n : ℕ) : up s (n + 1) = up s n ++ [X (s + n)] := by
  simp [up, List.range'_1_concat]

/-! ### The kinds of corners, and what an edge asks of the earlier sheet -/

/-- The corners of the sheet `j`: its two other planes, in one order. -/
inductive Kind (k j : ℕ) : Pl → Pl → Prop
  | sheets (s : ℕ) : 1 ≤ s → s + 1 < j → Kind k j (X s) (X (s + 1))
  | before (u : ℕ) : 2 ≤ j → j < u → u ≤ k → Kind k j (X (j - 1)) (X u)
  | after (u : ℕ) : j + 1 < u → u ≤ k → Kind k j (X (j + 1)) (X u)
  | beforeU (U : Pl) : 2 ≤ j → U ∈ [Y1, Y2, Z1, Z2, P1, P2] → Kind k j (X (j - 1)) U
  | afterU (U : Pl) : j + 1 ≤ k → U ∈ [Y1, Y2, Z1, Z2, P1, P2] → Kind k j (X (j + 1)) U
  | first : 2 ≤ j → Kind k j (X 1) Z1
  | one (u : ℕ) : j = 1 → 2 ≤ u → u ≤ k → Kind k j (X u) Z1
  | oneU (U V : Pl) : (U, V) ∈ [(Y2, P2), (Y1, P2), (Z2, Z1)] → j = 1 → Kind k j U V
  | two (U V : Pl) : (U, V) ∈ [(Y1, Z2), (Y1, Y2), (Z2, P1), (P1, Z1), (P1, P2)] → Kind k j U V

/-- `A`, sheet `j`, `C` are neighbours in the contour of the sheet `i`, in one of the two directions. -/
def Adj (k i j : ℕ) (A C : Pl) : Prop :=
  [A, X j, C] <:+: cl (contour k (X i)) ∨ [C, X j, A] <:+: cl (contour k (X i))

theorem Adj.symm {k i j : ℕ} {A C : Pl} (h : Adj k i j A C) : Adj k i j C A := Or.symm h

/-- What three neighbours in the contour of the sheet `j` have to satisfy. -/
def Good (k j : ℕ) (A B C : Pl) : Prop :=
  (Kind k j A B ∨ Kind k j B A) ∧ A ≠ C ∧ ∀ i, 1 ≤ i → i < j → B = X i → Adj k i j A C

/-- the plane before the sheet `i + 1` in the contour of the sheet `i` -/
def prev (i : ℕ) : Pl := if i = 1 then Z1 else X (i - 1)

/-! ### The contours by parity -/

theorem contour_one (m : ℕ) : contour (2 * m + 2) (X 1) = contourOne m := by
  simp [contour]

theorem contour_even {i : ℕ} (hi : i % 2 = 0) (m : ℕ) : contour (i + 2 + 2 * m) (X i) = contourEven i m := by
  have e : (i + 2 + 2 * m - i - 2) / 2 = m := by omega
  simp only [contour, hi, e]
  rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_true]

theorem contour_odd {i : ℕ} (hi : i % 2 = 1) (h1 : i ≠ 1) (m : ℕ) :
    contour (i + 1 + 2 * m) (X i) = contourOdd i m := by
  have e : (i + 1 + 2 * m - i - 1) / 2 = m := by omega
  simp only [contour, hi, e]
  rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_eq_right (by omega)]

theorem contour_last {k : ℕ} (hk : 2 ≤ k) : contour k (X k) = contourLast k := by
  simp only [contour]
  rw [ite_eq_right (by omega), ite_eq_left le_rfl]

/-- The end of the contour of an odd sheet. -/
theorem tail_odd {i : ℕ} (hi : i % 2 = 1) (m : ℕ) : ∃ H y, cl (contour (i + 1 + 2 * m) (X i)) =
    H ++ prev i :: X (i + 1) :: zig (prev i) (X (i + 1)) (i + 2) m ++ [P1, y] := by
  rcases eq_or_ne i 1 with rfl | h1
  · rw [show 1 + 1 + 2 * m = 2 * m + 2 by omega, contour_one]
    exact ⟨[P1, P2, X 2, Y2, P2, Y1, Z2], P2, by simp [cl, contourOne, prev]⟩
  · obtain ⟨n, rfl⟩ : ∃ n, i = n + 2 := ⟨i - 2, by omega⟩
    rw [contour_odd hi h1]
    refine ⟨[P1, X (n + 1), P2, X (n + 3), Y2, X (n + 1), Y1, Z2, X (n + 1), Z1] ++ up 1 n, X (n + 1), ?_⟩
    simp [cl, contourOdd, prev, up_last, Nat.add_comm 1 n]

/-- The end of the contour of an even sheet. -/
theorem tail_even {i : ℕ} (hi : i % 2 = 0) (h0 : i ≠ 0) (m : ℕ) : ∃ H, cl (contour (i + 2 + 2 * m) (X i)) =
    H ++ prev i :: X (i + 1) :: zig (prev i) (X (i + 1)) (i + 2) m ++ [X (i + 2 + 2 * m), prev i, P1, X (i + 1)] := by
  obtain ⟨n, rfl⟩ : ∃ n, i = n + 2 := ⟨i - 2, by omega⟩
  rw [contour_even hi]
  refine ⟨[P1, X (n + 3), P2, X (n + 1), Y2, X (n + 3), Y1, Z2, X (n + 3), Z1] ++ up 1 n, ?_⟩
  simp [cl, contourEven, prev, up_last, Nat.add_comm 1 n]

/-! ### Edges of earlier sheets -/

section Facts

variable {k i : ℕ}

theorem odd_eq (hk : k % 2 = 0) (hi : i % 2 = 1) (h : i < k) : ∃ m, k = i + 1 + 2 * m := ⟨(k - i - 1) / 2, by omega⟩
theorem even_eq (hk : k % 2 = 0) (hi : i % 2 = 0) (h : i < k) : ∃ m, k = i + 2 + 2 * m := ⟨(k - i - 2) / 2, by omega⟩

theorem adj_even (hk : k % 2 = 0) (hi : i % 2 = 0) (h : i < k) :
    Adj k i (i + 1) P1 P2 ∧ Adj k i (i + 1) Y2 Y1 ∧ Adj k i (i + 1) Z2 Z1 := by
  obtain ⟨m, rfl⟩ := even_eq hk hi h
  simp only [Adj, contour_even hi]
  exact ⟨Or.inl ⟨[], _, rfl⟩, Or.inl ⟨[P1, X (i + 1), P2, X (i - 1)], _, rfl⟩,
    Or.inl ⟨[P1, X (i + 1), P2, X (i - 1), Y2, X (i + 1), Y1], _, rfl⟩⟩

theorem adj_odd (hk : k % 2 = 0) (hi : i % 2 = 1) (h : i < k) : Adj k i (i + 1) P2 Y2 := by
  obtain ⟨m, rfl⟩ := odd_eq hk hi h
  rcases eq_or_ne i 1 with rfl | h1
  · simp only [Adj, show 1 + 1 + 2 * m = 2 * m + 2 by omega, contour_one]
    exact Or.inl ⟨[P1], _, rfl⟩
  · simp only [Adj, contour_odd hi h1]
    exact Or.inl ⟨[P1, X (i - 1)], _, rfl⟩

theorem adj_next (hk : k % 2 = 0) (h0 : i ≠ 0) (h : i + 2 ≤ k) : Adj k i (i + 1) (prev i) (X (i + 2)) := by
  rcases Nat.mod_two_eq_zero_or_one i with hi | hi
  · obtain ⟨m, rfl⟩ := even_eq hk hi (by omega)
    obtain ⟨H, e⟩ := tail_even hi h0 m
    simp only [Adj, e]
    cases m with
    | zero => exact Or.inl ⟨H, [prev i, P1, X (i + 1)], by simp [zig]⟩
    | succ m => exact Or.inl ⟨H, _, by simp only [zig, List.append_assoc, List.cons_append, List.nil_append]; rfl⟩
  · obtain ⟨m, rfl⟩ := odd_eq hk hi (by omega)
    obtain ⟨H, y, e⟩ := tail_odd hi m
    simp only [Adj, e]
    cases m with
    | zero => omega
    | succ m => exact Or.inl ⟨H, _, by simp only [zig, List.append_assoc, List.cons_append, List.nil_append]; rfl⟩

theorem adj_far (hk : k % 2 = 0) (h0 : i ≠ 0) {r : ℕ} (h : i + 4 + 2 * r ≤ k) :
    Adj k i (i + 1) (X (i + 3 + 2 * r)) (X (i + 4 + 2 * r)) := by
  have e1 : i + 2 + 2 * r + 1 = i + 3 + 2 * r := by omega
  have e2 : i + 2 + 2 * r + 2 = i + 4 + 2 * r := by omega
  rcases Nat.mod_two_eq_zero_or_one i with hi | hi
  · obtain ⟨m, rfl⟩ := even_eq hk hi (by omega)
    obtain ⟨H, e⟩ := tail_even hi h0 m
    obtain ⟨l, e'⟩ := zig_infix (a := prev i) (b := X (i + 1)) m (i + 2) r (by omega)
    simp only [Adj, e, e', e1, e2]
    obtain hm | ⟨q, hm⟩ : m - r - 1 = 0 ∨ ∃ q, m - r - 1 = q + 1 := by
      rcases Nat.eq_zero_or_pos (m - r - 1) with h | h
      · exact Or.inl h
      · exact Or.inr ⟨m - r - 1 - 1, by omega⟩
    · have : m = r + 1 := by omega
      subst this
      refine Or.inl ⟨H ++ prev i :: l ++ [X (i + 1), X (i + 2 + 2 * r), prev i], [prev i, P1, X (i + 1)], ?_⟩
      rw [hm, show i + 2 + 2 * (r + 1) = i + 4 + 2 * r by omega]
      simp [zig]
    · refine Or.inl ⟨H ++ prev i :: l ++ [X (i + 1), X (i + 2 + 2 * r), prev i], prev i :: X (i + 4 + 2 * r + 1) :: X (i + 1) ::
        zig (prev i) (X (i + 1)) (i + 4 + 2 * r + 2) q ++ [X (i + 2 + 2 * m), prev i, P1, X (i + 1)], ?_⟩
      rw [hm]
      simp [zig]
  · obtain ⟨m, rfl⟩ := odd_eq hk hi (by omega)
    obtain ⟨H, y, e⟩ := tail_odd hi m
    obtain ⟨l, e'⟩ := zig_infix (a := prev i) (b := X (i + 1)) m (i + 2) r (by omega)
    simp only [Adj, e, e', e1, e2]
    obtain ⟨q, hm⟩ : ∃ q, m - r - 1 = q + 1 := ⟨m - r - 1 - 1, by omega⟩
    refine Or.inl ⟨H ++ prev i :: l ++ [X (i + 1), X (i + 2 + 2 * r), prev i], prev i :: X (i + 4 + 2 * r + 1) :: X (i + 1) ::
      zig (prev i) (X (i + 1)) (i + 4 + 2 * r + 2) q ++ [P1, y], ?_⟩
    rw [hm]
    simp [zig]

theorem adj_end (hk : k % 2 = 0) (hi : i % 2 = 1) (h : i + 1 < k) : Adj k i (i + 1) (X k) P1 := by
  obtain ⟨m, rfl⟩ := odd_eq hk hi (by omega)
  obtain ⟨H, y, e⟩ := tail_odd hi m
  obtain ⟨q, rfl⟩ : ∃ q, m = q + 1 := ⟨m - 1, by omega⟩
  obtain ⟨l, e'⟩ := zig_infix (a := prev i) (b := X (i + 1)) (q + 1) (i + 2) q (by omega)
  simp only [Adj, e, e']
  refine Or.inl ⟨H ++ prev i :: l ++ [X (i + 1), X (i + 2 + 2 * q), prev i], [y], ?_⟩
  rw [show q + 1 - q - 1 = 0 by omega, show i + 1 + 2 * (q + 1) = i + 2 + 2 * q + 1 by omega]
  simp [zig]

theorem adj_end' (hi : i % 2 = 1) : Adj (i + 1) i (i + 1) (prev i) P1 := by
  obtain ⟨H, y, e⟩ := tail_odd hi 0
  rw [Nat.mul_zero, Nat.add_zero] at e
  simp only [Adj, e]
  exact Or.inl ⟨H, [y], by simp [zig]⟩

/-- Every later sheet but the next one lies between the same two planes. -/
theorem adj_later (hk : k % 2 = 0) (h0 : i ≠ 0) {j : ℕ} (hj : i + 2 ≤ j) (h : j ≤ k) :
    Adj k i j (prev i) (X (i + 1)) := by
  have inside : ∀ (m r : ℕ) (H t : List Pl), r < m →
      cl (contour k (X i)) = H ++ prev i :: X (i + 1) :: zig (prev i) (X (i + 1)) (i + 2) m ++ t →
      j = i + 2 + 2 * r ∨ j = i + 2 + 2 * r + 1 → Adj k i j (prev i) (X (i + 1)) := by
    intro m r H t hr e hj
    obtain ⟨l, e'⟩ := zig_infix (a := prev i) (b := X (i + 1)) m (i + 2) r hr
    simp only [Adj, e, e']
    rcases hj with rfl | rfl
    · exact Or.inr ⟨H ++ prev i :: l, X (i + 2 + 2 * r + 1) :: X (i + 1) ::
        zig (prev i) (X (i + 1)) (i + 2 + 2 * r + 2) (m - r - 1) ++ t, by simp⟩
    · exact Or.inl ⟨H ++ prev i :: l ++ [X (i + 1), X (i + 2 + 2 * r)],
        zig (prev i) (X (i + 1)) (i + 2 + 2 * r + 2) (m - r - 1) ++ t, by simp⟩
  rcases Nat.mod_two_eq_zero_or_one i with hi | hi
  · obtain ⟨m, rfl⟩ := even_eq hk hi (by omega)
    obtain ⟨H, e⟩ := tail_even hi h0 m
    rcases h.eq_or_lt with rfl | h
    · obtain ⟨l, e'⟩ := zig_last (a := prev i) (b := X (i + 1)) m (i + 2)
      simp only [Adj, e, e']
      exact Or.inr ⟨H ++ prev i :: l, [P1, X (i + 1)], by simp⟩
    · exact inside m ((j - i - 2) / 2) H _ (by omega) e (by omega)
  · obtain ⟨m, rfl⟩ := odd_eq hk hi (by omega)
    obtain ⟨H, y, e⟩ := tail_odd hi m
    exact inside m ((j - i - 2) / 2) H _ (by omega) e (by omega)

end Facts

end PairwiseAdjacentFaces.EvenRule
