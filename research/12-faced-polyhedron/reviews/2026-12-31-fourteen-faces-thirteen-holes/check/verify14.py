#!/usr/bin/env python3
"""Independent exact check of an S1 candidate given as planes + links + cells.

Written from scratch for the 2026-12-31 review. Imports nothing from the project; only the
JSON data files are read. All decisions are exact (fractions.Fraction); only the step-6
report numbers are exact squared distances converted to float at the very end.

Conventions (from the task statement):
  plane m: a x + b y + c z + d = 0, value val_m(X) = a x + b y + c z + d;
  links[f] = cyclic list n_0 .. n_{k-1}; corner i of face f = f & n_i & n_{i+1};
  edge i of face f lies on f & n_i, from corner i-1 to corner i;
  cells: bit m set  <=>  val_m > 0 on the cell.
"""
import json
import math
import sys
import time
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations

HALF = Q(1, 2)


# ---------------------------------------------------------------- exact vector helpers
def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def sub(u, v):
    return (u[0] - v[0], u[1] - v[1], u[2] - v[2])


def add(u, v):
    return (u[0] + v[0], u[1] + v[1], u[2] + v[2])


def mul(u, s):
    return (u[0] * s, u[1] * s, u[2] * s)


def mid(u, v):
    return ((u[0] + v[0]) * HALF, (u[1] + v[1]) * HALF, (u[2] + v[2]) * HALF)


def nrm(p):
    return (p[0], p[1], p[2])


def val(p, X):
    return p[0] * X[0] + p[1] * X[1] + p[2] * X[2] + p[3]


def solve3(p, q, r):
    """Common point of three planes (exact), None if the normals are dependent."""
    n1, n2, n3 = nrm(p), nrm(q), nrm(r)
    D = det3(n1, n2, n3)
    if D == 0:
        return None
    b = (-p[3], -q[3], -r[3])
    Dx = det3((b[0], n1[1], n1[2]), (b[1], n2[1], n2[2]), (b[2], n3[1], n3[2]))
    Dy = det3((n1[0], b[0], n1[2]), (n2[0], b[1], n2[2]), (n3[0], b[2], n3[2]))
    Dz = det3((n1[0], n1[1], b[0]), (n2[0], n2[1], b[1]), (n3[0], n3[1], b[2]))
    X = (Q(Dx, D), Q(Dy, D), Q(Dz, D))
    assert val(p, X) == 0 and val(q, X) == 0 and val(r, X) == 0
    return X


