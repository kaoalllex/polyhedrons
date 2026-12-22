#!/usr/bin/env python3
"""Independent exact verifier for a closed polyhedral surface given by face planes and
cyclic neighbour lists ("links").  Written from SPEC.md sections 1-4 only; it imports no
project code.

Input JSON: {"planes": [[a, b, c, d], ...], "links": {"X": [Y0, Y1, ...], ...}}
plane X: a x + b y + c z + d = 0.  Corner i of face X is the common point of the planes
X, L[i], L[i+1]; edge i of face X lies on the planes X and L[i] and runs from corner i-1
to corner i.  Every geometric test is exact (fractions.Fraction); floats are used only for
the margin report.
"""
import argparse
import json
import math
import random
import sys
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations


# ---------------------------------------------------------------- exact helpers
def to_fr(x):
    if isinstance(x, bool):
        raise TypeError("boolean coordinate")
    if isinstance(x, (int, Fr, str)):
        return Fr(x)
    raise TypeError(f"non-exact coordinate {x!r}")


def sub(u, v):
    return (u[0] - v[0], u[1] - v[1], u[2] - v[2])


def add(u, v):
    return (u[0] + v[0], u[1] + v[1], u[2] + v[2])


def mul(s, u):
    return (s * u[0], s * u[1], s * u[2])


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def det3(a, b, c):
    return dot(a, cross(b, c))


def sgn(x):
    return (x > 0) - (x < 0)


def solve3(rows, rhs):
    """Cramer's rule for rows . p = rhs; None if singular."""
    D = det3(*rows)
    if D == 0:
        return None
    cols = [list(c) for c in zip(*rows)]
    out = []
    for j in range(3):
        cj = [c[:] for c in cols]
        cj[j] = list(rhs)
        out.append(Fr(det3(*zip(*cj))) / D)
    return tuple(out)


def pval(pl, p):
    return pl[0] * p[0] + pl[1] * p[1] + pl[2] * p[2] + pl[3]


def proj_axis(n):
    a = [abs(c) for c in n]
    return a.index(max(a))


def proj(k, p):
    return tuple(p[i] for i in range(3) if i != k)


def orient2(a, b, c):
    return sgn((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))


def on_seg2(a, b, p):
    """p collinear with a, b: is p on the closed segment ab?"""
    return (min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


def seg_meet2(p1, p2, p3, p4):
    """Do the closed segments p1p2 and p3p4 share a point (touching included)?"""
    d1, d2 = orient2(p3, p4, p1), orient2(p3, p4, p2)
    d3, d4 = orient2(p1, p2, p3), orient2(p1, p2, p4)
    if d1 * d2 < 0 and d3 * d4 < 0:
        return True
    return ((d1 == 0 and on_seg2(p3, p4, p1)) or (d2 == 0 and on_seg2(p3, p4, p2))
            or (d3 == 0 and on_seg2(p1, p2, p3)) or (d4 == 0 and on_seg2(p1, p2, p4)))


def pip2(pt, poly):
    """'boundary', 'in' or 'out' for a point and a closed simple polygon (exact)."""
    k = len(poly)
    for i in range(k):
        a, b = poly[i], poly[(i + 1) % k]
        if orient2(a, b, pt) == 0 and on_seg2(a, b, pt):
            return 'boundary'
    x, y = pt
    inside = False
    for i in range(k):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % k]
        if (y1 > y) != (y2 > y):
            xi = x1 + Fr(y - y1) * (x2 - x1) / (y2 - y1)
            if xi > x:
                inside = not inside
    return 'in' if inside else 'out'


def normalize(iv):
    """Union of closed intervals as a sorted list of disjoint closed intervals."""
    out = []
    for a, b in sorted((min(a, b), max(a, b)) for a, b in iv):
        if out and a <= out[-1][1]:
            if b > out[-1][1]:
                out[-1] = (out[-1][0], b)
        else:
            out.append((a, b))
    return out


def intersect_iv(A, B):
    out = []
    for a0, a1 in A:
        for b0, b1 in B:
            lo, hi = max(a0, b0), min(a1, b1)
            if lo <= hi:
                out.append((lo, hi))
    return normalize(out)


