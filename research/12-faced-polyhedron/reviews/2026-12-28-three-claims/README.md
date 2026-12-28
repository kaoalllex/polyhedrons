# Three claims of the strategy review, checked by a second AI system (2026-12-28)

Referee: Codex, gpt-6.3-astra at high effort, with its own programs; it was asked to refute. Text and programs are the referee's, except this paragraph and the last section. An AI referee is no independent review (`SPEC.md` §5).

| Claim | Verdict | SPEC §5 | Reason |
|---|---|---|---|
| 1. Parity | True | PROVED-1 | With six exchanged pairs, the genus is odd exactly when the axis crosses the surface four times or misses it. |
| 2. Both laws in storage | True | NUMERICAL | Neither law failed in 1,117 complete records or the separate 13,152-record local cache. |
| 3. The 31 solids | True | EXACT | All 31 passed exact S1 geometry at 16 faces and genus 21, with 31 distinct maps outside both reference lists. |

## 1. Attack on Lemmas 3 and 5

The inward normal of a kept polygon is fixed, hence axial. Its plane is transverse and two such planes would be parallel, impossible under S1. Thus the number kept is f = n mod 2.
In that plane the polygon is centrally symmetric. Its boundary cannot contain the centre at a corner (opposite rays would be collinear), or inside an edge (the other face would also be kept in the same plane).
The boundary winds oddly around the centre since its second half is the negative of its first. Hence the centre is inside. A fixed trivalent corner would need a kept incident face, already impossible. This also disposes of edges along the axis.
A swapped plane with normal (a,b,d) in axial coordinates has mate (−a,−b,d) with the same offset. Parallel mates cannot touch. Otherwise d and (a,b) are nonzero, giving a unique finite axis height and a transverse intersection line.
The turn reverses the order of the bounded common segments. Only the middle one of an odd list survives individually. A plane hit alone proves nothing because an unrelated face can cover that point. In a normal section the two boundary rays are exchanged, so even a reflex sector contains just one axial direction.
Even on compactifying the axis to a circle, its point at infinity lies off the compact surface. For s silent pairs this gives c = floor(n/2) − s + f. Remove small invariant open discs about the c hits. At a crease the two half-discs exchange and their common diameter reverses, so the boundary action is free.
The punctured surface covers an orientable surface with c boundary circles twice. Counting lifted cells gives 2−2g−c = 2(2−2h−c), hence 2g+2 ≡ c (mod 4), including c=0. For twelve faces this allows s=2 or 6 at odd genus. With s=4 the genus is even too.
Lemma 5(b) also checks out. The common centre is off the surface, so stabilizers at the 2Σq hits have order two. Removing their discs leaves Σq boundary circles downstairs and covering degree four, giving g = Σq−3+4h.

## 2. Census and attempted counterexamples

I scanned self-contained JSON, JSONL (also compressed) and plane/cell text in witnesses, experiment results and reviews. I counted stored occurrences, including repeated controls, nested records and raw copies. A record needs both geometry and a boundary or occupied cells. Plane-only trials, signs without coordinates, summaries and incomplete surfaces do not qualify.
Of 3,306 inputs, 2,171 lacked pairs, nine had infinite vertices, four had split faces, four had crossing or coincident cuts and one had inconsistent edge incidences. The 1,117 survivors in 344 files give 462 unoriented maps.
Records/maps by face count are 7 → 111/1, 8 → 236/2, 10 → 7/4, 11 → 108/10, 12 → 229/42, 14 → 3/2, 16 → 418/398, 24 → 4/2, 32 → 1/1.
The ignored `reviews/2026-12-25-blocks/state/s12.txt` adds 13,152 records and 36 maps, six shared with the main census. Combined totals are 14,269 records and 492 maps. The cache alone gives 32 axes at genus 10 and 13,128 at genus 11.
I used exact JSON numbers, the moved planes for moved charts and rationalized raw text at 10⁻¹². For failed balanced charts and raw 16-face data I used the printed fractions to choose an invariant infinity plane strictly positive on all occupied rays. Symmetry claims concern those representatives.
From cell masks I took odd local octant counts as corners and paired consecutive endpoints on each line. I checked the resulting polygons. Coherently directed boundaries and the third ray at a global extreme fix outward normals. The signed triple product along each edge gives convexity. A notched cube control caught exactly three concave edges at one corner.
All tied minimum rooted map encodings give the automorphisms. I tested each orientation-preserving involution by requiring all vertex chords perpendicular to one line through their midpoints. Then I checked multiplicities, parity, both endpoint derivatives against outward normals and both readings of outermost (with and without silent plane pairs).
Of 229 twelve-face records, 213 had turns. The 477 axes split as (genus, silent, axes) = (8,0,24), (10,0,41), (11,2,412). Other axes by face count were 7 → 9, 8 → 395, 11 → 69, 16 → 654, 24 → 12, 32 → 3, all with s=0. No six-silent example.
No exceptions to list. Across 75,690 main-census corners none had three concave edges. Of 9,414 crossing edges, 4,210 were concave and leaving, 3,603 convex and entering, 1,601 convex and leaving, all of the last group outermost.
At a corner let x,y,z be the inward half-space bits. Membership is monotone since any local change across a face is inward. All three bits matter, leaving only xyz, x∨y∨z, x(y∨z), x∨yz up to permutation.
For the xy edge, entering z means the edge lies at z=0. Concavity requires x∨y on that slice. Monotonicity and dependence on z then force x∨y∨z, exactly three concave edges. Thus (a) implies the concave half of (b). Convex and leaving forces xyz. Nothing here puts such a corner at an extreme.
The sample is badly clustered. Sixteen faces supply 398 of 462 maps, seven and eight supply just three together, and the cache mostly repeats genus 11. Both universal laws remain conjectures. NUMERICAL is the review’s observational label, since the census itself is outside `verify_all.py`.

