# Roadmap: the experiment queue

**Focus approved 2026-12-22: the spectrum problem.** For which n does a closed polyhedron with n pairwise adjacent
faces exist (S1 at any n, genus free)? Solved for every even n (n >= 8, STATUS 3by, PROVED-1); of the odd n only 7 and 11 are known, and nine has no solid in a complete search with two programs (STATUS 3ci, UNSAT-SOLVER). Work of the week:
[week plan](#week-plan-15-faces-by-gluing-2026-12-25). The search at twelve faces and genus at most ten has ended
without a hit and with five orbits unresolved (STATUS 3bu). Its pilot cases, the imported cut library, the pure
patches and the tested (8,4) slices remain parked (STATUS 3bt, 3bs, 3br, 3bq).

Nine faces were parked by the owner (O5, 2026-11-23; STATUS 3bo, 3bp); the night they were to return for (E-261222-03) is
cancelled (owner, 2026-12-23). No nine-plane sampling night without a measured rate one rung below (E-261110-04: no hit, STATUS 3ay). Mirror families only by plain formulas. (11, 5):
closed for the laptop (E-261118-03). S6 parked after (10, 3), its replay deferred with the note (E-261116-08).
(10, 4): all 1117 admissible maps UNSAT-SOLVER, replay parked (I-261116-02). The S0 price probe is withdrawn. The
significance filter excludes (11, 3); S6 (10,2) is a control, not a headline. The note is deferred and its novelty
pre-empted by Theorem 1.

As of 2026-12-25. Compute is laptop-only, no Actions or rented compute. Prefer a certified finite cell list
when enumeration and decisions fit the budget. Sampled misses need a measured discovery-power statement;
solver answers without checked proofs are not family negatives. Current evidence: `STATUS.md`; run rules:
`PROTOCOL.md`.

## Scoring (pre-registration)

Each item is scored 0-2 on: **T** theoretical motivation, **D** discriminating power (do different outcomes
change the plan?), **F** cheap falsification test exists, **G** generalisation potential (a lemma for many
types?), **R** reproducibility (exact, archivable). Do not run anything with T + D < 3, however easy to
parallelise. Every item's `PLAN.md` states what SAT / UNSAT / timeout / near-miss would mean **before** it runs.

## Phase 0 - foundations of the workflow (done 2026-11-01 unless marked)

* `SPEC.md` frozen; evidence labels and counters normalised.
* `verification/verify_all.py` (one command, 14 checks) and `verify_candidate.py` (any file format, `--target S0` = the solution check); CI on every push.
* `requirements.txt` pinned; hard-coded `/home/user` paths removed.
* Experiment template and GitHub Actions runner (`experiments/_template/`, `.github/workflows/experiment.yml`).
* DRAT certificates of `sym` / `symimm`: the night runs had deleted them after checking (no `--keep-proofs`).
  Regenerated 2026-11-01 with `--keep-proofs --keep-cnf`: all 50 CNFs and all 50 proofs are bit-identical to the
  SHA-256 recorded in the `results/{sym,symimm}/results.jsonl` of E-261029-13 and E-261029-15, 50/50 re-VERIFIED by drat-trim. Packed as
  `symmetric-{sym,symimm}-drat.tar.xz` (422 MB, 438 MB) and published on the GitHub release `state-2026-11-01`;
  hashes, versions and how to check: `verification/certificates/symmetric_drat/`. TODO (owner): Zenodo DOI via
  the GitHub-Zenodo integration before any write-up.
* Declined by the owner on 2026-11-07 (kept for the record): e-mail to the author of `pirozhkov-andrei/polyhedraproof` (E-261101-11). Why: he reduced exactly
  our problem to 59 SAT formulas independently and asks for collaborators; two encoders that agree predicate by
  predicate on random exact configurations are the cheapest strong evidence for the soundness of FD2/FD4 (today
  PROVED-1 by AI sessions); his two refuted formulas, if their certificates are shared, exclude two types for us at
  no cost; a shared campaign halves the ~19,000 core-h; otherwise the impossibility side may be settled without
  us. Content: three shared symmetric instances with CNF hashes, the predicate-equality harness
  (`code/omsat_validate.py`), one question. Second contact: Roest and Vigh (Szeged), who found the 8-face objects
  with an AI-assisted search and say the 12-face case is open.
* Tag `state-2026-11-01` = `main` after merging this restructure; witnesses and site lab models (`witnesses/`).
* Research graph: one file per idea / hypothesis / experiment with dated IDs (`PROTOCOL.md` §4), past work
  reconstructed as experiments with their data, `verification/trace.py` (in `verify_all`), interactive `map/`.
* TODO (infrastructure, from the 2026-11-01 process audit; each passes the infrastructure filter of `PROTOCOL.md` §3):
  * `lint_docs.py` in `verify_all`: STATUS levels are SPEC labels, ROADMAP rows have T + D >= 3, every backticked
    path in the control documents exists; `experiment.yml` accepts only `E-YYMMDD-NN` ids.
  * `verify_all` runs the verifier's mutation tests (`verification/test_mutants.py`) and re-encodes 2-3 symmetric
    instances to compare their CNF SHA-256 with the certificate records (proves HEAD still builds the certified
    formulas).
  * READMEs link to `STATUS.md` instead of repeating numbers.
  * Pilot the GitHub Actions runner before relying on it. Owner approved an Actions trial on 2026-11-08: the
    calibration wave on known (9,3) maps (I-261108-07, lead review 2026-11-08d queue item 6). **Parked by the owner on
    2026-11-10** (laptop-only compute).
  * `lint_docs.py` also checks that every new `PLAN.md` has the counter-calibration and scenario-move lines (template
    changed 2026-11-01 after `reviews/strategy-review-2026-11-01.md`).
* **Harness changes approved by the owner on 2026-11-10** (`reviews/HANDOFF_PROMPT_2026-11-10-wedges.md` §11; less
  owner time, same control; each passes the infrastructure filter of `PROTOCOL.md` §3). One lab session each, in this
  order, before or between week items, never during a night. Acceptance check of every item: the control-surface test
  (`start` -> `status` / `board` -> `stop` -> `start` in a scratch directory), `verify_all.py --quick` green, no change
  to any recorded result.
  1. **Permissions and hooks** (`.claude/settings.json`, half a session). Allowlist the read-only commands of lab
     sessions (git status / log / diff / show, ls, `trace.py --check`, `launch.sh status`, the test files of
     `verify_all`); run the `fewer-permission-prompts` skill once; a `PostToolUse` hook on edits under `ideas/`,
     `hypotheses/`, `experiments/*/README.md` and `ROADMAP.md` runs `trace.py --check`; a `Stop` hook warns when the
     tree is dirty without a handover. Never in the allowlist: push, `sudo`, `launch.sh start`. The allowlist is one
     commit the owner reviews.
  2. **Experiment contract and `lint_docs.py`** (it absorbs the two `lint_docs.py` bullets above). Every night
     experiment ships `queue.json` or a unit list, `progress.sh`, `summary.py` / `verdict.json`, and a `run.sh` that
     verifies candidates in the run. `lint_docs.py` in `verify_all --quick`: PLAN committed before any `results/`,
     T + D >= 3 on every open row, STATUS "As of" equals the latest CONCLUSION date, README `status` equals the ROADMAP
     State, every backticked path exists, the text budgets of `PROTOCOL.md` §8b.
  3. **`launch.sh post` and `board`** (extend `launch.sh`, no new launcher). `post` runs when the last shard of a queue
     ends: `summary.py` writes `results/SUMMARY.md` and `verdict.json` (the PLAN's registered rules, machine-readable),
     every CANDIDATE goes through `verify_candidate.py`, results are committed on the lab branch, a macOS notification
     reports the verdict line. `board` (`verification/board.py`) prints one screen: branch and dirty flag, running
     shards, last verdict, next week item, open approvals, the credence table; `board.py --handover` writes the
     mechanical handover lines; `trace.py` generates the STATUS §3 experiment table from the README headers
     (hand-written STATUS keeps §0-§2 and §4-§7). Optional: `arm HH:MM` (refuses off AC power, on a dirty tree or
     without a committed PLAN) and `session N`. `start` / `arm` stays the owner's approval of a night.
  4. **Compute accounting** (15 minutes). Record CPU seconds (`resource.getrusage(RUSAGE_CHILDREN)` in
     `run_overnight.py`, or `/usr/bin/time -l` in `run.sh`): `core_hours = wall x WORKERS` overstates (lead review
     2026-11-09, audit A2), and the pricing of the (10, 4) nights depends on it.

  The tools of the new targets (`code/edge_types.py`, a generic `solid` job in `run_overnight.py`,
  `code/lutz_import.py`, `verify_candidate.py --target S6` once the SPEC entry is approved, benchmark-ladder rows for
  wedge-seeded engines) are built inside the preps of E-261110-01, -02 and -03. A headless morning session
  (`launch.sh morning`: `experiment-conclude` with a restricted tool set, a `DRAFT` commit on the lab branch, never a
  push or a merge) is built only after two manual mornings went well. Already applied as wording on 2026-11-10: no
  night report, one commit per stage, the lead review's size and owner digest, chained lab items (`PROTOCOL.md` §8b).

## Week plan: 15 faces by gluing (2026-12-25)

[Final review](reviews/strategy-review-2026-12-25-final.md), approved by the owner on 2026-12-25; branch `lab/2026-12-25`. Commands and measured prices: [final checks](reviews/2026-12-25-final-checks/README.md).

| # | Item | Kill rule | Next if it works | Budget | Model |
|---|---|---|---|---|---|
| 1a | **Done 2026-12-25: control passed, no solid** ([amendment 1](experiments/E-261225-01-beam-on-twelve-faces/PLAN.md#1-day-part-item-1a-2026-12-25-control-passed-no-solid-with-15-faces)). **15 faces: control, then the even rule with 12 faces and a beam** ([E-261225-01](experiments/E-261225-01-beam-on-twelve-faces/), [I-261225-01](ideas/I-261225-01-growth-by-four.md); T D F G R 2 2 2 2 2, J 2). PLAN and runner on `glue.cpp`: random start (10,000 steps, 30,000 for the rule), 40 types per walk, both filters of 11 faces, walks, types and cut searches recorded for each place. Control: 8 blind runs of 5 min for 11 faces with the command of the night. Then the 8 first places of the rule for 45 min, its other 112 places for 30 min | fewer than 8 walks with a solid with 11 faces: no search for 15 until that is explained | `candidate-check`; without a solid 1b | 1 session, 80 min on 8 cores | Opus high (a plan error costs a night) / Codex gpt-6-astra high |
| 1b | **Night 1**: the 3,952 first places, all equally often. **Night 2** (decided in O2, only if the control of night 1 passes): the other 55,328 places of the 494 types, about 7 walks each. The control runs inside each night | control as in 1a: night invalid. No 15 after both: this form is parked with its walks per place, item 2 is next | `candidate-check`, then 19 faces | 2 nights, 8 h on 6 cores | Sonnet medium, a hit Opus high / Codex gpt-6.1-sol medium, a hit gpt-6-astra high |
| 2 | **13 faces as 10 + 3** ([I-261225-02](ideas/I-261225-02-beam-on-ten-faces.md)), without symmetry. First the control 8 + 3 = 11 without the half-turn, with random starts, and its price | more than one core-hour for each hit of the control | a night on the solids with 10 faces | 1 session | Opus high / Codex gpt-6-astra high |
| 3 | **Why does the beam fit?** Write the known beam in the coordinates of the even rule with 8 faces (bundles 2, 2, 2, 2). Does the same formula work for 2, 2, 4, 4? After 1a, which says whether a beam fits there at all | no description after two sessions | solids with 15 and 13 faces directly, then a formula for odd n | 2 sessions by day | Opus high / Codex gpt-6-astra high |
| 4 | **Nine faces**: the three new controls (C4 to C6) into both programs, run once | a control fails: the claim about nine faces is on hold | none | half a session | Sonnet medium / Codex gpt-6.1-sol medium |
| 5 | **Pilot in Lean**, after the nights: the definition, clause by clause, frozen before any proof; known solids as true examples, definitions with one clause left out as false ones; then the solid with 10 faces. The registry Palomar wants a named person: the owner decides that only after the pilot has worked | no definition that a second session reads back correctly after two sessions | the even rule as a theorem | 2 sessions | Opus high / Codex gpt-6-astra high |

Order: 1a, night 1, by day 3, 2, 4, night 2 after night 1 has been read, 5 last. Outside the lab, by the owner's word: Codex (gpt-6-astra high) reads the page on [rotations](../../proofs/rotations.md) and nothing else, when its weekly limit has been renewed. A gap puts FD15 back to open.
**What night 1 can say.** With 11 faces one walk in a hundred at a right place finds a solid. If that also holds for 15 (CONJECTURE), night 1 finds a single right gluing with probability 0.30, four with 0.76, ten with 0.97. A night without a solid is therefore no exclusion.

## Week plan for new face counts (2026-12-22)

**Done.** Its open item 6, the pilot in Lean, is item 5 of the plan above.

The owner's decisions on the [draft review](reviews/strategy-review-2026-12-22.md#owners-decisions-2026-12-22): the new target, both solids go public in the
repository and the viewer, two nights on 15, 16, 19 and 20 faces, one night on 9 to 11 (cancelled by the owner on 2026-12-23), the note postponed. The Codex
cross-review was not run. Items run in this order.

| # | Item | Kill rule | Next if it works | Budget | Model |
|---|---|---|---|---|---|
| 1 | **Publish. Done 2026-12-22** (PR #20, both models open on the live page, our models first in its list). Push `lab/2026-12-12`, PR into `main`, merge when `verify` is green, look at both models on the live page, open `lab/2026-12-22` from the updated `main` | `verify` red: fix it first | item 2 | 1 short session | Sonnet medium / Codex gpt-6.1-sol medium |
| 2 | **[E-261222-02](experiments/E-261222-02-fifteen-faces-by-merging/), 15 and 16 faces.** PLAN and runner on `an19.cpp`. Pilot of at most 10 min on 8 cores: 15 faces from the 2688 merged start states, with 12 -> 11 faces as control in the same code. **Night 1 done 2026-12-23** (valid, 79.9 core-h): no solid with 15 faces, five with 16, all in the known family, 28 with 11 (STATUS 3bz). By the plan no second night on 15 without the owner | no hit at 11 in a night: run invalid. No hit at 16 in two nights: withdraw the rate of one hit per 2.8 core-h. No 15 after two nights: park the direct search for 15 with the measured bound | `candidate-check`, then the family walk (40 s) and the shape limit | 1 session, then 2 owner nights of 8 h | preparation Opus high / Codex gpt-6-astra high; morning Sonnet medium (hit: Opus high) / Codex gpt-6.1-sol medium (hit: gpt-6-astra high) |
| 3 | **[E-261222-03](experiments/E-261222-03-nine-to-eleven-faces/), 9, 10 and 11 faces. Cancelled by the owner on 2026-12-23, never run**: a solid with 10 faces is known (STATUS 3by), and nine faces with a half-turn are impossible (STATUS 3ca). The plan: all with a half-turn, two, five and three of ten processes. 11 is the live control and shows how many families exist | fewer than 3 hits at 11: run invalid. No hit at 9 or 10: park both with the measured bound | `candidate-check` | preparation with item 2, 1 owner night | as item 2 |
| 4 | **[E-261222-04](experiments/E-261222-04-the-rule/), the rule. Done 2026-12-23: one formula gives a solid for every even n >= 8** (PROVED-1, STATUS 3by); 24 faces were found in session 1 (3bx). The solids with 10 and 12 faces are in the viewer since 2026-12-23 (4b, owner's yes). Original text: Describe the 16-face solid (exact sections, the 112 maps of its family), then search the central turn of one pencil alone with 6 to 12 planes ([notes](reviews/2026-12-22-joint-annealing/two-pencils/NOTES.md)) | no rule after two sessions | build 20 or 24 faces directly | 2 sessions by day | Opus high / Codex gpt-6-astra high |
| 4c | **Polish more solids for the viewer** (owner, 2026-12-23: show every new solid that looks good, plan the others). **Done 2026-12-23**: 14 faces, genus 15; a thicker solid with 16 faces and a more compact one with 10 ([witnesses](witnesses/README.md)); all on the live page (PR #25). 24 faces are left out: [no other order of the sizes starts in double precision](reviews/2026-12-22-joint-annealing/README.md#shape-of-a-known-solid) | narrowest gap below 2e-5 of the diameter after one core-hour: leave that solid out | `witnesses.json`, `export_site.py`, a look at the page | done | Sonnet medium / Codex gpt-6.1-sol medium |
| 5 | **Ledgers. Done 2026-12-22** (SPEC S1 and its change log, STATUS FD12 and 3bw, literature row, idea files). S1 for any n in `SPEC.md`, the preprint arXiv:2612.22739v1 on S0, five extra 12-face types, idea files for the new ideas of the review, the new address of the P1/P2 source. From fransys-code (December 2026): three of its programs [accept both our solids](reviews/2026-12-22-joint-annealing/README.md#exact-checks-activated-research-environment), one of them now runs in `verify_all.py` (done); it now agrees with us that the P2 type lies inside the P1 type. Register that 5 and 6 faces are impossible: [our argument and search](../../proofs/five-and-six-faces.md) (PROVED-1), so its [hand proof](https://github.com/fransys-code/math-theorems/tree/main/six-faces) need not be checked line by line | none | none | 1 session | Sonnet medium / Codex gpt-6.1-sol medium |
| 6 | **Pilot in Lean** (owner, 2026-12-23: in the plan, **not now**; starts only at the owner's word). Then a person has to check only the definitions and the statements of our theorems, no longer the proofs. First the definition of a solid with pairwise adjacent faces in Lean 4 with Mathlib, written so that a mathematician can check it by reading; then the theorem that there is one with 10 faces, from the integer planes of `witnesses/s1_10_genus6_polished.json`. Mathlib has no Euler's formula for polyhedra ([arXiv:2608.01109](https://arxiv.org/abs/2608.01109)), and a short search (2026-12-23) found no combinatorial maps there; Lean is not installed on the laptop | no definition that says what we mean after one session, or no proof for the one solid after three more | the theorem for every even n >= 8, then Lemma 1 of the [parity text](../../proofs/parity.md) | 1 + 3 sessions by day | Opus high / Codex gpt-6-astra high |

Why these shares ([log](reviews/2026-12-22-joint-annealing/logs/families_shape_merge.log)). One-minute pilots from random starts came down to energy 1.6 at 16 faces, 3.6 at 15, 5.8 at 20
and 16.4 at 19 (0 is a solid). So 19 gets no process and 20 at most one, in night 2. Merging two swapped faces of a
12-face solid gave 11-face solids about ten times more often per step than random starts, on two hits only. The same
step from 16 to 15 faces is ready and has not been run. Adding faces to a finished solid gave no gain.
Tools and commands: [README](reviews/2026-12-22-joint-annealing/README.md).

## Week plan for the orbit sweep (2026-12-12)

**Completed** (STATUS 3bu). Historical plan for E-261212-03.

[Owner decision](reviews/strategy-review-2026-12-12b-final.md) after STATUS 3bt. Only
[E-261212-03](experiments/E-261212-03-orbit-sweep/) was queued on `lab/2026-12-12` and is done (STATUS 3bu).
Exploit, J=2. Commit one PLAN, the runner, matrix, allocation rule and input hashes before controls.
One preparation session. Use Opus 5.5 high / Codex gpt-6-astra high for both stages because
orbit coverage, timeout recovery and any candidate require exact checks.

| Stage | Work and decision | Ceiling |
|---|---|---|
| 1. Controls | Compare complete orbit inventories and assignments from both implementations. Check sign transport, small rungs, planted bounds, strict slack, unhinted V=64 controls, partial controls and a forced timeout followed by a successful control. Require SAT and UNSAT controls per shard. A failed gate stops the run. | 240 core-s |
| 2. Bounded enumeration | One baseline attempt per remaining orbit, eight lists of 28. Original P1/P2 planes, free chambers, V≤60 and all 66 pairs. Fresh solver per case, live connectivity cuts only. No hints, imported library or cell symmetry. | 8 × 168 = 1,344 core-s |
| Shared | Include preparation, driver, audit, external checks and shutdown. Hash the allocation before target work and finalize PROTOCOL §5 manifests after verification. | 216 core-s |

Laptop on AC under `caffeinate -dimsu` after separate one-line job permission. Combined limits
≤8 cores, ≤10 min wall and ≤1,800 core-s (0.5 core-h). Follow the [allocation rules](experiments/E-261212-03-orbit-sweep/README.md#bounded-enumeration).
For each shard B starts at 168 core-s. With r cases left after the current one, cap this attempt at
min(30, B−6r) seconds including setup. Charge actual max(wall, CPU). Reserve shutdown margin.
Enforce local and global deadlines externally. Continue after a local timeout with that case UNKNOWN.

Stop on a model for candidate-check and [STRATEGY §1](STRATEGY.md#1-targets). Return a verified hit
for a predeclared transfer. Stop on failure, discrepancy, global cap or completion. Report UNKNOWN
and NOT RUN separately. Only 224 UNSAT-SOLVER answers park this remaining inventory for planning.
Return reserve A for a new decision in that event. No DRAT, retry, offset change or automatic follow-up.

## Week plan for the paired pilot (2026-12-12)

**Completed** (STATUS 3bt). Historical plan for E-261212-02.

[Owner decision](reviews/strategy-review-2026-12-12-final.md) after STATUS 3bs. Only
[E-261212-02](experiments/E-261212-02-paired-orientations/) was queued on `lab/2026-12-12`.
Explore, J=2. Commit one PLAN, matrix, runner and input hashes before any pilot. One preparation session.
Use Opus 5.5 high / Codex gpt-6-astra high for both stages because an invalid cut can remove solutions.

| Stage | Work and decision | Ceiling |
|---|---|---|
| 1. Controls | Fix timeout accounting and checker deadlines in the new runner. Exercise a forced timeout. Run the prior gates, including the strict upper-bound slack check, P1/P2 plants, unhinted V=64 controls with both versions and unchanged partial controls. Stop on failure or control cap. | 240 core-s |
| 2. Four pairs | For each parent take the minimum mask in each size-four D2 orbit of surviving orientations. Sort representatives by eligible chamber count then mask. Test ranks 1 and ceil(N/2) in one-based order. Compare baseline and enhanced on each input. | 8 single-worker shards, ≤180 s each, 1,440 core-s total |
| Shared | Include preparation computations, logs, verification and shutdown. Enforce the global deadline through the final checker. | 120 core-s |

Laptop on AC under `caffeinate -dimsu` after one-line job permission. Simultaneous totals ≤8 cores,
≤10 min wall and ≤1,800 core-s (0.5 core-h). Keep the original P1/P2 planes, V≤60, all 66 pairs,
free chambers and the same base encoding, solver and lazy cut loop. Only the enhanced version imports
one shortest subset per archived cut from the same parent. Follow the [implementation handover](experiments/E-261212-02-paired-orientations/#implementation-handover).

Stop on failed control, discrepancy, verified hit, aggregate budget or exhaustion. Apply [STRATEGY §1](STRATEGY.md#1-targets)
and candidate-check to any model. Return a hit for a predeclared transfer. A cap leaves unfinished work UNKNOWN.
No DRAT. UNSAT-SOLVER applies to completed formulas for planning only.

In a valid no-hit comparison, retain the library for future pricing only if all four enhanced runs finish,
at least three beat their baseline strictly on unit wall, and enhanced cost including library preparation
is ≤75% of baseline. Price a local timeout at 180 s for comparison only. An interruption of the driver or
missing pair voids the comparison. A valid miss parks this version. Return to the lead in every case.
No retries, additional masks, offset changes, author contact or automatic extension.

## Week plan (owner-approved 2026-12-12)

**Completed.** Historical plan for E-261212-01.

[Final decision](reviews/strategy-review-2026-12-10-final.md) on the [cross-review](reviews/strategy-review-2026-12-10-codex.md).
One [experiment](experiments/E-261212-01-inward-orientations/) on `lab/2026-12-12`. All items are done (STATUS 3bs).

| Priority | Test and decision | Budget and lab |
|---|---|---|
| 1. Consolidation, done | Correct the embedding interpretation, record the pure-patch miss in STATUS 3br, retire the relaxed forecast. | No computation. Sonnet 5.5 medium / Codex gpt-6.1-sol medium. |
| 2a. Explore, controls | Prepare the ordered encoder, pre-register one PLAN and runner for both stages. Recover Szilassi and Röst–Vígh, reject Röst–Vígh V=20. Accept each planted P1/P2 at the natural five-run cap and reject at three. Recover an all-pairs V=64 solid unhinted on each arrangement and the separate V=60 partial controls. Test the upper bound as specified in the experiment README. Record the fixed-plane benchmark separately from random-plane R4. Only a full pass opens 2b. | One prep. ≤360 core-s including one fix, ≤60 s per 12-plane control. Stop on a cap or remaining failure. Opus 5.5 high / Codex gpt-6-astra high for encoder coverage. |
| 2b. Explore, eight cases | For P1 and P2 each fix one inward mask per case, q in {0,15,240,255}. Require V≤60 and all 66 pairs. No cell symmetry, hint or K bound. Keep the original planes. Stop at a verified hit, a checker discrepancy, budget or exhaustion. | Eight single-worker shards, ≤150 s each. Opus 5.5 high / Codex gpt-6-astra high for model and scope checks. |

Commit PLAN before any pilot. Laptop on AC, `caffeinate -dimsu`, one-line owner job permission.
Across both stages enforce ≤8 cores, ≤10 min wall and ≤1,800 core-s (0.5 core-h) including up to
240 core-s overhead. Include startup, model building, repairs and checks. Use per-shard manifests and
SAT/UNSAT controls (PROTOCOL §5). No DRAT. A cap leaves unfinished units UNKNOWN.

A hit needs candidate-check and `verification/verify_candidate.py FILE --all-pairs` PASS at F=12,
cubic, E≤90, with all 66 multiplicities. At g=6 also check `--target S0`. Return a hit to the lead for a
predeclared transfer. Eight UNSAT-SOLVER outcomes park only these eight formulas for planning.
No automatic extension. Further orientations, changes to offsets and the six wall neighbours stay parked.
No author contact is part of this plan.

## Queue: constructive targets on the laptop (owner-approved 2026-11-12, reordered 2026-12-22)

A queue row is not a launch: commit its PLAN and pass its gates before compute. "J" = jump (2 reaches the target
genus directly).

| ID | State | Tests | Question | T D F G R | Budget | Stop rule |
|---|---|---|---|---|---|---|
| [E-261225-01](experiments/E-261225-01-beam-on-twelve-faces/) | running (1a done 2026-12-25: control passed, no solid with 15 faces; night 1 ready) | H-261222-01 | **Exploit, J 2.** S1 at 15 faces as a solid with 12 faces and a beam of three planes, 12 + 7 - 4, with 11 faces as blind control ([I-261225-01](ideas/I-261225-01-growth-by-four.md)) | 2 2 2 2 2 | 1 session with 80 min on 8 cores, then 2 owner nights of 8 h on 6 cores | verified solid with 15 faces, failed control (fewer than 8 walks with a solid with 11 faces), or both nights without a solid |
| [E-261222-02](experiments/E-261222-02-fifteen-faces-by-merging/) | done 2026-12-23 (LOW-YIELD@16 core-h at 15 faces, valid night; 16 faces: 5 hits, one family; STATUS 3bz) | H-261222-01, H-261222-02 | **Exploit, J 2.** S1 at 15 faces from merged 16-face solids, and new 16-face families near two lines | 2 2 2 2 2 | 1 session, pilot <= 10 min, 2 owner nights | verified candidate, failed control or cap |
| [E-261222-03](experiments/E-261222-03-nine-to-eleven-faces/) | killed (owner, 2026-12-23, never run: 10 faces are solved by the rule, FD13, and nine faces with a half-turn are impossible, FD14) | H-261123-01, H-261222-03 | **Explore, J 2.** S1 at 9, 10 and 11 faces with a half-turn, 11 as live control | 2 1 2 1 2 | 1 owner night | verified candidate at 9 or 10, failed control or cap |
| [E-261223-11](experiments/E-261223-11-nine-planes-second-program/) | done 2026-12-24: the whole list, the same answer, no solid with nine faces (UNSAT-SOLVER, 45.3 core-h; STATUS 3ci) | H-261123-01 | **Consolidate, J 0.** Nine faces, the same list of 9,276,595 arrangements with the independent program of the Codex review, 0.018 s each | 2 1 2 1 2 | about 48 core-hours: one owner night, 6 h on 8 cores | a solution, or the whole list done |
| [E-261223-10](experiments/E-261223-10-all-arrangements-of-nine-planes/) | done 2026-12-24: the whole list, no solid with nine faces (UNSAT-SOLVER, one program, 58.0 core-h; STATUS 3ci) | H-261123-01 | **Exploit, J 1.** Nine faces, any genus, decided completely: all 9,276,595 arrangements of nine planes, a search made for this question, 0.02 s each ([I-261223-15](ideas/I-261223-15-search-made-for-one-arrangement.md)) | 2 2 2 2 2 | about 55 core-hours: 50 min on 8 cores in a session, then 7 h | verified solid with nine faces, or the whole list done |
| [E-261223-09](experiments/E-261223-09-nine-faces-from-few-pieces/) | done 2026-12-23: no solid, 561 of 975 systems empty, 414 open; no second stage, E-261223-10 covers it | H-261123-01 | **Explore, J 2.** Nine faces as a union of a few convex pieces: all 975 systems of five tetrahedra, one formula each ([I-261223-14](ideas/I-261223-14-few-convex-pieces.md)) | 2 2 2 2 2 | stage 1: 50 min on 8 cores in a session; stage 2: 1 owner night | verified solid with nine faces, or all systems done |
| [E-261223-08](experiments/E-261223-08-all-solids-with-eight-faces/) | done 2026-12-23 (exactly two solids with eight faces and one with seven, every genus; UNSAT-SOLVER for the rest; STATUS 3cg) | H-261123-01 | **Exploit, J 1.** All solids with eight pairwise adjacent faces, every genus: each of the 2,628 simple arrangements of eight planes once ([I-261223-12](ideas/I-261223-12-all-arrangements.md)) | 2 2 2 1 2 | 3 core-hours, at most 50 min in a session, 5 or 6 cores | all arrangements done |
| [E-261223-07](experiments/E-261223-07-nine-faces-equal-corners/) | killed 2026-12-24 before its night: E-261223-10 covers the class and found no solid (stage 1: controls passed, four words open after 40 min) | H-261123-01, H-261223-03 | **Explore, J 2.** Nine faces in the pillar form (every solid, seen from a corner of its convex hull) with the same order of the planes at two edges, as in all known solids with up to 11 faces ([I-261223-10](ideas/I-261223-10-pillar-form.md)) | 2 2 2 2 2 | stage 1: 50 min on 6 cores in a session; stage 2: 1 owner night, 8 cores, only after its gate | verified solid with nine faces, or all words done |
| [E-261223-06](experiments/E-261223-06-nine-between-eight-and-ten/) | done 2026-12-23 (LOW-YIELD@3.5 core-h: no nine faces in 38 complete cases, one open, controls passed; STATUS 3cf) | H-261123-01, H-261223-03 | **Explore, J 2.** Nine faces in the empty place between the known solids with 8 and 10 faces: near a tetrahedron with a solid inside, sides of all sheets given | 2 2 2 2 2 | at most 21 core-hours by day, 8 cores | verified solid with nine faces, or all 48 units done |
| [E-261223-05](experiments/E-261223-05-growth-from-plates/) | done 2026-12-23 (LOW-YIELD@1.9 core-h: no growth from 11 faces to 13 or 15 in 15 complete cases, controls passed; STATUS 3ce) | H-261223-02 | **Explore, J 2.** Growth from 11 to 13 faces, starting at solids with 11 faces that have a thin plate: one plane becomes three | 2 2 2 2 2 | 45 min on 8 cores in a session | verified solid with 13 faces, or all ten cases done |
| [E-261223-04](experiments/E-261223-04-odd-bundles/) | done 2026-12-23 (no solid with nine faces as 3 + 2 + 2 + 2, UNSAT-SOLVER; a pattern in all known solids with 7, 8 and 10 faces; STATUS 3cd) | H-261223-03, H-261123-01 | **Explore, J 2.** Can a thin bundle near a tetrahedron have an odd number of planes? One formula for a whole class; first nine faces as 3 + 2 + 2 + 2 | 2 2 2 2 2 | 1 core-hour in a session | a solution, the class complete, or the time limit |
| [E-261223-03](experiments/E-261223-03-thirteen-faces-threefold/) | done 2026-12-23 (LOW-YIELD@7 core-h: no solid with 13 faces; annealing with formulas in turn is about twice as fast as annealing at 8 faces, 3 was asked, so no night; STATUS 3cc) | H-261223-02 | **Explore, J 2.** S1 at 13 faces with a rotation by 120 degrees, joint annealing, 11 faces as live control | 2 2 2 1 2 | 40 min on 8 cores, then 1 owner night | verified solid, failed control or cap |
| [E-261223-02](experiments/E-261223-02-growth-over-two-frames/) | done 2026-12-23 (LOW-YIELD@12 core-h; no solid with 9, 13 or 15 faces, none excluded; eight faces with two frames: only the two known solids; STATUS 3cb) | H-261223-02, H-261123-01, H-261222-01 | **Explore, J 2.** S1 at 13, 9 and 15 faces over the two frames of the known solids (I-261223-06) | 2 2 2 2 2 | 1 session, batches <= 50 min wall on 8 cores | verified solid, or the end of the stages |
| [E-261223-01](experiments/E-261223-01-nine-faces-one-formula/) | done 2026-12-23 (no symmetry at nine faces: both formulas CERTIFIED, argument PROVED-1; STATUS FD14, 3ca) | H-261223-01, H-261123-01 | **Exploit, J 2.** Can a solid with nine pairwise adjacent faces have a symmetry? Planes and cells in one formula, all genera, proofs for the exclusion | 2 2 2 2 2 | 1 session, <= 50 min wall on 8 cores | both cases certified, or a verified solid |
| [E-261222-04](experiments/E-261222-04-the-rule/) | done 2026-12-23 (a rule for every even n >= 8, PROVED-1; 24 faces EXACT; STATUS 3bx, 3by) | H-261222-04, H-261222-05 | **Explore, J 2.** The rule behind 8, 11, 12 and 16 faces; the central turn of one pencil | 2 1 2 2 2 | 2 sessions | a rule, or two sessions without one |
| [E-261212-03](experiments/E-261212-03-orbit-sweep/) | done 2026-12-12 (controls passed, 219/224 UNSAT-SOLVER, 5 UNKNOWN @0.327 core-h, no hit; STATUS 3bu) | H-261212-04 | **Exploit, J 2**, DR12 and DR18. Does a remaining P1/P2 orientation orbit admit S1 at g≤10? | 2 2 2 2 2 | 8 × 28 cases, ≤10 min wall, ≤0.5 core-h total | control failure, model, discrepancy, global cap or completion |
| [E-261212-02](experiments/E-261212-02-paired-orientations/) | done 2026-12-12 (controls passed, 4/4 cases UNSAT-SOLVER @0.023 core-h, no hit; cut library missed its cost gate, parked; STATUS 3bt) | H-261212-02, H-261212-03 | **Explore, J 2**, DR12 and DR18. Test four new orientations for S1 at g≤10 and measure whether strengthened cuts reduce decision cost. | 2 2 2 2 2 | 4 pairs, 8 shards, ≤10 min wall, ≤0.5 core-h total | failed control, verified hit, discrepancy, shared cap or exhaustion |
| [E-261212-01](experiments/E-261212-01-inward-orientations/) | done 2026-12-12 (controls passed, 8/8 UNSAT-SOLVER @0.11 core-h, no hit; the eight formulas parked, STATUS 3bs) | H-261212-01 | **Explore, J 2**, DR12 and DR18. Can one of eight invariant inward orientations support all 66 pairs at genus ≤10? | 2 2 2 2 2 | 8 shards, ≤10 min wall, ≤0.5 core-h total | control gate, first verified hit, checker discrepancy, cap or exhaustion |
| [E-261209-01](experiments/E-261209-01-genus-reduction-patches/) | done 2026-12-10 (MISS@0.04 core-h; STATUS 3br) | H-261209-01 | **Explore, J 2**, DR18. Register P1/P2, then test connected patches of at most four cells | 2 2 2 1 2 | 8 shards, ≤10 min wall, ≤0.25 core-h | failed control, incomplete coverage at cap, verified hit or controlled exhaustion of the four seeds |
| [E-261202-01](experiments/E-261202-01-8-4-symmetric-slices/) | done 2026-12-02 (313/313 UNSAT-SOLVER, arm B 6/6 INFEASIBLE at E >= 42; (8, 4) parked on these slices, STATUS 3bq) | H-261202-01 | **Explore, J 2.** S1 at (8, 4): the complete C4 (112 classes) and free Klein-four (201) map slices by plain formulas, genus-3 census equality as stage A (38, 25); arm B the two known arrangements and E-261113-03's four SOLID cells at E >= 42 | 2 2 2 1 2 | 1 session, <= 0.25 core-h, 8 shards | stage-A mismatch, failed control, a verified (8, 4) object, or every unit decided (all negative -> parked, pause) |
| [E-261123-01](experiments/E-261123-01-full-8-3-classification/) | done 2026-11-23 (only the two known maps SAT; STATUS 3bo) | - | **Rung, J 0.** The full cubic (8, 3) census (all 1806 extra-edge inputs) and the plain formula on every admissible class, with the 10-element truncated-solid controls as step 0: the gate of any non-equivelar (9, 4) stratum and a formula-scope classification of the eight-face case | 2 2 2 2 2 | census <= 4, formulas <= 12 core-h; lab jobs <= 50 min wall, else an owner day run | step 0 failure, failed census control, incomplete coverage at the caps (to the lead), all classes recorded or first verified candidate |
| [E-261123-02](experiments/E-261123-02-p3-guarded-label-breaking/) | done 2026-11-23: UNDERPOWERED@1.0 core-h, 0/16 (8, 30) cubes decided, (9, 39) not run, parked (STATUS 3bp) | - | **Explore, J 2.** P3 (E-261116-07) with guarded face-label symmetry breaking on the known negatives (8, 30) and (9, 39), 16 cubes each; then a priced (8, 36) unaided recovery | 1 2 2 2 2 | 1 prep session + <= 3.0 core-h | any UNKNOWN at a negative rung (park), a model at a negative rung (one repair), both rungs INFEASIBLE (to the discovery price) |
| [E-261117-04](experiments/E-261117-04-equivelar-price-pilot/) | done 2026-11-22 (A, STATUS 3bk: rung passed, only the known maps SAT; B, 3bl: 1071 admissible (9, 4) classes; C, 3bn: all 1071 plain formulas UNSAT-SOLVER; 6.7 core-h) | H-261101-07 | **Explore, J 2.** P6: the equivelar slice by plain per-map formulas; stage A the (8, 3) rung (seven 2-regular patterns, both known maps unaided) with the enrichment control on the 790 free-C2 (8, 3) maps; stage B the (9, 4) census (eight patterns, guards raised to 9); stage C the (9, 4) plain pass | 2 2 2 1 2 | A <= 1 core-h lab-run; B price ~4, cap 12 core-h; C price 5-31 core-h, one owner night <= 80 core-h; no (9, 4) night before A and B pass | failed control (one repair), a count or overlap mismatch, B projection > 12 core-h, C price > 1 night (completed patterns first), first verified candidate |
| [E-261119-01](experiments/E-261119-01-p3sym-power-ladder/) | done 2026-11-20 (discovery PASS; refutation UNDERPOWERED@10.0 core-h; symmetric (8, 3) slice OPEN after two known maps; STATUS 3bd) | H-261101-07 | **Explore, J 0.** P3-sym power on known answers: free C2 at (8, 36) finds a model (66 orbits), free C2 at (8, 30) and C3 at (9, 39) predicted INFEASIBLE (3d); the symmetric (8, 3) slice by paired-run map blocking | 2 1 2 1 2 | 1 session + <= 20 core-h, one owner evening | failed control or blocking control, all units at their caps, a contradiction with 3d, or first verified candidate |
| [E-261119-02](experiments/E-261119-02-symmetric-nine-face-census/) | done 2026-11-22 (symmetric route ended at genus 4, UNSAT-SOLVER at formula scope; STATUS 3bm; lead review 2026-11-22 final; stage A done 2026-11-20, STATUS 3be; stage B pass 1 all 12562 (9, 4) records UNSAT-SOLVER, STATUS 3bf; C3 (9, 5) no map, STATUS 3bg; C2 (9, 5) 978228 classes, STATUS 3bh; amendment 6, the random 10 %: 97830 of 97830 UNSAT-SOLVER, concluded in week item 5; amendment 7, the conditional free-C2 (8, 3) symmetric pass with 862 actions, skipped in week item 2; remainder chunks 10-99 postponed by the owner) | H-261101-07 | **Explore, J 2.** Symmetric nine-face census (C3 3+3+3, C2 4 x 2 + 1) by lifting the C3 exact cover, then per-map symmetric formulas at 10 elements | 2 2 1 2 2 | stage A 1 session, <= 1 core-h shared by C3 and C2; stage B <= 10 core-h owner run | census control failure, (9, 4) census over 1 core-h per family, all formulas recorded or first verified candidate |
| [E-261119-03](experiments/E-261119-03-cayley-nine-faces-genus-7/) | done 2026-11-22 (no admissible class; STATUS 3bj; owner exception to T + D >= 3) | H-261101-07 | **Explore, J 2.** Face-transitive (Cayley) nine-face maps at genus 7 (Z9, Z3 x Z3, valence 14), plain formula on any admissible class (owner's idea) | 1 1 2 1 2 | <= 1 session | no admissible class, all formulas recorded or first verified candidate |
| [E-261118-04](experiments/E-261118-04-one-face-deletion-sieve-9-3/) | done (OPEN-LOW, pilot; owner) | H-261101-07 | **Explore, J 0.** (9, 3) one-face deletion sieve: 203 maps x 9 deleted faces at 9 elements; quasi-polyhedra with one curved face (owner's idea) | 1 2 2 1 2 | 1 session, <= 1 core-h, 10 shards | failed control, all 1827 formulas recorded or cap |
| [E-261118-01](experiments/E-261118-01-face-transitive-8-3-formulas/) | done 2026-11-18 (classes 1-5 all UNSAT-SOLVER, Roest-Vigh's realized; STATUS 3ba) | H-261101-07 | **Exploit, J 0.** N1b: the five unrealized face-transitive (8, 3) classes by the plain and normalised formulas at 9 elements | 2 1 2 1 2 | <= 0.2 core-h, 10 shards | Roest-Vigh's class not SAT (bug), all ten formulas recorded or first verified candidate |
| [E-261118-02](experiments/E-261118-02-equivariant-census-free-formula/) | done 2026-11-19 (rung passed; nine faces UNDERPOWERED@17.0 core-h, C3 3+3+3 UNKNOWN at 1 h; STATUS 3bb; to the lead) | H-261101-07 | **Explore, J 2.** P3-sym: equivariant census-free formula; D2 / S4 eight-face rung, then C3 3+3+3 at nine faces | 2 2 2 2 2 | 2 sessions, <= 6 core-h; nine faces <= 40 core-h owner run | failed control, no rung model at 30 min, first verified candidate or cap |
| [E-261118-03](experiments/E-261118-03-s5-11-5-plane-only-price-probe/) | done 2026-11-19 (gate NIGHT; all 20 Aut+ = 2 maps UNSAT-SOLVER x 4 seeds @1.0 core-h; STATUS 3bc; (11, 5) closed for the laptop) | H-261101-07 | **Explore, J 2.** (11, 5) plane-only C2 formula on two Aut+ = 2 maps against the 12-element median | 1 2 2 1 2 | 1 session, <= 4 core-h, 8 shards | failed N2 control, both maps priced, first verified candidate or cap |
| [E-261117-01](experiments/E-261117-01-cayley-census-9-4/) | done 2026-11-17: NO-ADMISSIBLE-CAYLEY-9-4 (STATUS 3au) | H-261101-07 | **Exploit, J 2.** N1: face-transitive cubic maps, order-8 rung at (8, 3), then Z9 and Z3 x Z3 at (9, 4), each map by the plain and free-C3 formulas | 2 2 2 1 2 | 1 session, <= 1 core-h joint cap, 10 shards | Roest-Vigh's map missing (bug), all maps recorded, first verified candidate or cap |
| [E-261117-02](experiments/E-261117-02-moved-chart-plane-symmetry/) | done 2026-11-17: GATE PASSED (STATUS 3av) | - | **Explore, gate.** N2: plane-only symmetry in a moved chart; Szilassi control chain, then the seven-plane C2 3 x 2 + 1 rung | 2 2 2 2 2 | 1 session, <= 1 core-h | failed control (cause told apart), rung recovered or cap |
| [E-261116-07](experiments/E-261116-07-census-free-s1-ladder/) | done 2026-11-17: UNDERPOWERED@5.5 core-h, no model, parked (STATUS 3aw) | H-261101-07 | **Explore, J 2.** P3 v2: census-free formula with validity-gated cells and eager connectivity; unit tests, L0-L3, bridge gate at eight faces | 2 2 1 2 2 | 2 sessions, <= 6 core-h, 10 shards | decision tree of the week item; first verified candidate or cap |
| [E-261117-03](experiments/E-261117-03-patchwork-chirotope-probe/) | done 2026-11-17: Szilassi patchwork at K = 32, C2 S5 by construction; n >= 9 UNDERPOWERED@0.87 core-h (STATUS 3ax) | - | **Explore.** P4: step 0 candidate-check of the 16 S6 (10, 2) files; C0 certificate, C1 control coverage per K, C2 Szilassi's map formula AND P4 | 1 2 1 2 2 | 1 session, <= 1 core-h; sampler <= 6 core-h gated | no control in the box, C2 UNSAT-SOLVER in the box, or cap |
| [E-261110-04](experiments/E-261110-04-genus-free-9-10-faces-sweep/) | done (2026-11-18; LOW-YIELD@63.8 core-h, STATUS 3ay) | - | **Explore, J 2.** Owner-approved night: C3 3+3+3 at nine planes, E in {45, 51}; C2 4 x 2 + 1 arm (E-261117-02 passed); geometric-box arm | 1 2 1 1 2 | one owner night <= 80 core-h, 10 shards | first verified candidate, failed control or cap; zero verified hits parks that distribution and cap |
| [E-261116-08](experiments/E-261116-08-s6-10-3-replay-pricing/) | planned, deferred by the owner 2026-11-19 (returns with the note; proofs approved for paper item D3; budget to re-price, estimate 5-8 core-h) | H-261110-03 | **Audit.** Proof size, check time and memory on two of the twenty S6 (10, 3) CNFs; gate of a one-night replay | 1 2 2 1 2 | 1 session, <= 2 core-h | both CNFs priced or a hash mismatch |
| [E-261116-09](experiments/E-261116-09-uniformity-perturbation-lemmas/) | done 2026-11-22 (L1-L5 PROVED-1, L6 at k = 4; ablation: no common family set, SYM not needed, parity Lemma P on 3 + 17 records; STATUS 3bi; extended 2026-11-22 by the owner: family ablation of the E-261119-02 stage-B formulas; 2026-11-17: N2 perturbation step, P3 proof obligations; 2026-11-18: I-261118-02; 2026-11-19: the eight-face free half-turn and (11, 5) improper lemmas) | H-261101-07 | **Audit.** Uniformity lemma for cubic embedded objects; perturbation lemma I-261108-09 by its universal local check | 2 1 2 2 2 | 1 session | proof or counterexample |
| [E-261116-06](experiments/E-261116-06-s5-11-5-symmetric-slice/) | parked (withdrawn 2026-11-17: registered free-action domain empty; not run) | H-261101-07 | **Exploit, J 2.** Free-C2 / free-C3 uniform formulas of the 24 symmetric admissible (11, 5) maps | 1 2 2 1 2 | 1 session + <= 2 core-h, 10 shards | all formulas recorded, first verified candidate or failed control |
| [E-261116-01](experiments/E-261116-01-s5-11-5-census-cost-probe/) | done (NO-SWEEP-SYMMETRIC-SLICE; STATUS 3aq) | H-261101-07 | **Exploit, J 2.** (11, 5) census rerun with manifest, ten normalised formulas at 3600 s; price of the 3986 admissible maps and of S0 by the element curve | 2 2 2 2 2 | 1 prep session + <= 10 core-h, 10 shards | ten maps recorded, first verified candidate, failed control, census mismatch or cap |
| [E-261116-02](experiments/E-261116-02-s6-10-3-cube-pilot/) | done (STATUS 3ar; follow-up E-261116-05 done) | H-261110-03 | **Exploit, J 2.** march_cu cubes and `kissat --sat` on normalised Lutz #1, #2 | 1 2 2 1 2 | 1 prep session + <= 8 core-h, 10 shards | both maps decided or all cubes / units recorded, failed cover control or cap; neither decided -> park S6 (10, 3) |
| [E-261116-05](experiments/E-261116-05-s6-10-3-sat-night/) | done (ALL-20-DECIDED-UNSAT-SOLVER; STATUS 3as) | H-261110-03 | **Exploit, J 2.** Normalised monolithic `kissat --sat` on remaining Lutz maps; pilot decisions reused | 1 2 2 1 2 | <=80 core-h, 10 shards, one owner night | first SAT, failed control, owner stop, all units or cap; SAT -> thirty-model bridge, otherwise park unresolved maps |
| [E-261116-03](experiments/E-261116-03-s0-price-probe/) | parked (withdrawn 2026-11-16b: E-261116-01 median gate not met; not run) | H-261101-06, H-261101-01 | **Exploit, J 2.** Ten asymmetric S0 embedding formulas at 4 h | 2 2 2 2 2 | 1 prep session + <= 40 core-h, 10 shards | ten types recorded, failed control, first SAT (realizability stage) or cap |
| [E-261116-04](experiments/E-261116-04-polar-transfer-10-3/) | done (NO-CHART-EMBEDDED, STATUS 3at) | H-261110-03 | **Explore, J 2.** Polar planes of 17 vertex realizations in every affine chart, `--target S6` | 1 2 2 1 2 | 1 session, seconds | all charts tested, failed control or a PASS |
| [E-261114-01](experiments/E-261114-01-normalised-s6-10-3/) | done (NO-DAY-RUN; pilot gate failed, STATUS 3am) | H-261110-03 | **Exploit, J 2.** The twenty `submap=True` (10, 3) formulas with the reorientation and mirror units, behind the invariance test and re-gauged positive controls; no proofs | 2 2 2 2 2 | 1 prep session + <= 20 core-h day run, 10 shards | all twenty recorded, first verified candidate, failed control or cap; both pilot units TIMEOUT -> no day run |
| [E-261114-02](experiments/E-261114-02-bridge-recovery-control/) | done (bridge ADEQUATE; CONCLUSION, STATUS 3al) | H-261110-03 | **Explore, control.** Does the frozen bridge recover the exact chirotopes of the 16 realized (10, 2) objects; 30 seeds on five unrealized maps | 1 2 2 2 2 | < 1 core-h, chained with the prep of E-261114-01 | all units recorded or cap |
| [E-261114-03](experiments/E-261114-03-hull-vertex-chart-pilot/) | done (UNRESOLVED; small-pilot gate closed, STATUS 3an) | H-261101-06 | **Explore.** Chart normalisation at a hull vertex: lemma, exact re-charting controls, one cube per vertex on the two slowest normalised maps | 2 2 2 2 2 | 1 session + <= 3 core-h, 10 shards | failed control; summed cube time >= 0.7x monolithic on both maps; censored baseline -> unresolved (PLAN) |
| [E-261114-04](experiments/E-261114-04-immersion-core-8-2/) | done 2026-11-14 (park; CONCLUSION / STATUS 3ap) | H-261101-15, H-261029-06 | **Explore.** Face-grouped minimal cores of the immersion-only formula on (8, 2) #0, #1 | 2 1 2 2 2 | 1 session, <= 1 core-h | both maps mined; no core on <= 6 faces -> park |
| [E-261113-01](experiments/E-261113-01-symmetric-s6-10-3/) | done (2026-11-13: (a) 0 EMBEDDED; (b) 10/10 UNSAT-SOLVER, 0 SAT, 0.034 core-h; OPEN, STATUS 3ag) | H-261110-03 | **Exploit, J 2.** Symmetric S6 (10, 3): the one-parameter tetrahedral family of Lutz #15 by exact arrangement cells, then ten symmetric `submap=True` formulas (C3 on six maps, free C2 on three), no proofs | 2 2 2 2 2 | 1 prep session + <= 10 core-h day run, 10 shards | all units recorded, first verified candidate, failed control or cap |
| [E-261113-02](experiments/E-261113-02-s6-10-2-calibration-rung/) | done (2026-11-13: 153/153 SAT, median 0.83 s; bridge 16/153; LIGHT, CHEAP; STATUS 3ah) | H-261110-03 | **Explore, calibration.** (10, 2) rung: time to SAT over seeds and bridge realization rate on 50 of Lutz's 865 maps | 1 2 2 2 2 | 1 prep session + <= 3 core-h, 10 shards | 50 maps recorded, importer control failure or cap |
| [E-261113-03](experiments/E-261113-03-rung-below-cell-census/) | done (2026-11-14: 25,531/25,531 recorded, 4 SOLID all with Roest-Vigh's map, 25,527 UNSAT-SOLVER, 15.97 core-h; OPEN, Stage B parked; STATUS 3ak) | H-261112-01 | **Explore, control.** All generic eighth-plane cells over seven planes of Roest-Vigh; the enumerator must find the known object unaided; distinct dual maps among SOLID cells; gate of Stage B | 2 2 2 1 2 | 1 prep session, then an owner day run <= 20 core-h, 10 shards | count mismatch, planted cell missed, all cells recorded or cap |
| [E-261112-01](experiments/E-261112-01-ninth-plane-stage-a/) | done (2026-11-13: 2,004/2,004 UNSAT-SOLVER, 0 SAT, 8.01 core-h; OPEN, STATUS 3ae) | H-261112-01 | **Explore, J 2.** Exact near-copy ninth-plane cells over both sources; all pairs, edge runs >= 39, genus free; recovery and deleted-plane reinsertion controls | 2 2 2 1 2 | 1 prep session + <= 12 core-h (owner, amendment 2), 10 shards | first candidate, failed control/count/orbit check, completed list or cap |
| [E-261112-02](experiments/E-261112-02-ninth-plane-stage-b/) | parked (2026-11-14: E-261113-03 found only the source map; no PLAN; a new lead decision reopens it) | H-261112-01 | **Explore, J 2.** All generic cells, Roest-Vigh first; independent rank-4 count, actual orbits, 50-cell timing gate; no night earned by an A miss; proposed only if the rung-below census finds a second map | 2 1 1 1 2 | 1 prep session, then 1 owner night/source, <= 80 core-h/night, 10 shards | count/control failure, first candidate or cap; cost > 1 night/source -> owner decision |
| [E-261110-02](experiments/E-261110-02-face-minimal-10-3-decision/) | done (2026-11-13: OPEN@20.03 core-h, solver-limited: 20/20 TIMEOUT at 3600 s, controls pass; escalated, STATUS 3af) | H-261110-03, H-261110-01 | **Exploit, J 2.** Twenty plain `submap=True` formulas, no proofs (owner, 2026-11-13); S6 (10,2) formula and foreign-model realization controls before the (10,3) night | 2 2 2 2 2 | 1 prep session + <= 80 core-h owner night, 10 shards | all twenty recorded, failed control or cap |
| [E-261110-05](experiments/E-261110-05-immersion-only-s5-formulas/) | done (2026-11-13: V2 8/8 UNSAT-SOLVER; V1 (9,3) 5 SAT; H-261110-01 weakened; STATUS 3ai) | H-261110-01 | **Explore.** V2 first on two (8,2) maps, then the unchanged V1/V2 tree on two (8,2) and six (9,3) maps; no proofs (owner rule 2026-11-13, PLAN) | 2 2 2 2 2 | <= 3 core-h, 8-10 shards | 16 units ended, hash/control failure or cap |
| [E-261113-04](experiments/E-261113-04-cube-and-conquer-pilot-10-4/) | done (2026-11-13: PARK, r >= 1.07 on 96 and >= 0.92 on 85, 0 SAT, 1.08 core-h; STATUS 3aj) | H-261101-06 | **Explore, gate of E-261110-06.** Segment-order cubes (9 order literals of the 3 doubled pairs, 512 cubes) on (10,4) maps 96 and 85 vs monolithic kissat; map 845 speed calibration | 1 2 2 2 2 | 1 prep session + <= 3 core-h, 10 shards | all units recorded, failed control, cube cap 0.1x or arm cap 0.7x monolithic |
| [E-261110-06](experiments/E-261110-06-s5-10-4-strata-ab-remainder/) | done (COMPLETE-UNSAT-SOLVER; owner run concluded, STATUS 3ao) | H-261101-07 | **Exploit, J 2.** (10,4) strata A + B, 757 maps, formulas with the reorientation and mirror units after the controls of E-261114-01; priced on the 10 maps of E-261103-07; no proofs | 2 2 2 2 2 | 1 prep session + one owner night <= 80 core-h, 10 shards | all maps recorded, first verified candidate, failed control or cap; price above one night -> fastest patterns first, the rest to the lead |
| [E-261110-01](experiments/E-261110-01-edge-types-wedge-census/) | deferred (PLAN retained; thin wedges only if needed) | - | **Calibration.** Edge types / wedge covariate; no longer a prerequisite for a random-family night | 1 2 2 1 2 | existing 1-session tool budget | all input/null rows or failed control |
| [E-261110-03](experiments/E-261110-03-arrangement-family-scoring-8-planes/) | parked (closed as a gate 2026-11-17: the D2 gate tests nothing, K13; not run) | - | **Explore, gate.** All-pairs solids at 8 planes, E free: D2 2x4, isotropic, (10, 2)-deleted-plane families; p per family | 2 2 2 1 2 | 1 prep session + <= 3 core-h, 10 shards | all units, failed control or cap |
| [E-261101-08](experiments/E-261101-08-relaxed-s1-twelve-faces/) | deferred (outside this week) | H-261101-07 | Relaxed S1 at twelve faces; original plan retained, no active scoring gate or night | 2 2 2 2 2 | no current allocation | return through a future approved week plan |

## Queue: focus target S5 (approved 2026-11-03)

Proposed by `reviews/strategy-review-2026-11-03.md` (sections 2-3) and approved by the owner on 2026-11-03. Order rule:
the combinatorics first (the candidate maps are the input of every engine), then the exact route (encoder, then the
decision per map: (8, 2) in hours, the symmetric (9, 3) maps, then all admissible ones), with the heuristic engines as
explore runs (one run in two, `STRATEGY.md` section 2) behind pilots with stated kill criteria. Every row is a `planned`
folder; its `PLAN.md` is written and committed before any compute (skill `experiment-start`). Candidate maps, counts
and labels: `STATUS.md` section 3c.

| ID | State | Tests | Question | T D F G R | Budget | Stop rule |
|---|---|---|---|---|---|---|
| [E-261103-01](experiments/E-261103-01-s5-map-census/) | done | H-261103-01, H-261101-07 | **Completed E-261103-01** (EXACT computation, coverage PROVED-1; see CONCLUSION). Census of the candidate maps for (7, 1), (8, 2), (9, 3), (10, 4) (dual triangular maps with multiple edges, underlying K_F) with admissibility (distinct corner triples) and automorphism data, output in `links` format; controls: (7, 1) = 1 class, (12, 6) = 59 types with the FD3 orders, every sampled class of the review contained, the two (8, 3) maps contained if that case finishes | 2 2 2 2 2 | 2 sessions, minutes-hours of CPU | the four censuses with every control, or a written reason why a case does not finish |
| [E-261103-02](experiments/E-261103-02-s5-omsat-multi-adjacency-encoder/) | done | - | Completed E-261103-02 (EXACT controls, soundness PROVED-1; see CONCLUSION). OM-SAT encoder for multiple adjacencies and F != 12 (Lemma 5.1 with m shared segments per pair; symmetric clauses for C3 / C2 / D3); validated on the Roest-Vigh and Mizhaev chirotopes (SAT, 0 predicate mismatches on random perturbations) with both negative controls; `ladder_exact.verify` repeated-corner guard tested. Free C2/C3 calibrated; uniform fixed-face C2/D3 UNSAT is not a geometric exclusion | 2 2 2 2 2 | 1-2 sessions | the controls pass and the first (8, 2) instance is built, or a written obstruction |
| [E-261103-03](experiments/E-261103-03-s5-exact-decision-8-2-9-3/) | done (2026-11-08: all 203 admissible (9,3) plain formulas UNSAT-VERIFIED, STATUS 3d) | H-261103-03, H-261103-02, H-261101-07 | (8,2) stage completed (see CONCLUSION; exact formula decisions, geometric scope PROVED-1). Paired (9,3) pilot completed (CONCLUSION / STATUS 3e); wider plain coverage unresolved. Autonomous 60/300-second grid completed (CONCLUSION / STATUS 3f); new-map tranche activated and same-path pilot concluded (STATUS 3h); owner-run tranche concluded (STATUS 3i), LOW-YIELD; broader census goal incomplete, no automatic expansion. Exact decision per map: the 2 (8, 2) maps (9 elements, plain and C2), the 8 C3 (9, 3) maps with C3 clauses, the 24 C2 maps via asymmetric formulas unless a nonuniform symmetry extension is supplied (fixed-face C2/D3 uniform UNSAT is not a geometric exclusion), then all 203 admissible (9, 3) maps; realizers and final polynomials on every model; CNF + DRAT kept; a realized model goes to `candidate-check` and `--target S5` | 2 2 2 2 2 | hours for (8, 2); one night for (9, 3) | every map decided (UNSAT-VERIFIED / realized / NONREALIZABLE-EXACT / listed timeout), or median SAT time above ~1 h per (9, 3) map |
| [E-261103-04](experiments/E-261103-04-s5-genus-ladder-9-faces/) | done | H-261101-07, H-261103-02 | **Explore.** Legacy representation gate failed (STATUS 3j); replacement dart-preserving surgery gate passed (CONCLUSION / STATUS 3k, PROVED-1). Geometric recovery pilot concluded UNDERPOWERED (CONCLUSION / STATUS 3l). Conditional grid concluded UNDERPOWERED (STATUS 3n). Intermediate-map audit completed (STATUS 3o): Roest-Vigh g1 OM-SAT, Mizhaev g2 formula UNSAT-VERIFIED (geometric interpretation PROVED-1). Alternative first-removal audit completed (STATUS 3p): an OM-SAT alternative found and finite queue exhausted. Descendant audit completed CHAIN-PASS (STATUS 3q), combinatorial/OM route only. Saved-OM realization: Roest-Vigh g1 and Mizhaev g1/g2 auxiliaries accepted (STATUS 3r, 3s). **Concluded 2026-11-07**: hinge ladder parked (fails both controls); OM-first realization of intermediates works but adds no (9,3) power. Genus ladder on 9 faces: every admissible (9, 3) map from its sphere down (`tubes`) and up again with `genus_ladder.search`, exact verifier per level, `--target S5` at the top; controls R1 and the two (8, 3) maps through the same ladder; what is different from DR1: a genus-3 target below the ravine, 9 faces, all pairs adjacent | 1 2 2 1 2 | one night, 10 cores, many seeds x short budgets | the night, or the first S5 PASS |
| [E-261103-05](experiments/E-261103-05-s5-symmetric-solid-first/) | done | H-261103-02, H-261101-07 | **Explore pilot completed**, BENCHMARK-PASS (CONCLUSION / STATUS 3g); R2/R3 achieved, target/night not activated. Broader proposal: symmetric solid-first (the Roest-Vigh route): C3 / D3 / C2 arrangements of 9 planes, the CP-SAT inner solver extended to 1-3 edge runs per pair; gates R2 (the known planes give the known objects) and R3 (rediscover an (8, 3) object from random D2 / S4 planes in a session) | 2 2 2 1 2 | 1 session; one night only if R3 passes | R2, R3, then the night or the first 36-pair solid |
| [E-261103-06](experiments/E-261103-06-embedded-first-pilot/) | parked | H-261101-07 | **Explore.** Embedded first, planar later (I-261103-01): R1 Szilassi from a torus, then an (8, 3) object from a smooth genus-3 surface; **R1 pilot 2026-11-07**: 4 valid starts blocked by the barrier at energy 84-118, UNDERPOWERED, parked (CONCLUSION / STATUS 3u); kill: the planarity energy plateaus above zero on R1 with the barrier active | 1 2 2 2 1 | 1-2 sessions | R1 and R2' converge (then a pre-registered (9, 3) night), or R1 fails |
| [E-261107-01](experiments/E-261107-01-s5-nine-plane-solid-first-pilot/) | done | H-261103-02, H-261101-07 | **Explore.** Week plan item 1: nine-plane solid-first target pilot, the E-261103-05 engine on 30 uniform 9-plane arrangements (c3 / d2p1 / random), 36 pairs, E = 39, cap 180 s; **Concluded 2026-11-07**: all 30 INFEASIBLE at 0.38 core-h (CONCLUSION / STATUS 3t); LOW-YIELD inference withdrawn 2026-11-12, discovery power unmeasured | 2 2 2 1 2 | <= 2 core-h, one shard | 30 units decided or 2 core-h |
| [E-261108-01](experiments/E-261108-01-s5-arrangement-source-sweep/) | done | H-261103-02, H-261101-07 | **Explore.** Week plan item 4: arrangement-source sweep for solid-first, the E-261107-01 engine unchanged on 300 nine-plane arrangements (100 Roest-Vigh + random ninth plane, 100 Mizhaev + ninth, 100 random C2-invariant), 36 pairs, E = 39, cap 60 s, 10 shards; **Concluded 2026-11-08**: all 300 INFEASIBLE, 0 SOLID at 1.33 core-h (CONCLUSION / STATUS 3v); LOW-YIELD inference withdrawn 2026-11-12, discovery power unmeasured | 2 2 2 1 2 | <= 2 core-h, 10 shards | 300 units decided or 2 core-h |
| [E-261101-11](experiments/E-261101-11-external-human-review/) | parked | FD5, FD6 | **Owner declined the letters on 2026-11-07.** Owner's e-mails (zero compute): the S5 letter to Roest-Vigh and Mizhaev (have they tried (8, 2) or (9, 3); their method; an offer of the map census), and the S0 letters as before | 2 2 1 1 2 | 0 | a reply, or 4 weeks |
| [E-261103-07](experiments/E-261103-07-s5-10-4-census-symmetry/) | done 2026-11-08 (cost probe: 10/10 TIMEOUT, needs a speed-up first; STATUS 3w) | H-261101-07 | Symmetric stretch preparation from the completed (10, 4) census of E-261103-01 (STATUS 3c; do not repeat its enumeration); preparation of the stretch, no geometry before (9, 3) is decided; since 2026-11-08 a (10, 4) cost probe (10 mixed-pattern maps at 300 s), a follow-up of week item 5a only | 1 2 2 2 2 | <= 6.5 core-h by the caps, expected 2-4 (owner 2026-11-08: slow maps at 1800 s) | the 10 maps decided or timed out |
| [E-261109-01](experiments/E-261109-01-grooved-box-multiplicity-control/) | done 2026-11-09 (all pass; STATUS 3y) | H-261101-07 | **Audit.** Week plan item 1: grooved box with k = 2, 3 notches (top/front pair shares 3, 4 segments), pinned positive SAT / swapped-pairing negative UNSAT-VERIFIED through `submap=True`, unpinned k = 2 | 2 2 2 2 2 | < 0.1 core-h, 1 shard | all 5 units ended or a failed pinned positive |
| [E-261109-02](experiments/E-261109-02-independent-census/) | done 2026-11-09 (agreement; STATUS 3z) | H-261101-07 | **Audit.** Week plan item 3: independent growth enumerator vs E-261103-01 at (7,1), (8,2), (9,3) | 2 2 2 2 2 | seconds | classes, |Aut+|, reflexibility equal or a listed difference |
| [E-261109-03](experiments/E-261109-03-second-encoder-six-9-3-maps/) | done 2026-11-09 (all agree; STATUS 3aa) | H-261101-07 | **Audit.** Week plan item 4: independently written encoder `enc2.py` (Lemma 5.1 + line-interval parity, no INCONS/RFCONS/REFLEX1/POC) vs the first encoder on maps 40, 43, 10, 30, 48, 5 and the pinned controls | 2 2 2 2 2 | <= 1 core-h, 8 shards | six targets and controls ended, a disagreement, or 2 sessions |
| [E-261109-04](experiments/E-261109-04-union-of-matched-solids/) | done 2026-11-09 (0 of 256 samples; LOW-YIELD@0.03 core-h; STATUS 3ab) | H-261103-02 | **Explore.** Week plan item 5 (I-261108-11 stage 1): union of two projectively matched exact solids, Szilassi + Szilassi (k = 4) and Szilassi + tetrahedron (k = 1), 128 frozen samples each, exact union boundary from the plane-arrangement cells; control: identical copies return Szilassi | 1 2 2 2 2 | < 1 core-h, 8 shards | both sources sampled or a failed control |
| [E-261109-05](experiments/E-261109-05-face-contraction-sieve/) | done 2026-11-09 (0 of 203 killed; I-261108-06 parked; STATUS 3ac) | H-261101-07, H-261101-11 | **Explore.** Owner request 2026-11-09 (lead review addendum `reviews/strategy-review-2026-11-09-owner-ideas.md` §2; not a week item): I-261108-06 power test, the rank-3 contraction at one face of each of the 203 known-UNSAT (9,3) plain formulas, cap 20 s, controls C0 (none) / C1 (planted, exactly {4,5,6}) | 1 2 2 2 2 | <= 2 core-h, 10 shards | all 203 maps or a failed control |
| [E-261109-06](experiments/E-261109-06-s5-10-4-stratum-c-sweep/) | done 2026-11-10 (360/360 UNSAT-SOLVER, 0 SAT; A + B = 6.06 nights -> Actions route; STATUS 3ad) | H-261101-07 | **Exploit.** Week plan item 1: (10,4) first-witness sweep, stratum C, the 358 admissible maps of the six fastest patterns (146, 845 reuse E-261108-03), kissat rel-4.0.4, no DRAT, cap 3600 s, frozen `queue.json`, pinned controls in every shard, first-SAT stop; 0 SAT prices strata A and B | 2 2 2 1 2 | <= 80 core-h, <= 10 h, 10 shards, one owner night | all units, first SAT, a failed control, or the cap (< 300 decided -> escalate) |
| [E-261108-03](experiments/E-261108-03-s5-10-4-speedup-benchmark/) | done 2026-11-09 (kissat wins, P(4) = 475 core-h, no 10x; STATUS 3x) | H-261101-07 | **Exploit.** Week plan item 2: (10,4) speed-up benchmark, V1 kissat rel-4.0.4, V2 CaDiCaL `--unsat` (owner 2026-11-08 21:30); Phase A six known (9,3) maps + controls, Phase B (10,4) maps 96, 85, 146, 845 at 14400 s solver cap without DRAT (amendment 2), default-CaDiCaL baseline on 96, 85; censored projection P(lambda), winner rule of item 2 | 1 2 2 2 2 | <= 47 core-h, 10 shards, one owner launch <= 5.1 h | all 22 units ended, stop, or first SAT |

S0 items kept alive at low cost while the focus has no result: E-261101-10
(the FD6 write-up, one session per two weeks), E-261101-09 step 1 (predicate equality; it also audits the shared predicates
of the S5 encoder), E-261101-06 (rank-3 SAT, built in its 9-element form first as a filter for E-261103-03). Everything
else in the S0 queue is parked, not dropped.

## S0 queue (parked 2026-11-03, not dropped)

Kept as it stood at parking time (`STRATEGY.md` section 1: S0 resumes when the owner says so or when a focus result
transfers). States are maintained; no S0 night run starts without a new strategy decision.

Order rule (revised 2026-11-01, evening, after the strategy review and its follow-up): first the two cheap
experiments that are decisive on both branches at the combinatorial level (E-261101-23 k-face sub-instances, which
are monotone in the faces, and E-261101-06 rank-3), with the theory session that sharpens both (E-261101-21) and the
primary reads that could change everything (E-261101-22); then the certified-core mining and the encoder agreement
(E-261101-18, -09, -11); then the three tests of whether the constructive plateau is geometry or artefact
(E-261101-16, -24, -19, -17); then the exact campaign pilot (E-261101-15), the write-up and the hygiene; the
constructive side line last. IDs are permanent. Every row is a `planned` experiment folder (its README header holds
origin, hypotheses and links; the map shows them). State: `open` / `running` / `done` / `killed` / `parked` (stopped UNDERPOWERED, not refuted) / `blocked`;
`experiment-conclude` updates the State here and the `status` in the folder. Each folder's README has a starting
point written for execution by a smaller model; the `PLAN.md` (counter calibration and scenario move included) is
filled and committed before any compute.

| ID | State | Tests | Question | T D F G R | Budget | Stop rule |
|---|---|---|---|---|---|---|
| [E-261101-26](experiments/E-261101-26-engine-benchmark-ladder/) | done | H-261101-17, H-261101-10 | Closed for S0 on 2026-11-03 (strategy review: R4 is the wall; the S5 rungs R2 / R3 and the (8, 2) maps are controls inside E-261103-04 and E-261103-05). Two engines scored (STATUS 3b): chirotope-first (2026-11-02, cap lifted 2026-11-03 by E-261102-03) and the genus-ladder search (E-261102-04); both fail R4, only genus-ladder passes R5. R4 is the first rung where every scored engine fails (the stop rule's second branch, reached for the engines scored so far); next: another engine only with a stated reason it could pass R4. Engine benchmark ladder: Szilassi from random, the 8-face objects from their planes and from random symmetric planes, a genus-3 witness from random and from its parent, k-face sub-instances; every construction engine scored here before the target (I-261101-22) | 1 2 2 2 2 | 1-2 days harness, one night per engine | all engines scored, or the first rung where every engine fails |
| [E-261102-03](experiments/E-261102-03-chirotope-alt-cap-or-wall/) | done | H-261101-17 | Chirotope-first on R4 / R5 / R6k k = 8, 9 with the alternation cap lifted, so the time budget binds: is the full-map frontier of E-261101-26 a cap or a wall? Grid over the budget per seed (40, 120 min) | 1 2 2 1 2 | day pilot ~1 h (1 seed); night ~45 core-h | the grid, or the first R4 / R5 success (`candidate-check`); decides E-261102-02 |
| [E-261102-04](experiments/E-261102-04-genus-ladder-engine-score/) | done | H-261101-10 | The genus-ladder search (`genus_ladder.search`, the engine of the 94 archived genus-3 realizations) scored on the same ladder tasks (R1, R4, R5): a second row of the engine-score table | 1 2 2 1 2 | ~2 h harness option + day pilot; night shared with E-261102-03 (~30 core-h) | all units of R1, R4, R5 |
| [E-261102-01](experiments/E-261102-01-kface-sweep-completion/) | done | H-261101-15, H-261101-02, H-261101-12 | Completion of the k-face sweep of E-261101-23 (night 6 hung in the final-polynomial LP): the 32 types not reached at k = 8, 9 on the greedy face set, with the LP time limit and stored final-polynomial certificates; k = 10 only with a longer timeout; a second face set per type if k = 9 is SAT | 2 2 2 2 2 | laptop, daytime, 8 shards (~1.5 h) | all 32 types at k = 8, 9, or the first UNSAT (drat-trim, hashes, the same face set on every type) |
| [E-261102-02](experiments/E-261102-02-chirotope-first-night2/) | killed | H-261101-17, H-261101-12, H-261101-01 | Killed 2026-11-03 before any run (E-261102-03: full map a wall at <= 120 min, k = 7 expected). Was blocked because in E-261101-26 every seed stopped at the 20-alternation cap, so this night would end in ~2.5 h with a predictable k = 7 outcome. Night run 2 of the chirotope-first engine (E-261101-25 night 6 was cut by the LP hang and `--rounds 12`): LP time limit, `--rounds 40`, a cap inside each step, all 10 seed slices, certificates stored; launched only after E-261101-26 has scored the engine (PROTOCOL 8a) | 2 2 2 2 2 | one laptop night, 10 shards | the night, or the first realized 12-face model (`candidate-check`), or 20 seeds ending ROUNDS at 40 rounds |
| [E-261101-06](experiments/E-261101-06-rank3-sat-per-type/) | parked 2026-12-25 | H-261101-02, H-261101-03, DR9 | Rank-3 (normals-only) SAT per type with degree, exact covering on the chambers of the 66 great circles, saddle and face-winding clauses; model counts; the 44 vertex-type patterns as the cube basis | 2 2 2 2 2 | 1 day coding, minutes per type | per type: UNSAT (proof!) or a model count estimate; stop after 3 types if every one is SAT with no pruning |
| [E-261101-21](experiments/E-261101-21-fold-locus-controls/) | parked 2026-12-25 | H-261101-14 | The Gauss map as a fold map: the identity on the controls and the archive, its proof, and its clause form for E-261101-06 and the cubes of E-261101-15 | 1 2 2 2 2 | 1 session | an identity with proof and clause form, or a written "already implied" |
| [E-261101-22](experiments/E-261101-22-equivelar-literature/) | parked 2026-12-25 | - | Demoted 2026-11-03: the S5 objects at (8, 2)-(11, 5) are non-equivelar (2E/F is not an integer), so the equivelar reads cannot contain them; the S5 letter to Roest-Vigh and Mizhaev moved to E-261101-11. Step 0 done 2026-11-01 (`literature/primary-reads-2026-11-01.md`: the "empty set" sentence is the vertex version; the face version is open in print; both 8-face objects have 4 convex vertices). Remaining: equivelar {p,3} polyhedra (McMullen-Schulz-Wills, Brehm-Wills, Schulte-Wills 1985 and 2012), Bokowski-Schewe 2002, Arseneva et al. 2024 | 1 2 2 1 1 | 1 literature session | the sources read with exact statements, or two sessions |
| [E-261101-18](experiments/E-261101-18-face-grouped-mus-symmetric/) | parked 2026-12-25 | H-261101-11, H-261101-02 | Face-grouped minimal unsatisfiable cores of the 50 certified symmetric instances; recurring small cores feed E-261101-23 | 2 2 2 2 2 | ~30 core-h (one night) after a one-session pilot | all 50 cores, or 10 cores with no pattern below 10 faces |
| [E-261101-09](experiments/E-261101-09-encoding-comparison/) | open | H-261101-06, DR8 | Encoding comparison with `pirozhkov-andrei/polyhedraproof`: predicate equality on random exact configurations first, timings second; map their two refuted formulas to our types | 1 2 1 1 2 | 1 day | predicate agreement or a named disagreement (which stops campaign work until resolved); time per instance for both |
| [E-261101-11](experiments/E-261101-11-external-human-review/) | parked | FD5, FD6, E-261101-03 | **Owner declined the letters on 2026-11-07.** External human review: first e-mail to the `polyhedraproof` author (three shared symmetric instances with CNF hashes, one question), then Bokowski / Brehm with FD5, FD6, Lemma A and the dossier; since 2026-11-03 also the S5 letter to Roest-Vigh and Mizhaev (S5 queue above) | 2 2 1 1 2 | owner's e-mail, no compute | a reply, or 4 weeks without one -> next reviewer |
| [E-261101-16](experiments/E-261101-16-arrangement-first-chamber-sat/) | parked 2026-12-25 | H-261101-08, H-261101-10 | The S5 form is E-261103-05 (2026-11-03); this row keeps the S0 form (a symmetric arrangement with an asymmetric solid), parked. Arrangement first: exact chamber-SAT (disk condition encoded exactly) on G-symmetric arrangements with asymmetric solids allowed, on the 247 archived arrangements, on the 1005 near-miss arrangements and on normals realized from E-261101-06 / -23 models | 2 2 2 1 2 | one night (~20 core-h) | the night ends, or the first solid with >= 54 pairs (then `candidate-check`) |
| [E-261101-24](experiments/E-261101-24-farkas-descent-pilot/) | parked 2026-12-25 | H-261101-16, H-261101-09 | Farkas-certificate descent: the exact dual gradient of offset infeasibility moves the normals (what is different from DR2/DR4: guided, not annealed); pilot on the 80 radius-0 seeds and a perturbed witness | 2 2 2 1 2 | 1 day coding, ~5 core-h | 50 steps per seed, or the first exact S3 object at a level where sampling found none; positive control first |
| [E-261101-19](experiments/E-261101-19-barrier-continuation-genus3-handle/) | parked 2026-12-25 | H-261101-10, H-261101-03 | Barrier continuation inside the genus-3 realization space towards an in-class handle, with a measure that can go negative (replaces E-261101-07) | 2 2 1 2 2 | 1 core-h pilot, then one night (40 realizations) | all extendable arms of 40 realizations, or the first exact genus-4 object |
| [E-261101-17](experiments/E-261101-17-realization-space-geometry/) | parked 2026-12-25 | H-261101-09, H-261101-10 | Geometry of the realization spaces: chord widths by hit-and-run, offsets and normals separately, shrinkage per handle, connectivity of the type-15 archive | 1 2 2 1 2 | ~10 core-h | 10 realizations x 2,000 steps and the pairwise segment tests |
| [E-261101-15](experiments/E-261101-15-cube-and-conquer-pilot/) | parked 2026-12-25 | H-261101-06, H-261101-01, H-261101-12 | Cube-and-conquer pilot on one trivial-Aut type as an Actions matrix, cubes on the 44 vertex-type bits pruned by E-261101-21 (or the 66 edge-convexity bits, I-261110-07, if E-261110-01 confirms them), LRAT checked on the fly (after E-261101-09 agreement) | 2 2 1 1 2 | ~300 core-h of Actions | one type decided, or the matrix exhausted; report refuted fraction per core-hour and proof-handling cost |
| [E-261101-10](experiments/E-261101-10-write-up-symmetric-immersion/) | parked 2026-12-25 | FD6, H-261101-13 | Write-up: no symmetric immersion (second encoder, soundness proofs, archived certificates, Lemma A for improper isometries reviewed or the statement restricted to rotations) | 2 1 1 1 2 | 2-3 sessions | arXiv-ready draft reviewed by `adversarial-verifier` (a filter) and one human |
| [E-261101-03](experiments/E-261101-03-type0-dossier/) | parked 2026-12-25 | H-261101-05, FD10 | Type-0 genus-3 dossier: the owner's independent second verifier first, then canonical form, certificate re-run, novelty search | 1 2 2 1 2 | 1-2 sessions, no compute | stop after the 5 steps or 2 sessions; any verifier mismatch -> fix FD10 first |
| [E-261101-20](experiments/E-261101-20-incremental-sat-across-types/) | parked 2026-12-25 | H-261101-06 | One incremental SAT session for the 25 symmetric instances with selector literals: do shared GP lemmas cut the total time? | 1 2 2 1 2 | a few core-h | two orders; below 1.5x closes it, above 2x makes it the campaign default |
| [E-261101-08](experiments/E-261101-08-relaxed-s1-twelve-faces/) | parked 2026-12-25 | H-261101-07, DR12 | Relaxed S1 target, a goal in itself: 12 faces, six extra segments (genus 7, the smallest S1 case; corrected 2026-11-10, this row said "three doubled pairs"), after Roest-Vigh calibration (done, STATUS 3g); deferred 2026-11-12 in the constructive queue above | 2 2 2 2 2 | one night per family | calibration fails -> fix engine, do not run n = 12 |
| [E-261101-12](experiments/E-261101-12-maximal-face-neighbourly/) | parked 2026-12-25 | H-261101-07, DR12, DR15 | Umbrella row of the focus, split on 2026-11-03 into E-261103-01 to -07 (S5 queue above). **Focus target since 2026-11-03 (`STRATEGY.md`): (9, 3) first, stretch (10, 4)** (SPEC S5, `--target S5`); the strategy review splits this row into experiments. Maximal face-neighbourly cubic polyhedra per genus, (F, g) = (8, 2), (9, 3), (10, 4), (11, 5) with 2, 3, 3, 2 doubled pairs; (8, 2) only as a warm-up if it calibrates the (9, 3) method; symmetric ansatzes first (black-box engines were underpowered there) | 1 2 2 2 2 | literature 1 session; then 1 night per case | (9, 3): an S5 PASS (`candidate-check`), or every map tried UNSAT with a written power statement; then (10, 4) under the same rule |

Done or merged this cycle: [E-261102-03](experiments/E-261102-03-chirotope-alt-cap-or-wall/) (done 2026-11-03, night 7: full-map frontier unchanged with the cap lifted, 0/12 at 120 min, R6k k = 8, 9 4/4 each) and [E-261102-04](experiments/E-261102-04-genus-ladder-engine-score/) (done 2026-11-03, night 7: genus-ladder search, R4 0/14, R5 5/10 at 6 min); [E-261102-02](experiments/E-261102-02-chirotope-first-night2/) (killed 2026-11-03 before any run, by the pre-registered rule of E-261102-03); [E-261101-23](experiments/E-261101-23-k-face-subinstances-face-cegar/) and [E-261101-25](experiments/E-261101-25-chirotope-first/) (done 2026-11-02, night 6, both UNDERPOWERED: a final-polynomial LP without a time limit hung 9 of 10 shards; follow-ups E-261102-01, -02); [E-261102-01](experiments/E-261102-01-kface-sweep-completion/) (done 2026-11-02, LOW-YIELD@4.2 core-h for exclusion on the greedy face set at k <= 9, UNDERPOWERED for realization); [E-261101-07](experiments/E-261101-07-pinned-hemisphere-margin/) (done, verdict ARTEFACT:
the "pinned margin" was a floor of `gauss_gate.hemisphere_margin`; its real question is E-261101-19);
[E-261101-13](experiments/E-261101-13-exact-covering/) (killed: merged into E-261101-06, exact covering on chambers).

Below the gate (T + D < 3; run only after re-scoring with a written reason):

| ID | Question | T D F G R | Why below |
|---|---|---|---|
| [E-261101-04](experiments/E-261101-04-normals-first-power-study/) | Power of normals-first: how often is the *control* SAT at radius r? | 1 1 2 1 2 | re-scored 2026-11-01: the Wendel estimate (`reviews/fresh-eyes-review.md` 2.3) predicts the answer; run a 2 core-h check only if E-261101-17 finds widths comparable across genus |
| [E-261101-14](experiments/E-261101-14-chirotope-chambers/) | Chirotope chambers of the 247 archive realizations | 1 1 2 1 2 | descriptive; E-261101-17 measures the same spaces with a decision attached |

## Parked methods (budget or power limits, not refuted)

The historical measurements in `STATUS.md` §3 remain. The 2026-11-12 owner decision withdraws the
LOW-YIELD inference for E-261107-01 and E-261108-01: recovery controls did not measure discovery power.
Archive face descent, cyclic arrangements and native (10,3) sampling are demoted at this budget. None is refuted. A new run needs a `PLAN.md` that says what is different this time (objective, ansatz, power, scale)
and which outcome would change the estimate. An unchanged re-run at a similar budget is expected to repeat the
result, so it scores D = 0 and does not pass the gate.

| Method | Measured yield | What would make a new run informative |
|---|---|---|
| Genus ladder / arch / glad climbing (DR1) | genus 3 for 4 types, genus 4 never, nights 3-5 | a handle choice that passes the Gauss gate (k_tau = -1), or a new type; or a target below the ravine: the 9-face ladder E-261103-04 (explore, 2026-11-03) |
| Normals-first / k-drift climbing (DR2) | 12,202 UNSAT, 0 SAT, ~150 core-h; low power | E-261101-04 shows the control is SAT often enough |
| Closure-first pdefect / sdefect (DR4) | zero defects only with >= 11 non-simple faces | face simplicity inside the model |
| Black-box engines on the pair energy (DR6) | n = 7 solved; plateau at n = 8 and genus 4 | a different objective (e.g. with Gauss-class terms), not more seeds |
| Near-miss repair (DR5) | all 1005 near-misses in the wrong Gauss class (FD11) | a near-miss in the right class |
| Gauss clauses as a SAT speed-up (DR16) | no speed-up observed | - |
| Asymmetric immersion instances without cubing (DR8) | 8/8 timeouts at 2.2 h | cube-and-conquer (E-261101-15) |
| Census-free formula P3 v2 (DR19; E-261116-07, E-261123-02) | (7, 21) in 8 s; 48/48 eight- and nine-face cubes UNKNOWN at 225-560 s, no model even in the cube holding Roest-Vigh and Mizhaev; with guarded multiplicity-word label breaking 16/16 (8, 30) cubes UNKNOWN at 225 s, the vertex-word key fails (7, 21) at 1200 s (3bp) | a changed search measured first on that cube (solution hint or partial pinning, more workers, a longer cap) and its time to a model |
| Nine-plane symmetric sampling, frozen engine (E-261110-04) | 0 hits: C3 3+3+3 and C2 4 x 2 + 1, E = 45, 51, p >= ~9e-4 rejected per decided arrangement (10-19 % censored at 20 s); +-q^w boxes 0 / 551, 0 / 557 classes at eight planes | a family with a measured rate >= 1e-2 at a rung with a known answer and a stated transfer reason; keep the uniform box |

## Decision point

Three scenarios with explicit credences (idea I-261101-17; all CONJECTURE, set 2026-11-01 by the strategy review,
updated by `experiment-conclude` from the "scenario move" line of each `PLAN.md`):

S0 table (unchanged 2026-11-03: no S0 evidence since 2026-11-01):

| Scenario | Credence | What raises it | What lowers it |
|---|---|---|---|
| A: a realization exists | 0.20 | any S3 object of genus >= 4 (E-261101-16, -19); a realizable OM model | per-type OM-UNSAT (E-261101-15); H-261101-10 supported |
| B: all 59 types are OM-UNSAT (as in the vertex version) | 0.55 | a rank-3 UNSAT (E-261101-06); a decided type (E-261101-15); small recurring cores (E-261101-18) | any OM-SAT model |
| C: some types are OM-SAT with only non-realizable models | 0.25 | an OM-SAT model that fails the realizability audit (I-261029-57) | per-type OM-UNSAT |

S5 table (set 2026-11-03 by the strategy review; all rows set 2026-11-08 by `reviews/strategy-review-2026-11-08d.md` §8 and again 2026-11-09 by `reviews/strategy-review-2026-11-09.md` §8, owner-approved; all CONJECTURE; "cannot tell" = not decided within the strategy's
horizon by our tools; moved by the "scenario move" lines of the E-261103 PLANs):

| Case | exists | does not exist | cannot tell | Evidence in one line |
|---|---|---|---|---|
| (9, 3) | 0.01 | 0.99 | 0 | 2026-12-02 (owner-approved final lead review; was 0.03 / 0.97): Mizhaev's Theorem 1 (arXiv:2611.28066, DRAT-checked certificates, CLAIMED) excludes it independently. E-261103-03: all 203 admissible plain formulas UNSAT-VERIFIED (EXACT); m = 3, 4 control passed, census reproduced by a second enumerator, two encoders agree on six maps (E-261109-01..03); still PROVED-1, no human review (lead review 2026-11-09 §8) |
| (8, 2) | 0.01 | 0.99 | 0 | 2026-12-02 (owner-approved final lead review; was 0.02 / 0.98): Mizhaev's Theorem 1 (CLAIMED) excludes it independently. E-261103-03: both plain formulas UNSAT-VERIFIED; m = 3, 4 control passed and census reproduced (E-261109-01, -02); conditional PROVED-1, not reviewed (lead review 2026-11-09 §8) |
| (10, 4) | 0.10 | 0.50 | 0.40 | 2026-11-16: all 1117 admissible maps UNSAT-SOLVER (stratum C plain, A + B normalised; STATUS 3ad, 3ao); the review's 0.03 / 0.87 / 0.10 not applied (owner did not ask). 2026-11-10 (owner-approved; was 0.15 / 0.50 / 0.35): stratum C 360/360 UNSAT-SOLVER (E-261109-06) is weak evidence against, laptop-only compute raises "cannot tell". E-261108-03: kissat decides four maps in <= 2749 s (UNSAT-SOLVER), sweep priced at about 424-475 core-h (scenario); four UNSAT-SOLVER maps are no existence evidence; proof checking of long solves does not fit 48 GB (lead review 2026-11-09 §8) |

Targets of 2026-11-10 (`reviews/strategy-review-2026-11-10.md` §4, owner-approved 2026-11-10; all
CONJECTURE: planning weights of one AI session, not evidence; moved by the "scenario move" lines of the E-261110 PLANs):

| Case | exists | Evidence in one line |
|---|---|---|
| (10, 3) face-minimal, single adjacencies (S6) | 0.25 | all twenty normalised formulas UNSAT-SOLVER (E-261116-02, -05, STATUS 3ar, 3as; planning only), no embedded polar chart (3at); the vertex version is realizable at genus 3 (CLAIMED); credence unchanged, S6 parked |
| eight mutually adjacent faces at genus 4, (8, 4) (S1) | 0.35 | 2026-12-09: held after the symmetric-slice solver pass (STATUS 3bq). P1/P2 retire the equivelarity premise. Free-C2 and asymmetric cases remain open. |
| nine mutually adjacent faces, genus >= 4 (S1) | 0.28 | parked by the owner (O5, 2026-11-23); the symmetric (9, 4) strata and the equivelar slice are tested, the non-equivelar (9, 4) remainder and genus >= 5 are untouched. 2026-11-23 (owner-approved final lead review, point 11; was 0.35): all 1071 admissible equivelar (9, 4) plain formulas UNSAT-SOLVER (STATUS 3bn), the slice analogous to the only realizable (8, 3) one (2 of 51); non-equivelar genus 4 and genus >= 5 untouched; none is a negative result. 2026-11-22 (owner-approved final lead review, point 11; was 0.45): the pre-registered forecast "both uniform symmetric slices UNSAT-SOLVER at genus 4 -> 0.35-0.40" fired; C3 (9, 5) has no map (EXACT); the C2 (9, 5) random 10 % and 20 plain formulas on symmetric nine-face maps UNSAT-SOLVER; none is a negative result; asymmetric maps untouched. 2026-11-18 (owner-approved lead review §7; was 0.55): zero hits in the C3 3+3+3 and C2 4 x 2 + 1 nine-plane families, the face-transitive (9, 4) slice empty (EXACT), Stage A 0 of 2004, the rung-below census only its source; none is a negative result. Eight exist at genus 3 (Mizhaev, Roest-Vigh); (9, 3) excluded at formula scope |
| relaxed Szilassi-12, genus >= 7 (S1) | forecast retired | P1/P2 by fransys-code at genus 11 registered EXACT (STATUS 3br). |
| twelve mutually adjacent faces at genus ≤10 (S1) | unquantified | Two selected genus-11 arrangements provide controls. No calibrated genus-reduction rate. |
| (10, 4) S5 | 0.10 (the row of the table above) | stratum C 360/360 UNSAT-SOLVER is weak evidence against; laptop-only compute raises "cannot tell" |
| S0 | the S0 table above (A = 0.20) is unchanged (owner, 2026-11-10); the handoff session's weight was 0.05 | no S0 evidence since 2026-11-01 |

Spectrum problem (set 2026-12-25 by the [final review](reviews/strategy-review-2026-12-25-final.md), owner-approved; all CONJECTURE, planning weights of AI sessions, not evidence):

| Case | Credence | Evidence in one line |
|---|---|---|
| a solid with 15 pairwise adjacent faces exists | 0.60 | 12 + 3 would continue 8 + 3 = 11, a pattern with one case; the searches so far were nearly blind or far from complete |
| a solid with 13 faces exists | 0.45 | 10 + 3, never searched in this way |
| one formula for all odd n from 11 on | 0.30 | the part with 8 faces inside 11 is the first solid of the even rule |
| 13 or 15 faces found by the end of January 2027 | 0.25 | the price of the search is known, whether 15 has this form is not |

Rules for S5: both (8, 2) and (9, 3) decided non-existent -> write the note, focus moves to (10, 4) with E-261103-07
(fired 2026-11-08: owner approved lead review 2026-11-08d; the note is gated by week items 1, 3, 4 and says that no
independent review took place);
(9, 3) exists -> the stretch starts from the method that found it; E-261103-03 stalls on models that neither realize nor
certify -> build the realizability stage (I-261029-57) before more SAT.

Exploration quota (I-261101-22): while the focus target has no result, one run in two is drawn from the mutation pool
(a parked method with one stated change, a re-scored below-gate row, or a new idea), logged as "explore" (`STRATEGY.md`
section 2; PROTOCOL 8a's default is one in four). No construction engine runs on the target before it is scored on the
benchmark ladder: for S5 the rungs are R2 / R3 (the 8-face objects) and the (8, 2) maps, as controls inside E-261103-04
and E-261103-05.

Rules. After E-261101-06, -18, -16, -19 and -17: if B >= 0.7, run the certified campaign (E-261101-15 scaled to all
types, with `polyhedraproof` if they agree on predicates); if A >= 0.35, put the constructive items first (the
arrangement or the path that raised it); if C >= 0.4, build the realizability stage before more SAT; otherwise
publish the shareable results (`STATUS.md` section 5) and re-plan. Decide from the table, not from sunk cost.