def poly_line(poly3, kax, P0, D, side):
    """Closed polygon (in a plane containing the line P0 + t D) intersected with that line.

    side[i] is an exact affine function value at corner i that vanishes exactly on the line
    (within the polygon's plane).  Returns (normalized t-intervals, t of every corner)."""
    DD = dot(D, D)
    n = len(poly3)
    tv = [Fr(dot(D, sub(p, P0))) / DD for p in poly3]
    crit, along = set(), []
    for i in range(n):
        j = (i + 1) % n
        si, sj = side[i], side[j]
        if si == 0:
            crit.add(tv[i])
        if si * sj < 0:
            lam = Fr(si) / (si - sj)
            crit.add(tv[i] + lam * (tv[j] - tv[i]))
        if si == 0 and sj == 0:
            along.append((min(tv[i], tv[j]), max(tv[i], tv[j])))
    crit = sorted(crit)
    if not crit:
        return [], tv
    poly2 = [proj(kax, p) for p in poly3]
    iv = [(t, t) for t in crit]
    for a, b in zip(crit, crit[1:]):
        m = (a + b) / 2
        if any(lo < m < hi for lo, hi in along):
            iv.append((a, b))
            continue
        if pip2(proj(kax, add(P0, mul(m, D))), poly2) != 'out':
            iv.append((a, b))
    return normalize(iv), tv


def cross2(u, v):
    return u[0] * v[1] - u[1] * v[0]


def ear_clip(poly2):
    """Exact ear-clipping triangulation of a simple polygon; None if it gets stuck."""
    n = len(poly2)
    o = sgn(sum(cross2(poly2[i], poly2[(i + 1) % n]) for i in range(n)))
    if o == 0:
        return None
    idx = list(range(n))
    tris = []
    while len(idx) > 3:
        m = len(idx)
        for j in range(m):
            a, b, c = idx[j - 1], idx[j], idx[(j + 1) % m]
            ob = orient2(poly2[a], poly2[b], poly2[c])
            if ob == 0 and on_seg2(poly2[a], poly2[c], poly2[b]):
                idx.pop(j)   # straight angle left by earlier clips: drop the vertex
                break
            if ob != o:
                continue
            blocked = False
            for w in idx:
                if w in (a, b, c):
                    continue
                pw = poly2[w]
                if (orient2(poly2[a], poly2[b], pw) * o >= 0 and orient2(poly2[b], poly2[c], pw) * o >= 0
                        and orient2(poly2[c], poly2[a], pw) * o >= 0):
                    blocked = True
                    break
            if not blocked:
                tris.append((a, b, c))
                idx.pop(j)
                break
        else:
            return None
    if len(idx) == 3 and orient2(*(poly2[i] for i in idx)) != 0:
        tris.append(tuple(idx))
    return tris


def tri_line(tri2, kax, P0, D):
    """Closed 2D triangle (projected) intersected with the line P0 + t D: (lo, hi) or None."""
    u0, du = proj(kax, P0), proj(kax, D)
    o = orient2(*tri2)
    lo, hi = None, None
    for i in range(3):
        a, b = tri2[i], tri2[(i + 1) % 3]
        e = (b[0] - a[0], b[1] - a[1])
        f0 = o * cross2(e, (u0[0] - a[0], u0[1] - a[1]))
        f1 = o * cross2(e, du)
        if f1 == 0:
            if f0 < 0:
                return None
            continue
        t = Fr(-f0) / f1
        if f1 > 0:
            lo = t if lo is None else max(lo, t)
        else:
            hi = t if hi is None else min(hi, t)
    if lo is None or hi is None or lo > hi:
        return None
    return (lo, hi)


def line_of(PX, PY):
    D = cross(PX[:3], PY[:3])
    if D == (0, 0, 0):
        return None
    P0 = solve3([PX[:3], PY[:3], D], [-PX[3], -PY[3], Fr(0)])
    return P0, D


# ---------------------------------------------------------------- float helpers (margins only)
def fdist(p, q):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))


