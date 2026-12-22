"""Compares the lists of PROOF.md with the exact arrangement: the pieces of every face, their common edges, and the vertices of the solid.

usage: proof_check.py MAXN [PART PARTS]     all sizes from 2, 4, 6 with at most MAXN faces
       proof_check.py K0,K1,K2,K3 [1/EPS 1/DELTA]"""
import itertools
import sys

from rule import planes, solid

INF = 99


def points(H):
    """every triple of planes with the signs of the other planes at the common point"""
    for i, j in itertools.combinations(range(len(H)), 2):
        a, b = H[i], H[j]
        u = (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
        w = [a[z] * b[3] - b[z] * a[3] for z in range(3)]
        for k in range(j + 1, len(H)):
            c = H[k]
            D = u[0] * c[0] + u[1] * c[1] + u[2] * c[2]
            p = (c[2] * w[1] - c[1] * w[2] - c[3] * u[0], c[0] * w[2] - c[2] * w[0] - c[3] * u[1], c[1] * w[0] - c[0] * w[1] - c[3] * u[2])
            m = 0
            for q, h in enumerate(H):
                v = h[0] * p[0] + h[1] * p[1] + h[2] * p[2] + h[3] * D
                assert D and (v == 0) == (q in (i, j, k))
                m |= (v * D > 0) << q
            yield (i, j, k), m


def even(k):
    return range(2, k + 1, 2)


def pieces(K, X, i):
    """section 6: the polygons (r; y, z, p) of the face of sheet i and their common edges"""
    k, kY, kZ, kP = K[X], K[X ^ 1], K[X ^ 2], K[X ^ 3]
    A1, A2 = (INF, INF, INF), (INF, INF, 1)
    r = INF if i == k else i + 1
    P, J = [(r,) + A1, (r,) + A2], [((r,) + A1, (r,) + A2)]

    def add(new, *old):
        P.append(new)
        J.extend((new, o) for o in old)
    if i < k:
        if i > 1:
            for p in even(kP):
                add((r, INF, INF, p), *([(r,) + A1, (r,) + A2] if p == 2 else [(r,) + A1]))
        for y in even(kY):
            add((r, y, INF, INF), (r,) + A1)
    for z in even(kZ):
        add((r, INF, z, 1), (r,) + A2)
        if i < k:
            add((r, INF, z, INF), (r, INF, z, 1), *([(r,) + A1] if z == kZ else []))
            add((r, 1, z, INF), (r, INF, z, INF))
    if i < k:
        if i % 2 == 0:
            add((INF,) + A1, (r,) + A1)
            add((INF,) + A2, (r,) + A2)
        else:
            for y in even(kY):
                add((INF, y, INF, INF), (r, y, INF, INF))
            if i > 1:
                for p in even(kP):
                    add((INF, INF, INF, p), (r, INF, INF, p))
                for z in even(kZ):
                    add((INF, 1, z, INF), (r, 1, z, INF))
        for j in range(i + 3, k + 1, 2):
            add((j,) + A2, (r,) + A2)
            if i == 1:
                add((j, INF, 2, 1), (j,) + A2)
    return set(P), {frozenset(e) for e in J}


def vertices(K, B):
    """section 5: the vertices of the solid, as triples of planes"""
    V = []
    for X in range(4):
        k, b = K[X], B[X]
        Y, Z, P = B[X ^ 1], B[X ^ 2], B[X ^ 3]
        V += [(b[i - 1], b[i], b[j - 1]) for i in range(1, k) for j in range(i + 2, k + 1)]
        for i in range(1, k):
            V += [(b[i - 1], b[i], q) for q in (Y[-1:] if i % 2 else Y)]
            V += [(b[i - 1], b[i], q) for q in ({P[0], P[-1]} if i % 2 else P)]
            V += [(b[i - 1], b[i], q) for q in ([] if i % 2 else Z)]
        V += [(b[0], b[j - 1], Z[0]) for j in range(2, k + 1)]
        V += [(Y[-1], Z[0], q) for q in P]                                # the corner opposite to F_X's own bundle: U = X
    return V


def check(K, *scale):
    H, B = planes(K, *scale)
    n = len(H)
    where = {q: (X, i) for X in range(4) for i, q in enumerate(B[X], 1)}
    val = {}

    def on(m):
        if m not in val:
            val[m] = solid(m, B)
        return val[m]

    def first(m, X, skip=None):
        return next((i for i, q in enumerate(B[X], 1) if q != skip and not m >> q & 1), INF)
    flat, V = [set() for _ in H], set()
    for t, m in points(H):
        e = 0
        for a in t:
            o = [q for q in t if q != a]
            for s in (0, 1 << a):
                c = sum(on(m | s | x << o[0] | y << o[1]) for x in (0, 1) for y in (0, 1))
                e += c % 2
            for x, y in itertools.product((0, 1), repeat=2):
                flat[a].add(m | x << o[0] | y << o[1])
        assert e in (0, 2, 3), (K, t, e)
        if e == 3:
            V.add(t)
    want = [tuple(sorted(t)) for t in vertices(K, B)]
    assert len(want) == len(set(want)) == n * (n - 2) // 2 and set(want) == V, (K, 'vertices', len(want), len(V))
    for q in range(n):
        X, i = where[q]
        face = {m for m in flat[q] if on(m) != on(m | 1 << q)}
        name = {m: (first(m, X, q), first(m, X ^ 1), first(m, X ^ 2), first(m, X ^ 3)) for m in face}
        J = {frozenset((name[m], name[m ^ 1 << o])) for m in face for o in range(n) if m ^ 1 << o in face and name[m] != name[m ^ 1 << o]}
        P, want = pieces(K, X, i)
        assert set(name.values()) == P, (K, X, i, 'pieces', set(name.values()) ^ P)
        assert J == want, (K, X, i, 'common edges', J ^ want)
    return len(V)


if __name__ == '__main__':
    if ',' in sys.argv[1]:
        print(sys.argv[1:], 'vertices', check([int(x) for x in sys.argv[1].split(',')], *map(int, sys.argv[2:4])), 'all lists agree')
    else:
        top, part, parts = (list(map(int, sys.argv[1:])) + [0, 1])[:3]
        todo = sorted((sum(K), K) for K in itertools.product((2, 4, 6), repeat=4) if sum(K) <= top)[part::parts]
        for n, K in todo:
            check(K)
        print('sizes', len(todo), 'faces', todo[0][0], 'to', todo[-1][0], 'all lists agree')
