# From seven-plane supports to a concrete fifteen-plane search

CHECKED: All 12 new plane arrangements carry bounded, independently verified 7-face solids. In five arrangements, two such seven-plane supports share exactly three planes and together supply all eleven planes. Searching one of these unions, without supplying its occupied cells, recovers a valid 11-face solid. This is a more concrete starting point than adding arbitrary planes.
CHECKED: I extended that example to three verified seven-plane supports sharing three planes, giving fifteen distinct planes. The resulting 15-face search remains inconclusive: two million-node screens cut off, and a deeper run timed out after 45 seconds. No 15-face solid was found.
GUESS: The useful next shape is an overlay of related seven-plane arrangements with three common planes and four changing planes per layer. This is a construction of supporting planes followed by a search for the solid, not a claim that the union of the three small solid regions has the required boundary.

CHECKED: Only this folder was used, without subagents, external sources or concurrent computing jobs. Prior context contains unrelated project instructions, not additional mathematical research notes; those instructions supplied no evidence. The earlier report and its hypotheses were available and were reconsidered here.
Labels: PROVED denotes a derivation, CHECKED a stated finite computation, GUESS an unestablished extension. All plane indices below are zero-based and refer to the named input file.

## The twenty examples and the seven earlier descriptions

CHECKED: The exact checker accepts all 20 new files. Every one has V=50, E=75, F=11, genus 8, connected disk faces and all face pairs adjacent. Exact polygon-turn calculations find every face concave in all twenty solids.
CHECKED: Full vertex-edge-face incidence comparison finds exactly two face-map types in this sample: all twelve primary files are isomorphic, and all eight second files are isomorphic to each other. These are face-map types, not classifications of the surrounding plane arrangements.
CHECKED: For each second file, the unordered list of plane rows is exactly the same as in its primary file. Their orders differ, so correspondence was recovered from the rows rather than assumed from the indices.

| Description recorded before the first investigation | Result on all twenty; possible refuter |
| --- | --- |
| CHECKED: 1. Minimal neighborly surface | Fails on all twenty: E=75 exceeds the counting lower bound 57. This does not establish realizability at 57. Excess edges already refute the proposed description. |
| CHECKED: 2. Uniform polygon degrees | Fails on all twenty. Primary files have degrees 13 eight times, 14 once, 16 twice. Second files have 12 twice, 13 twice, 14 five times, 15 twice. Unequal degrees refute uniformity; no degree-spread optimization was proved. |
| CHECKED: 3. Five exchanged face pairs and one fixed face | Survives on all twenty after recovering the permutation from full incidence. The homogeneous two-subspace geometry test also survives numerically, with maximum relative residual below 1.26e-10. An absent involution or substantial residual would refute these respective tests. Exact geometric symmetry of the rounded rows remains unproved. |
| CHECKED: 4. Monotone occupied signs | Survives on all twenty after orienting each plane inward. Every realizable sign vector above an occupied one is occupied. Minimal occupied masks number 16 in primary files and 14 in second files, so a single fixed Boolean recipe does not survive. An occupied vector below a realizable unoccupied one would refute closure. |
| GUESS: 5. Four more faces always add seven handles | Still untested as a growth rule. All twenty repeat the genus-8 endpoint, not a new size transition. Genus 15 and genus 27 at fifteen faces both fit elementary extrapolations from genera 1 and 8. A different increment in an actual continuation would refute the linear rule. |
| CHECKED: 6. One face map per face count | Refuted directly by every supplied primary/second pair. Primary multiplicities are {1:38, 2:14, 3:3}; second multiplicities are {1:36, 2:18, 3:1}. These incompatible invariants suffice to distinguish their maps. |
| CHECKED: 7. Equal fourth coordinates within exchanged pairs | Survives numerically on this new sample, allowing row-sign reversal: normalized gaps are at most 4.04e-13. It failed on some earlier files. A larger gap refutes the coordinate-specific claim, and it remains unsuitable as a projectively invariant rule. |