def fpt_seg(p, a, b):
    ab = [b[i] - a[i] for i in range(3)]
    ap = [p[i] - a[i] for i in range(3)]
    L2 = sum(c * c for c in ab)
    t = 0.0 if L2 == 0 else max(0.0, min(1.0, sum(ab[i] * ap[i] for i in range(3)) / L2))
    return fdist(p, [a[i] + t * ab[i] for i in range(3)])


def fseg_seg(p1, q1, p2, q2):
    """Distance between two 3D segments (standard clamped closest-point computation)."""
    d1 = [q1[i] - p1[i] for i in range(3)]
    d2 = [q2[i] - p2[i] for i in range(3)]
    r = [p1[i] - p2[i] for i in range(3)]
    a = sum(c * c for c in d1)
    e = sum(c * c for c in d2)
    f = sum(d2[i] * r[i] for i in range(3))
    c = sum(d1[i] * r[i] for i in range(3))
    b = sum(d1[i] * d2[i] for i in range(3))
    den = a * e - b * b
    s = max(0.0, min(1.0, (b * f - c * e) / den)) if den > 1e-30 * a * e else 0.0
    t = (b * s + f) / e
    if t < 0.0:
        t, s = 0.0, max(0.0, min(1.0, -c / a))
    elif t > 1.0:
        t, s = 1.0, max(0.0, min(1.0, (b - c) / a))
    c1 = [p1[i] + s * d1[i] for i in range(3)]
    c2 = [p2[i] + t * d2[i] for i in range(3)]
    best = fdist(c1, c2)
    # guard against the clamping corner cases: also test the four endpoint distances
    return min(best, fpt_seg(p1, p2, q2), fpt_seg(q1, p2, q2), fpt_seg(p2, p1, q1), fpt_seg(q2, p1, q1))


