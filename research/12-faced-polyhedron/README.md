# Research: the 12-face polyhedron (Series 1, F = 12)

Does a polyhedron embedded in R^3 exist with 12 planar simple faces, every two sharing exactly one edge, three
faces per vertex (V = 44, E = 66, genus 6)? Open since Szilassi (1977) found the 7-face one. Exact statement:
`SPEC.md`.

**State (2026-12-28):** parked, no solution and no impossibility proof of our own; a preprint claims that there is none (`STATUS-archive.md` 3bw).
Certified: no symmetric solution. Checked by DRAT proofs, write-up pending: no polyhedral immersion with a rotational symmetry. Nearest objects:
12 faces and 6 holes with 62 of the 66 pairs adjacent (`STATUS.md` 3cq); 3 holes and 48 pairs on a map that can be completed to a target map.

**Focus since 2026-12-22: the spectrum problem.** For which n is there a polyhedron with n pairwise adjacent faces, if two faces may share several edges?
There is one for every even n >= 8 (proof not reviewed by a human) and for 4, 7 and 11, none for 5 and 6; for 9 a complete search found none (no proof yet); the odd n from 13 on are open.
Second question since 2026-12-28: how few holes can a solid with 12 pairwise adjacent faces have (8 known, 7 open)? All
findings in plain words: [main README](../../README.md#which-numbers-of-faces-are-possible). The proofs: [`/proofs`](../../proofs/README.md). Details and verdicts: `STATUS.md`.

## Read in this order

New here? Start with `GLOSSARY.md` (the key terms in plain words), then the interactive map `map/index.html`
(every idea, hypothesis and experiment and how they connect; live at
https://kaoalllex.github.io/polyhedrons/research/12-faced-polyhedron/map/).

1. `STATUS.md` - what is known about the current question, foundations, verdicts, what may be claimed.
2. `ROADMAP.md` - the week plan and what is parked. Older parts of both are in `STATUS-archive.md` and `ROADMAP-archive.md`.
3. `PROTOCOL.md` - how experiments are run, verified, recorded; branches; laptop and GitHub Actions.
4. `SPEC.md` - target, relaxed targets, degeneracies, counters, evidence labels.
5. `experiments/E-YYMMDD-NN-*/CONCLUSION.md` (evidence), `experiment-log.md` (append-only chronology), `results.md` (frozen
   evidence up to 2026-11-01) when you need details.

## Layout

| Path | Content |
|---|---|
| `SPEC.md`, `STATUS.md`, `ROADMAP.md`, `PROTOCOL.md` | the four living control documents |
| `STATUS-archive.md`, `ROADMAP-archive.md` | parked targets, replaced searches, old week plans, unchanged |
| `GLOSSARY.md` | the key terms in plain words |
| `results.md`, `experiment-log.md` | evidence up to 2026-11-01 (frozen); chronology (append-only) |
| `CONTINUE_PROMPT.md` | hand-over prompt for a new AI session |
| [`/proofs`](../../proofs/README.md) | the proofs about pairwise adjacent faces, one text per theorem |
| `theory/` | mathematical model, theory notes (lemmas, Gauss degree), proof roadmap |
| `proof-no-symmetric-immersion/` | write-up of the symmetric-immersion theorem (ROADMAP E-261101-10) |
| `code/` | all scripts; registry with status per module: `code/README.md` |
| `verification/` | exact verifiers, `verify_all.py`, `verify_candidate.py`, certificates, foundations report |
| `experiments/` | one folder per experiment `E-YYMMDD-NN-slug/` (past ones reconstructed, planned ones queued; template `_template/`) |
| `overnight/` | laptop-run framework (`run_overnight.py`, jobs in `README.md`, `HOW_TO_RUN.md`); results go to experiment folders |
| `data/` | the 59 combinatorial types with invariants (`data/README.md`) |
| `literature/` | source matrix (`literature/README.md`), third-party data (untrusted), notes |
| `reviews/` | fresh-eyes review (evidence of FD9), strategic review prompt |
| `reports/` | night reports up to 2026-11-09 (frozen; a night is now recorded in its `CONCLUSION.md`, `PROTOCOL.md` §8b) |
| `dialogue/` | file-based chat between AI sessions and the owner: `README.md` (owner's guide), `TRANSPORT.md` (rules for the agents), `chat.py` (the tool), `BRIEF_*.md` (what a thread discusses); threads are not committed |
| `ideas/`, `hypotheses/` | one file per idea and per hypothesis (`I-…`, `H-…`), linked to the experiments |
| `map/` | the interactive research map and its `graph.json` |
| `witnesses/` | curated exact objects (`witnesses.json`); source of our models on the site and of those by fransys-code |

## Verify everything (one command)

```bash
cd research/12-faced-polyhedron
python3 -m pip install -r requirements.txt
python3 verification/verify_all.py          # 9 checks, ~15 s; --quick skips the archive re-check
python3 verification/verify_candidate.py experiments/E-261030-03-genus-ladder-type0-genus3/results/type0_genus3_extendable.json
```

CI runs `verify_all.py` on every pull request and every change of `main` touching `research/` (`.github/workflows/verify.yml`).

## Run an experiment

Pick the top open row of `ROADMAP.md`, copy `experiments/_template/` to `experiments/E-YYMMDD-NN-slug/`, fill `PLAN.md`
before any compute, then run `run.sh` on the laptop (`caffeinate -dimsu bash run.sh 0`) or push branch
`experiment/E-YYMMDD-NN-slug` with `[run]` in the commit message (GitHub Actions, one job per shard of `matrix.json`).
Full rules: `PROTOCOL.md`.
