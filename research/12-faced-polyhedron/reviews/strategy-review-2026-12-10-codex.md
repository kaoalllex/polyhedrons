# Cross-review of the 10 December strategy draft · 12 December 2026

## Owner digest

1. **Keep the stop on pure patches. I recommend one new pilot before a general pause.** The 12-face goal remains all 66 pairs at genus ≤10. No solution is claimed.
2. **The last experiment did remove handles.** Of 164 lower-genus counts, 28 pass a separate embedding check. Eight reach genus 10 with 64 pairs. All eight one-pair misses fail geometry.
3. The eight partial records repeat one pattern under rotations on both arrangements. They are useful controls, with no measured probability of completion.
4. **Try the symmetry of the inward sides of the planes.** Allow the solid itself to break every half-turn. A prototype found an all-pairs genus-11 solid on each system from planes and vertex count alone.
5. On one CPU the ordered search took 8.03 s on P1 and 5.81 s on P2. The P2 output breaks every nonidentity rotation of the source D2. Both pass two rational checks.
6. With two specified pairs absent it also found genus-10 controls in 3.08 and 2.56 s. Both fail the all-pairs test as required. No 12-face target search was run.
7. **First scientific item** after approval and registration is eight orientation cases with unrestricted cells. Stop at a verified hit, exhaustion or the cap. No night.
8. **Reserve a geometric alternative.** Exchange the endpoints of repeated edges and vary plane offsets. Just three labelled incidence patterns arise from the simplest coordinated repair below.
9. Keep the genus ≤10 forecast unquantified. Retire the relaxed 0.40 on the existing genus-11 registration. Other targets stay parked.
10. Owner decisions for the final review are the capped pilot and, separately, any author contact. This review changes no strategy, queue or ledger.

## Proposed changes to the week plan

[D](strategy-review-2026-12-10.md) is the draft at 982bba74. [Checks](strategy-review-2026-12-10-codex-checks/) are review diagnostics. Recommendations and scores are planning judgments. Source and credit for the control planes are [fransys-code, CC BY 4.0](../literature/fransys-face-neighborly-polyhedra/ATTRIBUTION.md).

| Priority | Replacement and decision | Budget and lab |
|---|---|---|
| 1. Correct the record | Keep D:26 consolidation in the same prep. Correct the embedding statement in E-261209-01, retain the all-pairs miss. Record C5 as a directed loss from each published parent. Drop the archive task, already done at b46bbdb4. | No computation. Sonnet 5.5 medium / Codex gpt-6.1-sol medium. |
| 2a. Explore, orientation controls | Replace D:27 R-b and R-c with a registered test of the ordered encoder. Reuse unchanged checks. On the registered implementation require Szilassi, Röst–Vígh, the eight-plane negative, both planted accept/reject controls, both unhinted genus-11 recoveries and the two 64-pair controls below. Record the fixed-plane benchmark separately from random-plane R4. | One prep, ≤360 core-s including a single fix. ≤60 s per 12-plane control. Any remaining failure, disagreement or cap stops the pilot. Opus 5.5 high / Codex gpt-6-astra high for encoding and scope. |
| 2b. Explore, eight cases | If 2a passes, use both original arrangements and each of the four invariant orientations surviving on each. Require all pairs. Leave every bounded cell free subject to the geometric constraints. No parent hint, K bound or cell symmetry. Use V≤60. Test the changed inequality on the 60-vertex partial and the planted 64-vertex controls before launching. | Eight single-worker shards, one per case, ≤150 s each. Same lab as 2a. Stop on first verified hit or budget. No automatic expansion. |

For the proposed work use one ROADMAP row, one committed PLAN, explicit owner job permission and the laptop only.
**Combined hard caps** of 8 cores, 10 min wall and 1,800 core-s (360 controls + 1,200 target + 240 overhead). Count builds, restarts and checks. Apply both caps even if some units never start. Write the manifest and retain every model.
A satisfiable assignment needs cycle reconstruction and candidate-check. Require `verification/verify_candidate.py FILE --all-pairs` PASS, F=12, cubic, all multiplicities and E≤90. At g=6 also require `--target S0` PASS for S0. Invalid models stop for diagnosis.
A hit goes to the lead for a predeclared transfer on a second solid. Eight completed negatives park only the four orientations per parent at UNSAT-SOLVER scope. A cap leaves its units unresolved. Both outcomes stop spending here. A fresh lead decision is required for either reserve below.