# ---------------------------------------------------------------- the checker
def check(planes_in, links_in, expect=None, seed=12345, n_samples=200, margins=True, stop_early=True):
    """Returns a report dict; report['ok'] is True iff every check passed."""
    fails = []
    info = {}

    def fail(cat, msg):
        fails.append((cat, msg))

    def done():
        return {'ok': not fails, 'fails': fails, 'info': info}

    F = len(planes_in)
    P = [tuple(to_fr(c) for c in p) for p in planes_in]
    if any(len(p) != 4 for p in P):
        fail('input', 'a plane is not a 4-tuple')
        return done()
    Nm = [p[:3] for p in P]
    try:
        L = {int(k): [int(y) for y in v] for k, v in links_in.items()}
    except Exception as ex:
        fail('input', f'links not parseable: {ex}')
        return done()
    if sorted(L) != list(range(F)):
        fail('input', f'link keys {sorted(L)} are not 0..{F - 1}')
        return done()
    for X in range(F):
        k = len(L[X])
        if k < 3:
            fail('input', f'face {X}: fewer than 3 neighbours')
        for i in range(k):
            Y, Z = L[X][i], L[X][(i + 1) % k]
            if not 0 <= Y < F or Y == X:
                fail('input', f'face {X}: bad neighbour {Y}')
            if Y == Z:
                fail('input', f'face {X}: consecutive equal neighbours at {i}')
    if fails:
        return done()

    # --- planes
    identical = False
    for X in range(F):
        if Nm[X] == (0, 0, 0):
            fail('plane', f'plane {X} has zero normal')
            identical = True
    for X, Y in combinations(range(F), 2):
        if all(P[X][i] * P[Y][j] == P[X][j] * P[Y][i] for i in range(4) for j in range(i + 1, 4)):
            fail('plane', f'planes {X} and {Y} are the same plane')
            identical = True
        elif cross(Nm[X], Nm[Y]) == (0, 0, 0):
            fail('plane', f'planes {X} and {Y} are parallel')
    if identical:
        return done()

    # --- corners and vertices
    vid_of, vpts = {}, []
    cv = {}
    degenerate = False
    for X in range(F):
        k = len(L[X])
        cv[X] = []
        for i in range(k):
            Y, Z = L[X][i], L[X][(i + 1) % k]
            p = solve3([Nm[X], Nm[Y], Nm[Z]], [-P[X][3], -P[Y][3], -P[Z][3]])
            if p is None:
                fail('vertex', f'face {X} corner {i}: planes {X},{Y},{Z} have no unique common point')
                degenerate = True
                cv[X].append(None)
                continue
            if p not in vid_of:
                vid_of[p] = len(vpts)
                vpts.append(p)
            cv[X].append(vid_of[p])
    if degenerate:
        return done()
    V = len(vpts)
    vcorners = defaultdict(list)
    for X in range(F):
        for i, v in enumerate(cv[X]):
            vcorners[v].append((X, i))
    for v in range(V):
        through = [Q for Q in range(F) if pval(P[Q], vpts[v]) == 0]
        cs = vcorners[v]
        if len(through) != 3:
            fail('vertex', f'vertex {v} lies on {len(through)} planes {through}')
        if len(cs) != 3 or sorted(X for X, _ in cs) != sorted(through):
            fail('vertex', f'vertex {v}: corners {cs} vs planes through it {through}')
        for X, i in cs:
            k = len(L[X])
            if {X, L[X][i], L[X][(i + 1) % k]} != set(through):
                fail('vertex', f'vertex {v}: corner ({X},{i}) has another plane triple')

    # --- faces: simple polygons
    kax = [proj_axis(n) for n in Nm]
    for X in range(F):
        vs = cv[X]
        k = len(vs)
        if len(set(vs)) != k:
            fail('face', f'face {X}: a vertex occurs twice on its boundary (or a zero-length edge)')
            continue
        q = [proj(kax[X], vpts[v]) for v in vs]
        for i in range(k):
            if orient2(q[i - 1], q[i], q[(i + 1) % k]) == 0:
                fail('face', f'face {X}: corner {i} is collinear with its neighbours')
        for i in range(k):
            for j in range(i + 1, k):
                if j == i + 1 or (i == 0 and j == k - 1):
                    continue
                if seg_meet2(q[i - 1], q[i], q[j - 1], q[j]):
                    fail('face', f'face {X}: non-adjacent edges {i} and {j} meet')

    # --- edges: exactly two faces, listed consistently
    edges = defaultdict(list)
    for X in range(F):
        vs = cv[X]
        for i in range(len(vs)):
            a, b = vs[i - 1], vs[i]
            edges[(min(a, b), max(a, b))].append((X, L[X][i], a, b))
    good_edges = []
    for key, occ in edges.items():
        if key[0] == key[1]:
            fail('edge', f'zero-length edge at vertex {key[0]}')
            continue
        if len(occ) != 2:
            fail('edge', f'edge {key} occurs {len(occ)} times: {[(o[0], o[1]) for o in occ]}')
            continue
        (X1, Y1, a1, b1), (X2, Y2, a2, b2) = occ
        if not (X1 == Y2 and X2 == Y1 and X1 != X2):
            fail('edge', f'edge {key} listed inconsistently: face {X1}->{Y1}, face {X2}->{Y2}')
            continue
        good_edges.append((key, occ))
    E = len(edges)

    # --- vertex links: one 3-cycle of faces
    vedges = defaultdict(list)
    for (a, b), occ in good_edges:
        pr = frozenset((occ[0][0], occ[1][0]))
        vedges[a].append(pr)
        vedges[b].append(pr)
    for v in range(V):
        prs = vedges[v]
        fs = set().union(*prs) if prs else set()
        deg = Counter(f for pr in prs for f in pr)
        ok = len(prs) == 3 and len(fs) == 3 and all(deg[f] == 2 for f in fs) and len(set(prs)) == 3
        if not ok:
            fail('link', f'vertex {v}: link is not one 3-cycle (edge face pairs {[sorted(p) for p in prs]})')

    # --- connectedness
    parent = list(range(F))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for _, occ in good_edges:
        parent[find(occ[0][0])] = find(occ[1][0])
    comps = len({find(X) for X in range(F)})
    if comps != 1:
        fail('connect', f'{comps} components')

    # --- orientability (coherent orientation of the listed boundary cycles)
    eps = [0] * F
    orientable = True
    nbr = defaultdict(list)
    for _, occ in good_edges:
        (X1, _, a1, _), (X2, _, a2, _) = occ
        rel = -1 if a1 == a2 else 1   # same direction -> opposite signs needed
        nbr[X1].append((X2, rel))
        nbr[X2].append((X1, rel))
    for s in range(F):
        if eps[s]:
            continue
        eps[s] = 1
        stack = [s]
        while stack:
            X = stack.pop()
            for Y, rel in nbr[X]:
                want = eps[X] * rel
                if eps[Y] == 0:
                    eps[Y] = want
                    stack.append(Y)
                elif eps[Y] != want:
                    orientable = False
    if not orientable:
        fail('orient', 'no coherent orientation (non-orientable or inconsistent lists)')

    chi = V - E + F
    info.update(V=V, E=E, F=F, chi=chi, orientable=orientable)
    info['faces_listed_against_majority_orientation'] = min(eps.count(1), eps.count(-1))
    info['face_sizes'] = dict(sorted(Counter(len(L[X]) for X in range(F)).items()))
    if orientable and comps == 1 and chi % 2 == 0:
        info['genus'] = (2 - chi) // 2
    mult = Counter()
    for _, occ in good_edges:
        mult[frozenset((occ[0][0], occ[1][0]))] += 1
    hist = Counter(mult[frozenset(pr)] for pr in combinations(range(F), 2))
    info['pair_multiplicity_hist'] = dict(sorted(hist.items()))
    info['nonadjacent_pairs'] = hist.get(0, 0)

    # with stop_early=False the embedding test still runs when only vertex degeneracies were found
    if fails and (stop_early or any(c != 'vertex' for c, _ in fails)):
        return done()

    # --- embedding: every two faces meet exactly in their common edges
    poly3 = {X: [vpts[v] for v in cv[X]] for X in range(F)}
    poly2 = {X: [proj(kax[X], p) for p in poly3[X]] for X in range(F)}
    tris = {}
    for X in range(F):
        tris[X] = ear_clip(poly2[X])
        if tris[X] is None:
            fail('face', f'face {X}: ear clipping failed')
        elif sum(abs(cross2((poly2[X][b][0] - poly2[X][a][0], poly2[X][b][1] - poly2[X][a][1]),
                            (poly2[X][c][0] - poly2[X][a][0], poly2[X][c][1] - poly2[X][a][1])))
                 for a, b, c in tris[X]) != abs(sum(cross2(poly2[X][i], poly2[X][(i + 1) % len(poly2[X])])
                                                     for i in range(len(poly2[X])))):
            fail('face', f'face {X}: triangle areas do not add up to the polygon area')
    if fails:
        return done()
    bad_pairs = []
    gap_min = None   # smallest positive gap along X∩Y between parts of X and of Y (length units)
    for X, Y in combinations(range(F), 2):
        ln = line_of(P[X], P[Y])
        if ln is None:
            continue   # distinct parallel planes: disjoint
        P0, D = ln
        sX = [pval(P[Y], p) for p in poly3[X]]
        sY = [pval(P[X], p) for p in poly3[Y]]
        A, tX = poly_line(poly3[X], kax[X], P0, D, sX)
        B, tY = poly_line(poly3[Y], kax[Y], P0, D, sY)
        I = intersect_iv(A, B)
        # second, independent computation of the same sets from the ear triangles
        A2 = normalize([iv for iv in (tri_line([poly2[X][i] for i in t], kax[X], P0, D) for t in tris[X])
                        if iv is not None])
        B2 = normalize([iv for iv in (tri_line([poly2[Y][i] for i in t], kax[Y], P0, D) for t in tris[Y])
                        if iv is not None])
        if A2 != A or B2 != B:
            fail('embed2', f'faces {X},{Y}: polygon-line and triangle-line sets differ')
        kX, kY = len(cv[X]), len(cv[Y])
        SX = normalize([(tX[i - 1], tX[i]) for i in range(kX) if L[X][i] == Y])
        SY = normalize([(tY[i - 1], tY[i]) for i in range(kY) if L[Y][i] == X])
        if not (I == SX == SY):
            bad_pairs.append((X, Y))
            fail('embed', f'faces {X},{Y}: intersection {[(float(a), float(b)) for a, b in I]} '
                          f'!= common edges {[(float(a), float(b)) for a, b in SX]}')
        nD = math.sqrt(float(dot(D, D)))
        for a0, a1 in A:
            for b0, b1 in B:
                g = max(a0, b0) - min(a1, b1)
                if g > 0:
                    gl = float(g) * nD
                    gap_min = gl if gap_min is None else min(gap_min, gl)
    info['bad_pairs'] = bad_pairs

    # --- third, structurally different embedding test (no line intervals):
    # (a) no edge meets a face other than its own two faces except at a common corner,
    # (b) at most one reflex corner at every vertex (local embeddedness of the three corners).
    face_of_v = defaultdict(set)
    for X in range(F):
        for v in cv[X]:
            face_of_v[v].add(X)
    ef_bad = 0
    for (a, b), occ in good_edges:
        own = {occ[0][0], occ[1][0]}
        pa, pb = vpts[a], vpts[b]
        for Z in range(F):
            if Z in own:
                continue
            sa, sb = pval(P[Z], pa), pval(P[Z], pb)
            if sa * sb > 0:
                continue
            if sa == 0 and sb == 0:
                ef_bad += 1
                fail('embed3', f'edge {a}-{b} lies in plane {Z}')
                continue
            if sa == 0 or sb == 0:
                v = a if sa == 0 else b
                if Z not in face_of_v[v]:
                    ef_bad += 1
                    fail('embed3', f'endpoint {v} of edge {a}-{b} lies on plane {Z} but is not a corner of it')
                continue
            hit = add(pa, mul(Fr(sa) / (sa - sb), sub(pb, pa)))
            if pip2(proj(kax[Z], hit), poly2[Z]) != 'out':
                ef_bad += 1
                fail('embed3', f'edge {a}-{b} (faces {sorted(own)}) meets face {Z}')
    reflex_at = Counter()
    for X in range(F):
        q = poly2[X]
        k = len(q)
        o = sgn(sum(cross2(q[i], q[(i + 1) % k]) for i in range(k)))
        for i in range(k):
            if orient2(q[i - 1], q[i], q[(i + 1) % k]) == -o:
                reflex_at[cv[X][i]] += 1
    two_reflex = [v for v in range(V) if reflex_at[v] >= 2]
    for v in two_reflex:
        fail('embed3', f'vertex {v} has {reflex_at[v]} reflex corners')
    info['vertices_with_one_reflex_corner'] = sum(1 for v in range(V) if reflex_at[v] == 1)
    info['edge_face_violations'] = ef_bad
    if fails:
        return done()

    # --- bounds a solid: signed volume and exact winding numbers
    area = {}
    for X in range(F):
        ps = poly3[X]
        s = (Fr(0), Fr(0), Fr(0))
        for i in range(len(ps)):
            s = add(s, cross(ps[i], ps[(i + 1) % len(ps)]))
        area[X] = mul(Fr(eps[X], 2), s)
    vol = Fr(0)
    for X in range(F):
        ps = poly3[X]
        for i in range(1, len(ps) - 1):
            vol += eps[X] * det3(ps[0], ps[i], ps[i + 1])
    vol /= 6
    info['signed_volume'] = float(vol)
    if vol == 0:
        fail('solid', 'signed volume is zero')
        return done()
    orient_sign = sgn(vol)   # +1: listed orientation (times eps) is outward
    vol2 = Fr(0)
    for X in range(F):
        ps = poly3[X]
        for a, b, c in tris[X]:
            vol2 += eps[X] * det3(ps[a], ps[b], ps[c]) * sgn(cross2(
                (poly2[X][b][0] - poly2[X][a][0], poly2[X][b][1] - poly2[X][a][1]),
                (poly2[X][c][0] - poly2[X][a][0], poly2[X][c][1] - poly2[X][a][1]))) * sgn(sum(
                cross2(poly2[X][i], poly2[X][(i + 1) % len(ps)]) for i in range(len(ps))))
    if vol2 / 6 != vol:
        fail('solid', f'fan volume {float(vol)} != triangulated volume {float(vol2 / 6)}')
    rng = random.Random(seed)

    def winding(p):
        for _ in range(50):
            r = tuple(Fr(rng.randint(-10 ** 6, 10 ** 6)) for _ in range(3))
            if r == (0, 0, 0):
                continue
            w, okr, hits = 0, True, 0
            for X in range(F):
                den = dot(Nm[X], r)
                val = pval(P[X], p)
                if den == 0:
                    if val == 0:
                        okr = False
                        break
                    continue
                s = -val / den
                if s < 0:
                    continue
                if s == 0:
                    if pip2(proj(kax[X], p), poly2[X]) != 'out':
                        return 'ON'
                    continue
                st = pip2(proj(kax[X], add(p, mul(s, r))), poly2[X])
                if st == 'boundary':
                    okr = False
                    break
                if st == 'in':
                    w += sgn(dot(area[X], r))
                    hits += 1
            if okr:
                if hits % 2 != abs(w) % 2:
                    fail('solid', f'ray parity {hits % 2} disagrees with winding number {w}')
                return w
        return None

    xs = [[float(p[i]) for p in vpts] for i in range(3)]
    lo = [Fr(min(c)) for c in xs]
    hi = [Fr(max(c)) for c in xs]
    wvals = Counter()
    for _ in range(n_samples):
        p = tuple(lo[i] + (hi[i] - lo[i]) * Fr(rng.randint(0, 10 ** 9), 10 ** 9) for i in range(3))
        w = winding(p)
        wvals[w] += 1
    info['winding_samples'] = {str(k): v for k, v in sorted(wvals.items(), key=lambda kv: str(kv[0]))}
    allowed = {0, orient_sign}
    bad_w = [w for w in wvals if w not in allowed and w != 'ON']
    if bad_w:
        fail('solid', f'winding numbers outside {{0, {orient_sign}}}: {dict(wvals)}')
    if wvals.get(orient_sign, 0) == 0:
        info['note_no_inside_sample'] = True
    # face-offset test: just behind each face the winding number is 1, just in front 0
    offset_ok = 0
    for X in range(F):
        # interior point q of face X on the line through the midpoint of edge 0, across the edge
        a, b = poly3[X][-1], poly3[X][0]
        m = mul(Fr(1, 2), add(a, b))
        Dl = cross(Nm[X], sub(b, a))
        nside = cross(Dl, Nm[X])
        side = [dot(nside, sub(p, m)) for p in poly3[X]]
        ivs, _ = poly_line(poly3[X], kax[X], m, Dl, side)
        q = None
        for t0, t1 in ivs:
            if t1 > t0:
                cand = add(m, mul((t0 + t1) / 2, Dl))
                if pip2(proj(kax[X], cand), poly2[X]) == 'in':
                    q = cand
                    break
                # refine: try sub-interval midpoints near t0
                for kk in range(1, 40):
                    tt = t0 + (t1 - t0) / (2 ** kk)
                    cand = add(m, mul(tt, Dl))
                    if pip2(proj(kax[X], cand), poly2[X]) == 'in':
                        q = cand
                        break
                if q is not None:
                    break
        if q is None:
            fail('solid', f'face {X}: no interior point found')
            continue
        nrm = area[X]
        delta = Fr(1)
        for _ in range(200):
            pm, pp = sub(q, mul(delta, nrm)), add(q, mul(delta, nrm))
            clean = True
            for Z in range(F):
                if Z == X:
                    continue
                vm, vp = pval(P[Z], pm), pval(P[Z], pp)
                if vm * vp > 0:
                    continue
                if vm == vp:   # segment inside plane Z (vm == vp == 0)
                    clean = False
                    break
                lam = Fr(vm) / (vm - vp)
                hit = add(pm, mul(lam, sub(pp, pm)))
                if pip2(proj(kax[Z], hit), poly2[Z]) != 'out':
                    clean = False
                    break
            if clean:
                break
            delta /= 2
        else:
            fail('solid', f'face {X}: no clean offset')
            continue
        wm, wp = winding(pm), winding(pp)
        # outward orientation (vol > 0): behind the face w = 1, in front w = 0; inward: 0 / -1
        if orient_sign > 0 and (wm, wp) == (1, 0):
            offset_ok += 1
        elif orient_sign < 0 and (wm, wp) == (0, -1):
            offset_ok += 1
        else:
            fail('solid', f'face {X}: winding behind/in front = {wm}/{wp} (orientation sign {orient_sign})')
    info['face_offset_ok'] = offset_ok

    # --- float margins
    if margins:
        fv = [tuple(float(c) for c in p) for p in vpts]
        diam = max(fdist(a, b) for a, b in combinations(fv, 2))
        elen = [fdist(fv[a], fv[b]) for (a, b) in edges]
        info['diameter'] = diam
        info['shortest_edge'] = min(elen)
        info['shortest_edge_rel'] = min(elen) / diam
        # vertex to non-incident plane (degeneracy margin)
        vp_min = min(abs(float(pval(P[Q], vpts[v]))) / math.sqrt(float(dot(Nm[Q], Nm[Q])))
                     for v in range(V) for Q in range(F) if pval(P[Q], vpts[v]) != 0)
        info['vertex_plane_min_rel'] = vp_min / diam
        # vertex to non-incident face
        vf_min = None
        for X in range(F):
            n = [float(c) for c in Nm[X]]
            nn = math.sqrt(sum(c * c for c in n))
            verts = set(cv[X])
            for v in range(V):
                if v in verts:
                    continue
                pv = vpts[v]
                val = pval(P[X], pv)
                # exact foot of the perpendicular, exact inside test
                foot = sub(pv, mul(Fr(val) / dot(Nm[X], Nm[X]), Nm[X]))
                if pip2(proj(kax[X], foot), poly2[X]) != 'out':
                    d = abs(float(val)) / nn
                else:
                    d = min(fpt_seg(fv[v], fv[cv[X][i - 1]], fv[cv[X][i]]) for i in range(len(cv[X])))
                vf_min = d if vf_min is None else min(vf_min, d)
        info['vertex_face_min_rel'] = vf_min / diam
        ee_min = None
        el = list(edges)
        for (a, b), (c, d) in combinations(el, 2):
            if len({a, b, c, d}) < 4:
                continue
            dd = fseg_seg(fv[a], fv[b], fv[c], fv[d])
            ee_min = dd if ee_min is None else min(ee_min, dd)
        info['edge_edge_min_rel'] = ee_min / diam
        if gap_min is not None:
            info['line_gap_min_rel'] = gap_min / diam

    # --- expectations
    if expect:
        for key, val in expect.items():
            if info.get(key) != val:
                fail('expect', f'{key} = {info.get(key)} expected {val}')
    return done()


