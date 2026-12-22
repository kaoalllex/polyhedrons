# Closed polyhedra with n pairwise adjacent faces for every even n >= 8

Label: PROVED-1 (written by an AI session, not reviewed by a person). `rule.py` builds the objects. `proof_check.py` compares the lists of
sections 4 and 5 with the exact arrangement, `local_check.py` enumerates the local statements of section 4.

**Theorem.** Let k0, k1, k2, k3 >= 2 be even and n = k0 + k1 + k2 + k3. For every small enough delta > 0 and then every small enough
eps > 0 the solid S of section 1 is bounded, and its boundary is one connected closed surface in n planes. Every plane carries exactly one face, a simple
polygon. Every vertex lies on exactly three faces. Every two faces share an edge. V = n(n - 2)/2, E = 3n(n - 2)/4, the genus is (n - 2)(n - 4)/8.

The sizes (n - 6, 2, 2, 2) give SPEC S1 for every even n >= 8. Nothing is claimed about S0, S5 or S6: many pairs share several edges.

## 1. The planes and the solid

L0, ..., L3 are the barycentric coordinates of a tetrahedron, L0 + L1 + L2 + L3 = 1. V_X is the corner with LX = 1 and F_X the plane LX = 0. Indices are
combined by XOR. For a fixed X put Y = X^1, Z = X^2, P = X^3 and a = LY, b = LZ, c = LP, so a + b + c = 1 on F_X.
P is the *partner* of X; the partner pairs are {0, 3} and {1, 2}, so Y and Z are partners too.

**Planes.** The bundle X consists of k = kX planes, called sheets (X, 1), ..., (X, k), with the functions

    h(X, i) = LX + eps delta^(i-1) v_i  for i < k,      h(X, k) = LX,
    v_i = (f_i + g_i) a - (1 - f_i) b + f_i c,          on F_X:  v_i = f_i + g_i a - b,
    g_1 = -1/10,  g_i = 3/2 - 1/i for i > 1,            f_i = 9/10 - g_i/5 + g_i^2/100.

**States.** For a point Q let x be the smallest i with h(X, i) < 0 at Q, and x = INF if there is none; y, z, p are the same for the bundles Y, Z, P. The state of the
bundle X is O if x = 1, W if x is even, C if x > 1 is odd, I if x = INF.

**Solid.** Call a pair of states *good* if it contains a W or is {I, I}. A cell of the arrangement is solid if no state is C, both partner pairs are good, and
not all four states are I. S is the union of the closed solid cells.

**Small numbers.** All statements below are finitely many strict inequalities. We treat delta and eps as positive infinitesimals, eps smaller than every power of
delta; by the transfer principle for real closed fields the statements then hold for all small real delta and all eps < eps(delta). A finite point Q has a real
standard part Q°. "Near q" means Q° = q. Points at infinity are treated in section 7.

## 2. One bundle

Let l_i be the line v_i = 0 on F_X (1 <= i < k). At a point q of F_X on no l_i let the *zone* m(q) be the largest m <= k - 1 with v_1, ..., v_m > 0 at q. The zone k - 1 is called *full*.

**Lemma 1 (layers).** Let Q cross F_X near q from LX < 0 to LX > 0. Then x takes the values 1, 2, ..., m + 1, INF in this order, m = m(q), and the walls are the sheets
1, ..., m + 1. If Q° is not on F_X, then x = 1 for LX < 0 and x = INF for LX > 0.

*Proof.* With t = LX/eps the sheet i is negative iff t < t_i, where t_i = -delta^(i-1) v_i for i < k and t_k = 0. Here t_1 < ... < t_m < 0. If m < k - 1, then t_(m+1) > 0
is larger than all later t_j, because these are smaller by a factor delta; if m = k - 1, then t_(m+1) = t_k = 0. So below t_1 we have x = 1, between t_i and
t_(i+1) with i < m we have x = i + 1, between t_m and t_(m+1) we have x = m + 1, and above t_(m+1) all sheets are positive. QED

