# Two fresh sessions on "what do 7 and 11 have in common, and what should 15 look like?", 2026-12-26

At the owner's word. Two AI sessions of different makers (Claude Opus 5.6 and Codex gpt-6-astra, both high) worked in empty folders outside the repository, with solids, a checker and a complete search, and without our ideas ([first prompt](prompt-1.md)). In a second round they got all 12 known types with 11 faces ([second prompt](prompt-2.md)). Reports, unchanged: Claude [1](claude-1.md), [2](claude-2.md); Codex [1](codex-1.md), [2](codex-2.md). **No solid with 15 faces.**

## The find: a hub (Claude, second round)

* In all 20 solids with 11 faces given to it, one plane of every pair and the fixed plane pass almost through one point, the *hub*; one pair is almost doubled there. This is a limit with two scales: gap and small tetrahedron at the hub can shrink together.
* From it comes a **recipe with five planes and a few free numbers that builds solids with 11 faces from the planes of solids with 7**: add a plane B near the height of D, double the plane E.
* **Checked here** (`hub.py`, written again from the formulas, our solver): 158 of 3,600 random plane sets carry a solid with 11 faces, every search complete, all 158 pass both exact checks (EXACT for the solids, the rate is NUMERICAL). They lie on the known types 1, 2 and 3. That is about 40 solids in a core-minute; the gluing search finds one in two.
* The ranges of the free numbers were read from known solids, so the recipe is no blind control.
* Its own step from 11 to 15 found nothing in 11,361 plane sets, where the same loose step from 7 to 11 finds 0.3 %. Not repeated here.

## The rest

| Claim | Source | What we make of it |
|---|---|---|
| Half-turn with one fixed face | both | known |
| If every swapped pair has an odd number of common edges, a half-turn needs n = 3 (mod 4) | Claude 1 | agrees with Lemma 2 of [parity](../../../../proofs/parity.md); speaks for 15 and against 13 |
| No solid with 15 faces and the symmetry D3, 405,950 types | Claude 1 | agrees with our scan of 3.7 million types ([blocks](../2026-12-25-blocks/README.md#rotation-groups)) |
| Solid cells only on the levels (n + 1)/2 and the next two (level: planes with the cell on their inner side) | Claude 1 | exact on our 30 solids with 11 faces: 18 agree, 12 have two more cells one level lower. Even solids with 10 to 16 faces: exactly n/2, n/2 + 1, n/2 + 2 |
| 11 = 7 + 7 - 3, so 15 = 7 + 4 + 4 | Codex 2 | weak: each of the 12 types has exactly one such pair (the same shape 12 times), chance alone would give 1 to 6, and the inner sides do not all agree |

`hub.py` holds the repeat of the recipe and the exact comparison of types.
