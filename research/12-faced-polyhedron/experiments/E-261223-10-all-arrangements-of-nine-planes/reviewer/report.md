# Nine faces

## Q1. Branch on the cells that can lower the Euler characteristic

[Checked by computation] The search in check.cpp kept exactly types 2063 and 2132 of 2,628. It took 4.632 s for eight planes, or
1.763 ms per type. It also kept one of 11 seven-plane types. Before testing infinity it found four colourings of type 123 and one
each of 2063 and 2132. Only the last two passed infinity. These counts use the order and fingerprint in arrangements.hpp.

[Checked by computation] On 1,024 samples from the raw nine-plane extension stream, none passed. The mean was 16.612 ms, median
15.469, 95th percentile 25.597 and maximum 45.665 ms. This beats 40 ms on average and misses a strict 40 ms limit. The sample can
include repeats. Times include building the cell tables and searching, excluding generating and sorting types.
Run `TMPDIR="$PWD" clang++ -O3 -std=c++17 check.cpp -o check`, then `./check` and `./check 1024`.
The latter uses mix(1234567+i) modulo the raw count.

[Proved] Lift to the unit sphere in four dimensions. Choose inward signs, up to simultaneous reversal of the lift and all signs.
This leaves 256 trials for nine planes. Call inward positive. For a selected chamber with positive set P, the closed cone given
by P lies in the solid after projection to the sphere. Indeed a generic straight segment in four dimensions from that chamber to
any point satisfying P strictly can only cross walls from minus to plus. It cannot leave through the boundary, or reach infinity
first, by compactness. Take limits for the closed cone. This also proves the rule for missing sign patterns in the sense that the
colouring extends to an increasing Boolean function on all patterns by taking the OR of the selected positive terms.

[Proved] Thus selecting P selects every chamber above P by inclusion. Rejecting P rejects all below. Fewer than four positives
leave a line through the origin in the cone, impossible in an open hemisphere. If all positives occur together, every piece
contains that point and the union is star-shaped. Skip this case since the required genus is positive. Two selected cones cannot
contain opposite rays. Test this with bit sets of the signed triple points satisfying each cone's weak inequalities. A nonzero
intersection of two such pointed cones, one negated, has an extreme ray at a triple.

[Proved] Give each chamber weight 1. At every open facet, line segment and triple point, charge respectively -1, +1 and -1 to the
incident chamber negative on all walls through that stratum. This chamber is the least of the incident chambers. The stratum is
interior exactly when that chamber is selected. Thus the sum of selected weights is minus the compactly supported Euler
characteristic of the interior, which is the Euler characteristic of the solid, 1-g, by duality or doubling. Since 3V=2E and E is
at least n(n-1)/2, the sum is at most -1 for eight and -2 for nine.

[Proved] Decide negative weights first. Prune when the current sum plus all remaining negative weights exceeds the limit, even if
some of those cells are already impossible. At equality after deciding the negatives, forbid every remaining positive weight.
Branch on the other cells as needed. To find incident chambers, look for complete sign cubes on one to three bits.
Indeed the cone fixing the other signs projects onto all orthants of those coordinates, hence contains zero in its projection.

[Proved] At a triple reject the pattern with all three two-plus cells in and all three one-plus cells out. This majority pattern
puts opposite quarters on each face. Of the 20 increasing functions of three bits, the others are constants, projections, two-bit
AND or OR, three-bit AND or OR, and permutations of x AND (y OR z) or its dual. Each has an allowed local picture.

[Proved] On each lifted plane keep a region as possible if its positive neighbour can be in and its negative neighbour can be
out. Both choices forced make it mandatory. Flood possible regions across shared sides. One component must contain every
mandatory region and touch every other plane. A plane has only 58 regions for n=9, fitting in one machine word. At a leaf require
connected nonempty complement too. On a sphere, with the local check above, this gives one disc by the Jordan curve theorem. On
every pair line require some segment with ++ in, -- out and the two mixed cells equal. These are precisely the one-in and
three-in edges. Finally give all vertex lifts of selected cells to Extender::possible as fixed signs of infinity. For real planes this
last test is necessary. A passing abstract extension still needs realization.

[Checked by computation] The weight bound with monotonicity and opposite-ray exclusion alone kept all 2,628 types. In the full
eight-plane run 4,188,865 branches reached the remaining-cell search, which visited only 7,875,851 nodes in total. The combined
checks did the pruning.

