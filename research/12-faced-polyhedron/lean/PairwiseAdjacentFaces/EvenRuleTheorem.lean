import PairwiseAdjacentFaces.EvenRuleSound
import PairwiseAdjacentFaces.EvenRuleInduction
import PairwiseAdjacentFaces.EvenRuleSmall

/-!
# The even rule

For every even `n ≥ 8` there is a closed polyhedron with `n` pairwise adjacent faces (`even_rule`).
-/

namespace PairwiseAdjacentFaces.EvenRule

open Pl

/-- The finite conditions hold for every even `k ≥ 2`. -/
theorem chk_all {k : ℕ} (hk : k % 2 = 0) (h2 : 2 ≤ k) : Chk k := by
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    rcases Nat.lt_or_ge k 20 with h | h
    · obtain ⟨q, rfl⟩ : ∃ q, k = 2 * q := ⟨k / 2, by omega⟩
      have h1 : 1 ≤ q := by omega
      have h3 : q < 10 := by omega
      interval_cases q
      exacts [chk_2, chk_4, chk_6, chk_8, chk_10, chk_12, chk_14, chk_16, chk_18]
    · obtain ⟨r, rfl⟩ : ∃ r, k = r + 2 := ⟨k - 2, by omega⟩
      exact chk_step (by omega) (by omega) (ih r (by omega) (by omega) (by omega))

variable {k : ℕ}

theorem three_le {F : Pl} (h : 2 ≤ k) (hF : InPl k F) : 3 ≤ len k F := by
  cases F <;> simp only [len, InPl] at hF ⊢ <;> (try split_ifs) <;> omega

theorem Same.symm {A B C D : Pl} (h : Same A B C D) : Same C D A B := by
  rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · exact Or.inl ⟨h1.symm, h2.symm⟩
  · exact Or.inr ⟨h2.symm, h1.symm⟩

theorem Sep.symm {a b c d : ℤ} (h : Sep a b c d) : Sep c d a b := by
  unfold Sep at h ⊢; omega

/-! ### Pairs of faces -/

theorem side_of (h2 : 2 ≤ k) (H : Chk k) {F B : Pl} (hF : InPl k F) (hB : InPl k B) (hne : F ≠ B) (h : sideP k F B = true) : Side k F B := by
  have h0 := H.side F (mem_pl.2 hF) B (mem_pl.2 hB) h
  have h3 := three_le h2 hF
  refine ⟨h0, ?_⟩
  by_contra hc
  simp only [not_exists, not_and] at hc
  have z : ∀ m < len k F, B = en k F m ∨ B = en k F (m + 1) := by
    intro m hm
    have h1 : cs k F m B = 0 := le_antisymm (not_lt.1 (hc m hm)) (h0 m hm)
    rcases sg_eq_zero.1 h1 with h | h | h
    exacts [absurd h.symm hne, Or.inl h, Or.inr h]
  obtain ⟨-, -, -, a1, a2⟩ := H.basic F (mem_pl.2 hF) 0 (by omega)
  obtain ⟨-, -, -, b1, b2⟩ := H.basic F (mem_pl.2 hF) 1 (by omega)
  have z0 := z 0 (by omega)
  have z1 := z 1 (by omega)
  have z2 := z 2 (by omega)
  simp only [Nat.zero_add, Nat.reduceAdd] at *
  rcases z1 with z1 | z1
  · rcases z2 with z2 | z2
    · exact b1 (z1.symm.trans z2)
    · exact b2 (z1.symm.trans z2)
  · rcases z0 with z0 | z0
    · exact a2 (z0.symm.trans z1)
    · exact b1 (z0.symm.trans z1)

/-- the statement about two faces without the one-side property -/
def WP (k : ℕ) (F B : Pl) : Prop := ∃ a b, Edge k F B a b ∧ Beyond k F B b a ∧ Walk k F B a b

theorem edge_of {F a B b : Pl} (h : Sat k (.tri F a B b)) : Edge k F B a b := by
  obtain ⟨_, m, hm, h1, h2, h3⟩ := h
  exact ⟨m, hm, h2, Or.inl ⟨h1, h3⟩⟩

