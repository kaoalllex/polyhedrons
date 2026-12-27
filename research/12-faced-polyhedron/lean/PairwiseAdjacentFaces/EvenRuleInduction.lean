import PairwiseAdjacentFaces.EvenRuleBase
import PairwiseAdjacentFaces.EvenRuleStep

/-!
# The even rule: from `k` to `k + 2`

Every condition of `Chk` speaks of at most seven sheets (next to the sheets 1 and `k`). For `k ≥ 18` two neighbouring
sheets are not among them, and without them the condition is one for `k`.
-/

namespace PairwiseAdjacentFaces.EvenRule

open Pl

variable {k : ℕ}

/-- A face with three neighbours in its contour, without the sheets `j, j + 1`. -/
theorem lift3 (hk : k % 2 = 0) {j : ℕ} (h1 : 2 ≤ j) (h2 : j + 1 < k) {F : Pl} (hF : F ∈ pl (k + 2)) (dF : ¬ Del j F) :
    ∃ F' ∈ pl k, F = up2 j F' ∧ ∃ z w s, Shift k j F' z w s := by
  obtain ⟨F', rfl⟩ := up2_pre dF
  have hF' := (up2_InPl h1 (by omega)).1 (mem_pl.1 hF)
  exact ⟨F', mem_pl.2 hF', rfl, shift_all hk h1 h2 hF'⟩

theorem mem_up {j : ℕ} (h1 : 2 ≤ j) (h2 : j ≤ k) {D : Pl} (h : D ∈ pl k) : up2 j D ∈ pl (k + 2) :=
  mem_pl.2 ((up2_InPl h1 h2).2 (mem_pl.1 h))

theorem same_up {j : ℕ} {A B C D : Pl} : Same (up2 j A) (up2 j B) (up2 j C) (up2 j D) ↔ Same A B C D := by
  have e : ∀ A B, up2 j A = up2 j B ↔ A = B := fun A B => ⟨up2_inj, fun h => h ▸ rfl⟩
  simp only [Same, e]

theorem not_pair {j : ℕ} {F : Pl} (h : up2 j F ≠ X (j - 1)) (h1 : 2 ≤ j) : F ≠ X (j - 1) := by
  rintro rfl; exact h (up2_lt (by omega))

theorem basic_step (hk : k % 2 = 0) (h18 : 18 ≤ k) (H : basicC k) : basicC (k + 2) := by
  intro F hF m hm
  obtain ⟨j, j1, j2, hj⟩ := free3 [F, en (k + 2) F m, en (k + 2) F (m + 1), en (k + 2) F (m + 2)] (by simp)
  simp only [List.forall_mem_cons, List.not_mem_nil, IsEmpty.forall_iff, implies_true, and_true] at hj
  obtain ⟨⟨d0, n0⟩, ⟨d1, n1⟩, ⟨d2, n2⟩, ⟨d3, n3⟩⟩ := hj
  obtain ⟨F', hF', rfl, z, w, s, S⟩ := lift3 hk (by omega) (by omega) hF d0
  obtain ⟨m', hm', e1, e2, e3, -⟩ := S.pull hm d1 d2 d3
  obtain ⟨a1, a2, a3, a4, a5⟩ := H F' hF' m' hm'
  rw [e1] at n1; rw [e2] at n2
  rw [e1, e2, e3]
  exact ⟨(up2_InPl (by omega) (by omega)).2 a1,
    isPt_up (by omega) (by omega) _ _ _ (not_pair n0 (by omega)) (not_pair n1 (by omega)) (not_pair n2 (by omega)) a2,
    fun h => a3 (up2_inj h), fun h => a4 (up2_inj h), fun h => a5 (up2_inj h)⟩

