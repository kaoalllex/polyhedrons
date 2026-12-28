# Experiment log

Append-only. Each entry: date, track, question, command, seeds, runtime, outcome.
Negative results are kept.

## 2026-10-29 Setup (PI)

* Environment: 4 CPU cores, 15 GB RAM, Python 3.13.17, numpy 2.5.3; installed scipy 1.18.1,
  sympy 1.14.0, networkx 3.7, z3-solver, python-sat (CaDiCaL 1.9.5, Kissat 4.0.4, Glucose),
  ortools 9.15, numba 0.68.1. gcc 13.3.
* Claude Code 2.1.312. Main session model `claude-opus-5-5`, effort `xhigh`.

## 2026-10-29 Track 2: enumeration of neighborly genus-6 12-vertex triangulations (combinatorial-topology)

Question: independent enumeration of all orientable triangular embeddings of K12 (genus 6) up to
combinatorial isomorphism; machine-readable data. No seeds (all runs deterministic). All runs
single-core, at most 2 concurrent processes, `timeout` on every long run. Binaries built in the
session scratchpad with `gcc -O2 -Wall` (gcc 13.3).

1. `enum_k12 first_only` -> first solution after 394 nodes, 0.001 s; written (canonically
   relabelled) to `data/k12_first.json`; `check_triangulations.py` OK. (= id 2 of the full list.)
2. `timeout 3000 enum_k12 > data/enum_k12_raw_output.txt`: 12,455,137 nodes, 12,144 labelled
   solutions, **59 classes**, 18.86 s CPU (19.1 s wall), orbit-stabiliser failures 0.
   No checkpointing needed at this runtime.
3. `build_json.py` -> `data/k12_triangulations.json` (Python re-derivation of the canonical form
   agrees with the C canonical form for all 59; 0.8 s).
4. `check_triangulations.py data/k12_triangulations.json` first run: FAIL on entry 39
   (aut_orient_preserving_order). Cause: BUG IN THE CHECKER (orientation test compared directed
   edges, but every edge occurs in both directions); fixed to compare cyclically normalised
   oriented triangles. Rerun: all OK (4.3 s); with `--selftest` 4.7 s.
   Negative controls: flipped triangle / duplicated (relabelled) type / wrong aut_order /
   broken edge -> all rejected.
5. `enum2_k12 orient print` first version: OVERCOUNTED (21,988 solutions after 31 s, run
   killed). Cause: when the branching edge lies in no triangle, its two triangles were chosen in
   both orders (each such solution produced twice). Fixed by choosing an unordered pair c1<c2.
   Rerun: 214,073,339 nodes, **12,144** labelled orientable solutions, 64.6 s CPU (66.0 s wall).
6. `classify_enum2.py` on the 12,144 enum2 solutions: each matched to exactly one of the 59
   entries (invariant lookup + brute-force isomorphism); every entry hit exactly 264/|Aut| times;
   no duplicate labelled solutions. 25.8 s.
7. `compare_literature.py` (run with `python3 -I`; external files only parsed):
   HackerPoet `topologies.txt` 59 -> bijection with our 59; Lutz-format `k12_g6_lutz.txt`
   59 -> bijection with our 59. Mapping in `data/k12_literature_map.json`. External
   `automorphisms.json` (size, pres) agrees with our (|Aut|, |Aut+|) for 59/59. 2.0 s.
8. `k12_invariants.py` -> `data/k12_invariants.json` (groups, orbits, fixed structures), 0.2 s.
   Cross-check with the canonical-form automorphisms of `k12_tools.py`: element types over all
   59 types: 59 identities, 27 involutions (+), 14 order-3 (+), 12 order-4 (−); no
   orientation-reversing involution; every nontrivial automorphism fixed-point-free on vertices.
9. Side check (not needed for R^3): `timeout 1200 enum2_k12 all` (no orientability pruning),
   stopped manually (not finished): last progress line `  nodes=1048576000 sols=2193334 (or 418, nonor 2192916) t=257.3s`.
   So >= 2,192,916 labelled non-orientable neighborly 12-vertex triangulations (chi=-10) with
   link(0) = the cycle 1-...-11, hence >= 2,192,916/264 > 8,300 non-orientable isomorphism types
   [N, lower bound; the exact count was not computed]. Negative/incomplete result kept for the record.

## 2026-10-29 PI experiment E-PI-1: exact single-plane relocation from near-misses

**Question.** Are the best known asymmetric near-misses (5 violations, HackerPoet topology 33
and 36) local minima with respect to moving ONE plane anywhere in space (not just locally)?
If a single-plane global move lowers the count, the prior optimizers were trapped by locality.

**Method.** `code/relocate.py`: with 11 planes fixed, the count is constant on the cells of an
arrangement of 220 hyperplanes in the 4D space of plane vectors (165 fixed triple points + 55
fixed line directions). Probe the 8 cells around (a 1/stride sample of) the 1.75M vertices,
take the best cell, re-centre it by LP. `code/reloc_descent.py` cycles over planes in random
order, accepting moves with count <= current. Float arithmetic (fastviol), so any improvement
must be re-verified exactly.

**Calibration.** topology_37 seed (4 violations, symmetric map), stride 200: no plane can be
moved to reach < 4 (all 8 planes tested before a numerical exception that has since been
guarded). 10 µs per evaluation; a full scan (stride 1) costs ~140 s per plane on one core.

Run: `reloc_descent.py hp_seeds_ranked.json topology_33/shape_c5_i0_1154.obj t33.json 40 3 1 1`
(stride 3, 1 thread, seed 1, 40 minutes). Result: pending.

## 2026-10-29 Track 3 (OM-SAT)

* **Model check (§4–§5).** Re-derived independently: side(abc;d)=χ(abcd)χ(abc∞) exactly;
  with u_XY := spatial part of *(h_X∧h_Y∧h_∞) = −(n_X×n_Y), t_W−t_Z = det(XYZW)/(det(XYZ∞)det(XYW∞)),
  so σ_XY=+1 in that convention; E-predicate, §5.2 IN (boundary terms, transversal crossings, run rule)
  and Lemma 5.1 (both directions) all check out. No error found. Remarks: (1) the +ray and −ray
  parities agree *combinatorially* (side bits are vertex functions, so total crossings of L_XY ≡ 0),
  hence reorienting ∞ preserves IN; (2) IN[X;·] depends only on the rank-3 contraction χ/X, so
  "IN along L_XY = IN along L_XZ" is already implied by GP (pseudoline topology) — redundant;
  (3) Szilassi's index.html planes are NOT in general position (χ(0,1,5,∞)=χ(2,3,5,∞)=χ(4,5,6,∞)=0;
  three normal triples coplanar), so positive controls use a ±1 perturbation of 1000×planes.
* **Code.** `code/omsat.py` (encoder; one set of predicate formulas with a CNF/Tseitin backend and an
  Eval backend), `code/omsat_geom.py` (exact direct geometry, Fractions, 2D charts),
  `code/omsat_validate.py`, `code/omsat_sym.py` (Lutz maps, own Aut computation, symmetric instances),
  `code/omsat_crosscheck_track4.py`, `code/rup_check.py`. Outputs in `experiments/E-261029-03-omsat-encoder-validation/results/`.
* **Validation** (`python3 omsat_validate.py 300 100 8`, seed 20261029, 168 s): 693 uniform configs
  (Szilassi control, 292 perturbed Szilassi of which 93 embedded, 300 random n=7, 100 random n=12 on
  type id 0). Formula vs direct geometry: IN 180,318 / REFLEX 76,212 / RTURN 38,106 / E 256,530 /
  line order 1,686,120 / side 281,020 evaluations, **0 mismatches**; Lemma 5.1 (triples) ⇔ direct
  embeddedness (pairwise F_X∩F_Y=e_XY + simplicity): 693/693 agree; POC geometric check on 11,114 corners
  of simple polygons: 0 failures; all 94 embedded configs satisfy every clause family; GP holds on all.
  CNF backend: 17 configs with χ fixed by units — 0 mismatches between Tseitin literals and Eval values
  (252 resp. 1452 named predicates each); full instance SAT iff Eval reports no violation (17/17;
  non-embedded ones UNSAT with assumption cores of 8–42 χ literals).
* **Cross-check with Track 4** (`planes.check_embedding`, imported only by the cross-check script):
  149 configs (120 perturbed Szilassi, 29 random n=12), 22,872 IN values, 0 mismatches; embeddedness
  agrees on 149/149 (32 embedded).
* **n=7 free χ** (Szilassi triangulation): SAT in ≤0.07 s for every option combination, with and
  without reorientation/mirror normalisation; the models satisfy all families.
