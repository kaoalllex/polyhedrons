import PairwiseAdjacentFaces.Geometry

/-!
# A finite check for one solid

A `Model` is a list of planes with the corners of every face. The conditions below are finite statements
about integers. If they hold, the faces form a closed polyhedron in the sense of `Definition.lean`.

Points outside a face are treated without any theorem on polygons: the certificate contains a path from
the point to infinity that stays in the plane and misses the contour.
-/

open Set

namespace PairwiseAdjacentFaces

open V4

/-- Planes and corners of the faces. The planes in `helpers` only separate edges from each other; for all
solids below but one they are the planes of the faces. -/
structure Model (n : ℕ) where
  plane : Fin n → V4
  helpers : List V4
  corners : Fin n → List V4
  nonempty : ∀ i, NeZero (corners i).length

namespace Model

variable {n : ℕ} (M : Model n)

instance (i : Fin n) : NeZero (M.corners i).length := M.nonempty i

/-- Corner `k` of face `i`. -/
def corner (i : Fin n) (k : Fin (M.corners i).length) : V4 := (M.corners i).get k

/-- The faces of the model. -/
noncomputable def face (i : Fin n) : Face where
  size := (M.corners i).length
  polygon := ⟨fun k => (M.corner i k).pt⟩

/-! ### The conditions -/

/-- `A B` is an edge of face `j`, in one of the two directions. -/
def IsEdge (j : Fin n) (A B : V4) : Prop :=
  ∃ l, (M.corner j l = A ∧ M.corner j (l + 1) = B) ∨ (M.corner j l = B ∧ M.corner j (l + 1) = A)

instance (j : Fin n) (A B : V4) : Decidable (M.IsEdge j A B) := by unfold IsEdge; infer_instance

/-- The corners are points of the plane of their face. -/
def OnPlanes : Prop :=
  ∀ i, ((M.plane i).x ≠ 0 ∨ (M.plane i).y ≠ 0 ∨ (M.plane i).z ≠ 0) ∧
    ∀ k, 0 < (M.corner i k).w ∧ dot (M.plane i) (M.corner i k) = 0

/-- Some plane contains corners `k` and `k + 1` but not corner `k + 2`. -/
def CornersOK : Prop :=
  ∀ i k, ∃ h ∈ M.helpers, dot h (M.corner i k) = 0 ∧ dot h (M.corner i (k + 1)) = 0 ∧
    dot h (M.corner i (k + 2)) ≠ 0

/-- Edges of one face that are not neighbours are separated by one of the planes. -/
def SimpleOK : Prop :=
  ∀ i k l, l ≠ k → l ≠ k + 1 → k ≠ l + 1 → ∃ h ∈ M.helpers, SepClosed h
    (M.corner i k) (M.corner i (k + 1)) (M.corner i l) (M.corner i (l + 1))

/-- Every edge lies in one other face, and all other planes miss one of its ends. -/
def ClosedOK : Prop :=
  ∀ i k, ∃ j, j ≠ i ∧ M.IsEdge j (M.corner i k) (M.corner i (k + 1)) ∧
    ∀ m, m ≠ i → m ≠ j →
      dot (M.plane m) (M.corner i k) ≠ 0 ∨ dot (M.plane m) (M.corner i (k + 1)) ≠ 0

/-- Every corner lies on three planes and is a corner of these three faces. -/
def ThreeOK : Prop :=
  ∀ i k, (Finset.univ.filter fun j => dot (M.plane j) (M.corner i k) = 0).card = 3 ∧
    ∀ j, dot (M.plane j) (M.corner i k) = 0 → ∃ l, M.corner j l = M.corner i k

/-- Every two faces have a common edge. -/
def AdjacentOK : Prop :=
  ∀ i j, i ≠ j → ∃ k, M.IsEdge j (M.corner i k) (M.corner i (k + 1))

instance : Decidable M.OnPlanes := by unfold OnPlanes; infer_instance
instance : Decidable M.CornersOK := by unfold CornersOK; infer_instance
instance : Decidable M.SimpleOK := by unfold SimpleOK; infer_instance
instance : Decidable M.ClosedOK := by unfold ClosedOK; infer_instance
instance : Decidable M.ThreeOK := by unfold ThreeOK; infer_instance
instance : Decidable M.AdjacentOK := by unfold AdjacentOK; infer_instance

