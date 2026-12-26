import PairwiseAdjacentFaces.Definition

/-!
# Integer points and planes

Points are given in homogeneous integer coordinates `(x, y, z, w)`; `w = 0` is a direction. A plane
`a x + b y + c z + d = 0` is a vector `(a, b, c, d)`. Everything about segments follows from the signs of
the integers `dot h A`.
-/

open Set

noncomputable section

namespace PairwiseAdjacentFaces

/-- Four integers: a point `(x : y : z : w)` or a plane. -/
structure V4 where
  x : ℤ
  y : ℤ
  z : ℤ
  w : ℤ
deriving DecidableEq

namespace V4

def dot (h A : V4) : ℤ := h.x * A.x + h.y * A.y + h.z * A.z + h.w * A.w

def add (A B : V4) : V4 := ⟨A.x + B.x, A.y + B.y, A.z + B.z, A.w + B.w⟩

def neg (A : V4) : V4 := ⟨-A.x, -A.y, -A.z, -A.w⟩

/-- The direction of the common line of two planes. -/
def cross (h g : V4) : V4 :=
  ⟨h.y * g.z - h.z * g.y, h.z * g.x - h.x * g.z, h.x * g.y - h.y * g.x, 0⟩

/-- The point of space. -/
def pt (A : V4) : Space := !₂[(A.x : ℝ) / A.w, (A.y : ℝ) / A.w, (A.z : ℝ) / A.w]

end V4

open V4

/-- The value of the plane function `h` at a point. -/
def val (h : V4) (p : Space) : ℝ := h.x * p 0 + h.y * p 1 + h.z * p 2 + h.w

/-- `p` is the combination `α A + β B`. -/
def Comb (A B : V4) (α β : ℝ) (p : Space) : Prop :=
  α * A.w + β * B.w = 1 ∧ α * A.x + β * B.x = p 0 ∧ α * A.y + β * B.y = p 1 ∧ α * A.z + β * B.z = p 2

/-- The open segment from `A` to `B` (a ray if `B.w = 0`, a point if `A = B`). -/
def cell (A B : V4) : Set Space := {p | ∃ α β, 0 < α ∧ 0 < β ∧ Comb A B α β p}

/-- The closed segment from `A` to `B`. -/
def seg (A B : V4) : Set Space := {p | ∃ α β, 0 ≤ α ∧ 0 ≤ β ∧ Comb A B α β p}

theorem val_comb {A B : V4} {α β : ℝ} {p : Space} (h : V4) (c : Comb A B α β p) :
    val h p = α * dot h A + β * dot h B := by
  obtain ⟨c0, c1, c2, c3⟩ := c
  simp only [val, dot]
  push_cast
  linear_combination (-(h.x : ℝ)) * c1 - h.y * c2 - h.z * c3 - h.w * c0

theorem comb_convex {A B : V4} {α β α' β' a b : ℝ} {p q : Space} (hp : Comb A B α β p)
    (hq : Comb A B α' β' q) (hab : a + b = 1) :
    Comb A B (a * α + b * α') (a * β + b * β') (a • p + b • q) := by
  obtain ⟨p0, p1, p2, p3⟩ := hp
  obtain ⟨q0, q1, q2, q3⟩ := hq
  refine ⟨?_, ?_, ?_, ?_⟩ <;> try simp only [PiLp.add_apply, PiLp.smul_apply, smul_eq_mul]
  · linear_combination a * p0 + b * q0 + hab
  · linear_combination a * p1 + b * q1
  · linear_combination a * p2 + b * q2
  · linear_combination a * p3 + b * q3

theorem cell_preconnected (A B : V4) : IsPreconnected (cell A B) := by
  refine Convex.isPreconnected ?_
  rintro p ⟨α, β, hα, hβ, hp⟩ q ⟨α', β', hα', hβ', hq⟩ a b ha hb hab
  refine ⟨_, _, ?_, ?_, comb_convex hp hq hab⟩
  · exact (convex_Ioi (0 : ℝ)) hα hα' ha hb hab
  · exact (convex_Ioi (0 : ℝ)) hβ hβ' ha hb hab