* **Numbering.** All 59 Lutz maps matched to our `k12_triangulations.json` ids by canonical form
  (`data/lutz_to_ourid.json`; e.g. Lutz #25 = our id 0, #54 = id 58, #3 = id 32, #48 = id 26).
* **Symmetric instances (independent reproduction of Hashirama1337s/szilassi-12 Part B).** Own Aut
  computation (|Aut(#54)|=12, all orientation-preserving, T; |Aut(#3)|=|Aut(#48)|=6, D3). Encoding:
  GP + 176 triple clauses + χ(gS)=ε(g)χ(S) + orbit-flip and mirror normalisation. Controls per instance:
  free action, no forced-zero quadruple, explicit rational ρ:G→O(3) with det ρ=ε found and random
  ρ-symmetric configs uniform, instance without triples SAT, explicit normalised symmetric χ SAT.
  Results (cadical195 via PySAT): **#54 T UNSAT 1.3 s** (278 conflicts; also UNSAT without normalisation
  3.9 s, kissat404 3.3 s, glucose4 1.3 s); **#3 D3 UNSAT 9.3 s**; **#48 D3 UNSAT 10.6 s**.
  DRAT proof for #54 T: `experiments/E-261029-03-omsat-encoder-validation/results/sym_54_T.drat` (1282 lines, sha256 52497b88…ba23f), CNF
  `sym_54_T.cnf.gz` (sha256 of uncompressed ac71c316…be407). Check: `drat-trim sym_54_T.cnf sym_54_T.drat`
  (building drat-trim here was refused by the sandbox permission system); own minimal forward RUP checker
  `code/rup_check.py`: 1034 lemmas all RUP, empty clause derived, VERIFIED.
  #48 C2 (plain and with reflex+poc) launched with 30-min limits; see Track 3 results for outcome.
* **#48 C2** (6 orbits of size 2, half-turn; same controls as above, all passed): with F4 REFLEX1 + F6 POC
  (reflex corners are part of the encoding): **UNSAT in 298.2 s** (cadical195, 409,355 conflicts; 19,635 vars,
  483,166 clauses). Plain (GP+triples only): no result after ~320 s, stopped by me at the PI's wrap-up
  request (so this only shows that it took longer than 320 s). No proof was written for the C2 run.
  The prior work reports 188 s for #48 C2 with their orient encoding.

## 2026-10-29 Track 4 (geometry-first SAT)

Code: `code/planes.py` (exact geometry + DIRECT embedding checker + violation_profile), `code/geomsat.py` (SAT/MaxSAT/CP-SAT encoder for
fixed planes, §6(B)), `code/track4_common.py`, `code/unit_test_in.py`, `code/szilassi.py`, `code/szil_test.py`, `code/exp_n7.py`,
`code/exp_n12.py`, `code/anneal.py`. Bulk logs (not in repo): session scratchpad. All geometry is exact (Python ints / Fractions);
random planes are integers (scale 1e4, 1e5 in the annealer), general position checked exactly (all 4x4 dets among planes + h_inf != 0).
Encoding: 220 vars t_XYZ + Tseitin aux (n=12: ~7.0k vars, ~50k clauses incl. exactly-two per pair and all 3- and 4-cycles in links; 5+6
split links removed by lazy cuts; CP-SAT variant adds 5-cycles statically so the link constraint is complete). IN uses §5.2 verbatim,
with E/prefix-XOR/suffix-XOR chains shared along each line; the "run" term uses flip_{X,Y} = XOR_C [t_XYC and OR_{C' : side(XCC';Y)>0} t_XCC'].

**Mapping of MaxSAT scores to edge-face / self-crossing counts.** One violated non-triangle triple {X,Y,Z} = a point P=P_XYZ in F_X,F_Y,F_Z.
Let k = number of the 3 edges e_XY,e_XZ,e_YZ passing through P in their relative interior (computed directly, exactly):
k=0: V0 face-face-face interior point; k=1: V1 = one edge pierces the interior of the third face = 1 edge-face intersection;
k=2: V2 = two edges of one polygon cross in its plane = 1 polygon self-crossing (this also implies 2 edge-face contacts by Lemma 3.1, not counted
twice); k=3: V3 = three edges concurrent = 3 self-crossings. Reported V = V0+V1+V2+V3 (number of violated triples), and the benchmark-comparable
B = V0+V1+V2+3*V3 (= #self-crossings + #edge-face piercings, +V0). CP-SAT optimises B (weights 1, +2 for k=3 triples); the
plain MaxSAT/RC2 objective is V. Caveat: HackerPoet's/Moki-Julio's exact counting rules are not known to me; B is my best equivalent.

### E1 (3a) Is the encoded IN predicate (§5.2) equal to exact point-in-polygon?
`cd code; python3 unit_test_in.py 200 60` (seeds 101 (n=7), 202 (n=12); distributions cycled over sphere_unif,tangent,gauss,pts3,near_tangent,small_off).
Random planes, torus (n=7, relabelled) / random one of the 59 types from `data/k12_triangulations.json` with random labelling; IN evaluated by solving the
definitional CNF with t fixed; 4 ray variants (line L_XY or L_XZ, both directions). Result: n=7: 84,000 (face,point) comparisons, 0 mismatches;
n=12: 158,400 comparisons, 0 mismatches; violated-triple sets (encoding vs direct PIP) identical in all 1040 evaluations. In all these random trials
the polygons were non-simple, so this tests the even-odd rule incl. self-crossing rays. Runtime 7 s + 23 s. PASS.

### E2 (3b) Positive control: Szilassi
`python3 szilassi.py; python3 szil_test.py`. index.html MODELS.szilassi: all 7 faces exactly planar (rational check). Planes (ints):
(0,-20,5,-6),(0,20,5,-6),(50,-50,70,21),(-50,50,70,21),(-10,0,-5,-6),(0,0,5,-1),(10,0,-5,-6). They are NOT in general position (3 triple points
at infinity: planes {0,1,5},{2,3,5},{4,5,6}); their dual triangulation is a valid 14-triangle 7-vertex torus. After a random integer perturbation
(relative 1e-6..1e-3) general position holds, the direct checker passes with the Szilassi triangulation (ok_triples and ok_pairs True, profile all 0)
and the SAT encoder returns SAT (~10 ms), the model being exactly the Szilassi triangulation, direct checker PASS. 
Cross-validation of SAT vs brute force over all 120 labelled copies of the unique torus (`exp_n7.py cvp 25`, seed 17): 25 perturbed-Szilassi
arrangements (rel 0.02..0.5), 3000 (arrangement,labelling) pairs: direct ok_triples == ok_pairs in all (validates Lemma 5.1 on these), encoding == direct in all,
SAT == (some labelling embeds) in all 25; 5 SAT arrangements, each with exactly 1 valid labelling. (`exp_n7.py cv 3` on 18 pure random arrangements: 0 positives, 0 disagreements.)
Torus: 14 triangles {i,i+1,i+3},{i,i+2,i+3} mod 7: every pair in 2 triangles, all links 6-cycles, 120 distinct labelled copies (checked); orientability not separately checked
(K7 does not triangulate the Klein bottle, Franklin).
Robustness (`exp_n7.py rob 300`, seed 13; scale planes to 1e6, add uniform integer noise of relative size rel to all 4 coefficients): SAT fraction
rel 1e-4,1e-3,1e-2: 300/300; 0.03: 291/300; 0.1: 115/300; 0.2: 22/300; 0.3: 5/300; 0.5: 0/300. SAT count == count where the original
Szilassi triangulation stays valid at every level (no other torus ever appeared).
Random 7-plane arrangements admitting a torus (`exp_n7.py frac 3000`, seed 11, SAT verified by direct checker, 0 disagreements): sphere_unif 1/3000, tangent 1/3000,
near_tangent 0/3000, gauss 1/3000, pts3 0/3000, small_off 1/3000 => 4/18000 = 2.2e-4 (95% CI roughly 0.6e-4..5.7e-4). Solutions are rare but not absent; timing ~11 ms/arrangement.

### E3 (3c) n=12, random arrangements: SAT?
`python3 exp_n12.py sat 5 90 1001 1` (6 distributions x 5 arrangements, cadical195, timeout 90 s, 1 process). Result: 30/30 UNSAT, 0 timeouts,
time 5.3-27.8 s (median 11.8 s). Proven by the solver for those fixed planes: NO triangulation of any of the 59 types / any labelling embeds the polyhedron.
(Soundness rests on the encoding; the encoding was validated in E1/E2 only on fixed triangulations and n=7 SAT; no n=12 UNSAT was cross-checked independently.)

### E4 (3c) n=12 distance to a solution
RC2 (g4, stratification options adapt/exhaust/minz) on one sphere_unif arrangement: TIMEOUT at 250 s (core-guided approach does not scale; abandoned).
Replaced with CP-SAT (ortools, 1 worker, 36 s limit, objective B above): `python3 exp_n12.py cpsat 4 45 2002 1` (6 dists x 4). All 24 solved to FEASIBLE,
lower bound 0 (no optimality proof), so these are UPPER bounds on the minimum. B (edge-face + self-crossings): min 23, median 31, max 39; V (violated triples)
min 17, median 29, max 39. Per distribution (B): sphere_unif 39,31,27,37; tangent 32,32,34,32; near_tangent 30,28,31,27; gauss 31,24,36,29; pts3 35,28,35,28; small_off 30,23,33,38.
Typical profile: 4-17 pierced faces + 13-20 self-crossings, 8-12 of 12 polygons non-simple.

### E5 (4) Annealing, asymmetric random start
`python3 anneal.py 1 sphere_unif 9` (9 min, 1 process): SA on integer plane coefficients (move: perturb one plane by relative 6e-4..0.1) with T fixed, objective B (exact),
every 250 evals CP-SAT (25 s, warm start) re-optimises T. 2250 evaluations. B: 33 (initial CP-SAT) -> 24 (V=24, 1 face-face-face point, 4 edge-face, 19 self-crossings, 8 non-simple faces).
Saved: `experiments/E-261029-05-geometry-first-sat/results/track4_anneal_sphere_unif_1.json` (planes + triangulation, exact). No candidate (B=0 never close). Not extended (resource limit).

## 2026-10-29 PI: E-PI-1 result and fixed-normals method (E1)

* E-PI-1 (single-plane exact relocation, stride 3) from HackerPoet topology_33 seed (5
  violations, trivial-automorphism map): 33 relocation steps, every step found only count-5
  cells (plateau moves, some moving a plane far); no count < 5 reached. Stopped manually.
* E1 `code/fixed_normals.py`: with integer normals fixed, existence of offsets is exact
  SMT(LRA) in z3. A first version with float cofactors was WRONG (z3 exploited rounding with
  offsets ~1e16); fixed by exact integer cofactors and bounded offsets. Szilassi control (n=7):
  normals perturbed by sigma 0, 0.05, 0.10, 0.15 -> SAT and the independent exact checker
  (planes.check_embedding) confirms embedding; sigma 0.20, 0.25 -> UNSAT. n=12 seed
  topology_33: no answer within 300 s (smoke test: UNKNOWN at 20 s).
* Overnight package `overnight/run_overnight.py` (jobs normals/sym/cube/ils) smoke-tested:
  normals s0 UNKNOWN at 20 s; ils seed 0: 4 -> 4; sym Lutz #54 C3 class 0: UNSAT in 23 s
  (unverified, no proof tools here); cube map #1: cubes time out at 12 s and split as designed.
  PySAT's cadical195 ignores interrupt() during long solves, so cubes run in killable child
  processes.

## 2026-10-29 Cross-field round 2 + night-2 pdefect candidate

* **Night-2 `pdefect` candidate pd10_0 (type 10, defect 14.6 -> 0, 127 iterations): FALSE POSITIVE.**
  Reconstructed (closure MILP with phi = 0, `torus_defect(..., return_L='full')`): edge lengths
  |a| in [1, 100] (hits the bound A = 100), planes recovered exactly (coplanarity 6e-14). Exact
  check (`planes.check_embedding`, integer planes at 1e6 and 1e8): only 1 of 12 faces simple,
  51 violated triples, 33 bad pairs; local: 52 face self-crossings, 10 multi-reflex vertices.
  With simple faces imposed (`torus_simple`, R^3, phi = 0) the same normals are INFEASIBLE
  (13 s). Lesson: zero period defect is only a necessary condition (as in the T^3 runs); the
  `pdefect` job must check `torus_simple` before raising a candidate (fixed in the job).
* Q16 screw-orbit planes: KILL (best 27 / 28, random 23-39).
* Q17 winding-number classifier (`code/q17_winding.py`): exact octant test at all 220 triple
  points; 45 of 1005 imported seeds bound a solid (w in {0,1}); Monte Carlo misses thin defects.
* Q18 GWAS on imported seeds (`code/q18_gwas.py`): no universal defect position; hotspots in
  symmetric types (type 56: two 4-vertex orbits at 83-85 %, others <= 13 %).
* **Own path, ladder (Y1, `code/ladder.py`)**: closed polyhedra with n mutually adjacent faces;
  maps generated by annealing over rotation systems of K_n (no external data), doubled
  adjacencies via diagonals; numba triple-point energy (71 us per evaluation) for annealing,
  independent pair-based check at the end. Calibration n = 7 (Szilassi must be found), then
  n = 8 on genus 2. Results below as they come.

### Queue for the user's next night script (from `ideas/cross-field-ideas.md`)
| Idea | What to run | Needs |
|---|---|---|
| Y2 difference map (RRR) | divide-and-concur over plane coefficients, per type, 30 min | implementation (not yet written) |
| Y3 rare-event levels | subset simulation on violation levels 20 -> 0 per type | implementation |
| Y6 local-search SAT | probSAT / yalsat / ddfw on the asymmetric immersion CNFs (from `immersion` job) | solvers installed locally |
| Y5 CEGAR | abstract immersion models -> exact check -> blocking clauses | incremental CaDiCaL |
| Y8 symmetry breaking by irreps | annealing in one irrep subspace at a time | group representation code |
| Y1 ladder n = 9, 10, 11 | `ladder.py fast N G ...` with G = 3, 4, 5 | ready once n = 8 is understood |
| X5 planarization flow | smooth genus-6 surface with the map -> planar faces | implementation |

### Ladder (Y1) results, 2026-10-29 (own pipeline, no external data)
* Exact verifier `code/ladder_exact.py` (rational arithmetic; map checks, distinct points, simple
  faces incl. collinear touching, exact pair intersections on each line X cap Y). Agrees with the
  independent `planes.check_embedding` on n = 7 controls (positive and perturbed negative, identical
  bad-pair and simple-face counts).
* **n = 7 (K7, torus): Szilassi-type polyhedra found from random planes in seconds, 5 / 5 runs,
  all EMBEDDED by both exact checkers.** The pipeline works end to end.
* n = 8 (K8 on genus 2, two doubled adjacencies), first runs: the annealer found float "zeros" that
  the exact verifier rejected — two loopholes, both closed:
  1. collinear doubled edges merged (the two shared segments of a doubled pair overlap); the strict
     float crossing test and the triple criterion do not see it -> explicit disjointness penalty;
  2. an overlap of faces X, Y in the GAP between their two shared edges starts and ends at corners,
     so the triple-point criterion (Lemma 5.1 analogue) is blind to it -> annealing now uses
     `pair_energy` (numba twin of the exact pair verifier, 154 us).
  With the honest energy: best 2 on 6 maps (28 restarts each; exact check: 6 of 8 faces simple).
  CORRECTION after a closer look: the two residual crossings are NOT always at the doubled
  adjacency — their location varies from map to map, so this looks like an annealing plateau,
  not a structural obstruction. Relaunched with 10 min per map on 4 cores.
  Observation for theory: X contains the gap next to the corner v2 = end of e1 iff X is reflex at
  v2; same for Y; both faces are of the same "side type" at e1 and e2 (orientation argument), so the
  local geometry at e1 and e2 is identical. Whether a doubled adjacency can be embedded at all is
  open — a clean small question.

* **Night-2 `pdefect` candidate pd37_0 (type 37, defect 12.9 -> 0, 295 its): FALSE POSITIVE**, like
  pd10_0. Exact check of the reconstructed planes: 0 of 12 faces simple, 50 violated triples, 31 bad
  pairs (38 face self-crossings, 12 multi-reflex vertices); closure + simple faces with these
  normals (`torus_simple`, R^3) is INFEASIBLE (6 s). The running night job still uses the old worker
  (no simplicity check); every ZERO_DEFECT from it must be re-checked this way.

### Ladder, continued (2026-10-29 afternoon)
* Cloud container restarts while the session idles kill background runs (several silent deaths);
  long runs now go to the user's night script.
* Exact single-plane relocation (`code/ladder_reloc.py`, 56-hyperplane arrangement per plane) from an
  n = 8 plateau configuration: every plane's best cell has energy 2 (up to 1355 ties) -> a true local
  minimum for one-plane moves.
* ILS with multi-plane kicks (`code/ladder_ils.py`): 379 kicks, no improvement (2).
* More maps (annealing, 5 min each): best 1 on one map, 2 on eight.
* **Genetic algorithm (user's suggestion; `code/ladder_ga.py`, 6 islands x 40, uniform and blend
  crossover by plane = gene, ring migration, memetic quench)**: n = 7 Szilassi found from random
  planes in 15 generations (exact: EMBEDDED). n = 8 seeded from the best-1 configuration: stays at 1
  after 266 generations. Unseeded runs on three more maps: below.
* `simple defect` MILP (`torus_simple(relax_faces=True)`): only meaningful at zero closure defect
  (otherwise infeasible); pd10_0: exactly 11 of 12 faces must be non-simple (proved, 59 s).
* Bug fixed: `period_defect()` raised NameError since 968a74f (a block meant for `torus_defect` had
  been pasted into it). The user's night-2 run predates the bug (it re-imports its own local copy).
* Night 3 prepared (`overnight/run_night3.sh`): `ladder` job (GA on fresh n = 8 maps, exact check of
  every zero) and `sdefect` job (12 faces: closure defect to 0, then non-simple faces to 0, exact check).
* **CMA-ES** (`code/ladder_cma.py`, cma 4.0.0): n = 7 solved (exact EMBEDDED). n = 8: float zeros on
  two maps, REJECTED by the exact verifier (5 and 2 simple faces, 6 and 10 bad pairs). Cause: scale
  collapse — the optimizer drove all planes towards one common point (all 20 vertices equal to 4
  decimals), where rounding noise decides every predicate (1e-12 perturbations change the energy
  0 -> 4..20). Fixed in `pair_energy`: configurations whose vertex set has diameter < 1e-3 (1 + max
  coordinate) score 99; edges shorter than 1e-6 of the diameter count as violations (1e-3 was too
  strict: it penalized genuine Szilassi realizations). All earlier results re-scored unchanged
  (n = 7 zeros stay 0, n = 8 bests stay 1-2). Third optimizer exploit caught by the exact verifier.

## 2026-10-29 evening: night-2 pdefect results (59 records, run interrupted, resumed 20:58)
* 59 records: types 0-57 once (rep 0) + pd4_1; type 58 was missing before the resume (pd58_0 arrived
  after it: defect 29.3 -> 8.14). Status: 56 POSITIVE, 3 ZERO_DEFECT (old code, unchecked).
* "Defect" = the minimum of the L1 closure residual (sum over the 66 edges of |p_head - p_tail -
  a_e d_e|) for the best admissible normals found: how far the faces are from closing up into a
  surface with those normals. 0 is necessary, not sufficient.
* Best positive defects: type 11 1.20, 30 1.67, 54 1.83, 9 2.07, 21 2.12, 23 2.30, 19 2.42,
  7 2.73, 2 3.30, 12 3.38; worst: 44 14.2, 24 14.6, 34 16.2 (one 30-min run per type).
* **pd4_1 (type 4, defect 2.785 -> 0, 86 its): FALSE POSITIVE.** `torus_simple(general=False,
  phi=0)` INFEASIBLE (26 s); reconstructed closed surface: 0 of 12 faces simple, 55 violated
  triples, 33 bad pairs (scales 1e6 and 1e8); simple-defect MILP optimum: 11 of 12 faces must be
  non-simple (proved optimal, 143 s). Independent exact check by the adversarial-verifier agent:
  see below when it reports.
* After the resume the user's run uses the NEW worker: pd5_1 was flagged ZERO_DEFECT_NOT_SIMPLE
  automatically (type 5, 20.0 -> 0, 815 its). A HiGHS console line
  "HighsMipSolverData::transformNewIntegerFeasibleSolution tmpSolver.run();" appeared once; the run
  continued normally (internal HiGHS message, no effect on results).
* Picture of the best positive defect (type 11, 1.20): `figures/type11_defect.png` / `.html`
  (`code/render_defect.py`; for the picture the MILP is re-solved with `balance_bound` = minimum
  sum |a_e| among residual <= 1.001 x optimum). The "closest" surface is far from a polyhedron: a few
  faces are stretched (|a_e| up to ~90 with the lower bound 1), the core is a heap of overlapping
  faces, 10 edges do not close. The defect is not scale-normalized, so small values do not mean
  "almost a solution"; zero defect is only necessary.
* Nevergrad (`code/ladder_ng.py`): NGOpt solves n = 7 in 379 evaluations (exact EMBEDDED);
  TwoPointsDE did not in 2 min (best 1). NGOpt on n = 8: see below (two runs crashed inside
  nevergrad's metamodel under NumPy 2; the loop now restarts the optimizer from the best point).

### 2026-10-29 night: rung 8b, NGOpt on n = 8, "beauty"
* NGOpt (nevergrad 1.0.5) on n = 8, 10 min per map: best 2, 4, 5 (worse than annealing / CMA-ES).
* **Rung 8b** (`code/ladder4.py`, exact `code/ladder4_exact.py`): K8 on genus 2 with 16 triangles +
  2 quadrilaterals = 8 faces, 16 three-valent + 2 four-valent vertices (exact concurrency built in:
  a dependent plane per quadrilateral), every pair of faces sharing exactly ONE edge. One more
  optimizer exploit caught by the exact verifier: the shared edge of two opposite faces of a
  quadrilateral routed through the 4-valent point (now penalized). First maps: best 2-3.
* **"Beauty"** (`code/beauty.py`, user's idea): margin (min distance of a triple point from a
  fourth plane), shortest edge, face fatness (isoperimetric quotient), all / diameter; beauty =
  geometric mean. Findings:
  - genuine Szilassi realizations FOUND BY SEARCH are as "ugly" as near-misses (beauty 1e-3..4e-3,
    margins 5e-5..3e-4; 300 imported 12-face seeds: median 1.4e-3, max 1.8e-2), so beauty is NOT a
    usable hard filter for candidates;
  - but it catches degeneracy (the CMA-ES collapse has beauty 0) and is a good POLISHING criterion:
    keeping zero violations, 1 min of beauty ascent makes Szilassi realizations 7-17x prettier
    (beauty 0.027-0.057, still exactly EMBEDDED);
  - the n = 8 plateau configurations polish just as well while keeping 1-2 violations
    (beauty 0.012-0.033): their remaining violations are robust, not thin degenerate artefacts.

### 2026-10-29 late: rung 8b totals and "solid first"
* Rung 8b final: 23 maps (annealing and CMA-ES, 6 min each): best 2 on 19 maps, 3 on 4. Both n = 8
  rungs (doubled adjacencies; two 4-valent vertices) plateau at 1-2.
* **Solid-first** (`code/solid_first.py`, `code/solid_search.py`; puzzle idea P7): the state is the
  planes plus a set S of bounded cells of their arrangement, so the solid is ALWAYS embedded; the
  objective counts face-structure defects (extra / missing faces per plane, non-disk faces, pairs of
  planes without exactly one edge run, non-manifold edges / vertices); the combinatorial type is not
  fixed. Validation: Szilassi solids (S = winding-number-1 cells) score exactly 0; random S on random
  planes 21-494; the 45 imported 12-face seeds that are embedded solids score 12 at best (4 planes
  carry 2 lobes, 8 extra edge runs, nothing missing, no non-manifold points).
* Search: from random planes it does NOT yet rediscover Szilassi: 8 runs (one-level and two-level
  with greedy re-polishing of S after each plane move), all stop at exactly 4 (18 of 21 pairs
  adjacent). From Szilassi perturbed by sigma <= 0.1 it repairs to 0 in 3 of 4 trials; from sigma >=
  0.2 it falls into the same 4-trap. Reading: the trap is topological (the search builds sphere-like
  solids; reaching the torus needs a tunnel, i.e. passing through much worse states). Next: genus-
  changing macro-moves (drill a tunnel of cells / add a handle of cells in one move; Rubik idea P2)
  and starting from solids of the right genus.
* **Solid-first + topology macro-moves** (`run3`: tunnel drilling = remove a BFS path of cells of S
  between two boundary cells; handle attaching = add a BFS path of outside cells; greedy re-polish;
  objective + |chi(boundary) - chi_target| / 2 with chi computed exactly on the cell complex
  (validated: Szilassi 0, embedded 12-face solids -10); restarts half from the best state):
  the trap is broken (all runs reach genus 1, best 2 within 8 min) and **one of four 15-min runs
  found a zero: a Szilassi-type polyhedron discovered WITHOUT any prescribed map**. Map extracted
  from the solid (vertices = triple points where all three planes carry boundary facets: 14);
  `ladder_exact.verify`: EMBEDDED (7 simple faces, 21 pairs, chi 0); `planes.check_embedding`:
  ok. Saved: `experiments/E-261029-20-solid-first-n7/results/szilassi_found_without_map.json`. Calibration passed;
  next n = 8 (adjacency >= 1 per pair, genus 2), then 12.

## 2026-10-29/30 night (autonomous): advisor, genus ladder, exact inner step
* Thesis-advisor subagent report (summary): stop symmetry / gluing / 4-polytope projections / more
  black-box engines / closure-first; the n = 8 rungs are poor analogues (a 2-neighbourly polyhedral map
  must be a triangulation, so rungs 8..11 need doubled adjacencies or edge+vertex contacts);
  **Mizhaev's octahedron (arXiv:2609.17700; README / index.html) is a known closed polyhedron with 8
  mutually adjacent faces, genus 3 (8 pairs share two edges)** — our earlier "would be new" claim
  was wrong for genus 3 (genus 2 open as far as we know). Our exact verifier confirms Mizhaev's
  published planes EMBEDDED, pair energy 0. Ranked directions: calibrate on Mizhaev; exact inner
  solver for solid-first + max-genus histogram; genus ladder "sphere + 6 handles" via tubes;
  OM-SAT n = 8; continuous violation depth; IPC planarization flow; over-degenerate seeds.
* **Genus ladder** (`code/genus_ladder.py`, tubes from the advisor in `code/tubes.py`): every map
  has a chain M6 -> ... -> M0 by removing tubes (6-triangle annuli); climb from the sphere with
  one-plane annealing + CMA-ES per level (12 min), seeded from the level below, exact check (non-
  adjacent faces must not meet). Results: genus 0 and 1 realized EXACTLY for types 0, 11, 30;
  **type 11 realized at genus 2** (a 12-face embedded polyhedron with 42 adjacent pairs); genus 2
  stuck at 1 violation for the others, genus 3 at 2-5, genus 4 at 9.
* **Exact inner step** (`code/solid_cpsat.py`): for fixed planes CP-SAT picks the bounded cells:
  manifold octant patterns, no diagonal 1-cells, edge = parity of the four cells, <= 1 edge run per
  pair of planes, one face per plane via the Euler characteristic of the plane's boundary region
  (= 1) plus no pinches, maximize adjacent pairs. Szilassi planes -> 21 (valid, 0.6 s); random 7 planes
  -> 15 (a simple 7-faced polyhedron). `code/solid_exact_search.py` (annealing over planes with the
  exact inner value): **n = 7 Szilassi found from random planes in 45 s**, exactly verified
  (`ladder_exact`: EMBEDDED, 14 vertices, 21 edges, chi 0). Now running on n = 12 (target 66).
* **n = 12, exact-inner solid search from random planes (no type fixed): genus 3 reached** —
  `experiments/E-261030-02-solid-first-exact-inner-n12/results/genus3_12faces_48pairs.json`: 12 simple faces, V = 32, E = 48, chi = -4,
  48 of 66 pairs of faces adjacent; `code/verify_solid.py`: EXACT EMBEDDED. Also a genus-2 one
  (42 pairs, exact) in `genus2_12faces_42pairs.json`. The search plateaus at 48 for ~1 h; a
  secondary score (slack of the best attempt at the next genus: soft extra runs / soft one-face
  Euler condition) is now used to see "almost one more handle"; a run continues from the genus-3
  solid.
* **Dead-end maps (key finding of the night).** `code/handle_add.py`: tube attachments (all 6-triangle
  annuli without interior vertices between two disjoint triangles, every alignment and orientation,
  all six cross pairs new) and `reach()` = the largest number of adjacent pairs reachable by
  attaching tubes (DFS with memo). Sanity check: maps of the advisor's tube chains (sub-maps of the
  59 neighbourly types) reach 66 at every genus. **Every polyhedron found by the solid-first search is
  a dead end:** genus-2 solids reach 54 and 60, genus-3 solids reach 54 (the first enumeration with
  only zig-zag annuli even gave 0 extensions). The free-type search drifts into maps that cannot be
  completed — this explains its plateau. Fix: the search value now includes a dead-end penalty
  40 * (66 - reach) / 6 (computed from genus >= 1; `--reach`); four such runs launched.
* Night-2 `pdefect` finished (user's machine): 170 records, 161 POSITIVE, 9 with zero closure defect
  — all false positives: the 3 early ones checked by hand (pd10_0, pd37_0, pd4_1: 11 of 12 faces must
  be non-simple), the 6 later ones (pd5_1, pd54_1, pd6_2, pd8_2, pd18_2, pd54_2) flagged
  ZERO_DEFECT_NOT_SIMPLE automatically by the new worker (closure + simple faces infeasible).
* Ladder steps with the exact solid solver and a target graph (genus 2 -> 3 for types 4, 11; genus
  1 -> 2 for types 54, 9): the soft slack toward the next level fell from 16-18 to 10-12 (and from
  99 to 14 for 1 -> 2) in 60-90 min, no zero. Level re-search with the crossing-depth energy:
  type 11 genus 2: 2 -> 1, type 4 genus 3: 5 -> 4 (no zero). n = 8 with depth: still 1.
* Night 3 revised: the genus ladder over all 59 types (job `glad`, `run_night3.sh`).
* **Genus 3 on an extendable map (glad test, 03:30-04:45 UTC, 3 workers, 8 min per level).** Type 0,
  chain 0: genus 0, 1 exact; genus 2 stuck at 1; **genus 3 realized exactly** (seeded from the genus-2
  attempt): `experiments/E-261030-03-genus-ladder-type0-genus3/results/type0_genus3_extendable.json` — 12 simple faces, V = 32, E = 48,
  chi = -4, `ladder_exact` EMBEDDED, and `reach` = 66 (all pairs still reachable by tube steps), i.e.
  the first genus-3 polyhedron that is NOT a dead end. Genus 4 of the same chain: 8 violations.
  From this polyhedron 10 tube attachments exist, 3 of them extendable (reach 66); branching ladder
  (`code/beam_ladder.py`: every extendable next handle, ordered by the start energy at the current
  planes, depth first) is running on them.
* glad test, types 0-7 (8 min per level): genus 0 and 1 exact for all; **genus 2 failed for every
  type at 1-2 violations**; type 0 nevertheless realized genus 3 (level seeded from the failed
  genus-2 attempt) - levels can be skipped. Others: genus 3 at 3-7, genus 4 at 6-8.
* The type-0 genus-3 polyhedron has exactly ONE completion to genus 6, the type-0 map itself
  (3 genus-4 maps, 3 genus-5 maps: the three remaining handles A, B, C in any combination).
  Branching ladder genus 3 -> 4 (12 min per handle): best 5 (handle A = tube (1,2,10)-(4,7,9)),
  7, 7 (the fixed chain had 8). LNS on the six planes of handle A + 2 random planes: 5 after 9 min.
  Level skipping (`code/seed_search.py`): genus 5 maps searched directly from the genus-3 planes.
* See-through test (user's tunnel question, `code/see_through.py`): Szilassi 1/1 holes see-through,
  genus-2 solid 2/2, genus-3 solid 3/3, type-0 genus-3 extendable 3/3 - all holes straight
  see-through so far.
* Climbing from the type-0 genus-3 polyhedron (05:00-05:30 UTC): polished first (beauty 6.7e-4 ->
  2.3e-2, still exact EMBEDDED; `type0_genus3_extendable_polished.json`). Genus 4 (handle A) by
  annealing + CMA from the genus-3 planes: 6; LNS: 5 (4 non-simple faces + 2 bad pairs). Level
  skipping: genus 5 directly from the genus-3 planes 10 and 12; genus 5 seeded from the failed
  genus-4 attempt: 7. Drift inside the genus-3 realization space (`code/drift_search.py`: every step
  stays an embedded genus-3 polyhedron, objective = genus-4 energy): 7-11 after 15 min (worse than
  free search). Genus 6 (type 0) seeded from the genus-5 attempt: running.
* Diversity of genus-3 realizations: 5 searches of the type-0 genus-3 map seeded from the failed
  genus-2 attempt (15 min each): 1 exact realization (`type0_genus3_extendable_b.json`, planes differ by
  up to 1.46 from the first one), 4 at 1 violation. From realization B the genus-4 start energies are
  lower (17, 18, 27 vs 27, 28, 34) and the branching ladder reached **genus 4 at 4 violations**
  (handle B = tube (0,5,8)-(2,6,7)), the best so far; handle C 6 (LNS 6), handle A 7. Genus 6 seeded
  from the genus-5 attempt of realization A: 16.
* Genus 4 from realization B, handle B: refined to "2 violations" (seed_search from the 4-attempt;
  two more 20-min refinements also stop at 2): exact check = faces 2, 3 non-simple, bad pairs (1,2),
  (1,6). Genus 5 seeded from it: 10, 11. Targeted repair (`code/repair_search.py`: anneal only the
  violated faces' planes + K random ones) launched. `ladder_exact.verify` now also lists the
  non-simple faces.
* **Correction: the "2 violations" genus-4 result is a degenerate limit, not progress.** Its shortest
  edge is exactly at the energy's short-edge guard (1.0e-6 of the diameter) and its smallest corner-
  to-plane margin is 9e-9: the optimizer shrinks features until the violations have almost zero depth
  (pair energy 2 + 2.6e-5). The honest best genus-4 attempt is 4 violations (edge 6.8e-5, margin
  1.8e-5; `experiments/E-261030-04-type0-genus4-attempts/results/type0_genus4_attempt_4viol.json`; the degenerate one is kept as
  `type0_genus4_attempt_degenerate.json`). New: `ladder.degeneracy` (shortest edge, smallest margin,
  relative) and `seed_search.py --floor` (edge < 1e-5 or margin < 1e-7 counts as a violation). The
  realized genus-3 polyhedra are genuine (exact check on rational planes; edges 1.6e-4 and 2.8e-3).
  Lesson: low plateaus (n = 8 at 1, genus 2 at 1-2) must be checked for degenerate limits too.
* Check of the n = 8 plateau for degeneracy: the 1-violation results (CMA-ES, GA seeded) have
  shortest edges 2.8e-4 to 5.1e-4 and margins 5e-5 to 1.1e-4 of the diameter, crossing depth 0.36-0.56:
  NOT degenerate limits; that plateau is genuine.
* Third exact realization of the type-0 genus-3 map (search with the degeneracy floor, 15 min):
  `type0_genus3_extendable_c.json`, healthier (shortest edge 7.5e-4, margin 2.5e-4 of the diameter);
  genus-4 start energies 18, 18, 21. Realization searches so far: 2 successes in 8 runs of 15 min.
  `--floor` now also in `beam_ladder.py` (shared `genus_ladder.use_floor`).
* Archive of type-0 genus-3 realizations: A (glad), B, C, D (`type0_genus3_extendable{,_b,_c,_d}.json`;
  4 successes in 13 searches of 15 min). Branching to genus 4 with the degeneracy floor
  (10 min per handle): C: 10 / 6 / 7; D: handle A **4** (honest: no floor violation), handle B 7 and 5
  (a second 20-min run on the arm with the lowest start energy 11), handle C 7. Floor-guarded
  refinements of the 4-attempt from B: 4; from B itself: 7. **Genus 4 plateau for type 0: 4 honest
  violations** (two different realizations, two different handles).
* Singularity check of the degenerate genus-4 limit (user's brainstorm, idea 3): the collapsing
  edges are 2-10 (ends 1, 6) and 0-2 (ends 1, 3), both at 1e-6 of the diameter. Passing through the
  singularity = dual 2-2 flip 2-10 -> 1-6; but 1-6 (and 1-3) are already adjacent, so the flipped map
  has a doubled adjacency (not orientable as a simple map): the optimizer was approaching an invalid
  configuration (faces 1 and 6 meeting twice), matching its violated pairs (1,2), (1,6).
* Exact-inner solid search started FROM the genus-3 realizations with the dead-end penalty
  (`solid_exact_search.py --init ... --reach`): all four start at 48 / reach 66 and stay there
  (no genus 4) after 12 min.
* **Night 4 prepared: job `arch`** (`code/archive_climb.py`, `overnight/run_night4.sh`): archive of
  exact realizations (genus >= 2) from night 3 + `experiments/E-261030-03-genus-ladder-type0-genus3/results/`, arms = (realization, next
  extendable handle), UCB priority 2 * genus - estimate + bonus, 25 % diversity tasks; a realization
  counts as new if its oriented matroid (495 signs of the 4-plane determinants, up to reorientation)
  differs in >= 30 signs (our type-0 realizations differ pairwise in 44-75 signs; polishing changed
  19). Test (2 workers, 3 min tasks): a new genus-3 realization in 15 s; genus-4 arms again "2" with
  edge 4e-5 just above the floor 3e-5: the same degenerate attractor (faces 1 and 6 meeting twice).
  The log now prints edge and margin of every best attempt.
* User's night 3 (in progress, 40 of 118 tasks at 11:40 local): genus 2 realized exactly for types
  1, 3, 8, 13, 14, 18, 23, 24, 26, 29; type 24: genus 3 at 1, genus 4 at 2 (to be checked for
  degeneracy with `overnight/analyze_glad.py`). Type 0 chain 0 reached only genus 1 this time (the
  same seed reached genus 3 in the test): luck and CPU speed matter, repetitions are worth it.
* Exact-inner solid search from the genus-3 realizations C and D (`--init ... --reach`, 35 min each):
  stays at 48 / reach 66; no genus 4.
* Strong degeneracy floor (edge < 1e-3, margin < 1e-5 count as violations), genus 4 from realizations C
  (handle A) and D (handle B), 15 min: 7 and 6 with edges 1.1e-3 / 1.6e-3. Archive test (25 min, 2
  workers): 8 different genus-3 realizations; genus-4 arms 2-7, the low ones at the floor (edge 3e-5).
  Conclusion for type 0: well-conditioned genus-4 attempts are 4-7 violations away; all lower values
  are the degenerate attractor.
* Depth weight in the search energy (`--depth W`: e + W tanh(depth) instead of e + 0.01 tanh(depth)),
  genus 4 from C (handle A) and D (handle B), 15 min: W = 0.3 -> 5 and 7, W = 1.0 -> 5 and 6 honest
  violations; no gain over the count-dominated energy.
* **Refinement of the genus-4 picture (type 0, handle B = tube (0,5,8)-(2,6,7)):** archive test with
  1-minute tasks found 2-violation attempts that are NOT degenerate by the floor criteria (edge 1.2e-4
  to 2.8e-4, margin 1.6e-5 to 3.3e-5), all with the SAME pattern as the degenerate one: bad pairs
  (1,2), (1,6) and two non-simple faces ({2,3} or {3,10}), depth ~0.005; the depth goes to 0 only in
  the degenerate limit. So "honest plateau 4" above is too strong: the handle-B arm sits robustly at
  2 violations of one fixed pattern, which can only be removed by degenerating (faces 1 and 6 would
  have to meet twice). Well-conditioned (edge >= 1e-3): 6-7. `archive_climb` now scores attempts with
  a degeneracy adjustment (+1 for edge < 1e-4, +1 for margin < 1e-5), also for the loaded seeds.

## 2026-10-30 (session 5): night-5 preparation after the independent review

Review `reviews/review-2026-10-30.md`: the type-0 genus-4 plateau is a Gauss-degree (normal-class)
obstruction. Work on branch `claude/practical-archimedes-e5p1fi` (= `claude/wonderful-carson-saxyck` +
this session; the night-4 branch is left untouched).

* **Gauss gate with target 1 - g** (`code/gauss_gate.py`, new): own-orientation degree, turning numbers,
  saddles, all admissible gauges (exact sign tables, vectorised over the 2^12 gauges: degree + positive
  covering), k_tau, hemisphere margin of the six handle faces; CLI `T1` over realization / attempt files
  and night-3 `glad` results. Counter names: CLASS defects here (|D - (1-g)| + faces with turning != +1),
  EVENTS in `ladder.pair_energy`, exact defects in `ladder_exact`.
  T1 on `experiments/E-261030-03-genus-ladder-type0-genus3/results/*.json` (12 s) reproduces the review exactly: all five genus-3
  realizations have own degree -2 = 1 - g, turning +1 everywhere, 2-8 admissible gauges; all 15 arms
  (5 realizations x 3 extendable handles) have degree -2 in the realized polyhedron's gauge, k_tau = 0,
  hemisphere margin 0.017-0.24; admissible genus-4 gauges: none, except 1 on the polished copy for
  (1,2,10)-(4,7,9), which reverses 7 faces. Attempts: own degree -2 (target -3), non-+1 turning faces
  [0,2,3,11] (4-violation file) and [2,3] (degenerate file), 0 and 1 admissible gauges.
  Pitfall found and fixed: the "own gauge" of an arm must be the REALIZED polyhedron's face orientation
  (links of M aligned with M + tau); the next map's polygons at the same planes give degrees 0/1 (their
  six handle faces are not meaningful polygons there).
* **Sub-maps in the OM encoder** (`omsat.Triangulation(..., submap=True)`, `Predicates.E/IN`):
  E(X,W;V) is FALSE for non-adjacent X, W; IN(X;Y,Z) for non-adjacent X, Y = parity over the edges
  e_XW plus the boundary term "P_XYZ in relint e_XZ" (no e_XY terms). Forbidden triples over all
  non-triangle triples (Lemma 5.1 verbatim). `fixed_normals_gauge.solve_gauge` uses it.
  Validation (`code/submap_validate.py`): Eval backend on the exact chirotope (planes x 1e9, gauge-
  oriented): realizations A, B, D clean (no TRIPLE / REFLEX1 / POC / GP violation, gauge literal 0 on
  every corner); negative controls: 4-violation attempt TRIPLE 4 + POC 11, degenerate attempt TRIPLE 2
  + POC 7. `solve_gauge` at A's own gauge normals (scale 1e6): **SAT in 157 s, exact verify EMBEDDED**.
* **Normals-first ladder step** (`code/normals_first.py`, new; review T3): anneal the normals within a
  radius of the seed (gauge of the six handle faces free, the other six fixed to the seed orientation)
  until the float class energy is 0 (degree 1 - g', positive covering on 2000 samples, >= 2g'+1
  saddles, no near-coplanar triple), re-check exactly (integer normals, 256 directions), then decide
  the offsets exactly with `solve_gauge`. Smoke test, A, arm (0,5,8)-(2,6,7), 3 min, radii 0.2/0.4:
  admissible normals reached in 0.5 min each (max angle 0.18-0.40 rad), **4 x UNSAT** (z3 15-84 s).
* Soundness control of the sub-map encoder (`submap_validate.py --unsat`, realization A): the three
  genus-4 maps at A's normals in A's gauge (degree -2, target -3) are **UNSAT** in 119 / 28 / 12 s, as
  the degree theorem requires; own-normal SAT also for B, C, D, polished (96-173 s, all exactly
  verified EMBEDDED). So `solve_gauge` on sub-maps is validated in both directions.
* **Gate + class logging in the climbers.** `archive_climb.py`: every arm stores T1 (`gauss` field:
  degree in the realized polyhedron's gauge, k_tau, hemisphere margin, admissible gauges, fewest reversed
  faces), every task logs degree / target and faces with turning != +1 of its best attempt; with
  `--gauss-gate` failing arms are never picked (diversity tasks run instead). `beam_ladder.py`: T1 per
  handle, passing handles first, `--gauss-gate` skips failing ones (climb_seq(gate=True)); class data
  per attempt. Test (gated archive, 2 workers, 3 min, seeds A + B): 7 new genus-3 realizations (all
  degree -2, turning +1); 27 arms, all with degree -2 and k_tau = 0 at their realization; 1 passes T1
  (realization #8, handle (0,9,11)-(3,5,10), one admissible gauge reversing 4 faces); its arm task
  ended at 7 events with degree 0 / target -3 and 5 faces with turning != +1: the event energy does not
  steer into the class, which is why the normals-first step is the main tool.
* **T1 covering must be confirmed on many directions.** `gauss_gate.admissible` now re-checks every gauge
  that passes on 64 directions on 1000 further ones (`n_confirm`). With that, the single admissible gauge
  of the polished copy (review: "one exception") is NOT admissible: all 15 type-0 arms fail T1.
* **k-targeted drift (T2, `code/kdrift.py`, new).** Plane moves that keep A's map embedded (float pair
  energy 0, exact check at the end), energy = Gauss class of M + tau in A's orientation + hemisphere term.
  First version (only k_tau, 1000 samples): arm (0,5,8)-(2,6,7) reached k_tau = -1 in 104 s, own gauge
  passed 64 directions but not 1000; z3 at those normals: UNSAT (77 s). The configuration sits ON the
  class wall: faces 5 and 7 nearly antiparallel (cos -0.992), tube vertex P_257 near infinity
  (det 0.008), hemisphere margin -0.0000. Second version (robust covering: unit determinants > 0.01 on
  3000 samples, hemisphere target -0.05; a bug in the first robust edit, which computed the degree from
  the robust counts, was fixed before these runs), 15 min per arm: A (0,5,8)-(2,6,7) **reached the class
  again (T1_PASS: own degree -3, own gauge admissible, confirmed on 1000 directions)** after 266 s, margin
  still -0.0000; A (1,2,10)-(4,7,9), A (0,9,11)-(3,5,10), B (0,5,8)-(2,6,7): k_tau stays 0, margin pinned
  at -0.0000 (the walk reaches the hemisphere boundary within seconds and cannot cross it while the genus-3
  polyhedron stays embedded).
* **Night 5 ready** (`overnight/run_night5.sh`, jobs `gate` and `n5` in `run_overnight.py`,
  `overnight/analyze_n5.py`, instructions in `overnight/HOW_TO_RUN.md`): phase 1 `gate` (T1 for every
  realized polyhedron x next handle; test 2.2 on the night-3 chains), phase 2 `n5` on W-1 cores (mix
  nfirst : kdrift : g6 = 4 : 4 : 1, 20 min tasks, z3 timeout 600 s; realizations saved and climbed at once)
  + night-4 `arch` on 1 core as the control. Smoke tests with `--results-dir` (found and fixed: the results
  directory override did not reach the spawned workers; now passed by environment).
* **Class seeds saved** (`experiments/E-261030-08-normals-first-and-kdrift-pilot/results/`): kdrift reached the genus-4 class (T1_PASS, own degree
  -3, covering confirmed) for handle (0,5,8)-(2,6,7) on realizations A (266 s) and C (142 s); both on the
  class wall (hemisphere margin -0.0000). Exact offsets at A's class seed: UNSAT (10 s); normals first around
  it (radius 0.02-0.2, tube and free gauge modes, ~16 normal sets): all UNSAT (10-44 s).
* **Positive control** (`code/nf_control.py`, A's own genus-3 map, own gauge, jittered start within the
  radius): r = 0.02 UNKNOWN (305 s timeout), **r = 0.05 SAT (174 s, exactly EMBEDDED)**, r = 0.1 / 0.2 / 0.4
  UNSAT (227 / 147 / 94 s). So even the realized map is UNSAT for normals 0.1 rad away: the normal-space
  realization region is narrow, and genus-4 UNSATs at r >= 0.1 are weak evidence; SAT instances take
  ~2-5 min. Default radii of normals_first changed to 0.02, 0.05, 0.1, 0.2 (night-5 z3 timeout 600 s).

## 2026-10-30 evening: night-3 analysis (Gauss gate on the glad results)

* Night 3 complete (118 tasks = 59 types x 2 chains): highest exactly realized genus 3 for types 39 and 53,
  genus 2 in 37 chains, genus 1 in 74; types 52 and 56 could not be reduced to the sphere (chains start at
  genus 4). Details: `overnight/analyze_glad.py`.
* `run_overnight.py gate` on 47 realizations (night 3 + experiments/genus_ladder): `results/gate/`.
  Genus-2 realizations of other types often have arms with k_tau = -1 (next map in class at the seed) and
  most arms pass T1; all type-0 genus-3 arms fail.
* Test 2.2 (review): 352 of 378 failed levels (93 %) are out of their Gauss class, 26 in class.
* `code/gate_vs_glad.py`: 110 first-step night-3 branch attempts with a gated arm. **k_tau at the seed does
  not predict the event-energy search**: mean best 2.50 (k_tau = -1, 10 attempts), 2.44 (0, 82), 2.28
  (+1, 18); the only realization (gl39_0, genus 3) came from a k_tau = 0 arm with hemisphere margin ~0
  (on the class wall). The class explains the type-0 genus-4 plateau, not the general 2 -> 3 stall.
* `overnight/run_night4.sh` rewritten (gate, then `arch --gauss-gate` on ~1/3 of the cores + `n5` on the
  rest), because the bandit ranks arms by target genus and would spend the night on the excluded type-0
  genus-4 arms. Smoke test (scratch results dir, 3 workers): gate skips the 47 gated realizations, n5 builds
  3274 tasks from 154 gated arms of 46 realizations and runs; found and fixed: `arch` recomputed reach + T1
  for all 47 realizations in one process (> 15 min before the first task) - it now takes them from the
  `gate` results (start in seconds) and its time budget counts from the job start. Re-test of arch: 47
  realizations loaded, gated arms of types 2 and 15 (genus 3) and diversity tasks run. TESTED; night 4 =
  this script (merge `claude/practical-archimedes-e5p1fi`).

## 2026-10-30 late: idea Q1 (chain-consistent normals), first test

`code/chain_normals.py`: one set of 12 gauge normals for a whole chain M0 (sphere) -> M6 (genus 6), energy =
sum over the 7 levels of the Gauss-class energy (degree 1 - g, robust covering, >= 2g+1 saddles), then
exact class check and exact offsets level by level at the FIXED normals. Run 1 (4 min anneal per type,
chain seed 1): no type reached energy 0. Float degrees per level (targets 1, 0, -1, ..., -5):
type 58 [1, 1, -1, -2, -3, -4, -5] (only the torus level wrong: handle 1 gives k = 0, handle 2 gives -2);
types 0 and 11 [0, 0, -1, -2, -3, -4, -4] (sphere and genus 6 wrong); type 24 three levels wrong.
Run 2 (8 min, other chains): below.
Run 2 (8 min anneal, chain seeds 2/3): **type 58, chain seed 3: CHAIN-CONSISTENT NORMALS FOUND** (energy 0
after 447 s; exact class check True on all 7 levels: degrees +1, 0, -1, ..., -5, robust covering, saddles
>= 2g+1) -> `experiments/E-261030-09-chain-consistent-normals-q1/results/type58_chain_seed3_consistent_normals.json`. But the bottom level,
the 12-face SPHERE M0, is **UNSAT at these fixed normals** (z3, 33 s): the class is necessary, not
sufficient, already at genus 0. Other runs one level short (energy 10): type 0 [1,0,-1,-2,-3,-4,-4],
types 11 and 58 (seed 2) [0,0,-1,...,-5].
Conclusion: Q1 part 1 works (such normals exist and are found in minutes); part 2 needs a loop: many
diverse chain-consistent normal sets, each decided exactly at M0 (~30 s), then M1, ... (statistics of the
first UNSAT level). Next: add that loop (as in normals_first.run_arm) and/or add realizability of M0 to the
normal-level conditions (e.g. the period/closure LP of the sphere map).

## 2026-11-01: nights 4 and 5 analysed (`reports/NIGHT_REPORT_2026-11-01.md`)

* arch: 818 tasks, 203 new exact realizations (archive 247: 153 genus 2, 94 genus 3 of types 0, 15, 39, 53);
  11 genus-4 arm tasks, best 4.0 events, 0 realizations. All 94 genus-3 realizations re-checked with
  `ladder_exact.verify`: EMBEDDED.
* gate: 232 realizations, own degree 1 - g on all; type 0 genus 3: k_tau = 0 on 21/21 arms; test 2.2: 93 % of
  failed night-3 levels out of class.
* n5: 432 tasks NOT_REALIZED; 12,202 exact UNSAT, 0 SAT (g6 1,486, kdrift 7,074, nfirst 3,642); 80 UNSAT at
  radius 0 (the class seed itself). kdrift: 153 T1_PASS, hemisphere margin exactly 0 on all 153.
* Night 4 lost ~8 h to laptop sleep (no `caffeinate`).
* Verdict: arch / glad / n5 / kdrift climbing DEAD at this budget; UNSAT counts have low power (positive control
  SAT only at r = 0.05, one trial). Follow-ups: control power study, pinned-margin lemma, UNSAT cores at r = 0.
* External audit v3 (owner, 2026-10-31) imported to `reviews/`; its type-0 handle-completion certificate
  (genus 3 -> 6, combinatorial only) re-run here: PASS (`verification/certificates/type0_handle_completion/`).

## 2026-11-01: restructure, DRAT regeneration, fresh-eyes audit fixes

* Project restructured into SPEC / STATUS / ROADMAP / PROTOCOL, `verify_all.py`, experiment template, CI
  (commit 72ccc52). Röst–Vígh added to the site (e7adba8).
* DRAT certificates of `sym` / `symimm` regenerated with `--keep-proofs --keep-cnf`: 50/50 CNFs and proofs
  bit-identical to the recorded SHA-256, 50/50 re-VERIFIED (`ROADMAP.md` Phase 0). Not yet published.
* Fresh-eyes audit (`reviews/fresh-audit-2026-11-01.md`), actions 2-8 done:
  * The solution check is now `verify_candidate.py --target S0`. The old `--all-pairs` accepted doubled
    adjacencies, as Röst–Vígh showed; that object is now a negative control in `verify_all`. The witness checks
    assert their genus.
  * Labels:
    * FD1, FD2 and FD8 are now PROVED-1.
    * FD6 is now EXACT, and becomes CERTIFIED after E08.
    * `results.md` is frozen.
  * ROADMAP:
    * State and Tests columns, plus an ordering rule.
    * E05 and E10 moved below the gate.
    * New row E12: external human review.
  * Process and repository:
    * One sleep rule (`caffeinate -dimsu`).
    * `run_overnight.py` keeps proofs and CNFs by default.
    * Root `CLAUDE.md`.
    * Shared agent preamble.
    * Skills `experiment-start`, `experiment-conclude`, `candidate-check`, `session-handover`.
    * `LICENSE` and `CITATION.cff`.
* Later the same day:
  * `witnesses/` added (`witnesses.json` + `export_site.py`). The site shows two exactly re-verified "Lab ·"
    models (type-0 genus 3, solid-first genus 3), and `verify_all` checks that the site matches the list.
  * DRAT certificates published on the release `state-2026-11-01` (`verification/certificates/symmetric_drat/`).
  * Branch merged into `main` and tagged.
* Research graph (same day):
  * Every idea, hypothesis and experiment is now one file with a dated ID (`PROTOCOL.md` §4). That is 108 ideas,
    24 hypotheses and 46 experiments, of which 33 are past work reconstructed with their data and 13 are planned.
  * The interactive map is `map/`; `verification/trace.py` checks the graph inside `verify_all`.
  * The old idea notes, archive, night scripts and AI reviews were removed after migration; they are in tag
    `state-2026-11-01`.

## 2026-11-01: strategy review applied; new directions queued (branch `claude/strategy-review-2026-11-01`)

* `reviews/strategy-review-2026-11-01.md` (commit 97e40a5): verdict, ranked directions, errors with file:line. Checks
  run: `verify_all --quick` ALL PASS; `k_tau` of the type-0 witness unchanged (never -1) in 40 projective charts; all
  1005 near-miss seeds re-counted (multi-reflex min 4, no immersion); `gauss_gate.hemisphere_margin` floors at 0;
  an improper C2 symmetry forces 15 zero quadruples in the uniform encoding.
* Ledger corrections: FD6 restated for rotations (improper isometries by Lemma A, `theory/theory-notes.md` addendum,
  PROVED-1, unreviewed); FD11 re-worded; DR2 drift evidence void; DR3 scope; new DR18 (arrangement first);
  `theory-notes.md` 15 -> 16 dims; `proof-no-symmetric-immersion/README.md` scope note.
* E-261101-07 concluded without compute: ARTEFACT (`CONCLUSION.md`); I-261101-03 tried.
* New ideas I-261101-08..17, hypotheses H-261101-08..14, planned experiments E-261101-16..22 (arrangement first with
  asymmetric solids on symmetric arrangements; realization-space geometry by hit-and-run; face-grouped MUS of the
  50 certified instances; barrier continuation with a non-saturating measure; incremental SAT with shared GP
  lemmas; fold-map topology of the convex region; equivelar {p,3} literature). ROADMAP queue re-ordered, E-261101-15
  promoted to a row, E-261101-04 re-scored below the gate, decision point now a three-scenario credence table.
* Process: agent preambles, `experiment-start`, `experiment-conclude`, the PLAN template and `CLAUDE.md` now require
  counter calibration and the scope of every negative statement.

## 2026-11-01 (later): follow-up of the strategy review, the "from the future" pass

* New: I-261101-18 (the face ladder is monotone, the genus ladder is not: k-face sub-instances and face-CEGAR seeds),
  I-261101-19 (Farkas-certificate descent on the normals), H-261101-15, H-261101-16, E-261101-23 (k-face
  sub-instances), E-261101-24 (Farkas pilot).
* Refined: E-261101-06 (exact covering on chambers, vertex-type patterns as cube basis; E-261101-13 merged and
  killed), E-261101-15 (cubes on the 44 vertex-type bits, LRAT on the fly), E-261101-16 (exact disk constraint;
  normals from SAT models as a third source), E-261101-17 (offsets and normals measured separately; float prefilter),
  E-261101-18 (asymmetric half moved to E-261101-23), E-261101-22 (primary reads of Bokowski-H. 8.3 and Roest-Vigh 4
  first), E-261101-08 (S1 is a goal in itself; I-261030-09 undoubling parked: a surgery, not a path).
* ROADMAP queue re-ordered: E-261101-23 and -06 first, -21 and -22 next; STATUS 3a lists H-261101-15, -16.

## 2026-11-01 (evening): primary sources read

* `literature/primary-reads-2026-11-01.md`: Bokowski-H. 2025 (full HTML text), Roest-Vigh 2026 and Mizhaev 2026
  (arXiv PDFs). The "empty set" sentence (Sec. 7.3) is the vertex version; the face version is open in print.
  Both 8-face objects have exactly 4 convex vertices (20 reflex corners, one per saddle). Mizhaev's planes and face
  walks transcribed to `literature/mizhaev2026-planes.json` and checked with `ladder_exact.verify`: EMBEDDED,
  20 single + 8 doubled pairs (EXACT, session check).
* New idea I-261101-20 (few convex vertices); E-06, E-16, E-08, E-12 and E-22 READMEs updated; literature rows
  added (bokowski-schewe2002, arseneva2024, sequin2004, schulte-wills2012); E-11 README and ROADMAP Phase 0 carry the
  justification for the e-mail to the `polyhedraproof` author and the Szeged contacts.

## 2026-11-01 (night): algorithm v2, chirotope-first realization (branch `experiment/E-261101-25-chirotope-first`)

* New engine `experiments/E-261101-25-chirotope-first/chirotope_first.py` (idea I-261101-21, hypothesis H-261101-17,
  experiment E-261101-25 pre-registered in its `PLAN.md`): SAT over the OM-SAT encoding with the signs of a
  geometric seed as assumptions, core-guided release with a greedy re-add pass (minimal correction set), realization of
  models by hinge-loss descent with analytic gradients, exact rounding and `ladder_exact.verify`, alternating
  projections, heuristic no-good blocking, optional face ladder on k-face sub-instances (`build_faces` reproduces
  `omsat.build` exactly on the full face set).
* Controls: n = 7 from random planes -> exact EMBEDDED (5/5 across modes); realizer recovers the exact chirotopes of
  the type-0 witness and a class seed from random starts in 0.3 s.
* Pilots at n = 12 (type 0): full instance under rank-3 assumptions UNSAT in 0.3 s (core ~77), then TIMEOUT once
  most assumptions are released; k = 7 sub-instance SAT in seconds with a minimal correction set of 8-9 signs, but
  the nearest embedding models did not realize (8 wrong signs): the SAT instance lacks realizability constraints.
  Details and the blocking pilot in `PLAN.md` Amendments. Night run handed to the owner (`run.sh`, 10 shards).
* Same night, later: `final_polynomial.py` (biquadratic final polynomials with an exact rational re-check; sound cuts
  in the loop) and CLD minimal correction sets added to the engine; idea I-261101-22 (exploit / explore research loop
  with a mutation quota and a benchmark gate), experiment E-261101-26 (engine benchmark ladder), `PROTOCOL.md` 8a
  (how the next experiment is chosen; a night run is part of an experiment); night run 1 of E-261101-25
  pre-registered with predictions P1-P4 in its `PLAN.md`.
* Night-6 launcher `overnight/run_night6.sh` (start / status / stop; 10 single-core processes for the M4 Pro's 10
  performance cores, each under `caffeinate -dimsu`); E-25 night settings add a 75-minute cap per seed and a
  per-step `progress.jsonl`; both runners pin BLAS threads to 1. Pilot L stopped unfinished before the night.
* Restartability: both runners skip units already recorded in `results.jsonl` (E-23 also skips larger k after a
  recorded UNSAT), manifests append on restart, `nice -n 10`; tested (skips in 0.5 s). Lessons written into the
  `overnight-run-script` skill ("Lessons of night 6").

## 2026-11-02: night 6 concluded (E-261101-23, E-261101-25)

* Both UNDERPOWERED: a HiGHS LP without a time limit in `final_polynomial.py` hung 9 of 10 shards for ~9 h
  (reproduced, fixed with `time_limit` -> `LP-TIMEOUT`); no UNSAT, no realized model, nothing EMBEDDED.
  `experiments/E-261101-23-k-face-subinstances-face-cegar/CONCLUSION.md`, `experiments/E-261101-25-chirotope-first/CONCLUSION.md`,
  `reports/NIGHT_REPORT_2026-11-02.md`; follow-ups E-261102-01, E-261102-02.

## 2026-11-02: E-261102-01 concluded (k-face sweep completion)

* 8 shards, 40 min, 4.2 core-h, no hang: k = 8 SAT for the 32 missing types, k = 9 SAT 18 / TIMEOUT 14, 0 UNSAT,
  0 realized; LOW-YIELD for exclusion on the greedy face set. `experiments/E-261102-01-kface-sweep-completion/CONCLUSION.md`.

## 2026-11-02: E-261101-26 first scope concluded (engine benchmark ladder, chirotope-first)

* Daytime, 8 of 10 shards (64 of 80 units), 5.3 core-h, no HARD-CAP: R1 16/16, R4 0/8 and 0/8, R5 0/8, R6k k = 7, 8, 9
  4/8, 1/8, 1/8; frontier R4 / R5, failures cut by `--alt 20`, not by time.
  `experiments/E-261101-26-engine-benchmark-ladder/CONCLUSION.md`.

## 2026-11-02: process changes after the first engine score

* `overnight/launch.sh start DIR CORES` (sets `SHARDS`; runners skip units recorded in any shard), commit `3e8a54b`.
* PROTOCOL §2.4 pilot gate and §2.5 grid rule, `_template/PLAN.md`; E-261102-02 blocked (`PLAN.md` Amendments); new
  rows E-261102-03 (chirotope-first, cap or wall) and E-261102-04 (genus-ladder search on the ladder). The 16 missing
  units of E-261101-26 are running on the laptop.

## 2026-11-02: E-261101-26 completed (the 16 missing units)

* Resumed with `launch.sh start ... 8`, all 80 units, 6.6 core-h in total: R1 20/20, R4 0/10 and 0/10, R5 0/10, R6k
  5/10, 1/10, 1/10; verdict unchanged (frontier R4 / R5). `CONCLUSION.md` Amendment.

## 2026-11-02: E-261102-03 and E-261102-04 pre-registered (night 7)

* E-261102-03 (`PLAN.md`, commit `c2b1ab6`): chirotope-first with the alternation cap lifted. Pilot 1 (`--alt 100000`)
  realized k = 7, 8, 9 in 34 min, then ended on the 60 s SAT timeout at k = 10 (gate not passed); pilot 2
  (`--timeout 300`) replayed it exactly and ended by TIME-CAP (gate passed). Night: 20 units x 120 min, 40-min cell
  by truncation.
* E-261102-04 (`PLAN.md`, commit `f90a1d9`): `ladder.py run --engine genus-ladder`; pilot R1 3/3, R5 seed 3 and R4
  seed 0 per map TIME-CAP at 40 min (best energy 1-2), gate passed. Night: grid R1 5, R5 6 / 40, R4 40 / 120 min.
* Both launched by the owner on night 7 (10 + 4 shards). Nothing concluded yet.

## 2026-11-03: night 7 concluded (E-261102-03, E-261102-04)

* E-261102-03 (chirotope-first, cap lifted, 35.9 core-h, 8.9 of them recomputed after a stop and restart; all 20 units complete): R4 / R5 0/12 at 120 min,
  R6k k = 8, 9 4/4 each; k = 10 realized in 3 units, 5 units ended on the 300-s SAT timeout. P1-P3 hold, P4 as amended.
  E-261102-02 killed by the pre-registered rule. `experiments/E-261102-03-chirotope-alt-cap-or-wall/CONCLUSION.md`.
* E-261102-04 (genus-ladder search, 17.8 core-h): R1 20/20, R5 5/10 at 6 min and 3/5 at 40 min (P2 fails by one
  unit; same seeds, every success within 3 min), R4 0/14. `experiments/E-261102-04-genus-ladder-engine-score/CONCLUSION.md`.
* Both scored engines fail R4. Night report `reports/NIGHT_REPORT_2026-11-03.md`.

## 2026-11-03: independent check of the three final-polynomial certificates

* `verification/certificates/final_polynomial/verify.py` (standard library): types 0 k = 9 (regenerated from the
  night-6 model), 53 k = 9, 57 k = 8 PASS, self-tests PASS; added to `verify_all`. Vertex types of the 255
  realizations (`code/vertex_types.py`, I-261101-20): no c = 4 in our data.

## 2026-11-03: strategy review under the new focus, applied the same day

* `reviews/strategy-review-2026-11-03.md`: (9, 3) focus confirmed. A flip-walk sampler (~25 min single core, every run
  <= 4 min) found 240 candidate-map classes at (9, 3) (203 admissible, 8 with a free C3), 2 at (8, 2), >= 113 at (10, 4),
  >= 22,666 at (8, 3); controls: K7 (1 class, |Aut+| 42), the 59 K12 codes with the FD3 orders, the two 8-face dual maps
  from the published data. Applied with the owner's approval: S5 queue E-261103-01 to -07 in `ROADMAP.md` (S0 queue
  parked), `STATUS.md` 3c and DR19, SPEC S5 wording (multiplicity >= 2), hypotheses H-261103-01 to -03, ideas
  I-261103-02 to -06, `ladder_exact.verify` guard against repeated corner triples (review finding 6).

## 2026-11-03: session hand-over (strategy review session)

* Commits on `claude/strategy-review-2026-11-03`: `c699387` (the review, sampler, sampled maps), `48caade` (the review
  applied: S5 queue, STATUS 3c / DR19, SPEC S5 wording, hypotheses, ideas, verifier guard), plus this hand-over
  (`CONTINUE_PROMPT.md`). No runs in flight. Next item: E-261103-01.

## 2026-11-03: E-261103-01 S5 map census

* Pre-registered at `e834e86`; all required cases and K12 control exhausted; sampled-code and independent C3
  comparisons pass. EXACT computations, coverage PROVED-1; no geometry. Counts, manifests and limitations:
  `experiments/E-261103-01-s5-map-census/CONCLUSION.md`. Next: E-261103-02; no runs in flight.

## 2026-11-03: E-261103-02 multi-adjacency OM-SAT encoder

* Pre-registered at `5dc2caa` from `e13b79e`; bounded known-object, predicate, negative and S0 compatibility
  controls pass (EXACT); extended soundness and fixed-face symmetry limitation PROVED-1. The first (8,2)
  CNF is built, not solved. Evidence: `experiments/E-261103-02-s5-omsat-multi-adjacency-encoder/CONCLUSION.md`.
  Next E-261103-03; no target run, long run, subagents, push or PR.

* 2026-11-04: E-261103-03 (8,2) stage completed after pre-registration ac2ad98 and runner c48ab73.
  Both plain formulas and free-C2 ansatzes UNSAT-VERIFIED; known-object reconstruction controls pass.
  EXACT formula decisions; geometric interpretation conditional PROVED-1. See the experiment CONCLUSION;
  (9,3) unrun, experiment remains running, no active process, push or PR.

* 2026-11-04: E-261103-03 paired C3/plain focus pilot completed after a documented panel correction; pre-registrations bc0ae0e and 0db8d8e. See its CONCLUSION and STATUS 3e for checked instance decisions, controls, resources and conditional claim boundaries. No night, push or PR.

* 2026-11-04: E-261103-03 autonomous cutoff grid (8f8132c) completed with additional checked plain decisions; CONCLUSION / STATUS 3f record resources, controls and unresolved coverage. Added a conditional C3 coverage draft and independent determinant/gauge controls; prepared a costed tranche proposal behind its explore prerequisite. No campaign or push.

* 2026-11-04: E-261103-05 registered R2/R3 explore pilot (f9b9744) passes; see CONCLUSION / STATUS 3g. Saved model replays and independent rational checks reproduce an auxiliary known-map recovery; no S5 witness or nine-plane run. Post-run export/error-path fixes preserve original provenance; E-261103-03's explore prerequisite is concluded.

* 2026-11-04: clarified continuation after the committed E-261103-05 result (4e77a88): E-261103-03 tranche activation has priority over the generic open-row fallback. Refreshed the owner's ignored local TODO; verify_all --quick ALL PASS (archive skipped), no new research run or night launch.

* 2026-11-04: E-261103-03 coverage tranche pre-registered in c707bc5, bounded runner in 697e3e5; same-path pilot and resume completed. CONCLUSION / STATUS 3h record timeouts, controls, resources, unchanged mathematical coverage and launch readiness. Production inherits the pilot without reruns; no tranche, night, push or PR launched.

* 2026-11-04: concluded the owner-run E-261103-03 new-map tranche; see its CONCLUSION,
  results/tranche_audit.json and STATUS 3i. Queue complete, LOW-YIELD, no target SAT.
  Added hash/transcript reuse to the conclusion harness; fresh DRAT replay is an explicit audit.
  Recorded on Codex/s5-coverage-tranche with prior owner launch fixes preserved; no push/PR.

* 2026-11-04: E-261103-04 representation gate pre-registered (040562a), control-loading
  amendment committed (2eeb39f), and bounded audit concluded; see CONCLUSION / STATUS 3j.
  Legacy conversion cannot retain focus-map parallel edges (PROVED-1); dart-preserving
  surgery is the next stage. Both attempts retained; geometric recovery unactivated.

* 2026-11-04: prepared E-261103-04's dated dart-preserving surgery amendment for
  pre-registration on Codex/s5-coverage-tranche. PLAN defines reversible annulus surgery,
  structural controls, simple sphere endpoints and bounded deterministic chain search.
  Diff/source-contract review only, with existing graph metadata and evidence unchanged.
  Next implement the surgery audit, then calibrate geometry under a separate amendment.

* 2026-11-04: implemented and concluded E-261103-04's bounded dart-preserving surgery
  audit (pre-registration 5725a38, implementation cfb99e2, saved checker 2ff5953).
  Gate passed, PROVED-1 supplied-input computation; CONCLUSION / STATUS 3k own scope,
  controls and resources. Compressed evidence and source-bound replay retained.
  Next register geometric recovery calibration; experiment running, no active process.

* 2026-11-04: registered E-261103-04's bounded geometric recovery amendment on
  Codex/s5-coverage-tranche. PLAN fixes known controls, seeds, time limits, labelled
  export checks and exact per-level acceptance. Next implement and exercise the
  recovery dispatch. Surgery evidence reused; no geometric search or night launched.

* 2026-11-04: E-261103-04 geometric recovery pilot concluded, UNDERPOWERED;
  pre-registration 871d8cc, implementation 5643bc5, reflected alignment amendment
  70347ad. Both attempts retained. CONCLUSION / STATUS 3l own controls, accepted
  auxiliary levels, independent two-scale checks and resources. Focus gate closed;
  conditional grid is a costed proposal only. No active run or owner launch.

* 2026-11-04: E-261103-04 conditional failed-level grid registered in b851f8c,
  implemented in 3f3aeda; actual startup returned STARTUP-PASS without optimization.
  CONCLUSION / STATUS 3m record readiness and checks. Full grid awaits explicit
  owner authorization; full-control/focus gates remain closed.

* 2026-11-04: owner authorized E-261103-04 conditional grid. Actual registered
  caffeinate/nice dispatch launched from 281881d on AC power; deterministic
  controls pass, first cell active. Collect results/recovery-grid; verdict pending.

* 2026-11-04: E-261103-04 authorized conditional grid concluded UNDERPOWERED,
  all registered cell outputs exactly rejected. CONCLUSION / STATUS 3n retain
  scope, resources and checks. Next reassess intermediate maps/chain, no active run.

* 2026-11-04: focused source review identifies the existing submap=True exact
  encoder path for the two auxiliary maps, with a loader-default caveat and
  required pinned controls. E-261103-04 CONCLUSION records the audit prerequisites.

* 2026-11-04: E-261103-04 bounded submap audit, plan 6b8d587, completed with
  passing controls: Roest-Vigh g1 OM-SAT and Mizhaev g2 formula UNSAT-VERIFIED.
  CONCLUSION / STATUS 3o record PROVED-1 scope and chain-reassessment gate; no night.

* 2026-11-04: E-261103-04 alternative first-removal audit, plan 5a2efef,
  completed: alternative OM-SAT class found, finite first-step queue exhausted.
  CONCLUSION / STATUS 3p record PROVED-1 scope; next bounded g1-descendant question, no night.

* 2026-11-04: E-261103-04 descendant audit, plan d90b404, returned CHAIN-PASS:
  checked original-labelled route with OM-SAT intermediates and sphere endpoint.
  CONCLUSION / STATUS 3q record PROVED-1 scope; next bounded geometric-control question, no night.

* 2026-11-05: assessed unfinished E-261103-04 preparation; saved audit hashes,
  SAT assignments and checker transcripts agree (CONCLUSION). Added a bounded
  intermediate-OM realization PLAN appendix; implementation/startup remain pending, no new run or night.

* 2026-11-05: executed the E-261103-04 saved-OM pilot registered in 7faeac4;
  published-top controls pass and the first Roest-Vigh g1 output passes separate
  auxiliary verification. CONCLUSION / STATUS 3r retain adapter ERROR, corrected
  gate, adversarial check and unrun Mizhaev scope; no optimization replay or night.
* 2026-11-07: E-261103-04 Mizhaev continuation (b1d2104): both alternative Mizhaev
  intermediates realized from saved OMs in 7.9 s; experiment concluded, hinge ladder
  parked (STATUS 3s).
* 2026-11-07: E-261107-01 nine-plane solid-first pilot (9fbea2a): 30 arrangements all INFEASIBLE in
  6-21 s, no 36-pair solid; LOW-YIELD@0.38 core-h, configuration parked (STATUS 3t).
* 2026-11-07: E-261103-06 embedded-first R1 pilot: 4 valid torus starts all blocked by the barrier at
  energy 84-118 after 3-6 steps; UNDERPOWERED, parked (STATUS 3u).
* 2026-11-08: E-261103-03 unit (a): the 13 unattempted 11-gon (9,3) maps at 60/120 s: 9 UNSAT-VERIFIED,
  4 TIMEOUT, 0 SAT, 0.23 core-h; prediction >= 10/13 missed; experiment stays active (STATUS 3d, CONCLUSION).
* 2026-11-08: evidence policy changed (owner): proofs checked in the run, then deleted; 377 CNF/proof files removed
  from the unpushed lab/2026-11-07 history; older commit SHAs map via `reviews/strategy-review-2026-11-08b-commit-map.txt`.
* 2026-11-08: E-261103-03 item 1 long-cap launch (solver 1800 s, 10 shards, 2.74 core-h): controls passed; 17 of 17 (9,3) plain maps
  UNSAT-VERIFIED (12 of `1^6`/`(1^4,2)`/`(1,1,2,2)` + the five (1,1,1,3) maps), 0 SAT; all 24 11-gon maps now decided; experiment stays
  active for item 5a (STATUS 3d, CONCLUSION).
* 2026-11-08: E-261108-01 arrangement-source sweep (item 4, 10 shards, 1.33 core-h): 300/300 INFEASIBLE, 0 SOLID, 40/40 controls pass; LOW-YIELD, arrangement-first parked for (9,3) (CONCLUSION, STATUS 3v).
* 2026-11-08: E-261103-03 item 5a (10 shards, 18.51 core-h, 2.36 h wall): controls passed in every shard; 158 of 158 (9,3) plain maps
  UNSAT-VERIFIED, 0 SAT, 0 TIMEOUT; all 203 admissible (9,3) plain formulas now UNSAT-VERIFIED; experiment concluded (STATUS 3d, CONCLUSION).
* 2026-11-08: E-261103-07 (10,4) cost probe (10 shards, 2.53 core-h): 20/20 controls pass; 10 of 10 plain maps TIMEOUT (6 at 300 s, 4 at 1800 s), 0 SAT; rule gives "needs a speed-up first" (CONCLUSION, STATUS 3w).
* 2026-11-09: E-261108-03 (10,4) speed-up benchmark (10 shards, 8.59 core-h, no DRAT): controls pass; kissat decides maps 96, 85, 146, 845 (UNSAT-SOLVER, 189-2749 s), best ratio 2.35x, no 10x; winner kissat, P(4) = 475 core-h; Actions calibration next (CONCLUSION, STATUS 3x).
* 2026-11-09: E-261109-01 grooved-box multiplicity control (< 0.001 core-h): k = 2, 3 (m = 3, 4) pinned positives SAT, swapped-pairing negatives UNSAT-VERIFIED, unpinned k = 2 SAT; encoder passes; item 1 caveat lifted (CONCLUSION, STATUS 3y).
* 2026-11-09: E-261109-02 independent census (seconds): growth enumerator reproduces (7,1) 1, (8,2) 2, (9,3) 240 / 203 admissible classes with identical canonical sets and automorphism data; census now two-algorithm (README, STATUS 3z).
* 2026-11-09: E-261109-03 second encoder (0.18 core-h, 8 shards): independent `enc2.py` agrees with exact geometry (0 mismatches) and decides six (9,3) maps UNSAT-VERIFIED, all controls pass; encoder caveat lifted to two encoders on six maps (CONCLUSION, STATUS 3aa).
* 2026-11-09: E-261109-04 union of two matched solids (0.03 core-h, 8 shards): controls pass; Szilassi + Szilassi (k = 4) and Szilassi + tetrahedron (k = 1), 128 samples each, 0 boundaries with 10 simple faces and genus 4; both sources parked at this resolution (CONCLUSION, STATUS 3ab).
* 2026-11-09: E-261109-05 face-contraction sieve (0.052 core-h, 10 shards, owner request): controls pass; 0 of 203 (9,3) plain formulas UNSAT on any one-face contraction; I-261108-06 parked (CONCLUSION, STATUS 3ac).
* 2026-11-10: E-261109-06 (10,4) stratum C sweep (63.84 core-h, 10 shards, one owner night): controls pass; all 358 maps UNSAT-SOLVER with kissat, 0 SAT, 0 TIMEOUT (360/360 with 845, 146); f = 7.16 prices A + B at 6.06 nights -> Actions route after week item 2 (CONCLUSION, STATUS 3ad).
* 2026-11-10: owner's decisions: compute is laptop-only (no Actions, no rented compute); harness changes approved (items 1-7 of `reviews/HANDOFF_PROMPT_2026-11-10-wedges.md` §11; wording items applied in `PROTOCOL.md` §8b, tool items listed in ROADMAP Phase 0).
* 2026-11-10: lead session, no compute, no result: handoff of the strategy session filed as I-261110-01..07, H-261110-01..03, E-261110-01..06 (PLANs for -01, -02), E-261101-08 corrected (six extra segments, not three); new week plan, queue and credences proposed in `ROADMAP.md`, STRATEGY text and SPEC S6 proposed in `reviews/strategy-review-2026-11-10.md`, all pending the owner's approval.
* 2026-11-10: owner approved the four items of `reviews/strategy-review-2026-11-10.md`: `STRATEGY.md` text (three constructive targets, laptop-only), `SPEC.md` S6, the week plan and credences ((10, 4) to 0.10 / 0.50 / 0.40; S0 table unchanged), the E-261110-02 night after its prep; applied, no compute.
* 2026-11-12: filed the owner's approved `reviews/dialogue-2026-11-10-strategy.md`: strategy, five-item week plan and queue updated;
  E-261112-01 Stage A pre-registered, E-261112-02 Stage B gated; E-261110-03/04 parked, E-261110-02 bridge gate added. No research compute.
  Existing polyhedra environment matches all requirement pins; OR-Tools import/model construction passed without Solve; handover updated.
* 2026-11-13: E-261112-01 ninth-plane Stage A (10 shards, 8.01 core-h, 49 min wall): controls pass in every shard; all 2,004
  near-copy cell orbits INFEASIBLE (UNSAT-SOLVER), 0 SOLID, 0 open; OPEN, instance scope, no family negative (CONCLUSION, STATUS 3ae).
* 2026-11-13: E-261110-02 prep: Lutz's 20 (10,3) maps imported and checked; `--target S6`; tranche imported-map mode;
  (10,2) bridge gate passes (foreign model realized, S6 PASS) after fixing the all-pairs check; controls pass; pilot
  Lutz #1, #2 TIMEOUT at 1200 s; startup check clean. Night ready (PLAN amendment 2).
* 2026-11-13: E-261110-02 S6 (10,3) night (10 shards, 20.03 core-h, 2.0 h wall, no proofs): controls pass in every shard;
  all 20 Lutz maps TIMEOUT at 3600 s, 0 SAT, 0 UNSAT; OPEN, solver-limited, escalated (CONCLUSION, STATUS 3af).
* 2026-11-13: lead review `reviews/strategy-review-2026-11-13.md` (no solver; symmetry screen of the 20 (10,3) maps) and the
  owner's decisions: S6 (10,3) first with symmetric realizations, Stage B gated by a rung-below census, two standing rules,
  no proofs in the symmetric runs; filed I-261113-01..04, E-261113-01..03 (planned, no PLAN yet); new week plan in `ROADMAP.md`.
* 2026-11-13: E-261113-01 symmetric S6 (10,3): (a) Lutz #15 with group T, 0 EMBEDDED of 816 units (family scope, reduction
  PROVED-1); (b) one owner launch, 10 shards, 0.034 core-h, controls pass: ten C3 / free C2 formulas UNSAT-SOLVER in
  seconds, 0 SAT; OPEN, no negative claim (CONCLUSION, STATUS 3ag).
* 2026-11-13: week items 2 and 3 prepared. E-261113-02: Lutz's 865 (10,2) list imported (checks pass, witness = #739),
  50 maps x 3 kissat seeds queued; pilot 6/6 SAT in seconds, bridge 0/6 realized (PLAN amendment 1). E-261110-05: encoder
  option `no_segment_disjoint`; (8,2) V2, V1 all UNSAT-SOLVER, controls pass (amendment 1). One owner launch pending.
* 2026-11-13: E-261113-02 (10,2) rung, one owner launch, 0.239 core-h: 153/153 SAT, median 0.83 s, no timeout; bridge
  16/153 realized; readings LIGHT, BRIDGE<50 %, CHEAP (CONCLUSION, STATUS 3ah). E-261110-05, 0.44 core-h: V2 UNSAT-SOLVER on
  all eight maps, V1 SAT on five (9,3) maps, UNSAT-SOLVER at (8,2); H-261110-01 weakened (CONCLUSION, STATUS 3ai).
* 2026-11-13: week item 4 prepared. E-261113-04 cube pilot on (10,4) maps 96, 85: march_cu not buildable in the session,
  so segment-order cubes (9 existing order literals of the 3 doubled pairs, 512 cubes per map); pilot 0.006 core-h,
  controls pass, four map-96 cubes UNSAT-SOLVER in 0.1-10.6 s (PLAN amendment 1). One owner launch pending.
* 2026-11-13: E-261113-04 cube pilot, one owner launch, 1.08 core-h, controls pass, calibration 0.92: segment-order cubes
  cost >= 1.07x (96) and >= 0.92x (85) monolithic kissat, 0 SAT: PARK; E-261110-06 -> one explore night at most, by a lead
  review (CONCLUSION, STATUS 3aj). march_cu built by the owner afterwards (untried).
* 2026-11-13: week item 5 prepared. E-261113-03 rung-below census: exact list of 25,531 eighth-plane cells over seven
  Roest-Vigh planes (deletions 0 and 4; rank-4 Zaslavsky counts match), Stage A worker at eight faces, map classifier;
  pre-registration `9080665e`. Pilot 50/50 UNSAT-SOLVER at mean 2.34 s, planted cells SOLID with the source map,
  projected 16.6 core-h (PLAN amendment 1). Owner day run pending.
* 2026-11-14: E-261113-03 rung-below census, owner day run, 15.97 core-h, controls pass: all 25,531 cells recorded,
  25,527 UNSAT-SOLVER, 4 SOLID (planted cells and one more per deletion), all with Roest-Vigh's map: H0, Stage B
  (E-261112-02) parked at this budget (CONCLUSION, STATUS 3ak). Week plan done.
* 2026-11-14: lead review (`reviews/strategy-review-2026-11-14.md`) and the owner's decisions: the plain S5 / S6 formulas
  carry no reorientation or mirror units; session check 10-89x on five known UNSAT formulas (not ledger evidence). New
  week plan: E-261114-01 normalised (10, 3) first, E-261110-06 (10, 4) A + B second, E-261114-02..04; I-261114-01..05.
* 2026-11-14: E-261114-02 chained bridge control concluded ADEQUATE (pre-registration `9c12d774`);
  recovery and five-map discovery arms complete, exact control checks saved. CONCLUSION, STATUS 3al.
* 2026-11-14: E-261114-01 normalized S6 prep concluded NO-DAY-RUN (pre-registration `ada4ee1c`):
  control gates pass, target pilot gate fails by TIMEOUT; item 4 next, no negative claim (CONCLUSION, STATUS 3am).
* 2026-11-14: E-261114-03 hull-vertex chart pilot concluded UNRESOLVED (pre-registration `a46658fe`):
  re-charting controls pass, all small-pilot cubes TIMEOUT; full pilot not run. Week item 2 next;
  no speedup or geometric negative established (CONCLUSION, STATUS 3an).

2026-11-14 — E-261110-06 normalized A+B prep READY for one owner night; saved controls reused, startup/restart and quick checks pass.
See `experiments/E-261110-06-s5-10-4-strata-ab-remainder/CONCLUSION.md` (NUMERICAL; no geometric negative).

### 2026-11-14 — E-261110-06 owner run concluded

COMPLETE-UNSAT-SOLVER; provenance, queue coverage and solver-log audit PASS; no geometric negative.
See `experiments/E-261110-06-s5-10-4-strata-ab-remainder/CONCLUSION.md`; item 5 next, proof-replay proposal to the lead.

2026-11-14 — E-261114-04 week item 5 completed; park the small face-group core route.
See `experiments/E-261114-04-immersion-core-8-2/CONCLUSION.md`; controls and coverage audit PASS, no geometric negative.

2026-11-16 — Lead review `reviews/strategy-review-2026-11-16.md` (session check: (11, 5) census, 3986 admissible maps).
Owner approved items 1, 2, 4, 5; item 3 (proof replay of (10, 4)) parked as I-261116-02. Filed E-261116-01..04 and
I-261116-01..04 (planned, no PLAN); STRATEGY, ROADMAP, STATUS, handover updated. No compute.

2026-11-16 — Owner's request: living paper plan `paper/OUTLINE.md` (contents, evidence levels, gaps); kept current by
`experiment-conclude`. No compute.

2026-11-16 — E-261116-01 week item 1 pre-registered: census comparison, ten stratified normalised (11,5) formulas,
size controls and bounded launcher check; owner day budget <=10 core-h. No target run yet; see its PLAN.md.

2026-11-16 — E-261116-01 preparation PASS: census matches the lead's code digest, new-size controls and actual
launcher/resume check passed; inherited controls reused. Ready for owner day run; no production price sample.
See `experiments/E-261116-01-s5-11-5-census-cost-probe/CONCLUSION.md`.

2026-11-16 — E-261116-01 owner run concluded NO-SWEEP-SYMMETRIC-SLICE; provenance/coverage audit and pricing tests PASS.
NUMERICAL, instance scope; no candidate or geometric negative, S0 probe gate not met; week item 2 next.
See `experiments/E-261116-01-s5-11-5-census-cost-probe/CONCLUSION.md`.

## 2026-11-16 — E-261116-02 preparation

PLAN registered in `46784cbc`; cube-cover and SAT pipeline gates PASS; bounded launcher reached ten shards.
Owner day launch pending; no target solve or candidate. Evidence: experiment README and `results/`.

2026-11-16 — E-261116-02 owner run: BOTH-DECIDED-UNSAT-SOLVER; formula/control/provenance audit PASS.
Registered owner-night gate passed, monolithic `kissat --sat` selected; preparation next, no geometric negative.
See `experiments/E-261116-02-s6-10-3-cube-pilot/CONCLUSION.md`.

2026-11-16 — E-261116-05, item 2 registered owner-night follow-up, PLAN `da9a862a`; preparation READY.
Queue/reuse/control gates, active launcher stop/resume, focused tests and integrated quick PASS; owner launch pending.
See `experiments/E-261116-05-s6-10-3-sat-night/CONCLUSION.md`; no production solve or geometric claim.

2026-11-16 — E-261116-05 owner run: ALL-20-DECIDED-UNSAT-SOLVER (18 fresh, #1/#2 reused); audit PASS.
No candidate, proof or geometric negative; replay idea I-261116-05; week item 5 next.
See `experiments/E-261116-05-s6-10-3-sat-night/CONCLUSION.md`.

2026-11-16 — E-261116-04 polar transfer: NO-CHART-EMBEDDED (20 HLZ realizations, 56137 charts, 0 EMBEDDED); Szilassi round-trip control passes.
I-261116-01 parked; week item 5 done. See `experiments/E-261116-04-polar-transfer-10-3/CONCLUSION.md`.

2026-11-16 — Lead review 2026-11-16b applied (owner approved all three): nine faces (S1, genus free) first by map-free
methods (E-261116-07, E-261110-03 reopened, E-261110-04 gated); (11, 5) symmetric slice E-261116-06; S6 parked after
(10, 3), replay pricing E-261116-08 (proofs for paper item D3); lemma session E-261116-09; E-261116-03 withdrawn.
No compute. See `reviews/strategy-review-2026-11-16b.md`.

2026-11-17 — Dialogue 2026-11-16-strategy applied (owner-approved): new week plan N1 (E-261117-01), N2 (E-261117-02),
P3 v2 (E-261116-07 amended), P4 probe (E-261117-03), one C3 night (E-261110-04 amended); E-261116-06 withdrawn, the
E-261110-03 gate closed; P6 pilot E-261117-04 queued; ideas I-261117-01..04 filed. No compute. See the review.

2026-11-17 — E-261117-01 (N1 Cayley census): no face-transitive cubic (9, 4) map is admissible (two pillow classes);
six classes at (8, 3) with Roest-Vigh's; controls K7, K12, Roest-Vigh passed; no formula ran; 0.017 core-h. See
`experiments/E-261117-01-cayley-census-9-4/CONCLUSION.md`.

2026-11-17 — E-261117-02 (N2 moved chart): gate passed; Szilassi control chain and negatives passed, `symbreak` is the
wrong gauge with symmetry clauses (orbit gauge is right); C2 3 x 2 + 1 recovers the Szilassi type in 37 / 13495
draws, asymmetric baseline 3 / 13490; 0.94 core-h. See `experiments/E-261117-02-moved-chart-plane-symmetry/CONCLUSION.md`.

2026-11-17 — E-261116-07 (P3 v2 census-free formula): stage A passed, L1 (7, 21) OPTIMAL in 8 s and realized; stage B
48/48 cubes UNKNOWN at caps 225 / 450 / 560 s, no model (also in the cube with Roest-Vigh and Mizhaev); gate not
passed, method parked; 5.66 core-h. See `experiments/E-261116-07-census-free-s1-ladder/CONCLUSION.md`.

2026-11-17 — E-261117-03 (P4 patchwork probe): step 0 candidate-check of the 16 S6 (10, 2) files (all pass, 13 maps);
C0 passed; amended to K = 32, n <= 9: Szilassi's chirotope patchwork, C2 realizes Szilassi's map by construction
(S5 PASS); nine-element controls UNKNOWN; 0.87 core-h. See `experiments/E-261117-03-patchwork-chirotope-probe/CONCLUSION.md`.

2026-11-18 — E-261110-04 (owner night, symmetric families at nine planes): controls passed; no nine-face hit in about
3,830 arrangements per C3 / C2 cell at E = 45, 51 (p >= ~9e-4 rejected per decided arrangement); geo boxes 0 in 551 / 557 chirotopes
at eight planes, below K13; LOW-YIELD, 63.8 core-h. See `experiments/E-261110-04-genus-free-9-10-faces-sweep/CONCLUSION.md`.

2026-11-18 — Lead review 2026-11-18 approved by the owner (`reviews/strategy-review-2026-11-18.md`): new week plan
(N1b E-261118-01, P3-sym E-261118-02, (11, 5) price probe E-261118-03, E-261116-08, P6 E-261117-04 as fallback); ideas
I-261118-01..03 filed, N4 parked; nine-face credence 0.55 -> 0.45. Owner's ideas triaged (ETH, Degen: dropped; knot
theory and one curved face: `reviews/ideas-triage-2026-11-18.md`). No compute beyond session checks.

2026-11-18 — Owner: the (9, 3) one-face deletion sieve (E-261118-04, I-261118-04) becomes week item 1, the others move
to items 2-6; knot theory dropped except its capping role; the Codex copy of `overnight-run-script` synced.

2026-11-18 — E-261118-04 (week item 1), concluded on the pilot by the owner: formula option (a) (plane S kept, own
conditions of F_S dropped); map 29 faces 5 and 8 SAT (unrealized), map 0 all TIMEOUT; full sieve priced at 40-150
core-h, not run. `experiments/E-261118-04-one-face-deletion-sieve-9-3/CONCLUSION.md`.

2026-11-18 — E-261118-01 (week item 2, N1b): 20 formulas at 9 elements (six face-transitive (8, 3) classes, mirrors of
the chiral ones), owner launch of seconds; classes 1-5 all UNSAT-SOLVER, Roest-Vigh's class SAT and realized.
`experiments/E-261118-01-face-transitive-8-3-formulas/CONCLUSION.md`.

2026-11-19 — E-261118-02 (week item 3, P3-sym): rung passed in the pilot (D2, S4 known maps unaided, realized); owner run
of 17 core-h: C3 3+3+3 at nine faces, E = 45, 51, 57, all UNKNOWN at 1 h; UNDERPOWERED, to the lead.
`experiments/E-261118-02-equivariant-census-free-formula/CONCLUSION.md`.

2026-11-19 — E-261118-03 (week item 4, (11, 5) plane-only price probe): gate NIGHT (medians about 41 s); the follow-up
ran all 20 Aut+ = 2 maps x 4 kissat seeds in the session: 80 of 80 UNSAT-SOLVER @1.0 core-h; (11, 5) closed for the
laptop. `experiments/E-261118-03-s5-11-5-plane-only-price-probe/CONCLUSION.md`.

2026-11-19 — Lead review 2026-11-19 approved by the owner (`reviews/strategy-review-2026-11-19.md`): new week plan
(E-261119-01 P3-sym power ladder with the symmetric (8, 3) slice; E-261119-02 symmetric nine-face census with per-map
formulas, the main investment; E-261117-04 P6 if its census gate fails; E-261116-09 lemmas; E-261119-03 optional);
ideas I-261119-02, I-261119-03 filed; I-261118-03 closed (mirror families outside every uniform formula), I-261118-04
parked; (11, 5) closed for the laptop; STATUS section 4 heading restored. Owner's numbering idea triaged (Q1 kept as
E-261119-03; Q2, Q3 dropped). No compute beyond session checks.

2026-11-19 — Codex second opinion reconciled and approved by the owner (`reviews/strategy-review-2026-11-19-reconcile.md`):
E-261119-01 loses its automatic C3 night (a new one needs a changed nine-plane discovery test), blocks maps by complete
paired runs, treats U2 and U3 as predictions, D 2 -> 1; E-261119-02 enumerates 0 or 3 fixed triangles with pair
multiplicity <= 3 (18 C3 demand classes, session check 0.14 s), gates C3 and C2 separately, prices one map per stratum
and adds stage B controls; P6 only if neither family advances. No compute beyond the session check.

2026-11-20 — E-261119-01 (week item 1, P3-sym power ladder): free C2 (8, 36) returned both known maps (59 s, 81 s,
realized), then UNKNOWN at 1.5 h; (8, 30) and C3 (9, 39) UNKNOWN at 1 h: discovery PASS, no refutation power; 17.5 core-h
recorded plus 8.5 in a discarded first launch. `experiments/E-261119-01-p3sym-power-ladder/CONCLUSION.md`.

2026-11-20 — E-261119-02 stage A (week item 2): symmetric (9, 4) census complete for both families, every control
exact (C3 3+3+3 118 classes, C2 4 x 2 + 1 12444; 0.24 core-h); stage B after per-stratum pricing. STATUS 3be;
`experiments/E-261119-02-symmetric-nine-face-census/README.md`.

2026-11-20 — E-261119-02 stage B pass 1 (week item 2): all 12562 (9, 4) records (C3 118, C2 4 x 2 + 1 12444)
UNSAT-SOLVER at 30 s (max 0.63 s), every control passed, the 33 pricing records replicated; 1.83 core-h, 11 min wall;
no pass 2. Next: genus 5 per the tree. STATUS 3bf; `experiments/E-261119-02-symmetric-nine-face-census/README.md`.

2026-11-20 — E-261119-02 amendment 4 (genus 5): the C3 3+3+3 census at (9, 5) is complete and empty (498 units, no exact
cover; C3 (9, 3) control exact; consistent with the Z3 one-fixed-point argument). The C2 4 x 2 + 1 (9, 5) census (priced
~12 core-h, 40 core-h cap) is the owner night. STATUS 3bg; `experiments/E-261119-02-symmetric-nine-face-census/README.md`.

2026-11-22 — E-261119-02 amendment 4 (genus 5): the C2 4 x 2 + 1 census at (9, 5) is complete (owner night 2026-11-21,
two launches, 12288 units; every control holds; 978228 map classes; ~12.4 of 40 core-h). Next: amendment 5 (per-stratum
pricing, the pass-1 price to the owner). STATUS 3bh; `experiments/E-261119-02-symmetric-nine-face-census/README.md`.

2026-11-22 — E-261119-02 amendment 5: lean runner mode (a non-control UNSAT-SOLVER unit keeps only its results line;
the (9, 4) pricing replicated exactly in it, 53 of 53 statuses and hashes), brief-only streaming census summary, and the
(9, 5) C2 4 x 2 + 1 pricing: 36 of 36 records UNSAT-SOLVER in <= 0.23 s, formula controls 180 + 180 + 36 pass. Pass 1
(978228 records) priced at ~143 core-h, ~14 h wall, ~1 GB; to the owner. `experiments/E-261119-02-symmetric-nine-face-census/README.md`.

2026-11-22 — E-261119-02 amendment 6 (owner: a random 10% first): (9, 5) pass-1 order frozen (seed 2611220601, 100
chunks), chunks 0-9 built and hash-pinned, cap 5 s, lean, 20 core-h cap; checks: the lean (8, 3) rung repeats its record
with SAT folders kept and `--all-pairs` PASS, smoke 0.50 core-s per unit. Owner launch next.
`experiments/E-261119-02-symmetric-nine-face-census/README.md`.
2026-11-22 — E-261116-09 concluded: lemmas L1-L5 PROVED-1, L6 (perturbation, degree <= 4) PROVED-1 with an exact local
check; part B (owner): no common clause-family set, SYM not needed for the priced stage-B UNSATs, GF(2) parity Lemma P
excludes 3 + 17 records exactly. `experiments/E-261116-09-uniformity-perturbation-lemmas/CONCLUSION.md`.
2026-11-22 — E-261119-03 concluded (owner exception to T + D >= 3): no face-transitive cubic (9, 7) map is
admissible (Z9 48768, Z3 x Z3 522240 valid rotations, all with repeated vertex triples); the slice is empty at genus 4
and 7. `experiments/E-261119-03-cayley-nine-faces-genus-7/CONCLUSION.md`.

2026-11-22 — Lead review 2026-11-22 approved by the owner after the three-step cycle with two blind portfolio reviews
(`reviews/strategy-review-2026-11-22-final.md`, with `-codex.md`, `portfolio-review-2026-11-22-claude.md` and
`-codex.md`): the symmetric nine-face route ends at genus 4; P6 (E-261117-04) is the main line: the (8, 3) rung with an
enrichment control on the 790 free-C2 (8, 3) maps first, then the (9, 4) census and its plain pass; the free-C2 (8, 3)
symmetric pass becomes conditional, with 862 actions (not 822); nine-face credence 0.45 -> 0.35; the C2 (9, 5)
remainder stays postponed and parity stays with the paper. Session checks only (~0.03 core-h). New week branch
`lab/2026-11-22`.

2026-11-22 — E-261117-04 stage A (week item 1, STATUS 3bk): the equivelar (8, 3) census (97 classes, 51 admissible) and
the plain sub-map formula on the 51 and on the 745 non-equivelar free-C2 (8, 3) maps: SAT only on Roest-Vigh's and
Mizhaev's maps, both realized unaided; the rest UNSAT-SOLVER; 0.18 core-h. Week item 2 has no input.
`experiments/E-261117-04-equivelar-price-pilot/README.md`.

2026-11-22 — E-261117-04 stage B (week item 3, STATUS 3bl): the equivelar (9, 4) census in 240 root-stride units
(guards raised to 9 extra edges): 4118 classes, 1071 admissible, all controls pass; 3.1 core-h.
`experiments/E-261117-04-equivelar-price-pilot/README.md`.

2026-11-22 — E-261119-02 concluded (week item 5, STATUS 3bm): the random 10 % of the C2 4 x 2 + 1 (9, 5) list, 97830 of
97830 UNSAT-SOLVER (max 2.01 s, 14.32 core-h); both power lines (< 3.1e-5 per map; at most 28 SAT formulas in the
978228 at 95 %), the 862-action note, the parity scope correction, `tests:` links removed.
`experiments/E-261119-02-symmetric-nine-face-census/CONCLUSION.md`.

2026-11-22 — E-261117-04 concluded (week item 4, STATUS 3bn): P6 stage C, the plain formulas of all 1071 admissible
equivelar (9, 4) classes UNSAT-SOLVER (0 SAT, 0 TIMEOUT, max 54.9 s, 3.43 core-h, lab run); controls pass.
`experiments/E-261117-04-equivelar-price-pilot/CONCLUSION.md`.

2026-11-23 — Lead review 2026-11-23 approved by the owner after the three-step cycle (`reviews/strategy-review-2026-11-23-final.md`,
with the draft and `-codex.md`): P6 ends at the equivelar slice; nine faces stay first behind two gates, the full (8, 3)
census and plain pass with the truncated-solid 10-element controls as step 0 (E-261123-01) and P3 with guarded
face-label breaking on the known negatives (E-261123-02); nine-face credence 0.35 -> 0.28. Session checks only
(~1.15 core-h review, cross-review checks A-F). Ideas I-261123-01 to -03. New week branch `lab/2026-11-23`.
2026-11-23 — E-261123-01 concluded (week item 1): the full cubic (8, 3) census (42122 admissible classes) and its plain
pass, only Roest-Vigh's and Mizhaev's maps SAT, everything else UNSAT-SOLVER; step 0 registered two truncated-solid
nine-face fixtures. `experiments/E-261123-01-full-8-3-classification/CONCLUSION.md`, STATUS 3bo.
2026-11-23 — E-261123-02 concluded (week item 2): P3 with guarded face-label breaking, 0 of 16 (8, 30) cubes decided at
225 s, parked (the vertex-word key failed the (7, 21) control and was repaired to the multiplicity key); both nine-face
gates closed, O5. `experiments/E-261123-02-p3-guarded-label-breaking/CONCLUSION.md`, STATUS 3bp.
2026-12-02 — E-261202-01 concluded (week item 1): (8, 4) on the C4 (112) and free Klein-four (201) map slices, all 313
plain formulas UNSAT-SOLVER, the six known arrangements INFEASIBLE at E >= 42; parked on these slices, the project
pauses after consolidation. `experiments/E-261202-01-8-4-symmetric-slices/CONCLUSION.md`, STATUS 3bq.
2026-12-09 — Owner approved the [final lead review](reviews/strategy-review-2026-12-09-final.md). E-261209-01 is planned: register the published genus-11 controls and test four seeds by exact local patches. Review commits 8f866e2e and 32a9ad5b.
2026-12-09 — E-261209-01 pre-registered (7e644d28) and stage 1 done: P1/P2 converted from the pinned release (CC BY 4.0, hashes match), all-pairs PASS (64, 96, 12, -20) in verify_all; planted selections accepted at 4 and 5 runs, rejected at 3; nesting P1 82 -> 74 cells and P2 70 -> 78 cells reproduces the other type. Stage 2 pending job permission.
2026-12-10 — E-261209-01 stage 2 done: 11,468 pure connected patches (1-4 cells, add and remove) on the four genus-11 seeds, exact verify with all pairs; controls passed (16 neutral moves with prediction = recount, Roest-Vigh negative control). Only the neutral moves are embedded; no genus <= 10. Complete controlled miss, see [CONCLUSION](experiments/E-261209-01-genus-reduction-patches/CONCLUSION.md).
2026-12-12 — Owner accepted the [cross-review](reviews/strategy-review-2026-12-10-codex.md) (530c142d) of the Dec 10 draft (982bba74). [Decision](reviews/strategy-review-2026-12-10-final.md) applied on lab/2026-12-12.
E-261209-01 embedding erratum and STATUS 3br recorded. Pure patches parked. E-261212-01 planned for the laptop, controls before eight orientation cases. No target run.
2026-12-12 — E-261212-01 pre-registered (e92fbc66) and done: all 2a controls passed at the first attempt, then P1 and P2 with inward masks 0, 15, 240, 255 at V <= 60 and all 66 pairs gave 8/8 UNSAT-SOLVER in 0.11 core-h. No model. The eight formulas are parked for planning, see [CONCLUSION](experiments/E-261212-01-inward-orientations/CONCLUSION.md).
2026-12-12 — After E-261212-01 at 7a2cb1c7 the owner approved the [paired pilot](reviews/strategy-review-2026-12-12-final.md) from [review](reviews/strategy-review-2026-12-12.md) d612744b.
[E-261212-02](experiments/E-261212-02-paired-orientations/) planned. Four new orientations, each with and without same-parent cuts. Laptop registration and execution pending.
2026-12-12 — E-261212-02 pre-registered (48eef0e1) and done on battery by owner permission: controls 8/8, then P1 masks 820, 22 and P2 masks 407, 24 gave UNSAT-SOLVER in both versions, 0.023 core-h, no model. The cut library missed its cost gate (2 wins, ratio 1.71) on very easy cases. See [CONCLUSION](experiments/E-261212-02-paired-orientations/CONCLUSION.md).
2026-12-12 — After E-261212-02 at 64ef5279 the owner approved the [bounded sweep](reviews/strategy-review-2026-12-12b-final.md) from [review](reviews/strategy-review-2026-12-12b.md) 32651b37.
[E-261212-03](experiments/E-261212-03-orbit-sweep/) planned. Allocation helper checked on synthetic inputs. Laptop registration, controls and target work pending.
2026-12-12 — E-261212-03 pre-registered (3287f687) and done: controls passed, allocation frozen (42619311), then one baseline attempt on each of the 224 remaining orientation orbits. 219 UNSAT-SOLVER, 5 UNKNOWN at the 30 s cap, 0 NOT RUN, no model, 0.327 core-h. See [CONCLUSION](experiments/E-261212-03-orbit-sweep/CONCLUSION.md).
2026-12-22 — Lead review session (`strategy-review`), night left to the session by the owner. A new search that changes planes and solid cells together found a polyhedron with 11 pairwise adjacent faces, genus 8 (S1, EXACT), registered as `witnesses/s1_11_genus8.json` with two checks in `verify_all.py` (0fe1d871). A third checker by a separate AI agent accepted it. No human review.
The same day a run near a limit with two pencils of planes found a polyhedron with 16 pairwise adjacent faces, genus 21 (S1, EXACT), `witnesses/s1_16_genus21.json`, also in `verify_all.py`; a third checker by a separate AI agent accepted it. The owner then paused the search.
Not pre-registered experiments. No hit with 9, 10, 13, 15 and 24 faces; steps, classes, near-misses and tools are in the [draft review](reviews/strategy-review-2026-12-22.md) and [its folder](reviews/2026-12-22-joint-annealing/README.md). The owner's decisions are pending. Nothing pushed.
2026-12-22 (later) — The owner accepted the new target (spectrum problem), publication of both solids in the repository and the viewer, and three nights; the note is postponed ([decisions](reviews/strategy-review-2026-12-22.md#owners-decisions-2026-12-22)). Week plan in `ROADMAP.md`, STATUS 3bv. Polished copies of both solids (same face maps, integers, narrowest gaps 2.7 times wider) registered in `witnesses/`, checked in `verify_all.py`, shown on the site.
Session runs: families of 4 and 112 face maps, shape limits, one-minute pilots at 15, 16, 19 and 20 faces, merging of two faces (2 hits from 12 to 11 faces, 16 to 15 prepared and not run), see [log](reviews/2026-12-22-joint-annealing/logs/families_shape_merge.log). The owner paused the session. Nothing pushed.
2026-12-22 — Both solids published (PR #20, `c0e81fb7`). E-261222-02 pre-registered (b3a1d81c), pilot done in 1.19 core-h: all controls passed, no near-miss at 15 faces in 1.55e9 steps, one 11-face hit with a known map. Gate: night 1 gets seven processes on 16 faces, two on 15, one on 11. See [PLAN, amendment 1](experiments/E-261222-02-fifteen-faces-by-merging/PLAN.md#amendments).
2026-12-22 — E-261222-03 pre-registered (9, 10 and 11 faces with a half-turn, one owner night, [PLAN](experiments/E-261222-03-nine-to-eleven-faces/PLAN.md)). It shares the night runner of E-261222-02. Nothing run beyond a 90 s software test.
2026-12-22 — E-261222-04, session 1 (dbae0cff, e25957be, 97aefa25 and the commit of this entry): the 16-face solid lies in a limit with four bundles of nested planes; a class of lines ("fan") tells which planes work. The class named for k = 6 gave a solid with **24 pairwise adjacent faces, genus 55** (S1, EXACT), `witnesses/s1_24_genus55.json`. The frame pattern stops at four lines. About 2 core-hours beside the night run. See [README](experiments/E-261222-04-the-rule/README.md), STATUS 3bx.
2026-12-22 — Week item 5 done: S1 for any n in `SPEC.md`, STATUS FD12 (5 and 6 faces, PROVED-1) and 3bw (the preprint arXiv:2612.22739v1 on S0, CLAIMED; five extra 12-face types), literature row. E-261222-02 night 1 was started by the owner at 16:27 with eight processes.
2026-12-23 — E-261222-04 done (session 2: b5fc815f, b495469e, a4fcbb2a, d553b77c): one formula gives a closed polyhedron with n pairwise adjacent faces for **every even n >= 8** (S1, PROVED-1, read in three rounds by a second AI system, no human). Solids with 10 faces (genus 6) and 12 faces (genus 10) registered. Odd n: exploratory tests, no hit. See [CONCLUSION](experiments/E-261222-04-the-rule/CONCLUSION.md), STATUS 3by.
2026-12-23 — E-261222-02 night 1 (owner launch, 79.9 core-h, valid control): no solid with 15 faces; five with 16 faces, all in the known family, one new face map; the family has at least 128 face maps, not 112. No second night. See [CONCLUSION](experiments/E-261222-02-fifteen-faces-by-merging/CONCLUSION.md), STATUS 3bz.
2026-12-23 — E-261223-01 done (a324cf59, 35297edf and the commit of this entry): **no solid with nine pairwise adjacent faces has a symmetry**, at any genus (S1; two formulas CERTIFIED with `cake_lpr`, argument PROVED-1, FD14). The first check of the proofs did not count: `lrat-check` turned out to be unsound. Nine faces without symmetry: too expensive for this method. See [CONCLUSION](experiments/E-261223-01-nine-faces-one-formula/CONCLUSION.md), STATUS 3ca.
2026-12-23 — E-261223-02 done (689084b4 to d0ca7ef3 and the commit of this entry): growth over two frames gave no solid with 9, 13 or 15 faces and excludes none. Eight faces with two frames completely searched: only the two known solids (UNSAT-SOLVER). A late control showed that two frames are common in random sets of 11 and more planes, so the idea says little there.
Nine faces with two frames as a whole: at least 1,100 core-hours, not proposed. See [CONCLUSION](experiments/E-261223-02-growth-over-two-frames/CONCLUSION.md), STATUS 3cb. E-261223-03 (13 faces with a rotation by 120 degrees) pre-registered.

2026-12-23 — E-261223-03 pilot (17189540, 774d6feb, 8acaeb37, 93a910c7 and the commit of this entry; 3.9 core-hours of annealing and about 99 core-minutes of formulas): no solid with 13 faces and a rotation by 120 degrees; two exact near-misses with 75 of 78 pairs adjacent. Formulas around near-misses give solids at 11 faces (72 from one near-miss, known face maps).
Next: a runner that alternates both, before any night. See the [README](experiments/E-261223-03-thirteen-faces-threefold/README.md), STATUS 3cc, idea I-261223-07.

2026-12-23 — E-261222-03 (9, 10 and 11 faces, one night) cancelled by the owner before any run: 10 faces are known (FD13), nine faces with a half-turn are impossible (FD14).

2026-12-23 — Publication, at the owner's word: the solids with 10 and 12 faces are in the viewer; the four proof texts (every even n, nine faces, five and six faces, parity) moved to [`/proofs`](../../proofs/README.md), pointers stay in the old places; the main README lists all findings. Polishing of 14 and 24 faces planned (ROADMAP 4c).

2026-12-23 — E-261223-03 done (f2525140, bd9ee3da and the commit of this entry; 7.2 core-hours): no solid with 13 faces and a rotation by 120 degrees. Annealing with formulas in turn is 1.9 times as fast as annealing at 8 faces, 3 was asked, so no night. See [CONCLUSION](experiments/E-261223-03-thirteen-faces-threefold/CONCLUSION.md).
Two new experiments: [E-261223-04](experiments/E-261223-04-odd-bundles/README.md) (344e76a1, running), [E-261223-05](experiments/E-261223-05-growth-from-plates/README.md) (planned): solids with 11 faces have positions with thin plates, a possible seed for 13.

2026-12-23 — E-261223-04 done (344e76a1 and the commit of this entry; 0.63 core-hours): no solid with nine faces in bundles of 3, 2, 2, 2 near a tetrahedron (UNSAT-SOLVER). A regular pattern of outer and inner sheets in all known solids with 7, 8 and 10 faces leaves four natural cases for nine, idea I-261223-09. See [CONCLUSION](experiments/E-261223-04-odd-bundles/CONCLUSION.md).

2026-12-23 — E-261223-05 done (968164d3, 1adecaf0 and the commit of this entry; 1.9 core-hours): no growth from solids with 11 faces and thin plates to 13 faces (10 cases) or 15 faces (5 cases), all complete (UNSAT-SOLVER), controls passed. See [CONCLUSION](experiments/E-261223-05-growth-from-plates/CONCLUSION.md).
E-261223-06 pre-registered (002c94b9): nine faces in the empty place between the known solids with 8 and 10 faces. It waits for the owner's permission.

2026-12-23 — E-261223-06 done (ca147239 and the commit of this entry; 3.5 core-hours): no solid with nine faces near a tetrahedron with a solid inside in 38 complete cases (UNSAT-SOLVER), one case open, controls with 8 and 10 faces passed. See [CONCLUSION](experiments/E-261223-06-nine-between-eight-and-ten/CONCLUSION.md).
E-261223-07 pre-registered (c17a9a1d) and started: nine faces in the pillar form with the same order of the planes at two edges ([I-261223-10](ideas/I-261223-10-pillar-form.md)).

2026-12-23 — E-261223-08 done (6b76c7a9, 4c9c0683 and the commit of this entry; 1.9 core-hours): exactly two solids with eight pairwise adjacent faces and one with seven, for every genus, by going through all 2,628 and 11 simple arrangements (UNSAT-SOLVER for the rest). See [CONCLUSION](experiments/E-261223-08-all-solids-with-eight-faces/CONCLUSION.md).

2026-12-23 — Cleaning (owner): the home folder of the laptop stood in 1,442 tracked files (command lines and logs of earlier runs), it is now written as `~`. Nothing else in these files changed. The checksums that were recorded for them were replaced by the new ones, 1,093 places in all; [old and new checksums](verification/checksums-2026-12-23.json). Nine source files now find the repository by themselves. The files as they were written by the runs are in the git history up to 895dfbae and 594f6de7.

2026-12-23 — E-261223-09 done (594f6de7 and the commit of this entry; 6.5 core-hours): nine faces as a union of five tetrahedra, 561 of 975 systems empty, 414 open after 45 s, no solid. Replaced by E-261223-10, which goes through all 9,276,595 arrangements of nine planes. See [CONCLUSION](experiments/E-261223-09-nine-faces-from-few-pieces/CONCLUSION.md).

2026-12-23 — E-261223-10 stage 1 (17:27 to 17:42, 6 processes): 220,000 of 9,276,595 arrangements of nine planes and all 16,621 that contain an arrangement with an eight-face solid, no solid with nine faces; reviewed by Codex before the night. A fresh session found that every known solid with 8 or more faces has exactly one core tetrahedron ([I-261223-16](ideas/I-261223-16-core-tetrahedron.md)).

2026-12-23 — Session after the start of E-261223-10 (stopped by the owner at 860,000 of 9,276,595 arrangements, no solution so far). [Parity text](../../proofs/parity.md#correction): Lemma 3 was false as written, found by Codex; Lemmas 2 to 5 rewritten and accepted by it, no result changes. Solid with 14 faces, genus 15, polished and in the viewer (ROADMAP 4c, STATUS 3by). The viewer got a flight through the holes (owner's idea).

2026-12-23 — Evening session, exploratory ([results](reviews/2026-12-23-fresh-look/README.md), [survey](reviews/2026-12-23-fresh-look/SURVEY.md)): repair plane for 11 faces (I-261223-17); solids with 10, 12 and 14 faces without symmetry in seconds, none with 13 or 15; closed solids on 9, 13 and 15 planes with all pairs of planes adjacent but two faces on some planes (I-261223-18). Second program for nine faces ready (E-261223-11). Viewer: thicker 16, more compact 10 (ROADMAP 4c done). `on_planes.py` repaired for eleven planes. The owner stopped E-261223-10 at 51.3 % and started it again before midnight.

2026-12-24 — After midnight, exploratory: the order of the planes on the edges of the core tetrahedron is one and the same for 39 solids with 11 faces and for 16 with 10; necessary so far, not sufficient ([I-261224-01](ideas/I-261224-01-words-on-the-core-edges.md)).

2026-12-24 — E-261223-10 done (5e11c7ac, a3f03e19 and the commit of this entry; 58.0 core-hours): **none of the 9,276,595 arrangements of nine planes carries a solid with nine pairwise adjacent faces**, any genus (UNSAT-SOLVER, one program). See [CONCLUSION](experiments/E-261223-10-all-arrangements-of-nine-planes/CONCLUSION.md), STATUS 3ci. The owner started the second, independent program (E-261223-11) at 05:22. E-261223-07 killed before its night, its class is covered.

2026-12-24 — Morning, exploratory ([results and failures](reviews/2026-12-24-balanced-planes/README.md)): the planes of the known solids are *balanced*, every triple point has half of the other planes on its inner side ([I-261224-02](ideas/I-261224-02-balanced-planes.md)); an exact search with symmetry for up to 16 planes; 11 faces from nothing in under a minute on one core. Short searches for 13 and 15 faces with a half-turn: none.

2026-12-24 — E-261223-11 done (b5494775, 85c7f9a7 and the commit of this entry; 45.3 core-hours): the independent program finds no solid with nine faces in the same list either (UNSAT-SOLVER, now two programs). See [CONCLUSION](experiments/E-261223-11-nine-planes-second-program/CONCLUSION.md), STATUS 3ci.

2026-12-24 — Nine faces, at the owner's word: the list of arrangements and the cells that both programs share are right, checked by an independent program ([CONCLUSION](experiments/E-261223-11-nine-planes-second-program/CONCLUSION.md)); the argument is written ([proofs/nine-faces.md](../../proofs/nine-faces.md)) and refereed by Codex ([REVIEW](experiments/E-261223-11-nine-planes-second-program/REVIEW.md)); both README files say "none found" instead of "open".

2026-12-24 — Afternoon, exploratory ([results and failures](reviews/2026-12-24-balanced-planes/README.md#the-same-afternoon)): no night with the balanced search, its control on 12 faces failed and 15 planes are too expensive; every solid with 11 faces has two removable planes, the other ten are balanced and always of one type; next idea [I-261224-03](ideas/I-261224-03-fifteen-faces-in-two-steps.md).

2026-12-24 — Evening, nine faces published at the owner's word ([proofs/nine-faces.md](../../proofs/nine-faces.md)): all runs of `shared_check.sh` right, the published commands and the start of both full searches tested in new clones ([REVIEW](experiments/E-261223-11-nine-planes-second-program/REVIEW.md)). Repaired: commands with remarks failed in the standard shell of macOS, `solids9.cpp` did not compile on Linux.

2026-12-24 — Found while checking the scale in the main README: the formula for even numbers of faces gives the Röst–Vígh map at eight faces, not the one of Mizhaev ([`eight_faces.py`](experiments/E-261222-04-the-rule/eight_faces.py), exact). The main README got a new, short form with pictures and the scale.

2026-12-24 — Night, at the owner's word: the rating in the main README is now 100 points minus what is not perfect, measured by [`scale.py`](../../images/scale.py) on the solids of the page; every solid of the viewer links its papers, pages and files; the solid with 11 faces opens from the side from which one can look straight through six of its eight holes (the most among 5000 directions, NUMERICAL). `CITATION.cff` describes the present project. Release `state-2026-12-24`; the release of 2026-11-01 stays for the certificates.

2026-12-24 — Late evening, strategy review (item 16) begun and paused by the owner before the draft: [notes](reviews/strategy-review-2026-12-24-notes.md). Exploratory checks beside it ([results and failures](reviews/2026-12-24-words-for-fifteen/README.md)): from the solids with 8 faces a search over the orders of the planes on the core edges finds all solids with 11 faces by itself; the same from 12 to 15 only looked at, no solid. For 13 and 15 faces most rotation groups are excluded by complete random scans (NUMERICAL); open are the half-turn, the threefold rotation, and two unfinished scans.

2026-12-25 — Night and morning, item 16: [draft of the strategy review](reviews/strategy-review-2026-12-25.md) written, with exploratory checks beside it ([results and failures](reviews/2026-12-25-blocks/README.md), NUMERICAL). The known solids with 11, 12 and 16 faces are smaller solids laid over solids with 7 or 8 faces with four common planes; this suggests 15 = 12 + 3 and 13 = 10 + 3. No solid with a new number of faces. A rotation of order four or more needs n divisible by that order (PROVED-1).
Also: [50 planted errors](reviews/2026-12-25-planted-errors/README.md) in the two nine-face programs show three gaps of the old controls and close them; the programs that ran pass the new controls. A control of `scan.cpp` that had passed by luck is repaired. The backlog of the strict problem is parked (118 ideas, 30 hypotheses, 20 experiments).

2026-12-25 — The owner said yes to the four questions of the draft: text of the strategy, two nights for 15 faces, a pilot in Lean after them, the lemma on rotations in `/proofs`. [The page](../../proofs/rotations.md) is written, with a small addition: n >= 2k (PROVED-1, read by no second AI system).

2026-12-25 — The lemma on rotations is in the ledger (FD15) and on the map ([I-261225-04](ideas/I-261225-04-symmetry-as-a-filter.md)); its page now also says which symmetries are left for odd n. The reports of the two fresh sessions ([a](reviews/2026-12-25-blocks/reviewer/fresh-a.md), [b](reviews/2026-12-25-blocks/reviewer/fresh-b.md)) and of the planted errors are kept. No runs.

2026-12-25 — Evening, item 16 closed: [final version](reviews/strategy-review-2026-12-25-final.md) of the strategy, approved by the owner and applied (`STRATEGY.md`, week plan in `ROADMAP.md`, STATUS 3cj and DR20, E-261225-01 planned). [Checks](reviews/2026-12-25-final-checks/README.md), 1.3 core-hours, NUMERICAL: the search for 15 faces was nearly blind because every walk began at the same planes (`BURN` in `glue.cpp` repairs it), the control with 12 faces was not blind, the limit of 12 exceptions loses the known solids. No solid with a new number of faces.

2026-12-25 — E-261225-01, item 1a: PLAN and runner (d440b0f2), then the day part, 10.84 core-hours on 8 cores. Control passed (24 walks with a solid with 11 faces), no solid with 15 faces over the solid of the even rule. [Amendment 1](experiments/E-261225-01-beam-on-twelve-faces/PLAN.md#1-day-part-item-1a-2026-12-25-control-passed-no-solid-with-15-faces). Night 1 is ready for the owner's start.

2026-12-26 — E-261225-01, night 1: 78.2 core-hours, valid control (34 walks with a solid with 11 faces), no solid with 15 faces at the first places of all 494 types. One control solid was refused by a fault in our own check, now repaired. [Conclusion](experiments/E-261225-01-beam-on-twelve-faces/CONCLUSION.md). Night 2 is ready.

2026-12-26 — Item 3 of the week plan, first session: all 12 known types with 11 faces are one shape over the rule (2, 2, 2, 2), with nine numbers and 119 common inequalities; the beam uses one sheet of each plate; an example with coefficients up to 16 ([page](reviews/2026-12-26-why-the-beam-fits/README.md), about two core-hours). E-261226-01 planned (13 and 15 faces). Item 2: its control costs more than one core-hour for a hit, stopped by its kill rule. Item 4: both nine-face programs pass all six controls. New for every long run: `overnight/preflight.sh` (ruff, shellcheck, exact checks on hard known solids, short units with array and overflow checks).

2026-12-26 — E-261226-01: 8.2 core-hours, both controls valid (64 types with a solid with 10 faces, 20 with 12), no solid with 13 or 15 faces from the 30 known solids with 11 faces. The way to 13 is closed for planning. [Conclusion](experiments/E-261226-01-thin-plates-with-four-sheets/CONCLUSION.md). Night 2 of E-261225-01 has been running since 15:07.

2026-12-26 — Item 5 of the week plan, first session: the definition in Lean 4 with Mathlib, committed before any proof; then checked proofs that solids with 4, 7 and 10 pairwise adjacent faces exist, and tests with objects that must be refused ([page](lean/README.md)). Next: a second session reads the definition back.

2026-12-26 — E-261226-02, at the owner's word: walks from random planes led by the number of missing pairs found 17 solids with 11 faces in 5.0 core-hours (gate 15), all on known types of planes. [Conclusion](experiments/E-261226-02-missing-pairs-as-temperature/CONCLUSION.md). The owner stopped night 2 of E-261225-01 for it at 15:53, after 70 of 720 units; it goes on with the same command.

2026-12-26 — Item 5, second session: the definition in Lean read blind by a fresh session (Opus high). Verdict: it says S1. Two comments corrected, two tests added, the definition unchanged ([page](lean/README.md)).

2026-12-26 — Lean: the solid with 11 faces proved too. A wrong sign in the helper plane `join` made the search for paths miss them; no proof was affected. The contours of the even rule (k, 2, 2, 2) written as explicit sequences, equal to the exact solids for n = 8 to 20; [plan for a proof in Lean](lean/EVEN_RULE.md).

2026-12-26 — E-261226-03: descents from glued solids, 5.0 core-hours. Control passed (17 solids with 11 faces in one core-hour), no solid with 15 faces, best walks at 4 missing pair orbits. [Conclusion](experiments/E-261226-03-descent-from-glued-solids/CONCLUSION.md).

2026-12-26 — Two fresh AI sessions without our ideas ([page](reviews/2026-12-26-fresh-look-15/README.md)). One found the hub: a recipe that builds solids with 11 faces from the planes of solids with 7. Repeated with our own programs, 158 solids from 3,600 plane sets, all exact. No solid with 15 faces.

2026-12-26 — The hub taken apart ([page](reviews/2026-12-26-hub/README.md)), well under one core-hour: exact limit, the 12 types with 11 faces are 3 x 2 x 2, closed under single mutations except for 8 sign patterns without known planes. Descent inside the limit: 7 faces at once, 11 blindly (2 solids in 100 s), 15 not reached.

2026-12-26 — Evening, hand-over: [briefing](reviews/2026-12-26-for-the-next-session.md) with the finds of the day, ten points that may be wrong and the ideas in order; week plan items 6 to 10 added at the owner's word. Night 2 of E-261225-01 runs on 6 cores since 18:19.

2026-12-26 — E-261225-01, night 2: stopped by the owner at 19:59 after 188 of 720 units (16.0 core-hours, valid control, no solid with 15 faces). The form 12 + beam is parked at 105 core-hours. [Conclusion](experiments/E-261225-01-beam-on-twelve-faces/CONCLUSION.md#night-2-2026-12-26-stopped-after-188-of-720-units-no-solid-with-15-faces).

2026-12-26 — Week plan item 6 ([page](reviews/2026-12-26-judgement/README.md)): the ten doubts of the briefing checked. The eight open sign patterns have no planes (EXACT), two counts of types corrected, the fault of `hubwalk.cpp` repaired, E-261226-03 underpowered at 15 faces, the hub weak as an explanation. By the way a **solid with 12 faces and genus 8** ([witness](witnesses/README.md#s1-with-12-faces-genus-8-provenance-and-scope)). Item 8 (site of fransys-code) read: no solid with 11 faces there.

2026-12-26 — E-261226-04, two parts by day: 80 units, 13.1 core-hours, 64 solids with 12 faces (genus 8, 10 and 11), none with 11, 13 or 15 faces. Tight hubs are not better than .02. No night for 13 and 15 with this annealing; 12 faces with 7 holes stay open. [Plan with results](experiments/E-261226-04-annealing-without-filters/PLAN.md). The solid of genus 8 got the shape chosen by the owner for the site.

2026-12-27 — E-261227-01: complete lists of types of planes. 12 faces with three half-turns: 7.77 million types, 759 with a solid, only P1 and P2, 11 holes. 10 faces with a half-turn: 3.29 million types, no solid. [Conclusion](experiments/E-261227-01-twelve-faces-three-half-turns/CONCLUSION.md); the list for 15 faces with a threefold axis and three half-turns still runs.

2026-12-27 — E-261226-05 ended after 29 of 189 units (4.9 core-hours): no 13 faces, no 12 faces with fewer than 10 holes; the half-turn is the wrong class for 13. [Conclusion](experiments/E-261226-05-walks-in-the-hub/CONCLUSION.md). E-261226-04 closed ([conclusion](experiments/E-261226-04-annealing-without-filters/CONCLUSION.md)).

2026-12-27 — E-261227-02: 158 units, 10.6 core-hours, controls 220 solids, none with 13 or 15 faces; nearest 101 of 105 pairs. [Conclusion](experiments/E-261227-02-new-sheets-led-by-missing-pairs/CONCLUSION.md). Side results of the night (price of excluding 7 holes, two surfaces with six curved faces by Codex, spiral order): [page](reviews/2026-12-27-night/README.md).

2026-12-27 — Week plan item 14, sources: the report of Codex checked at the sources; five entries added to the [literature](literature/README.md). The first solid with 8 pairwise adjacent faces was published by R. Mizhaev on 2020-04-29 (OSF, version 5), EXACT with our checker; the public README said 2026 and is corrected.

2026-12-27 — E-261227-01, amendment 1: 15 faces with a threefold axis and three half-turns, 7,715,353 types of planes (1.2 % of the last random sets new), no solid; experiment concluded. Night page: a count of edges and corners for a threefold axis (PROVED-1), small trials with their controls, 14 faces not from the solid with 8 holes ([page](reviews/2026-12-27-night/README.md)).

2026-12-27 — E-261227-03: 12 faces with a threefold axis, 6.45 million types of planes, nearly all, no solid; 13 faces with this axis, 1,523 walks, none, control failed (underpowered). 11 core-hours. [Conclusion](experiments/E-261227-03-threefold-axis-all-types/CONCLUSION.md). New in [rotations](../../proofs/rotations.md#order-3-what-the-numbers-allow): a count for rotations by 120 degrees (PROVED-1, read by a second AI system).

2026-12-27 — Day session, by the word of the owner: repeat what helped when solids were found. Trials under an hour each, about 30 core-hours (estimate), no solid with 13 or 15 faces. 15 faces with 103 of 105 pairs (genus 17) and 12 faces with 62 of 66 pairs (genus 6), both EXACT, not solutions. New: an oracle for one face map in seconds, growth with shared states, one formula for all face maps with a half-turn. A list of 2,629 maps with 13 faces, 8 holes and a threefold axis: all UNSAT-SOLVER. [Page](reviews/2026-12-27-day/README.md), STATUS 3cq.

2026-12-27 — Review of the night's pages by Codex: the pattern at 10 faces was chance (7 of 123 further states break it), shares of undecided searches added to E-261227-02, a data race in `scan.cpp` closed, claims in STATUS 3cp made weaker.

2026-12-27 — PR #33 (near misses, one formula, the solid with 12 faces and 8 holes in Lean), release `state-2026-12-27`, PR #34 (a count of guesses corrected) and PR #35 (15 planes with all 105 pairs adjacent and two faces in two pieces, in the viewer), each at the word of the owner.

2026-12-27 — Evening session, about 12 core-hours (estimate): guesses of outlines, the rule from 7 to 11 faces and other axes in the one formula, no solid with 13 or 15 faces. The near-solids of the day hold no solid with 11 faces and their region is nearly used up ([page](reviews/2026-12-27-day/README.md#evening-why-the-best-near-solids-lead-nowhere-and-a-faster-step)). New step for the growth; [E-261227-04](experiments/E-261227-04-fifteen-from-eleven/PLAN.md) prepared for the night.

2026-12-28 — E-261227-04 concluded ([conclusion](experiments/E-261227-04-fifteen-from-eleven/CONCLUSION.md)): no solid with 15 faces in 60 core-hours; 13 new face maps with 16 faces (EXACT); the code on the axis ([I-261228-01](ideas/I-261228-01-pattern-on-the-axis.md)).

2026-12-28 — The even rule proved in Lean ([page](lean/EVEN_RULE.md)): a closed polyhedron with n pairwise adjacent faces for every even n >= 8; built twice from nothing, accepted by con-leche and con-ron.

2026-12-28 — E-261227-04, amendments 12 and 13: walks from the new solids give 253 face maps with 16 faces (EXACT), none of the known family (H-261222-02 supported); 12 faces with 7 holes: the control failed, no statement.

2026-12-28 — Strategy review ([report](reviews/strategy-review-2026-12-28.md), [checks](reviews/strategy-review-2026-12-28-checks/README.md), about four core-hours), approved by the owner: odd n wait for a reason on paper, 12 faces with 9 and 7 holes next. Two laws without an exception in 751 solids (NUMERICAL), three codes with 16 faces foretold and found (31 face maps, EXACT), the search for 7 holes of the night void by parity. STATUS and ROADMAP split into a short current part and archives.

2026-12-28 — A second AI system with its own programs checked three claims of the strategy review: the parity of holes with silent pairs (PROVED-1), the two laws (NUMERICAL, 1,117 records, no exception), the 31 maps of the foretold codes (EXACT). All hold ([page](reviews/2026-12-28-three-claims/README.md)).