## What the archive actually measures

**PROVED-1, review computations** on [the archived run](../experiments/E-261209-01-genus-reduction-patches/CONCLUSION.md), outside verify_all. Registered P1/P2 inputs retain EXACT. Times below are NUMERICAL. Solver decisions without replayed proofs are for planning only.

* E-261209-01 `patches.py:75–92` passes `require_all_pairs=True`. [The verifier](../code/ladder_exact.py#L153) includes adjacency in EMBEDDED in that mode. Thus CONCLUSION:5 conflates a missing pair with a geometric failure. D:7–8 correctly identifies pair loss.
* [Rechecking all 798 saved cycles](strategy-review-2026-12-10-codex-checks/audit.log#L9) with this flag off gives 44 geometric passes, comprising 16 all-pairs neutral moves and 28 lower-genus records. All 44 agree with the Euler prediction. Agreement alone is weak, since 346 geometric failures also agree.
* Lower geometric passes by (genus, adjacent_pairs) are (8,60) ×4, (9,59) ×8, (10,63) ×8 and (10,64) ×8. The other 136 lower counts fail geometry. [The eight best records](strategy-review-2026-12-10-codex-checks/partial.log) have (60,90,12,−18) and all fail S1. The scoped miss on 11,468 changes stands.
* [Defects](strategy-review-2026-12-10-codex-checks/defects.log) and [cyclic words](strategy-review-2026-12-10-codex-checks/incidence.log) give the same four labelled maps on P1 and P2, one D2 orbit per arrangement. Their K values from the published parents are 3 and 17 respectively. These are correlated controls.
* D:125 should say zero **all-pairs** neighbours on Röst–Vígh. The saved tally lacks the separate embedding count. The 16 positive moves calibrate detection of neutral moves. Neither control measures the chance of a genus drop with all pairs.

## Why the ordered search changes the recommendation

**PROVED-1, necessary conditions for fixed general-position planes.** An embedded closed connected surface bounds a compact solid. Each connected planar face has a constant inward normal. Choose the inward side of every plane, giving a 12-bit word q. In crossing a facet towards that side the inside bit can only stay constant or rise. Indeed a change occurs only on the unique face there and enters the solid. Thus each orientation gives implications between neighbouring chambers.

Unbounded chambers are outside. Propagate forced zeros backwards along those implications. At an edge on line ij, one or three adjacent chambers are inside, so the chamber inward on both i and j must be eligible. Discard an orientation if any required line lacks such a segment. Eligibility is only necessary. These operations commute with the arrangement's D2 action when the requirements are invariant.

At a triple point the octant bits in this gauge are monotone. [All 256 masks](strategy-review-2026-12-10-codex-checks/sanity.log#L1) give 20 monotone patterns. The majority pattern has three crossing straight edges and is forbidden. Along each line the XOR of four incident chamber bits detects the boundary edge. Its change at a triple is the XOR of all eight octants and counts the vertex once. Cubicity gives 3V=2E and E=30+6g, so g≤10 means V≤60.

A simple face has one connected boundary. If the selected segments split, keeping one segment inside a component and one outside requires a selected segment across that cut. [The prototype](strategy-review-2026-12-10-codex-checks/recovery.py#L62) adds that clause lazily. These arguments justify necessary tests. They do not certify the implementation or turn failure to find a model into a theorem.

| Control check | Observation and limit |
|---|---|
| [Orientation screen](strategy-review-2026-12-10-codex-checks/orbits.log) | Of 4,096 words per parent, 404 / 434 survive, or 115 / 121 orbits. Four singleton orbits per parent have masks 0, 15, 240 and 255. Bit i selects the positive inward side of row i in zero-based source order. The proposed pilot leaves **228** other orbits untouched. |
| [Lower rungs](strategy-review-2026-12-10-codex-checks/recovery.log) and [sanity](strategy-review-2026-12-10-codex-checks/sanity.log#L12) | Szilassi and Röst–Vígh recovered. Röst–Vígh V=20 is UNSAT-SOLVER, the only cubic V possible at 28 pairs and E≤30. Both fixed parents accepted at the natural five-run cap and rejected at three. |
| Ordering ablation | The single monolithic invocation of the same CNF passed the small controls and stalled at P1, shell exit 124 after 135 s overall. P2 was never reached. [Ordered calls](strategy-review-2026-12-10-codex-checks/order.log) tried D2-invariant signs first in numeric order. Both hits were the second mask, 15. All other masks remained in the queue. |
| [Exact checker output](strategy-review-2026-12-10-codex-checks/verify.log) and [separate rational checker](strategy-review-2026-12-10-codex-checks/independent.log) | Both return (64,96,12,−20), all 66 pairs. P1 matches its published links. P2 has 76 cells, stabilizer order 1 in D2, and multiplicities 45/15/3/3 for 1–4 intervals. No novelty or human review claim. |
| [Genus-10 control](strategy-review-2026-12-10-codex-checks/bridge_verify.log) | Prescribe V=60 and forbid just (0,11) and (2,4), requiring the other 64. [P1](strategy-review-2026-12-10-codex-checks/bridge_P1.log) and [P2](strategy-review-2026-12-10-codex-checks/bridge_P2.log) each yield a different [labelled map](strategy-review-2026-12-10-codex-checks/match.log) from the eight archived records. Both are embedded, both fail all-pairs. |

**Bias and power.** The inputs, orbit structure and parental orientations were already known during design. The code derives every orientation from the planes and tries the invariant choices first. No per-parent orientation, face or cell assignment is supplied by the caller. Mask 15 also covers the eight partial records. One timing per case on these inputs supports a short pilot. It gives no success rate on new arrangements, no price for refutation and no evidence that 15 is forced.

## Two creative reserves, both untested

**A. Move the planes to repair two missing pairs.** PROVED-1 incidence calculation. Use the representative missing (0,11) and (2,4), with zero-based labels. For a missing ij, replace triples iuv and juv on a repeated pair uv by iju and ijv. This subtracts one from the multiplicity inferred for uv, adds one to ij and preserves every other pair count and V. All four triples must have the required presence or absence.

For (0,11) the only donor by incidence is (1,9). For (2,4) the choices are (0,1), (0,9) and (3,10) ([data](strategy-review-2026-12-10-codex-checks/incidence.log#L2)). Each choice has disjoint changed triples from the first exchange. This gives three 60-triple sets. **None is yet a map.** In the archived cycles the two donor endpoints never belong to the same actual edge for either gap ([test](strategy-review-2026-12-10-codex-checks/sanity.log#L2)). A direct dual edge flip cannot do this.

Proposal, T/D/F/G/R 2/2/2/2/2, J=2. First test the necessary oriented incidence and single-cycle conditions with all interval matchings free on these three sets. A repeated pair has m edges and 2m endpoints. Matching must give a single cycle around each face and admit consistent orientation across edges. Recover the unedited partial map and the known neutral exchanges first. A complete failure parks exactly these repairs.

For survivors, search *new* orders by moving offsets at the two fixed normal sets. Triple coordinates and projected positions on each line are linear in the offsets by Cramer's rule (PROVED-1, theory/theory-notes.md:152–156). Enforce consecutive pairs in the selected order, test strict feasibility with rational inequalities, then check every intersection. Price one control session, ≤0.25 core-h after separate approval. Use Opus 5.5 high / Codex gpt-6-astra high for order and multiplicity checks. Stop on failed control, cap or hit. A feasible order alone proves no embedding.

**B. Spend on genuinely different orientations.** CONJECTURE, 1/2/2/2/2, J=2. If the invariant slice closes quickly, price one orbit of size four per parent chosen before solving by smallest eligible pool, ties by integer mask. Use all 66 pairs and no ties on cells. First kill costs two 60 s units. A timeout stops this extension. Two completions price a stratified batch only. No automatic sweep or claim about the other orbits.

## Cross-review of the remaining draft

* **C3–C5, D:9–15,58–68,112–114.** In `budget.py:16–19,33–45`, K charges a formerly single pair if any old elementary segment is lost. Extension and extra intervals can cost zero. [Reconstructed pins and release IDs](strategy-review-2026-12-10-codex-checks/audit.log#L6) agree for all 92 singles. The published-to-partner cost and its reverse are 8/14 on P1 and 14/8 on P2. K is directional. The two K=8 OPTIMAL 96 logs (nested K≤8 families) cover only their respective parent budgets, at solver level. This leaves even some nearby changes from the partner outside. Reuse the optimization logs. No new proof or solver replay.
* **Power, D:13–17,27,40,68,93–96.** The censored runs price one implementation. D:13–17 overstates them. They establish neither an exponential law nor a unique route. Hinted minimization at E≤96 differs from deciding E≤90. A K pass cannot guarantee an unrestricted decision. [Budget](strategy-review-2026-12-10-codex-checks/audit.log#L4) at the recorded four workers is 1,136 core-s for R-b alone, and R-c allows 4,800 against 1,800 total. Remove the speed comparison and use the explicit caps above. A recovery cannot establish membership or free-cell coverage among the reported 175 types. Only a source inventory or author clarification addresses that. No contact sent.
* **N2 and C2.** PROVED-1 conditional on a nontrivial orientation-preserving involution, Riemann–Hurwitz gives 2−2g=2(2−2h)−r and r=22−4h at g=10. It does not impose an involution on an arbitrary solid. D:56's 78-cell log lacks the cells or links to independently establish its stabilizer or novelty. Keep that claim unresolved. The separately saved 76-cell recovery above suffices.
* **Scoring.** The graph has 119 open ideas, 29 open hypotheses and 21 planned experiments. Retain the [inherited groups](strategy-review-2026-12-09.md#scores-of-the-open-inventory) with D:77–88 overrides except as follows. Ordered N1 earns 2/2/2/2/2, J=2, first stop at controls. Unordered N1 alone drops to 1/1/1/2/2 after the cap. H-261029-02:11 asks for a tenfold comparison with formulation B, still untested. H-261101-08:11–13 is supported in its multiple-edge reading only. Its S3 implication at line 26 requires single adjacencies. Keep S0 and O5 parked.
* **Process.** D:118–131 correctly flags the stale header, unretired forecast and missing manifest. Summaries recover counts, not provenance. The 43 files from 9 December are now tracked. A portability issue is the absolute path in `lns.py:9` and `lazy.py:7`. The lab diff 69d27f8b..941d7d2b is 10 Markdown files, +88/−12. No amendment chain warrants another session. Update STATUS:3–4,97 and ROADMAP:296 with the next approved consolidation. Keep the draft credences for the reasons in D:133–139.
* **Decision order.** Consolidate with prep → ordered controls → eight units. Then stop. Reserve A changes the geometry, reserve B changes the orientation class. Author contact remains an owner option. Preserve the existing requirement of successful transfer before sustained work.

## Reproduction and handover

Review base db392f7e. All new files are under reviews. Python 3.14.10 on Linux x86-64, repository requirements, python-sat 1.9.dev17, CaDiCaL 1.9.5, one worker per call. Control data derived from [the pinned sources](../literature/fransys-face-neighborly-polyhedra/ATTRIBUTION.md) retain CC BY 4.0. Changes comprise re-selection of cells and reconstruction of face links.

From [the checks folder](strategy-review-2026-12-10-codex-checks/) in an activated environment, run `python3 audit.py`, `python3 orient.py`, `timeout 135 python3 -u recovery.py` (recorded timeout at P1), `python3 order.py`, then `independent.py`, `defects.py`, `incidence.py`, `sanity.py` and `orbits.py` with python3. Run `python3 bridge.py P1` and `python3 bridge.py P2` with a 45 s cap each, then `python3 match.py`. The initial audit parser raised `KeyError: 'released'` on a summary footer. It now checks the footer separately.

Run `python3 ../../verification/verify_candidate.py FILE --all-pairs` on each saved JSON. The partial files must exit 1. The two RV records are byte-identical. All other records must exit 0. Only registered controls have verify_all evidence. The target and integration suite were not run here. The checks are isolated from the lab code. Next step is final reconciliation and owner approval. No job in flight.
