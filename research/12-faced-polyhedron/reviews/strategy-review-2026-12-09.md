# Strategy review, 9 December 2026 | Draft for owner discussion

## Owner digest

1. A November release by fransys-code supplies two rational, embedded, cubic 12-face surfaces of genus 11. Both passed our all-pairs checker. Credit for the constructions belongs to the source. [Pinned release](https://github.com/fransys-code/face-neighborly-polyhedra/tree/6f45447a02a507fc4e6eed9f16e15f21877fcb28)
2. Each has 96 edges and all 66 face adjacencies. The strict target S0 requires 66 edges and genus 6. Its existence remains open here.
3. Both examples have faces of different sizes. Retire the equivelarity argument against (8,4) and the 0.40 existence forecast for relaxed twelve faces.
4. Keep the approved pause on the tested (8,4) slices. Propose **one constructive target, S1 at (12,10)**. It would lower the excess number of edges from 30 to 24.
5. The first lab item is to register the published controls and recover a genus-11 surface from its planes without supplying its faces. Our previous eight-plane limit of three edge runs per pair would discard both positives.
6. Only after recovery, try six neighbouring arrangements at exactly 90 edges with unrestricted cell variables. Each comes from a rational translation of a single plane through one triple point.
7. Counting the neighbouring arrangements took seconds. The cost and power of the search inside each arrangement remain unmeasured. Budget at most one short laptop job, with a timed pilot and no night.
8. The author's reported lower-genus searches make an unrestricted repeat on the original planes a poor first discovery test. Their search inventory and exact symmetry restrictions need comparison.
9. The owner's Riemann example checks out. Stepanov's 1969 method inspired Alpöge's use of iterated theta lifts. For our problem the quantity worth controlling is the number of excess edge intervals.
10. Owner decision requested after cross-review: accept the new target and its capped tree, or keep the constructive queue paused. No pending question from the last handover.

## Evidence since the previous review

The only new lab conclusion was [E-261202-01](../experiments/E-261202-01-8-4-symmetric-slices/CONCLUSION.md). EXACT family counts 112 and 201, coverage PROVED-1, all 313 plain formulas UNSAT-SOLVER. The six fixed arrangements were INFEASIBLE in the registered cell model at 42 or more edges and positive at 36. Cost 0.08 core-h. Free-C2 and asymmetric maps were outside the pass. The stopping decision stands. [Previous approved review](strategy-review-2026-12-02-final.md)

**Published controls.** Git commit 6f45447a02a507fc4e6eed9f16e15f21877fcb28 is dated 19 November. The following are review-session rational checks. The project's formal EXACT label awaits registration and replay through verify_all. The upstream author's novelty and coverage claims remain CLAIMED. [P1 data](https://github.com/fransys-code/face-neighborly-polyhedra/blob/6f45447a02a507fc4e6eed9f16e15f21877fcb28/results/P1.json) · [P2 data](https://github.com/fransys-code/face-neighborly-polyhedra/blob/6f45447a02a507fc4e6eed9f16e15f21877fcb28/results/P2.json)

| Source | SHA-256 of original bytes | Pairs sharing 1 / 2 / 3 / 4 edges | Sides per face, four of each |
|---|---|---|---|
| P1 | c84bb82f1d539be7ebefba02d378384ec01d11f61adcb530d4e74f909e220636 | 44 / 16 / 4 / 2 | 14, 15, 19 |
| P2 | 7d1900d70a38bdfe4ddd920dd5d8c625f19b5d09ab219d6756e400f9a40e863b | 48 / 12 / 0 / 6 | 13, 15, 20 |

Import rule: convert each integer plane (a,b,c,d) to (a,b,c,−d) for our equation. In each original cyclic face walk replace every consecutive vertex pair, including the closing pair, by the index of the other face carrying that unordered edge. Keep repetitions. Every rational vertex satisfied precisely its three published planes. Full output of verify_candidate.py FILE --all-pairs was identical for P1 and P2, run separately:

```text
0 {"all_pairs_adjacent": true, "V_E_F_chi": [64, 96, 12, -20], "points_distinct": true, "simple_faces": 12, "nonsimple_faces": [], "edges_consistent": true, "bad_pairs": [], "EMBEDDED": true, "single_adjacency": false, "target": "all-pairs", "PASS": true}
1 record(s), target all-pairs: 1 PASS, 0 fail
```

A separate rational implementation triangulated each boundary into 168 triangles, checked orientation, all vertex links and all 66 pairwise intersections against the prescribed intervals. On the original integer rows the minimum absolute determinants over all 220 triples of normals and 495 quadruples of full rows were (3,2) and (22,20) respectively. No vertex coincidences or collapsed edges. Integer input makes both rounding scales identical. This is separate code verification by an AI agent. External human review and priority remain open.

## Literature window, 9 June through 9 December 2026

Searches covered English and French terms for face-neighbourliness, all-pairs toroids and genus reduction, then primary papers on map classification, hyperplane arrangements, mutations, realization spaces and the cited number-theory result. This is a targeted international scan. Index coverage, especially for constructions deposited only as data or code, is incomplete.

* **Direct construction (September, CLAIMED externally).** Mizhaev supplied integer coordinates. Röst and Vígh used two orbits of planes under three coordinate half-turns. They found a different eight-face map with the same counts and pair histogram. Thus histograms can screen candidates, but deduplication needs the map or the full arrangement. The November P1/P2 data use three such orbits. This is an actual transfer of the earlier construction principle. [Mizhaev](https://arxiv.org/abs/2609.17700) · [Röst and Vígh](https://arxiv.org/abs/2609.32998)
* **Classification (November, CLAIMED).** Mizhaev combined triple incidence, matchings, oriented-matroid constraints and proof checking to classify cubic eight- and nine-face surfaces through genus three. This validates using a smaller complete classification for discovery controls and supplies no genus-four or 12-face exclusion. The older vertex-neighbourly obstruction concerns a different realization problem. [Theorem 1](https://arxiv.org/html/2611.28066v1) · [Schewe](https://www.research.ed.ac.uk/en/publications/nonrealizable-minimal-vertex-triangulations-of-surfaces-showing-n/)
* **Arrangement search (November, CLAIMED for search scope).** The release describes SAT on bounded cells, D2 symmetry, grouping by determinant signs, nested P1/P2-type solids differing by eight cells, and 175 nearby successful types with a reported lower-genus exclusion. Search code and a per-type coverage manifest are absent from this release. The coordinate files suffice for the positive checks above. Check overlap before paying for any repeat. [Source and method](https://github.com/fransys-code/face-neighborly-polyhedra/tree/6f45447a02a507fc4e6eed9f16e15f21877fcb28)
* **Neighbouring mathematics (October–November, CLAIMED).** The October mutation-distance paper builds on wiring diagrams and braid moves, with hardness in rank three. It supplies no rank-four shortcut or lower bound for our six units. Kuhrs and Lisitsyn identify uniform oriented-matroid realization regions via Plücker boundaries. Their full-boundary small-n result is rank three. We can already cross explicit rank-four determinant walls with rational coordinates. Neither paper currently earns a solver project. [Mutation distance](https://arxiv.org/abs/2610.03808) · [Positive geometry](https://arxiv.org/abs/2611.32956)
* **The historical analogy (November, CLAIMED externally).** Stepanov used high-order vanishing in an auxiliary-function method over finite fields. Alpöge identifies iterated theta lifts as the mechanism playing the role of multiplicity in his argument. On 21 November Lean FRO and Mathlib reported checking both the proof and its agreement with Mathlib's RH statement. This suggests looking for a quantity one can control under an operation. It supplies no implication between zeta zeros and polygon edges. [Stepanov, 1969](https://www.mathnet.ru/eng/im2197) · [Alpöge's account, p. 1](https://alpo.ge/remark.pdf) · [Verification statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)

## Proposed queue and week plan

**Single first item, then one conditional discovery item.** Register source attribution and CC BY 4.0 with the two byte hashes, convert once, and add the two external S1 controls to the exact replay on final approval. Keep the positive history separate from project discoveries. The twelve-face existence row becomes witnessed for genus 11. The scientific question for the next lab is whether a different arrangement supports genus 10. Run only after an approved ROADMAP row, committed PLAN and the owner's one-line job permission. Eight shards across splittable work, one worker per unit, at most eight cores and 10 min wall including startup, 0.25 core-h in total.

| Priority | Hypothesis, test and decision | Budget, stop and lab |
|---|---|---|
| 1. Control and price | Reuse unchanged R1 and eight-face controls. At 12 faces validate imported P1/P2 as planted cell selections, including a deliberately broken selection rejected. Separately require unaided discovery of an all-pairs E=96 surface on each parent arrangement, with face walks and cell hints withheld. Reuse an existing model if it faithfully supports five runs. | One prep session. Cap discovery at 90 s per parent. Any import, model or discovery failure stops the target job and identifies the failing control. Opus high / Codex gpt-6-astra high, because an accidental multiplicity or symmetry constraint invalidates the search. |
| 2. Explore, six single-wall neighbours | Commit the representatives, check their exact signs, and match the arrangement builder’s line orders to exact rational sorting before pricing. Decide E=90 with unrestricted solids and every pair present. First price one predeclared representative from each parent at 60 s. Proceed to the remaining four only if both complete, costs including controls fit and the published negative scope does not already cover them. If coverage is uncertain, record it as such. | Up to 60 s per unit within the common cap. A surface goes immediately to candidate-check. INFEASIBLE on all six parks this family at model scope. A timeout is unresolved. Stop on the first accepted surface or the cap. Sonnet medium / Codex gpt-6.1-sol medium, Opus high / Codex gpt-6-astra high for a candidate. |
| 3. Reserve, Euler characteristic of a cell attachment | A small connected cell change could remove a handle while preserving all adjacencies. Enumerate attachment complexes touching the changed wall on a positive control and require the predicted genus change to match a direct boundary recount. | At most one future theory session. Only reconsider if it gives a strictly cheaper search with a measured positive control. |
| 4. Reserve, eight-plane deletions | Extend I-261116-06 to delete four planes from a verified genus-11 parent. Each parent has 495 labelled restrictions before deduplication. Re-select the entire solid. Test unaided recovery at (8,3) before asking for (8,4). | One future pricing session, contingent on an owner return to (8,4). No control hit ends the proposal. |
| 5. Park, free-C2 (8,4) census | Recover the 790 genus-three control codes and price a genus-four projection. | Unpriced beyond a prep session. Only reconsider on an explicit return to eight faces and a budget smaller than competing constructive routes. |
| 6. Park, S0 and O5 | Strict 12 faces requires zero excess. Nine faces needs a controlled transfer across O5. Neither requirement follows from a genus-11 witness. | No compute. A named structural transfer or owner decision returns these to the lead. |

Items 1–2 form the entire proposed week. If a changed model alters a lower-rung control, rerun only that affected check. A lab success needs --all-pairs PASS with (V,E,F,chi)=(60,90,12,−18), multiplicity counts and candidate-check. The reported search for lower genus in other arrangements stays CLAIMED. No discovery probability is inferred from two selected positive parents.

## Three proposals and their mathematical basis

**1. Translate through one wall (explore).** Fix the normals and eleven planes. For the twelfth plane n·x=d, the critical offsets are n·v for the 165 intersections v of triples among the fixed planes. Sort the distinct rational offsets. Move past the nearest critical value on either side to the midpoint of the next open interval (or one unit beyond an extreme). The normals stay fixed. Only the quadruples at the crossed value change determinant sign. Signs of the normals' triple determinants also specify the chart at infinity. This prices a realizable affine neighbourhood without random sampling or an oriented-matroid realization oracle (PROVED-1).

Review-session price check on the pinned data: for each parent all 24 directed translations cross a unique quadruple. They give 12 different flipped labelled quadruples, in three orbits under the three half-turns. To reproduce, intersect triples by Cramer's rule, index planes from zero in file order, and take the lexicographically least sorted four indices under the four actions (x,y,z) → (sx,ty,stz), s,t ∈ {−1,1}. P1 representatives: (0,1,4,8), (0,4,8,11), (0,5,6,7). P2: (0,1,2,9), (0,1,4,8), (0,7,10,11). A small move within the original sign region would present the solver with the same combinatorial problem. Crossing this wall changes one sign while retaining the other 494. The six units retain parent identity. Further isomorphisms are possible. Exact sign-change verification is required when the lab builds each unit. This is a price for six inputs, with solver time still unknown.

**2. Count the cost of a handle.** For cubic all-pairs surfaces at F=12 let x be the sum of (multiplicity−1) over 66 pairs. Euler and 3V=2E give x=6(g−6) (PROVED-1). A genus reduction must remove six net intervals without losing any pair. On a line of two faces, endpoints come from the remaining ten planes. Disjoint intervals consume two endpoints each, hence a bound of five runs per pair in general position. The two positives each need four. Use exact E=90 and five runs, and test that the previous three-run setting rejects the planted positives for the expected reason. The identity alone gives no surgery.

For a proposed addition of a closed ball cell C to a compact solid S, inclusion-exclusion gives Δχ(S)=1−χ(S∩C). If both solids have connected closed orientable manifold boundary, χ(boundary)=2χ(solid), hence Δg=χ(S∩C)−1 (PROVED-1). An annular attachment is a candidate for reducing genus by one. Test the manifold and disk-face conditions and all 66 pair counts separately. The source's two nested genus-11 solids demonstrate that changing several cells can also leave genus unchanged. Whether any allowed patch reduces genus is untested.

**3. Delete four source planes.** The inherited arrangement remains realizable. The old surface need not survive deletion. The test in reserve item 4 asks for a fresh solid. The changed input relative to the 10-face deletion idea is a 12-plane parent already carrying all pairs. There is no monotonicity of genus or face-neighbourliness under restriction.

## Scores of the open inventory

Planning judgments (CONJECTURE), T/D/F/G/R as in ROADMAP. J=2 reaches the proposed genus directly, J=0 is support, a different target or a ladder step. To keep the 168-ID inventory auditable, each group below denotes exactly the IDs in the correspondingly named row of the [2 December score table](strategy-review-2026-12-02.md#candidate-scores), with the explicit additions and overrides below. Inventory at 22ae49c7: 118 open ideas, 29 open hypotheses and 21 planned experiments. Cost is to the first parking decision.

| Candidate group | T D F G R | J | First decision cost |
|---|---|---|---|
| Map orbits and lifts, plus I-261202-01 and H-261202-01 (eight faces) | 1 0 2 1 2 | 0 | separate eight-face reopening |
| Eight-face calibration and bridge | 1 1 2 1 2 | 0 | one affected control |
| Exact formula optimizations and controls | 1 0 2 2 2 | 0 | one benchmark |
| General search and sampling on planes | 1 1 1 1 1 | 2 | one calibrated family |
| Changing the map or assigning signs without a census | 1 1 1 2 1 | 2 | one control session |
| Local shape, multiplicity and realization spaces | 1 1 2 2 1 | 0 | one lemma or control |
| Scope, novelty and research process | 1 1 2 1 2 | 0 | one primary source |
| Nine-face existence, extensions and fixed-source formulas (parked) | 1 0 2 1 2 | 0 | O5 reopening |
| Other genera and multiplicities, including non-cubic, S5 and S6 (parked) | 1 0 2 2 2 | 0 | one control or named claim |
| Relaxed twelve-face construction (original existence question answered locally) | 0 0 2 1 2 | 0 | source registration |
| S0 exact decisions, SAT engines and certificates (parked) | 1 0 1 2 2 | 0 | one subinstance |
| S0 global and local obstructions (parked) | 1 0 1 2 1 | 0 | one lemma |
| S0 geometric engines and handle ladders (parked) | 1 0 1 1 1 | 0 | one calibration |
| S0 dossier, comparison and publication (parked) | 1 0 2 1 2 | 0 | one scope comparison |
| Override I-261101-08, E-261101-16, H-261101-08 (arrangement-first, adapted to genus 10) | 2 2 2 2 2 | 2 | control and two priced neighbours |
| Override I-261116-06 (deletion reserve) | 2 1 1 1 2 | 0 | one (8,3) batch |
| New items 1 / 2 / 3 above (wall / surgery / deletion) | 2 2 2 2 2 / 2 1 1 2 2 / 2 1 1 1 2 | 2 / 2 / 0 | two units / one lemma session / one control batch |

## Audit, credences and decisions

* STRATEGY.md:12 and ROADMAP.md:324 use the equivelarity of all known realizations. P1 and P2 invalidate that premise, while the 42,071 non-equivelar genus-three eight-face classes retain their recorded solver status. ROADMAP.md:326 says there are no relaxed twelve-face data. Correct both at final approval. SPEC.md:36 uses “doubled” as shorthand while the all-pairs gate accepts multiplicities above two. Record the observed 3 and 4 explicitly.
* The eight-plane run cap at E-261202-01 PLAN.md:32 is sufficient there (six other planes). Transplanting that cap to 12 planes would fail both positive controls. No amendment to the completed run is required. The 175 arrangements in the external README give neither a sampling denominator for all arrangements nor an exclusion of every asymmetric solid in a changed arrangement.
* From 26f9eca1 to 22ae49c7 the lab changed 12 Markdown files (+205/−24 lines) for one 0.08 core-h experiment plus the approved erratum. One amendment fixed a worker import, controls passed, the lab stopped as planned. Reuse those results. Keep the new work to one plan and one conclusion for both stages.
* Scenario judgments (CONJECTURE): retire relaxed (12,g≥7) from forecasting on registration. For (8,4) retain 0.35 pending direct evidence on the remainder: the two failed slices and the lost equivelarity argument point in opposite directions. Nine faces stays 0.28 (no nine-face witness). S0 stays 0.20/0.55/0.25 (no strict type or strict OM model). S5 (8,2) and (9,3) stay 0.01/0.99/0 each on the conditional classification, (10,4) stays 0.10/0.50/0.40 on the existing solver pass. S6 (10,3) stays 0.25 on its 20 solver outcomes. For (12,10), the present data provide a positive control at the correct face count but no defensible hit-rate estimate.
* First three actions: owner discussion of significance, fresh Claude cross-review of the checks and budget, then final reconciliation. The funded tree begins with the two discovery controls only after approval. No ledger change in this draft.

## Owner's decisions

After discussing significance with the owner, the proposed commitment is one short experiment. A verified genus-ten example would improve the upper bound. Sustained work would require a testable description of the handle change and a prediction on a second case chosen before testing. The next step is a fresh Claude cross-review of the six representatives, the scope of the published exclusions, and the control and runtime gates. Final strategy approval and job permission are pending.