theorem Edge.symm {F B a b : Pl} (h : Edge k F B a b) : Edge k F B b a := by
  obtain ⟨m, hm, h1, h2⟩ := h
  exact ⟨m, hm, h1, h2.symm⟩

theorem beyond_of {F B c1 c w A q1 q2 : Pl} (hA : A = F ∨ A = B) (h : ∀ a ∈ bya F B c1 c w A q1 q2, Sat k a) : Beyond k F B c1 c := by
  simp only [bya, List.forall_mem_cons] at h
  obtain ⟨h1, h2, h3, h4, -⟩ := h
  simp only [Sat, one_mul] at h2
  exact ⟨w, h1.2.2.1, h1.2.2.2, h2, A, q1, q2, hA, h4.2.1, h4.2.2.1, h4.2.2.2, h3.2⟩

theorem single {F B a b wa Aa p1 p2 wb Ab q1 q2 : Pl} (hE : Sat k (.tri F a B b)) (hA : Aa = F ∨ Aa = B) (hB : Ab = F ∨ Ab = B)
    (h1 : ∀ t ∈ bya F B b a wa Aa p1 p2, Sat k t) (h2 : ∀ t ∈ bya F B a b wb Ab q1 q2, Sat k t) : WP k F B :=
  ⟨a, b, edge_of hE, beyond_of hA h1, .stop (beyond_of hB h2)⟩

theorem step_of {F B a b c d A q1 q2 : Pl} (hE : Edge k F B c d) (hA : A = F ∨ A = B) (h : ∀ t ∈ gpa F B a b c d A q1 q2, Sat k t)
    (hW : Walk k F B c d) : Walk k F B a b := by
  simp only [gpa, List.forall_mem_cons] at h
  obtain ⟨h1, h2, h3, h4, -⟩ := h
  simp only [Sat, neg_one_mul, neg_pos] at h1 h2
  exact .step c d hE h1 h2 ⟨A, q1, q2, hA, h4.2.1, h4.2.2.1, h4.2.2.2, h3.2⟩ hW

theorem single' {F B a b wa Aa p1 p2 wb Ab q1 q2 : Pl} (hE : Edge k F B a b) (hA : Aa = F ∨ Aa = B) (hB : Ab = F ∨ Ab = B)
    (h1 : ∀ t ∈ bya F B b a wa Aa p1 p2, Sat k t) (h2 : ∀ t ∈ bya F B a b wb Ab q1 q2, Sat k t) : WP k F B :=
  ⟨a, b, hE, beyond_of hA h1, .stop (beyond_of hB h2)⟩

/-- a sheet between the first and the last one -/
theorem walk_X (H : Chk k) {i : ℕ} (h1 : 2 ≤ i) (h2 : i < k) : WP k (X i) Y1 ∧ WP k (X i) Z2 ∧ WP k (X i) P1 ∧ WP k (X i) P2 := by
  have h := H.fI i h2 h1
  simp only [gI, List.forall_mem_append, List.forall_mem_cons] at h
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨e1, a1⟩, a2⟩, ⟨e2, b1⟩⟩, b2⟩, ⟨e3, c1⟩⟩, c2⟩, ⟨e4, d1⟩⟩, d2⟩ := h
  have e3 := edge_of e3
  have e4 := edge_of e4
  have E3 : Edge k (X i) P1 (X (i - 1)) (X (i + 1)) := by
    simp only [nb, ob] at e3
    split_ifs at e3
    exacts [e3, e3.symm]
  have E4 : Edge k (X i) P2 (X (i - 1)) (X (i + 1)) := by
    simp only [nb, ob] at e4
    split_ifs at e4
    exacts [e4.symm, e4]
  exact ⟨single' (edge_of e1) (Or.inl rfl) (Or.inr rfl) a1 a2, single' (edge_of e2) (Or.inr rfl) (Or.inl rfl) b2 b1,
    single' E3 (Or.inl rfl) (Or.inr rfl) c1 c2, single' E4 (Or.inl rfl) (Or.inr rfl) d1 d2⟩

