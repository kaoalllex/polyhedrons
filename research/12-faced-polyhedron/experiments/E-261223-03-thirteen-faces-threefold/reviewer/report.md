# Verdict

Do not use the 25-minute control to reject a modest speedup. It can detect a very large win.
The biggest surprise is that **(6,1,1,1) alone covers every nine-face solid up to a projective change of chart**.
A sound, certified exclusion there would settle nine faces. Running all six partitions for coverage wastes time.
I would test the exposed vertex constraint in C1 first. For a small restricted search, try (3,2,2,2).
The C3 sign reduction passes. The optional corner ordering can silently remove configurations.
No run here establishes a new solid or a new impossibility theorem.

## A1 — fails as a reliable decision at this budget

Demand **7 independent verified hits in 200 core-minutes** including direct hits, fitting, checks and timeouts.
Assume comparable fixed exposures and independent Poisson arrivals. Under equal rates, conditional on the total,
the hybrid count is binomial with p = 200/530. Against 3 historical hits the one-sided tail is 0.03976 at 7
and 0.07622 at 6. The conditional test has size at most 5%. The observed tail is no guarantee for a selected baseline.
Treating 3/330 as known would give 5 hits at 0.03774, but the two-sample tail there is 0.14062.
With the old count held at 3 and true baseline 1/110, a real doubling clears 7 only 7.63% of the time.
Even repeating both arms at those exposures gives just 12.95% power for the exact test. An unsuccessful pilot is inconclusive.
If scoring **only extra rescues** against 100 displaced annealing minutes, the analogous threshold is 5
(tail 0.02006, at 4 it is 0.05557). This assumes the remaining annealing keeps its rate and no double counting.

Use independent random seeds with separate pools. Count one first verified hit per independent root, including its restarts.
Shared pool selection couples roots, so retain independent worker blocks for inference. Repeated maps from independent
runs count for time to any solid. Neither every eighth record nor new cells, fits or K values reset independence.
an19.cpp:27,43 saves lineage improvements and shares the pool. The 108 models and 72 fits in stage2.log:19 count once.
Log root IDs and actual CPU split. At 0.87 s, 100 formula minutes buy at most about 6,900 calls before fitting.
I used the supplied 330 minutes. I did not verify comparable throughput or a prespecified historical sample.

## A2 — unresolved for yield, fails as a complete one-flip neighbourhood

around.py:64–85 divides volume by the largest triple volume. This is the least distance of one normalized row
to the span of the other three. It allows moving infinity and ignores the coupled motion of rotated copies.
On the two saved C3 near-misses I tested all 339 single-orbit reversals against every three-term GP relation.
Of 18 and 12 admissible reversals, K=24 contains 12 and 5. One missed reversal ranks 336. Realizability is unresolved.
I tried keeping every such reversal and filling to 24 by distance. Both lists gave zero models on both records
(old 2.3/2.3 s, new 2.3/2.8 s). This buys one-step coverage but can lose joint moves. I would keep the old default.
Cheapest useful comparison on held-out successful roots is the largest rank among all flips to each known target,
then the fraction recovering at least one target at equal CPU. Eight flips on one selected hit cannot calibrate K.
Skip smaller nested K after a completed negative at larger K on the same signs and group. An open run gives no such cut.
Also audit the actual free count. A non-forced orbit entirely below the raw cutoff at around.py:81,91 stays free outside K.

## B1 — holds for generic leading terms, fails for unrestricted scales

