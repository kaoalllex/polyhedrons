import PairwiseAdjacentFaces.EvenRuleConditions

/-!
# The even rule: the finite conditions in a form that can be computed

`Chk k` is decidable. The facts about the common lines are lists of `Atom`s, one scheme for all sheets.
-/

namespace PairwiseAdjacentFaces.EvenRule

open Pl

/-- One fact about the tables. -/
inductive Atom
  /-- `a, B, b` are neighbours in the contour of `F` -/
  | tri (F a B b : Pl)
  /-- a point of the table -/
  | pt (A B C : Pl)
  /-- the product of two signs has the sign `s` -/
  | sgp (s : ℤ) (F B u v u' v' : Pl)
  /-- a certificate for the face `A`: beyond `b` from `c` (`true`) or between `b` and `c` (`false`) -/
  | cert (mode : Bool) (F B b c A q1 q2 : Pl)

/-- the known signs -/
def fs (mode : Bool) (F B b c D : Pl) : ℤ := if mode then bey F B b c D else bet F B b c D

/-- what an atom says -/
def Sat (k : ℕ) : Atom → Prop
  | .tri F a B b => InPl k F ∧ ∃ m < len k F, en k F m = a ∧ en k F (m + 1) = B ∧ en k F (m + 2) = b
  | .pt A B C => InPl k A ∧ InPl k B ∧ InPl k C ∧ isPt k A B C = true
  | .sgp s F B u v u' v' => 0 < s * (sg F B u v * sg F B u' v')
  | .cert mode F B b c A q1 q2 => InPl k A ∧ ∀ m < len k A, ∃ D ∈ pl k, fs mode F B b c D ≠ 0 ∧ fs mode F B b c D * sg A q1 q2 D ≤ 0 ∧
      fs mode F B b c D * cs k A m D ≤ 0 ∧ fs mode F B b c D * cs k A (m + 1) D ≤ 0

instance (k : ℕ) (a : Atom) : Decidable (Sat k a) := by cases a <;> unfold Sat <;> infer_instance

/-- beyond the end `c` of the edge `c1 c`; table point `w`, certificate `A, q1, q2` -/
def bya (F B c1 c w A q1 q2 : Pl) : List Atom :=
  [.pt F B w, .sgp 1 F B w c c1 c, .cert true F B c w A q1 q2, .pt A q1 q2]

/-- over the gap `b c` between the edges `a b` and `c d` -/
def gpa (F B a b c d A q1 q2 : Pl) : List Atom :=
  [.sgp (-1) F B a b c b, .sgp (-1) F B b c d c, .cert false F B b c A q1 q2, .pt A q1 q2]

/-- The sheet `x` between the first and the last one, with `Y1, Z2, P1, P2`; `c, b` are its neighbours, `a` and `d` also, in the order of the contour, `t` the sheet 2. -/
def gI (a d c x b t : Pl) : List Atom :=
  .tri x a Y1 Z2 :: bya x Y1 Z2 a Z2 x (X 1) Z1 ++ bya x Y1 a Z2 a Y1 P1 P2 ++
  .tri x Y1 Z2 a :: bya x Z2 Y1 a Y1 x (X 1) Z1 ++ bya x Z2 a Y1 a Z2 Y1 Y2 ++
  .tri x d P1 a :: bya x P1 b c b x (X 1) Z1 ++ bya x P1 c b Y1 P1 (X 1) Y1 ++
  .tri x a P2 d :: bya x P2 b c b x (X 1) Z1 ++ bya x P2 c b Y1 P2 (X 1) t

