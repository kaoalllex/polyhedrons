---
id: H-261222-05
title: A fan solid exists for every n = 8m
date: 2026-12-22
status: proved
origin: [E-261222-04, I-261222-05]
---

CONJECTURE (S1, genus free). For every even k the fan class "one line tilted the first way, k - 2 the other way, every three
lines turning the same way" ([rule](../experiments/E-261222-04-the-rule/README.md#the-rule)) carries a closed polyhedron with n = 4k pairwise adjacent faces, with
V = n(n - 2)/2 vertices and genus 1 + n(n - 6)/8. True for k = 2, 4 and 6 (n = 8, 16, 24; EXACT). The rival: the three cases are
an accident of small k, and the class has no solid from some k on.

What would move it: a solid at n = 32 (V = 480, genus 105 expected), or a description of the cells of the three known solids
that works for every even k and can be proved. The second would prove H-261222-04. A miss of the annealer at n = 32 moves little.

2026-12-23: proved, PROVED-1, as a special case of the [theorem](../experiments/E-261222-04-the-rule/PROOF.md): the sizes (k, k, k, k). Its lines form a fan of this class (A_i and B_i fall,
A_i/B_i and (A_i + 1)/(B_i + 1) grow; follows from the formulas for g_i and f_i, checked exactly up to i = 199). The symmetry is not needed: any four even sizes work.
