# E-261222-04: adversarial review of the proof

* **Reviewer**: Codex (gpt-6.3-astra, effort high), another AI system than the author, three rounds on 2026-12-23. A filter, not a review in the sense of `SPEC.md` §5: no human has read the proof.
* **Claim under review**: the theorem of [PROOF](PROOF.md): for all even k0, k1, k2, k3 >= 2 the rule gives a closed polyhedron with n = k0 + k1 + k2 + k3 pairwise adjacent faces.
  **Scope**: theorem, an infinite family. It gives S1 for every even n >= 8.
* **Evidence received**: PROOF.md and read access to this folder. Asked for: every line, every table row, counterexamples, and a program of its own.
* **Independent checks run**: [referee.py](reviewer/referee.py), written from section 1 alone, standard library, exact fractions, delta = 1e-16, eps = 1e-32. For every size: no four planes through a point, bounded, no alternation around an edge line, three faces at
  every vertex, one simple polygon per plane, all pairs adjacent, V = n(n - 2)/2, the places named in section 7, and that every new polygon of section 6 meets the earlier ones in one arc. OK for all 625 sizes from 2, 4, 6, 8, 10 (175 classes under XOR) and for (10, 12, 4, 6) and
  (40, 2, 2, 2). Rerun by the author: same output, 18 s.
* **Objections, round 1** (no counterexample; all tables correct in content): (1) general position not proved; (2) isolated contacts of polygons not excluded; (3) Lemma 6 false on other sheets; (4) the end of the last ray in Lemma 5(d); (5) no point K_0 for k = 2, and a missing bound for i = 1;
  (6) "small enough" not reduced to finitely many determinants; (7) a closed cell where an open one is needed in the boundedness argument; (8) two rounded numbers in the table for E3; (9) the direction of the line in Lemma 1; (10) states that coincide behind an earlier sheet. The last paragraph on odd sizes needed its own argument.
* **Resolutions**: the text was rewritten. New Lemma 3 (general position by the limits of the determinants), Lemma 6 (bounded) before the gluing, the argument with the two possible bridging polygons in section 6, separate points for k = 2, exact fractions.
* **Round 2**: seven of ten repaired; six remaining points, all of wording or domain (what the constant signs of the determinants imply, a fixed direction in Lemma 4, an intermediate negative sheet in Lemma 9, the front for k = 2, contact through E2 in the last section). Worked in.
* **Round 3** (changed places only): "Apart from the minor domain and notation issues above, I know of no remaining mathematical error or gap." These were two half-sentences in Lemmas 3 and 4 and are repaired.
* **Remaining uncertainty**: both author and reviewer are AI systems. The finite checks prove nothing about larger sizes. The last wording changes after round 3 were not read again.
* **Review status**: ACCEPT by an AI filter; the label stays PROVED-1.

The solids themselves were checked separately: a third checker by a separate AI agent accepted the solids of the rule with 10, 12 (three kinds), 14 and 18 faces and rejected its controls. Its warning: they are extremely thin (smallest feature down to 1e-13 of the
diameter), so use the integer planes; planes rounded to nine digits fail for (6, 2, 2, 2) and for 18 faces.
