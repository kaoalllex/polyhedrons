import PairwiseAdjacentFaces.EvenRuleContours

/-!
# The even rule: all neighbours in the contours of the sheets

`good`: every three neighbours in the contour of a sheet satisfy `Good`.
-/

namespace PairwiseAdjacentFaces.EvenRule

open Pl

section

variable {k j : ℕ} {A B C : Pl}

/-- The middle plane is not an earlier sheet. -/
theorem good_free (h : Kind k j A B ∨ Kind k j B A) (hne : A ≠ C) (hB : ∀ i, B = X i → j < i) : Good k j A B C :=
  ⟨h, hne, fun i _ hi e => absurd (hB i e) (by omega)⟩

theorem good_sheet {i : ℕ} (h : Kind k j A (X i) ∨ Kind k j (X i) A) (hne : A ≠ C) (ha : Adj k i j A C) :
    Good k j A (X i) C :=
  ⟨h, hne, fun i' _ _ e => by cases e; exact ha⟩

end

/-! Kinds with free indices, for `omega` -/

section

variable {k j x u : ℕ} {U V : Pl}

theorem kS (h1 : 1 ≤ x) (h2 : u = x + 1) (h3 : u < j) : Kind k j (X x) (X u) := by
  subst h2; exact .sheets x h1 h3
theorem kB (h1 : 1 ≤ x) (h2 : j = x + 1) (h3 : j < u) (h4 : u ≤ k) : Kind k j (X x) (X u) := by
  subst h2; exact .before u (by omega) h3 h4
theorem kA (h2 : x = j + 1) (h3 : x < u) (h4 : u ≤ k) : Kind k j (X x) (X u) := by
  subst h2; exact .after u h3 h4
theorem kBU (h : U ∈ [Y1, Y2, Z1, Z2, P1, P2]) (h1 : 1 ≤ x) (h2 : j = x + 1) : Kind k j (X x) U := by
  subst h2; exact .beforeU U (by omega) h
theorem kAU (h : U ∈ [Y1, Y2, Z1, Z2, P1, P2]) (h2 : x = j + 1) (h3 : x ≤ k) : Kind k j (X x) U := by
  subst h2; exact .afterU U h3 h

end

/-- closes `Kind k j A B ∨ Kind k j B A` -/
macro "kind" : tactic => `(tactic| first
  | (refine Or.inl (.two _ _ ?_); simp; done) | (refine Or.inr (.two _ _ ?_); simp; done)
  | (refine Or.inl (kBU ?_ ?_ ?_) <;> [(simp; done); omega; omega])
  | (refine Or.inr (kBU ?_ ?_ ?_) <;> [(simp; done); omega; omega])
  | (refine Or.inl (kAU ?_ ?_ ?_) <;> [(simp; done); omega; omega])
  | (refine Or.inr (kAU ?_ ?_ ?_) <;> [(simp; done); omega; omega])
  | (refine Or.inl (.first ?_); omega) | (refine Or.inr (.first ?_); omega)
  | (refine Or.inl (.one _ ?_ ?_ ?_) <;> omega) | (refine Or.inr (.one _ ?_ ?_ ?_) <;> omega)
  | (refine Or.inl (.oneU _ _ ?_ ?_) <;> [(simp; done); omega]) | (refine Or.inr (.oneU _ _ ?_ ?_) <;> [(simp; done); omega])
  | (refine Or.inl (kB ?_ ?_ ?_ ?_) <;> omega) | (refine Or.inr (kB ?_ ?_ ?_ ?_) <;> omega)
  | (refine Or.inl (kA ?_ ?_ ?_) <;> omega) | (refine Or.inr (kA ?_ ?_ ?_) <;> omega)
  | (refine Or.inl (kS ?_ ?_ ?_) <;> omega))

/-- a triple whose middle plane is not an earlier sheet -/
macro "free" : tactic => `(tactic|
  exact good_free (by kind) (by first | (simp; done) | (simp only [ne_eq, X.injEq]; omega))
    (by intro i h; first | (simp only [X.injEq] at h; omega) | simp at h))

