# The project seen with fresh eyes, 2026-12-23

Asked for by the owner: a critical and creative look at the whole project, its ideas and hypotheses, and at what the world found in the last two months, much of it with AI. Written by the AI session that also made the runs of this evening, so it is no independent review.
It changes no strategy; the strategy review follows the result on nine faces. Numbers without a link come from [this folder](README.md).

## 1. Short version

* **The jump of 22 and 23 December came from a new question, not from more computing.** Any genus is allowed, the unknown is a set of cells (so the surface is always closed and embedded), and only missing pairs cost anything. Before that: seven weeks and 121 experiments, mostly on the strict problem or at a fixed genus.
* **Structure beats steps.** One solid with 11 faces cost 111 core-minutes, then 17 with merged starts, now about 10 core-seconds with a repair plane. Every gain came from looking at known solids. More nights with an old engine are the weakest investment.
* **For planes instead of faces there is no gap.** Closed solids on 9, 13 and 15 planes exist in which every two planes share an edge (EXACT, two programs). They fail only because one, two or four planes carry two faces each ([I-261223-18](../../ideas/I-261223-18-planes-instead-of-faces.md)).
* **The known solids are far more alike than they look.** All solids with 11 faces share one arrangement on the edges of the core, whatever program found them; so do all with 10. This is the best new lead for a rule for odd n.
* **The largest risk is not mathematical**: no person outside has read a proof or checked a solid.
* **Next target after nine: 15 faces with a half-turn, not 13.** The odd numbers with a solid are 7 and 11; 5 is impossible, 9 and 13 have resisted everything. All of this fits "odd n works when n = 3 (mod 4)". That is a guess from four cases, no theorem.

## 2. What stands and how firmly

| Claim | Basis | Weak point |
|---|---|---|
| Solids with 10, 11, 12 (genus 10), 14, 16, 24 faces | integers, three or four programs | "new" rests on searches that found nothing |
| A solid for every even n >= 8 | AI proof, direct check up to 24 | no human reader, no formal proof |
| None with 5 or 6 faces; none with 9 and a symmetry | AI proofs, formulas with checked proofs | same |
| Nine faces, no symmetry | half of all 9,276,595 arrangements, none so far | one program for the search; the list agrees with the published number |
| 13, 15 | near-misses only | a near-miss is no evidence in either direction |

## 3. Critical remarks

1. **The ledger describes the old project.** 118 of the 130 open ideas, 31 of the 35 open hypotheses and 21 of the 23 planned experiments are older than 22 December and belong to the strict problem or to fixed genus. A reader cannot see the live dozen. Proposal: park them in one commit.
2. **Discovery came from sessions, decisions from plans.** The solids with 11 and 16 faces, the core tetrahedron and the repair plane came from minutes of free exploration. The plans were good at ending things. Keep both: free minutes on two cores by day, a plan only for a night or for a negative claim.
3. **A control must resemble the target.** Tonight growth from n to n + 2 found 10, 12 and 14 faces without help, but it stayed at the same energy 3.2 for 11 to 13 and also for a single start from 14 to 16, where solids exist. So 3.2 at 13 means "hard for this method" and nothing more. Taking a plane away failed on its control (12 to 11), so its failure at 13 says nothing.
4. **Near-misses are not progress.** 15 faces have been one face piece away since the first night, for 16 core-hours. The useful question is which structure all misses share.
5. **Our own tools have faults.** `on_planes.py` found 0 of 4 solids on eleven planes because a variable was two bits too short. It did no harm, but the claim on nine faces will rest on the same family of code. If nine is to be published as impossible, the second program ([E-261223-11](../../experiments/E-261223-11-nine-planes-second-program/README.md)) is worth its night.
6. **Others work on the same question.** Röst and Vígh, Mizhaev, Pirozhkov and fransys-code all published on it between September and December ([README](../../../../README.md)). Waiting costs priority; the letter to fransys-code is nearly written.

## 4. News from outside and what it gives us

A search on 2026-12-23 found no new solid with pairwise adjacent faces by others.