## 3. Geometry, maps and comparison after recording the verdicts

I solved triples as homogeneous integers, excluded fourfold concurrence, matched edge endpoints and checked one simple cycle per face. On each plane intersection I swept the two polygon sections by exact rational event order, toggling on the positive side and tracking shared intervals separately. Extra overlap, isolated contacts, transverse cuts on a shared segment and overlapping collinear edges fail.
All 31 had (V,E,F,χ) = (112,168,16,−40), all 120 pairs and matching cell-derived corners. The three codes 23254817, 23256517, 23256817 occur 18, 6, 7 times with the advertised types. The data establish neither the prediction date nor the growth rate.
A root fixes a first face, edge and direction. Traversing neighbours records every twin face and edge position. The minimum over both orientations reconstructs the gluing up to reflection. Full words separate all 284, including the 13 originals and 240 walks.
I used the older `classify.py` serialization for compatibility with the archived fingerprints. All 112 available family representatives reproduce their own IDs. The 127 walk IDs add 16. None of the 284 IDs matches the union. Equal maps must give equal IDs even if a hash collision is possible. The 16 hash-only entries depend on faithful archival labeling.
CodeGraph supplied verifier excerpts with the request. I imported neither verifier and opened only the permitted data in the checks folder before writing the verdicts.
Replaying `axiscode.py` gives 751 records, 445 maps and 920 codes. Its four experiment-root base files contribute 257 records outside the requested directories. We share 494 records. My wider scan adds 623 and removes the 257 base records, giving 1,117 before the cache.
On those same 751 I get 974 axes. The review skips 20 silent axes, 13 uncoded originals and 21 witness axes. It matches coordinate planes approximately and trusts 271 saved codes. It counts occupied octants and infers entry from order. I checked geometric turns and directions directly. In `families/12-faces-16-solids.txt` odd zero-based records 1 through 15 have symmetric planes but no solid half-turn.
`codes.py` compares short hashes. `verify_all.py` checks the 284 full map words together but omits the 128-list comparison there. `verify_candidate.py --all-pairs` passed 31/31 using projected segment tests and midpoint samples, with 10⁹ scaling exact on these integers. `verify_s1_cells.py` returned OK on 31/31 individually, checking local links, boundedness and disk connectivity directly from cells. No verdict disagrees.

## Week plan, item 2

The parity premise stands. The shorthand “need two” drops six silent pairs, and a two-silent search also misses asymmetric solids. Require two silent pairs in the twelve-face target. The eight-face starts had none. In `silent.patch`, `quiet` bypasses `RING` and `TYPES` and rejects an empty active list. The code-guided stage still needs work. An eleven-hole control tests throughput only. No miss excludes seven or nine, and neither empirical law justifies pruning a proof.

## Reproduce from this directory in the project environment

`python -B audit.py` runs the main census and all 31 checks. `python -B audit.py cache` requires the ignored walk file. Both use eight shards on four workers and print exceptions with zero-based record or line numbers.
`python -B compare.py` replays the review sample. `python -B compare.py project` runs both project verifiers for the 31. Leave assertions enabled.

## What the lead session did with it

* Ran `audit.py`, `compare.py` again: the same numbers (1,117 records, 462 maps, no exception; 31 new maps outside the 253 and the 128).
* Went through the argument that the concave half of law 2 follows from law 1. It holds. One case is missing in the list of corners: the majority xy ∨ yz ∨ zx is monotone too and needs all three bits. It has six edges at the corner, so three faces at every corner exclude it.
* Accepted: "need two" is short for "with a half-turn exactly two, or all six"; six silent pairs and solids without symmetry are outside the search of the week plan; `silent.patch` ignores `RING` and `TYPES`; the control with 11 holes shows that the program works, not how likely it is to find 9 or 7; the sample behind the laws is a few families, 398 of its 462 maps have 16 faces; 16 of the 128 known maps with 16 faces are kept as fingerprints only, and `verify_all.py` does not compare with the 128.
