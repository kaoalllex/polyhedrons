---
id: H-261222-03
title: A closed polyhedron with 10 pairwise adjacent faces exists
date: 2026-12-22
status: proved
origin: [owner, W:lab_s1_11_genus8]
---

CONJECTURE (S1, genus free). Solids are known with 4, 7, 8, 11, 12, 16 and 24 faces. The rival: 10 is impossible, as the pattern of the known
counts (0 or 3 after division by 4) suggests.

Known restriction, PROVED-1: some pair of faces shares an even number of edges, and with a half-turn it is a pair that the turn swaps
([parity](../reviews/2026-12-22-joint-annealing/notes_parity.md)). It excludes nothing by itself.

Evidence so far, NUMERICAL: 6.0e10 steps with a half-turn, 79,000 near-misses, no solid
([review](../reviews/strategy-review-2026-12-22.md)). A verified solid proves it. Misses of a random search never refute it.

2026-12-23: proved, EXACT: [witness](../witnesses/s1_10_genus6.json), 10 faces, genus 6, from the rule of E-261222-04 with the sizes (4, 2, 2, 2) (STATUS 3by). It has no symmetry. The pattern "0 or 3 after
division by 4" is gone. With a half-turn ten faces stay open: such a solid with one even swapped pair has odd genus (parity notes, Lemma 5), and the rule has a half-turn only when n is a multiple of 4.