theorem seg_preconnected (A B : V4) : IsPreconnected (seg A B) := by
  refine Convex.isPreconnected ?_
  rintro p ⟨α, β, hα, hβ, hp⟩ q ⟨α', β', hα', hβ', hq⟩ a b ha hb hab
  exact ⟨_, _, by positivity, by positivity, comb_convex hp hq hab⟩

theorem cell_subset_seg (A B : V4) : cell A B ⊆ seg A B := by
  rintro p ⟨α, β, hα, hβ, h⟩
  exact ⟨α, β, hα.le, hβ.le, h⟩

theorem seg_comm (A B : V4) : seg A B = seg B A := by
  have key : ∀ A B : V4, seg A B ⊆ seg B A := by
    rintro A B p ⟨α, β, hα, hβ, h0, h1, h2, h3⟩
    exact ⟨β, α, hβ, hα, by linarith, by linarith, by linarith, by linarith⟩
  exact (key A B).antisymm (key B A)

theorem pt_comb {A : V4} (hA : 0 < A.w) (B : V4) : Comb A B (1 / A.w) 0 A.pt := by
  have : (A.w : ℝ) ≠ 0 := by exact_mod_cast hA.ne'
  refine ⟨?_, ?_, ?_, ?_⟩ <;> simp [pt] <;> field_simp

theorem pt_mem_seg {A : V4} (hA : 0 < A.w) (B : V4) : A.pt ∈ seg A B := by
  have : (0 : ℝ) < A.w := by exact_mod_cast hA
  exact ⟨_, _, by positivity, le_rfl, pt_comb hA B⟩

theorem val_pt {A : V4} (hA : 0 < A.w) (h : V4) : val h A.pt = dot h A / A.w := by
  rw [val_comb h (pt_comb hA A)]
  ring

theorem val_pt_eq_zero {A : V4} (hA : 0 < A.w) (h : V4) : val h A.pt = 0 ↔ dot h A = 0 := by
  have : (A.w : ℝ) ≠ 0 := by exact_mod_cast hA.ne'
  rw [val_pt hA, div_eq_zero_iff]
  simp [this]

theorem lineMap_comb {A B : V4} (hA : 0 < A.w) (hB : 0 < B.w) (t : ℝ) :
    Comb A B ((1 - t) / A.w) (t / B.w) (AffineMap.lineMap A.pt B.pt t) := by
  have h1 : (A.w : ℝ) ≠ 0 := by exact_mod_cast hA.ne'
  have h2 : (B.w : ℝ) ≠ 0 := by exact_mod_cast hB.ne'
  refine ⟨by field_simp; ring, ?_, ?_, ?_⟩ <;> simp [pt, AffineMap.lineMap_apply] <;> field_simp <;> ring

theorem comb_unique {A B : V4} {α β : ℝ} {p q : Space} (hp : Comb A B α β p) (hq : Comb A B α β q) :
    p = q := by
  obtain ⟨-, p1, p2, p3⟩ := hp
  obtain ⟨-, q1, q2, q3⟩ := hq
  ext i
  fin_cases i
  · exact p1.symm.trans q1
  · exact p2.symm.trans q2
  · exact p3.symm.trans q3

/-- The edge from `A` to `B` is the closed segment. -/
theorem affineSegment_eq_seg {A B : V4} (hA : 0 < A.w) (hB : 0 < B.w) :
    affineSegment ℝ A.pt B.pt = seg A B := by
  have h1 : (0 : ℝ) < A.w := by exact_mod_cast hA
  have h2 : (0 : ℝ) < B.w := by exact_mod_cast hB
  ext p
  constructor
  · rintro ⟨t, ⟨ht0, ht1⟩, rfl⟩
    exact ⟨_, _, div_nonneg (by linarith) h1.le, div_nonneg ht0 h2.le, lineMap_comb hA hB t⟩
  · rintro ⟨α, β, hα, hβ, h⟩
    have hs := h.1
    refine ⟨β * B.w, ⟨by positivity, by nlinarith⟩, ?_⟩
    have := lineMap_comb hA hB (β * B.w)
    refine comb_unique (α := α) (β := β) ?_ h
    convert this using 1
    · field_simp; linarith
    · field_simp

/-! ### Separation by a plane -/