/-- The first sheet; `t` is the sheet 2. -/
def g1 (c x t : Pl) : List Atom :=
  .tri (X 1) P2 Y1 Z2 :: bya (X 1) Y1 Z2 P2 Z2 (X 1) Y1 Z2 ++ bya (X 1) Y1 P2 Z2 P2 Y1 P1 P2 ++
  .tri (X 1) t P1 P2 :: bya (X 1) P1 P2 t P2 (X 1) Z1 Z2 ++ bya (X 1) P1 t P2 t P1 (X 1) t ++
  .tri (X 1) P1 P2 t :: bya (X 1) P2 t P1 t P2 (X 1) t ++ .tri (X 1) Y2 P2 Y1 :: gpa (X 1) P2 P1 t Y2 Y1 (X 1) Z1 Z2 ++ bya (X 1) P2 Y2 Y1 Y2 P2 (X 1) t

/-- The last sheet `x`, `c` before it. -/
def g2 (c x t : Pl) : List Atom :=
  .tri x Y1 Z2 P1 :: bya x Z2 P1 Y1 P1 x (X 1) Z1 ++ bya x Z2 Y1 P1 Y1 Z2 Y1 Y2 ++
  .tri x Z2 P1 Z1 :: bya x P1 Z2 Z1 Z2 x (X 1) Z1 ++ .tri x c P1 P2 :: gpa x P1 Z1 Z2 P2 c P1 Y1 Y2 ++ bya x P1 P2 c P2 x (X 1) Z1 ++
  .tri x P1 P2 c :: bya x P2 P1 c P1 x (X 1) Z1 ++ bya x P2 c P1 c P2 (X 1) t

/-- The pairs without sheets. -/
def g3 (c x t : Pl) : List Atom :=
  .tri Y1 Z2 Z1 Y2 :: bya Y1 Z1 Z2 Y2 Z2 Y1 P1 P2 ++ bya Y1 Z1 Y2 Z2 Y2 Z1 Y1 Y2 ++
  .tri Y2 P2 Z1 P1 :: bya Y2 Z1 P2 P1 P2 Y2 Y1 Z1 ++ .tri Y2 Y1 Z1 Z2 :: gpa Y2 Z1 P1 P2 Z2 Y1 Z1 (X 1) t ++ bya Y2 Z1 Z2 Y1 Z2 Y2 Y1 Z1 ++
  .tri Y2 Z1 Z2 Y1 :: bya Y2 Z2 Z1 Y1 Z1 Y2 Y1 Z1 ++ bya Y2 Z2 Y1 Z1 Y1 Z2 P1 P2

/-- The pairs without sheets, continued. -/
def g4 (c x t : Pl) : List Atom :=
  .tri Y2 (X 1) P2 Z1 :: bya Y2 P2 Z1 (X 1) Z1 Y2 Y1 Z1 ++ bya Y2 P2 (X 1) Z1 (X 1) P2 (X 1) t ++
  .tri Z1 x P1 Y2 :: bya Z1 P1 Y2 x Y2 P1 Y1 Y2 ++ bya Z1 P1 x Y2 x Z1 Y1 Y2 ++
  .tri Y1 (X 1) Z2 t :: bya Y1 Z2 t (X 1) t Z2 P1 P2 ++ .tri Y1 Y2 Z2 Z1 :: gpa Y1 Z2 c x Y2 Z1 Y1 P1 x ++ bya Y1 Z2 Y2 Z1 Y2 Z2 P1 P2

/-- All facts without a running sheet. -/
def g0 (c x t : Pl) : List Atom := g1 c x t ++ g2 c x t ++ g3 c x t ++ g4 c x t

/-- `Y1` and `Z2` between the sheets `b` and `c`, `b` with an even number. -/
def gC (a b c d : Pl) : List Atom := .tri Y1 c Z2 d :: gpa Y1 Z2 a b c d Y1 P1 b

/-- the pairs with the face `F` on the positive side of the plane `B` -/
def sideP (k : ℕ) (F B : Pl) : Bool :=
  match F, B with
  | X j, X i => i < j
  | Y2, X _ => true
  | Z2, X i => i = 1
  | X _, Z1 => true
  | X j, Y1 => j = k
  | Y2, Y1 => true
  | P1, Y1 => true
  | P2, Y1 => true
  | Y2, P1 => true
  | Z2, P1 => true
  | P2, P1 => true
  | Z2, Z1 => true
  | P2, Z1 => true
  | Z2, P2 => true
  | _, _ => false

