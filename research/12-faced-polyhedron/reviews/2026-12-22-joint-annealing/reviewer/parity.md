# Second and third reading of the parity text

Reports of Codex (gpt-6.3-astra, high) of 2026-12-23 on [`proofs/parity.md`](../../../../../proofs/parity.md), unchanged. AI agents are not independent reviewers (SPEC section 5).
The first reading is part of [search-review.md](../../../experiments/E-261223-10-all-arrangements-of-nine-planes/reviewer/search-review.md).

# Second reading: the text with Lemma 3 as it was until 2026-12-23

All mathematical findings below are **PROVED**, including the counterexamples. No computation or guess is involved.

### Lemma 1 — ACCEPT

- The link of a vertex is a circle divided into three face sectors, so its degree is three. Thus \(3V=2E\).
- Euler’s formula applies because the faces are discs and an embedded closed surface in three-space is orientable.
- Each edge contributes exactly once to the sum over unordered face pairs, even when a pair shares several edges.
- The subtraction and the four residue classes are correct. Adjacency excludes zero from the even counts.

No gap found.

### Lemma 2 — ACCEPT

Sentence by sentence:

- “By Lemma 1 ... odd.” Correct under the restored adjacency assumption.
- “Pairs that r moves come in twos.” Correct. The action is an involution preserving edge counts.
- “Suppose r keeps both faces.” This exhausts the alternative to exchanging them.
- “Perpendicular to the axis or contains it.” Correct by the two eigenspaces of a half-turn.
- “r keeps the solid inside S.” Correct. It preserves the bounded component of the complement.
- “The solid lies on one side ... all along the face p.” Correct **locally at relative interior points**. The inward normal is constant there because the face interior is connected. A half-turn about a line in the plane reverses this normal, contradicting preservation of the solid.
- “Both planes are perpendicular ... parallel and different.” Correct by distinctness of the planes.
- The contradiction with adjacency and the conclusion that the faces are exchanged follow.

The original gap is closed for every genus and shape. I recommend replacing the ambiguous one-side sentence with the inward-normal argument above. Global containment in a half-space would be unjustified.

### Lemma 3 — REJECT as written

Three defects:

1. “The point where the plane p meets the axis” need not exist. Take a cube with its vertical half-turn. Opposite vertical faces have parallel planes.
2. “The line p cap rp” also fails for a kept face. Its plane equals its image, and \(e(p,p)\) has no intended meaning.
3. “Exactly when the axis crosses S at \(x_p\)” is false even for distinct intersecting planes. Other faces can supply the crossing.

**Counterexample to 3.** In the \(xz\)-plane take the polygon whose upper boundary runs through
\((-2,2),(-1,1),(0,3),(1,1),(2,2)\), with vertical sides down to \(z=0\) and a horizontal bottom.
Extrude it over \(-1\le y\le1\). This is an embedded trivalent sphere with distinct face planes, invariant under the half-turn about \(z\).
The faces in \(z=x\) and \(z=-x\) share no edge. Their planes meet the axis at the origin, where the bottom face supplies a crossing.

**Smallest repair.** For \(p\ne rp\), parallel planes give zero common edges. Otherwise \(e(p,rp)\) is odd exactly when the axis meets a common edge of these two faces.
The intersection line is invariant and reversed, so all other common edges pair off.

The final sentence about invariant discs is correct by the fixed-point theorem. Their fixed point is interior because a planar half-turn cannot preserve the local boundary sector at its centre.

Lemmas 4 and 5 use the defective crossing criterion.

### Lemma 4 — ACCEPT AFTER REPAIR

“The four planes of an orbit meet the axis ... in two opposite points” assumes every plane meets that axis. Orbit size four does not imply this.

Both this defect and coincident intercepts occur even under all the stated hypotheses.

**Counterexample to the proof.** Put \(u=y+z,\ v=y-z\). Take the boundary of
\[
-4\le x\le4,\qquad |u|\le f(x),\qquad |v|\le f(-x),
\]
where \(f\) is piecewise linear through \((-4,14),(-3,14),(-2,12),(-1,5),(4,0)\).
The rectangular sections collapse to segments at the ends. The internal breakpoints of the two bounds are disjoint, giving trivalent vertices. The 16 face planes form four orbits of four, none through O, with no axial vertex.
The planes \(u=\pm14\) miss the \(x\)-axis. The planes \(u=\pm2(4-x)\) meet it at the actual crossing \(x=4\), although their faces are elsewhere.

**Repair.** Count actual fixed edges. Each odd orbit contributes one crossing on each half-axis, exchanged by another half-turn. Every crossing belongs to exactly one such orbit because there are no kept faces or axial vertices.
Thus the half-axis count and the conclusion are correct. Lemma 5(b) needs this repaired count.

### Lemma 5 — ACCEPT AFTER REPAIR

Both displayed congruences and both Riemann–Hurwitz calculations are correct.

- An axial vertex is impossible even in (a). The rotation preserves cyclic order on its three incident edges, so it fixes all three individually. Three distinct incident rays cannot all lie on the axis.
- A fixed point is consequently inside a perpendicular face or inside an exchanged pair’s common edge. In the latter case a transverse section has two boundary rays exchanged by reflection about the axis. Exactly one axial ray lies inside the solid, even at a reflex edge. Thus every fixed point really is a crossing.
- In (b), O is absent from S, so every nontrivial stabilizer has order two. The repaired Lemma 4 gives the required counts.

