# What the solids share, and a test for 15 faces

CHECKED: The five supplied 11-face solids are one combinatorial type, and the two 7-face solids are another. Their strongest shared structure is an involution exchanging pairs of faces and fixing one face. They do NOT establish a unique progression to 15 faces. A concrete symmetric 15-plane extension was searched completely and failed; no 15-face solid was found.

PROVED: Any solid satisfying the stated rules with 15 faces has at least 11 handles. GUESS: Seven paired planes and one invariant plane are a sensible search family, but symmetry is not a necessary condition in the question.

Labels: PROVED means a derivation; CHECKED means a finite computation on stated inputs; GUESS means an unestablished extrapolation.
CHECKED: Only this folder and my own reasoning were used. The conversation contains unrelated project/workflow instructions, which were not used as mathematical evidence; no other project research notes were present. No external sources or indexes were consulted. All written artifacts are here.
CHECKED: I read all seven solids before recording seven competing descriptions in hypotheses.md, before running the checker or selecting a description. Computations were sequential.

## Exact observations

CHECKED: tool/check.py accepts every supplied file, including its boundedness, connected surface, disk-face, local manifold and face-pair tests. Counts below describe actual polygon edges, not subdivisions made by other planes.

| Files | Vertices | Edges | Faces | Genus | Common-edge multiplicities |
| --- | ---: | ---: | ---: | ---: | --- |
| CHECKED: 7-faces-a, b | 14 | 21 | 7 | 1 | 21 pairs have one edge |
| CHECKED: 11-faces-a through e | 50 | 75 | 11 | 8 | 38 pairs have one, 14 have two, 3 have three |

CHECKED: Every 7-face polygon has six sides. In each 11-face solid, eight polygons have 13 sides, two have 16, and one has 14. Exact turn tests find one convex face in each 7-face solid, but no convex face in any supplied 11-face solid. Thus a convex distinguished face does not persist from 7 to 11.
CHECKED: analyze.py reconstructs boundary vertices, edge endpoints and polygon cycles with rational arithmetic. It checks full vertex-edge-face incidence under relabeling, rather than only comparing the above counts. analysis.txt records explicit isomorphisms; analysis.json contains the incidence data.
CHECKED: For example, the face map from 11-a to 11-b, using zero-based labels, is [8,9,6,7,1,0,3,2,4,5,10]. The map from 7-a to 7-b is [0,1,3,6,4,2,5].

## Seven descriptions tested before choosing a direction

1. GUESS tested: a minimal neighborly surface, with only unavoidable repeated edges.
CHECKED: This fits both 7-face solids but fails for all five 11-face solids: they have 75 edges, whereas the elementary counting lower bound is 57. This does not assert that a 57-edge realization exists.
CHECKED: Refuter: excess edges beyond that bound; all five 11-face inputs supply it. Dropped as a description of the supplied family.

2. GUESS tested: uniform polygons, or the smallest possible spread in side counts.
CHECKED: Uniformity holds for both 7-face inputs and fails for every 11-face input. The latter have side counts 13, 14 and 16, and all their polygons are concave. A smallest-spread optimality claim is untested.
CHECKED: Refuter of uniformity: two different polygon degrees, already present in all 11-face inputs. GUESS: A smaller-spread valid solid would refute optimality; no such optimization was attempted. Dropped as a construction rule.

3. GUESS tested: paired planes exchanged by a half-turn, with one invariant plane.
CHECKED: On full boundary incidence, every supplied solid has the expected involution. For 7 faces its pairs are (0,2), (1,3), (4,5), with 6 fixed. For 11 faces they are (0,1), (2,3), (4,5), (6,7), (8,9), with 10 fixed.
PROVED: In 11-a the actual coordinate transformation (x,y,z) -> (-x,-y,z) exchanges those planes. CHECKED: Its cell set is also invariant, so this is a symmetry of the solid.
CHECKED: For the other files, a homogeneous-coordinate test supports projective symmetry to rounding accuracy; it does not certify exact Euclidean symmetry of the stored integers. Normalize each four-component plane row to length one. Pair sums, together with the singleton, lie near one two-dimensional subspace; pair differences lie near a complementary two-dimensional subspace.
CHECKED: Maximum relative residuals over these tests are 1.18e-12 and 2.93e-12 for 7-a,b, and 3.21e-16, 1.99e-12, 2.28e-11, 2.54e-12, 2.28e-12 for 11-a,b,c,d,e. Cross-subspace scalar products are at most 2.58e-11. geometry.py reproduces these measurements.
PROVED: If those subspace relations hold exactly, the linear map that fixes the sum subspace and negates the difference subspace exchanges every paired plane and fixes the singleton. Its square is the identity. This explains the projective form of the half-turn description.
GUESS: The large integer coordinates were rounded from such symmetric configurations. Refuter: substantial subspace residuals, or failure of the incidence involution. Neither occurs here. Exact symmetry of every rounded file remains unproved. This is the selected search direction.