/-- The plane `h` separates the closed segments `A B` and `C D`. -/
def SepClosed (h A B C D : V4) : Prop :=
  (0 ≤ dot h A ∧ 0 ≤ dot h B ∧ dot h C < 0 ∧ dot h D < 0) ∨
  (dot h A ≤ 0 ∧ dot h B ≤ 0 ∧ 0 < dot h C ∧ 0 < dot h D) ∨
  (0 < dot h A ∧ 0 < dot h B ∧ dot h C ≤ 0 ∧ dot h D ≤ 0) ∨
  (dot h A < 0 ∧ dot h B < 0 ∧ 0 ≤ dot h C ∧ 0 ≤ dot h D)

/-- The plane `h` separates the open segment `A B` from the closed segment `C D`. -/
def SepOpen (h A B C D : V4) : Prop :=
  SepClosed h A B C D ∨
  (0 ≤ dot h A ∧ 0 ≤ dot h B ∧ 0 < dot h A + dot h B ∧ dot h C ≤ 0 ∧ dot h D ≤ 0) ∨
  (dot h A ≤ 0 ∧ dot h B ≤ 0 ∧ dot h A + dot h B < 0 ∧ 0 ≤ dot h C ∧ 0 ≤ dot h D)

instance (h A B C D : V4) : Decidable (SepClosed h A B C D) := by unfold SepClosed; infer_instance
instance (h A B C D : V4) : Decidable (SepOpen h A B C D) := by unfold SepOpen; infer_instance

theorem comb_weights {A B : V4} {α β : ℝ} {p : Space} (hα : 0 ≤ α) (hβ : 0 ≤ β)
    (c : Comb A B α β p) : 0 < α ∨ 0 < β := by
  by_contra! hc
  have h1 : α = 0 := le_antisymm hc.1 hα
  have h2 : β = 0 := le_antisymm hc.2 hβ
  have := c.1
  simp [h1, h2] at this

theorem comb_nonneg {a b α β : ℝ} (hα : 0 ≤ α) (hβ : 0 ≤ β) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ α * a + β * b := by positivity

theorem comb_pos {a b α β : ℝ} (hα : 0 ≤ α) (hβ : 0 ≤ β) (h : 0 < α ∨ 0 < β) (ha : 0 < a)
    (hb : 0 < b) : 0 < α * a + β * b := by
  rcases h with h | h <;> positivity

theorem sepClosed_disjoint {h A B C D : V4} (hs : SepClosed h A B C D) :
    Disjoint (seg A B) (seg C D) := by
  rw [Set.disjoint_left]
  rintro p ⟨α, β, hα, hβ, c⟩ ⟨γ, δ, hγ, hδ, d⟩
  have e := (val_comb h c).symm.trans (val_comb h d)
  have w1 := comb_weights hα hβ c
  have w2 := comb_weights hγ hδ d
  rcases hs with ⟨a, b, c, d⟩ | ⟨a, b, c, d⟩ | ⟨a, b, c, d⟩ | ⟨a, b, c, d⟩ <;> rify at a b c d
  · have := comb_nonneg hα hβ a b
    have := comb_pos hγ hδ w2 (neg_pos.2 c) (neg_pos.2 d)
    linarith
  · have := comb_nonneg hα hβ (neg_nonneg.2 a) (neg_nonneg.2 b)
    have := comb_pos hγ hδ w2 c d
    linarith
  · have := comb_pos hα hβ w1 a b
    have := comb_nonneg hγ hδ (neg_nonneg.2 c) (neg_nonneg.2 d)
    linarith
  · have := comb_pos hα hβ w1 (neg_pos.2 a) (neg_pos.2 b)
    have := comb_nonneg hγ hδ c d
    linarith

theorem comb_pos' {a b α β : ℝ} (hα : 0 < α) (hβ : 0 < β) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : 0 < a + b) : 0 < α * a + β * b := by
  rcases ha.eq_or_lt with rfl | ha
  · have : 0 < b := by linarith
    positivity
  · positivity