| Source | What it says | Use here |
|---|---|---|
| [arXiv:2612.22739](https://arxiv.org/abs/2612.22739), Pirozhkov, 14 Dec | claims that the strict problem with 12 faces has no solution, 59 refuted formulas | if right, the first goal of this project is settled; comparing his formulas with ours is cheap and useful to both sides |
| [arXiv:2609.15850](https://arxiv.org/abs/2609.15850), Gu and Knauer | two conjectures on oriented matroids fail: a walk by single changes does not always reach every arrangement of pseudoplanes | a warning, nothing to take: our walks move real planes, and those are always connected; a walk over abstract arrangements would not be complete by itself |
| [arXiv:2611.38364](https://arxiv.org/abs/2611.38364), Sudermann-Merx and Stead | records for the Heilbronn problem by a pipeline written with an AI agent: symmetric starts, ruin and recreate, moves between neighbouring n, exact end check | the same plan for us: one table for all n instead of one engine per n, [I-261223-19](../../ideas/I-261223-19-one-table-for-all-n.md) |
| [arXiv:2611.23244](https://arxiv.org/abs/2611.23244), Ge and others | takes an AI counterexample apart and turns it into a family: start where failure is impossible, then add what breaks the bound | our even rule was found that way; do the same with the 48 solids with 11 faces |
| [arXiv:2612.33727](https://arxiv.org/abs/2612.33727), Bhowmick; [arXiv:2612.34200](https://arxiv.org/abs/2612.34200), Holmsen and Lee | a counterexample with 36 pseudolines; a better lower bound by repeated substitution | substitution (replace one line by a bundle) is our step from n to n + 2; their recursion replaces all lines at once, which we have not tried |
| [arXiv:2611.29811](https://arxiv.org/abs/2611.29811), Liu | how proving and checking agents are built | a checker that never sees the author's argument finds more; our Codex reviews work like this |
| [list of AI results](https://en.wikipedia.org/wiki/List_of_mathematical_discoveries_made_with_artificial_intelligence) | many large claims in autumn 2026, several with Lean proofs, few refereed | an AI proof without Lean or a reader now counts for little; this speaks for the Lean pilot (owner: later) |

## 5. New ideas, in the order I would try them

| Idea | Price | Gate | What kills it |
|---|---|---|---|
| **Repair plane for 15** ([I-261223-17](../../ideas/I-261223-17-repair-plane.md)): near-solids with 14 faces and a half-turn, then all places of the last plane | near-solids are the bottleneck; best energy so far 3.2, needed about 2 | the same loop finds 11 faces by itself (passed) | no near-solid with 14 faces in a night |
| **Words on the core edges**: a solid is described by the order of its sheets on four edges of the core tetrahedron. Write down these words for the 48 solids with 11 faces, find what 8 to 10 to 12 does to them, write the words for 15 and test only those. **First look the same night** ([I-261224-01](../../ideas/I-261224-01-words-on-the-core-edges.md)): all 39 solids with 11 faces have one word, all 16 with 10 one other; P1 and P2 have a third kind. The word alone is not enough from 10 planes on | thinking, minutes of computing | what the solids with 10 faces share must lead to one of them by exact search | nothing in common beyond the word |
| **One table for all n** ([I-261223-19](../../ideas/I-261223-19-one-table-for-all-n.md)): archive for every n from 8 to 16, moves n to n - 1, n + 1, n + 2, annealing in between | one night on 8 cores | the table must fill 8, 10, 11, 12, 14 by itself | 13 and 15 stay empty while 16 fills |
| **Planes instead of faces** ([I-261223-18](../../ideas/I-261223-18-planes-instead-of-faces.md)): measure how many planes must carry two faces for each n | an hour | known solids give 0 | - |
| **A reason for n = 3 (mod 4)**: with a half-turn no solid with 9, 10, 13 or 14 faces was ever found, although 10 and 14 exist without it. Look at the quotient surface and its fixed points ([I-261222-03](../../ideas/I-261222-03-second-parity-invariant.md)) | thinking, no computing | must allow 8, 11, 12, 16 | a solid with 10 faces and a half-turn |

## 6. Proposal

1. Tonight: finish the nine-plane list (3.6 h on 8 cores). Nothing else depends on it more.
2. If it finds nothing: the owner decides whether "no nine" is to be published. If yes, the second program; if no, go on to 15.
3. Then by day the words on the core edges, and one night for the common table. No further night for 13 alone.
4. Before the next result, not after it: one page for a human reader with the solid with 11 faces and the even rule.