theorem kind_prev {k j n : ℕ} (hn : n + 1 < j) : Kind k j (prev (n + 1)) (X (n + 1)) ∨ Kind k j (X (n + 1)) (prev (n + 1)) := by
  rcases Nat.eq_zero_or_pos n with rfl | h
  · exact Or.inr (by simpa [prev] using Kind.first (by omega))
  · have : prev (n + 1) = X n := by simp [prev, show n ≠ 0 by omega]
    rw [this]; exact Or.inl (.sheets n h hn)

theorem prev_ne (n u : ℕ) (h : n + 1 ≤ u) : prev (n + 1) ≠ X u := by
  unfold prev
  split_ifs
  · simp
  · simp only [ne_eq, X.injEq]; omega

/-- The first sheets one after the other: `Z1, X 1, ..., X (n + 1), b`. -/
theorem good_up {k j n : ℕ} (hk : k % 2 = 0) (hn : n + 1 < j) (hj : j ≤ k) {b : Pl}
    (hb : Good k j (prev (n + 1)) (X (n + 1)) b) : AllTri (Good k j) (Z1 :: up 1 (n + 1) ++ [b]) := by
  refine allTri_up n 1 ?_ ?_ ?_ ?_
  · rintro rfl
    simpa [prev] using hb
  · intro h
    refine good_sheet (Or.inr (.first (by omega))) (by simp) ?_
    have := adj_later (k := k) (i := 1) hk (by omega) (j := j) (by omega) hj
    simpa [prev] using this
  · intro r h1 h2
    refine good_sheet (Or.inl (.sheets r h1 (by omega))) (by simp) ?_
    have := adj_later (k := k) (i := r + 1) hk (by omega) (j := j) (by omega) hj
    simpa [prev, show r ≠ 0 by omega] using this
  · intro h
    rw [show 1 + n - 1 = n by omega, show 1 + n = n + 1 by omega]
    simpa [prev, show n ≠ 0 by omega] using hb

theorem good_one (m : ℕ) : AllTri (Good (2 * m + 2) 1) (cl (contourOne m)) := by
  have V : AllTri (Good (2 * m + 2) 1) (Z1 :: X 2 :: (zig Z1 (X 2) 3 m ++ [P1, P2])) := by
    refine allTri_zig m 3 Z1 ?_ ?_ ?_ ?_ ?_ ?_
    · intro _; free
    · intro _; free
    · intro r hr
      exact ⟨by free, by free, by free⟩
    · intro r hr; free
    · intro _; free
    · free
  have e : cl (contourOne m) = P1 :: P2 :: X 2 :: Y2 :: P2 :: Y1 :: Z2 :: Z1 :: X 2 :: (zig Z1 (X 2) 3 m ++ [P1, P2]) := by
    simp [cl, contourOne]
  rw [e]
  exact ⟨by free, by free, by free, by free, by free, by free, by free, V⟩