Subtract one row per repeated bundle. For a pair take its first nonzero difference direction, for a triple
the first nonzero wedge of two differences. If the resulting determinant with the limiting singleton rows is
nonzero, replacing any singleton by a sibling preserves sign. This works at unequal and nested scales too.
The 2+2 and 4 cases have no singleton to replace. Free signs still need realizability.
If the leading coefficient vanishes, a smaller displacement of a singleton can decide the sign.
In the basis e0,...,e3 take X=e0, X'=e0+t e1+t^3 e3, Y±=e1±t e3, Z=e2.
Then [X X' Y± Z] = t^3 ∓ t^2. At t=0.1 I got −90 and 110 after positive row scaling.
Generic higher-order changes preserve the split. Line 46 of bundle_formula.cpp identifies these opposite signs.
This excludes that labelled arrangement. I have no S1 witness for that split. See B3 for other representations.

## B2 — holds for the base and limit, fails with unrestricted use of order

Expanding w gives +,+,−,+,− in the order of base_signs.py:4. The three-cycle is even.
With bundle-preserving permutations, replacing singletons before sorting commutes with rotation up to replacing
the new singleton representatives again. A stabilizer acts on the four slots with order dividing three,
so its parity is even. The opposite-sign tie at bundle_formula.cpp:50–53 cannot occur.
I compared the actual chi literals against integer determinants of equivariant planes, one example per size.
All 4 × 1,001 were nonzero and consistent. Free counts for fixed sizes 1,4,7,10 were 89,68,131,324.
Use G 13 with GROUP containing identity and both turns. The C3 shortcut rejects 13 before reading GROUP (151–153).
The fixed bundle has one fixed sheet and the rest in triples. Two fixed face planes would be parallel.

With equal indices transported around bundles 1,2,3, lines 7–13 of base_signs.py compare orders at
different corners. My (1,4,4,4) example required index orders 3120, 3012, 3120 (zero based).
No common relabelling sorts those. The 89 unknowns fell to 77 instead of 83 for one legitimate four-sheet sort.
This is a loss of plane configurations. Whether an S1 witness is lost is unresolved. Omit order or sort only
one moving bundle and transport that labelling. Leave the fixed bundle unsorted with a prescribed permutation.
Without GROUP use NOGAUGE=1 to avoid the unrelated constraints at lines 202–216. Leave OUTWARD unset.

## B3 — fails in general, unresolved for the other target partitions

Pick a uniquely exposed vertex v of the convex hull, after a small generic perturbation of the planes if needed.
Its three incident planes give independent affine coordinates x_i vanishing at v. Scale them so a strictly
supporting functional is h = sum x_i, positive elsewhere on the solid. A generic support has no zero coefficient.
The invertible projective map into barycentric coordinates is
    (L0,L1,L2,L3) = (t,x1,x2,x3)/(t+h),  t > 0.
The denominator stays positive on the whole solid. Segments, incidence, embedding and simple faces survive.
The incident planes become L_i=0. Every other plane a+b·x=0 has a ≠ 0 and becomes
    L0 + t (b/a)·(L1,L2,L3) = 0.
This is exactly (n−3,1,1,1). Generic plane and support choices avoid accidental ties. There are no nontrivial
singleton substitutions outside the four-distinct case here. The argument need not preserve a prescribed rotation.
I checked the 11-face witness with h given by (11,17,29) translated to vertex (1,5,7), t=10^-6.
All 550 vertex-plane tests agreed exactly. The largest displacement coefficient was below 3.63 × 10^-8.
Thus even the generic one-scale class contains odd solids. A transverse segment from outside to the central
cell gives the same visible parity on each facet, odd if that cell is full. Total bundle size need not equal
visible count. The last paragraph of even-number-of-faces.md uses its particular W rule and connectivity.

## B4 — holds for nine, unresolved for a general C3 exclusion

Start with nine. Ordered sign counts for 3222, 3321, 4221, 5211, 4311, 6111 were 46,58,70,110,84,170.
Only the last is needed for full coverage by B3. Its size explains why a complete search could still be costly.
For C3 I tried all four sizes for 8 s each. All stayed open. Even 4333 had 284,256 initial clauses versus
40,047 for 3222. A negative there would cover only the stated symmetric limit class.
For a theorem audit the extra and lazy clauses and certify UNSAT. The prototype disclaims certification at line 1.
Lines 267–271 block sign vectors only. The 12 at eight faces count sign patterns. Other cell choices can be skipped.

## C1 — holds for coverage, unresolved for speed at nine

Use B3 with the exposed vertex forced. Its local cone is one octant since the support is strict along every
incident edge and a larger union would contain opposite rays. Choose the three positive directions inward.
Every other sheet is positive at v. With singleton planes last, set only mask 511 solid among the eight
masks in checks/apex9.cells. Use CELLS with 6111 and order. The seven-face analogue cut first-model conflicts
from 64,329 to 13,283 (2.9 to 0.6 s). Seeds 1–3 repeated identical traces. Nine stayed open at 10 s.
Drop the speed claim if matched short branches at nine close no faster with this constraint.

## C2 — fails for small repairs on the two records

Drop C3 on both cells and signs, release all 72 individual signs in the closest 24 orbits and bound changed
cell bits relative to the near-miss. This permits asymmetric repairs while keeping the cell search local.
Both were UNSAT through radius 12 (4.2 and 15.2 s), also through 20 with signs fixed. Stop this small-radius tactic.
Unbounded repairs stayed open at 12 s with 72 signs free. The radius-zero control accepted the first b8.sol model.

## Checks

Local CaDiCaL build, supplied diff checked, b8.sol reproduced byte for byte in 15.8 s. At seven faces 2221
and 3211 finished negative, 4111 gave 361 sign models before 35 s. All negatives here are solver results only.
I summed the binomial and Poisson tails directly. checks/ contains the probes, instances and local variants.