/-- the first sheet -/
theorem walk_1 (H : Chk k) : WP k (X 1) Y1 ∧ WP k (X 1) P1 ∧ WP k (X 1) P2 := by
  have h := H.f0
  simp only [fact0, g0, List.forall_mem_append] at h
  have h := h.1.1.1
  simp only [g1, List.forall_mem_append, List.forall_mem_cons] at h
  obtain ⟨⟨⟨⟨⟨⟨⟨e1, a1⟩, a2⟩, ⟨e2, b1⟩⟩, b2⟩, ⟨e3, c1⟩⟩, ⟨e4, g⟩⟩, c2⟩ := h
  exact ⟨single' (edge_of e1) (Or.inl rfl) (Or.inr rfl) a1 a2, single' (edge_of e2) (Or.inl rfl) (Or.inr rfl) b1 b2,
    _, _, edge_of e3, beyond_of (Or.inr rfl) c1, step_of (edge_of e4) (Or.inl rfl) g (.stop (beyond_of (Or.inr rfl) c2))⟩

/-- the last sheet -/
theorem walk_k (H : Chk k) : WP k (X k) Z2 ∧ WP k (X k) P1 ∧ WP k (X k) P2 := by
  have h := H.f0
  simp only [fact0, g0, List.forall_mem_append] at h
  have h := h.1.1.2
  simp only [g2, List.forall_mem_append, List.forall_mem_cons] at h
  obtain ⟨⟨⟨⟨⟨⟨⟨e1, a1⟩, a2⟩, ⟨e2, b1⟩⟩, ⟨e3, g⟩⟩, b2⟩, ⟨e4, c1⟩⟩, c2⟩ := h
  exact ⟨single' (edge_of e1) (Or.inl rfl) (Or.inr rfl) a1 a2,
    ⟨_, _, (edge_of e2).symm, beyond_of (Or.inl rfl) b1, step_of (edge_of e3).symm (Or.inr rfl) g (.stop (beyond_of (Or.inl rfl) b2))⟩,
    single' (edge_of e4) (Or.inr rfl) (Or.inl rfl) c2 c1⟩

/-- `Y1` and `Z2` have `k / 2 + 1` common edges. -/
theorem walk_Y1Z2 (hk : k % 2 = 0) (h2 : 2 ≤ k) (H : Chk k) {e : Atom} {g b : List Atom}
    (he : e = .tri Y1 Y2 Z2 Z1) (hg : g = gpa Y1 Z2 (X (k - 1)) (X k) Y2 Z1 Y1 P1 (X k)) (hb : b = bya Y1 Z2 Y2 Z1 Y2 Z2 P1 P2)
    (h1 : Sat k e) (h3 : ∀ t ∈ g, Sat k t) (h4 : ∀ t ∈ b, Sat k t) :
    ∀ n c, k = c + 2 * n → 2 ≤ c → Walk k Y1 Z2 (X (c - 1)) (X c) := by
  subst he hg hb
  intro n
  induction n with
  | zero =>
    intro c hc _
    obtain rfl : c = k := by omega
    exact step_of (edge_of h1) (Or.inl rfl) h3 (.stop (beyond_of (Or.inr rfl) h4))
  | succ n ih =>
    intro c hc c2
    have h := H.fC c (by omega) c2 (by omega)
    simp only [gC, List.forall_mem_cons] at h
    exact step_of (edge_of h.1) (Or.inl rfl) h.2 (ih (c + 2) (by omega) (by omega))

