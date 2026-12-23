Decision for nine planes

A and B are both impossible. All four searches were exhaustive, with no genus bound.
CaDiCaL 3.0.1 results, including the incremental calls (CPU seconds from clock).
Run                   Result      seconds     conflicts    lazy clauses
A                     UNSAT       46.6101       433800       15092
B                     UNSAT      212.443       1663171       25677
A omit one orbit      UNSAT       93.1418       785789       20683
B omit one orbit      UNSAT      987.175       6209047       50581

Representation and symmetry
Use the permitted generic perturbation. Fill the bounded side of the surface.
Write h_i=(u_i,1,-t_i) with u_i a horizontal two-vector and W=(0,0,0,1).
Genericity lets us divide by each nonzero z coefficient.
Each orbit has a common axial height t. Its up bit says the h-positive side is
exterior locally, constant by orientation of the connected planar face.
Order free orbits by increasing t and index cyclically by the given rotation.
Use one variable per rotational orbit of oriented minors (with permutation sign),
local octants and vertices. All minors are nonzero except (i,Ri,H,W) in B,
where H is the fixed plane. These vanish by antisymmetry under the half-turn.
For each common pair ab and four other indices cdef, the products
[abcd][abef], -[abce][abdf], [abcf][abde] sum to zero. Forbid all assignments
with nonzero terms present and all of one sign. Brackets mean row determinants.
Reflect z if needed to make H up. Without H forbid both extreme orbits down,
since z reflection reverses their order and flips both bits.
A has [i,Ri,R²i,W]>0 by counterclockwise rotation. Replacing W by j multiplies
this minor by t_i-t_j. Use the lexicographically least list of signs
[u,Ru,R^p v,W] for (u,v)=(0,3),(3,0),(0,6),(6,0), p=0,1,2, negative first.
All nine shifts of the last two orbits and their reflected copies are available.
A vertical mirror reverses cyclic labels and determinant signs, preserving up.
In B let I=Ri, J=Rj for first representatives i,j in increasing height order.
x=sign[i,I,j,J]=sign cross(u_i,u_j) by expansion. Choose the member of each
later pair giving x positive against pair 0. Make x positive for pairs 1,2 by
a vertical mirror followed by swapping all pairs except 0 if necessary.
Expansion gives sign[i,I,j,W]=-x, sign[i,j,H,W]=x and sign[i,I,j,H]=x
times sign(t_H-t_i). Encode the latter height comparisons as a prefix.
Swapping representatives reverses their horizontal vectors. No H terms for n=8.

Local constraints and disc test
At each finite triple store eight occupancy bits. Moving across a face toward
its exterior cannot increase occupancy. Forbid any occupied Hamming ball of
radius one as the exact pattern, since this would give six incident edge rays.
On line ij directed by the cross product of normals, the crossing derivative
at k has sign [ijkW]. The value of l there is [ijkl]/[ijkW]. Hence k precedes l
iff -[ijkl][ijkW][ijlW] is positive. Impose transitivity. A successor must
be later and compare identically with every third entry. Require a successor
and predecessor whenever such entries exist. Thus consecutive four-sector
states agree and infinite end states are empty, as compactness requires.
These sectors suffice since arrangement cells are pointed, their vertices
connected by edges and every unbounded cell has an unbounded edge.
In a monotone four-sector pattern a sum of two gives one flat face, and a
sum of one or three gives a crease. At a trivalent corner the three distinct
face pairs each supply one ray, so each line toggles edge activity there.
Conversely a toggle requires a vertex. Require starts, ends and at least two
endpoints per required line. On each face, link two other labels at every
vertex. Each bipartition separating required labels must have a link across
it since the polygon visits them in one walk. In the relaxed runs at most one
freely selected pair orbit is exempt, including in these partition clauses.
For each face join successive toggles in pairs. Require a nonempty graph.
For multiple cycles, forbid retaining one cycle together with a chosen vertex
outside it. Keep its vertices and all successive elementary segments along
its edges by their successor and active-edge literals. These force the same
cycle, since no intermediate point with both rays active can be a vertex.
A simple disc has one boundary cycle. These cuts apply across order types.

Controls
check.py uses integer minors, rational ordering and sign vectors of cells.
It checks genericity, equal occupancy for identical cells, empty rays, local
patterns, single simple boundary cycles, connectedness and incidence counts.
One planar cycle bounds a disc by compactness. Coordinates in m7.xyz and m8.xyz
give successive u pairs then heights (H last). m7 and m8 give signs and octants.
For 7 use u=(1,7),(-2,1),(-6,0), t=(-4,1,5,-1), up=0000111.
For 8 use u=(-5,3),(-2,1),(-1,-2),(-3,-4), t=(-3,-1,1,3), up=00110011.
Both exact realizations passed, including every pair and a pinned SAT replay.
n=7 gave (V,E,g)=(14,21,1), n=8 gave (24,36,3). No labelled enumeration.
controls.py intersects inward halfspaces, replacing the second orbit's
intersection by a union for the nonconvex tests. Nonconvexity was witnessed
by occupied points outside the inward halfspace of a face. A uses y/sqrt(3)
as second coordinate for exact rotations. All four gave (14,21,0).
Missing pairs in convex/nonconvex order were A 15/15 and B 15/16.
Pinning every minor, up and octant bit and removing only pair requirements
and their partition consequences gave SAT. verify.py checks the returned
bits and solve.cpp evaluates every retained clause including logged cuts.

Reproduce with sh build.sh then ./solve 9 R MODE - NAME.cuts > NAME.model
2> NAME.stats (one command per row, R=3,2,3,2 and MODE=0,0,-3,-3 with
NAME=A,B,Ad,Bd respectively). Run python3 -B verify.py for the controls.
Omitting any one pair and all its images still gives impossibility.
The decision uses necessity only. No independent UNSAT proof trace was checked.
