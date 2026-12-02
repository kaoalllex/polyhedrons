# E-261123-02: conclusion

**PARKED, UNDERPOWERED@1.0 core-h (B1: 0 of 16 (8, 30) cubes decided at 225 s, one seed; B2 not run by the tree)**:
P3 with guarded face-label breaking on the multiplicity word passed every stage-A control after one repair, but no
(8, 30) cube formula was decided in its cap, exactly as without the breaking (E-261116-07, STATUS 3aw). By the PLAN's
kill rule this configuration is parked with its cause recorded; the (9, 39) rung cannot change that and was not run.

* **Runs** (all on the laptop, AC, under caffeinate; lab jobs run by the session on the owner's one-line permission,
  8 cores): pre-registration `92c78383`; amendment 1 `905dbc4e`; pilot record `762b2613`.
  * Stage A, first run (`results/controls_mv_key_failed/`, M + V key, 1266 s wall): all checks passed except L1, the
    unpinned (7, 21), UNKNOWN at its 1200 s cap (amendment 1). Its manifest records wall only; the L1 solve alone was
    1200 core-s on one process.
  * Stage A, rerun (`results/controls/`, M key, 73 s wall): all PASS. Wall only in the manifest.
  * Pilot (`results/pilot/<rung>/0/`): cubes 0 and 8 of each rung at 60 s, all four UNKNOWN, build 0.3-1.1 s; 0.07 core-h.
  * B1 (`RUNG=8_30 overnight/launch.sh 23-02 start 8`, commit `762b2613`, 8 shards x 2 units, 08:59:21-09:06:53 UTC,
    7.5 min wall as planned, no sleep gap): 16 units, 3599.9 core-s = 1.00 core-h; every shard's manifest present.
  * Total about 1.5 core-h (rungs 1.0 of the 3.0 budget; stage A and pilot as above).
* **Controls** (`results/controls/controls.json`, PASS): check B reproduced on stage-A record 51 (96 size-sorted
  labellings, M word guarded 4, unguarded 0); the CP-SAT encoding equals the independent predicate on 3692 labellings
  of record 51, both known (8, 36) maps and both admissible (8, 2) classes (0 mismatches); every map keeps a
  survivor. Pinned: Roest-Vigh and Mizhaev in their canonical labellings OPTIMAL with m and v equal to the relabelled
  map's, `EMBEDDED` (24, 36, 8, -4); both truncated nine-face solids likewise, (26, 39, 9, -4); the four failing
  labellings INFEASIBLE with the breaking and OPTIMAL, `EMBEDDED` without it. L1 (7, 21) unpinned: OPTIMAL in 14.0 s,
  GP-valid, `decode`d to K7. The base formula `p3.py` is unchanged since `55f26432` (SHA-256 in every manifest), so
  E-261116-07's base controls stand.
* **B1** (`python3 p3lb.py summary results`): 16 / 16 UNKNOWN, each solve 224.0-224.9 s of its 225 s cap, build at
  most 0.38 s; no model, no INFEASIBLE.
* **Prediction vs outcome**: P1 (stage A passes, ~85 %) held only after the repair: the first run failed L1. P2 (all
  16 (8, 30) INFEASIBLE, ~20 % after amendment 1) failed. P3 (all (9, 39) INFEASIBLE, given P2) not tested. P4 (at least
  one (8, 30) cube INFEASIBLE, ~55 %) failed: the breaking showed no partial power at this cap.
* **Exact verification**: none needed (no candidate, no model).
* **What may be claimed**: EXACT counts (session computation, recomputed in `combinatorial.json`): under the M key
  every map keeps exactly |Aut(M)| of its F! labellings (192 and 1440 on the two admissible (8, 2) classes; 128 on
  Roest-Vigh's map, 32 on Mizhaev's); under the M + V key 8 and 48 (and 32, 32). The rule's soundness and coverage over
  the union of cubes: PROVED-1 (PLAN). NUMERICAL, one host, one seed, one worker: with the M-key breaking no (8, 30)
  cube is decided in 225 s; with the M + V key the unpinned (7, 21) finds no model in 1200 s, against 14 s with the M
  key and 8 s without breaking.
* **What may NOT be claimed**: that (8, 30) is UNSAT for this formula (no UNSAT-SOLVER was produced; STATUS 3d is
  untouched); that label breaking cannot help census-free formulas, or that the method is dead (only one key and one
  cap were run); anything about (9, 39), (8, 36) discovery or (9, 45); that the M + V key lacks refutation power (it was
  never run on a rung). Not run: B2, longer caps, other seeds, more workers, the M + V key on the rungs.
* **Hypotheses**: `tests: []`, none moved. I-261123-01: tried, parked with this cause (idea file).
* **Cause recorded (tree branch "any UNKNOWN")**: the M word is nearly constant at the negative rungs (two extra edges
  at (8, 30)), so the breaking removes only a factor 28-210 of the 8! labellings (EXACT); 225 s is still not enough in
  any cube. The finer M + V key removes far more (192 -> 8, 1440 -> 48) but makes the unpinned (7, 21) unsolvable in
  20 min, so it failed the discovery control before any rung.
* **Verdict for the direction**: UNDERPOWERED@1.0 core-h (B1, 16 cubes at 225 s, one seed); configuration parked,
  not refuted.
* **Next step**: both nine-face gates are now closed (E-261123-01: only the two known maps, STATUS 3bo; this one), so
  owner decision O5 applies: park nine faces and consolidate, or run the C2 (9, 5) remainder (~122 core-h, two
  nights). For the lead: whether the M + V key earns a refutation-only row (its soundness controls passed; only the
  discovery control failed), priced on (8, 30) first.
* **Rows updated**: `STATUS.md` 3bp and header, `ROADMAP.md` (row done, week item 2, parked-methods row, header),
  `experiment-log.md`, README, I-261123-01, `verify_all.py` (`test_p3lb.py` line). `paper/OUTLINE.md`: no item added,
  strengthened, weakened or removed.
* **Erratum (2026-12-02, lead review 2026-12-02 check K2)**: "every map keeps exactly |Aut(M)| of its F! labellings"
  holds only for a map with one locally minimal M word; the key keeps |Aut(M)| labellings per such word (Mizhaev's map:
  two words, 32 = 2 |Aut(M)| with |Aut(M)| = 16; Roest-Vigh's: one word, 128). Counts, soundness and coverage stand.