/-- the pairs without sheets -/
theorem walk_0 (hk : k % 2 = 0) (h2 : 2 ≤ k) (H : Chk k) :
    WP k Y1 Z1 ∧ WP k Y2 Z1 ∧ WP k Y2 Z2 ∧ WP k Y2 P2 ∧ WP k Z1 P1 ∧ WP k Y1 Z2 := by
  have h := H.f0
  simp only [fact0, g0, List.forall_mem_append] at h
  obtain ⟨⟨_, h⟩, h'⟩ := h
  simp only [g3, List.forall_mem_append, List.forall_mem_cons] at h
  simp only [g4, List.forall_mem_append, List.forall_mem_cons] at h'
  obtain ⟨⟨⟨⟨⟨⟨⟨e1, a1⟩, a2⟩, ⟨e2, b1⟩⟩, ⟨e3, g⟩⟩, b2⟩, ⟨e4, c1⟩⟩, c2⟩ := h
  obtain ⟨⟨⟨⟨⟨⟨⟨f1, u1⟩, u2⟩, ⟨f2, v1⟩⟩, v2⟩, ⟨f3, w1⟩⟩, ⟨f4, g'⟩⟩, w2⟩ := h'
  exact ⟨single' (edge_of e1) (Or.inr rfl) (Or.inl rfl) a2 a1,
    ⟨_, _, (edge_of e2).symm, beyond_of (Or.inl rfl) b1, step_of (edge_of e3).symm (Or.inr rfl) g (.stop (beyond_of (Or.inl rfl) b2))⟩,
    single' (edge_of e4) (Or.inr rfl) (Or.inl rfl) c2 c1, single' (edge_of f1) (Or.inl rfl) (Or.inr rfl) u1 u2,
    single' (edge_of f2) (Or.inr rfl) (Or.inl rfl) v1 v2,
    _, _, edge_of f3, beyond_of (Or.inr rfl) w1, walk_Y1Z2 hk h2 H rfl rfl rfl f4 g' w2 ((k - 2) / 2) 2 (by omega) le_rfl⟩

theorem emb_all (hk : k % 2 = 0) (h2 : 2 ≤ k) (H : Chk k) {F B : Pl} (hF : InPl k F) (hB : InPl k B) (hne : F ≠ B) :
    Side k F B ∨ Side k B F ∨ WP k F B ∨ WP k B F := by
  have sd := fun {F B : Pl} (hF : InPl k F) (hB : InPl k B) (hne : F ≠ B) => side_of h2 H hF hB hne
  obtain ⟨o1, o2, o3⟩ := walk_1 H
  obtain ⟨l1, l2, l3⟩ := walk_k H
  obtain ⟨r1, r2, r3, r4, r5, r6⟩ := walk_0 hk h2 H
  -- a sheet and another plane
  have sheet : ∀ i, InPl k (X i) → ∀ B, InPl k B → cd B ≠ 0 → Side k (X i) B ∨ Side k B (X i) ∨ WP k (X i) B := by
    intro i hi B hB hc
    obtain ⟨i1, i2⟩ := hi
    have ne : X i ≠ B := by rintro rfl; exact hc rfl
    rcases (show i = 1 ∨ i = k ∨ (2 ≤ i ∧ i < k) by omega) with rfl | rfl | ⟨a, b⟩
    · cases B
      · exact absurd rfl hc
      · exact Or.inr (Or.inr o1)
      · exact Or.inr (Or.inl (sd hB ⟨i1, i2⟩ ne.symm rfl))
      · exact Or.inl (sd ⟨i1, i2⟩ hB ne rfl)
      · exact Or.inr (Or.inl (sd hB ⟨i1, i2⟩ ne.symm rfl))
      · exact Or.inr (Or.inr o2)
      · exact Or.inr (Or.inr o3)
    · cases B
      · exact absurd rfl hc
      · exact Or.inl (sd ⟨i1, i2⟩ hB ne (by simp [sideP]))
      · exact Or.inr (Or.inl (sd hB ⟨i1, i2⟩ ne.symm rfl))
      · exact Or.inl (sd ⟨i1, i2⟩ hB ne rfl)
      · exact Or.inr (Or.inr l1)
      · exact Or.inr (Or.inr l2)
      · exact Or.inr (Or.inr l3)
    · obtain ⟨m1, m2, m3, m4⟩ := walk_X H a b
      cases B
      · exact absurd rfl hc
      · exact Or.inr (Or.inr m1)
      · exact Or.inr (Or.inl (sd hB ⟨i1, i2⟩ ne.symm rfl))
      · exact Or.inl (sd ⟨i1, i2⟩ hB ne rfl)
      · exact Or.inr (Or.inr m2)
      · exact Or.inr (Or.inr m3)
      · exact Or.inr (Or.inr m4)
  by_cases cF : cd F = 0
  · obtain ⟨j, rfl⟩ : ∃ i, F = X i := by cases F <;> simp [cd] at cF ⊢
    by_cases cB : cd B = 0
    · obtain ⟨i, rfl⟩ : ∃ i, B = X i := by cases B <;> simp [cd] at cB ⊢
      rcases lt_trichotomy i j with h | rfl | h
      · exact Or.inl (sd hF hB hne (by simpa [sideP] using h))
      · exact absurd rfl hne
      · exact Or.inr (Or.inl (sd hB hF hne.symm (by simpa [sideP] using h)))
    · rcases sheet j hF B hB cB with h | h | h
      exacts [Or.inl h, Or.inr (Or.inl h), Or.inr (Or.inr (Or.inl h))]
  by_cases cB : cd B = 0
  · obtain ⟨i, rfl⟩ : ∃ i, B = X i := by cases B <;> simp [cd] at cB ⊢
    rcases sheet i hB F hF cF with h | h | h
    exacts [Or.inr (Or.inl h), Or.inl h, Or.inr (Or.inr (Or.inr h))]
  cases F <;> simp only [cd, not_true_eq_false] at cF <;> cases B <;> simp only [cd, not_true_eq_false] at cB <;> first
    | exact absurd rfl hne
    | exact Or.inl (sd hF hB hne rfl)
    | exact Or.inr (Or.inl (sd hB hF hne.symm rfl))
    | exact Or.inr (Or.inr (Or.inl (by assumption)))
    | exact Or.inr (Or.inr (Or.inr (by assumption)))