So in a full zone the states are O W C W C ... W I (k is even): **every sheet i < k separates W from O or C, and the sheet k separates W from I.**

**Lemma 2 (fan).** For i < j the lines l_i and l_j meet at a = 1/5 - (g_i + g_j)/100, b = 9/10 - g_i g_j/100. There 0.17 < a < 0.2, 0.87 < b < 0.91 and c < 0. At this
point v_s < 0 for i < s < j and v_s > 0 for s < i and for s > j.

*Proof.* f_i - f_j = (g_i - g_j)(-1/5 + (g_i + g_j)/100) gives the point, and a + b - 1 = 1/10 - (g_i + g_j + g_i g_j)/100 > 0 as all g < 3/2. In the same way
v_s = (g_s - g_i)(g_s - g_j)/100 at this point, and the g_i increase with i. QED

Let K_i be the common point of l_i and l_(i+1), 1 <= i <= k - 2. By Lemma 2 the part of l_i on which v_1, ..., v_(i-1) >= 0 is the ray to the left of K_(i-1) (a decreasing), and all of l_1 for
i = 1. On this ray v_(i+1) < 0 to the left of K_i. To the right of K_i all v_j with j > i are positive; this part, from K_i to K_(i-1) (to infinity for i = 1), is called the *front* c_i.

**Lemma 3 (positions).** The lines l_i meet the three lines E1, E2, E3 of F_X as follows. The last column is the same table for the other bundle, in the
coordinate of X, because (LY^1, LY^2) = (LX, c), (LZ^1, LZ^2) = (c, LX) and (LP^1, LP^2) = (b, a).

| Line | Coordinate | l_1 | l_i, i >= 2 | Lines of the other bundle |
|---|---|---|---|---|
| E1 = F_X, F_Y: a = 0 | b | 0.9201 | f_i, falling from 0.71, > 0.62 | Y: 0.0799, then 1 - f_j, rising from 0.29, < 0.38 |
| E2 = F_X, F_Z: b = 0 | a | 9.201 | -s_i with s_i = f_i/g_i falling from 0.71, > 0.41 | Z: -8.201, then 1 + s_j, falling from 1.71, > 1.41 |
| E3 = F_X, F_P: c = 0 | b | 0.9112 | b_i = (f_i + g_i)/(1 + g_i), falling from 0.855, > 0.84 | P: 0.0888, then 1 - b_j, rising from 0.145, < 0.16 |

Hence, moving away from the full zone, X passes the zones k - 1, k - 2, ..., 1, 0 on E1 and E3 (b rising) and the zones k - 1, ..., 2, 1 on E2 (a falling); on E2 at a = 9.201 it passes from
the full zone to the zone 0 at once. X is full on E1 for b <= 0.62, on E2 for -0.41 <= a < 9.2, on E3 for b <= 0.84. The other bundle is full on E1 for b >= 0.38, on E2 for -8.2 < a <= 1.41, on E3 for b >= 0.16.
At the corner V_U the bundles U^1 and U^3 are full and U^2 has the zone 0.

**Lemma 4 (where S is).** Let q = Q° be the standard part of a finite point Q on no sheet.
(a) If q is on no F_X, Q is not in S. (b) If q is on F_X only, Q is in S iff a > 0, b > 0 and X = W.
(c) If q is on exactly two of the planes, Q is in S iff:

| Place | Other states | Solid iff |
|---|---|---|
| E1, 0 < b < 1 | Z = P = I | X, Y in {W, I}, not both I |
| E2, 0 < a < 1 | Y = P = I | X, Z in {W, I}, not both I |
| E2, a > 1 | Y = I, P = O | X = W and Z in {W, I} |
| E2, a < 0 | Y = O, P = I | Z = W and X in {W, I} |
| E3, 0 < b < 1 | Y = Z = I | one of X, P is W and none is C |
| E1 and E3 elsewhere | | never |

