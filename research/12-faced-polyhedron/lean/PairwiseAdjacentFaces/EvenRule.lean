import PairwiseAdjacentFaces.HalfPlane

/-!
# The even rule: planes and contours

The planes and the contours of the faces of the solid with bundles `(k, 2, 2, 2)`, `k + 6` faces, `k` even
(`proofs/even-number-of-faces.md`, `even_rule.py`). A point has the coordinates `(LY, LZ, LP)`, and
`LX = 1 - LY - LZ - LP`; the corners of the tetrahedron are the origin and the three unit points.
-/

open Set

namespace PairwiseAdjacentFaces.EvenRule

/-- The planes: the sheets `1, ..., k` of the large bundle and two sheets of each of the three others. -/
inductive Pl
  | X (i : ℕ)
  | Y1 | Y2 | Z1 | Z2 | P1 | P2
deriving DecidableEq, Repr

open Pl

noncomputable section

/-- The coordinate `n` as an affine function. -/
def co (n : Fin 3) : Space →ᵃ[ℝ] ℝ := (EuclideanSpace.proj n : Space →L[ℝ] ℝ).toLinearMap.toAffineMap

def LY : Space →ᵃ[ℝ] ℝ := co 0
def LZ : Space →ᵃ[ℝ] ℝ := co 1
def LP : Space →ᵃ[ℝ] ℝ := co 2
def LX : Space →ᵃ[ℝ] ℝ := AffineMap.const ℝ Space 1 - LY - LZ - LP

/-- The number `g_i`. -/
def g (i : ℕ) : ℝ := if i = 1 then -1 / 10 else 3 / 2 - 1 / i

/-- The number `f_i`. -/
def f (i : ℕ) : ℝ := 9 / 10 - g i / 5 + g i ^ 2 / 100

/-- The function `v_i`; `A`, `B`, `C` are the barycentric coordinates of the three other bundles. -/
def v (i : ℕ) (A B C : Space →ᵃ[ℝ] ℝ) : Space →ᵃ[ℝ] ℝ := (f i + g i) • A - (1 - f i) • B + f i • C

/-- The functions of the planes, positive on the inner side. -/
def h (k : ℕ) (ε δ : ℝ) : Pl → Space →ᵃ[ℝ] ℝ
  | X i => if i < k then LX + (ε * δ ^ (i - 1)) • v i LY LZ LP else LX
  | Y1 => LY + ε • v 1 LX LP LZ
  | Y2 => LY
  | Z1 => LZ + ε • v 1 LP LX LY
  | Z2 => LZ
  | P1 => LP + ε • v 1 LZ LY LX
  | P2 => LP

/-- `p` lies on the three planes. -/
def On (k : ℕ) (ε δ : ℝ) (A B C : Pl) (p : Space) : Prop := h k ε δ A p = 0 ∧ h k ε δ B p = 0 ∧ h k ε δ C p = 0

/-- The common point of three planes (a junk value if there is none). -/
def vertex (k : ℕ) (ε δ : ℝ) (A B C : Pl) : Space := Classical.epsilon (On k ε δ A B C)

end

/-! ### The contours: corner `m` lies on the face, on entry `m` and on entry `m + 1` of the list -/

