import PairwiseAdjacentFaces.EvenRuleTable

/-!
# The even rule: the finite conditions

Statements about the tables `en` and `sg` only. `EvenRuleSound.lean` proves that they suffice, for any `k`.
-/

namespace PairwiseAdjacentFaces.EvenRule

open Pl

/-- the sign of `D` at corner `m` of the face `F` -/
def cs (k : ℕ) (F : Pl) (m : ℕ) (D : Pl) : ℤ := sg F (en k F m) (en k F (m + 1)) D

/-- a plane with the signs `a, b` at the ends of one edge and `c, d` at the ends of another one separates them -/
def Sep (a b c d : ℤ) : Prop :=
  (0 ≤ a ∧ 0 ≤ b ∧ c < 0 ∧ d < 0) ∨ (a ≤ 0 ∧ b ≤ 0 ∧ 0 < c ∧ 0 < d) ∨
  (0 < a ∧ 0 < b ∧ c ≤ 0 ∧ d ≤ 0) ∨ (a < 0 ∧ b < 0 ∧ 0 ≤ c ∧ 0 ≤ d)

instance (a b c d : ℤ) : Decidable (Sep a b c d) := by unfold Sep; infer_instance

/-- the same two planes -/
def Same (A B A' B' : Pl) : Prop := (A = A' ∧ B = B') ∨ (A = B' ∧ B = A')

instance (A B A' B' : Pl) : Decidable (Same A B A' B') := by unfold Same; infer_instance

/-- the known sign of `D` at a point of the line `F, B` beyond its point `c`, seen from its point `w`; 0 if not known -/
def bey (F B c w D : Pl) : ℤ :=
  if sg F B c D * sg F B w D ≤ 0 then (if sg F B c D ≠ 0 then sg F B c D else -sg F B w D) else 0

/-- the known sign of `D` between the points `b` and `c` of the line `F, B` -/
def bet (F B b c D : Pl) : ℤ :=
  if 0 ≤ sg F B b D * sg F B c D then (if sg F B b D ≠ 0 then sg F B b D else sg F B c D) else 0

/-- The point `q1, q2` of the face `A` proves that points with the signs `f` are outside of `A`. -/
def Cert (k : ℕ) (A : Pl) (f : Pl → ℤ) (q1 q2 : Pl) : Prop :=
  InPl k q1 ∧ InPl k q2 ∧ isPt k A q1 q2 = true ∧ ∀ m < len k A, ∃ D ∈ pl k,
    f D ≠ 0 ∧ f D * sg A q1 q2 D ≤ 0 ∧ f D * cs k A m D ≤ 0 ∧ f D * cs k A (m + 1) D ≤ 0

/-- some certificate for one of the two faces -/
def Out (k : ℕ) (F B : Pl) (f : Pl → ℤ) : Prop := ∃ A q1 q2, (A = F ∨ A = B) ∧ Cert k A f q1 q2

/-- `a` and `b` are the ends of a common edge -/
def Edge (k : ℕ) (F B a b : Pl) : Prop :=
  ∃ m < len k F, en k F (m + 1) = B ∧ ((en k F m = a ∧ en k F (m + 2) = b) ∨ (en k F m = b ∧ en k F (m + 2) = a))

/-- beyond the end `b` of the edge `a b` the line is outside of one of the faces -/
def Beyond (k : ℕ) (F B a b : Pl) : Prop :=
  ∃ w, InPl k w ∧ isPt k F B w = true ∧ 0 < sg F B w b * sg F B a b ∧ Out k F B (bey F B b w)

/-- The common line from the edge `a b` on, in the direction from `a` to `b`. -/
inductive Walk (k : ℕ) (F B : Pl) : Pl → Pl → Prop
  | stop {a b : Pl} : Beyond k F B a b → Walk k F B a b
  | step {a b : Pl} (c d : Pl) : Edge k F B c d → sg F B a b * sg F B c b < 0 → sg F B b c * sg F B d c < 0 →
      Out k F B (bet F B b c) → Walk k F B c d → Walk k F B a b

/-- the face `F` lies on the positive side of the plane `B` -/
def Side (k : ℕ) (F B : Pl) : Prop := (∀ m < len k F, 0 ≤ cs k F m B) ∧ ∃ m < len k F, 0 < cs k F m B

/-- All conditions. -/
structure Comb (k : ℕ) : Prop where
  two : ∀ F, InPl k F → 3 ≤ len k F
  pl : ∀ F, InPl k F → ∀ m < len k F, InPl k (en k F m)
  pt : ∀ F, InPl k F → ∀ m < len k F, isPt k F (en k F m) (en k F (m + 1)) = true
  ne : ∀ F, InPl k F → ∀ m < len k F, en k F m ≠ F ∧ en k F m ≠ en k F (m + 1) ∧ en k F m ≠ en k F (m + 2)
  edge : ∀ F, InPl k F → ∀ m < len k F, Edge k (en k F (m + 1)) F (en k F m) (en k F (m + 2))
  adj : ∀ F, InPl k F → ∀ B, InPl k B → F ≠ B → ∃ m < len k F, en k F (m + 1) = B
  inj : ∀ F, InPl k F → ∀ m < len k F, ∀ l < len k F,
    Same (en k F m) (en k F (m + 1)) (en k F l) (en k F (l + 1)) → m = l
  sep : ∀ F, InPl k F → ∀ m < len k F, ∀ l < len k F,
    ¬ Same (en k F m) (en k F (m + 1)) (en k F l) (en k F (l + 1)) →
    ¬ Same (en k F m) (en k F (m + 1)) (en k F (l + 1)) (en k F (l + 2)) →
    ¬ Same (en k F (m + 1)) (en k F (m + 2)) (en k F l) (en k F (l + 1)) →
    ¬ Same (en k F (m + 1)) (en k F (m + 2)) (en k F (l + 1)) (en k F (l + 2)) →
    ∃ D ∈ EvenRule.pl k, Sep (cs k F m D) (cs k F (m + 1) D) (cs k F l D) (cs k F (l + 1) D)
  emb : ∀ F, InPl k F → ∀ B, InPl k B → F ≠ B → Side k F B ∨ Side k B F ∨
    (∃ a b, Edge k F B a b ∧ Beyond k F B b a ∧ Walk k F B a b) ∨
    ∃ a b, Edge k B F a b ∧ Beyond k B F b a ∧ Walk k B F a b

end PairwiseAdjacentFaces.EvenRule
