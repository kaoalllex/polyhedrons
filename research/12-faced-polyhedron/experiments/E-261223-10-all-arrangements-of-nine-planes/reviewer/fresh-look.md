<!-- Report of a fresh AI session (Claude Opus 5.6), 2026-12-23, asked for an independent look at nine faces. Its scripts were not kept. -->
# Fresh look at nine faces: every known solid is built around one tetrahedron

Labels: PROVED (proof given), CHECKED (how), GUESS. AI-written, so PROVED means PROVED-1 at most. No claim about existence.

## The main find: the core

**Core** of a solid S: four face planes a, b, c, d whose inward sides cut out a bounded tetrahedron T, such that **no point of S is on the outer side of two of them**.
**Frame core**: also, near two corners of T the solid is just the wedge of a and b, near the other two just the wedge of c and d (ab and cd are opposite edges of T).
A **sheet** is another plane that separates the edges ab and cd of T: kind U has the solid on the side of ab, kind D on the side of cd. A **crossing plane** separates another pair of opposite edges.

CHECKED (exact arithmetic, own code; about 190 stored solids, not all different: both with 8 faces, 10, 11, 12 with P1 and P2, 16, 24). Each has **exactly one core, always a frame core**, and:

| Faces | 8 | 10 | 11 | 12 | 16 | 24 |
|---|---|---|---|---|---|---|
| U + D + crossing | 2+2+0 | 3+3+0 | **3+3+1** | 4+4+0 | 6+6+0 | 10+10+0 |

Szilassi's solid has one core too, but two of its planes support the solid (U + D = 2+1).

## 1. What is proved

* **Every other plane p cuts T.** S lies in T and the four regions R_x beyond one facet x; two such regions meet only inside T. If p misses T, the face in p is connected, so it lies in one R_x. Its edge with x lies in R_x and in x, so on the facet of T. Contradiction. PROVED.
* **A frame core needs at least 8 faces.** On the line ab the solid goes past T at both ends and is bounded. Each end is a plane that is positive on the whole edge ab of T, and the two are different, since a plane meets the line once. The same for cd. A plane that serves both edges would be positive on all of T, against the first point. So 4 + 2 + 2. PROVED. The eight-face solids are the smallest case.
* **The whole even series has a core**, the first sheets of the four bundles. If two of them are negative at a solid cell: partners are not a good pair; if they are not partners, both partner bundles are in state W, so the standard parts of the four coordinates are <= 0, <= 0, 0, 0, but their sum is 1. PROVED (from the rule and Lemma 3 of `proofs/even-number-of-faces.md`).
* **Pieces and genus.** S has the homotopy type of the nerve of its m convex pieces, so g <= (m-1)(m-2)/2. With all pairs adjacent: 13 faces need m >= 6, 15 need m >= 7. Nine need m >= 5, if (9,3) is excluded (lab result, conditional). So the planned systems of four pieces were empty anyway. PROVED.
* Every pair of faces lies in a common inside piece (convex edge) or a common outside piece (reflex edge). PROVED, but weak as a filter.
* **Odd numbers in general: nothing proved.** I found no parity obstruction, and 7 and 11 exist.

**Nine faces with a frame core** (CHECKED by short runs of a private copy of the lab's formula, UNSAT-SOLVER, exploratory). The five other planes have 69 patterns at the corners of T. 58 are empty, among them the natural one, 2+2+1 (120 cases, 7 core-min). 11 are open, the largest is 3+2; about 8 core-hours by sampling. Tonight's run covers them all, so this is only a cross-check.
Controls: eight faces give exactly two solutions (4 s), as many as there are known solids; I did not compare them one by one. A solution with 10 and one with 11 faces is found in 11 s and 16 s if the orders of the planes on the four other edges of T are given (not turned into planes). With two orders given both stayed open after 25 s.

## 2. Why larger solids contain an eight-face arrangement (partly explained)

* A frame core always brings eight planes of the same shape as an eight-face solid: the core and two planes for each of the two edges (proved above).
* CHECKED for one solid with 10 faces, three with 11, the 12 of the rule, P1 and P2: at least one of the eight-face arrangements is the core, two U and two D. With 11 faces it is the only one, and one U, one D and the crossing plane are left over.
* In the even series the counts are "two sheets from each of the four bundles": 6 for sizes 4,2,2,2 and 36 for 4,2,4,2 (CHECKED); 6^4 = 1,296 fits your "about 1,300" for 16 faces (GUESS).
* In the two 11-face solids tested the solid sides are those of the eight-face solid; only infinity lies elsewhere (CHECKED).
* **Not explained**: why the type is one of just two. The shape alone does not force it: 44,032 random "core + 2 U + 2 D" gave 2,327 of the 2,628 types, and the two right ones only 0.17 % of the time.

## 3. Ideas for 13 and 15 faces

1. **Search inside the frame.** Take a, b, c, d as coordinates. A sheet is αa + βb = γc + δd, a crossing plane αa + γc = βb + δd, all coefficients positive. Only cells with at most one of a, b, c, d negative can be solid: 5 of 16 sign patterns.
2. **Shape** (GUESS from the table): 13 = 4 + (4+4+1), 15 = 4 + (5+5+1). An odd number needs the crossing plane if U = D holds.
3. **Half-turn.** In the registered 11-face solid it exchanges ab with cd and U with D, and keeps the crossing plane (CHECKED). So 13 faces are two core pairs, four sheet pairs and one fixed plane.
4. **From 11 to 13**: keep core, crossing plane and old sheets, add one U and one D *anywhere*, all cells free. The failed growth tests added thin layers and mostly kept the thick cells.
5. **Outside pieces.** The outside is often simpler: 8 pieces against 7 inside, but 20 against 31 plane entries (10 faces); 27 against 51 (11); 24 against 52 (12); 28 against 68 (P2). Not always: 100 against 60 for 16 faces. A random search could move outside wedges too.

**The one next computation (about 60 core-hours)**: 13 faces with a half-turn, idea 1 + 2 + 3 in one formula, split by the orders of the planes on the edges of T. Gate: the same program must first find 11 faces without given orders; if not, stop. It beats a free search because every known solid lies in this class. It says nothing about solids without a core.

## 4. What failed, and why

* **A bound on the number or size of pieces.** I tried to charge each piece to a convex corner. The part that only one piece covers can end at saddle corners or at points that are no corners of S at all, so nothing is bounded.
* **Proving that a core exists.** It is not a general fact: of 25 stored near-misses with 10 faces and 44 of 45 pairs, 22 have a frame core and 3 have none. A proof must use all pairs. The stored nine-face near-miss (35 of 36, genus 3) has a core of Szilassi's kind with 3+2 sheets. So a solid without a frame core cannot be ruled out.
* **Proving U = D.** Along each ray from ab to cd inside T the solid meets equally many U and D sheets, but this says nothing about the totals.
* **Tests of a system of pieces without geometry.** The genus condition removes 3 of the 975 systems. Only three systems of five tetrahedra fit a core formally, and your run already found them empty.
* **"The solid is as large as possible".** With 8 faces it is the union of all bounded tetrahedra minus one cell; with 10 faces only 51 of 72 cells.

## Limits

About 45 short commands on one core. The last one ran past 60 s in the background; I stopped it when your message came. Nothing in the repository was changed. The scripts are in this folder: `a12.py`, `a15.py` (core), `kstar.py`, `gen.py` (formula), `t7.json`, `fullX.json` (results). No second program checked them.