/-- The plane through `X` and `Y` that contains the normal of `h`. -/
def join (h X Y : V4) : V4 :=
  let a := h.y * X.z - h.z * X.y; let b := h.z * X.x - h.x * X.z; let c := h.x * X.y - h.y * X.x
  let a' := h.y * Y.z - h.z * Y.y; let b' := h.z * Y.x - h.x * Y.z; let c' := h.x * Y.y - h.y * Y.x
  ⟨a * Y.w - a' * X.w, b * Y.w - b' * X.w, c * Y.w - c' * X.w,
    -(X.x * a' + X.y * b' + X.z * c')⟩

/-- The closed segment `X Y` misses the contour of face `i`. -/
def SegFree (i : Fin n) (X Y : V4) : Prop :=
  ∀ k, SepClosed (join (M.plane i) X Y) X Y (M.corner i k) (M.corner i (k + 1)) ∨
    ∃ h ∈ M.helpers, SepClosed h X Y (M.corner i k) (M.corner i (k + 1))

/-- The open segment `X Y` misses the contour of face `i`. -/
def CellFree (i : Fin n) (X Y : V4) : Prop :=
  ∀ k, ∃ h ∈ M.helpers, SepOpen h X Y (M.corner i k) (M.corner i (k + 1))

instance (i : Fin n) (X Y : V4) : Decidable (M.SegFree i X Y) := by unfold SegFree; infer_instance
instance (i : Fin n) (X Y : V4) : Decidable (M.CellFree i X Y) := by unfold CellFree; infer_instance

/-- The path from `X` through the listed points, whose last entry is a direction, runs in the plane of
face `i` to infinity and misses the contour. -/
def escape (i : Fin n) (X : V4) : List V4 → Bool
  | [] => false
  | [D] => decide (D.w = 0 ∧ (D.x ≠ 0 ∨ D.y ≠ 0 ∨ D.z ≠ 0) ∧ dot (M.plane i) D = 0 ∧ M.SegFree i X D)
  | Y :: Z :: r => decide (0 < Y.w ∧ dot (M.plane i) Y = 0 ∧ M.SegFree i X Y) && escape i Y (Z :: r)

/-- Why a piece of the common line of two faces is harmless. -/
inductive Label
  /-- it is a part of a common edge -/
  | common
  /-- it is outside the first face, with a path to infinity -/
  | first (path : List V4)
  /-- it is outside the second face, with a path to infinity -/
  | second (path : List V4)

/-- The open segment `A B` is outside face `i`. -/
def outside (i : Fin n) (A B : V4) (path : List V4) : Bool :=
  decide (dot (M.plane i) A = 0 ∧ dot (M.plane i) B = 0 ∧ 0 < (add A B).w ∧ M.CellFree i A B) &&
    M.escape i (add A B) path

def labelOK (i j : Fin n) (A B : V4) : Label → Bool
  | .common => decide (∃ k, M.IsEdge j (M.corner i k) (M.corner i (k + 1)) ∧
      (A = M.corner i k ∨ A = M.corner i (k + 1)) ∧ (B = M.corner i k ∨ B = M.corner i (k + 1)))
  | .first path => M.outside i A B path
  | .second path => M.outside j A B path

/-- A point of the common line, the reason for the point and the reason for the piece after it. -/
structure Node where
  point : V4
  here : Label
  after : Label

/-- The common line from the first listed point on. -/
def coverFrom (i j : Fin n) : List Node → Bool
  | [] => false
  | [N] => decide (0 < N.point.w ∧ dot (M.plane i) N.point = 0 ∧ dot (M.plane j) N.point = 0) &&
      M.labelOK i j N.point N.point N.here &&
      M.labelOK i j N.point (cross (M.plane i) (M.plane j)) N.after
  | N :: N' :: r =>
      decide (0 < N.point.w ∧ dot (M.plane i) N.point = 0 ∧ dot (M.plane j) N.point = 0) &&
      M.labelOK i j N.point N.point N.here && M.labelOK i j N.point N'.point N.after &&
      coverFrom i j (N' :: r)

/-- The whole common line; `before` is the reason for the piece before the first point. -/
def cover (i j : Fin n) (before : Label) : List Node → Bool
  | [] => false
  | N :: r => decide (cross (M.plane i) (M.plane j) ≠ ⟨0, 0, 0, 0⟩) &&
      M.labelOK i j N.point (neg (cross (M.plane i) (M.plane j))) before && M.coverFrom i j (N :: r)

/-- Every two faces have only common edges in common. -/
def EmbeddedOK (cert : Fin n → Fin n → Label × List Node) : Prop :=
  ∀ i j, i < j → M.cover i j (cert i j).1 (cert i j).2 = true

instance (cert : Fin n → Fin n → Label × List Node) : Decidable (M.EmbeddedOK cert) := by
  unfold EmbeddedOK; infer_instance

/-! ### The conditions suffice -/

theorem rotate_eq {m : ℕ} [NeZero m] (k : Fin m) : finRotate m k = k + 1 := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (NeZero.ne m)
  exact finRotate_apply k

open Fin.CommRing in
theorem sub_one_add_two {m : ℕ} [NeZero m] (k : Fin m) : k - 1 + 2 = k + 1 := by ring

variable {M}

theorem face_edge (h1 : M.OnPlanes) (i : Fin n) (k : Fin (M.corners i).length) :
    (M.face i).edge k = seg (M.corner i k) (M.corner i (k + 1)) := by
  rw [← affineSegment_eq_seg ((h1 i).2 k).1 ((h1 i).2 (k + 1)).1]
  have : finRotate (M.corners i).length k = k + 1 := rotate_eq k
  change affineSegment ℝ (M.corner i k).pt (M.corner i (finRotate (M.corners i).length k)).pt = _
  rw [this]

theorem isCommonEdge (h1 : M.OnPlanes) {i j : Fin n} {k : Fin (M.corners i).length}
    (h : M.IsEdge j (M.corner i k) (M.corner i (k + 1))) :
    IsCommonEdge (M.face i) (M.face j) (seg (M.corner i k) (M.corner i (k + 1))) := by
  refine ⟨⟨k, face_edge h1 i k⟩, ?_⟩
  obtain ⟨l, ⟨a, b⟩ | ⟨a, b⟩⟩ := h
  · exact ⟨l, by rw [face_edge h1 j l, a, b]⟩
  · exact ⟨l, by rw [face_edge h1 j l, a, b, seg_comm]⟩

/-- The linear part of a plane function. -/
noncomputable def lin (h : V4) : Space →ₗ[ℝ] ℝ where
  toFun v := h.x * v 0 + h.y * v 1 + h.z * v 2
  map_add' u v := by simp only [PiLp.add_apply]; ring
  map_smul' c v := by simp only [PiLp.smul_apply, smul_eq_mul, RingHom.id_apply]; ring

theorem lin_sub (h : V4) (p q : Space) : lin h (p - q) = val h p - val h q := by
  simp only [lin, val, LinearMap.coe_mk, AddHom.coe_mk, PiLp.sub_apply]; ring

theorem properCorners (h1 : M.OnPlanes) (h2 : M.CornersOK) (i : Fin n) :
    (M.face i).ProperCorners := by
  intro (k : Fin (M.corners i).length)
  change AffineIndependent ℝ ![(M.corner i k).pt, (M.corner i (k + 1)).pt, (M.corner i (k + 2)).pt]
  rw [affineIndependent_iff_not_collinear_set, collinear_iff_of_mem (p₀ := (M.corner i k).pt) (by simp)]
  rintro ⟨v, hv⟩
  have w := fun k => ((h1 i).2 k).1
  obtain ⟨r, hr⟩ := hv (M.corner i (k + 1)).pt (by simp)
  obtain ⟨s, hs⟩ : ∃ s : ℝ, (M.corner i (k + 2)).pt = s • v +ᵥ (M.corner i k).pt :=
    hv _ (Or.inr (Or.inr rfl))
  obtain ⟨h, -, a, b, c⟩ := h2 i k
  obtain ⟨h', -, a', b', c'⟩ := h2 i (k - 1)
  rw [sub_add_cancel] at b'
  rw [sub_one_add_two] at c'
  have e1 : ∀ h, val h (M.corner i (k + 1)).pt = r * lin h v + val h (M.corner i k).pt := by
    intro h
    have : lin h ((M.corner i (k + 1)).pt - (M.corner i k).pt) = r * lin h v := by
      rw [hr, vadd_eq_add, add_sub_cancel_right, map_smul, smul_eq_mul]
    rw [lin_sub] at this; linarith
  have e2 : ∀ h, val h (M.corner i (k + 2)).pt = s * lin h v + val h (M.corner i k).pt := by
    intro h
    have : lin h ((M.corner i (k + 2)).pt - (M.corner i k).pt) = s * lin h v := by
      rw [hs, vadd_eq_add, add_sub_cancel_right, map_smul, smul_eq_mul]
    rw [lin_sub] at this; linarith
  have r0 : r ≠ 0 := by
    rintro rfl
    apply c'
    rw [← val_pt_eq_zero (w _), e1, (val_pt_eq_zero (w _) _).2 b']
    simp
  have l0 : lin h v = 0 := by
    have := e1 h
    rw [(val_pt_eq_zero (w _) _).2 a, (val_pt_eq_zero (w _) _).2 b, add_zero] at this
    exact (mul_eq_zero.1 this.symm).resolve_left r0
  apply c
  rw [← val_pt_eq_zero (w _), e2, l0, (val_pt_eq_zero (w _) _).2 a]
  simp

theorem vectorSpan_eq (h1 : M.OnPlanes) (h2 : M.CornersOK) (i : Fin n) :
    vectorSpan ℝ (range (M.face i).polygon) = LinearMap.ker (lin (M.plane i)) ∧
      Module.finrank ℝ (LinearMap.ker (lin (M.plane i))) = 2 := by
  have hr : Module.finrank ℝ (LinearMap.ker (lin (M.plane i))) = 2 := by
    have hs : Function.Surjective (lin (M.plane i)) := by
      apply LinearMap.surjective
      intro h0
      have e : ∀ v : Space, lin (M.plane i) v = 0 := fun v => by rw [h0]; rfl
      have e0 := e !₂[1, 0, 0]
      have e1 := e !₂[0, 1, 0]
      have e2 := e !₂[0, 0, 1]
      simp [lin] at e0 e1 e2
      rcases (h1 i).1 with h | h | h
      · exact h e0
      · exact h e1
      · exact h e2
    have := LinearMap.finrank_range_add_finrank_ker (lin (M.plane i))
    rw [LinearMap.range_eq_top.2 hs, finrank_top] at this
    simp at this
    omega
  refine ⟨?_, hr⟩
  apply Submodule.eq_of_le_of_finrank_le
  · rw [vectorSpan_def, Submodule.span_le]
    rintro _ ⟨_, ⟨k, rfl⟩, _, ⟨l, rfl⟩, rfl⟩
    change lin (M.plane i) ((M.corner i k).pt - (M.corner i l).pt) = 0
    rw [lin_sub, (val_pt_eq_zero ((h1 i).2 k).1 _).2 ((h1 i).2 k).2,
      (val_pt_eq_zero ((h1 i).2 l).1 _).2 ((h1 i).2 l).2, sub_zero]
  · rw [hr]
    have h := properCorners h1 h2 i 0
    have h' := h.finrank_vectorSpan (n := 2) (by simp)
    rw [← h']
    apply Submodule.finrank_mono
    apply vectorSpan_mono
    rintro _ ⟨k, rfl⟩
    fin_cases k <;> exact mem_range_self _

theorem planar (h1 : M.OnPlanes) (h2 : M.CornersOK) (i : Fin n) : (M.face i).Planar := by
  obtain ⟨h, h'⟩ := vectorSpan_eq h1 h2 i
  rw [Face.Planar, coplanar_iff_finrank_le_two, h, h']

theorem plane_eq (h1 : M.OnPlanes) (h2 : M.CornersOK) (i : Fin n) :
    (M.face i).plane = {p | val (M.plane i) p = 0} := by
  ext p
  have hm : (M.corner i 0).pt ∈ affineSpan ℝ (range (M.face i).polygon) :=
    subset_affineSpan ℝ _ ⟨(0 : Fin (M.corners i).length), rfl⟩
  rw [Face.plane, SetLike.mem_coe, ← AffineSubspace.vsub_right_mem_direction_iff_mem hm,
    direction_affineSpan, (vectorSpan_eq h1 h2 i).1, LinearMap.mem_ker, vsub_eq_sub, lin_sub,
    (val_pt_eq_zero ((h1 i).2 0).1 _).2 ((h1 i).2 0).2, sub_zero]
  rfl

theorem simple (h1 : M.OnPlanes) (h3 : M.SimpleOK) (i : Fin n) : (M.face i).Simple := by
  intro (k : Fin (M.corners i).length) (l : Fin (M.corners i).length) a b c
  obtain ⟨_, -, hm⟩ := h3 i k l a b c
  rw [face_edge h1, face_edge h1]
  exact sepClosed_disjoint hm

theorem seg_val {h A B : V4} (hA : dot h A = 0) (hB : dot h B = 0) {p : Space} (hp : p ∈ seg A B) :
    val h p = 0 := by
  obtain ⟨α, β, -, -, c⟩ := hp
  rw [val_comb h c, hA, hB]; simp

theorem closed (h1 : M.OnPlanes) (h4 : M.ClosedOK) (i : Fin n) (k : Fin (M.corners i).length) :
    ∃! j, j ≠ i ∧ ∃ l, (M.face j).edge l = (M.face i).edge k := by
  obtain ⟨j, hj, he, hu⟩ := h4 i k
  refine ⟨j, ⟨hj, ?_⟩, ?_⟩
  · rw [face_edge h1]; exact (isCommonEdge h1 he).2
  · rintro m ⟨hm, (l : Fin (M.corners m).length), hl⟩
    by_contra hmj
    rw [face_edge h1, face_edge h1] at hl
    have key : ∀ p ∈ seg (M.corner i k) (M.corner i (k + 1)), val (M.plane m) p = 0 := by
      intro p hp
      rw [← hl] at hp
      exact seg_val ((h1 m).2 _).2 ((h1 m).2 _).2 hp
    rcases hu m hm hmj with h | h
    · exact h ((val_pt_eq_zero ((h1 i).2 _).1 _).1 (key _ (pt_mem_seg ((h1 i).2 _).1 _)))
    · refine h ((val_pt_eq_zero ((h1 i).2 _).1 _).1 (key _ ?_))
      rw [seg_comm]; exact pt_mem_seg ((h1 i).2 _).1 _

theorem facesAtCorner (h1 : M.OnPlanes) (i : Fin n) (k : Fin (M.corners i).length)
    (h : ∀ j, dot (M.plane j) (M.corner i k) = 0 → ∃ l, M.corner j l = M.corner i k) :
    {j | (M.face i).polygon k ∈ range (M.face j).polygon}.ncard =
      (Finset.univ.filter fun j => dot (M.plane j) (M.corner i k) = 0).card := by
  rw [← Set.ncard_coe_finset]
  congr 1
  ext j
  simp only [mem_ofPred_eq, Finset.coe_filter, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨(l : Fin (M.corners j).length), hl⟩
    have hl : (M.corner j l).pt = (M.corner i k).pt := hl
    rw [← val_pt_eq_zero ((h1 i).2 k).1, ← hl]
    exact (val_pt_eq_zero ((h1 j).2 l).1 _).2 ((h1 j).2 l).2
  · intro hj
    obtain ⟨l, hl⟩ := h j hj
    exact ⟨l, by change (M.corner j l).pt = (M.corner i k).pt; rw [hl]⟩

theorem threeAtCorner (h1 : M.OnPlanes) (h5 : M.ThreeOK) (i : Fin n)
    (k : Fin (M.corners i).length) :
    {j | (M.face i).polygon k ∈ range (M.face j).polygon}.ncard = 3 := by
  rw [facesAtCorner h1 i k (h5 i k).2, (h5 i k).1]

theorem pairwiseAdjacent (h1 : M.OnPlanes) (h6 : M.AdjacentOK) : PairwiseAdjacent M.face := by
  intro i j hij
  obtain ⟨k, hk⟩ := h6 i j hij
  exact ⟨_, isCommonEdge h1 hk⟩

/-! ### Embeddedness -/

theorem contour_eq (h1 : M.OnPlanes) (i : Fin n) :
    (M.face i).contour = ⋃ k, seg (M.corner i k) (M.corner i (k + 1)) := by
  rw [← iUnion_congr fun k => face_edge h1 i k]; rfl

theorem region_val (h1 : M.OnPlanes) (h2 : M.CornersOK) {i : Fin n} {p : Space}
    (hp : p ∈ (M.face i).region) : val (M.plane i) p = 0 := by
  rcases hp with hp | hp
  · rw [contour_eq h1, mem_iUnion] at hp
    obtain ⟨k, hk⟩ := hp
    exact seg_val ((h1 i).2 _).2 ((h1 i).2 _).2 hk
  · have := hp.1.1
    rwa [plane_eq h1 h2] at this

theorem segFree_subset (h1 : M.OnPlanes) (h2 : M.CornersOK) {i : Fin n} {X Y : V4}
    (hX : dot (M.plane i) X = 0) (hY : dot (M.plane i) Y = 0) (h : M.SegFree i X Y) :
    seg X Y ⊆ (M.face i).plane \ (M.face i).contour := by
  intro p hp
  refine ⟨by rw [plane_eq h1 h2]; exact seg_val hX hY hp, ?_⟩
  rw [contour_eq h1, mem_iUnion]
  rintro ⟨k, hk⟩
  rcases h k with h | ⟨_, -, h⟩ <;> exact Set.disjoint_left.1 (sepClosed_disjoint h) hp hk

theorem cellFree_subset (h1 : M.OnPlanes) (h2 : M.CornersOK) {i : Fin n} {X Y : V4}
    (hX : dot (M.plane i) X = 0) (hY : dot (M.plane i) Y = 0) (h : M.CellFree i X Y) :
    cell X Y ⊆ (M.face i).plane \ (M.face i).contour := by
  intro p hp
  refine ⟨by rw [plane_eq h1 h2]; exact seg_val hX hY (cell_subset_seg _ _ hp), ?_⟩
  rw [contour_eq h1, mem_iUnion]
  rintro ⟨k, hk⟩
  obtain ⟨_, -, h⟩ := h k
  exact Set.disjoint_left.1 (sepOpen_disjoint h) hp hk

theorem escape_sound (h1 : M.OnPlanes) (h2 : M.CornersOK) {i : Fin n} (path : List V4) :
    ∀ X : V4, 0 < X.w → dot (M.plane i) X = 0 → M.escape i X path = true →
      ∃ S, IsPreconnected S ∧ X.pt ∈ S ∧ S ⊆ (M.face i).plane \ (M.face i).contour ∧
        ¬ Bornology.IsBounded S := by
  induction path with
  | nil => intro X _ _ h; simp [escape] at h
  | cons Y r ih =>
    intro X hX hX' h
    cases r with
    | nil =>
      simp only [escape, decide_eq_true_eq] at h
      obtain ⟨a, b, c, d⟩ := h
      exact ⟨seg X Y, seg_preconnected _ _, pt_mem_seg hX _, segFree_subset h1 h2 hX' c d,
        ray_not_bounded hX a b⟩
    | cons Z r =>
      simp only [escape, Bool.and_eq_true, decide_eq_true_eq] at h
      obtain ⟨⟨a, b, c⟩, d⟩ := h
      obtain ⟨S, s1, s2, s3, s4⟩ := ih Y a b d
      refine ⟨seg X Y ∪ S, (seg_preconnected X Y).union Y.pt ?_ s2 s1, Or.inl (pt_mem_seg hX _),
        union_subset (segFree_subset h1 h2 hX' b c) s3, fun hb => s4 (hb.subset subset_union_right)⟩
      rw [seg_comm]; exact pt_mem_seg a _

theorem outside_sound (h1 : M.OnPlanes) (h2 : M.CornersOK) {i : Fin n} {A B : V4} {path : List V4}
    (h : M.outside i A B path = true) {p : Space} (hp : p ∈ cell A B) :
    p ∉ (M.face i).region := by
  simp only [outside, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨a, b, c, d⟩, e⟩ := h
  have h0 : dot (M.plane i) (add A B) = 0 := by
    have : dot (M.plane i) (add A B) = dot (M.plane i) A + dot (M.plane i) B := by
      simp only [dot, add]; ring
    rw [this, a, b]; rfl
  obtain ⟨S, s1, s2, s3, s4⟩ := escape_sound h1 h2 path _ c h0 e
  have hc := cellFree_subset h1 h2 a b d
  have hw : (0 : ℝ) < (add A B).w := by exact_mod_cast c
  have hm : (add A B).pt ∈ cell A B := by
    obtain ⟨c0, c1, c2, c3⟩ := pt_comb c (add A B)
    refine ⟨1 / (add A B).w, 1 / (add A B).w, by positivity, by positivity, ?_, ?_, ?_, ?_⟩
    · have : ((add A B).w : ℝ) = A.w + B.w := by simp [add]
      rw [← mul_add, ← this, one_div_mul_cancel hw.ne']
    · rw [← c1]; simp only [add]; push_cast; ring
    · rw [← c2]; simp only [add]; push_cast; ring
    · rw [← c3]; simp only [add]; push_cast; ring
  rintro (hq | hq)
  · exact (hc hp).2 hq
  · apply s4
    refine hq.2.subset ((subset_union_right (s := cell A B)).trans ?_)
    exact ((cell_preconnected A B).union _ hm s2 s1).subset_connectedComponentIn (Or.inl hp)
      (union_subset hc s3)

theorem label_sound (h1 : M.OnPlanes) (h2 : M.CornersOK) {i j : Fin n} {A B : V4} {L : Label}
    (h : M.labelOK i j A B L = true) {p : Space} (hp : p ∈ cell A B)
    (hi : p ∈ (M.face i).region) (hj : p ∈ (M.face j).region) :
    ∃ s, IsCommonEdge (M.face i) (M.face j) s ∧ p ∈ s := by
  cases L with
  | first path => exact absurd hi (outside_sound h1 h2 h hp)
  | second path => exact absurd hj (outside_sound h1 h2 h hp)
  | common =>
    simp only [labelOK, decide_eq_true_eq] at h
    obtain ⟨k, he, hA, hB⟩ := h
    refine ⟨_, isCommonEdge h1 he, ?_⟩
    obtain ⟨α, β, hα, hβ, c0, c1, c2, c3⟩ := hp
    rcases hA with rfl | rfl <;> rcases hB with rfl | rfl
    · exact ⟨α + β, 0, by positivity, le_rfl, by linarith, by linarith, by linarith, by linarith⟩
    · exact ⟨α, β, hα.le, hβ.le, c0, c1, c2, c3⟩
    · exact ⟨β, α, hβ.le, hα.le, by linarith, by linarith, by linarith, by linarith⟩
    · exact ⟨0, α + β, le_rfl, by positivity, by linarith, by linarith, by linarith, by linarith⟩

section Line

variable {h g : V4} {p : Space}

theorem comb_exists {A B : V4} {α β : ℝ} (h : α * A.w + β * B.w = 1) : ∃ p, Comb A B α β p :=
  ⟨!₂[α * A.x + β * B.x, α * A.y + β * B.y, α * A.z + β * B.z], h, by simp, by simp, by simp⟩

theorem dot_cross_left (h g : V4) : dot h (cross h g) = 0 := by simp only [dot, cross]; ring
theorem dot_cross_right (h g : V4) : dot g (cross h g) = 0 := by simp only [dot, cross]; ring

theorem dot_cross_pos (h0 : cross h g ≠ ⟨0, 0, 0, 0⟩) :
    (0 : ℝ) < dot (cross h g) (cross h g) := by
  have : 0 < dot (cross h g) (cross h g) := by
    by_contra! hc
    apply h0
    have e : dot (cross h g) (cross h g) =
        (cross h g).x ^ 2 + (cross h g).y ^ 2 + (cross h g).z ^ 2 := by
      simp only [dot, cross]; ring
    rw [e] at hc
    have hx : (cross h g).x = 0 := by
      nlinarith [sq_nonneg (cross h g).x, sq_nonneg (cross h g).y, sq_nonneg (cross h g).z]
    have hy : (cross h g).y = 0 := by
      nlinarith [sq_nonneg (cross h g).x, sq_nonneg (cross h g).y, sq_nonneg (cross h g).z]
    have hz : (cross h g).z = 0 := by
      nlinarith [sq_nonneg (cross h g).x, sq_nonneg (cross h g).y, sq_nonneg (cross h g).z]
    exact (V4.mk.injEq ..).mpr ⟨hx, hy, hz, rfl⟩
  exact_mod_cast this

/-- A point of the line with the right value is the combination. -/
theorem mem_cell_of_val (h0 : cross h g ≠ ⟨0, 0, 0, 0⟩) (hp : val h p = 0) (gp : val g p = 0)
    {A B : V4} (hA : dot h A = 0) (gA : dot g A = 0) (hB : dot h B = 0) (gB : dot g B = 0)
    {α β : ℝ} (hα : 0 < α) (hβ : 0 < β) (hw : α * A.w + β * B.w = 1)
    (e : α * dot (cross h g) A + β * dot (cross h g) B = val (cross h g) p) : p ∈ cell A B := by
  obtain ⟨q, hq⟩ := comb_exists hw
  have : p = q := by
    apply eq_of_line h0 hp gp
    · rw [val_comb h hq, hA, hB]; simp
    · rw [val_comb g hq, gA, gB]; simp
    · rw [val_comb _ hq, e]
  exact ⟨α, β, hα, hβ, this ▸ hq⟩

variable (h0 : cross h g ≠ ⟨0, 0, 0, 0⟩) (hp : val h p = 0) (gp : val g p = 0)
  {A : V4} (wA : 0 < A.w) (hA : dot h A = 0) (gA : dot g A = 0)
include h0 hp gp wA hA gA

theorem mem_point (e : val (cross h g) p = val (cross h g) A.pt) : p ∈ cell A A := by
  have w : (0 : ℝ) < A.w := by exact_mod_cast wA
  refine mem_cell_of_val h0 hp gp hA gA hA gA (α := 1 / (2 * A.w)) (β := 1 / (2 * A.w))
    (by positivity) (by positivity) (by field_simp; norm_num) ?_
  rw [e, val_pt wA]; field_simp; ring

theorem mem_after (e : val (cross h g) A.pt < val (cross h g) p) : p ∈ cell A (cross h g) := by
  have w : (0 : ℝ) < A.w := by exact_mod_cast wA
  have d := dot_cross_pos h0
  refine mem_cell_of_val h0 hp gp hA gA (dot_cross_left h g) (dot_cross_right h g)
    (α := 1 / A.w) (β := (val (cross h g) p - val (cross h g) A.pt) / dot (cross h g) (cross h g))
    (by positivity) (div_pos (by linarith) d) ?_ ?_
  · have : (cross h g).w = 0 := rfl
    rw [this]; simp [w.ne']
  · rw [div_mul_cancel₀ _ d.ne', val_pt wA]; ring

theorem mem_before (e : val (cross h g) p < val (cross h g) A.pt) :
    p ∈ cell A (neg (cross h g)) := by
  have w : (0 : ℝ) < A.w := by exact_mod_cast wA
  have d := dot_cross_pos h0
  have n1 : ∀ k : V4, dot k (neg (cross h g)) = -dot k (cross h g) := by
    intro k; simp only [dot, neg]; ring
  refine mem_cell_of_val h0 hp gp hA gA (by rw [n1, dot_cross_left]; rfl)
    (by rw [n1, dot_cross_right]; rfl)
    (α := 1 / A.w) (β := (val (cross h g) A.pt - val (cross h g) p) / dot (cross h g) (cross h g))
    (by positivity) (div_pos (by linarith) d) ?_ ?_
  · have : (neg (cross h g)).w = 0 := rfl
    rw [this]; simp [w.ne']
  · rw [n1]; push_cast; rw [mul_neg, div_mul_cancel₀ _ d.ne', val_pt wA]; ring

theorem mem_between {B : V4} (wB : 0 < B.w) (hB : dot h B = 0) (gB : dot g B = 0)
    (e : val (cross h g) A.pt < val (cross h g) p) (e' : val (cross h g) p < val (cross h g) B.pt) :
    p ∈ cell A B := by
  have w : (0 : ℝ) < A.w := by exact_mod_cast wA
  have w' : (0 : ℝ) < B.w := by exact_mod_cast wB
  have d : 0 < val (cross h g) B.pt - val (cross h g) A.pt := by linarith
  refine mem_cell_of_val h0 hp gp hA gA hB gB
    (α := (val (cross h g) B.pt - val (cross h g) p) /
      (val (cross h g) B.pt - val (cross h g) A.pt) / A.w)
    (β := (val (cross h g) p - val (cross h g) A.pt) /
      (val (cross h g) B.pt - val (cross h g) A.pt) / B.w)
    (div_pos (div_pos (by linarith) d) w) (div_pos (div_pos (by linarith) d) w') ?_ ?_
  · rw [div_mul_cancel₀ _ w.ne', div_mul_cancel₀ _ w'.ne', ← add_div, div_eq_one_iff_eq d.ne']
    ring
  · have a1 : (dot (cross h g) A : ℝ) = val (cross h g) A.pt * A.w := by
      rw [val_pt wA, div_mul_cancel₀ _ w.ne']
    have a2 : (dot (cross h g) B : ℝ) = val (cross h g) B.pt * B.w := by
      rw [val_pt wB, div_mul_cancel₀ _ w'.ne']
    rw [a1, a2]
    have := d.ne'
    field_simp
    ring

end Line

theorem coverFrom_sound (h1 : M.OnPlanes) (h2 : M.CornersOK) {i j : Fin n}
    (h0 : cross (M.plane i) (M.plane j) ≠ ⟨0, 0, 0, 0⟩) {p : Space}
    (hi : p ∈ (M.face i).region) (hj : p ∈ (M.face j).region) (r : List Node) :
    ∀ N : Node, M.coverFrom i j (N :: r) = true →
      val (cross (M.plane i) (M.plane j)) N.point.pt ≤ val (cross (M.plane i) (M.plane j)) p →
      ∃ s, IsCommonEdge (M.face i) (M.face j) s ∧ p ∈ s := by
  have vi := region_val h1 h2 hi
  have vj := region_val h1 h2 hj
  induction r with
  | nil =>
    intro N h e
    simp only [coverFrom, Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨⟨⟨a, b, c⟩, d⟩, f⟩ := h
    rcases e.eq_or_lt with e | e
    · exact label_sound h1 h2 d (mem_point h0 vi vj a b c e.symm) hi hj
    · exact label_sound h1 h2 f (mem_after h0 vi vj a b c e) hi hj
  | cons N' r ih =>
    intro N h e
    simp only [coverFrom, Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨⟨⟨⟨a, b, c⟩, d⟩, f⟩, k⟩ := h
    rcases e.eq_or_lt with e | e
    · exact label_sound h1 h2 d (mem_point h0 vi vj a b c e.symm) hi hj
    · rcases le_or_gt (val (cross (M.plane i) (M.plane j)) N'.point.pt)
        (val (cross (M.plane i) (M.plane j)) p) with e' | e'
      · exact ih N' k e'
      · have k' : 0 < N'.point.w ∧ dot (M.plane i) N'.point = 0 ∧ dot (M.plane j) N'.point = 0 := by
          cases r <;> simp only [coverFrom, Bool.and_eq_true, decide_eq_true_eq] at k <;>
            simp only [k, and_self]
        exact label_sound h1 h2 f (mem_between h0 vi vj a b c k'.1 k'.2.1 k'.2.2 e e') hi hj

theorem cover_sound (h1 : M.OnPlanes) (h2 : M.CornersOK) {i j : Fin n} {L : Label} {r : List Node}
    (h : M.cover i j L r = true) {p : Space}
    (hi : p ∈ (M.face i).region) (hj : p ∈ (M.face j).region) :
    ∃ s, IsCommonEdge (M.face i) (M.face j) s ∧ p ∈ s := by
  cases r with
  | nil => simp [cover] at h
  | cons N r =>
    simp only [cover, Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨⟨h0, h3⟩, h4⟩ := h
    rcases le_or_gt (val (cross (M.plane i) (M.plane j)) N.point.pt)
      (val (cross (M.plane i) (M.plane j)) p) with e | e
    · exact coverFrom_sound h1 h2 h0 hi hj r N h4 e
    · have k : 0 < N.point.w ∧ dot (M.plane i) N.point = 0 ∧ dot (M.plane j) N.point = 0 := by
        cases r <;> simp only [coverFrom, Bool.and_eq_true, decide_eq_true_eq] at h4 <;>
          simp only [h4, and_self]
      exact label_sound h1 h2 h3 (mem_before h0 (region_val h1 h2 hi) (region_val h1 h2 hj)
        k.1 k.2.1 k.2.2 e) hi hj

theorem IsCommonEdge.symm {A B : Face} {s : Set Space} (h : IsCommonEdge A B s) :
    IsCommonEdge B A s := ⟨h.2, h.1⟩

theorem embedded (h1 : M.OnPlanes) (h2 : M.CornersOK) {cert : Fin n → Fin n → Label × List Node}
    (h7 : M.EmbeddedOK cert) (i j : Fin n) (hij : i ≠ j) :
    ∀ p ∈ (M.face i).region ∩ (M.face j).region,
      ∃ s, IsCommonEdge (M.face i) (M.face j) s ∧ p ∈ s := by
  rintro p ⟨hi, hj⟩
  rcases lt_or_gt_of_ne hij with h | h
  · exact cover_sound h1 h2 (h7 i j h) hi hj
  · obtain ⟨s, hs, hp⟩ := cover_sound h1 h2 (h7 j i h) hj hi
    exact ⟨s, IsCommonEdge.symm hs, hp⟩

/-- The finite conditions together prove that the faces form a closed polyhedron. -/
theorem isClosedPolyhedron (hn : 0 < n) (h1 : M.OnPlanes) (h2 : M.CornersOK) (h3 : M.SimpleOK)
    (h4 : M.ClosedOK) (h5 : M.ThreeOK) {cert : Fin n → Fin n → Label × List Node}
    (h7 : M.EmbeddedOK cert) : IsClosedPolyhedron M.face where
  nonempty := hn
  planar := planar h1 h2
  properCorners := properCorners h1 h2
  simple := simple h1 h3
  closed := closed h1 h4
  threeAtCorner := threeAtCorner h1 h5
  embedded := embedded h1 h2 h7

end Model

end PairwiseAdjacentFaces
