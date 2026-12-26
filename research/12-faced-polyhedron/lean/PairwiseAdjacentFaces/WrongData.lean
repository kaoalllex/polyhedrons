import PairwiseAdjacentFaces.Checker

/-!
# Objects that are not such polyhedra

Written by `generate.py`; not meant for reading.
-/

namespace PairwiseAdjacentFaces

open Model

/-- A triangular prism with a slanted top: a closed polyhedron, but its top and bottom share no edge. -/
def prism : Model 5 where
  plane i := [
    ⟨0, 0, 1, 0⟩,
    ⟨-1, -2, 2, -2⟩,
    ⟨0, -1, 0, 0⟩,
    ⟨1, 1, 0, -2⟩,
    ⟨-1, 0, 0, 0⟩].get i
  helpers := [
    ⟨0, 0, 1, 0⟩,
    ⟨-1, -2, 2, -2⟩,
    ⟨0, -1, 0, 0⟩,
    ⟨1, 1, 0, -2⟩,
    ⟨-1, 0, 0, 0⟩]
  corners i := [
    [⟨0, 0, 0, 1⟩, ⟨2, 0, 0, 1⟩, ⟨0, 2, 0, 1⟩],
    [⟨0, 0, 1, 1⟩, ⟨2, 0, 2, 1⟩, ⟨0, 2, 3, 1⟩],
    [⟨0, 0, 0, 1⟩, ⟨2, 0, 0, 1⟩, ⟨2, 0, 2, 1⟩, ⟨0, 0, 1, 1⟩],
    [⟨2, 0, 0, 1⟩, ⟨0, 2, 0, 1⟩, ⟨0, 2, 3, 1⟩, ⟨2, 0, 2, 1⟩],
    [⟨0, 2, 0, 1⟩, ⟨0, 0, 0, 1⟩, ⟨0, 0, 1, 1⟩, ⟨0, 2, 3, 1⟩]].get i
  nonempty i := ⟨by revert i; decide +kernel⟩

/-- For faces `i < j` the pieces of their common line, entry `5 i + j`. -/
def prismCert (i j : Fin 5) : Label × List Node :=
  [
    (.common, []),
    (.first [⟨-1, 0, 0, 0⟩], [⟨⟨-2, 0, 0, 1⟩, .first [⟨-1, 0, 0, 0⟩], .first [⟨-1, 0, 0, 0⟩]⟩]),
    (.first [⟨-1, 0, 0, 0⟩], [⟨⟨0, 0, 0, 1⟩, .common, .common⟩,
      ⟨⟨2, 0, 0, 1⟩, .common, .first [⟨0, -1, 0, 0⟩]⟩]),
    (.first [⟨-1, 0, 0, 0⟩], [⟨⟨2, 0, 0, 1⟩, .common, .common⟩,
      ⟨⟨0, 2, 0, 1⟩, .common, .first [⟨-1, 0, 0, 0⟩]⟩]),
    (.first [⟨-1, 0, 0, 0⟩], [⟨⟨0, 2, 0, 1⟩, .common, .common⟩,
      ⟨⟨0, 0, 0, 1⟩, .common, .first [⟨-1, 0, 0, 0⟩]⟩]),
    (.common, []),
    (.common, []),
    (.first [⟨0, -1, -1, 0⟩], [⟨⟨0, 0, 1, 1⟩, .common, .common⟩,
      ⟨⟨2, 0, 2, 1⟩, .common, .first [⟨0, -1, -1, 0⟩]⟩]),
    (.first [⟨0, -1, -1, 0⟩], [⟨⟨2, 0, 2, 1⟩, .common, .common⟩,
      ⟨⟨0, 2, 3, 1⟩, .common, .first [⟨0, -1, -1, 0⟩]⟩]),
    (.first [⟨0, 1, 1, 0⟩], [⟨⟨0, 2, 3, 1⟩, .common, .common⟩,
      ⟨⟨0, 0, 1, 1⟩, .common, .first [⟨0, -1, -1, 0⟩]⟩]),
    (.common, []),
    (.common, []),
    (.common, []),
    (.first [⟨-1, 0, 0, 0⟩], [⟨⟨2, 0, 0, 1⟩, .common, .common⟩,
      ⟨⟨2, 0, 2, 1⟩, .common, .first [⟨-1, 0, 0, 0⟩]⟩]),
    (.first [⟨-1, 0, 0, 0⟩], [⟨⟨0, 0, 1, 1⟩, .common, .common⟩,
      ⟨⟨0, 0, 0, 1⟩, .common, .first [⟨-1, 0, 0, 0⟩]⟩]),
    (.common, []),
    (.common, []),
    (.common, []),
    (.common, []),
    (.first [⟨0, 0, -1, 0⟩], [⟨⟨0, 2, 0, 1⟩, .common, .common⟩,
      ⟨⟨0, 2, 3, 1⟩, .common, .first [⟨0, 0, 1, 0⟩]⟩]),
    (.common, []),
    (.common, []),
    (.common, []),
    (.common, []),
    (.common, [])].getD (5 * i.val + j.val) (.common, [])

