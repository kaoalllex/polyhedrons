"""Exact look at the arrangement of a solid (json with planes and cells):  python3 structure.py ../../witnesses/s1_12_genus10.json ...

kinds       for every cell of the arrangement: level (number of planes with the cell on the inner side), facets towards higher and lower levels, weight in the Euler characteristic;
            then how many cells of this kind are solid / empty.  Only kinds with a solid cell and the two highest levels are shown.
neighbours  planes p, q without a point of three other planes between them: p can be turned into q (+: inner sides equal, -: opposite) and passes no such point."""
import collections, itertools, json, os, sys
from balance import point


def arrangement(planes):
    n, full, cells, pts = len(planes), (1 << len(planes)) - 1, set(), {}
    for t in itertools.combinations(range(n), 3):
        y = point(*(planes[i] for i in t)); base = sum(1 << i for i in t)
        m = sum(1 << q for q in range(n) if q not in t and sum(a * b for a, b in zip(planes[q], y)) > 0)
        pts[t] = m
        for mm in (m, full ^ m ^ base): cells |= {mm | sum((o >> k & 1) << t[k] for k in range(3)) for o in range(8)}
    return cells, pts


def kinds(planes, solid):
    n, full = len(planes), (1 << len(planes)) - 1
    cells, pts = arrangement(planes)
    outside = 0
    for p in range(n):
        side = {c >> p & 1 for c in solid if c ^ 1 << p in cells and c ^ 1 << p not in solid}
        assert len(side) == 1, 'plane %d has no face or two sides' % p
        outside |= (1 - side.pop()) << p
    corners = collections.defaultdict(list)
    for t, m in pts.items():
        for mm in (m, full ^ m ^ sum(1 << i for i in t)):
            for o in range(8): corners[mm | sum((o >> k & 1) << t[k] for k in range(3))].append(t)
    R = collections.defaultdict(lambda: [0, 0])
    for c in cells:
        near = [p for p in range(n) if c ^ 1 << p in cells]; q = c ^ outside
        up = {p for p in near if not q >> p & 1}
        edges = {e for t in corners[c] for e in itertools.combinations(t, 2) if set(e) <= up}
        w = 1 - len(up) + len(edges) - sum(set(t) <= up for t in corners[c])
        R[bin(q).count('1'), len(up), len(near) - len(up), w][c not in solid] += 1
    top = max(k[0] for k in R)
    for k in sorted(R, reverse=True):
        if R[k][0] or k[0] >= top - 1: print('   level %2d, facets %d up %d down, weight %2d: %d / %d' % (*k, *R[k]))
    neigh = []
    for p, q in itertools.combinations(range(n), 2):
        s = {(m >> p & 1) == (m >> q & 1) for t, m in pts.items() if p not in t and q not in t}
        if len(s) == 1: neigh.append('%d%s%d' % (p, '+' if s.pop() != bool((outside >> p ^ outside >> q) & 1) else '-', q))
    print('   neighbours:', ' '.join(neigh) or 'none')


for f in sys.argv[1:]:
    d = json.load(open(f)); print(os.path.basename(f)); kinds([tuple(map(int, p)) for p in d['planes']], set(d['cells']))