*Proof.* (a) All states are O or I, so good pairs are {I, I}, and all four I is excluded. (b) Y and Z are O or I, so both are I; P is O or I, so X must be W. (c) The first five lines are the
definition. On E1 with b > 1 we have P = O, so X would have to be W, but X has the zone 0; with b < 0 we have Z = O, so Y would have to be W, but there LP = c > 1 and Y has the zone 0.
On E3 outside 0 < b < 1 one of Y, Z is O and the other is I. QED

## 3. One sheet

On the sheet (X, i) let r be the smallest j != i with h(X, j) < 0, and INF if there is none. If r < i, then x = r on both sides. If r > i, then x = i on the outer side and x = r on the inner
side. The sets {r = j} are convex.

**Lemma 5.** Let the point of the sheet be near q. (a) i < k and v_1, ..., v_i > 0 at q: r = i + 1. (b) v_1, ..., v_(i-1) > 0 at q, and v_i < 0 or i = k: r = INF. (c) v_j < 0 at q for some j < i: r < i.
(d) Near a point of l_i to the left of K_i, and near all points of the ray of l_(k-1): r = i + 1 and r = INF, separated by the sheet i + 1.
(e) Near an inner point of the front c_i, i <= k - 2: r = i + 1, i + 2, ..., k, INF in this order, separated by the sheets i + 1, ..., k.
(f) Near K_i the sheet i + 1 separates r = i + 1 from r = i + 2, ..., k, INF one after the other; near K_(i-1) all layers of (e) end at the sheet i - 1.

*Proof.* On the sheet i the sign of h(X, j) is the sign of v_j - delta^(i-j) v_i for j < i and of delta^(j-i) v_j - v_i for j > i (of -v_i for j = k). This gives (a) to (d).
Near c_i all v_j with j > i are positive, so the bounds delta^(j-i) v_j fall with j down to 0 for j = k: (e). Along l_i towards K_i only v_(i+1) goes to 0, so the first bound passes the
others one after the other: (f). QED

**Lemma 6 (when the sheet carries a face).** A point of the sheet (X, i) with r > i is on the boundary of S iff the states i and r of X give different values. If one of Y, Z, P is C or
{Y, Z} is not good, this never happens. Otherwise:

| i | r | On the boundary iff |
|---|---|---|
| 1 | even | P is not W |
| 1 | odd | P = W |
| 1 | INF | P = I and one of Y, Z is W |
| even | odd | always |
| even | INF | P = O, or P = Y = Z = I |
| odd, > 1 | even | always |
| odd, > 1 | INF | P = W, or P = I and one of Y, Z is W |
| even / odd > 1 | even / odd | never |

*Proof.* With {Y, Z} good and no C: X = W is always solid, X = C never, X = O iff P = W, X = I iff P = W, or P = I and one of Y, Z is W. QED

## 4. The boundary is a surface with three faces at every vertex

**Lemma 7.** Around a line on two sheets solid and empty cells never alternate.

*Proof.* Two sheets i < j of one bundle: the values around the line are A, A, B, C (states i, i, j, behind both). Two bundles with the states s, s' and t, t': suppose st and s't' are solid, st' and s't
are not. If the bundles are partners, X = W with P not C is solid, so none of the four is W; then st and s't' solid means s = t = s' = t' = I, a contradiction. If they are not partners, every one of
s, s', t, t' is good with the state of its own partner, so st' and s't can fail only if all four states are I there; then s = t' = s' = t = I, a contradiction. QED

Call a point on three sheets *effective* if the solid near it depends on all three signs. Near all other points on sheets S is, by Lemma 7, bounded by a plane or a wedge, or has no boundary.

**Lemma 8.** The effective points are among the following, and exactly the listed ones have three edges; all others have none or two.

| Place | Sheets | Vertices |
|---|---|---|
| K_i | (X, i), (X, i+1), (X, j), j >= i + 2 | all |
| l_i on E1, i < k | (X, i), (X, i+1), (Y, j) | i even: all j; i odd: j = kY |
| l_i on E3, i < k | (X, i), (X, i+1), (P, j) | i even: all j; i odd: j = 1 and j = kP |
| l_i on E2, 1 < i < k | (X, i), (X, i+1), (Z, j) | i even: all j; i odd: none |
| l_1 on E2, a = 9.201 | (X, 1), (X, j), j >= 2, and (Z, 1) or (Z, 2) | with (Z, 1): all j; with (Z, 2): none |
| corner V_U | (U^1, i), (U^2, 1), (U^3, j) | i = k(U^1): all j; other i: none |

