import PairwiseAdjacentFaces.EvenRule

/-!
# The even rule: contours and signs as explicit tables

`ent k F m` is entry `m` of the contour of the face `F`; `sg k A B C D` is the sign of the plane `D` at the common point of
the planes `A, B, C`. Nothing here is a claim; `isPt` says for which points the table is meant.
-/

namespace PairwiseAdjacentFaces.EvenRule

open Pl

/-- The planes of the solid. -/
def pl (k : ℕ) : List Pl := (List.range' 1 k).map X ++ [Y1, Y2, Z1, Z2, P1, P2]

/-- `D` is one of the planes of the solid. -/
def InPl (k : ℕ) : Pl → Prop
  | X i => 1 ≤ i ∧ i ≤ k
  | _ => True

instance (k : ℕ) (D : Pl) : Decidable (InPl k D) := by cases D <;> unfold InPl <;> infer_instance

/-! ### Contours -/

/-- The number of corners. -/
def len (k : ℕ) : Pl → ℕ
  | X i => if i = 1 then 2 * k + 5 else if i = k then k + 7 else 2 * k + 8 - i
  | Y1 => 3 * (k / 2) + 6
  | Z1 => 3 * (k / 2) + 6
  | Z2 => 3 * (k / 2) + 6
  | _ => k + 7

/-- The contour of the sheet `i`. -/
def entX (k i m : ℕ) : Pl :=
  if i = 1 then
    if m < 9 then [P1, P2, X 2, Y2, P2, Y1, Z2, Z1, X 2].getD m P1
    else if (m - 9) % 4 = 0 then X (3 + 2 * ((m - 9) / 4))
    else if (m - 9) % 4 = 1 then Z1
    else if (m - 9) % 4 = 2 then X (4 + 2 * ((m - 9) / 4))
    else X 2
  else if i = k then
    if m < 8 then [P1, P2, X (k - 1), Y2, Y1, Z2, P1, Z1].getD m P1 else X (m - 7)
  else if m < 10 then
    if i % 2 = 0 then [P1, X (i + 1), P2, X (i - 1), Y2, X (i + 1), Y1, Z2, X (i + 1), Z1].getD m P1
    else [P1, X (i - 1), P2, X (i + 1), Y2, X (i - 1), Y1, Z2, X (i - 1), Z1].getD m P1
  else if m < 9 + i then X (m - 9)
  else if m = 9 + i then X (i + 1)
  else if (m - 10 - i) % 4 = 0 then X (i + 2 + 2 * ((m - 10 - i) / 4))
  else if (m - 10 - i) % 4 = 1 then X (i - 1)
  else if (m - 10 - i) % 4 = 2 then X (i + 3 + 2 * ((m - 10 - i) / 4))
  else X (i + 1)

/-- Entry `m < len k F` of the contour of the face `F`. -/
def ent (k : ℕ) (F : Pl) (m : ℕ) : Pl :=
  match F with
  | X i => entX k i m
  | Y1 =>
    if m < 4 then [P1, P2, X 1, Z2].getD m P1
    else if m < 3 * (k / 2) + 1 then
      if (m - 4) % 3 = 0 then X (2 + 2 * ((m - 4) / 3)) else if (m - 4) % 3 = 1 then X (3 + 2 * ((m - 4) / 3)) else Z2
    else [X k, Y2, Z2, Z1, Y2].getD (m - (3 * (k / 2) + 1)) P1
  | Y2 =>
    if m < 5 then [P1, Y1, Z1, Z2, Y1].getD m P1
    else if m < k + 5 then X (k + 5 - m)
    else [P2, Z1].getD (m - (k + 5)) P1
  | Z1 =>
    if m < 6 then [Y2, P2, Z2, Y2, Y1, Z2].getD m P1
    else if m < 3 * (k / 2) + 3 then
      if (m - 6) % 3 = 0 then X 1 else if (m - 6) % 3 = 1 then X (2 + 2 * ((m - 6) / 3)) else X (3 + 2 * ((m - 6) / 3))
    else [X 1, X k, P1].getD (m - (3 * (k / 2) + 3)) P1
  | Z2 =>
    if m < 8 then [P1, P2, Z1, Y2, Y1, Z1, X 1, Y1].getD m P1
    else if m < 3 * (k / 2) + 5 then
      if (m - 8) % 3 = 0 then X (2 + 2 * ((m - 8) / 3)) else if (m - 8) % 3 = 1 then X (3 + 2 * ((m - 8) / 3)) else Y1
    else X k
  | P1 =>
    if m = 0 then P2 else if m ≤ k then X m else [P2, Z2, X k, Z1, Y2, Y1].getD (m - (k + 1)) P1
  | P2 =>
    if m = 0 then P1 else if m ≤ k then X m else [P1, Z2, Z1, Y2, X 1, Y1].getD (m - (k + 1)) P1

/-- The cyclic contour, for `m < 2 len`. -/
def en (k : ℕ) (F : Pl) (m : ℕ) : Pl := ent k F (if m < len k F then m else m - len k F)

theorem en_wrap {k : ℕ} {F : Pl} {m : ℕ} (h : m < len k F) : en k F (m + len k F) = en k F m := by
  simp [en, h]

/-! ### Signs -/

/-- 0 for a sheet of the large bundle, 1, ..., 6 for the others -/
def cd : Pl → ℕ
  | X _ => 0 | Y1 => 1 | Y2 => 2 | Z1 => 3 | Z2 => 4 | P1 => 5 | P2 => 6

/-- the number of the sheet, 0 for the others -/
def ix : Pl → ℕ
  | X i => i
  | _ => 0

/-- the sign of the sheet `i` at a point with exactly one sheet `t`; `c` is the code of the two others -/
def sgOne (c t i : ℕ) : ℤ :=
  if c = 14 then (if i < t then 1 else -1)                      -- Y1 Z2
  else if c = 35 ∨ c = 45 then 1                                -- P1 with Z1, Z2
  else if c = 15 ∨ c = 16 ∨ c = 26 then (if i < t then -1 else 1) -- P with Y
  else if c = 12 then 1                                         -- Y1 Y2
  else if c = 34 then -1                                        -- Z1 Z2
  else if i < t then 1 else -1                                  -- P1 P2

/-- the sign of the sheet `i` at a point with the sheets `s < t` and the plane `c` -/
def sgTwo (c s t i : ℕ) : ℤ := if c = 3 ∧ s = 1 then (if i < t then 1 else -1) else 1

/-- the sign of the plane with code `d` at a point with one sheet and the planes with code `c` -/
def sgOneU (c d : ℕ) : ℤ :=
  if c = 14 then (if d = 5 ∨ d = 6 then 1 else if d = 2 then 1 else 1)
  else if c = 35 ∨ c = 45 then (if d = 1 ∨ d = 2 then 1 else if d = 6 then 1 else if d = 3 then 1 else -1)
  else if c = 15 ∨ c = 16 ∨ c = 26 then (if d = 3 ∨ d = 4 then 1 else if d = 1 ∨ d = 5 then 1 else -1)
  else if c = 12 then 1
  else if c = 34 then (if d = 1 ∨ d = 2 then -1 else 1)
  else 1

/-- the sign of the plane with code `d` at a point with two sheets and the plane `c` -/
def sgTwoU (c s d : ℕ) : ℤ :=
  if c = 3 ∧ s = 1 then (if d = 1 ∨ d = 2 then 1 else -1)
  else if c = 1 ∨ c = 2 then (if d = 2 then -1 else 1)
  else if c = 3 ∨ c = 4 then (if d = 1 ∨ d = 2 ∨ d = 4 then -1 else 1)
  else if d = 6 then -1 else 1

/-- the sign of the plane with code `d` (0: any sheet) at a point without sheets, codes `c` -/
def sgZero (c d : ℕ) : ℤ :=
  if c = 235 ∨ c = 236 then (if d = 6 then -1 else 1)
  else if c = 123 ∨ c = 124 then (if d = 4 then -1 else 1)
  else if c = 125 then (if d = 3 ∨ d = 4 ∨ d = 6 then -1 else 1)
  else if c = 134 ∨ c = 234 then (if d = 2 then -1 else 1)
  else if c = 156 then (if d = 0 ∨ d = 2 then -1 else 1)
  else 1                                                         -- 346, 456

/-- The sign of the plane `D` at the common point of `A, B, C`, one of them being a multiset of codes and numbers. -/
def sgCore (n c s t u : ℕ) (D : Pl) : ℤ :=
  match D with
  | X i => if n = 3 then (if i < u then 1 else -1) else if n = 2 then sgTwo c s t i else if n = 1 then sgOne c t i else sgZero c 0
  | _ => if n = 3 then (if cd D ≤ 4 then 1 else -1) else if n = 2 then sgTwoU c s (cd D)
      else if n = 1 then sgOneU c (cd D) else sgZero c (cd D)

def min3 (a b c : ℕ) : ℕ := min a (min b c)
def max3 (a b c : ℕ) : ℕ := max a (max b c)

/-- the codes of the planes that are not sheets, as a number with increasing digits -/
def code (a b c : ℕ) : ℕ := 100 * min3 a b c + 10 * (a + b + c - min3 a b c - max3 a b c) + max3 a b c

/-- how many of the codes are 0 -/
def cnt (a b c : ℕ) : ℕ := (if a = 0 then 1 else 0) + (if b = 0 then 1 else 0) + (if c = 0 then 1 else 0)

/-- The sign table. -/
def sg (A B C D : Pl) : ℤ :=
  if D = A ∨ D = B ∨ D = C then 0
  else
    let n := cnt (cd A) (cd B) (cd C)
    let a := ix A; let b := ix B; let c := ix C
    let hi := max3 a b c
    let mid := a + b + c - min3 a b c - hi
    sgCore n (code (cd A) (cd B) (cd C)) (if n = 3 then min3 a b c else mid) hi hi D

/-- The points for which the table is meant: all corners, and `X t, Y1, P1` and `X t, Y1, P2`. -/
def isPt (k : ℕ) (A B C : Pl) : Bool :=
  let n := cnt (cd A) (cd B) (cd C)
  let c := code (cd A) (cd B) (cd C)
  let a := ix A; let b := ix B; let d := ix C
  let lo := min3 a b d; let hi := max3 a b d; let mid := a + b + d - lo - hi
  decide (hi ≤ k) &&
  if n = 3 then decide (1 ≤ lo ∧ mid = lo + 1 ∧ mid < hi)
  else if n = 2 then decide (1 ≤ mid ∧ hi = mid + 1 ∧ (c ∈ [1, 2, 5, 6] ∨ (mid ≠ 1 ∧ c ∈ [3, 4]))) || decide (c = 3 ∧ mid = 1 ∧ 2 ≤ hi)
  else if n = 1 then decide (1 ≤ hi) && (decide (c ∈ [14, 15, 16]) || decide (hi = k ∧ c ∈ [35, 45, 12, 56]) || decide (hi = 1 ∧ c ∈ [26, 34, 56]))
  else decide (c ∈ [235, 236, 123, 124, 125, 346, 134, 234, 456, 156])

end PairwiseAdjacentFaces.EvenRule
