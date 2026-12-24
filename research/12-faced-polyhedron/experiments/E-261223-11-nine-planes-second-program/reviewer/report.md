# Referee report on nine faces

[Proved] I use “proved” for deductions from the stated assumptions or the source as written.
[Checked by computation] I found no missing range or surviving set in the saved nine-plane runs.

1. ERROR — §4, “Every set ... is recorded” and “After that”.
   [Proved] In second.cpp:166–175,284–287 a complete surviving set increments viable. Only the first set
   passing horizon is saved. In the main search success stops that arrangement. A failed set leaves only a count.
   In solids9.cpp:19–21 every leaf is emitted with its test results, even on failure. Testing precedes output.
   [Checked by computation] On eight planes, type 123 gave program 2 four leaves and zero passes.
   For nine, all 928 main records of program 1 have empty solutions and all 928 of program 2 have
   before_infinity = 0. The latter is absent from the checks in run_all.py check.
   [Proved] Report these two different measures. With the drivers as written, even one call of the later
   tests on main data would leave an entry or a positive count. Thus no early success cut off a branch.
   Restrict “never reached” to the main search. Both programs use infinity on controls.

2. GAP — §4, “So no set is lost”, especially the two rows on corners.
   [Proved] search.hpp:74–78 marks even corners outside the known solid. For each line the actual positive
   half of the infinity test is one of the remaining seven-corner windows. A corner in every window has
   positive infinity sign, so it constrains its other two lines too. Its opposite cannot touch the solid.
   Add this induction. Lemma 5(d) read as a separate span bound on each line omits the common sign at a corner.
   [Proved] second.cpp:218–248 excludes every cell w with −v in D(w) for any arrangement corner v in D(c),
   even when w does not touch −v. Its positive planes just have to avoid the strictly positive signs at v.
   State this stronger rule. If both cells were solid, both closed cones would lie in K by Lemma 4, violating 5.
   [Proved] The opposite lift also changes the chart from h₉ to −h₉. Pair the cells by negation and reverse
   every inward sign. This preserves all tests. Say 256 choices before Lemma 6, then 256 − 186/2 = 163.

3. GAP — Fact 3, “because their normal forms are different”.
   [Proved] The counting argument needs an invariant form and the exact stabilizer size, also for abstract maps.
   Explain shared_check.cpp:63–99. For each ordered a,b put y(i,j) = x(a,b,i,j). Flip the remaining labels
   to make y(r,i) positive for a chosen first label r. A directed triangle among the others would make all
   three products in the relation with r equal. Thus y orders them. To start elsewhere move a prefix to
   the end and flip that prefix. Reversing the overall sign reverses the order up to rotation.
   Hence the starts and directions tried are invariant under the allowed changes. The binary rows encode
   four label flips and the overall sign. Setting independent coordinates positive fixes all dependent changes.
   Equal normalized strings give an equivalence. Symmetries act freely and transitively on the orders
   giving the best string, so their number is exactly the count used in the division.
   [Proved] Define e as extensions of one fixed signed representative with the new label fixed. Comparing
   four-sets differing in one label forces all old flips equal, hence no global minus. Only the common sign
   of the new minors remains free. This proves e/2. Orbit sizes give n!/s. At five the five signs can all be fixed.
   Extensions tries both values, forces only the third term opposite two equal terms, restores the trail,
   and checks relations with the new label in the fixed pair at the leaf. These exhaust the new relations.

4. ERROR — “Check it yourself”, “The whole search runs for hours”.
   [Proved] Both runners build done from tracked results in all shards. In a fresh checkout the given launches
   skip the saved work. Each check reads old records. After the preceding cd the launcher path is also wrong.
   Give separate instructions for auditing and replay. For replay use a disposable clean checkout, move both
   experiments' results aside there, start from the root on macOS with caffeinate and wait for completion.
   Specify the little-endian list format and 64-bit long. Check before_infinity explicitly.

5. ERROR — Fact 3, “ALL RIGHT” as a stand-alone check.
   [Checked by computation] Running the compiled shared_check on /dev/null with 0 workers printed
   “0 entries ... wanted 0” then “ALL RIGHT” and returned 0.
   [Proved] Lines 141–166,186 allow both sums to stay zero. atoi also accepts invalid text as zero.
   Require a positive worker count, successful seeks and exact file length. Integer division ignores a partial
   trailing record. The two unused high bits are ignored too. Check the recorded digest for file identity.
   [Checked by computation] This does not explain the published run. My seven-worker replay on the supplied
   file gave 9,276,595 entries, 8,913 with symmetry, zero broken relations, duplicates or cell mismatches.
   Both sums were 3,364,657,490,880. The log shows four specific fault injections failing as expected.