*Proof.* *Places.* Three sheets i < j < l of X meet near a common point of l_i and l_j. If x depends on all three, the other sheets before l are positive, so j = i + 1 by Lemma 2. Two sheets i < j of
X and one sheet of U meet near the point of l_i on F_X, F_U. If x depends on both, v_s > 0 there for all s < j, s != i, so j = i + 1 by Lemma 3, except on E2 for i = 1. At these places the other bundle is full, except at
a = 9.201, where Z has the zone 1 (or kZ = 2) and only the sheets 1 and 2 count. Three bundles meet only at the corners.

*Counting edges.* K_i: here Y = Z = I and P = O, so solid means X = W. Let A, B, C, D be the values of the states i, i + 1, j and behind all three. Then C and D differ. The line of the sheets i, i + 1 has the values A, A, B, C on one
side of the sheet j and A, A, B, D on the other, so exactly one half is an edge. The line i, j is an edge where i + 1 is positive (A, A, C, D), the line i + 1, j where i is positive (B, B, C, D); the other halves are not. Three edges.

Two sheets i < j of X and one sheet of U: write the values as three rows (state i, state j, behind both) with two columns (the two states u, u' of U). The line of the two sheets of X is an edge in a column iff
the second and the third row differ there. The other three half-lines are edges iff two rows together have an odd sum: rows 1 and 2, 1 and 3, 2 and 3; their number is 0 or 2. If the rows 2 and 3 differ in exactly one
column, their sum is odd, and there are 1 + 2 = 3 edges. If they are equal, there are 0 or 2. Rows 2 and 3 are:
E1: for i even C and I, values 0 and [U = W]; as exactly one of u, u' is W, they differ in one column. For i odd W and I, values [U in {W, I}] and [U = W]; they differ iff U = I, which happens for the last sheet of Y only.
E3: for i even 0 and [U = W], one column. For i odd [U is not C] and [U = W]; they differ for U in {O, I}, so in one column for the first and the last sheet of P, else in none.
E2, i > 1: the values are [U = W] times [X in {W, I}]. For i even 0 and [U = W], one column; for i odd equal rows.
E2, i = 1: the values are [X = W] times [U in {W, I}], and exactly one of the rows 2, 3 is W. With the sheet (Z, 1), O | W, they differ in one column. With (Z, 2), W | I, they differ in both columns, but the first row is 0 and the sums are
even: two edges.

Corner: U = I. Let A, B, D be the states of U^1, U^2, U^3. Solid means: D in {W, I} and (A = W, or A = B = I and D = W). For i < k(U^1) A is never I, so B does not matter. For i = k(U^1) A is W or I, B is O or I, and exactly
one of the two states of U^3 is W. On that side the solid is the three quadrants "A = W or B = I"; on the other side it is empty (O or C) or the half A = W (I). Both cases have three edges. QED

**Lemma 9.** Near every point the boundary of S is a disc, and every vertex is on exactly three faces.

*Proof.* On a small sphere around a point on three sheets the boundary of S consists, by Lemma 7, of disjoint simple closed curves of arcs of three great circles, and every edge is a corner. A curve without corners is a
whole great circle, and the other two circles have no closed curve in an open hemisphere, so it is alone. A curve with corners has at least two. So with two or three edges there is one curve, and with three it has one side on each circle. QED

## 5. Every plane carries one disc

For the sheet (X, i) let [r; y, z, p] be the closed convex polygon of its points with this r and these first negative sheets of Y, Z, P; "-" stands for INF. Put A1 = [r; -, -, -] and A2 = [r; -, -, 1] with r = i + 1 (r = INF for i = k). Going through the
places of Lemma 4 with Lemmas 3, 5 and 6 gives the complete list of the polygons on the boundary of S. They are added in this order, and the last column names all common edges with earlier ones.

**Sheets i < k**, r = i + 1:

| Polygons | Where | Common edges with earlier polygons |
|---|---|---|
| A1; A2 | c > 0; c < 0 | each other, on the sheet (P, 1), 0 < b < 0.0888 on E3 (P has the zone 0) |
| [r; -, -, p], p even, only for i > 1 | E3, up to b = b_i | p = 2: with A2 and A1, two edges with a common end, near b = 0.0888. p > 2: with A1, where P has the zone p - 1 |
| [r; y, -, -], y even | E1, up to b = f_i | A1, where Y has the zone y - 1 |
| [r; -, z, 1], z even | E2, a > 1 | A2, where Z has the zone z - 1 (for z = kZ: where Z is full) |
| [r; -, z, -], z even | E2, 0 < a < 1 | [r; -, z, 1], on the sheet (P, 1) near V_Y; for z = kZ also A1, two edges with a common end |
| [r; 1, z, -], z even | E2, a < 0, down to -s_i (i > 1) or -8.201 (i = 1) | [r; -, z, -], on the sheet (Y, 1) near V_P |
| i even: [INF; -, -, -] and [INF; -, -, 1] | beyond l_i | A1 and A2, on the sheet i + 1 |
| i odd: [INF; y, -, -], y even | E1, beyond b = f_i | [r; y, -, -], on the sheet i + 1 |
| i odd, i > 1: [INF; -, -, p], p even, and [INF; 1, z, -], z even | E3 beyond b_i; E2 beyond -s_i | [r; -, -, p] and [r; 1, z, -], on the sheet i + 1 |
| [j; -, -, 1], j = i + 3, i + 5, ... <= k | the front c_i | A2, on the sheet i + 1 near K_i |
| i = 1: [j; -, 2, 1], j = 4, 6, ..., k | E2 at a = 9.201 | [j; -, -, 1], on the sheet (Z, 2) |

**Sheet i = k**, r = INF: A1; A2; [INF; -, z, 1], z even, on E2 with a > 1, common edge with A2 as above.

*Why the list is complete.* Away from the edge lines y = z = INF and p is 1 or INF (Lemma 4b), and Lemma 6 leaves r = i + 1 and, for even i, r = INF; on the front c_i (P = O) it leaves the layers r = j with j - i odd, and r = i + 1 was counted.
On E1 (P = I) the layers y = W are left for r = i + 1 and, for odd i, for r = INF; i = k has none. On E3 the layers p = W are left for i > 1 with r = i + 1 and for odd i > 1 with r = INF. On E2 with a > 1 (P = O) X is full up to a = 9.201: the layers z = W are left with
r = i + 1, or INF for i = k; at a = 9.201 Z has the zone 1, and i = 1 meets the front c_1. On E2 with 0 < a < 1 and a < 0 (P = I) they are left for r = i + 1 and, for odd i > 1 and a < 0, for r = INF. At the corners one of the three bundles has the zone 0, so nothing new appears.

*Why the common edges are complete.* Next to a layer W of a full bundle are layers O and C, and INF next to the last one. These are not on the boundary except as listed: O next to p = 2, INF next to the last layer; and in the zone w - 1 the layer w is the last one before INF.
On E2 with a < 0 the layer INF of Z is not on the boundary, because Y = O. The layers j of the front are separated by the layers j + 1, which are not on the boundary.

Every new polygon meets the union of the earlier ones in one arc: one edge, or two edges with a common end. (Two polygons of one face that meet in a point only are joined around it by a polygon that has an edge with both, by Lemma 9; in the list
this third polygon is always an earlier one or the point is an end of the arc.) So the union is a closed disc, and by Lemma 9 its boundary is one simple polygon. **Every plane carries exactly one face.**

## 6. Every two faces share an edge

*Same bundle, i < j.* For i <= k - 2 take the line of the sheets i, j near an inner point of the front c_i with b > 0. For i = k - 1, j = k take it near a point of l_i with b > 0 and c < 0 to the left
of K_(i-1). There Y = Z = I, P = O, so solid means X = W. The values are A, A, B, D with the states i, i, j and j + 1 (I for j = k). B and D differ,
so this is an edge.

*Two bundles.* The four cells at a line of (X, i) and (U, j) have the states {s(i), s'(i)} times {s(j), s'(j)}; the line is an edge if one or three of them are solid. In a full zone one state of every sheet is W and the other one is O or C (I for the last sheet).
In the zone i - 1 the sheet i separates s(i) from I.

| Pair | Place | Solid cells |
|---|---|---|
| X, Y: i < k, j < kY | E1, b = 1/2, both full | 1 |
| X, Y: i = k, j = kY | the same | 3 |
| X, Y: i < k, j = kY | E1, X in the zone i - 1, Y full | 3 for i even, 1 for i odd |
| X, Z: i < k, j < kZ; i = k, j = kZ | E2, a = 1/2, both full | 1; 3 |
| X, Z: i = k, j < kZ | E2, 1 < a < 1.41, both full | 1 |
| X, P: both sheets first or last; both neither | E3, b = 1/2, both full | 3; 1 |
| X, P: 1 < i < k, j first or last | E3, X in the zone i - 1, P full | 3 for i even, 1 for i odd |

The remaining pairs follow by exchanging the two bundles: E1, E2 and E3 play the same role for both (Lemma 3), and E2 with a > 1 for X is E2 with a < 0 for Z.

## 7. S is bounded and its boundary is connected

Suppose Q in S is infinite, and let d be the direction of Q, d0 + d1 + d2 + d3 = 0 for the leading parts of the coordinates. A bundle with dX < 0 is O, with dX > 0 it is I. If dX = 0 and the leading part -dY/10 - dZ of v_1 is negative, the sheet 1 is the last one to become positive, and
X is O or I. Some dX is negative. Its partner must be W, so dP = 0 and -d(P^1)/10 - d(P^2) >= 0, where P^1 = Z and P^2 = Y. So dZ and dY are both 0, or one of them is negative. In the first case the sum is dX < 0. In the second case the partner of the negative one is W, so
it has d = 0, and again the sum is negative. Contradiction.

So S is compact, and its boundary is a closed surface (Lemma 9) that consists of n discs, one in each plane. Every two of them share an edge, so it is connected.

## 8. The numbers

By Lemma 8, for every X with k = kX: C(k - 1, 2) vertices at the points K_i; k/2 + (k/2 - 1) kY on E1; k + (k/2 - 1) kP on E3; (k/2 - 1) kZ + (k - 1) on E2. The corners give n vertices in total. As kY + kZ + kP = n - k,

    V = sum over X of [ (k - 1)(k - 2)/2 + 5k/2 - 1 + (k/2 - 1)(n - k) ] + n = sum over X of [ 2k - n + kn/2 ] + n = n(n - 2)/2.

Every vertex has three edges, so E = 3V/2, and 2 - 2g = V - E + n = n - n(n - 2)/4 gives g = (n - 2)(n - 4)/8. QED

## Checks

* `proof_check.py 24`: for all 81 sizes from 2, 4, 6 (8 to 24 faces, eps = delta = 1/100) the polygons of section 5, their common edges and the vertices of Lemma 8 agree exactly with the arrangement; also for (8, 8, 8, 8), (12, 2, 2, 2) and
  (2, 10, 4, 8) with delta = 1/1000.
* `rule.py battery 24`: for the same 81 sizes `witnesses/verify_s1_cells.py` accepts the solid with the V and the genus of the theorem.
* `local_check.py`: Lemma 7 for all states, and the numbers of edges in Lemma 8 for all states that occur.

## Why the rule needs even sizes

If k is odd, the states of a full zone end with C and I, and the sheet k separates two states that are both empty in the middle of the face. Its polygons are then only the separate layers of Y, Z and P on the edge lines, so the plane carries several faces. No solid with an odd number of
faces is known from this rule.
