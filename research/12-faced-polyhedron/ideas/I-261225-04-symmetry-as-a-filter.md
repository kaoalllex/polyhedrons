---
id: I-261225-04
title: Symmetry as a filter for odd n - only one half-turn or an axis of odd order is left, and the half-turn fixes a parity
date: 2026-12-25
status: tried
origin: [FD15]
---

**One line**: take the group of a symmetric search from the short list that is proved, and for a half-turn demand the parity of the swapped pairs.

**Rule 1** ([rotations](../../../proofs/rotations.md), STATUS FD15, PROVED-1): 11 and 17 faces allow only one half-turn; 13 and 19 one half-turn or an axis of order 3; 15 one half-turn or an axis of order 3 or 5, with or without half-turns across it.

**Rule 2** ([parity](../../../proofs/parity.md), Lemma 2, PROVED-1): with a half-turn and n = 13 or 17 some swapped pair of faces shares an even number of edges, so at least two. With n = 7, 11, 15 and 19 every swapped pair may share a single edge.

**Why it helps**: both rules are free. Rule 1 ended the scan with a fourfold axis for 13 faces. Rule 2 is one more reason to take 15 before 13, and a condition that a search for 13 with a half-turn can demand from the start.

**Cheapest test**: no run. Compare the list of groups of every planned search with rule 1. For rule 2 count how many balanced types of 13 planes allow two edges on a swapped pair.
**What would kill it**: an error in one of the two proofs. No human has read them.

2026-12-28: tried: done by the theorem on rotations and the lists of E-261227-01 and -03 ([strategy review](../reviews/strategy-review-2026-12-28.md)).