/-- the number of the neighbour of the sheet `i` that lies next to `Y1` and `Z2` -/
def nb (i : ℕ) : ℕ := if i % 2 = 0 then i + 1 else i - 1

/-- the number of the other neighbour -/
def ob (i : ℕ) : ℕ := if i % 2 = 0 then i - 1 else i + 1

def basicC (k : ℕ) : Prop := ∀ F ∈ pl k, ∀ m < len k F, InPl k (en k F m) ∧ isPt k F (en k F m) (en k F (m + 1)) = true ∧
  en k F m ≠ F ∧ en k F m ≠ en k F (m + 1) ∧ en k F m ≠ en k F (m + 2)
def edgeC (k : ℕ) : Prop := ∀ F ∈ pl k, ∀ m < len k F, Edge k (en k F (m + 1)) F (en k F m) (en k F (m + 2))
def adjC (k : ℕ) : Prop := ∀ F ∈ pl k, ∀ B ∈ pl k, F ≠ B → ∃ n < len k F, en k F n = B
def injC (k : ℕ) : Prop := ∀ F ∈ pl k, ∀ m < len k F, ∀ l < m, ¬ Same (en k F m) (en k F (m + 1)) (en k F l) (en k F (l + 1))
def sepC (k : ℕ) : Prop := ∀ F ∈ pl k, ∀ m < len k F, ∀ l < m,
  Same (en k F m) (en k F (m + 1)) (en k F (l + 1)) (en k F (l + 2)) ∨ Same (en k F (m + 1)) (en k F (m + 2)) (en k F l) (en k F (l + 1)) ∨
    ∃ D ∈ pl k, Sep (cs k F m D) (cs k F (m + 1) D) (cs k F l D) (cs k F (l + 1) D)
def sideC (k : ℕ) : Prop := ∀ F ∈ pl k, ∀ B ∈ pl k, sideP k F B = true → ∀ m < len k F, 0 ≤ cs k F m B
def factI (k : ℕ) : Prop := ∀ i < k, 2 ≤ i → ∀ a ∈ gI (X (nb i)) (X (ob i)) (X (i - 1)) (X i) (X (i + 1)) (X 2), Sat k a
def fact0 (k : ℕ) : Prop := ∀ a ∈ g0 (X (k - 1)) (X k) (X 2), Sat k a
def factC (k : ℕ) : Prop := ∀ c < k, 2 ≤ c → c % 2 = 0 → ∀ a ∈ gC (X (c - 1)) (X c) (X (c + 1)) (X (c + 2)), Sat k a

instance (k : ℕ) (F B a b : Pl) : Decidable (Edge k F B a b) := by unfold Edge; infer_instance
instance (k : ℕ) : Decidable (basicC k) := by unfold basicC; infer_instance
instance (k : ℕ) : Decidable (edgeC k) := by unfold edgeC; infer_instance
instance (k : ℕ) : Decidable (adjC k) := by unfold adjC; infer_instance
instance (k : ℕ) : Decidable (injC k) := by unfold injC; infer_instance
instance (k : ℕ) : Decidable (sepC k) := by unfold sepC; infer_instance
instance (k : ℕ) : Decidable (sideC k) := by unfold sideC; infer_instance
instance (k : ℕ) : Decidable (factI k) := by unfold factI; infer_instance
instance (k : ℕ) : Decidable (fact0 k) := by unfold fact0; infer_instance
instance (k : ℕ) : Decidable (factC k) := by unfold factC; infer_instance

/-- All conditions that can be computed. -/
structure Chk (k : ℕ) : Prop where
  basic : basicC k
  edge : edgeC k
  adj : adjC k
  inj : injC k
  sep : sepC k
  side : sideC k
  fI : factI k
  f0 : fact0 k
  fC : factC k

end PairwiseAdjacentFaces.EvenRule