PROVED: Monotone signs are a consequence of consistently oriented connected plane faces, not a distinctive construction. Along a generic segment whose inward signs only increase, each crossed face is crossed inward, so a point already inside cannot leave. Unrealizable sign masks are excluded from this statement.
CHECKED: Reproduction: analyze2.py writes the rational incidence and polygon data to analysis2.json; compare2.py computes the two isomorphism classes, recovered involutions and numerical symmetry residuals. The adjacent-index symmetry field inherited in analysis2.json is not meaningful for shuffled labels; compare2.json contains the recovered permutations.

## Geometry: four close pairs, narrow regions, and smaller supports

CHECKED: In every one of the twelve arrangements, the four closest pairs of normalized homogeneous plane rows are disjoint, leaving three singleton planes. Distance here is min(||u-v||,||u+v||), so changing a plane's sign has no effect. This measures proximity in the supplied coordinates, not a projective invariant.
CHECKED: In type02 those close pairs are (4,9), (0,10), (3,8), (1,6), leaving (2,5,7). In type07 they are (3,4), (5,6), (0,9), (7,10), leaving (1,2,8). clusters.json records all twelve lists.
CHECKED: Actual normal angles also show closeness: type07's first two pairs differ by about 1.669 degrees, while the other two differ by about 13.869 degrees. Type01's corresponding angles are 8.505 and 12.802 degrees. Thus not all pairs are equally thin, and the symmetry-exchanged pairs should not be confused with the nearest pairs.
CHECKED: To quantify narrowness, normalize each plane equation by its spatial normal length, align the signs of a close pair, and maximize the absolute difference of their signed-distance functions over the solid's boundary vertices. Divide by the bounding-box diagonal. This was measured on all twenty solids, with values from 0.01418 to 0.10201.
PROVED: The difference of those distance functions is affine. Its maximum absolute value over each polyhedral cell occurs at a vertex. Thus the vertex measurement bounds it throughout these bounded cell unions; it is not merely a visual impression.
CHECKED: For type07, the narrow pairs (3,4) and (5,6) have this bound about 0.01420 of the diagonal, versus 0.10201 for the other two pairs. Points of either paired face consequently stay close to the other's supporting plane. This identifies narrow paired-face regions, not a claim of a constant wall thickness. thickness.py and thickness.json give the measurements for all twenty.

CHECKED: I completely searched all 330 seven-plane subsets of each of the twelve arrangements, using tool/solids7, then independently checked every returned candidate in the input's affine coordinates. Some search results were unbounded in that chart and were rejected. A projective search hit alone is not a bounded small solid.

| Arrangement type | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| CHECKED: subsets with search hits before affine checking | 45 | 51 | 43 | 31 | 33 | 35 | 34 | 34 | 46 | 52 | 44 | 30 |
| CHECKED: subsets with a verified bounded seven-face solid | 10 | 11 | 6 | 1 | 8 | 8 | 2 | 4 | 6 | 7 | 2 | 5 |

CHECKED: These counts concern the returned witnesses in the given chart; rejected hits were not rescued by changing the plane at infinity. The verified solids use subsets of the planes. I did not establish that their occupied regions lie inside the eleven-face region.
CHECKED: The tempting shortcut "take the three singleton planes and one plane from each nearest pair" failed in the given affine chart. Among those sixteen subsets per arrangement, four had projective search hits in every arrangement, but none of the returned witnesses passed the affine checker. This is a concrete limit of the nearest-pair explanation, not evidence against all smaller supports.
CHECKED: Among the verified bounded supports, pairs whose union is all eleven planes occur in types 02,03,05,06,10, one such pair in each. None was found among the returned bounded witnesses in the other seven types. Therefore the two-support decomposition is a successful subfamily, not yet a universal explanation.

## Positive construction test: eleven faces from smaller supports

CHECKED: Use the rows H_i of more/11-faces-type02.json. Two verified seven-plane supports are:

- CHECKED: A = {0,2,3,7,8,9,10}.
- CHECKED: B = {1,4,5,6,7,9,10}.
- CHECKED: Their common set is Q = {7,9,10}; their union is all eleven rows.