theorem good_even {n : ℕ} (hn : n % 2 = 0) (m : ℕ) :
    AllTri (Good (n + 4 + 2 * m) (n + 2)) (cl (contourEven (n + 2) m)) := by
  have hk : (n + 4 + 2 * m) % 2 = 0 := by omega
  have p1 : Adj (n + 4 + 2 * m) (n + 1) (n + 2) P2 Y2 := adj_odd hk (by omega) (by omega)
  have p2 := adj_next (k := n + 4 + 2 * m) (i := n + 1) hk (by omega) (by omega)
  have p3 : Adj (n + 4 + 2 * m) (n + 1) (n + 2) (X (n + 4 + 2 * m)) P1 := adj_end hk (by omega) (by omega)
  have V : AllTri (Good (n + 4 + 2 * m) (n + 2)) (X (n + 1) :: X (n + 3) ::
      (zig (X (n + 1)) (X (n + 3)) (n + 4) m ++ [X (n + 4 + 2 * m), X (n + 1)])) := by
    refine allTri_zig m (n + 4) _ ?_ ?_ ?_ ?_ ?_ ?_
    · intro _; free
    · intro _; free
    · intro r hr
      refine ⟨by free, good_sheet (by kind) (by simp) ?_, by free⟩
      have := adj_far (k := n + 4 + 2 * m) (i := n + 1) hk (by omega) (r := r) (by omega)
      convert this using 2; omega
    · intro r hr; free
    · intro _; free
    · free
  have E : AllTri (Good (n + 4 + 2 * m) (n + 2)) [X (n + 4 + 2 * m), X (n + 1), P1, X (n + 3)] :=
    ⟨good_sheet (by kind) (by simp) p3, by free, trivial⟩
  have V' := allTri_append E (X (n + 1) :: X (n + 3) :: zig (X (n + 1)) (X (n + 3)) (n + 4) m) V
  have U := good_up (k := n + 4 + 2 * m) (j := n + 2) (n := n) hk (by omega) (by omega) (b := X (n + 3))
    (good_sheet (kind_prev (by omega)) (prev_ne _ _ (by omega)) p2)
  rw [up_last, Nat.add_comm 1 n] at U
  have W := allTri_append V' (Z1 :: up 1 n) (by simpa using U)
  have e : cl (contourEven (n + 2) m) = P1 :: X (n + 3) :: P2 :: X (n + 1) :: Y2 :: X (n + 3) :: Y1 :: Z2 :: X (n + 3) ::
      (Z1 :: up 1 n ++ X (n + 1) :: X (n + 3) :: zig (X (n + 1)) (X (n + 3)) (n + 4) m ++
        [X (n + 4 + 2 * m), X (n + 1), P1, X (n + 3)]) := by
    simp [cl, contourEven, up_last, Nat.add_comm 1 n, show n + 2 + 2 + 2 * m = n + 4 + 2 * m by omega]
  have W' : AllTri (Good (n + 4 + 2 * m) (n + 2)) (X (n + 3) ::
      (Z1 :: up 1 n ++ X (n + 1) :: X (n + 3) :: zig (X (n + 1)) (X (n + 3)) (n + 4) m ++
        [X (n + 4 + 2 * m), X (n + 1), P1, X (n + 3)])) := by
    rw [List.append_assoc]
    cases n with
    | zero => exact ⟨by free, by simpa [up_zero] using W⟩
    | succ n => rw [up_succ] at W ⊢; exact ⟨by free, by simpa using W⟩
  rw [e]
  exact ⟨by free, by free, good_sheet (by kind) (by simp) p1, by free, by free, by free, by free, by free, W'⟩

theorem good_odd {n : ℕ} (hn : n % 2 = 1) (m : ℕ) :
    AllTri (Good (n + 3 + 2 * m) (n + 2)) (cl (contourOdd (n + 2) m)) := by
  have hk : (n + 3 + 2 * m) % 2 = 0 := by omega
  obtain ⟨p1, p2, p3⟩ := adj_even (k := n + 3 + 2 * m) (i := n + 1) hk (by omega) (by omega)
  have p4 := adj_next (k := n + 3 + 2 * m) (i := n + 1) hk (by omega) (by omega)
  have V : AllTri (Good (n + 3 + 2 * m) (n + 2)) (X (n + 1) :: X (n + 3) ::
      (zig (X (n + 1)) (X (n + 3)) (n + 4) m ++ [P1, X (n + 1)])) := by
    refine allTri_zig m (n + 4) _ ?_ ?_ ?_ ?_ ?_ ?_
    · intro _; free
    · intro _; free
    · intro r hr
      refine ⟨by free, good_sheet (by kind) (by simp) ?_, by free⟩
      have := adj_far (k := n + 3 + 2 * m) (i := n + 1) hk (by omega) (r := r) (by omega)
      convert this using 2; omega
    · intro r hr; free
    · intro _; free
    · free
  have U := good_up (k := n + 3 + 2 * m) (j := n + 2) (n := n) hk (by omega) (by omega) (b := X (n + 3))
    (good_sheet (kind_prev (by omega)) (prev_ne _ _ (by omega)) p4)
  rw [up_last, Nat.add_comm 1 n] at U
  have W := allTri_append V (Z1 :: up 1 n) (by simpa using U)
  have e : cl (contourOdd (n + 2) m) = P1 :: X (n + 1) :: P2 :: X (n + 3) :: Y2 :: X (n + 1) :: Y1 :: Z2 :: X (n + 1) ::
      (Z1 :: up 1 n ++ X (n + 1) :: X (n + 3) :: (zig (X (n + 1)) (X (n + 3)) (n + 4) m ++ [P1, X (n + 1)])) := by
    simp [cl, contourOdd, up_last, Nat.add_comm 1 n]
  obtain ⟨q, rfl⟩ : ∃ q, n = q + 1 := ⟨n - 1, by omega⟩
  rw [e]
  rw [up_succ] at W ⊢
  exact ⟨good_sheet (by kind) (by simp) p1, by free, by free, by free, good_sheet (by kind) (by simp) p2, by free, by free,
    good_sheet (by kind) (by simp) p3, by free, W⟩