def load(path):
    with open(path) as fh:
        d = json.load(fh)
    return d['planes'], d['links']


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('file')
    ap.add_argument('--F', type=int)
    ap.add_argument('--V', type=int)
    ap.add_argument('--E', type=int)
    ap.add_argument('--genus', type=int)
    ap.add_argument('--all-pairs', action='store_true', help='require every pair of faces adjacent')
    ap.add_argument('--hist', help='expected multiplicity histogram, e.g. "1:102,2:4,3:6,5:8"')
    a = ap.parse_args()
    planes, links = load(a.file)
    exp = {}
    for k in ('F', 'V', 'E', 'genus'):
        if getattr(a, k) is not None:
            exp[k] = getattr(a, k)
    if a.all_pairs:
        exp['nonadjacent_pairs'] = 0
    if a.hist:
        exp['pair_multiplicity_hist'] = {int(x.split(':')[0]): int(x.split(':')[1]) for x in a.hist.split(',')}
    rep = check(planes, links, expect=exp)
    for k, v in rep['info'].items():
        print(f'{k}: {v}')
    for cat, msg in rep['fails'][:40]:
        print(f'FAIL [{cat}] {msg}')
    if len(rep['fails']) > 40:
        print(f'... {len(rep["fails"]) - 40} more failures')
    print('VERDICT:', 'PASS' if rep['ok'] else 'FAIL')
    sys.exit(0 if rep['ok'] else 1)


if __name__ == '__main__':
    main()