CHECKED: overlay-core-a.json and overlay-core-b.json each pass tool/check.py with V=14, E=21, F=7, genus 1. Their complete cells are saved, rather than inferred just from the plane subsets.
CHECKED: I supplied only the union of their plane rows to tool/solids11, without a symmetry constraint or occupied-cell seed. The search returned END complete; an independently checked result in overlay11.json has V=50, E=75, F=11, genus 8. The final rerun took 4.37 seconds. overlay11-search.txt and overlay-checks.txt record the evidence.
CHECKED: This demonstrates the proposed plane-overlay search at eleven faces before attempting fifteen. It reverse-engineers parts from a supplied arrangement, so it is an existence demonstration for this input, not a general theorem that any two seven-face solids can be combined.

## Specific fifteen-plane extension and its cheapest test

GUESS: Keep A and B, and create a third seven-plane support C with the same Q and a slightly moved copy of A's four other planes. This gives 7+4+4=15 planes, with three related small supports, instead of an unconstrained random extension.
CHECKED: Match A's four other indices i=(0,2,3,8) to B's j=(1,5,4,6), minimizing total squared sign-independent distance of normalized plane rows. Let s_k be the sign of the dot product of their normalized rows, for k=1,2,3,4 in that order.
CHECKED: The first concrete new row is defined, for each k, by

    C_k = 1000 * (1023 * H_i + s_k * H_j) + 10^9 * (1,k,k^2,k^3).

CHECKED: Take all eleven old rows plus these four C rows. overlay15.txt contains the exact integer input. Every four-row determinant is nonzero, checked with integer arithmetic. The third support, Q plus the C rows, is independently accepted as a bounded seven-face genus-1 solid; its witness is overlay-core-c.json.
PROVED: Omitting the last term creates a genuine degeneracy: C_k is a linear combination of H_i and H_j, so all three planes share their intersection line. A small off-pencil displacement is necessary for this general-position search. The added term supplies one deterministic displacement; it is not a proof of a fifteen-face solution.
CHECKED: First I tried interpolation parameters 1/16 through 15/16, together with -1 and 2, using A's cell map for the third support. Those nine tests failed, often with lost cells or disconnected faces. This rejects those transported witnesses, not every possible solid on their new planes; see overlay-first-results.json.
CHECKED: At parameters 1/1024, 1/65536, 1/1048576 and -1/1048576, the transported seven-face support passed. The unperturbed pencil inputs were rejected as degenerate, as expected; see overlay-pencil-results.json.
CHECKED: After the deterministic displacement, all four third-support witnesses still passed. For the first two fifteen-plane inputs, a 1,000,000-node search took about 2.16 seconds each and returned END cut, with no hit. A node limit is not a nonexistence certificate.
CHECKED: The last two displaced inputs returned END degenerate even though all four-row determinants were exactly nonzero. That reports a numerical or other input limitation of the supplied search executable on these very thin arrangements; it is not an exact degeneracy proof. I did not inspect or alter the executable's internals.
CHECKED: Finally, the first fifteen-plane input was run with no node limit and a 45-second cap. It timed out without a returned witness or END complete. overlay-deep.json records that incomplete result. No negative existence claim follows.

PROVED: Any valid fifteen-face result still requires genus at least 11: trivalence and Euler give E=3F-6+6g, while all face pairs require E >= F(F-1)/2. At F=15 this gives E=39+6g and g>=11. Symmetry, genus 15, and genus 27 are not imposed by the construction or the evidence.
GUESS: The next concrete search is this three-support overlay, varying only the displacement and the four interpolation parameters while preserving the verified small supports. It targets narrow, interacting plane layers; it does not prescribe a union of tori or a particular genus.
CHECKED: The cheapest tests are the exact third-support check and the four-row determinants, followed by `tool/solids15 1000000 < overlay15.txt`. They were run. `python3 overlay.py` reproduces the eleven-face positive control and the four displaced screens. Any future hit needs its own bounded-affine exact check before being called a construction.
