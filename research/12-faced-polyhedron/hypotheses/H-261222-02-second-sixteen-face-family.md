---
id: H-261222-02
title: There are 16-face solids outside the known family
date: 2026-12-22
status: supported
origin: [W:lab_s1_16_genus21]
---

CONJECTURE (S1, genus free). The only random hit at 16 faces leads by flips to 112 solids with 112 face maps, and nine
hotter walks added none ([log](../reviews/2026-12-22-joint-annealing/logs/families_shape_merge.log), NUMERICAL). The rival:
every 16-face solid with three half-turns near two lines belongs to this family.

A second family would give thicker solids, new start states for 15 faces and a second example for the rule
(week item 4). A verified solid whose face map is not among the 112 and whose own walk does not reach them proves it.

2026-12-22 (E-261222-04): planes made by the fan rule give 16-face solids in seconds. The three compared maps are numbers 42, 67 and 102 (from 0)
of the known 112, so the rule leads into the known family. No second family yet.

2026-12-23 (E-261222-02, night 1): five more random hits in 56 core-hours, one with a new face map, all in the known family. The number 112 above counts classes of solids by the
common edges of each pair, not face maps; the family has at least 128 face maps. Still no second family.

2026-12-28 ([E-261227-04](../experiments/E-261227-04-fifteen-from-eleven/CONCLUSION.md)): 13 verified solids with 13 face maps that are not in the list of the family (EXACT); they have only a half-turn as far as their code on the axis shows, and another code than the family on any of its three axes. Whether walks from them reach the family was not tried yet.

2026-12-28, later (amendment 13 there): the test above is met. Walks with one half-turn from these solids reach 253 face maps (EXACT, one solid each), in 8 families of maps joined by single steps (123, 48, 37, 35, 7 maps, and 3 single maps), and none of the 128 of the known family. The same walk makes no step at all from the 112 known solids (about a million changes tried), so it could hardly enter that family: evidence for a second kind (NUMERICAL), no proof that no path exists.

2026-12-28, [strategy review](../reviews/strategy-review-2026-12-28.md): the codes of the second kind are three independent switches; the three codes still missing were foretold and found, 31 more face maps, 284 in all (EXACT). Halves of the codes of the two kinds do not fit together (8 of 8 tries, NUMERICAL).