/-! ### All conditions -/

theorem comb_all (hk : k % 2 = 0) (h2 : 2 ≤ k) : Comb k := by
  have H := chk_all hk h2
  have L := fun {F} (hF : InPl k F) => three_le h2 hF
  have inj : ∀ F, InPl k F → ∀ m < len k F, ∀ l < len k F, Same (en k F m) (en k F (m + 1)) (en k F l) (en k F (l + 1)) → m = l := by
    intro F hF m hm l hl h
    rcases lt_trichotomy l m with c | c | c
    · exact absurd h (H.inj F (mem_pl.2 hF) m hm l c)
    · exact c.symm
    · exact absurd h.symm (H.inj F (mem_pl.2 hF) l hl m c)
  refine ⟨fun F hF => L hF, fun F hF m hm => (H.basic F (mem_pl.2 hF) m hm).1, fun F hF m hm => (H.basic F (mem_pl.2 hF) m hm).2.1,
    fun F hF m hm => (H.basic F (mem_pl.2 hF) m hm).2.2, fun F hF m hm => H.edge F (mem_pl.2 hF) m hm, ?_, inj, ?_, ?_⟩
  · intro F hF B hB hne
    have h3 := L hF
    obtain ⟨n, hn, h⟩ := H.adj F (mem_pl.2 hF) B (mem_pl.2 hB) hne
    rcases Nat.eq_zero_or_pos n with rfl | h0
    · refine ⟨len k F - 1, by omega, ?_⟩
      rw [show len k F - 1 + 1 = 0 + len k F by omega, en_wrap (by omega)]; exact h
    · exact ⟨n - 1, by omega, by rw [show n - 1 + 1 = n by omega]; exact h⟩
  · intro F hF m hm l hl h1 h2 h3 h4
    rcases lt_trichotomy l m with c | rfl | c
    · rcases H.sep F (mem_pl.2 hF) m hm l c with h | h | h
      exacts [absurd h h2, absurd h h3, h]
    · exact absurd (Or.inl ⟨rfl, rfl⟩) h1
    · rcases H.sep F (mem_pl.2 hF) l hl m c with h | h | ⟨D, hD, h⟩
      exacts [absurd h.symm h3, absurd h.symm h2, ⟨D, hD, h.symm⟩]
  · intro F hF B hB hne
    exact emb_all hk h2 H hF hB hne

end PairwiseAdjacentFaces.EvenRule

namespace PairwiseAdjacentFaces

/-- **The even rule.** For every even `n ≥ 8` there is a closed polyhedron with exactly `n` faces, every two of which share an edge. -/
theorem even_rule (n : ℕ) (hn : Even n) (h8 : 8 ≤ n) : ExistsWithFaces n := by
  have h := Nat.even_iff.1 hn
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 6 := ⟨n - 6, by omega⟩
  exact EvenRule.exists_of_comb (by omega) (EvenRule.comb_all (by omega) (by omega))

end PairwiseAdjacentFaces
