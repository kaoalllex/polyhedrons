---
id: I-261223-15
title: A search made for one arrangement of planes - a thousand times faster than the formula
date: 2026-12-23
status: tried
origin: [I-261223-12, I-261223-14]
---

**One line**: for given planes a small program that knows what a face is finds all solids in milliseconds; a general solver needs a thousand times longer.

For one arrangement of nine planes the formula needs about a million conflicts and 40 s. It sees single cells and learns about connected faces only step by step. The new search keeps for every plane the regions that can still belong to its face, throws away what is not connected or does not reach all other planes, and pushes the plane at infinity along. 142 ms for nine planes.

**The Euler sum (from the independent review by Codex, which found the same kind of search by itself).** Every cell gets a weight, and the weights of the solid cells add up to 1 - genus. Nine faces need at least three holes, so the sum must be at most -2, and few cells have negative weights. Deciding these first gives 21 ms.

| planes | arrangements | formula | this search |
|---|---|---|---|
| 7 | 11 | 0.2 s | 0.4 ms |
| 8 | 2,628 | 2.6 s | 3.3 ms |
| 9 | 9,276,595 | 40 s | 21 ms |
| 10 | (known solid) | - | 0.23 s |
| 11 | (known solid) | - | 4 s |

**Surprise**: on the planes of the known solid with ten faces there are 16 solutions, all with one disc in every plane, 40 vertices and genus 6; with eleven faces also 16. All 16 face maps on the ten planes are different (34 pairs of faces with one common edge in each, 8 + 2 + 1 or 7 + 4 pairs with more); two such sets of planes give the 32 maps known before.

**Why it could matter**: nine faces become a finite question of one night, [E-261223-10](../experiments/E-261223-10-all-arrangements-of-nine-planes/README.md). For more faces the search answers for given planes at once, so planes can be varied without looking at cells at all.
**What would kill it**: a price per arrangement that grows more than tenfold per plane (12 planes: about a minute).
Related: [I-261223-12](I-261223-12-all-arrangements.md), [I-261223-13](I-261223-13-seed-of-eight-planes.md).

**Outcome, 2026-12-24** ([E-261223-10](../experiments/E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md)): 22.3 ms for one arrangement over the whole list of nine planes, 58 core-hours, no solid. Next use: given planes with 12 to 16 faces, with the half-turn built in ([I-261224-01](I-261224-01-words-on-the-core-edges.md)).
