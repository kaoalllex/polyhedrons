import Mathlib.Analysis.Normed.Module.FiniteDimension
import Mathlib.Topology.Instances.Matrix
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic

/-!
# Signs at the solution of a perturbed linear system

Three linear equations for `(μ, a, b)` whose coefficients depend continuously on a parameter: if the limit
system has exactly one solution, then the systems nearby have one, and a linear function that is positive
at the limit is positive there.
-/

open Filter Topology Matrix

namespace PairwiseAdjacentFaces.EvenRule

/-- The value of a row at `(μ, a, b)`. -/
def ev (r : Fin 4 → ℝ) (μ a b : ℝ) : ℝ := r 0 * μ + r 1 * a + r 2 * b + r 3

theorem perturb' {E : Type*} [TopologicalSpace E] {x₀ : E} {T R S : E → Fin 4 → ℝ}
    (cT : ContinuousAt T x₀) (cR : ContinuousAt R x₀) (cS : ContinuousAt S x₀)
    (hD : T x₀ 0 * (R x₀ 1 * S x₀ 2 - R x₀ 2 * S x₀ 1) - T x₀ 1 * (R x₀ 0 * S x₀ 2 - R x₀ 2 * S x₀ 0)
      + T x₀ 2 * (R x₀ 0 * S x₀ 1 - R x₀ 1 * S x₀ 0) ≠ 0) {μ₀ a₀ b₀ : ℝ}
    (eT : ev (T x₀) μ₀ a₀ b₀ = 0) (eR : ev (R x₀) μ₀ a₀ b₀ = 0) (eS : ev (S x₀) μ₀ a₀ b₀ = 0) :
    (∀ᶠ x in 𝓝 x₀, ∃ μ a b, (ev (T x) μ a b = 0 ∧ ev (R x) μ a b = 0 ∧ ev (S x) μ a b = 0) ∧
      ∀ μ' a' b', ev (T x) μ' a' b' = 0 → ev (R x) μ' a' b' = 0 → ev (S x) μ' a' b' = 0 →
        μ' = μ ∧ a' = a ∧ b' = b) ∧
    ∀ Φ : E → Fin 4 → ℝ, ContinuousAt Φ x₀ → 0 < ev (Φ x₀) μ₀ a₀ b₀ →
      ∀ᶠ x in 𝓝 x₀, ∀ μ a b, ev (T x) μ a b = 0 → ev (R x) μ a b = 0 → ev (S x) μ a b = 0 →
        0 < ev (Φ x) μ a b := by
  have cT := continuousAt_pi.1 cT
  have cR := continuousAt_pi.1 cR
  have cS := continuousAt_pi.1 cS
  -- Cramer's rule by hand
  let D : E → ℝ := fun x => T x 0 * (R x 1 * S x 2 - R x 2 * S x 1) - T x 1 * (R x 0 * S x 2 - R x 2 * S x 0)
    + T x 2 * (R x 0 * S x 1 - R x 1 * S x 0)
  let N0 : E → ℝ := fun x => -(T x 3 * (R x 1 * S x 2 - R x 2 * S x 1) - T x 1 * (R x 3 * S x 2 - R x 2 * S x 3)
    + T x 2 * (R x 3 * S x 1 - R x 1 * S x 3))
  let N1 : E → ℝ := fun x => -(T x 0 * (R x 3 * S x 2 - R x 2 * S x 3) - T x 3 * (R x 0 * S x 2 - R x 2 * S x 0)
    + T x 2 * (R x 0 * S x 3 - R x 3 * S x 0))
  let N2 : E → ℝ := fun x => -(T x 0 * (R x 1 * S x 3 - R x 3 * S x 1) - T x 1 * (R x 0 * S x 3 - R x 3 * S x 0)
    + T x 3 * (R x 0 * S x 1 - R x 1 * S x 0))
  have c2 : ∀ {A B : E → Fin 4 → ℝ} (_ : ∀ i, ContinuousAt (fun x => A x i) x₀)
      (_ : ∀ i, ContinuousAt (fun x => B x i) x₀) (i j : Fin 4),
      ContinuousAt (fun x => A x i * B x j - A x j * B x i) x₀ := by
    intro A B hA hB i j
    exact ((hA i).mul (hB j)).sub ((hA j).mul (hB i))
  have c3 : ∀ i j l : Fin 4, ContinuousAt (fun x => T x i * (R x j * S x l - R x l * S x j)
      - T x j * (R x i * S x l - R x l * S x i) + T x l * (R x i * S x j - R x j * S x i)) x₀ := by
    intro i j l
    exact (((cT i).mul (c2 cR cS j l)).sub ((cT j).mul (c2 cR cS i l))).add ((cT l).mul (c2 cR cS i j))
  have cD : ContinuousAt D x₀ := c3 0 1 2
  have cN0 : ContinuousAt N0 x₀ := (c3 3 1 2).neg
  have cN1 : ContinuousAt N1 x₀ := (c3 0 3 2).neg
  have cN2 : ContinuousAt N2 x₀ := (c3 0 1 3).neg
  have d0 : D x₀ ≠ 0 := hD
  have eD : ∀ᶠ x in 𝓝 x₀, D x ≠ 0 := cD.eventually_ne d0
  have sol : ∀ x, D x ≠ 0 → ∀ μ a b, (ev (T x) μ a b = 0 ∧ ev (R x) μ a b = 0 ∧ ev (S x) μ a b = 0) ↔
      (μ = N0 x / D x ∧ a = N1 x / D x ∧ b = N2 x / D x) := by
    intro x hx μ a b
    constructor
    · rintro ⟨h1, h2, h3⟩
      simp only [ev] at h1 h2 h3
      refine ⟨?_, ?_, ?_⟩ <;> rw [eq_div_iff hx]
      · linear_combination (R x 1 * S x 2 - R x 2 * S x 1) * h1 - (T x 1 * S x 2 - T x 2 * S x 1) * h2
          + (T x 1 * R x 2 - T x 2 * R x 1) * h3
      · linear_combination -(R x 0 * S x 2 - R x 2 * S x 0) * h1 + (T x 0 * S x 2 - T x 2 * S x 0) * h2
          - (T x 0 * R x 2 - T x 2 * R x 0) * h3
      · linear_combination (R x 0 * S x 1 - R x 1 * S x 0) * h1 - (T x 0 * S x 1 - T x 1 * S x 0) * h2
          + (T x 0 * R x 1 - T x 1 * R x 0) * h3
    · rintro ⟨rfl, rfl, rfl⟩
      refine ⟨?_, ?_, ?_⟩ <;> simp only [ev] <;> field_simp <;> simp only [D, N0, N1, N2] <;> ring
  constructor
  · filter_upwards [eD] with x hx
    exact ⟨_, _, _, (sol x hx _ _ _).2 ⟨rfl, rfl, rfl⟩, fun _ _ _ h1 h2 h3 => (sol x hx _ _ _).1 ⟨h1, h2, h3⟩⟩
  · intro Φ cΦ pos
    have cΦ := continuousAt_pi.1 cΦ
    have key : ContinuousAt (fun x => ev (Φ x) (N0 x / D x) (N1 x / D x) (N2 x / D x)) x₀ :=
      ((((cΦ 0).mul (cN0.div cD d0)).add ((cΦ 1).mul (cN1.div cD d0))).add
        ((cΦ 2).mul (cN2.div cD d0))).add (cΦ 3)
    have h0 : 0 < ev (Φ x₀) (N0 x₀ / D x₀) (N1 x₀ / D x₀) (N2 x₀ / D x₀) := by
      obtain ⟨h1, h2, h3⟩ := (sol x₀ d0 _ _ _).1 ⟨eT, eR, eS⟩
      rwa [← h1, ← h2, ← h3]
    filter_upwards [eD, key.eventually (lt_mem_nhds h0)] with x hx hp μ a b h1 h2 h3
    obtain ⟨rfl, rfl, rfl⟩ := (sol x hx _ _ _).1 ⟨h1, h2, h3⟩
    exact hp

/-- The special case where only the first equation contains `μ` in the limit. -/
theorem perturb {E : Type*} [TopologicalSpace E] {x₀ : E} {T R S : E → Fin 4 → ℝ}
    (cT : ContinuousAt T x₀) (cR : ContinuousAt R x₀) (cS : ContinuousAt S x₀)
    (hT : T x₀ 0 ≠ 0) (hR : R x₀ 0 = 0) (hS : S x₀ 0 = 0)
    (hD : R x₀ 1 * S x₀ 2 - R x₀ 2 * S x₀ 1 ≠ 0) {a b : ℝ}
    (eR : ev (R x₀) 0 a b = 0) (eS : ev (S x₀) 0 a b = 0) :
    (∀ᶠ x in 𝓝 x₀, ∃ μ a b, ev (T x) μ a b = 0 ∧ ev (R x) μ a b = 0 ∧ ev (S x) μ a b = 0) ∧
    ∀ Φ : E → Fin 4 → ℝ, ContinuousAt Φ x₀ → Φ x₀ 0 = 0 → 0 < ev (Φ x₀) 0 a b →
      ∀ᶠ x in 𝓝 x₀, ∀ μ a b, ev (T x) μ a b = 0 → ev (R x) μ a b = 0 → ev (S x) μ a b = 0 →
        0 < ev (Φ x) μ a b := by
  have d : T x₀ 0 * (R x₀ 1 * S x₀ 2 - R x₀ 2 * S x₀ 1) - T x₀ 1 * (R x₀ 0 * S x₀ 2 - R x₀ 2 * S x₀ 0)
      + T x₀ 2 * (R x₀ 0 * S x₀ 1 - R x₀ 1 * S x₀ 0) ≠ 0 := by
    rw [hR, hS]; simpa using ⟨hT, hD⟩
  have free : ∀ r : Fin 4 → ℝ, r 0 = 0 → ∀ μ, ev r μ a b = ev r 0 a b := by
    intro r hr μ; simp only [ev, hr]; ring
  have eT : ev (T x₀) (-(T x₀ 1 * a + T x₀ 2 * b + T x₀ 3) / T x₀ 0) a b = 0 := by
    simp only [ev]; field_simp; ring
  obtain ⟨h1, h2⟩ := perturb' cT cR cS d eT ((free _ hR _).trans eR) ((free _ hS _).trans eS)
  exact ⟨h1.mono fun x ⟨μ, a, b, h, _⟩ => ⟨μ, a, b, h⟩,
    fun Φ cΦ hΦ pos => h2 Φ cΦ (by rw [free _ hΦ]; exact pos)⟩

end PairwiseAdjacentFaces.EvenRule