/-- Six upright walls over the six lines that join four points of the ground. Three walls meet at every upright
edge; the other edges are free. -/
def walls : Model 6 where
  plane i := [
    ⟨0, -1, 0, 0⟩,
    ⟨1, 0, 0, 0⟩,
    ⟨1, -1, 0, 0⟩,
    ⟨1, 1, 0, -4⟩,
    ⟨1, 3, 0, -4⟩,
    ⟨-3, -1, 0, 4⟩].get i
  helpers := [
    ⟨0, -1, 0, 0⟩,
    ⟨1, 0, 0, 0⟩,
    ⟨1, -1, 0, 0⟩,
    ⟨1, 1, 0, -4⟩,
    ⟨1, 3, 0, -4⟩,
    ⟨-3, -1, 0, 4⟩,
    ⟨0, 0, 1, 0⟩,
    ⟨0, 0, 1, -1⟩]
  corners i := [
    [⟨0, 0, 0, 1⟩, ⟨4, 0, 0, 1⟩, ⟨4, 0, 1, 1⟩, ⟨0, 0, 1, 1⟩],
    [⟨0, 0, 0, 1⟩, ⟨0, 4, 0, 1⟩, ⟨0, 4, 1, 1⟩, ⟨0, 0, 1, 1⟩],
    [⟨0, 0, 0, 1⟩, ⟨1, 1, 0, 1⟩, ⟨1, 1, 1, 1⟩, ⟨0, 0, 1, 1⟩],
    [⟨4, 0, 0, 1⟩, ⟨0, 4, 0, 1⟩, ⟨0, 4, 1, 1⟩, ⟨4, 0, 1, 1⟩],
    [⟨4, 0, 0, 1⟩, ⟨1, 1, 0, 1⟩, ⟨1, 1, 1, 1⟩, ⟨4, 0, 1, 1⟩],
    [⟨0, 4, 0, 1⟩, ⟨1, 1, 0, 1⟩, ⟨1, 1, 1, 1⟩, ⟨0, 4, 1, 1⟩]].get i
  nonempty i := ⟨by revert i; decide +kernel⟩