# ---------------------------------------------------------------- exact 2D helpers
def orient2(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def in_box2(p, a, b):
    return (min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


def seg_meet2(a, b, c, d):
    """Do the closed segments ab and cd have a common point?"""
    o1, o2 = orient2(a, b, c), orient2(a, b, d)
    o3, o4 = orient2(c, d, a), orient2(c, d, b)
    if o1 * o2 < 0 and o3 * o4 < 0:
        return True
    if o1 == 0 and in_box2(c, a, b):
        return True
    if o2 == 0 and in_box2(d, a, b):
        return True
    if o3 == 0 and in_box2(a, c, d):
        return True
    if o4 == 0 and in_box2(b, c, d):
        return True
    return False


def where2(p, poly):
    """'B' on the boundary, 'I' inside, 'O' outside of a simple polygon (exact)."""
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        if orient2(a, b, p) == 0 and in_box2(p, a, b):
            return 'B'
    inside = False
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        if (a[1] > p[1]) != (b[1] > p[1]):
            # crossing of the horizontal ray to +x: sign of x_cross - p_x
            num = (p[1] - a[1]) * (b[0] - a[0]) - (p[0] - a[0]) * (b[1] - a[1])
            den = b[1] - a[1]
            if (num > 0) == (den > 0) and num != 0:
                inside = not inside
    return 'I' if inside else 'O'


# ---------------------------------------------------------------- exact squared distances
def d2_point_seg(P, A, B):
    u = sub(B, A)
    w = sub(P, A)
    uu = dot(u, u)
    t = dot(w, u) / uu
    if t < 0:
        t = Q(0)
    elif t > 1:
        t = Q(1)
    r = sub(w, mul(u, t))
    return dot(r, r)


def d2_seg_seg(A, B, C, D):
    u, v, w0 = sub(B, A), sub(D, C), sub(A, C)
    a, b, c = dot(u, u), dot(u, v), dot(v, v)
    d, e = dot(u, w0), dot(v, w0)
    best = min(d2_point_seg(A, C, D), d2_point_seg(B, C, D),
               d2_point_seg(C, A, B), d2_point_seg(D, A, B))
    den = a * c - b * b
    if den != 0:
        s = (b * e - c * d) / den
        t = (a * e - b * d) / den
        if 0 <= s <= 1 and 0 <= t <= 1:
            r = add(w0, sub(mul(u, s), mul(v, t)))
            best = min(best, dot(r, r))
    return best


# ---------------------------------------------------------------- the checks
class Report:
    def __init__(self, name):
        self.name = name
        self.fails = {}
        self.info = []

    def fail(self, step, msg):
        self.fails.setdefault(step, []).append(msg)

    def ok(self, step):
        return step not in self.fails


def load(fn):
    with open(fn) as fh:
        d = json.load(fh)
    for p in d['planes']:
        assert len(p) == 4 and all(type(x) is int for x in p), 'plane entries must be JSON integers'
    for v in d['links'].values():
        assert all(type(x) is int for x in v)
    assert all(type(x) is int for x in d['cells'])
    planes = [tuple(int(x) for x in p) for p in d['planes']]
    links = {int(k): [int(x) for x in v] for k, v in d['links'].items()}
    cells = [int(c) for c in d['cells']]
    return planes, links, cells


def check(name, planes, links, cells, want_genus=None, want_all_pairs=True, quiet=False,
          want_F=None, want_V=None, want_E=None, step6=True, force=False):
    R = Report(name)
    t0 = time.time()
    F = len(planes)
    if want_F is not None and F != want_F:
        R.fail(1, f'F = {F}, expected {want_F}')
    if sorted(links) != list(range(F)):
        R.fail(1, f'links keys {sorted(links)} are not 0..{F - 1}')
        return R
    # ---- step 1: combinatorics and corners
    for f in range(F):
        L = links[f]
        if len(L) < 3:
            R.fail(1, f'face {f}: fewer than 3 neighbours')
        for i, n in enumerate(L):
            if not (0 <= n < F) or n == f:
                R.fail(1, f'face {f}: bad neighbour {n} at {i}')
            if L[(i + 1) % len(L)] == n:
                R.fail(1, f'face {f}: neighbour {n} twice in a row at {i} (merged edges)')
    if not R.ok(1):
        return R
    ckeys = {}
    occ = {}
    for f in range(F):
        L = links[f]
        k = len(L)
        ckeys[f] = [frozenset((f, L[i], L[(i + 1) % k])) for i in range(k)]
        for i, key in enumerate(ckeys[f]):
            occ.setdefault(key, []).append((f, i))
    for key, o in occ.items():
        fs = sorted(f for f, _ in o)
        if len(key) != 3 or fs != sorted(key):
            R.fail(1, f'vertex {sorted(key)} occurs as corner of faces {fs} '
                      f'(need exactly once in each of its three faces)')
    if not R.ok(1):
        return R
    pts = {}
    for key in occ:
        a, b, c = sorted(key)
        P = solve3(planes[a], planes[b], planes[c])
        if P is None:
            R.fail(1, f'vertex {sorted(key)}: planes dependent (corner at infinity or undefined)')
        pts[key] = P
    if not R.ok(1):
        return R
    seen = {}
    for key, P in pts.items():
        if P in seen:
            R.fail(1, f'vertices {sorted(key)} and {sorted(seen[P])} coincide')
        seen[P] = key
    four = 0
    for key, P in pts.items():
        for m in range(F):
            if m not in key and val(planes[m], P) == 0:
                four += 1
                R.fail(1, f'four planes: plane {m} passes through vertex {sorted(key)}')
    edges = {}
    for f in range(F):
        L = links[f]
        k = len(L)
        for i in range(k):
            v1, v2 = ckeys[f][i - 1], ckeys[f][i]
            n = L[i]
            assert {f, n} <= v1 and {f, n} <= v2
            if v1 == v2:
                R.fail(1, f'face {f} edge {i}: both ends are the same vertex')
                continue
            eid = (frozenset((f, n)), frozenset((v1, v2)))
            edges.setdefault(eid, []).append((f, i, v1, v2))
    for eid, o in edges.items():
        fs = sorted(x[0] for x in o)
        if fs != sorted(eid[0]):
            R.fail(1, f'edge on faces {sorted(eid[0])} with ends '
                      f'{[sorted(v) for v in eid[1]]} is used by faces {fs}')
        v1, v2 = tuple(eid[1])
        if pts[v1] == pts[v2]:
            R.fail(1, f'edge {sorted(eid[0])} has length 0')
    if not R.ok(1) and not force:
        return R
    # vertex links: nodes = edges at v, arcs = corners at v; must be one cycle; cubic
    for key, o in occ.items():
        if len(o) != 3:
            R.fail(1, f'vertex {sorted(key)}: {len(o)} faces, not 3')
        deg = Counter()
        adj = {}
        for f, i in o:
            L = links[f]
            k = len(L)
            e1 = (frozenset((f, L[i])), frozenset((ckeys[f][i - 1], ckeys[f][i])))
            e2 = (frozenset((f, L[(i + 1) % k])), frozenset((ckeys[f][i], ckeys[f][(i + 1) % k])))
            deg[e1] += 1
            deg[e2] += 1
            adj.setdefault(e1, []).append(e2)
            adj.setdefault(e2, []).append(e1)
        if any(c != 2 for c in deg.values()):
            R.fail(1, f'vertex {sorted(key)}: link not a cycle (degrees {sorted(deg.values())})')
            continue
        start = next(iter(adj))
        seenl, stack = {start}, [start]
        while stack:
            x = stack.pop()
            for y in adj[x]:
                if y not in seenl:
                    seenl.add(y)
                    stack.append(y)
        if len(seenl) != len(adj):
            R.fail(1, f'vertex {sorted(key)}: link has more than one cycle')
    # orientability: o[f] * dir_f(e) == - o[g] * dir_g(e)
    canon = {}
    for eid in edges:
        v1, v2 = sorted(eid[1], key=lambda s: tuple(sorted(s)))
        canon[eid] = v1
    inc = {f: [] for f in range(F)}
    for eid, o in edges.items():
        (f, _, a1, _), (g, _, a2, _) = o
        d1 = 1 if a1 == canon[eid] else -1
        d2 = 1 if a2 == canon[eid] else -1
        inc[f].append((g, d1 * d2))
        inc[g].append((f, d1 * d2))
    ori = {0: 1}
    stack = [0]
    orientable = True
    while stack:
        f = stack.pop()
        for g, prod in inc[f]:
            want = -ori[f] * prod
            if g not in ori:
                ori[g] = want
                stack.append(g)
            elif ori[g] != want:
                orientable = False
    connected = len(ori) == F
    if not connected:
        R.fail(1, f'surface not connected ({len(ori)} of {F} faces reached)')
    if not orientable:
        R.fail(1, 'not orientable')
    V, E = len(occ), len(edges)
    chi = V - E + F
    genus = (2 - chi) // 2 if (2 - chi) % 2 == 0 else None
    R.info.append(f'V={V} E={E} F={F} chi={chi} genus={genus} orientable={orientable} '
                  f'connected={connected} four-plane corners={four}')
    if want_V is not None and V != want_V:
        R.fail(1, f'V = {V}, expected {want_V}')
    if want_E is not None and E != want_E:
        R.fail(1, f'E = {E}, expected {want_E}')
    if want_genus is not None and genus != want_genus:
        R.fail(1, f'genus {genus}, expected {want_genus}')
    t1 = time.time()
    # ---- step 2: simple faces
    axes, poly3, poly2 = {}, {}, {}
    for f in range(F):
        n = nrm(planes[f])
        kk = max(range(3), key=lambda i: abs(n[i]))
        ax = [i for i in range(3) if i != kk]
        axes[f] = ax
        poly3[f] = [pts[key] for key in ckeys[f]]
        for P in poly3[f]:
            assert val(planes[f], P) == 0
        poly2[f] = [(P[ax[0]], P[ax[1]]) for P in poly3[f]]
    nonsimple = []
    for f in range(F):
        P2 = poly2[f]
        k = len(P2)
        segs = [(P2[j], P2[(j + 1) % k]) for j in range(k)]
        bad = []
        for j in range(k):
            if orient2(P2[j], P2[(j + 1) % k], P2[(j + 2) % k]) == 0:
                bad.append(f'corners {j},{(j + 1) % k},{(j + 2) % k} collinear')
        for i, j in combinations(range(k), 2):
            if j == i + 1 or (i == 0 and j == k - 1):
                continue
            if seg_meet2(*segs[i], *segs[j]):
                bad.append(f'segments {i} and {j} meet')
        area2 = sum(P2[j][0] * P2[(j + 1) % k][1] - P2[(j + 1) % k][0] * P2[j][1] for j in range(k))
        if area2 == 0:
            bad.append('zero area')
        if bad:
            nonsimple.append(f)
            R.fail(2, f'face {f} not simple: {bad[:4]}')
    R.info.append(f'step 2: {F - len(nonsimple)} of {F} faces simple')
    t2 = time.time()

    def memb(P, f):
        return where2((P[axes[f][0]], P[axes[f][1]]), poly2[f])

    # ---- step 3: pairwise intersections along the common line
    commons = {}
    for eid, o in edges.items():
        commons.setdefault(eid[0], []).append(tuple(eid[1]))
    badpairs = []
    npairs = 0
    for f, g in combinations(range(F), 2):
        npairs += 1
        nf, ng = nrm(planes[f]), nrm(planes[g])
        d = cross(nf, ng)
        if d == (0, 0, 0):
            pf, pg = planes[f], planes[g]
            same = all(pf[i] * pg[j] == pf[j] * pg[i] for i in range(4) for j in range(4))
            if same:
                badpairs.append((f, g))
                R.fail(3, f'faces {f},{g}: same plane')
            continue
        bp = {}

        def addbp(X):
            assert val(planes[f], X) == 0 and val(planes[g], X) == 0
            t = dot(d, X)
            if t in bp:
                assert bp[t] == X
            else:
                bp[t] = X

        for poly, other in ((poly3[f], planes[g]), (poly3[g], planes[f])):
            k = len(poly)
            s = [val(other, P) for P in poly]
            for i in range(k):
                j = (i + 1) % k
                if s[i] == 0:
                    addbp(poly[i])
                if s[i] * s[j] < 0:
                    lam = s[i] / (s[i] - s[j])
                    addbp(add(poly[i], mul(sub(poly[j], poly[i]), lam)))
        segs = []
        for v1, v2 in commons.get(frozenset((f, g)), []):
            ta, tb = sorted((dot(d, pts[v1]), dot(d, pts[v2])))
            assert ta in bp and tb in bp
            segs.append((ta, tb))
        ts = sorted(bp)
        bad = []
        for t in ts:
            X = bp[t]
            act = memb(X, f) != 'O' and memb(X, g) != 'O'
            exp = any(a <= t <= b for a, b in segs)
            if act != exp:
                bad.append(('point', float(t), act, exp))
        for ua, ub in zip(ts, ts[1:]):
            M = mid(bp[ua], bp[ub])
            act = memb(M, f) != 'O' and memb(M, g) != 'O'
            exp = any(a <= ua and ub <= b for a, b in segs)
            if act != exp:
                bad.append(('gap', act, exp))
        if bad:
            badpairs.append((f, g))
            R.fail(3, f'faces {f},{g}: intersection differs from their {len(segs)} common edges: '
                      f'{bad[:3]}')
    R.info.append(f'step 3: {npairs} face pairs tested on their common line, bad pairs {badpairs}')
    t3 = time.time()
    # ---- step 4: every pair shares an edge
    mult = Counter(eid[0] for eid in edges)
    missing = [p for p in combinations(range(F), 2) if frozenset(p) not in mult]
    hist = Counter(mult.values())
    R.info.append(f'step 4: adjacent pairs {len(mult)} of {F * (F - 1) // 2}, missing {missing}, '
                  f'edges per pair histogram {dict(sorted(hist.items()))}')
    if want_all_pairs and missing:
        R.fail(4, f'pairs without a common edge: {missing}')
    multi = sorted((sorted(p), c) for p, c in mult.items() if c > 1)
    R.info.append(f'step 4: pairs with several edges: {multi}')
    # ---- step 5: boundary of the union of the cells
    cellset = set(cells)
    if len(cellset) != len(cells):
        R.fail(5, 'duplicate cells in the list')
    realized = set()
    side = {f: set() for f in range(F)}
    nsamp = 0
    bad5 = []
    for f in range(F):
        nf = nrm(planes[f])
        others = [m for m in range(F) if m != f]
        for n in others:
            dn = cross(nf, nrm(planes[n]))
            if dn == (0, 0, 0):
                continue
            p0 = solve3(planes[f], planes[n], (dn[0], dn[1], dn[2], 0))
            vtx = {}
            for m in others:
                if m == n:
                    continue
                P = solve3(planes[f], planes[n], planes[m])
                if P is None:
                    if val(planes[m], p0) == 0:
                        R.fail(5, f'planes {f},{n},{m} share a line')
                    continue
                vtx[dot(dn, P)] = P
            ts = sorted(vtx)
            if not ts:
                samples = [p0]
            else:
                samples = [sub(vtx[ts[0]], dn)]
                samples += [mid(vtx[a], vtx[b]) for a, b in zip(ts, ts[1:])]
                samples.append(add(vtx[ts[-1]], dn))
            w = cross(nf, dn)
            rates = {m: dot(nrm(planes[m]), w) for m in others}
            assert rates[n] != 0
            for M in samples:
                vals = {m: val(planes[m], M) for m in others if m != n}
                for sgn in (1, -1):
                    smin = None
                    for m, v in vals.items():
                        assert v != 0
                        r = rates[m] * sgn
                        if r != 0:
                            s = -v / r
                            if s > 0 and (smin is None or s < smin):
                                smin = s
                    s = smin * HALF if smin is not None else Q(1)
                    q = add(M, mul(w, s * sgn))
                    assert val(planes[f], q) == 0
                    bits = 0
                    for m in others:
                        v = val(planes[m], q)
                        assert v != 0
                        if v > 0:
                            bits |= 1 << m
                    plus, minus = bits | (1 << f), bits
                    realized.add(plus)
                    realized.add(minus)
                    xor = (plus in cellset) != (minus in cellset)
                    wq = memb(q, f)
                    assert wq != 'B'
                    nsamp += 1
                    if xor != (wq == 'I'):
                        bad5.append((f, n, wq, xor))
                    if xor:
                        side[f].add(1 if plus in cellset else -1)
    if bad5:
        R.fail(5, f'{len(bad5)} sample points where the cell boundary and the face differ, '
                  f'first (face, line, in-face, cell-boundary): {bad5[:4]}')
    notreal = sorted(cellset - realized)
    if notreal:
        R.fail(5, f'{len(notreal)} listed cells are not cells of the arrangement: {notreal[:5]}')
    two_sided = [f for f in range(F) if len(side[f]) != 1]
    if two_sided:
        R.fail(5, f'faces with the solid on both sides or on none: {two_sided}')
    big = max(abs(c) for P in pts.values() for c in P) * 10 ** 6 + 1
    far_in = []
    for dirn in ((7, 11, -3), (-5, 2, 13), (1, -17, 4), (-9, -8, -7)):
        X = (Q(big * dirn[0]), Q(big * dirn[1]), Q(big * dirn[2]))
        bits = 0
        for m in range(F):
            v = val(planes[m], X)
            assert v != 0
            if v > 0:
                bits |= 1 << m
        if bits in cellset:
            far_in.append(dirn)
    if far_in:
        R.fail(5, f'far points are inside the union of the cells (unbounded): {far_in}')
    # coverage self-check: for an arrangement whose vertices lie on exactly 3 planes and whose
    # lines lie on exactly 2 planes, #cells = 1 + n + #(non-parallel pairs) + #vertices
    npar = sum(1 for a, b in combinations(range(F), 2) if cross(nrm(planes[a]), nrm(planes[b])) == (0, 0, 0))
    allv = {}
    for a, b, c in combinations(range(F), 3):
        X = solve3(planes[a], planes[b], planes[c])
        if X is not None:
            allv.setdefault(X, set()).update((a, b, c))
    simple_arr = all(len(s) == 3 for s in allv.values())
    if simple_arr:
        expect_cells = 1 + F + (F * (F - 1) // 2 - npar) + len(allv)
        R.info.append(f'step 5 coverage: simple arrangement, parallel pairs {npar}, vertices {len(allv)}, '
                      f'cells by formula {expect_cells}, cells met by sampling {len(realized)}')
        if expect_cells != len(realized):
            R.fail(5, f'sampling met {len(realized)} cells, formula gives {expect_cells}')
    else:
        R.info.append(f'step 5 coverage: arrangement not simple ({sum(len(s) > 3 for s in allv.values())} '
                      f'points on 4 or more planes anywhere in space), formula not applied')
    R.info.append(f'step 5: {nsamp} exact samples on 2-cells of all {F} planes, '
                  f'{len(realized)} arrangement cells met, {len(cellset)} listed cells all realized: '
                  f'{not notreal}, mismatches {len(bad5)}, far points outside: {not far_in}')
    t5 = time.time()
    # ---- step 6: degeneracies (exact) and thinness numbers (exact squared, float at the end)
    if step6:
        P = list(pts.values())
        D2 = max(dot(sub(a, b), sub(a, b)) for a, b in combinations(P, 2))
        diam = math.sqrt(float(D2))
        elist = [tuple(eid[1]) for eid in edges]
        emin = min(dot(sub(pts[a], pts[b]), sub(pts[a], pts[b])) for a, b in elist)
        # corner to a face that does not contain it
        cf = None
        for key, X in pts.items():
            for h in range(F):
                if h in key:
                    continue
                pl = planes[h]
                n = nrm(pl)
                v = val(pl, X)
                foot = sub(X, mul(n, v / dot(n, n)))
                if memb(foot, h) != 'O':
                    dd = v * v / dot(n, n)
                else:
                    poly = poly3[h]
                    dd = min(d2_point_seg(X, poly[j], poly[(j + 1) % len(poly)]) for j in range(len(poly)))
                if cf is None or dd < cf[0]:
                    cf = (dd, sorted(key), h)
        # corner to an edge that does not contain it
        ce = None
        for key, X in pts.items():
            for a, b in elist:
                if key in (a, b):
                    continue
                dd = d2_point_seg(X, pts[a], pts[b])
                if ce is None or dd < ce[0]:
                    ce = (dd, sorted(key), sorted(map(sorted, (a, b))))
        # edge to edge without common end
        ee = None
        for (a, b), (c, e) in combinations(elist, 2):
            if len({a, b, c, e}) < 4:
                continue
            dd = d2_seg_seg(pts[a], pts[b], pts[c], pts[e])
            if dd == 0:
                R.fail(6, f'edges {sorted(map(sorted, (a, b)))} and {sorted(map(sorted, (c, e)))} meet')
            if ee is None or dd < ee[0]:
                ee = (dd, sorted(map(sorted, (a, b))), sorted(map(sorted, (c, e))))

        def rel(x):
            return math.sqrt(float(x)) / diam

        R.info.append(f'step 6: diameter {diam:.6g} (absolute units); relative to it: '
                      f'shortest edge {rel(emin):.3e}; corner-face {rel(cf[0]):.3e} '
                      f'(corner {cf[1]} to face {cf[2]}); corner-edge {rel(ce[0]):.3e} '
                      f'(corner {ce[1]}, edge {ce[2]}); edge-edge {rel(ee[0]):.3e} '
                      f'(edges {ee[1]} and {ee[2]})')
    t6 = time.time()
    R.data = dict(pts=pts, ckeys=ckeys, poly3=poly3, side=side, ori=ori, edges=edges, links=links,
                  planes=planes)
    R.info.append(f'time: s1 {t1 - t0:.1f}s s2 {t2 - t1:.1f}s s3 {t3 - t2:.1f}s '
                  f's4-5 {t5 - t3:.1f}s s6 {t6 - t5:.1f}s')
    return R


def show(R, expect=None):
    verdict = 'PASS' if not R.fails else 'FAIL'
    tag = '' if expect is None else ('  [as expected]' if verdict == expect else '  [UNEXPECTED]')
    print(f'== {R.name}: {verdict}{tag}')
    for line in R.info:
        print('   ', line)
    for step in sorted(R.fails):
        msgs = R.fails[step]
        print(f'    step {step} FAIL ({len(msgs)}): ' + ' | '.join(msgs[:3]))
    sys.stdout.flush()
    return verdict


def tetra():
    planes = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (-1, -1, -1, 1)]
    links = {0: [1, 2, 3], 1: [0, 2, 3], 2: [0, 1, 3], 3: [0, 1, 2]}
    return planes, links, [15]


def cube():
    # faces: 0 x>0, 1 x<1, 2 y>0, 3 y<1, 4 z>0, 5 z<1
    planes = [(1, 0, 0, 0), (-1, 0, 0, 1), (0, 1, 0, 0), (0, -1, 0, 1), (0, 0, 1, 0), (0, 0, -1, 1)]
    links = {0: [2, 4, 3, 5], 1: [2, 5, 3, 4], 2: [0, 5, 1, 4], 3: [0, 4, 1, 5],
             4: [0, 2, 1, 3], 5: [0, 3, 1, 2]}
    return planes, links, [63]


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else '.'
    only = sys.argv[2] if len(sys.argv) > 2 else 'all'
    rev = f'{root}/reviews/2026-12-31-fourteen-faces-thirteen-holes'
    results = {}
    if only == 'small':
        show(check('tetrahedron', *tetra(), want_genus=0), 'PASS')
        show(check('cube (all-pairs not required)', *cube(), want_genus=0, want_all_pairs=False), 'PASS')
        show(check('cube (all-pairs required)', *cube(), want_genus=0), 'FAIL')
        show(check('witnesses/s1_11_genus8.json', *load(f'{root}/witnesses/s1_11_genus8.json'),
                   want_genus=8), 'PASS')
        return
    print('# positive controls (must PASS)')
    show(check('tetrahedron', *tetra(), want_genus=0), 'PASS')
    show(check('cube (all-pairs not required)', *cube(), want_genus=0, want_all_pairs=False), 'PASS')
    show(check('cube (all-pairs required)', *cube(), want_genus=0), 'FAIL')
    for fn, g in (('witnesses/s1_11_genus8.json', 8), ('witnesses/s1_14_genus15.json', 15)):
        show(check(fn, *load(f'{root}/{fn}'), want_genus=g, step6=False), 'PASS')
    print('# candidates')
    for fn in ('solid-1.json', 'solid-2.json'):
        pl, li, ce = load(f'{rev}/{fn}')
        results[fn] = show(check(fn, pl, li, ce, want_genus=13, want_F=14, want_V=76, want_E=114))
    print('# negative and robustness controls on solid-1')
    pl, li, ce = load(f'{rev}/solid-1.json')
    # N1: move plane 5 by 5 % of the extent of the solid along its normal
    ext = max(abs(val(pl[5], P)) for P in
              [solve3(pl[a], pl[b], pl[c]) for f in range(14) for a, b, c in
               [(f, li[f][i], li[f][(i + 1) % len(li[f])]) for i in range(len(li[f]))]])
    shift = int(ext / 20) + 1
    p2 = list(pl)
    p2[5] = (pl[5][0], pl[5][1], pl[5][2], pl[5][3] + shift)
    show(check(f'N1 plane 5 moved by 5% of the extent (d += {shift})', p2, li, ce, want_genus=13,
               step6=False), 'FAIL')
    p2 = list(pl)
    p2[5] = (pl[5][0], pl[5][1], pl[5][2], pl[5][3] + 1)
    show(check('R1 plane 5 moved by d += 1 (tiny; should still PASS)', p2, li, ce, want_genus=13,
               step6=False), 'PASS')
    l2 = {f: list(v) for f, v in li.items()}
    l2[0][0], l2[0][1] = l2[0][1], l2[0][0]
    show(check('N2 links[0]: entries 0 and 1 exchanged', pl, l2, ce, want_genus=13, step6=False), 'FAIL')
    l2 = {f: list(v) for f, v in li.items()}
    l2[3][2], l2[3][9] = l2[3][9], l2[3][2]
    show(check('N2b links[3]: entries 2 and 9 exchanged', pl, l2, ce, want_genus=13, step6=False), 'FAIL')
    l2 = {f: list(v) for f, v in li.items()}
    l2[0] = l2[0][::-1]
    show(check('R2 links[0] reversed (orientation only; should PASS)', pl, l2, ce, want_genus=13,
               step6=False), 'PASS')
    show(check('N3 cell list without its first cell', pl, li, ce[1:], want_genus=13, step6=False), 'FAIL')
    show(check('N3b cell list without its last cell', pl, li, ce[:-1], want_genus=13, step6=False), 'FAIL')
    p2 = list(pl)
    p2[3], p2[4] = pl[4], pl[3]
    show(check('N4 planes 3 and 4 exchanged', p2, li, ce, want_genus=13, step6=False), 'FAIL')
    print('# verdicts:', results)


if __name__ == '__main__':
    main()
