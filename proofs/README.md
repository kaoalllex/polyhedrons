# Proofs

What this project has proved about polyhedra in which every two faces share an edge. The solids themselves are in the
[3D viewer](https://kaoalllex.github.io/polyhedrons/) and in the [witness list](../research/12-faced-polyhedron/witnesses/README.md).

**Please read first.** An AI system wrote these texts. A second AI system has read all of them except the newest one, on [rotations](rotations.md); on 2026-12-23 it found a false lemma in the parity text, which is [corrected](parity.md#correction). No mathematician has
reviewed any of them. The computations can be repeated with the commands [below](#check-it-yourself). If you find a gap or an error, please
[open an issue](https://github.com/kaoalllex/polyhedrons/issues).

## The solids

A solid here is bounded by one closed surface that does not pass through itself. Every face is a flat polygon without holes, different faces lie in
different planes, exactly three faces meet at every vertex, and every two faces share **at least one** edge. The number of holes (the genus) is free.
The stricter problem, **exactly one** edge for every two faces, is [another question](#the-strict-12-face-problem).

## Theorems

| Text | Statement | What it rests on |
|---|---|---|
| [Every even number of faces](even-number-of-faces.md) | For every even n ≥ 8 there is such a solid with n faces. It has n(n − 2)/2 vertices and (n − 2)(n − 4)/8 holes, and one formula gives its planes. | A written proof (PROVED-1). Two programs that share no code confirm the formula in exact arithmetic, one for all 81 sizes with up to 24 faces, one for 627 sizes with up to 46 faces. |
| [Nine faces have no symmetry](nine-faces-have-no-symmetry.md) | If there is a solid with nine faces, it has no symmetry, whatever its number of holes. No solid with five or more faces has a mirror symmetry. | A written argument (PROVED-1) and two computer proofs (CERTIFIED: 17 and 15 GB, accepted by the formally verified checker [cake_lpr](https://github.com/tanyongkiam/cake_lpr)). The mirror part is proved by hand. |
| [Five and six faces](five-and-six-faces.md) | There is no solid with five or six faces. This was known; the text is an independent check. | A written argument (PROVED-1) and a complete search in exact arithmetic. |
| [Rotations](rotations.md) | If such a solid has a rotation of order k ≥ 4 as a symmetry, then n is a multiple of k and at least 2k. For odd n every symmetry is a rotation: with 11 faces only one half-turn is possible, with 13 faces one half-turn or rotations by 120 degrees. | A short written proof (PROVED-1), not yet read by the second AI system, except the section on rotations by 120 degrees. |
| [Parity](parity.md) | If n leaves the remainder 1 or 2 after division by 4, some two faces share an even number of edges. For solids with a half-turn, the number of holes is tied to the points where the axis crosses the surface. | Short written proofs (PROVED-1). |

With the solids known before, this settles every number of faces except 9 and the odd numbers from 13 on ([table](../README.md#which-numbers-of-faces-are-possible)).

## Nine faces: a complete search

Two programs, written separately, searched a complete list of 9,276,595 types of arrangements of nine planes in general position and found no solid. By a written argument every solid with nine faces would show up in one of these types: [the argument and the checks](nine-faces.md). The searches left no certificate that others can check, so we do not count this as a theorem.

## The strict 12-face problem

Is there a polyhedron with 12 faces in which every two faces share exactly one edge? It would have 6 holes. We have neither a solution nor a proof that
there is none. A preprint, [arXiv:2612.22739](https://arxiv.org/abs/2612.22739) (December 2026), claims a computer proof that there is none; we have not checked it.
Our computer proofs cover the symmetric case, and their certificates are in the [release `state-2026-11-01`](https://github.com/kaoalllex/polyhedrons/releases/tag/state-2026-11-01):

* **Such a polyhedron has no symmetry** (CERTIFIED, 25 cases). This confirms the result of [Moki and Julio](https://github.com/Hashirama1337s/szilassi-12) (2026) with an independent program.
* **Even if the surface may pass through itself** (a polyhedral immersion), it has no rotational symmetry (25 cases, proofs checked with `drat-trim`). The written part is not finished: [state of the work](../research/12-faced-polyhedron/proof-no-symmetric-immersion/README.md).

## How sure is this?

| Label | Meaning |
|---|---|
| CERTIFIED | a computer proof whose certificate was accepted by a separate checker, with a written argument that the formulas say what they should |
| PROVED-1 | a written proof by one author that no independent person has reviewed; a text by an AI is at most this |
| EXACT | a computation with whole numbers or fractions, no rounding, that our test suite repeats |

The full list of labels is in [SPEC, section 5](../research/12-faced-polyhedron/SPEC.md). "Nine faces have no symmetry" needs both parts, so as a whole it is no better than PROVED-1.
The search for nine faces has none of these labels as a whole. Its argument is PROVED-1. The outcome of its programs is called UNSAT-SOLVER in our [ledger](../research/12-faced-polyhedron/STATUS.md): they found nothing, and there is no certificate that a checker has accepted.

## Check it yourself

Plain Python 3 is enough, no packages. Every command takes less than a minute.

```bash
git clone https://github.com/kaoalllex/polyhedrons
cd polyhedrons/research/12-faced-polyhedron
```

A solid with 10 faces from the formula, then the exact check. Four even sizes give their sum as the number of faces:

```bash
python3 experiments/E-261222-04-the-rule/rule.py 4,2,2,2 ten.json
python3 witnesses/verify_s1_cells.py ten.json
```

All 81 sizes with 8 to 24 faces, and the tables of the proof against the exact solids:

```bash
python3 experiments/E-261222-04-the-rule/rule.py battery 24
python3 experiments/E-261222-04-the-rule/proof_check.py 24
```

The program of the second AI system, 625 sizes:

```bash
python3 experiments/E-261222-04-the-rule/reviewer/referee.py
```

Five and six faces:

```bash
python3 reviews/2026-12-22-joint-annealing/planes56.py
```

The search for nine faces has [its own commands](nine-faces.md#check-it-yourself). The two proofs that nine faces have no symmetry take about one hour, 17 GB of disk space, the solver CaDiCaL and the checker `cake_lpr`:
[`certify.sh`](../research/12-faced-polyhedron/experiments/E-261223-01-nine-faces-one-formula/certify.sh) makes them again. The files were too large to keep; their hashes are in the
[logs](../research/12-faced-polyhedron/experiments/E-261223-01-nine-faces-one-formula/results/run2).

## What we do not claim

* That the results are new. We searched the literature (December 2026) and found no earlier solid with 10, 11 or more than 12 faces and no infinite series. That is no proof.
* That the number of holes is the smallest possible.
* A theorem about nine faces without symmetry. The search was complete, but it left no certificate, and no human has read its argument.
* Anything about 13, 15, 17, ... faces. Searches without a hit prove nothing.