/-- `X s, X (s + 1), ...`, `n` terms -/
def up (s n : ℕ) : List Pl := (List.range' s n).map X

/-- `X c, a, X (c + 1), b, X (c + 2), a, X (c + 3), b, ...`, `m` times four terms -/
def zig (a b : Pl) (c : ℕ) : ℕ → List Pl
  | 0 => []
  | m + 1 => X c :: a :: X (c + 1) :: b :: zig a b (c + 2) m

/-- The face of the sheet 1 for `k = 2 m + 2`. -/
def contourOne (m : ℕ) : List Pl := [P1, P2, X 2, Y2, P2, Y1, Z2, Z1, X 2] ++ zig Z1 (X 2) 3 m

/-- The face of an odd sheet `i > 1` for `k = i + 1 + 2 m`. -/
def contourOdd (i m : ℕ) : List Pl :=
  [P1, X (i - 1), P2, X (i + 1), Y2, X (i - 1), Y1, Z2, X (i - 1), Z1] ++ up 1 (i - 1) ++
    X (i + 1) :: zig (X (i - 1)) (X (i + 1)) (i + 2) m

/-- The face of an even sheet `i < k` for `k = i + 2 + 2 m`. -/
def contourEven (i m : ℕ) : List Pl :=
  [P1, X (i + 1), P2, X (i - 1), Y2, X (i + 1), Y1, Z2, X (i + 1), Z1] ++ up 1 (i - 1) ++
    X (i + 1) :: zig (X (i - 1)) (X (i + 1)) (i + 2) m ++ [X (i + 2 + 2 * m), X (i - 1)]

/-- The face of the last sheet `k`. -/
def contourLast (k : ℕ) : List Pl := [P1, P2, X (k - 1), Y2, Y1, Z2, P1, Z1] ++ up 1 (k - 1)

/-- The contours of all faces. -/
def contour (k : ℕ) : Pl → List Pl
  | X i => if i = 1 then contourOne ((k - 2) / 2) else if k ≤ i then contourLast k else
      if i % 2 = 0 then contourEven i ((k - i - 2) / 2) else contourOdd i ((k - i - 1) / 2)
  | Y1 => [P1, P2, X 1, Z2] ++ ((List.range' 0 ((k - 2) / 2)).flatMap fun r => [X (2 + 2 * r), X (3 + 2 * r), Z2]) ++
      [X k, Y2, Z2, Z1, Y2]
  | Y2 => [P1, Y1, Z1, Z2, Y1] ++ (up 1 k).reverse ++ [P2, Z1]
  | Z1 => [Y2, P2, Z2, Y2, Y1, Z2] ++ ((List.range' 0 ((k - 2) / 2)).flatMap fun r => [X 1, X (2 + 2 * r), X (3 + 2 * r)]) ++
      [X 1, X k, P1]
  | Z2 => [P1, P2, Z1, Y2, Y1, Z1, X 1, Y1] ++
      ((List.range' 0 ((k - 2) / 2)).flatMap fun r => [X (2 + 2 * r), X (3 + 2 * r), Y1]) ++ [X k]
  | P1 => P2 :: up 1 k ++ [P2, Z2, X k, Z1, Y2, Y1]
  | P2 => P1 :: up 1 k ++ [P1, Z2, Z1, Y2, X 1, Y1]

theorem contour_ne_nil (k : ℕ) (A : Pl) : contour k A ≠ [] := by
  cases A <;> simp only [contour] <;> (try split_ifs) <;>
    simp [contourOne, contourOdd, contourEven, contourLast]

instance (k : ℕ) (A : Pl) : NeZero (contour k A).length :=
  ⟨fun h => contour_ne_nil k A (List.length_eq_zero_iff.1 h)⟩

/-- The faces of the solid. -/
noncomputable def face (k : ℕ) (ε δ : ℝ) (A : Pl) : Face where
  size := (contour k A).length
  polygon := ⟨fun m => vertex k ε δ A ((contour k A).get m) ((contour k A).get (m + 1))⟩

/-! ### Points on three planes -/

section Vertex

variable {k : ℕ} {ε δ : ℝ} {A B C : Pl} {p : Space}

theorem On.rot (h : On k ε δ A B C p) : On k ε δ B C A p := ⟨h.2.1, h.2.2, h.1⟩
theorem On.swap (h : On k ε δ A B C p) : On k ε δ A C B p := ⟨h.1, h.2.2, h.2.1⟩

theorem vertex_swap (A B C : Pl) : vertex k ε δ A B C = vertex k ε δ A C B := by
  unfold vertex; congr 1; ext p; exact ⟨On.swap, On.swap⟩
theorem vertex_rot (A B C : Pl) : vertex k ε δ A B C = vertex k ε δ B C A := by
  unfold vertex; congr 1; ext p; exact ⟨On.rot, fun h => h.rot.rot⟩

theorem vertex_outer (A B C : Pl) : vertex k ε δ A B C = vertex k ε δ C B A := by
  rw [vertex_rot A, vertex_rot C, vertex_swap B]
theorem vertex_inner (A B C : Pl) : vertex k ε δ A B C = vertex k ε δ B A C := by
  rw [vertex_rot B, vertex_swap A]

end Vertex

theorem rotate_eq' {m : ℕ} [NeZero m] (n : Fin m) : finRotate m n = n + 1 := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (NeZero.ne m)
  exact finRotate_apply n

end PairwiseAdjacentFaces.EvenRule