“Plus one if a face is perpendicular to the axis” is false without adjacency. A cube has two such faces and two crossings, with no odd swapped pair.
Replace it with **“plus the number of invariant faces.”** Under pairwise adjacency that number is at most one.

I did not check the empirical data or programs. The ten-face deduction \(c=4\) follows when there are no invariant faces, as pairwise adjacency and even \(n\) guarantee.

# Third reading: the rewritten Lemmas 2 to 5

After it the text got the sentence on fixed points that this report asks for in Lemma 5, and the words "face plane" in Lemma 4.

**Verdict — PROVED.** All four rewritten lemmas are true. I found no counterexample under the stated assumptions. Lemma 5 would benefit from one short justification.

### Lemma 2 — ACCEPT

- **PROVED.** The odd count from Lemma 1 forces an invariant unordered pair. The half-turn preserves adjacency and edge counts.
- **PROVED.** An invariant plane either contains the axis or is perpendicular to it. The inward-normal argument correctly excludes the first case, even for nonconvex faces and positive genus.
- **PROVED.** Two individually invariant faces therefore have distinct parallel planes. Adjacency excludes this possibility. The pair must be exchanged.
- **PROVED.** The attempted counterexample with two invariant faces fails precisely because of adjacency.

### Lemma 3 — ACCEPT

- **PROVED (a).** The half-turn preserves the bounded component and hence the boundary orientation. Its permutation of three incident edges preserves cyclic order, so it fixes each edge.
- **PROVED.** An invariant edge with a fixed endpoint lies on the axis. Three distinct incident rays cannot fit on one line. This excludes both axial vertices and axial edges.
- **PROVED.** Brouwer's fixed-point theorem applies to a nonconvex closed disc. The argument excluding a boundary fixed point is correct.
- **PROVED (b).** Distinct parallel planes are disjoint. Otherwise their intersection is an invariant line. An invariant line other than the axis must meet it perpendicularly.
- **PROVED.** Reflection pairs all common edges avoiding the midpoint. At most one contains it, since it cannot be a vertex. This proves both directions.
- **PROVED (c).** Every axial surface point belongs either to one face interior or to one edge interior. This gives exactly the claimed correspondence.
- **PROVED.** Several face planes can pass through the same axial point without their faces containing it. The rewritten proof correctly distinguishes these cases.
- **PROVED.** The sector argument works even for a reflex dihedral angle. The two opposite axial rays lie in different complementary sectors.
- **PROVED.** Planes parallel to the axis cause no exception. A face plane containing the axis would be invariant and therefore impossible by Lemma 2's normal argument.

### Lemma 4 — ACCEPT

- **PROVED.** Commutativity makes the edge count constant throughout each orbit. Orbit size four excludes every nonidentity face stabilizer.
- **PROVED.** An odd orbit contributes two distinct crossings by Lemma 3. The second half-turn exchanges them, placing one on each half-axis.
- **PROVED.** Each crossing changes sides, and sufficiently distant points are outside. The parity conclusion follows independently of genus.
- **PROVED.** The attempted counterexample involving coincident axial plane intersections fails because only actual common edges count.
- **PROVED.** Editorial clarification only. Replace “no plane through O” and “O is on no plane” with “no face plane through O” and “O is on no face plane”.

### Lemma 5 — ACCEPT AFTER REPAIR

- **PROVED.** Both conclusions and all displayed arithmetic are correct, including the free-action case \(c=0\).
- **PROVED.** The compressed step is “so the quotient surface is closed, connected and orientable”. This uses a standard finite-group quotient theorem implicitly. Orientation preservation alone does not explain the local quotient at a fixed point.
- **PROVED.** Smallest self-contained repair, inserted before Riemann–Hurwitz:
  > Away from fixed points the quotient map is a covering. At each fixed point the stabilizer has order two. In a face, or after unfolding the two incident faces at an edge, its generator acts locally as a half-turn. The quotient is therefore a disc locally, with branching index two.
- **PROVED.** In (b), distinct axes meet only at \(O\notin S\). Thus every stabilizer at a crossing has order two, and the total ramification contribution is exactly \(2\sum_a q(a)\).
- **PROVED.** For precision, replace “a rotation” with “a nonidentity element of the group” in the fixed-point sentence.

### Correction

- **COMPUTED.** The prism has nine distinct face planes, namely \(y=\pm1,\ x=\pm2,\ z=0,\ z=\pm x,\ z=3\pm2x\). Its fourteen vertices are trivalent.
- **PROVED.** It is an embedded genus-zero surface with disc faces and the required half-turn symmetry.
- **COMPUTED.** The faces in \(z=x\) and \(z=-x\) occupy respectively \(1\le x\le2\) and \(-2\le x\le-1\). They are disjoint. Both planes contain the origin, which is an interior point of the bottom face.
- **PROVED.** The axis crosses there. The old equivalence is false, and the correction is mathematically sound.

**Scope.** I did not verify the historical claim “Nothing else in this repository used it” or the numerical datasets. No guesses enter the mathematical verdicts.
