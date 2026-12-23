# Independent review of the pillar search

## Q1. Coverage and failure modes
**Proved.** The pillar reduction covers every type after perturbation. The default C1 gauge in
`program.cpp` conflicts with the pillar signs for k ≥ 4. Use C1, NOGAUGE=1, no GROUP,
no OUTWARD and no preset SIDES unless the corresponding cases are covered separately.
**Proved.** The link of a vertex on a small sphere is a simple loop of three great-circle arcs.
Each face contributes one arc. Dependent normals would put all three endpoints in one
antipodal pair. Thus each vertex is a transverse triple, even before perturbation.
Move the planes and reconstruct the same triples. Their cyclic orders and all local links
persist. More explicitly, triangulate each polygon by diagonals and move the triangles.
Each vertex link stays embedded by strict separation away from its joints and distinct
outgoing directions at the joints. Disjoint closed simplices stay apart by compactness.
This preserves the embedded surface and its bounded side. Avoid the finitely many zero
determinants, including triples of normals. A perturbation need not keep the hull map.
**Proved.** A hull vertex is a surface vertex since the hull is spanned by polygon vertices.
An exposing linear form is strictly increasing on all three outgoing rays. No link arc
can be long, and only the small side of the loop fits in the supporting half-space.
This gives one octant. Extra planes through this point were removed in step 1.
**Proved.** Use inward wall coordinates Y,Z,W based at v. Write the exposing form as
L = aY + bZ + cW with all coefficients positive. Divide homogeneous coordinates by L.
The three ratios Y/L,Z/L,W/L lie in an affine plane and their positive part is a triangle.
Take z = −1/L. Every other plane, scaled to value 1 at v, becomes a graph.
A whole lower tail is exactly the prism. The image away from a neighborhood of v is
compact. Adjacencies survive, but the edges need not project into the triangle.
**Proved.** For the finite search take H = L + ε in the original affine chart, ε positive
and sufficiently small. Choose L generically among exposing forms, then avoid all ties.
With [YZWH] positive by reflection, the signs of [iYZW], [iYZH], [iYWH], [iZWH]
are respectively −, −, +, − by expansion at ε = 0. This is precisely the singleton
replacement in limit() for BUNDLES=k,1,1,1. FIX keys must be sorted with sign adjusted
and use the representative 0 for a lone graph. CUBES calls chi() and does sort its input.
**Proved.** With positive graph signs at v the eight masks with all graphs positive
have only the all-positive mask solid. The seven all-graph-negative masks with at least
one positive wall are empty. Indeed on H near v take wall coordinates of order ε with
any signs having at least one negative and L = −ε. Reverse the homogeneous ray.
These seven directions give unbounded cells. The missing sixteenth mask is not needed.
**Proved.** The default gauge makes each of planes 0 through 3 positive at the opposite
triple of the four. The four affine forms are then positive multiples of barycentric
coordinates, so cannot all be negative anywhere. This contradicts the preceding rays.
Even without that gauge the formula is only a necessary test. Sign relations do not
supply real coordinates. “Nothing else” cannot mean independence. For example if the
three nonzero [T Y], [T Z], [T W] for a triple T agree, [T H] has that sign for small ε.
**Proved.** For this C1 setup a true solid supplies all other witnesses. A face has a consistent
inward side. A local disc has connected inside and outside, no alternating
edge and no opposite-only face sectors. A genuine edge gives odd occupancy, its ends
use different third planes, and a face boundary walk crosses every nontrivial label cut.
Thus UP, TWO and LINKS are safe. Set real at actual corners. A plane region has a vertex
in a simple line arrangement, and an unbounded region has an end on a limiting line.
A disc and its exterior each admit paths crossing one line at a time. This proves the
lazy cuts even when regions change, since they include all one-bit exits and allow escape
to infinity for holes. An x block excludes every filling of one sign list. Never use
such blocks to infer impossibility after a candidate was found.
**Proved.** At a pillar line with missing wall D, use the other walls A,B in that order.
In the original chart write i = 1 + c_i D on the line. Heights in the L chart are
c_i/L(e_D), so [ijAB] has sign [iABD] times sign(c_j − c_i). This also orders planes
whose original intersection was on the opposite ray. No global reversal is needed.
**Proved.** Relabel to make the first order the identity. Burnside gives
(k!² + 3k! + 2t)/6, where t counts permutations with cube identity.
A transposition fixes k! cases by naming from the unchanged order. A cyclic shift
requires successive orders to differ by one relabeling of order dividing three.
**Checked by computation.** Minimizing the two relative permutations over all six
choices gives 111, 2,467 and 86,787 orbits for k = 4,5,6. The quoted counts undercount.

