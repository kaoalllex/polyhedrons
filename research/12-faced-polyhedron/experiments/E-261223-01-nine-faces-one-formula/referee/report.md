Verdicts on SOUNDNESS.md (line numbers below). I found no counterexample or clause excluding a filled example.
Opening 3-11 — gap in the definition of S. Affine reduction correct for the filled body.
§1 — correct after filling. §2 — correct for the chosen subgroup. §3 — gap in the assignment.
§4 — correct with the assignment below for the two default runs. §5 — correct simultaneously.
§6 — error in test interpretation and gaps in supporting evidence.

Issues in decreasing severity
1. Lines 3-5,19,62,70-75. S=P itself is compact with boundary P. Then no open cell is
solid, so every adjacency disjunction fails under the stated assignment. The one-sidedness
argument also assumes filling. Define S as P together with the bounded complementary component.
P is connected by adjacency and separates space. Every affine symmetry preserves this filling
and conversely preserves its boundary. Full affine span ensures invertibility. Distinct planes
make faces intrinsic, hence vertices are permuted. A power fixes an affine basis. Average
an inner product over the finite cyclic linear action after translating a fixed point to zero.

2. PLAN.md:19,26-28 and evaluate.py:171-182. The stated negative control fails literally.
C2 accepts 49 wrong sets and rejects 867, C3 accepts 28 and rejects 875. OK requires only
one rejection among controls. Empty occupancy passes all clauses except adjacency (p).
The lazy cuts need only be necessary. Record the failed control and amend the criterion
explicitly before claiming plan compliance, e.g. require rejection of named forbidden links.
certify.sh:8-22 runs a prebuilt binary, inherits FIX/MAX, ignores checker status, skips tests
without PY and deletes proofs even on failure. FIX restricts signs. MAX may block valid
models (onesat.cpp:249-254). Rebuild, clear overrides and require a complete search
with zero solutions, VERIFIED, damaged-proof rejection and test success before cleanup.
Both logs show zero solutions, exit 20, VERIFIED and damaged-proof failure. Counts exclude
blocks and match unrestricted sign counts. Source SHA-256 matches.
Supply missing CONCLUSION.md and REVIEW.md (10,100) or remove unsupported references.
3. Line 99, evaluate.py:57-94 checks individual faces but misses disconnected boundaries.
controls.py gives a C2 tetrahedron in 0<=z<=2 plus a truncated one in 11<=z<=13.
Check connectivity of the face adjacency graph. Lines 179-180 compare only counts of
violations. Compare clause identities to missing pair orbits. This affects test evidence only.
Line 98 overstates uniqueness. onesat.cpp:250-254 blocks determinant assignments, potentially many
cell sets each. Say “2 and 8 sign assignments under this gauge, one sample per assignment.”
4. Lines 60-65 omit edge and conflate a Boolean with a sign. Use signed determinants for
products, zero as an omitted term, and same for equality of nonzero signs. Set edge(a,b,c,s)
to odd parity of the four adjacent octants on side s. Define active on every mask by XOR
with bit p toggled (p initially clear), even if exists is false. Only exists AND active
means face. At infinity use u=n_a cross n_p for chi(p,a,9,e), complement only off u.on.
Lines 186-188 vary all on bits, including parallel planes. Any existing matching cell
contains a ray, absent cells are false. Lines 135-138 require only a necessary direction.

5. Wording and derivation details
§1(b,c) closure permits point contacts. Two pairs force four faces on an open edge.
In (e) the two distinct endpoints exhaust the two possible heights. In (f) traverse the
reflected path backwards. The folded path avoids c and changes argument by a half turn,
even with returns to M. In (g,h) both crossings are distinct segment ends when F=5.
Any one shared X,sX edge suffices. Its endpoint is no crossing. The two exchanged rays
of the strict corner put exactly one mirror ray inside, even for a reflex corner.
§2:51-52 say “retain R”, since other symmetries can disappear. L2(b) moves the chart.
Use L1 openness on the R-space and multiply only the 206 remaining minors in C2.
An odd stabilizing swap forces each zero. forced.py witnesses nonvanishing of the product.
Its C3 axis (1,1,1) rotates to z. L3 needs just one prime-order subgroup of the proper part.
L0(i):38-40 needs “if” in place of “exactly when” (four members of one C5 orbit have
trivial stabilizer but vanish by L0(h)). This converse is unused.
§4:76-83 allow arbitrary masks in K. Lines 241-246 take one component, y in a distinct
largest active component when needed, and every outside one-bit flip except p before
canonicalization. Lines 256-260 sample only x. Paths can avoid crossings of lines.
A pointed region closure has a vertex. A single recession ray suffices at infinity.
A hole cut permits escape through any unbounded member of K, including unsampled masks.
Lines 123,169-173 transport p and q together, masks back by inverse, octants forward.
§5:89-94 specify positive 120 degrees (choose R or its inverse). The orbit determinant is
3 sqrt(3) c (a²+b²)/2. Lines 194-196 impose +, negative later evaluation, x>=y>=z
on later triples along n0 cross n1. Every binary triple sorts cyclically.
C2:199 gives minus then plus by 2c_l(t_k-t_l) and its reversed indices. Line 200 takes
positive even representatives along that same cross product. Swap later pairs independently.
Line 201 tests A_i = (t_i > height of 8) via plane 2 for i=0, otherwise 0. Turn over first
if >2 below, orient and sort. Exactly A2,A3 and A0=>A1 are required. Line 191 should cite §5.

Checks and output (C2 then C3)
forced.py zeros (0,1,8,9),(2,3,8,9),(4,5,8,9),(6,7,8,9) and none. OK.
Fresh 4s runs UNKNOWN, 4654/4610 lazy cuts. audit.py tested all 256 spherical links
against 40/30 local blocks. Exactly 96 pass. Up to signed axes and complement, occupied
octants are empty, singleton, adjacent pair, L of three, or coordinate half-cube
(2,16,24,48,6 masks). edges.py matched all 2132/1356 adjacency clauses.
gauge.py passed 500/500 exact configurations per group, 226 C2 flips. On 24/12 bounded
single cells all non-p clauses passed, including 41/7 active cases without a region.
controls.py disjoint valid True, empty valid False in both groups, zero non-p violations.
MAX=0 C2 seven and eight complete 2/8 (eight timed out at 20s then completed in 25.1s).
Unchecked were full nine-face reruns, LRAT replay, checker internals, original binaries,
run environment, sample realization certificates and the independent encoder.