4. GUESS tested: one interval or an upward/downward closed recipe for occupied cell signs.
CHECKED: With inward signs, all seven cell sets are upward closed among realizable arrangement cells. In 11-a, reverse signs of planes 2,3,6,7; all other files already have the tested orientation. They are not single intervals: the 7-face inputs each have three minimal occupied masks, while each 11-face input has sixteen.
PROVED: Upward closure is not special to these examples. Each connected planar face has a consistent inward side. A segment between cells whose inward signs only increase crosses each changed plane inward, so it cannot leave the solid. Thus any solid under these assumptions has this closure property on realizable cells.
CHECKED: Refuter of the tested closure: an occupied sign vector below a realizable unoccupied one; exhaustive comparison found none. The full Boolean cube is not the arrangement: unrealizable masks must not be required. Dropped as a distinguishing explanation, retained as a useful representation.

5. GUESS tested: adding four faces always adds seven handles.
CHECKED: Between the two supplied sizes, the observed increments are 36 vertices, 54 edges and seven handles. All examples within each size repeat the same counts, so there is only one size transition to test.
GUESS: Linear continuation predicts genus 15 at 15 faces. Equally, genus ((F-3)/4)^3 fits 1 and 8 but predicts 27. Neither rule has a construction or proof. A further member with a different increment would refute the linear rule. Dropped rather than choosing an interpolation arbitrarily.

6. GUESS tested: one combinatorial template for each face count.
CHECKED: This holds within the supplied files by full incidence isomorphism. It is false as a general uniqueness claim: the supplied search on the exact planes of 11-a found a second solid, independently accepted by the checker, with multiplicities {1:36, 2:18, 3:1}. Its genus is also 8, but those different multiplicities prohibit an isomorphism to the supplied type.
CHECKED: That explicit refuter is baseline-alternative.json; its check is baseline-alternative-check.txt. The complete symmetric baseline search returned two solids, one exactly the input cell set. Retained only as a statement about the seven supplied files.

7. GUESS tested: paired rows have equal fourth coordinates, indicating a common coordinate recipe.
CHECKED: With the correct pairing, normalized fourth-coordinate gaps are below 4e-13 in both 7-face inputs and zero in 11-a, but reach about 0.00061, 0.00337, 0.00051 and 0.00043 in 11-b,c,d,e. These files refute exact equality in the given coordinates.
PROVED: Equality of a particular coordinate is not projectively invariant. CHECKED: The stronger two-subspace test in description 3 survives all seven inputs. Dropped the coordinate-specific formulation in favor of that test.

## What 15 faces must, and might, look like

PROVED: Write V, E, F for boundary vertices, edges and disk faces, and g for the genus. Trivalence gives 3V=2E. Euler's formula for this connected embedded closed surface gives V-E+F=2-2g. Hence E=3F-6+6g and V=2F-4+4g.
PROVED: Every pair of faces needs an edge, so E >= F(F-1)/2. Therefore g >= ceiling((F-3)(F-4)/12): the bounds for F=7,11,15 are respectively 1,5,11.
PROVED: At F=15, E=39+6g and V=26+4g. Genus 11 would give V=70 and E=105, exactly one edge per face pair, hence fifteen 14-sided polygons. A larger genus is allowed; its number of extra pair-edges is 6(g-11).
GUESS: A continuation suggested by the data has seven paired faces and one invariant face, potentially concave, on a surface with at least eleven handles. Repeated edges must remain allowed. Neither a particular genus above the lower bound nor a unique face outline follows from the examples.

## Concrete search, cheapest test, and result

GUESS: Preserve the ten paired planes of 11-a, add two pairs (a,b,c,d), (-a,-b,c,d), and retain its invariant plane (0,0,-5,-1) last. This produces the seven-pair family for 15 faces without imposing a genus or a polygon-degree pattern.
CHECKED: search15.py uses seed 20261226, samples the two new rows from integer coefficients -7 through 7, and rejects every arrangement with a zero four-row determinant. It tried 64 arrangements sequentially at 20,000 search nodes each. The 8.60-second screen returned 64 END cut results and no hits. Those are inconclusive, not 64 nonexistence certificates.
CHECKED: The first concrete extension adds (-5,3,4,6), (5,-3,4,6), (5,5,-6,-1), (-5,-5,-6,-1) to the ten old paired planes. All its four-row determinants are nonzero. Its full input and symmetry permutation are in candidate15.txt.
CHECKED: Its cheapest initial test was the 20,000-node screen, about 0.15 seconds, which cut off. I then ran tool/solids15 with node limit 0 and a 45-second time cap. It returned END complete, with no solids, after 24.29 seconds; see search15-deep.json.
CHECKED: This rules out the tested symmetry-constrained search on that particular plane arrangement, according to the supplied complete-search program. It does not rule out other planes or asymmetric solids. The remaining 63 sampled arrangements have only cutoff results. No 15-face witness exists among the outputs to validate with the independent checker.
CHECKED: Reproduce the analysis with `python3 analyze.py` and `python3 geometry.py`; reproduce the short family screen with `python3 search15.py`. The checked alternative 11-face solid is an additional positive control, not a 15-face construction.
GUESS: The concrete continuing search is the same seven-pair family, freeing the new coefficients and leaving genus unrestricted. Its cheapest test is `tool/solids15 20000 < candidate15.txt`; the completed negative test for this first candidate is `tool/solids15 0 < candidate15.txt`. Any future hit must pass `python3 tool/check.py` in a bounded affine chart before it counts as a construction.