theorem good_last {n : ℕ} (hn : n % 2 = 0) : AllTri (Good (n + 2) (n + 2)) (cl (contourLast (n + 2))) := by
  have hk : (n + 2) % 2 = 0 := by omega
  have p1 : Adj (n + 2) (n + 1) (n + 2) P2 Y2 := adj_odd hk (by omega) (by omega)
  have p2 : Adj (n + 2) (n + 1) (n + 2) (prev (n + 1)) P1 := adj_end' (by omega)
  have V : AllTri (Good (n + 2) (n + 2)) [X (n + 1), P1, P2] := ⟨by free, trivial⟩
  have U := good_up (k := n + 2) (j := n + 2) (n := n) hk (by omega) (by omega) (b := P1)
    (good_sheet (kind_prev (by omega)) (by unfold prev; split_ifs <;> simp) p2)
  rw [up_last, Nat.add_comm 1 n] at U
  have W := allTri_append V (Z1 :: up 1 n) (by simpa using U)
  have e : cl (contourLast (n + 2)) = P1 :: P2 :: X (n + 1) :: Y2 :: Y1 :: Z2 :: P1 ::
      (Z1 :: up 1 n ++ [X (n + 1), P1, P2]) := by
    simp [cl, contourLast, up_last, Nat.add_comm 1 n]
  rw [e]
  refine ⟨by free, good_sheet (by kind) (by simp) p1, by free, by free, by free, by free, ?_⟩
  cases n with
  | zero => exact ⟨by free, W⟩
  | succ n => rw [up_succ] at W ⊢; exact ⟨by free, W⟩

/-- Every three neighbours in the contour of every sheet. -/
theorem good {k j : ℕ} (hk : k % 2 = 0) (h1 : 1 ≤ j) (hj : j ≤ k) : AllTri (Good k j) (cl (contour k (X j))) := by
  rcases h1.eq_or_lt with rfl | h1
  · obtain ⟨m, rfl⟩ : ∃ m, k = 2 * m + 2 := ⟨(k - 2) / 2, by omega⟩
    rw [contour_one]; exact good_one m
  obtain ⟨n, rfl⟩ : ∃ n, j = n + 2 := ⟨j - 2, by omega⟩
  rcases hj.eq_or_lt with rfl | hj
  · rw [contour_last (by omega)]; exact good_last (by omega)
  rcases Nat.mod_two_eq_zero_or_one n with hn | hn
  · obtain ⟨m, rfl⟩ := even_eq (i := n + 2) hk (by omega) hj
    rw [contour_even (by omega)]; exact good_even hn m
  · obtain ⟨m, rfl⟩ := odd_eq (i := n + 2) hk (by omega) hj
    rw [contour_odd (by omega) (by omega)]; exact good_odd hn m

end PairwiseAdjacentFaces.EvenRule