theorem sepOpen_disjoint {h A B C D : V4} (hs : SepOpen h A B C D) :
    Disjoint (cell A B) (seg C D) := by
  rcases hs with hs | hs
  · exact (sepClosed_disjoint hs).mono_left (cell_subset_seg A B)
  rw [Set.disjoint_left]
  rintro p ⟨α, β, hα, hβ, c⟩ ⟨γ, δ, hγ, hδ, d⟩
  have e := (val_comb h c).symm.trans (val_comb h d)
  rcases hs with ⟨a, b, s, c, d⟩ | ⟨a, b, s, c, d⟩ <;> rify at a b s c d
  · have := comb_pos' hα hβ a b s
    have := comb_nonneg hγ hδ (neg_nonneg.2 c) (neg_nonneg.2 d)
    linarith
  · have := comb_pos' hα hβ (neg_nonneg.2 a) (neg_nonneg.2 b) (by linarith)
    have := comb_nonneg hγ hδ c d
    linarith

/-! ### Rays and lines -/

theorem ray_not_bounded {A D : V4} (hA : 0 < A.w) (hD : D.w = 0)
    (h0 : D.x ≠ 0 ∨ D.y ≠ 0 ∨ D.z ≠ 0) : ¬ Bornology.IsBounded (seg A D) := by
  intro hb
  obtain ⟨R, hR⟩ := hb.exists_norm_le
  have hw : (0 : ℝ) < A.w := by exact_mod_cast hA
  -- one coordinate of the ray is unbounded
  have key : ∀ (i : Fin 3) (a d : ℤ), d ≠ 0 →
      (∀ β : ℝ, 0 ≤ β → ∃ p ∈ seg A D, p i = 1 / A.w * a + β * d) → False := by
    intro i a d hd hp
    have hd' : (0 : ℝ) < |(d : ℝ)| := abs_pos.2 (by exact_mod_cast hd)
    obtain ⟨p, hp, e⟩ := hp ((R + |1 / (A.w : ℝ) * a| + 1) / |(d : ℝ)|) (by
      have := (norm_nonneg _).trans (hR _ (pt_mem_seg hA D))
      positivity)
    have h1 := hR p hp
    have h2 := (PiLp.norm_apply_le p i).trans h1
    rw [e, Real.norm_eq_abs] at h2
    have h3 : |(R + |1 / (A.w : ℝ) * a| + 1) / |(d : ℝ)| * d| = R + |1 / (A.w : ℝ) * a| + 1 := by
      have := (norm_nonneg _).trans (hR _ (pt_mem_seg hA D))
      rw [abs_mul, abs_div, abs_abs, div_mul_cancel₀ _ hd'.ne', abs_of_nonneg (by positivity)]
    have h4 := abs_sub_abs_le_abs_sub ((R + |1 / (A.w : ℝ) * a| + 1) / |(d : ℝ)| * d)
      (-(1 / (A.w : ℝ) * a))
    rw [h3, abs_neg, sub_neg_eq_add, add_comm (_ * (d : ℝ))] at h4
    linarith
  have mem : ∀ β : ℝ, 0 ≤ β → ∃ p ∈ seg A D, Comb A D (1 / A.w) β p := by
    intro β hβ
    refine ⟨!₂[1 / A.w * A.x + β * D.x, 1 / A.w * A.y + β * D.y, 1 / A.w * A.z + β * D.z], ?_, ?_⟩
    · exact ⟨1 / A.w, β, by positivity, hβ, by simp [hD, hw.ne'], by simp, by simp, by simp⟩
    · exact ⟨by simp [hD, hw.ne'], by simp, by simp, by simp⟩
  rcases h0 with h | h | h
  · exact key 0 A.x D.x h fun β hβ => let ⟨p, hp, c⟩ := mem β hβ; ⟨p, hp, c.2.1.symm⟩
  · exact key 1 A.y D.y h fun β hβ => let ⟨p, hp, c⟩ := mem β hβ; ⟨p, hp, c.2.2.1.symm⟩
  · exact key 2 A.z D.z h fun β hβ => let ⟨p, hp, c⟩ := mem β hβ; ⟨p, hp, c.2.2.2.symm⟩

/-- A point of the common line of two planes is determined by its value of `cross h g`. -/
theorem eq_of_line {h g : V4} (h0 : cross h g ≠ ⟨0, 0, 0, 0⟩) {p q : Space}
    (hp : val h p = 0) (gp : val g p = 0) (hq : val h q = 0) (gq : val g q = 0)
    (e : val (cross h g) p = val (cross h g) q) : p = q := by
  have hD : (0 : ℝ) < ((cross h g).x : ℝ) ^ 2 + ((cross h g).y : ℝ) ^ 2 + ((cross h g).z : ℝ) ^ 2 := by
    by_contra! hc
    apply h0
    have hx : ((cross h g).x : ℝ) = 0 := by nlinarith [sq_nonneg ((cross h g).x : ℝ), sq_nonneg ((cross h g).y : ℝ), sq_nonneg ((cross h g).z : ℝ)]
    have hy : ((cross h g).y : ℝ) = 0 := by nlinarith [sq_nonneg ((cross h g).x : ℝ), sq_nonneg ((cross h g).y : ℝ), sq_nonneg ((cross h g).z : ℝ)]
    have hz : ((cross h g).z : ℝ) = 0 := by nlinarith [sq_nonneg ((cross h g).x : ℝ), sq_nonneg ((cross h g).y : ℝ), sq_nonneg ((cross h g).z : ℝ)]
    have hw : (cross h g).w = 0 := rfl
    rw [V4.mk.injEq]
    exact ⟨by exact_mod_cast hx, by exact_mod_cast hy, by exact_mod_cast hz, hw⟩
  have h1 : (h.x : ℝ) * (p 0 - q 0) + h.y * (p 1 - q 1) + h.z * (p 2 - q 2) = 0 := by
    simp only [val] at hp hq; linear_combination hp - hq
  have h2 : (g.x : ℝ) * (p 0 - q 0) + g.y * (p 1 - q 1) + g.z * (p 2 - q 2) = 0 := by
    simp only [val] at gp gq; linear_combination gp - gq
  have h3 : ((cross h g).x : ℝ) * (p 0 - q 0) + (cross h g).y * (p 1 - q 1)
      + (cross h g).z * (p 2 - q 2) = 0 := by
    simp only [val] at e; linear_combination e
  simp only [cross] at hD h3
  push_cast at hD h3
  set u := p 0 - q 0 with hu
  set v := p 1 - q 1 with hv
  set t := p 2 - q 2 with ht
  -- the double cross product
  have a1 : ((h.y : ℝ) * g.z - h.z * g.y) * v - (h.z * g.x - h.x * g.z) * u = 0 := by
    linear_combination (g.z : ℝ) * h1 - (h.z : ℝ) * h2
  have a2 : ((h.z : ℝ) * g.x - h.x * g.z) * t - (h.x * g.y - h.y * g.x) * v = 0 := by
    linear_combination (g.x : ℝ) * h1 - (h.x : ℝ) * h2
  have a3 : ((h.x : ℝ) * g.y - h.y * g.x) * u - (h.y * g.z - h.z * g.y) * t = 0 := by
    linear_combination (g.y : ℝ) * h1 - (h.y : ℝ) * h2
  have hu0 : u = 0 := by
    refine (mul_eq_zero.1 ?_).resolve_left hD.ne'
    linear_combination ((h.y : ℝ) * g.z - h.z * g.y) * h3 - ((h.z : ℝ) * g.x - h.x * g.z) * a1
      + ((h.x : ℝ) * g.y - h.y * g.x) * a3
  have hv0 : v = 0 := by
    refine (mul_eq_zero.1 ?_).resolve_left hD.ne'
    linear_combination ((h.z : ℝ) * g.x - h.x * g.z) * h3 + ((h.y : ℝ) * g.z - h.z * g.y) * a1
      - ((h.x : ℝ) * g.y - h.y * g.x) * a2
  have ht0 : t = 0 := by
    refine (mul_eq_zero.1 ?_).resolve_left hD.ne'
    linear_combination ((h.x : ℝ) * g.y - h.y * g.x) * h3 + ((h.z : ℝ) * g.x - h.x * g.z) * a2
      - ((h.y : ℝ) * g.z - h.z * g.y) * a3
  ext i
  fin_cases i
  · exact sub_eq_zero.1 hu0
  · exact sub_eq_zero.1 hv0
  · exact sub_eq_zero.1 ht0

end PairwiseAdjacentFaces