theorem edge_step (hk : k % 2 = 0) (h18 : 18 ≤ k) (B : basicC k) (H : edgeC k) : edgeC (k + 2) := by
  intro F hF m hm
  obtain ⟨j, j1, j2, hj⟩ := free3 [F, en (k + 2) F m, en (k + 2) F (m + 1), en (k + 2) F (m + 2)] (by simp)
  simp only [List.forall_mem_cons, List.not_mem_nil, IsEmpty.forall_iff, implies_true, and_true] at hj
  obtain ⟨⟨d0, n0⟩, ⟨d1, n1⟩, ⟨d2, n2⟩, ⟨d3, n3⟩⟩ := hj
  obtain ⟨F', hF', rfl, z, w, s, S⟩ := lift3 hk (by omega) (by omega) hF d0
  obtain ⟨m', hm', e1, e2, e3, -⟩ := S.pull hm d1 d2 d3
  rw [e1] at n1; rw [e2] at n2; rw [e3] at n3
  rw [e1, e2, e3]
  have n0 := not_pair n0 (by omega)
  have n1 := not_pair n1 (by omega)
  have n2 := not_pair n2 (by omega)
  have n3 := not_pair n3 (by omega)
  obtain ⟨n, hn, h1, h2⟩ := H F' hF' m' hm'
  -- the middle plane is a plane of the solid
  have hB : InPl k (en k F' (m' + 1)) := by
    have hl := S.zl
    rcases Nat.lt_or_ge (m' + 1) (len k F') with h | h
    · exact (B F' hF' _ h).1
    · rw [show m' + 1 = 0 + len k F' by omega, en_wrap (by omega)]; exact (B F' hF' 0 (by omega)).1
  obtain ⟨z', w', s', S'⟩ := shift_all hk (show 2 ≤ j by omega) (by omega) hB
  obtain ⟨p, hp, q1, q2, q3⟩ := S'.push hn (by
    rintro ⟨h, -⟩
    simp only [List.mem_cons, List.not_mem_nil, or_false] at h
    rcases h with h | h | h | h
    · exact n2 h.symm
    · rcases h2 with h2 | h2
      · exact n1 (h2.1.symm.trans h.symm)
      · exact n3 (h2.1.symm.trans h.symm)
    · exact n0 (h1.symm.trans h.symm)
    · rcases h2 with h2 | h2
      · exact n3 (h2.2.symm.trans h.symm)
      · exact n1 (h2.2.symm.trans h.symm))
  refine ⟨p, hp, by rw [q2, h1], ?_⟩
  rw [q1, q3]
  rcases h2 with ⟨a, b⟩ | ⟨a, b⟩
  · exact Or.inl ⟨by rw [a], by rw [b]⟩
  · exact Or.inr ⟨by rw [a], by rw [b]⟩

theorem adj_step (hk : k % 2 = 0) (h18 : 18 ≤ k) (H : adjC k) : adjC (k + 2) := by
  intro F hF B hB hne
  obtain ⟨j, j1, j2, hj⟩ := free3 [F, B] (by simp)
  simp only [List.forall_mem_cons, List.not_mem_nil, IsEmpty.forall_iff, implies_true, and_true] at hj
  obtain ⟨⟨d0, n0⟩, ⟨d1, n1⟩⟩ := hj
  obtain ⟨F', hF', rfl, z, w, s, S⟩ := lift3 hk (by omega) (by omega) hF d0
  obtain ⟨B', hB', rfl, -⟩ := lift3 hk (by omega) (by omega) hB d1
  have n0 := not_pair n0 (by omega)
  have n1 := not_pair n1 (by omega)
  obtain ⟨n, hn, h⟩ := H F' hF' B' hB' fun h => hne (h ▸ rfl)
  have key : ∀ {a : Pl}, Rl j F' a (en k F' n) → a = up2 j B' := by
    intro a hr
    rw [h] at hr
    refine hr.resolve_right fun ⟨_, hp⟩ => ?_
    rcases hp with hp | hp
    · exact n0 hp.1
    · exact n1 hp.2
  have := S.hl; have := S.zl; have := S.wz
  rcases Nat.lt_or_ge n z with hz | hz
  · exact ⟨n, by omega, key (S.en_lo hz)⟩
  · exact ⟨n + s, by omega, key (S.en_hi (by omega) (by omega))⟩