[Proved] In solids.cpp the 93 colours are coupled to 84 infinity signs, 93 lift choices, nine sides, 84 corner witnesses and
seven segment witnesses per line, even before lazy face cuts. Witness clauses are one-way. For example a chosen segment still
allows eight odd patterns before other constraints. Neither face connectivity nor the genus bound propagates initially.

[Guess] Many partial choices therefore survive until several colours are fixed, across many choices of lifts and witnesses. This
explains the weak pruning qualitatively. I did not profile the reported million conflicts.

## Q2. A test on five tetrahedra

[Proved] For generic planes the cone argument gives at most 56 pieces of at most eight planes. Take one per selected chamber. All
are bounded, and nine affine planes in general position have C(8,3)=56 bounded chambers. The all-positive case was excluded. This
leaves the small-cover question open.

[Proved] Instead enumerate the 1,024 intersection graphs of five closed tetrahedra. The nerve of a valid cover has first Betti
number g over the two-element field. Indeed all nonempty intersections are convex, the complement is connected so H2 vanishes,
and the solid has Euler characteristic 1-g. Thus a graph with e edges needs e-4-r >= 3, where r is the rank of the boundaries of
filled triangles. Even a lower bound on r suffices for rejection. Seven edges already force connectivity on five nodes.

[Proved] Three shared labels force an edge at the common tetrahedron vertex. For two labels i,j with no common owner, an exposed
edge requires two meeting owners A,B. No piece may use only labels in (A union B) minus i,j. At a generic point of the edge all
those inequalities are strict, so such a piece would bury it. Here A and B denote the sets of four labels.

[Proved] A graph edge makes the union of its two sets of inequalities feasible. A minimal infeasible set has four labels by Helly
and genericity. Its inward normals have a positive dependence by separation, as do the normals of each bounded tetrahedron. For
each pair of normals, colour the other seven by the sign of their determinant with the pair. Every such four-set must see both
colours after removing the pair. Try all colourings up to reversal, separately per pair. Discard a candidate obstruction if it
cannot pass together with the five tetrahedra on every pair. If every remaining obstruction in a union of supports is covered by
some graph edge, that union is feasible. Force the corresponding edge or triangle. Row-reduce the forced triangle boundaries.

[Checked by computation] `python3 -B nerve.py` rejected 495 of 975 systems and prints the 480 surviving zero-based indices in
systems.py order. This does not bound the minimum by five.

## Q3. Audit

[Proved] The claimed limit of nine copies per type is false. Nine bounds deletion choices only. For the alternating eight-plane
parent, cyclic shifts with wrapped signs reversed and reflection preserve the parent up to reorientation. They can act
nontrivially on the extension.

[Checked by computation] With all sorted parent signs positive, take the new triple signs positive only at 012. All 16 dihedral
images, normalized to start positive, were distinct outputs of Extender. Summing Extender::run over the 2,628 parents gave
88,132,665 extensions.

[Proved] README's forward direction works with a local reading of “one side”. The inward side is constant along the relative
interior of the polygon. Other parts of the solid may cross its plane. At a genuine trivalent corner the three edge lines are
distinct, hence the three planes meet transversely. Their intersections move continuously. Triangulate each polygon first. Small
moves preserve this finite embedded triangulation by separation of disjoint simplices and of disjoint directions in the links of
shared simplices. Thus generic perturbation is allowed. Infinity misses every closed selected cell, fixes consistent lifts and
satisfies the line sign rules. Each polygon gives a cycle through all neighbours, hence crosses every split. Joining two
components requires activating a neighbour of the first, or dropping an endpoint. The same holds for inactive regions. With both
parts connected in the projective plane, a non-disc active side contains a noncontractible loop, so even forbidding all its
supersets is safe. In I-14 the bounded pieces use the two wedge planes. They cannot contain the whole unbounded wedge.

[Proved] Matching a catalogue count certifies coverage only given valid outputs, invariance and the correct target count. A hash
is not an isomorphism proof. I-12 itself quotes two different nine-plane counts.

## Q4. One run with 60 core-hours

[Guess] Run the full arrangement search, starting with the two seed parents, without assuming the seed is necessary. Deduplicate
exactly. Use invariant plane colours to order labels, try tied orders, normalize all five ordered minors on the first five labels
to positive by sign choices and global sign, then orient each remaining plane against the first three. Keep the least full sign
string.

[Guess] At 9.28 million types the sample mean implies about 43 core-hours, leaving 17 for enumeration, deduplication and checking
survivors. The budget allows 23.3 ms per distinct type overall. Repeated types may bias the estimate. Log progress and keep
unresolved cases. Nine faces remain open.
