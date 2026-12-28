import PairwiseAdjacentFaces.Definition

/-!
# A face on one side of a plane

If all corners of a face have `φ ≥ 0` for an affine function `φ`, then the points of the face with `φ = 0`
lie on its contour: from any other point with `φ = 0` a straight ray leads to infinity.
-/

open Set

namespace PairwiseAdjacentFaces

theorem ray_not_bounded' {p d : Space} (hd : d ≠ 0) :
    ¬ Bornology.IsBounded ((fun t : ℝ => p + t • d) '' Ici 0) := by
  intro hb
  obtain ⟨R, hR⟩ := hb.exists_norm_le
  have hn : 0 < ‖d‖ := norm_pos_iff.2 hd
  have h0 : 0 ≤ R := (norm_nonneg _).trans (hR _ ⟨0, self_mem_Ici, rfl⟩)
  have ht : 0 ≤ (R + ‖p‖ + 1) / ‖d‖ := by positivity
  have h1 := hR _ ⟨_, ht, rfl⟩
  have h2 : ‖((R + ‖p‖ + 1) / ‖d‖) • d‖ = R + ‖p‖ + 1 := by
    rw [norm_smul, Real.norm_of_nonneg ht, div_mul_cancel₀ _ hn.ne']
  have h3 : ‖((R + ‖p‖ + 1) / ‖d‖) • d‖ ≤ ‖p + ((R + ‖p‖ + 1) / ‖d‖) • d‖ + ‖p‖ := by
    have := norm_sub_le (p + ((R + ‖p‖ + 1) / ‖d‖) • d) p
    rwa [add_sub_cancel_left] at this
  linarith

/-- An affine function on a segment. -/
theorem affineSegment_val (φ : Space →ᵃ[ℝ] ℝ) {A B p : Space} (hp : p ∈ affineSegment ℝ A B) :
    ∃ t : ℝ, 0 ≤ t ∧ t ≤ 1 ∧ p = AffineMap.lineMap A B t ∧ φ p = (1 - t) * φ A + t * φ B := by
  obtain ⟨t, ⟨h0, h1⟩, rfl⟩ := hp
  refine ⟨t, h0, h1, rfl, ?_⟩
  rw [AffineMap.apply_lineMap, AffineMap.lineMap_apply_ring']
  ring

theorem edge_eq (F : Face) (m : Fin F.size) :
    F.edge m = affineSegment ℝ (F.polygon m) (F.polygon (finRotate F.size m)) := rfl

theorem mem_contour {F : Face} {p : Space} : p ∈ F.contour ↔ ∃ m, p ∈ F.edge m := mem_iUnion

theorem contour_nonneg {F : Face} (φ : Space →ᵃ[ℝ] ℝ) (h : ∀ m, 0 ≤ φ (F.polygon m)) {p : Space}
    (hp : p ∈ F.contour) : 0 ≤ φ p := by
  obtain ⟨m, hm⟩ := mem_contour.1 hp
  obtain ⟨t, h0, h1, -, e⟩ := affineSegment_val φ (edge_eq F m ▸ hm)
  rw [e]
  exact add_nonneg (mul_nonneg (by linarith) (h _)) (mul_nonneg h0 (h _))

theorem contour_subset_plane (F : Face) : F.contour ⊆ F.plane := by
  intro p hp
  obtain ⟨m, hm⟩ := mem_contour.1 hp
  obtain ⟨t, -, rfl⟩ := edge_eq F m ▸ hm
  exact AffineMap.lineMap_mem _ (subset_affineSpan ℝ _ ⟨_, rfl⟩) (subset_affineSpan ℝ _ ⟨_, rfl⟩)

theorem region_subset_plane (F : Face) : F.region ⊆ F.plane :=
  union_subset (contour_subset_plane F) fun _ h => h.1.1

/-- An affine function that is zero on a set is zero on its span. -/
theorem span_zero (φ : Space →ᵃ[ℝ] ℝ) {S : Set Space} (h : ∀ q ∈ S, φ q = 0) {p : Space} (hp : p ∈ affineSpan ℝ S) :
    φ p = 0 := by
  have h1 : affineSpan ℝ S ≤ (affineSpan ℝ {(0 : ℝ)}).comap φ := by
    rw [affineSpan_le]
    intro q hq
    simp only [AffineSubspace.coe_comap, mem_preimage]
    rw [h q hq]
    exact subset_affineSpan ℝ _ rfl
  simpa using h1 hp

/-- An affine function that is zero at the corners is zero on the whole face. -/
theorem region_zero {F : Face} (φ : Space →ᵃ[ℝ] ℝ) (h : ∀ m, φ (F.polygon m) = 0) {p : Space}
    (hp : p ∈ F.region) : φ p = 0 :=
  span_zero φ (by rintro _ ⟨m, rfl⟩; exact h m) (region_subset_plane F hp)

theorem aff_val (φ : Space →ᵃ[ℝ] ℝ) (c : ℝ) (p q r : Space) : φ (c • (p - q) + r) = c * (φ p - φ q) + φ r := by
  have h1 := φ.map_vadd r (c • (p - q))
  have h2 := φ.linear_apply_vsub p q
  simp only [vadd_eq_add, vsub_eq_sub] at h1 h2
  rw [h1, map_smul, h2, smul_eq_mul]

/-- **The path is one ray.** A point of the face on the border of the half plane is on the contour. -/
theorem mem_contour_of_side {F : Face} (φ : Space →ᵃ[ℝ] ℝ) (h : ∀ m, 0 ≤ φ (F.polygon m))
    {m₀ : Fin F.size} (h₀ : 0 < φ (F.polygon m₀)) {p : Space} (hp : p ∈ F.region) (hφ : φ p = 0) :
    p ∈ F.contour := by
  by_contra hc
  have hi : p ∈ F.inside := hp.resolve_left hc
  set q := F.polygon m₀
  have hq : q ∈ F.plane := subset_affineSpan ℝ _ ⟨m₀, rfl⟩
  have e : ∀ t : ℝ, p + t • (p - q) = AffineMap.lineMap q p (1 + t) := by
    intro t
    rw [AffineMap.lineMap_apply, vsub_eq_sub, vadd_eq_add, add_smul, one_smul]
    abel
  have hv : ∀ t : ℝ, φ (p + t • (p - q)) = -t * φ q := by
    intro t
    rw [e, AffineMap.apply_lineMap, AffineMap.lineMap_apply_ring', hφ]
    ring
  have hd : p - q ≠ 0 := by
    intro h0
    rw [sub_eq_zero.1 h0] at hφ
    exact h₀.ne' hφ
  refine ray_not_bounded' (p := p) hd (hi.2.subset ?_)
  refine IsPreconnected.subset_connectedComponentIn ?_ ⟨0, self_mem_Ici, by simp⟩ ?_
  · exact (isPreconnected_Ici).image _ (by fun_prop)
  · rintro _ ⟨t, ht, rfl⟩
    have ht : 0 ≤ t := ht
    refine ⟨?_, fun hm => ?_⟩
    · change p + t • (p - q) ∈ _
      rw [e]
      exact AffineMap.lineMap_mem _ hq (region_subset_plane F hp)
    · rcases ht.eq_or_lt with rfl | ht
      · exact hc (by simpa using hm)
      · have h1 := contour_nonneg φ h hm
        have h2 := hv t
        change 0 ≤ φ (p + t • (p - q)) at h1
        nlinarith

/-- Two different points with `φ = 0` and a third one with `φ ≠ 0` are not on one line. -/
theorem affineIndependent_of_side {A B C : Space} (φ : Space →ᵃ[ℝ] ℝ) (hne : A ≠ B) (hA : φ A = 0) (hB : φ B = 0)
    (hC : φ C ≠ 0) : AffineIndependent ℝ ![A, B, C] := by
  rw [affineIndependent_iff_not_collinear_set]
  intro hc
  apply hC
  have h1 : C ∈ affineSpan ℝ {A, B} := hc.mem_affineSpan_of_mem_of_ne (by simp) (by simp) (by simp) hne
  exact span_zero φ (by rintro q (rfl | rfl) <;> assumption) h1

/-- On an edge with `φ ≥ 0` at both ends, `φ` is zero on the whole edge or only at an end. -/
theorem edge_zero {A B p : Space} (φ : Space →ᵃ[ℝ] ℝ) (hA : 0 ≤ φ A) (hB : 0 ≤ φ B)
    (hp : p ∈ affineSegment ℝ A B) (h : φ p = 0) :
    (φ A = 0 ∧ φ B = 0) ∨ (φ A = 0 ∧ p = A) ∨ (φ B = 0 ∧ p = B) := by
  obtain ⟨t, h0, h1, hp, e⟩ := affineSegment_val φ hp
  rw [h] at e
  have a1 : 0 ≤ (1 - t) * φ A := mul_nonneg (by linarith) hA
  have a2 : 0 ≤ t * φ B := mul_nonneg h0 hB
  have b1 : (1 - t) * φ A = 0 := by linarith
  have b2 : t * φ B = 0 := by linarith
  rcases mul_eq_zero.1 b1 with c | c
  · have : t = 1 := by linarith
    subst this
    exact Or.inr (Or.inr ⟨by simpa using b2, by simpa using hp⟩)
  · rcases mul_eq_zero.1 b2 with d | d
    · subst d
      exact Or.inr (Or.inl ⟨c, by simpa using hp⟩)
    · exact Or.inl ⟨c, d⟩

end PairwiseAdjacentFaces