/-- Two places of one contour. -/
theorem lift6 (hk : k % 2 = 0) (h18 : 18 ≤ k) {F : Pl} (hF : F ∈ pl (k + 2)) {m l : ℕ} (hm : m < len (k + 2) F) (hl : l < m) :
    ∃ j F' m' l', 2 ≤ j ∧ j ≤ k ∧ F' ∈ pl k ∧ F = up2 j F' ∧ m' < len k F' ∧ l' < m' ∧
      en (k + 2) F m = up2 j (en k F' m') ∧ en (k + 2) F (m + 1) = up2 j (en k F' (m' + 1)) ∧ en (k + 2) F (m + 2) = up2 j (en k F' (m' + 2)) ∧
      en (k + 2) F l = up2 j (en k F' l') ∧ en (k + 2) F (l + 1) = up2 j (en k F' (l' + 1)) ∧ en (k + 2) F (l + 2) = up2 j (en k F' (l' + 2)) := by
  obtain ⟨j, j1, j2, hj⟩ := free2 [F, en (k + 2) F m, en (k + 2) F (m + 1), en (k + 2) F (m + 2), en (k + 2) F l, en (k + 2) F (l + 1),
    en (k + 2) F (l + 2)] (by simp)
  simp only [List.forall_mem_cons, List.not_mem_nil, IsEmpty.forall_iff, implies_true, and_true] at hj
  obtain ⟨d0, d1, d2, d3, d4, d5, d6⟩ := hj
  obtain ⟨F', hF', rfl, z, w, s, S⟩ := lift3 hk j1 (by omega) hF d0
  obtain ⟨m', hm', e1, e2, e3, r⟩ := S.pull hm d1 d2 d3
  obtain ⟨l', hl', e4, e5, e6, r'⟩ := S.pull (by omega) d4 d5 d6
  have := S.zw
  exact ⟨j, F', m', l', j1, by omega, hF', rfl, hm', by omega, e1, e2, e3, e4, e5, e6⟩

theorem inj_step (hk : k % 2 = 0) (h18 : 18 ≤ k) (H : injC k) : injC (k + 2) := by
  intro F hF m hm l hl
  obtain ⟨j, F', m', l', j1, j2, hF', rfl, hm', hl', e1, e2, e3, e4, e5, e6⟩ := lift6 hk h18 hF hm hl
  rw [e1, e2, e4, e5, same_up]
  exact H F' hF' m' hm' l' hl'

theorem sep_step (hk : k % 2 = 0) (h18 : 18 ≤ k) (H : sepC k) : sepC (k + 2) := by
  intro F hF m hm l hl
  obtain ⟨j, F', m', l', j1, j2, hF', rfl, hm', hl', e1, e2, e3, e4, e5, e6⟩ := lift6 hk h18 hF hm hl
  simp only [cs, Nat.add_assoc, Nat.reduceAdd]
  rw [e1, e2, e3, e4, e5, e6, same_up, same_up]
  have := H F' hF' m' hm' l' hl'
  simp only [cs, Nat.add_assoc, Nat.reduceAdd] at this
  rcases this with h | h | ⟨D, hD, h⟩
  · exact Or.inl h
  · exact Or.inr (Or.inl h)
  · refine Or.inr (Or.inr ⟨up2 j D, mem_up j1 j2 hD, ?_⟩)
    rw [sg_up j1, sg_up j1, sg_up j1, sg_up j1]; exact h

theorem sideP_up {j : ℕ} (h1 : 2 ≤ j) (h2 : j ≤ k) {F B : Pl} (h : sideP (k + 2) (up2 j F) (up2 j B) = true) : sideP k F B = true := by
  cases F <;> cases B <;> simp only [up2, sideP, decide_eq_true_eq, Bool.false_eq_true] at h ⊢ <;> split_ifs at h <;> omega

theorem side_step (hk : k % 2 = 0) (h18 : 18 ≤ k) (H : sideC k) : sideC (k + 2) := by
  intro F hF B hB hs m hm
  obtain ⟨j, j1, j2, hj⟩ := free2 [F, B, en (k + 2) F m, en (k + 2) F (m + 1), en (k + 2) F (m + 2)] (by simp)
  simp only [List.forall_mem_cons, List.not_mem_nil, IsEmpty.forall_iff, implies_true, and_true] at hj
  obtain ⟨d0, dB, d1, d2, d3⟩ := hj
  obtain ⟨F', hF', rfl, z, w, s, S⟩ := lift3 hk j1 (by omega) hF d0
  obtain ⟨B', hB', rfl, -⟩ := lift3 hk j1 (by omega) hB dB
  obtain ⟨m', hm', e1, e2, e3, -⟩ := S.pull hm d1 d2 d3
  simp only [cs]
  rw [e1, e2, sg_up j1]
  exact H F' hF' B' hB' (sideP_up j1 (by omega) hs) m' hm'