/-- For faces `i < j` the pieces of their common line, entry `6 i + j`. -/
def wallsCert (i j : Fin 6) : Label × List Node :=
  [
    (.common, []),
    (.first [⟨0, 0, -1, 0⟩], [⟨⟨0, 0, 0, 1⟩, .common, .common⟩,
      ⟨⟨0, 0, 1, 1⟩, .common, .first [⟨0, 0, 1, 0⟩]⟩]),
    (.first [⟨0, 0, -1, 0⟩], [⟨⟨0, 0, 0, 1⟩, .common, .common⟩,
      ⟨⟨0, 0, 1, 1⟩, .common, .first [⟨0, 0, 1, 0⟩]⟩]),
    (.first [⟨0, 0, -1, 0⟩], [⟨⟨4, 0, 0, 1⟩, .common, .common⟩,
      ⟨⟨4, 0, 1, 1⟩, .common, .first [⟨0, 0, 1, 0⟩]⟩]),
    (.first [⟨0, 0, -1, 0⟩], [⟨⟨4, 0, 0, 1⟩, .common, .common⟩,
      ⟨⟨4, 0, 1, 1⟩, .common, .first [⟨0, 0, 1, 0⟩]⟩]),
    (.first [⟨0, 0, 1, 0⟩], [⟨⟨4, 0, 3, 3⟩, .second [⟨0, 0, -1, 0⟩], .second [⟨0, 0, -1, 0⟩]⟩,
      ⟨⟨4, 0, 0, 3⟩, .second [⟨0, 0, -1, 0⟩], .first [⟨0, 0, -1, 0⟩]⟩]),
    (.common, []),
    (.common, []),
    (.first [⟨0, 0, 1, 0⟩], [⟨⟨0, 0, 1, 1⟩, .common, .common⟩,
      ⟨⟨0, 0, 0, 1⟩, .common, .first [⟨0, 0, -1, 0⟩]⟩]),
    (.first [⟨0, 0, -1, 0⟩], [⟨⟨0, 4, 0, 1⟩, .common, .common⟩,
      ⟨⟨0, 4, 1, 1⟩, .common, .first [⟨0, 0, 1, 0⟩]⟩]),
    (.first [⟨0, 0, -1, 0⟩], [⟨⟨0, 4, 0, 3⟩, .second [⟨0, 0, -1, 0⟩], .second [⟨0, 0, -1, 0⟩]⟩,
      ⟨⟨0, 4, 3, 3⟩, .second [⟨0, 0, -1, 0⟩], .first [⟨0, 0, 1, 0⟩]⟩]),
    (.first [⟨0, 0, 1, 0⟩], [⟨⟨0, 4, 1, 1⟩, .common, .common⟩,
      ⟨⟨0, 4, 0, 1⟩, .common, .first [⟨0, 0, -1, 0⟩]⟩]),
    (.common, []),
    (.common, []),
    (.common, []),
    (.first [⟨0, 0, -1, 0⟩], [⟨⟨2, 2, 0, 1⟩, .first [⟨0, 0, -1, 0⟩], .first [⟨0, 0, -1, 0⟩]⟩,
      ⟨⟨2, 2, 1, 1⟩, .first [⟨0, 0, -1, 0⟩], .first [⟨0, 0, -1, 0⟩]⟩]),
    (.first [⟨0, 0, -1, 0⟩], [⟨⟨1, 1, 0, 1⟩, .common, .common⟩,
      ⟨⟨1, 1, 1, 1⟩, .common, .first [⟨0, 0, 1, 0⟩]⟩]),
    (.first [⟨0, 0, 1, 0⟩], [⟨⟨1, 1, 1, 1⟩, .common, .common⟩,
      ⟨⟨1, 1, 0, 1⟩, .common, .first [⟨0, 0, -1, 0⟩]⟩]),
    (.common, []),
    (.common, []),
    (.common, []),
    (.common, []),
    (.first [⟨0, 0, -1, 0⟩], [⟨⟨4, 0, 0, 1⟩, .common, .common⟩,
      ⟨⟨4, 0, 1, 1⟩, .common, .first [⟨0, 0, 1, 0⟩]⟩]),
    (.first [⟨0, 0, -1, 0⟩], [⟨⟨0, 4, 0, 1⟩, .common, .common⟩,
      ⟨⟨0, 4, 1, 1⟩, .common, .first [⟨0, 0, 1, 0⟩]⟩]),
    (.common, []),
    (.common, []),
    (.common, []),
    (.common, []),
    (.common, []),
    (.first [⟨0, 0, -1, 0⟩], [⟨⟨1, 1, 0, 1⟩, .common, .common⟩,
      ⟨⟨1, 1, 1, 1⟩, .common, .first [⟨0, 0, 1, 0⟩]⟩]),
    (.common, []),
    (.common, []),
    (.common, []),
    (.common, []),
    (.common, []),
    (.common, [])].getD (6 * i.val + j.val) (.common, [])

