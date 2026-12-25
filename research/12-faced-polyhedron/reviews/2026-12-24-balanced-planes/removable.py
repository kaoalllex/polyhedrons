"""Exact: planes of a solid that can be taken away so that the others are balanced (balance.py), and the type of the rest.

    python3 removable.py ../../witnesses/s1_11_genus8.json ...

Balanced for an even number m of planes: at every point of three planes (m - 4)/2 or (m - 2)/2 of the other planes have it on the inner side.
"Type" here is the neighbourly complex: which five planes have inner normals with a positive relation (the facets of the neighbourly polytope behind the planes).
It is coarser than the arrangement (corrected on 2026-12-25)."""
import collections, itertools, json, os, sys
from balance import check, point


def inner(planes, cells):
    side, _, _ = check(planes, cells)
    return [p if side[i] else tuple(-x for x in p) for i, p in enumerate(planes)]


def levels(planes):
    n, C = len(planes), collections.Counter()
    for t in itertools.combinations(range(n), 3):
        y = point(*(planes[i] for i in t)); m = sum(1 for q in range(n) if q not in t and sum(a * b for a, b in zip(planes[q], y)) > 0)
        C[m] += 1; C[n - 3 - m] += 1
    return dict(sorted(C.items()))


def simplices(planes):
    """the five-sets of planes whose inner normals have a positive dependency: the complex, not the whole arrangement"""
    det = {t: sum(a * b for a, b in zip(point(*(planes[i] for i in t[:3])), planes[t[3]])) for t in itertools.combinations(range(len(planes)), 4)}
    out = set()
    for z in itertools.combinations(range(len(planes)), 5):
        s = {(det[z[:i] + z[i + 1:]] > 0) != (i % 2 == 1) for i in range(5)}
        if len(s) == 1: out.add(frozenset(z))
    return out


def same_type(n, F, G):
    if len(F) != len(G): return False
    deg = lambda F: {s: sum(1 for z in F if set(s) <= z) for k in (1, 2, 3) for s in itertools.combinations(range(n), k)}
    f, g = deg(F), deg(G); at = lambda d, *s: d[tuple(sorted(s))]

    def go(m):
        k = len(m)
        if k == n: return all(frozenset(m[v] for v in z) in G for z in F)
        return any(w not in m and at(f, k) == at(g, w) and all(at(f, k, i) == at(g, w, m[i]) for i in range(k)) and all(at(f, k, i, j) == at(g, w, m[i], m[j]) for i in range(k) for j in range(i)) and go(m + [w]) for w in range(n))
    return go([])


if __name__ == '__main__':
    types = []
    for f in sys.argv[1:]:
        d = json.load(open(f)); Q = inner([tuple(map(int, p)) for p in d['planes']], d['cells']); n = len(Q); out = []
        for i in range(n):
            R = Q[:i] + Q[i + 1:]
            if n % 2 and set(levels(R)) <= {(n - 5) // 2, (n - 3) // 2}:
                F = simplices(R); t = next((k for k, G in enumerate(types) if same_type(n - 1, F, G)), None)
                if t is None: types.append(F); t = len(types) - 1
                out.append('%d (rest: type %d)' % (i, t))
        print('%-28s n = %2d  inner planes at the triple points: %s  removable: %s' % (os.path.basename(f), n, levels(Q), ', '.join(out) or 'none'), flush=True)
