# Strategy review, 2 December 2026 | Draft for owner discussion

## Owner digest

1. Keep the owner's O5 decision to park nine faces. The complete eight-face control found just the two known maps. The census-free solver decided 0 of 16 cubes on its first negative rung.
2. Mizhaev's Theorem 1 already classifies the cubic eight- and nine-face cases through genus three. Its three census counts match ours. Scope and provenance should be the first consolidation edit. [Preprint, §§2–5](https://arxiv.org/html/2611.28066v1)
3. Keep the note deferred. A second proof archive would need a distinct purpose under O4. The author already supplies maps and certificates. [Zenodo v1](https://zenodo.org/records/24122257)
4. **Next construction.** I propose eight mutually adjacent planar faces at genus four. Such a realization would extend both known eight-face examples to a new genus. Owner decision requested on its significance.
5. Search one finite family first. Require an order-four cyclic permutation with two four-cycles on the **map**. Allow arbitrary plane coordinates and both senses of orientation of the map action.
6. Both known genus-three maps carry that action. At genus four there are at most 19,548 labelled matching choices before topology checks. The cost of the resulting formulas is still unknown.
7. **First lab test.** Generate the genus-three family unaided, compare canonical classes with the saved census restricted to that action, and recover the two known types through the plain-formula and coordinates pipeline.
8. Keep the proposed vertex-word refutation run off the queue. Adjacent-swap constraints can retain several locally minimal words. The stronger key's refutation power is unmeasured.
9. Keep the nine-face existence weight at 0.28. The failed rung changes where to spend laptop time. Neither experiment tested a fresh nine-face class at genus four.
10. Requested decisions are the consolidation edits, the eight-face objective and its capped tree below. Claude cross-reviews this Codex draft next. The final review and owner approval precede ledger changes and compute.

## Evidence and scope

The two conclusions since the approved 23 November review are [E-261123-01](../experiments/E-261123-01-full-8-3-classification/CONCLUSION.md) and [E-261123-02](../experiments/E-261123-02-p3-guarded-label-breaking/CONCLUSION.md). The first records 42,122 admissible cubic (8,3) classes, the two known SAT maps realized unaided and 42,120 UNSAT-SOLVER. Census counts are EXACT with coverage PROVED-1. The second records UNDERPOWERED at 1.00 core-h on the 16 (8,30) cubes, one worker per cube, one seed, 225 s each (NUMERICAL). Two (9,39) pilot cubes reached 60 s. The full (9,39) rung and the (9,45) target were skipped.

Mizhaev counts maps up to reversal and allows several edges per pair, with trivalent vertices, embedded simple planar disk faces and distinct adjacent planes. His Table 1 gives 2, 42,122 and 203 for (8,2), (8,3) and (9,3). Two types survive at (8,3). His V1 belongs to the separate unrestricted-adjacency row. The author reports a census based on sets of vertex triples and matchings, a perturbation lemma and checked DRAT. Here the external theorem is CLAIMED. Agreement of three totals and two named survivors is a cross-check at aggregate level. Our local (8,3) formulas retain their solver-level evidence. [Theorem 1 and Table 1](https://arxiv.org/html/2611.28066v1) · [Archived data and certificates](https://zenodo.org/records/24122257)

One external lead also bears on the relaxed twelve-face weight. Mizhaev's genus-eight dodecahedron has 78 edges. Counting consecutive vertex IDs cyclically in each of the twelve corrected OFF face walks gives 78 unordered edges, each incident to two faces. Among the 66 face pairs, 6 share zero edges, 54 share one and 6 share four. The model misses the all-pairs gate. This is a combinatorial check of the cited data only. [Author's construction, §2](https://doi.org/10.21203/rs.3.rs-8536858/v1) · [Corrected OFF face walks](https://www.orchidpalms.com/polyhedra/toroids/mizhaev-genus8.off)

## Proposed week plan

**Consolidate once at final approval.** Add the preprint and dataset to the literature index. Cite the overlap in STATUS §6 and paper items B2, B3 and B9. Correct the two counting statements below at their sources with a dated erratum for the historical conclusion. Refresh the stale ROADMAP scenario rationales and handover. Preserve the existing local evidence levels and hashed raw files. Budget one editorial pass, zero solver time. A source-scope disagreement is escalated with the disputed row. Sonnet medium / Codex gpt-6.1-sol medium.

**Proposed STRATEGY §1 entry.** “After consolidation, the constructive focus is an embedded cubic eight-face polyhedron of genus four with every face pair adjacent. The first slice consists of maps admitting a cyclic group of order four acting freely on faces. Success requires `verify_candidate.py FILE --all-pairs` PASS, (V,E,F,chi) = (28,42,8,-6), all 28 pairs present, the multiplicity counts and candidate-check. Nine faces stays parked under O5.” Existing laptop limits apply. The experiment below needs one scored ROADMAP row linked to DR12 and a committed PLAN before running. One-line owner permission per lab job, 8 shards, at most 8 cores and 50 minutes wall per job, no DRAT.

1. **Control and census** (explore, T D F G R = 2 2 2 2 2, J 2). Use the triple-set construction below. At genus three, compare the full set of canonical map codes with the old admissible census filtered by an automorphism of cycle type (4,4). The comparison allows simultaneous reversal of the oriented surface. A permutation must preserve the cyclic links with one consistent orientation sign. Require both known classes unaided, a planted invalid matching rejected, and both known classes realized from the plain solver. Reuse earlier verification for identical formula/model/coordinate records. Budget one prep session and 1 core-h total for control plus genus-four combinatorics. Failed control → diagnose within the cap and stop before the target. Passed control → enumerate (8,4), recording completed units. Empty complete list → park the slice. Incomplete list → report remaining units to lead. Complete nonempty list → item 2. Opus high / Codex gpt-6-astra high because a coverage error can discard the desired maps.
2. **Plain formulas and realization** (same experiment, T D F G R = 2 2 2 1 2, J 2). Use the existing nine-element plain sub-map formula in canonical orientation with its recorded controls. Price up to 32 distinct classes, sampled across face-size profiles with a fixed seed, 60 s per formula. Price includes building, checking models and output. Proceed through the complete list only if the projection fits 2 additional core-h **in total** including the price and the bridge. Keep timeouts unresolved. SAT → first check the clauses, then try the existing bridge within the cap, followed by the success check above. Stop on the first verified new object or the cap. Any unrealized model or incomplete coverage goes to the lead with its ID. Complete all-UNSAT-SOLVER → park these formulas for planning. No automatic expansion to another group, genus or night. Sonnet medium / Codex gpt-6.1-sol medium for the bulk pass, Opus high / Codex gpt-6-astra high for a SAT conclusion because a new geometric object is possible.

If the owner declines the new target, complete consolidation and end the active queue. Reopen on a significant named target with a priced, controlled route. A future return to nine faces needs owner agreement and a change to the O5 evidence, for example a new eight-face source with a demonstrable transfer to nine.

## Derivation and price check for the proposed slice

Use faces 0,…,7 and the generator (0123)(4567). A cubic vertex is a triple of distinct incident faces. An admissible map uses a triple at most once. The square of the generator is fixed-point-free on faces, so it cannot fix a three-subset. Hence the 56 triples form 14 orbits of size four (PROVED-1). Euler and trivalence require 24 vertices at genus three and 28 at genus four. Choose respectively 6 or 7 orbits. For every face pair the number of selected triples containing it must be positive and even. Its triples are endpoints of edges on that line.

| Price measure for the fixed action | (8,3) control | (8,4) proposal |
|---|---:|---:|
| Labelled orbit subsets tried | 3,003 | 3,432 |
| Subsets passing all 28 pair tests | 111 | 172 |
| Upper bound on matching choices over those subsets | 2,115 | 19,548 |

To reproduce the integer price check, visit one representative of each orbit of unordered **pairs** in each passing subset. With 2, 4 or 6 endpoints multiply by 1, 3 or 15 matchings respectively. Sum those products over passing subsets. The orbit representative's matching determines its translates. Reject a choice moved by the pair stabilizer, then check links, simple face boundaries, map connectivity, orientability, genus and canonicalize including the mirror. Those last steps were outside the price check. The table is an integer session check for pricing, outside the evidence ledger. It counts labelled choices before these rejections. Solver time and discovery probability cannot be estimated from it.

For the known controls, enumerate all 8! relabellings of the two `known` records in E-261117-04's `maps/stageA.json`. Preserve the cyclic links up to rotation with one common orientation sign. Both maps have exactly one subgroup generated by a permutation of cycle type (4,4) (two inverse generators each). This prices **combinatorial** symmetry. The subsequent plain formula can realize a surviving map asymmetrically. A separate control path is available because the square of any such map action preserves orientation and is a free involution on faces. Thus the archived 790 free-involution (8,3) codes suffice as the pool to filter. [Earlier census controls](../experiments/E-261123-01-full-8-3-classification/CONCLUSION.md)

## Candidate scores

Scores are planning judgments (CONJECTURE) against the proposed strategy. Every ID in a row receives its displayed scores and first-decision budget. Prefix/suffix notation expands `I-261030/07,18` to two IDs. Costs are ceilings proposed for the first discriminating check, or prerequisites where no credible run price exists. J = 2 for a route directly to the new target genus, 0 for controls, support or a different target. The inventory at `7a279629` contains 117 open ideas, 28 open hypotheses, 21 planned experiments. General methods transferable to the focus appear first.

| Candidates | T D F G R | J | First decision cost | IDs |
|---|---|---|---|---|
| Map orbits and lifts, adapted to the proposed C4 slice | 2 2 2 2 2 | 2 | control in 1 session | I-261030/07,18 |
| Eight-face calibration, realization and bridge | 2 1 2 2 2 | 0 | 1 control batch | I-261030/11,31,32 · I-261114/02 |
| Exact formula optimizations and encoding controls | 1 1 2 2 2 | 0 | 1 benchmark session | I-261029/43,47 · I-261031/03 · I-261108/02,05 · I-261110/05,06 · I-261114/01 |
| General search and sampling on planes, discovery rate missing | 1 1 0 1 1 | 2 | 1 session on known maps | H-261110/02 · I-261029/06,09,10,37,40,51 · I-261030/08 · I-261101/08,20 · I-261110/01,03,07 · I-261116/06 · E-261110/01 |
| Changing the map or assigning signs without a census | 1 1 1 2 1 | 2 | 1 session on known maps | I-261029/20,21,24,25,28 · I-261030/10 · I-261103/01,02,05 |
| Local shape, multiplicity and realization-space tools | 1 1 2 2 1 | 0 | 1 diagnostic session | I-261029/16,23,50,62 · I-261030/21,23,30 · I-261108/01 · I-261110/04 · I-261114/05 |
| Scope, novelty and research process | 1 1 2 1 1 | 0 | 1 source or decision | I-261029/49 · I-261101/17,22 · E-261101/22 |

**Parked targets and their dedicated tools**

| Candidates | T D F G R | J | First decision cost | IDs |
|---|---|---|---|---|
| Nine-face existence, extensions and fixed-source formulas | 1 0 2 1 2 | 0 | 1 session for a reopening test | H-261112/01 · H-261123/01 · I-261103/03,04,06 · I-261112/01 · I-261117/03 · I-261119/01 |
| Other genera and multiplicities, including non-cubic, S5 and S6 | 1 0 2 2 2 | 0 | 1 control or replay price | H-261110/03 · I-261101/07 · I-261108/10,11 · I-261110/02 · I-261113/02 · I-261114/03,04 · I-261116/05 · E-261101/12 · E-261116/08 |
| Relaxed twelve-face construction | 1 0 1 1 2 | 0 | 1 calibrated family required | I-261030/06 · E-261101/08 |
| S0 exact decisions, SAT engines and certificates | 1 0 1 2 2 | 0 | 1 session on a subinstance | H-261029/02,06,10 · H-261101/01,02,06,11,12,15,17 · I-261029/11,12,15,41,45,48,57,63 · I-261030/29 · I-261031/01,02 · I-261101/02,10,12,18 · E-261101/05,06,09,15,18,20 |
| S0 global and local obstructions | 1 0 1 2 1 | 0 | 1 control or lemma session | H-261029/01,04,05,09 · H-261101/03,04,09,10,13,14 · I-261029/01,02,03,17,18,58,60,61 · I-261101/01,04,13,16 · E-261101/04,21 |
| S0 geometric engines and handle ladders | 1 0 1 1 1 | 0 | 1 control session per engine | H-261029/03 · H-261101/08,16 · I-261029/05,08,13,14,19,22,35,39,46 · I-261030/01,03,12,14,20,22 · I-261031/05 · I-261101/05,09,11,19 · I-261102/01 · E-261101/14,16,17,19,24 |
| S0 dossier, comparison and publication | 1 0 2 1 2 | 0 | 1 scope check, external review unpriced | H-261101/05 · I-261029/52 · I-261031/04,06 · I-261101/06,15 · E-261101/03,10,11 |

## Ranked decisions and alternatives

| Priority | Hypothesis and cheapest discriminator | Outcome, cost and stop |
|---|---|---|
| 1. Consolidation | A new cubic classification note would duplicate an existing theorem. Compare hypotheses and the three Table 1 rows. | Overlap found above. Record it once at approval. A proposed extra claim needs its own scope and novelty case. |
| 2. C4 control (explore) | The construction enumerates the known-action slice correctly. Compare the canonical code sets and recover both known objects. | Equality and recovery open the target. A discrepancy stops it. Included in item 1's 1 core-h. |
| 3. C4 at (8,4) (explore) | Some admissible map in the slice has a realizable plain model. Enumerate then price the first formulas. | Apply items 1–2. A verified realization is the endpoint. Maximum 3 core-h across both items. |
| 4. Alternative Klein four-group action (explore, reserve, 1 1 2 1 2, J 2) | Some genus-four maps missed by C4 admit two commuting free involutions. The same pair-orbit count gives up to 146,124 matchings. | Röst–Vígh supplies a control, Mizhaev's map has no free Klein four action. Before any run compare canonical-code overlap and price. Revisit only by lead decision after a discriminating C4 outcome. |
| 5. Vertex-word refutation only (reserve, 1 0 2 1 2, J 0) | Stronger breaking might refute (8,30). The direct test would be the original 16 cubes at 225 s, about 1 core-h. | The known negative and even a full refutation leave O5 and the new target unchanged. Allocate zero. Reconsider only with a named new decision and a passed correctness control. |
| 6. O4 replay (reserve, 1 0 2 1 2, J 0) | A local proof archive might support a distinct methodological claim. State that claim and compare with the existing archive first. | Default defer. Only if the owner names the claim, price the previous plan's 200-formula sample in ≤10 min. C2 (9,5), about 122 core-h, still requires a separate O5 reversal. |

New proposals are the C4 incidence census and the reserve Klein four variant. Both use the published triple-matching parametrization with group actions and plain formulas. The bounds above concern enumeration only. Other parked directions retain their gates, including the S6 and (10,4) proof replays and the (11,5) laptop price limit.

## Audit and scenario weights

* **Incorrect universal multiplicity count.** `STATUS.md:667` and E-261123-02 `CONCLUSION.md:32`, `PLAN.md:97` extend the control counts to every map. Mizhaev's doubled-pair graph is an eight-cycle, so its multiplicity matrix has 16 automorphisms. Across its 40,320 permutations the guarded adjacent-swap predicate leaves 32 survivors in two distinct words, 16 each (integer session check on the saved links, compared with `results/controls/combinatorial.json`). A global minimum always survives. A local minimum under adjacent swaps need not be global. Retain the five measured control counts and the PROVED-1 coverage argument. This error changes the interpretation of pruning efficiency.
* **Scope and bookkeeping.** `STATUS.md:653` counts 69 strata outside the equivelar one. E-261123-01 `results/summary.json` contains 69 in total, one equivelar and 68 others with 42,071 classes. `STATUS.md:709` records a literature search ending 8 November. Date the new source separately. `ROADMAP.md:353` still describes S6 (10,3) as unrun despite STATUS §3as. The nine-face rationale at `ROADMAP.md:354` should distinguish partially tested symmetric strata from the untouched remainder.
* **Lab cost.** From `dfdf293c..7a279629`, 11 commits, 20 Markdown files, +471/−34 lines. Both new conclusions occupy 55 lines versus the 25-line section budget (`PROTOCOL.md:221`). E-261123-01 amendments 1–2 priced compute and retained evidence. E-261123-02's single repair got the discovery control through, then B1 decided the park. The 10.0 core-h census/formula bill and 1.00 core-h B1 are measured separately. Stage-A manifests record wall time only. Stop the amendment chain at B1.
* **For the lead.** M+V leaves 8 and 48 labellings on the two (8,2) classes. Its unpinned (7,21) control timed out at 1,200 s, while M alone found the known map in 14 s. Pinned recovery addresses soundness. Only M ran the full B1. The revised ranking gives a refutation-only retest D = 0 for this week. [Control and rung outcomes](../experiments/E-261123-02-p3-guarded-label-breaking/CONCLUSION.md)
* **Credences (CONJECTURE).** Nine faces at genus ≥4 stays 0.28. The prior draft offered 0.25 after the eight-face pass, but the committed E-261123-01 `PLAN.md:61` assigned the decision to the lead. The pass removes the proposed transfer stratum at genus three. A new nine-face realization, transferable construction or coverage of a new nine-face family would move the estimate.
* S5 (8,2) and (9,3) retain their planning triples (0.02/0.98/0 and 0.03/0.97/0). The preprint corroborates the local conditional exclusions and supplies a separate reported certificate chain. (10,4) stays 0.10/0.50/0.40 and S6 (10,3) stays 0.25 pending evidence beyond their existing solver-level passes. Relaxed twelve faces stays 0.40 because the genus-eight OFF file misses six pairs. S0 A/B/C stays 0.20/0.55/0.25 because no strict genus-six type was tested. The new (8,4) slice has no measured discovery rate.

## Owner's decisions

O5 of 23 November is in force. This draft awaits the owner's corrections on significance, the bounded week plan and the proposed consolidation. The first three actions are owner discussion, a fresh Claude cross-review, then final reconciliation and owner approval. The existing week-branch PR follows that cycle under the owner's Git workflow.