## Q2. A signed count
**Proved.** The vertical rule holds for generic lines by counting exits minus entries.
It gives an area identity on integration. Counting whole faces instead needs corrections.
Take a generic eye just inside v. Color closed faces P if their inward side contains
the eye, N otherwise. All three walls are P. Write a,b for outer and inner counts.
Let e count N–N edges with multiplicity and t count all-N vertices. Then χ(N) = b − e + t
by inclusion-exclusion. At each mixed vertex take the local solid bit toward the eye
minus that in the opposite direction. Let C be the sum of these differences. Then
C = 2g + 2χ(N), hence a − b = n − 3 + 2g − C − 2e + 2t.
**Proved.** Project radially to the sphere. Count distinct P points minus distinct N
points on each ray, counting a shared point in both sets. Generic rays give 1 by
exit minus entry. At an edge the two faces either continue or cancel. At a one-color
vertex the local contribution is unchanged, since the incoming and outgoing bits
differ by one with that color's sign. At a mixed vertex the point contributes zero
instead of the nearby net crossing, which telescopes to the bit difference above.
Sum over a common spherical subdivision with weights +1,−1,+1 for open cells of
dimension 0,1,2. Each lifted piece counts once, giving χ(P) − χ(N) = 2 − C.
The common seam is a union of circles, so χ(P) + χ(N) = 2 − 2g. This proves the formula.
**Proved.** For n = 9, 3V = 2E and E = 3(n − 2 + 2g) ≥ 36 give g ≥ 3.
Exclude 6+0 by the formula with N empty. For 0+6 and 1+5 move the eye just outside
all three walls near v. Now generic rays give zero. Some exit is needed, excluding
0+6. With one P its radial image is a disc and every open N patch projects inside it
by the zero count. At a mixed vertex take nearby generic rays outside that disc.
They have no crossings, so the local bit difference is zero. Thus χ(P) = χ(N) = 1,
forcing genus zero. For 5+1 the single N polygon needs at least 2g+2 ≥ 8 mixed
vertices with positive difference. I have no exclusion of 5+1, 4+2, 3+3 or 2+4.
Parity alone gives a − b congruent to n − 3 modulo two.
**Checked by computation.** My triple and cell scan recovered 3+2 at eight n = 8 corners
and both stated splits at n = 11. It returned only 128 hull corners at n = 10 versus
158 reported. I could not verify that discrepancy. The n = 7 file has only 40 rows.

## Q3. Three tests in order of priority
**Proved.** Extend solid bits to all masks by upward closure in inward signs. Between
two realized comparable masks a segment crosses only inward, so no empty cell is lost.
Add conditional implications on all n·2^(n−1) cube edges, including unrealized masks.
**Guess.** 3× from earlier propagation. Compare conflicts and time on 24 matched n = 8
cubes with a five-second cap each, keeping timeouts and checking both known examples.
**Proved.** On each wall sweep the k lines from one pillar to the other, then to infinity,
then from opposite infinity back to the start. Reverse the order at infinity. Each pair
swaps once. Record the two solid bits across the wall in every region. Require inward
monotonicity, the fixed tail, a disc of differing bits after restoring v, touching every line
along an edge, and matching four bits per interval on each shared pillar.
**Checked by computation.** A weaker n = 8 test discarded regions able to reach empty
infinity by inward moves and required a surviving incident region on every line.
All 2,467 order orbits survived. Full filling enumeration hit my 145-second cutoff.
**Guess.** 2× for the stronger test. Cache by relative order and side mask and benchmark
the same sample, charging table construction. The weak test buys no order reduction.
**Proved.** A geometric way to fix H is to normalize a+b+c = 1 in L. Intersect the
closed coefficient triangle with L(w) ≥ 0 for every surface vertex w. Take the average
of the polygon vertices, then a generic infinitesimal tilt before shifting. Strict
support exists, so the average is interior. This choice uses metric data. Forcing
L close to a particular wall without checking support can cut the solid.
**Proved.** Grouping canonical pairs by second order keeps coverage. Assume the third per cube.
**Guess.** About 2× from the supplied 120-cube timing. Compare 24 matched n = 8 cubes
with separate runs under the same cap. Combined target 12× assumes multiplicative gains, still untested.

## Q4. Proof checklist
**Proved.** For a sufficient check, independently regenerate the base signs, masks, canonical orbit cover and cube
literals. Check the generator against the necessary conditions above, including the 256
local pictures and each lazy cut with its witnesses. For each representative certify
UNSAT of the audited CNF plus its assumption units with an independent LRAT checker.
The dumped CNF omits assumptions. Require full coverage including skipped contradictions,
no unresolved cubes and no solution blocks. A solver summary alone proves none of this.