/-! ### Atoms -/

/-- the planes changed by `f` -/
def Atom.map (f : Pl → Pl) : Atom → Atom
  | .tri F a B b => .tri (f F) (f a) (f B) (f b)
  | .pt A B C => .pt (f A) (f B) (f C)
  | .sgp s F B u v u' v' => .sgp s (f F) (f B) (f u) (f v) (f u') (f v')
  | .cert mode F B b c A q1 q2 => .cert mode (f F) (f B) (f b) (f c) (f A) (f q1) (f q2)

/-- the planes of the facts `tri` and `pt`, and the face of a certificate -/
def Atom.planes : Atom → List Pl
  | .tri F a B b => [F, a, B, b]
  | .pt A B C => [A, B, C]
  | .sgp .. => []
  | .cert _ _ _ _ _ A _ _ => [A]

theorem fs_up {j : ℕ} (h1 : 2 ≤ j) (mode : Bool) (F B b c D : Pl) :
    fs mode (up2 j F) (up2 j B) (up2 j b) (up2 j c) (up2 j D) = fs mode F B b c D := by
  simp only [fs, bey, bet, sg_up h1]

/-- **A scheme of facts.** `G p` are the facts for the parameters `p`, at most four planes. If they hold for `k`, for the parameters without
any two free sheets, they hold for `k + 2`. -/
theorem scheme (hk : k % 2 = 0) (h18 : 18 ≤ k) (G : (Fin 6 → Pl) → List Atom) (l : List Pl) (p : Fin 6 → Pl) (hl : l.length ≤ 4)
    (hp : ∀ i, p i ∈ l)
    (hmap : ∀ j, 2 ≤ j → ∀ p : Fin 6 → Pl, (G p).map (Atom.map (up2 j)) = G fun i => up2 j (p i))
    (hpl : ∀ p : Fin 6 → Pl, ∀ a ∈ G p, ∀ A ∈ a.planes, (∃ i, A = p i) ∨ A = X 1 ∨ cd A ≠ 0)
    (hin : ∀ i, InPl (k + 2) (p i))
    (IH : ∀ j, 2 ≤ j → j ≤ 16 → (∀ A ∈ l, ¬ Del j A) → ∃ p', (p = fun i => up2 j (p' i)) ∧ ∀ a ∈ G p', Sat k a) :
    ∀ a ∈ G p, Sat (k + 2) a := by
  intro a ha
  -- facts that need the three free sheets
  have three : ∃ j a', 3 ≤ j ∧ j ≤ 15 ∧ a = a'.map (up2 j) ∧ Sat k a' ∧ ∀ A ∈ a'.planes, A ≠ X (j - 1) := by
    obtain ⟨j, j1, j2, hj⟩ := free3 l hl
    obtain ⟨p', rfl, h⟩ := IH j (by omega) (by omega) fun A hA => (hj A hA).1
    rw [← hmap j (by omega) p'] at ha
    obtain ⟨a', ha', rfl⟩ := List.mem_map.1 ha
    refine ⟨j, a', j1, j2, rfl, h a' ha', fun A hA' => ?_⟩
    rcases hpl p' a' ha' A hA' with ⟨i, rfl⟩ | rfl | h
    · exact not_pair (hj _ (hp i)).2 (by omega)
    · simp only [ne_eq, X.injEq]; omega
    · rintro rfl; exact h rfl
  cases a with
  | tri F a B b =>
    obtain ⟨j, a', j1, j2, e, hs, hn⟩ := three
    cases a' <;> simp only [Atom.map, reduceCtorEq, Atom.tri.injEq] at e
    obtain ⟨rfl, rfl, rfl, rfl⟩ := e
    simp only [Atom.planes, List.forall_mem_cons, List.not_mem_nil, IsEmpty.forall_iff, implies_true, and_true] at hn
    obtain ⟨n1, n2, n3, n4⟩ := hn
    obtain ⟨hF, m, hm, rfl, rfl, rfl⟩ := hs
    obtain ⟨z, w, s, S⟩ := shift_all hk (show 2 ≤ j by omega) (by omega) hF
    obtain ⟨m', hm', q1, q2, q3⟩ := S.push hm (by
      rintro ⟨h, -⟩
      simp only [List.mem_cons, List.not_mem_nil, or_false] at h
      rcases h with h | h | h | h
      exacts [n1 h.symm, n2 h.symm, n3 h.symm, n4 h.symm])
    exact ⟨(up2_InPl (by omega) (by omega)).2 hF, m', hm', q1, q2, q3⟩
  | pt A B C =>
    obtain ⟨j, a', j1, j2, e, hs, hn⟩ := three
    cases a' <;> simp only [Atom.map, reduceCtorEq, Atom.pt.injEq] at e
    obtain ⟨rfl, rfl, rfl⟩ := e
    simp only [Atom.planes, List.forall_mem_cons, List.not_mem_nil, IsEmpty.forall_iff, implies_true, and_true] at hn
    obtain ⟨n1, n2, n3⟩ := hn
    obtain ⟨a1, a2, a3, a4⟩ := hs
    have up := fun {A} => (up2_InPl (k := k) (show 2 ≤ j by omega) (by omega) (A := A)).2
    exact ⟨up a1, up a2, up a3, isPt_up (by omega) (by omega) _ _ _ n1 n2 n3 a4⟩
  | sgp s F B u v u' v' =>
    obtain ⟨j, a', j1, j2, e, hs, -⟩ := three
    cases a' <;> simp only [Atom.map, reduceCtorEq, Atom.sgp.injEq] at e
    obtain ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩ := e
    simp only [Sat, sg_up (show 2 ≤ j by omega)] at hs ⊢
    exact hs
  | cert mode F B b c A q1 q2 =>
    have hAin : InPl (k + 2) A := by
      rcases hpl p _ ha A (by simp [Atom.planes]) with ⟨i, rfl⟩ | rfl | h
      · exact hin i
      · exact ⟨le_rfl, by omega⟩
      · cases A <;> first | exact absurd rfl h | trivial
    refine ⟨hAin, fun m hm => ?_⟩
    obtain ⟨j, j1, j2, hj⟩ := free2 (en (k + 2) A m :: en (k + 2) A (m + 1) :: en (k + 2) A (m + 2) :: l) (by simp only [List.length_cons]; omega)
    simp only [List.forall_mem_cons] at hj
    obtain ⟨d1, d2, d3, hj⟩ := hj
    obtain ⟨p', rfl, h⟩ := IH j j1 j2 hj
    rw [← hmap j j1 p'] at ha
    obtain ⟨a', ha', e⟩ := List.mem_map.1 ha
    have hs := h a' ha'
    cases a' <;> simp only [Atom.map, reduceCtorEq, Atom.cert.injEq] at e
    obtain ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩ := e
    obtain ⟨hA', hs⟩ := hs
    obtain ⟨z, w, s, S⟩ := shift_all hk j1 (by omega) hA'
    obtain ⟨m', hm', e1, e2, e3, -⟩ := S.pull hm d1 d2 d3
    obtain ⟨D, hD, f1, f2, f3, f4⟩ := hs m' hm'
    refine ⟨up2 j D, mem_up j1 (by omega) hD, ?_⟩
    simp only [cs, Nat.add_assoc, Nat.reduceAdd] at f3 f4 ⊢
    rw [e1, e2, e3, fs_up j1, sg_up j1, sg_up j1, sg_up j1]
    exact ⟨f1, f2, f3, f4⟩

/-! ### The three schemes -/

theorem forall6 {q : Fin 6 → Prop} (h0 : q 0) (h1 : q 1) (h2 : q 2) (h3 : q 3) (h4 : q 4) (h5 : q 5) : ∀ i, q i := by
  intro i; fin_cases i <;> assumption

theorem up2_six (j : ℕ) : up2 j Y1 = Y1 ∧ up2 j Y2 = Y2 ∧ up2 j Z1 = Z1 ∧ up2 j Z2 = Z2 ∧ up2 j P1 = P1 ∧ up2 j P2 = P2 :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- closes `hmap` -/
macro "schemeMap" d:ident : tactic => `(tactic| (
  intro j hj p
  have h1 : up2 j (X 1) = X 1 := up2_lt (by omega)
  simp only [$d:ident, bya, gpa, List.map_append, List.map_cons, List.map_nil, Atom.map, h1, up2_six, List.cons_append, List.nil_append]))

/-- closes `hpl` -/
macro "schemePl" d:ident : tactic => `(tactic| (
  intro p
  have e : ∀ i, (∃ i', p i = p i') = True := fun i => eq_true ⟨i, rfl⟩
  simp only [$d:ident, bya, gpa, List.cons_append, List.nil_append, List.forall_mem_cons, Atom.planes, List.not_mem_nil, IsEmpty.forall_iff,
    implies_true, and_true, e, true_or, or_true, true_and, cd, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, one_ne_zero]))

/-- the change of a sheet that is not left out, with its neighbours -/
theorem up2_of {j i i' : ℕ} (h : (i' = i ∧ i < j) ∨ (i = i' + 2 ∧ j ≤ i')) : X i = up2 j (X i') := by
  rcases h with ⟨rfl, h⟩ | ⟨rfl, h⟩
  · exact (up2_lt h).symm
  · exact (up2_ge h).symm

theorem factI_step (hk : k % 2 = 0) (h18 : 18 ≤ k) (H : factI k) : factI (k + 2) := by
  intro i hi i2
  let P : ℕ → Fin 6 → Pl := fun i => ![X (nb i), X (ob i), X (i - 1), X i, X (i + 1), X 2]
  refine scheme hk h18 (fun p => gI (p 0) (p 1) (p 2) (p 3) (p 4) (p 5)) [X (i - 1), X i, X (i + 1), X 2] (P i) (by simp) ?_
    (by schemeMap gI) (by schemePl gI) ?_ ?_
  · refine forall6 ?_ ?_ ?_ ?_ ?_ ?_ <;> simp [P, nb, ob] <;> omega
  · refine forall6 ?_ ?_ ?_ ?_ ?_ ?_ <;> simp [P, nb, ob, InPl] <;> (try split_ifs) <;> omega
  · intro j j1 j2 hj
    simp only [List.forall_mem_cons, List.not_mem_nil, IsEmpty.forall_iff, implies_true, and_true, Del, X.injEq, not_or] at hj
    obtain ⟨i', hi'⟩ : ∃ i', (i' = i ∧ i < j) ∨ (i = i' + 2 ∧ j ≤ i') := ⟨if i < j then i else i - 2, by split_ifs <;> omega⟩
    refine ⟨P i', ?_, H i' (by omega) (by omega)⟩
    funext u
    revert u
    refine forall6 ?_ ?_ ?_ ?_ ?_ ?_
    · change X (nb i) = up2 j (X (nb i')); refine up2_of ?_; simp only [nb]; split_ifs <;> omega
    · change X (ob i) = up2 j (X (ob i')); refine up2_of ?_; simp only [ob]; split_ifs <;> omega
    · change X _ = up2 j (X _); refine up2_of ?_; omega
    · change X _ = up2 j (X _); refine up2_of ?_; omega
    · change X _ = up2 j (X _); refine up2_of ?_; omega
    · change X _ = up2 j (X _); refine up2_of ?_; omega

/-- the scheme for facts without a running sheet -/
theorem fact0_part (hk : k % 2 = 0) (h18 : 18 ≤ k) (g : Pl → Pl → Pl → List Atom)
    (hmap : ∀ j, 2 ≤ j → ∀ p : Fin 6 → Pl, (g (p 0) (p 1) (p 2)).map (Atom.map (up2 j)) = g (up2 j (p 0)) (up2 j (p 1)) (up2 j (p 2)))
    (hpl : ∀ p : Fin 6 → Pl, ∀ a ∈ g (p 0) (p 1) (p 2), ∀ A ∈ a.planes, (∃ i, A = p i) ∨ A = X 1 ∨ cd A ≠ 0)
    (H : ∀ a ∈ g (X (k - 1)) (X k) (X 2), Sat k a) : ∀ a ∈ g (X (k + 2 - 1)) (X (k + 2)) (X 2), Sat (k + 2) a := by
  let P : ℕ → Fin 6 → Pl := fun k => ![X (k - 1), X k, X 2, X 2, X 2, X 2]
  refine scheme hk h18 (fun p => g (p 0) (p 1) (p 2)) [X (k + 2 - 1), X (k + 2), X 2] (P (k + 2)) (by simp) ?_ hmap hpl ?_ ?_
  · refine forall6 ?_ ?_ ?_ ?_ ?_ ?_ <;> simp [P]
  · refine forall6 ?_ ?_ ?_ ?_ ?_ ?_ <;> simp [P, InPl]
  · intro j j1 j2 hj
    simp only [List.forall_mem_cons, List.not_mem_nil, IsEmpty.forall_iff, implies_true, and_true, Del, X.injEq, not_or] at hj
    refine ⟨P k, ?_, H⟩
    funext u
    revert u
    refine forall6 ?_ ?_ ?_ ?_ ?_ ?_ <;> (change X _ = up2 j (X _); refine up2_of ?_; omega)

theorem fact0_step (hk : k % 2 = 0) (h18 : 18 ≤ k) (H : fact0 k) : fact0 (k + 2) := by
  simp only [fact0, g0, List.forall_mem_append] at H ⊢
  obtain ⟨⟨⟨h1, h2⟩, h3⟩, h4⟩ := H
  exact ⟨⟨⟨fact0_part hk h18 g1 (by schemeMap g1) (by schemePl g1) h1, fact0_part hk h18 g2 (by schemeMap g2) (by schemePl g2) h2⟩,
    fact0_part hk h18 g3 (by schemeMap g3) (by schemePl g3) h3⟩, fact0_part hk h18 g4 (by schemeMap g4) (by schemePl g4) h4⟩

theorem factC_step (hk : k % 2 = 0) (h18 : 18 ≤ k) (H : factC k) : factC (k + 2) := by
  intro c hc c2 c3
  let P : ℕ → Fin 6 → Pl := fun c => ![X (c - 1), X c, X (c + 1), X (c + 2), X c, X c]
  refine scheme hk h18 (fun p => gC (p 0) (p 1) (p 2) (p 3)) [X (c - 1), X c, X (c + 1), X (c + 2)] (P c) (by simp) ?_
    (by schemeMap gC) (by schemePl gC) ?_ ?_
  · refine forall6 ?_ ?_ ?_ ?_ ?_ ?_ <;> simp [P]
  · refine forall6 ?_ ?_ ?_ ?_ ?_ ?_ <;> simp [P, InPl] <;> omega
  · intro j j1 j2 hj
    simp only [List.forall_mem_cons, List.not_mem_nil, IsEmpty.forall_iff, implies_true, and_true, Del, X.injEq, not_or] at hj
    obtain ⟨c', hc'⟩ : ∃ c', (c' = c ∧ c < j) ∨ (c = c' + 2 ∧ j ≤ c') := ⟨if c < j then c else c - 2, by split_ifs <;> omega⟩
    refine ⟨P c', ?_, H c' (by omega) (by omega) (by omega)⟩
    funext u
    revert u
    refine forall6 ?_ ?_ ?_ ?_ ?_ ?_ <;> (change X _ = up2 j (X _); refine up2_of ?_; omega)

/-- **The step.** -/
theorem chk_step (hk : k % 2 = 0) (h18 : 18 ≤ k) (H : Chk k) : Chk (k + 2) where
  basic := basic_step hk h18 H.basic
  edge := edge_step hk h18 H.basic H.edge
  adj := adj_step hk h18 H.adj
  inj := inj_step hk h18 H.inj
  sep := sep_step hk h18 H.sep
  side := side_step hk h18 H.side
  fI := factI_step hk h18 H.fI
  f0 := fact0_step hk h18 H.f0
  fC := factC_step hk h18 H.fC

end PairwiseAdjacentFaces.EvenRule