6. GAP — Lemmas 1, 6 and 7, “so it has five terms”, “star-shaped”, “1 − g”.
   [Proved] Above five terms another independent dependence lets one vary the positive coefficients until
   one vanishes, keeping the others nonnegative. Add this upper bound. In Lemma 6 choose x in the affine
   chart after proving c solid. Take limits from solid cell interiors to cover the boundary too.
   Give the Euler identity once. Doubling S along its boundary gives a closed three-manifold with Euler
   characteristic zero, so 2χ(S) = χ(∂S). Contractibility then forces g = 0. This also supplies Lemma 7.

7. WORDING — both READMEs, “all ... arrangements”, “every way”, and the opening “No arrangement carries”.
   [Proved] The count is of abstract sign types in general position up to the stated changes. It omits
   degeneracies and the choice of affine chart. Say that every solid reduces to one of these types by §1.
   Lead with what the searches found and keep nonexistence conditional. In proofs/README distinguish
   UNSAT-SOLVER, a solver outcome without a checked proof in SPEC §4, from the evidence labels in §5.
   Keep the disclaimer about a theorem. In §6 “would need one for each” overlooks a verified search algorithm.

8. WORDING — “different authors”, “share only”, “It has not read this text”.
   [Checked by computation] The original check.cpp and search.hpp first appear together in 5e11c7ac.
   The short-read repair in a3f03e19 left search.hpp unchanged. The later second.cpp adapts check.cpp,
   adding control options, a reader and output. The first experiment credits its Euler rule to the reviewer.
   [Proved] Attribute the search ideas and the later driver separately. Cite the plan for the reported order
   of access. The programs also share controls, checksum code and list handling. The independent enumeration
   and the test of dependencies on five planes call no search routine. Only the comparison side uses
   OM and Cells through shared_cells. It compares all 512 membership bits, exactly what both searches use.
   Date the earlier review and update the “not yet” in proofs/README before publication.

9. WORDING — §5, “180 solutions”, “37,200 times”, “Nothing was skipped”.
   [Checked by computation] Both control replays matched all 40 expected counts, total 180. Program 1 did
   37,120 individual checks plus 80 on two seed chunks. Program 2 did 4,640, including the pilot in 85c7f9a7.
   The manifests sum to 58.000 and 45.284 worker-hours. The latter excludes the pilot's 185.4 seconds.
   [Proved] Call these passing cell sets. A sign extension alone cannot establish geometric realization.
   Describe the pilot and seeds. Checksums support input coverage only.

## Other checks and limits

[Proved] For a simple polygonal cell structure, trivalence, Euler and the perturbation argument work with
repeated edges between a pair. Lemma 2 uses a surjective projection and separation. In Lemmas 4–5 a generic
short arc cannot exit at infinity since the closed lift stays strictly above it. Approximation from c gives D(c).
In Lemma 8 both open sides of the disc boundary on the sphere admit paths avoiding corners, even for a
nonconvex face. Lemma 9 needs just one open subsegment and allows one or three solid quarters. In Lemma 10
two opposite sectors fit neither a face interior nor an edge nor a polygon vertex. No solid vertex is presumed.
[Proved] Both Euler bounds are lower bounds. A positive inclusion or negative omission costs its magnitude.
Program 2 can retain blocked negative weights, which only lowers the bound. Once it branches on the
remaining cells all negative weights have been decided. It forces positive cells out at equality only then.
Program 1 drops components that miss a required pair or cannot reach a forced wall. Equality across dropped
walls follows from Lemma 8. Each surviving edge option specifies two walls. Forcing both fixes three
quarters and monotonicity fixes the fourth, for either edge shape. These steps preserve every real witness.

[Checked by computation] count.py enumerated named assignments modulo flips and global sign directly and
tried all permutations. R(6) = 60 and R(7) = 27,240 with 1 and 11 types. records.py matched the published
SHA-256 and every chunk sum, size and range, including the separate seeds. Both main lists end at 9,276,595.
Both searches passed type 3 at seven and 2063, 2132 at eight. witnesses.py and witnesses.cpp recovered
the saved 35-pair and ten-face cell sets up to negation, one match among two and sixteen passes respectively.
[Checked by computation] I did not repeat either full solid search, regenerate the nine-plane list, rerun
the four injected faults, verify the external papers or audit the symmetry proof. I cannot authenticate
model identity, prior access, human readership or the exact executables used at every restart from these records.

ACCEPT AFTER THE REPAIRS