/-- Two tetrahedra that pass through each other. -/
def crossing : Model 8 where
  plane i := [
    ⟨0, 0, 1, 0⟩,
    ⟨0, -1, 0, 0⟩,
    ⟨1, 0, 0, 0⟩,
    ⟨1, 1, 1, -1⟩,
    ⟨-3, 11, 0, -2⟩,
    ⟨-11, 3, 0, 2⟩,
    ⟨-27, -13, 28, 38⟩,
    ⟨3, 5, 4, -22⟩].get i
  helpers := [
    ⟨0, 0, 1, 0⟩,
    ⟨0, -1, 0, 0⟩,
    ⟨1, 0, 0, 0⟩,
    ⟨1, 1, 1, -1⟩,
    ⟨-3, 11, 0, -2⟩,
    ⟨-11, 3, 0, 2⟩,
    ⟨-27, -13, 28, 38⟩,
    ⟨3, 5, 4, -22⟩]
  corners i := [
    [⟨0, 0, 0, 1⟩, ⟨1, 0, 0, 1⟩, ⟨0, 1, 0, 1⟩],
    [⟨0, 0, 0, 1⟩, ⟨1, 0, 0, 1⟩, ⟨0, 0, 1, 1⟩],
    [⟨0, 0, 0, 1⟩, ⟨0, 1, 0, 1⟩, ⟨0, 0, 1, 1⟩],
    [⟨1, 0, 0, 1⟩, ⟨0, 1, 0, 1⟩, ⟨0, 0, 1, 1⟩],
    [⟨1, 1, -4, 4⟩, ⟨1, 1, 20, 4⟩, ⟨3, 1, 2, 1⟩],
    [⟨1, 1, -4, 4⟩, ⟨1, 1, 20, 4⟩, ⟨1, 3, 1, 1⟩],
    [⟨1, 1, -4, 4⟩, ⟨3, 1, 2, 1⟩, ⟨1, 3, 1, 1⟩],
    [⟨1, 1, 20, 4⟩, ⟨3, 1, 2, 1⟩, ⟨1, 3, 1, 1⟩]].get i
  nonempty i := ⟨by revert i; decide +kernel⟩

/-- A pyramid over a square: four faces meet at the top. -/
def pyramid : Model 5 where
  plane i := [
    ⟨0, 0, 1, 0⟩,
    ⟨0, -1, 0, 0⟩,
    ⟨1, 0, 1, -1⟩,
    ⟨0, 1, 1, -1⟩,
    ⟨-1, 0, 0, 0⟩].get i
  helpers := [
    ⟨0, 0, 1, 0⟩,
    ⟨0, -1, 0, 0⟩,
    ⟨1, 0, 1, -1⟩,
    ⟨0, 1, 1, -1⟩,
    ⟨-1, 0, 0, 0⟩]
  corners i := [
    [⟨0, 0, 0, 1⟩, ⟨1, 0, 0, 1⟩, ⟨1, 1, 0, 1⟩, ⟨0, 1, 0, 1⟩],
    [⟨0, 0, 0, 1⟩, ⟨1, 0, 0, 1⟩, ⟨0, 0, 1, 1⟩],
    [⟨1, 0, 0, 1⟩, ⟨1, 1, 0, 1⟩, ⟨0, 0, 1, 1⟩],
    [⟨1, 1, 0, 1⟩, ⟨0, 1, 0, 1⟩, ⟨0, 0, 1, 1⟩],
    [⟨0, 1, 0, 1⟩, ⟨0, 0, 0, 1⟩, ⟨0, 0, 1, 1⟩]].get i
  nonempty i := ⟨by revert i; decide +kernel⟩

/-- One face whose contour crosses itself. -/
def bowTie : Model 1 where
  plane i := [
    ⟨0, 0, -1, 0⟩].get i
  helpers := [
    ⟨0, 0, -1, 0⟩]
  corners i := [
    [⟨0, 0, 0, 1⟩, ⟨1, 1, 0, 1⟩, ⟨1, 0, 0, 1⟩, ⟨0, 1, 0, 1⟩]].get i
  nonempty i := ⟨by revert i; decide +kernel⟩

/-- One face with a straight corner. -/
def straight : Model 1 where
  plane i := [
    ⟨0, 0, 1, 0⟩].get i
  helpers := [
    ⟨0, 0, 1, 0⟩]
  corners i := [
    [⟨0, 0, 0, 1⟩, ⟨1, 0, 0, 1⟩, ⟨2, 0, 0, 1⟩, ⟨0, 1, 0, 1⟩]].get i
  nonempty i := ⟨by revert i; decide +kernel⟩

end PairwiseAdjacentFaces
