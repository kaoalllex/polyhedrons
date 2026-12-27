import PairwiseAdjacentFaces.EvenRuleBase

/-!
# The even rule: the finite conditions for k = 2, 4, ..., 18, computed by the kernel
-/

namespace PairwiseAdjacentFaces.EvenRule

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem chk_2 : Chk 2 where
  basic := by decide +kernel
  edge := by decide +kernel
  adj := by decide +kernel
  inj := by decide +kernel
  sep := by decide +kernel
  side := by decide +kernel
  fI := by decide +kernel
  f0 := by decide +kernel
  fC := by decide +kernel

theorem chk_4 : Chk 4 where
  basic := by decide +kernel
  edge := by decide +kernel
  adj := by decide +kernel
  inj := by decide +kernel
  sep := by decide +kernel
  side := by decide +kernel
  fI := by decide +kernel
  f0 := by decide +kernel
  fC := by decide +kernel

theorem chk_6 : Chk 6 where
  basic := by decide +kernel
  edge := by decide +kernel
  adj := by decide +kernel
  inj := by decide +kernel
  sep := by decide +kernel
  side := by decide +kernel
  fI := by decide +kernel
  f0 := by decide +kernel
  fC := by decide +kernel

theorem chk_8 : Chk 8 where
  basic := by decide +kernel
  edge := by decide +kernel
  adj := by decide +kernel
  inj := by decide +kernel
  sep := by decide +kernel
  side := by decide +kernel
  fI := by decide +kernel
  f0 := by decide +kernel
  fC := by decide +kernel

theorem chk_10 : Chk 10 where
  basic := by decide +kernel
  edge := by decide +kernel
  adj := by decide +kernel
  inj := by decide +kernel
  sep := by decide +kernel
  side := by decide +kernel
  fI := by decide +kernel
  f0 := by decide +kernel
  fC := by decide +kernel

theorem chk_12 : Chk 12 where
  basic := by decide +kernel
  edge := by decide +kernel
  adj := by decide +kernel
  inj := by decide +kernel
  sep := by decide +kernel
  side := by decide +kernel
  fI := by decide +kernel
  f0 := by decide +kernel
  fC := by decide +kernel

theorem chk_14 : Chk 14 where
  basic := by decide +kernel
  edge := by decide +kernel
  adj := by decide +kernel
  inj := by decide +kernel
  sep := by decide +kernel
  side := by decide +kernel
  fI := by decide +kernel
  f0 := by decide +kernel
  fC := by decide +kernel

theorem chk_16 : Chk 16 where
  basic := by decide +kernel
  edge := by decide +kernel
  adj := by decide +kernel
  inj := by decide +kernel
  sep := by decide +kernel
  side := by decide +kernel
  fI := by decide +kernel
  f0 := by decide +kernel
  fC := by decide +kernel

theorem chk_18 : Chk 18 where
  basic := by decide +kernel
  edge := by decide +kernel
  adj := by decide +kernel
  inj := by decide +kernel
  sep := by decide +kernel
  side := by decide +kernel
  fI := by decide +kernel
  f0 := by decide +kernel
  fC := by decide +kernel

end PairwiseAdjacentFaces.EvenRule
