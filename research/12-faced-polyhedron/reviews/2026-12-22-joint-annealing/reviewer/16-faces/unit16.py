#!/usr/bin/env python3
"""Unit tests of the exact primitives of check16.py (touching, crossing, collinear cases)."""
import math
import random
import sys
from fractions import Fraction as Fr

sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import check16 as C   # noqa: E402

fails = 0


def expect(name, got, want):
    global fails
    ok = got == want
    fails += not ok
    if not ok:
        print(f'FAIL {name}: got {got} want {want}')


def F3(*a):
    return tuple(Fr(x) for x in a)


# plane z = 0 polygons, lines y = c (P0 = (0, c, 0), D = (1, 0, 0)); side value = y - c
def pl(poly, c, D=(1, 0, 0)):
    poly3 = [F3(x, y, 0) for x, y in poly]
    P0, Dv = F3(0, c, 0), F3(*D)
    side = [p[1] - Fr(c) for p in poly3]
    A, _ = C.poly_line(poly3, 2, P0, Dv, side)
    tris = C.ear_clip([C.proj(2, p) for p in poly3])
    A2 = C.normalize([iv for iv in (C.tri_line([C.proj(2, poly3[i]) for i in t], 2, P0, Dv) for t in tris)
                      if iv is not None])
    expect(f'poly_line vs tri_line {poly} y={c}', A2, A)
    return A


sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
expect('square mid', pl(sq, Fr(1, 2)), [(0, 1)])
expect('square bottom edge', pl(sq, 0), [(0, 1)])
expect('square miss', pl(sq, 2), [])
tri = [(0, 0), (2, 0), (1, 1)]
expect('triangle apex touch', pl(tri, 1), [(1, 1)])
U = [(0, 0), (3, 0), (3, 3), (2, 3), (2, 1), (1, 1), (1, 3), (0, 3)]
expect('U two arms', pl(U, 2), [(0, 1), (2, 3)])
expect('U through reflex corners', pl(U, 1), [(0, 3)])
expect('U top edges', pl(U, 3), [(0, 1), (2, 3)])
# reflex vertex touching the line from inside: arrow shape
arrow = [(0, 0), (2, 1), (4, 0), (2, 3)]
expect('arrow through reflex vertex', pl(arrow, 1), [(Fr(2, 3), Fr(10, 3))])
expect('arrow through two convex vertices', pl(arrow, 0), [(0, 0), (4, 4)])

# segment predicates
P = lambda x, y: (Fr(x), Fr(y))   # noqa: E731
expect('cross', C.seg_meet2(P(0, 0), P(2, 2), P(0, 2), P(2, 0)), True)
expect('T junction', C.seg_meet2(P(0, 0), P(2, 0), P(1, 0), P(1, 5)), True)
expect('endpoint touch', C.seg_meet2(P(0, 0), P(2, 0), P(2, 0), P(3, 5)), True)
expect('collinear overlap', C.seg_meet2(P(0, 0), P(2, 0), P(1, 0), P(3, 0)), True)
expect('collinear apart', C.seg_meet2(P(0, 0), P(1, 0), P(2, 0), P(3, 0)), False)
expect('near miss', C.seg_meet2(P(0, 0), P(2, 0), P(1, Fr(1, 10 ** 30)), P(1, 5)), False)
expect('pip boundary vertex', C.pip2(P(1, 1), [P(*q) for q in sq]), 'boundary')
expect('pip boundary edge', C.pip2(P(Fr(1, 2), 0), [P(*q) for q in sq]), 'boundary')
expect('pip in', C.pip2(P(Fr(1, 2), Fr(1, 2)), [P(*q) for q in sq]), 'in')
expect('pip out', C.pip2(P(Fr(3, 2), Fr(1, 2)), [P(*q) for q in sq]), 'out')
expect('pip U notch out', C.pip2(P(Fr(3, 2), 2), [P(*q) for q in U]), 'out')

# two faces in planes z=0 and x=1/2: crossing, touching at a point, touching an edge, disjoint
X3 = [F3(0, 0, 0), F3(2, 0, 0), F3(0, 2, 0)]
PX, PY = F3(0, 0, 1, 0), F3(1, 0, 0, Fr(-1, 2))
P0, D = C.line_of(PX, PY)


def meet(Y3):
    A, _ = C.poly_line(X3, 2, P0, D, [C.pval(PY, p) for p in X3])
    B, _ = C.poly_line(Y3, 0, P0, D, [C.pval(PX, p) for p in Y3])
    return C.intersect_iv(A, B)


Ycross = [F3(Fr(1, 2), -1, -1), F3(Fr(1, 2), 3, -1), F3(Fr(1, 2), 1, 1)]
Ytouch = [F3(Fr(1, 2), Fr(1, 2), 0), F3(Fr(1, 2), 0, 1), F3(Fr(1, 2), 1, 1)]
Yedge = [F3(Fr(1, 2), Fr(3, 2), 0), F3(Fr(1, 2), 1, 1), F3(Fr(1, 2), 2, 1)]
Yoff = [F3(Fr(1, 2), Fr(1, 2), Fr(1, 10 ** 20)), F3(Fr(1, 2), 0, 1), F3(Fr(1, 2), 1, 1)]
expect('faces cross -> segment', len(meet(Ycross)) == 1 and meet(Ycross)[0][0] < meet(Ycross)[0][1], True)
expect('apex touches interior -> one point', [a == b for a, b in meet(Ytouch)], [True])
expect('apex touches boundary edge -> one point', [a == b for a, b in meet(Yedge)], [True])
expect('apex 1e-20 above -> empty', meet(Yoff), [])

# randomized agreement of poly_line and tri_line on star polygons, lines through vertices included
rng = random.Random(3)
for trial in range(300):
    k = rng.randint(3, 14)
    angs = sorted(rng.random() * 2 * math.pi for _ in range(k))
    poly = [(Fr(int(rng.uniform(1, 10) * math.cos(a) * 50)), Fr(int(rng.uniform(1, 10) * math.sin(a) * 50)))
            for a in angs]
    poly2 = [C.proj(2, F3(x, y, 0)) for x, y in poly]
    simple = all(not C.seg_meet2(poly2[i - 1], poly2[i], poly2[j - 1], poly2[j])
                 for i in range(k) for j in range(i + 1, k) if not (j == i + 1 or (i == 0 and j == k - 1)))
    if not simple or any(C.orient2(poly2[i - 1], poly2[i], poly2[(i + 1) % k]) == 0 for i in range(k)):
        continue
    for c in [poly[rng.randrange(k)][1] for _ in range(3)] + [Fr(rng.randint(-500, 500), 7)]:
        pl(poly, c)
print('unit tests failed:', fails)
sys.exit(1 if fails else 0)
