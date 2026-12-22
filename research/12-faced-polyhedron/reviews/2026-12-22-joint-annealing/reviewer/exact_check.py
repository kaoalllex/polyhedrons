#!/usr/bin/env python3
"""Independent exact verifier for a polyhedral surface given by planes + cyclic face links.

Written from the problem statement only (no project code). All decisions use Fractions/ints;
floats appear only in the margin report.

Input JSON: {"planes": [[a,b,c,d], ...], "links": {"X": [Y0, Y1, ...], ...}}.
Corner i of face X = planes X, L[i], L[i+1]; edge i of face X lies on plane L[i] and runs from
corner i-1 to corner i.
"""
import json, sys, itertools, math, random
from fractions import Fraction as Fr
from functools import cmp_to_key

# ---------------------------------------------------------------- exact vector algebra
def dot(u, v): return u[0]*v[0] + u[1]*v[1] + u[2]*v[2]
def sub(u, v): return (u[0]-v[0], u[1]-v[1], u[2]-v[2])
def add(u, v): return (u[0]+v[0], u[1]+v[1], u[2]+v[2])
def mul(s, u): return (s*u[0], s*u[1], s*u[2])
def cross(u, v): return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
def det3v(a, b, c): return dot(a, cross(b, c))
def sgn(x): return (x > 0) - (x < 0)

def det_n(M):
    M = [[Fr(x) for x in row] for row in M]
    n = len(M); det = Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            M[c], M[p] = M[p], M[c]; det = -det
        det *= M[c][c]
        for r in range(c+1, n):
            f = M[r][c] / M[c][c]
            if f:
                for k in range(c, n):
                    M[r][k] -= f * M[c][k]
    return det

def orient2(a, b, c): return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])

def on_seg2(a, b, p):
    return (min(a[0], b[0]) <= p[0] <= max(a[0], b[0])) and (min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))

def seg_meet2(p1, p2, q1, q2):
    """closed 2D segments share a point"""
    d1 = orient2(q1, q2, p1); d2 = orient2(q1, q2, p2)
    d3 = orient2(p1, p2, q1); d4 = orient2(p1, p2, q2)
    if d1*d2 < 0 and d3*d4 < 0:
        return True
    if d1 == 0 and on_seg2(q1, q2, p1): return True
    if d2 == 0 and on_seg2(q1, q2, p2): return True
    if d3 == 0 and on_seg2(p1, p2, q1): return True
    if d4 == 0 and on_seg2(p1, p2, q2): return True
    return False

def point_in_poly2(p, poly):
    """'in' / 'out' / 'boundary' for a simple polygon (exact)."""
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i+1) % n]
        if orient2(a, b, p) == 0 and on_seg2(a, b, p):
            return 'boundary'
    inside = False
    for i in range(n):
        a, b = poly[i], poly[(i+1) % n]
        if (a[1] > p[1]) != (b[1] > p[1]):
            x = a[0] + (p[1]-a[1]) * (b[0]-a[0]) / (b[1]-a[1])
            if x > p[0]:
                inside = not inside
    return 'in' if inside else 'out'

# ---------------------------------------------------------------- the object
class Obj:
    def __init__(self, planes, links):
        self.P = [(tuple(Fr(c) for c in p[:3]), Fr(p[3])) for p in planes]
        self.F = len(planes)
        self.L = {int(k): list(v) for k, v in links.items()}
        self.log = []          # (ok: bool, item, message)

    def h(self, m, x):
        n, d = self.P[m]
        return dot(n, x) + d

    def meet(self, i, j, k):
        ni, nj, nk = self.P[i][0], self.P[j][0], self.P[k][0]
        D = det3v(ni, nj, nk)
        if D == 0:
            return None
        di, dj, dk = self.P[i][1], self.P[j][1], self.P[k][1]
        num = add(add(mul(-di, cross(nj, nk)), mul(-dj, cross(nk, ni))), mul(-dk, cross(ni, nj)))
        return mul(1/D, num)

    def solve_dir(self, i, j, k, s):
        """x with n_i.x = s0, n_j.x = s1, n_k.x = s2"""
        ni, nj, nk = self.P[i][0], self.P[j][0], self.P[k][0]
        D = det3v(ni, nj, nk)
        num = add(add(mul(s[0], cross(nj, nk)), mul(s[1], cross(nk, ni))), mul(s[2], cross(ni, nj)))
        return mul(1/D, num)

    def rec(self, ok, item, msg):
        self.log.append((ok, item, msg))
        return ok

# ---------------------------------------------------------------- 1. combinatorics from links alone
def combinatorics(o):
    F, L = o.F, o.L
    ok = True
    if sorted(L.keys()) != list(range(F)):
        return o.rec(False, 'comb', 'link keys are not 0..F-1')
    for X in range(F):
        Lx = L[X]; n = len(Lx)
        if n < 3:
            ok = o.rec(False, 'comb', f'face {X} has {n} sides')
        for i in range(n):
            if not (0 <= Lx[i] < F) or Lx[i] == X:
                ok = o.rec(False, 'comb', f'face {X} pos {i}: bad neighbour {Lx[i]}')
            if Lx[i] == Lx[(i+1) % n]:
                ok = o.rec(False, 'comb', f'face {X} pos {i}: consecutive equal neighbours')
            if Lx[i-1] == Lx[(i+1) % n]:
                ok = o.rec(False, 'comb', f'face {X} pos {i}: edge with {Lx[i]} has equal end triples (zero length)')
    if not ok:
        return False
    # corners grouped by triple
    corners = {}
    for X in range(F):
        Lx = L[X]; n = len(Lx)
        for i in range(n):
            T = frozenset((X, Lx[i], Lx[(i+1) % n]))
            corners.setdefault(T, []).append((X, i))
    for T, cl in corners.items():
        faces = sorted(c[0] for c in cl)
        if faces != sorted(T):
            ok = o.rec(False, 'comb', f'vertex {sorted(T)} has corners from faces {faces} (need one corner in each of its 3 faces)')
    # half-edges
    halves = {}
    for X in range(F):
        Lx = L[X]; n = len(Lx)
        for i in range(n):
            Y = Lx[i]
            Tf = frozenset((X, Lx[i-1], Y)); Tt = frozenset((X, Y, Lx[(i+1) % n]))
            key = (frozenset((X, Y)), frozenset((Tf, Tt)))
            halves.setdefault(key, []).append((X, i, Tf, Tt))
    edges = []
    for key, hl in halves.items():
        if len(hl) != 2 or {hl[0][0], hl[1][0]} != set(key[0]):
            ok = o.rec(False, 'comb', f'edge {sorted(key[0])} ends {[sorted(t) for t in key[1]]}: used by {[h[0] for h in hl]} (need once by each of the two faces)')
            continue
        edges.append((key, hl))
    if not ok:
        return False
    # vertex links: build graph corner-corner via edges at each vertex
    inc = {T: [] for T in corners}
    for key, hl in edges:
        for T in key[1]:
            inc[T].append(key)
    for T in corners:
        ks = inc[T]
        pairs = sorted(tuple(sorted(k[0])) for k in ks)
        need = sorted(tuple(sorted(p)) for p in itertools.combinations(sorted(T), 2))
        if pairs != need:
            ok = o.rec(False, 'comb', f'vertex {sorted(T)}: incident edges {pairs}, link is not a single 3-cycle')
    # orientation: the given one, then any
    given_consistent = all(hl[0][2] == hl[1][3] and hl[0][3] == hl[1][2] for key, hl in edges)
    flip = {0: 0}; adj = {X: [] for X in range(F)}
    for key, hl in edges:
        X, Y = hl[0][0], hl[1][0]
        same_dir = (hl[0][2] == hl[1][2])
        adj[X].append((Y, 1 if same_dir else 0)); adj[Y].append((X, 1 if same_dir else 0))
    orientable = True; ncomp = 0
    for root in range(F):
        if root in flip and root != 0:
            continue
        if root != 0:
            flip[root] = 0
        ncomp += 1; stack = [root]
        while stack:
            X = stack.pop()
            for Y, par in adj[X]:
                want = flip[X] ^ par
                if Y not in flip:
                    flip[Y] = want; stack.append(Y)
                elif flip[Y] != want:
                    orientable = False
    connected = (ncomp == 1)
    V, E = len(corners), len(edges)
    chi = V - E + F
    o.rec(given_consistent, 'comb', f'given link orientation consistent on every edge: {given_consistent}' +
          ('' if given_consistent else f' (faces to reverse for a coherent orientation: {sorted(X for X in flip if flip[X])})'))
    o.rec(orientable, 'comb', f'orientable: {orientable}')
    o.rec(connected, 'comb', f'connected (dual graph): {connected}')
    mult = {}
    for key, hl in edges:
        p = tuple(sorted(key[0])); mult[p] = mult.get(p, 0) + 1
    hist = {}
    for p, m in mult.items():
        hist[m] = hist.get(m, 0) + 1
    allpairs = all(tuple(p) in mult for p in itertools.combinations(range(F), 2))
    genus = (2 - chi) / 2 if orientable else None
    o.rec(True, 'comb', f'(V,E,F)=({V},{E},{F}) chi={chi} genus={genus}; pairs adjacent {len(mult)}/{F*(F-1)//2}; multiplicity histogram {dict(sorted(hist.items()))}')
    o.rec(allpairs, 'comb', f'all pairs adjacent: {allpairs}')
    cubic = all(len(cl) == 3 for cl in corners.values())
    o.rec(cubic, 'comb', f'3 faces at every vertex: {cubic}')
    o.comb = dict(corners=corners, edges=edges, flip=flip, V=V, E=E, chi=chi, genus=genus,
                  mult=mult, hist=hist, orientable=orientable, connected=connected, allpairs=allpairs)
    return ok and orientable and connected

# ---------------------------------------------------------------- 5. general position
def rank(M):
    M = [[Fr(x) for x in row] for row in M]; r = 0; cols = len(M[0])
    for c in range(cols):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [M[i][k] - f*M[r][k] for k in range(cols)]
        r += 1
    return r

def general_position(o):
    """Returns ok for the conditions method B needs; records arrangement coincidences at infinity separately."""
    F = o.F; ok = True
    par2 = [p for p in itertools.combinations(range(F), 2) if cross(o.P[p[0]][0], o.P[p[1]][0]) == (0, 0, 0)]
    ok &= o.rec(not par2, 'degen', f'parallel or equal plane pairs: {len(par2)} {par2[:5]}')
    dep3 = [t for t in itertools.combinations(range(F), 3) if det3v(*(o.P[i][0] for i in t)) == 0]
    line3 = [t for t in dep3 if rank([list(o.P[i][0]) + [o.P[i][1]] for i in t]) < 3]
    o.dep3 = set(dep3)
    ok &= o.rec(not line3, 'degen', f'three planes through a common line: {len(line3)} {line3[:5]}')
    o.rec(True, 'degen', f'note: triples of planes with linearly dependent normals (common point only at infinity): {len(dep3)} {dep3}')
    fin4 = []; inf4 = []
    for q in itertools.combinations(range(F), 4):
        M = [list(o.P[i][0]) + [o.P[i][1]] for i in q]
        if det_n(M) != 0:
            continue
        if rank([r[:3] for r in M]) == 3:
            # kernel vector (x,y,z,w) of M; finite iff w != 0, i.e. iff the normal rank equals the augmented rank
            # rank(M)=3 here; finite common point exists iff the normals have rank 3 and system consistent
            # (consistent because det(M)=0 and rank(N)=3 -> unique solution of N x = -d for any 3 independent rows?)
            # decide directly: pick 3 rows with independent normals, solve, test the fourth
            for tri in itertools.combinations(q, 3):
                p = o.meet(*tri)
                if p is not None:
                    fourth = [m for m in q if m not in tri][0]
                    (fin4 if o.h(fourth, p) == 0 else inf4).append(q)
                    break
        else:
            inf4.append(q)
    ok &= o.rec(not fin4, 'degen', f'four planes through one finite point (anywhere in the arrangement): {len(fin4)} of {math.comb(F,4)} {fin4[:5]}')
    o.rec(True, 'degen', f'note: quadruples with a common point at infinity only: {len(inf4)} {inf4[:6]}')
    return ok

# ---------------------------------------------------------------- 2. face geometry
def proj_axis(n):
    k = max(range(3), key=lambda i: abs(n[i]))
    return k

def to2(p, k):
    return (p[(k+1) % 3], p[(k+2) % 3])

def face_geometry(o):
    F, L = o.F, o.L; ok = True
    o.vpt = {}
    for T in o.comb['corners']:
        p = o.meet(*sorted(T))
        if p is None:
            ok = o.rec(False, 'geom', f'vertex {sorted(T)} at infinity'); continue
        o.vpt[T] = p
    if not ok:
        return False
    pts = list(o.vpt.values())
    distinct = len(set(pts)) == len(pts)
    ok &= o.rec(distinct, 'geom', f'all {len(pts)} vertex points pairwise distinct: {distinct}')
    # no fourth plane through a vertex (direct)
    on4 = [(sorted(T), m) for T, p in o.vpt.items() for m in range(F) if m not in T and o.h(m, p) == 0]
    o.on4_ok = o.rec(not on4, 'degen', f'vertices lying on a fourth plane: {len(on4)} {on4[:5]}')
    o.cpts = {}; o.c2 = {}; o.axis = {}
    nonsimple = []
    for X in range(F):
        Lx = L[X]; n = len(Lx)
        c = [o.vpt[frozenset((X, Lx[i], Lx[(i+1) % n]))] for i in range(n)]
        for i in range(n):  # corner lies on its 3 planes, edge on its plane
            assert o.h(X, c[i]) == 0 and o.h(Lx[i], c[i]) == 0 and o.h(Lx[(i+1) % n], c[i]) == 0
            assert o.h(Lx[i], c[i-1]) == 0
        k = proj_axis(o.P[X][0]); o.axis[X] = k
        c2 = [to2(p, k) for p in c]
        o.cpts[X] = c; o.c2[X] = c2
        bad = []
        if len(set(c)) != n:
            bad.append('repeated corner')
        for i in range(n):
            if c[i-1] == c[i]:
                bad.append(f'zero-length edge {i}')
            if orient2(c2[i-1], c2[i], c2[(i+1) % n]) == 0:
                bad.append(f'collinear consecutive edges at corner {i}')
        for i in range(n):
            for j in range(i+1, n):
                if j == i+1 or (i == 0 and j == n-1):
                    continue
                # edge i: c[i-1]->c[i]
                if seg_meet2(c2[i-1], c2[i], c2[j-1], c2[j]):
                    bad.append(f'edges {i} (with {Lx[i]}) and {j} (with {Lx[j]}) meet')
        if bad:
            nonsimple.append((X, bad[:4]))
    ok &= o.rec(not nonsimple, 'geom', f'non-simple / degenerate faces: {len(nonsimple)} {nonsimple[:3]}')
    return ok

# ---------------------------------------------------------------- orientation & vector areas
def orient_faces(o):
    """Oriented corner lists (after the combinatorial flip) and vector areas; volume by divergence theorem."""
    o.ocp = {}
    for X in range(o.F):
        c = o.cpts[X]
        o.ocp[X] = c[::-1] if o.comb['flip'][X] else list(c)
    o.Avec = {}
    for X in range(o.F):
        c = o.ocp[X]; n = len(c); A = (Fr(0), Fr(0), Fr(0))
        for i in range(n):
            A = add(A, cross(c[i], c[(i+1) % n]))
        o.Avec[X] = mul(Fr(1, 2), A)
    vol = Fr(0)
    for X in range(o.F):
        c = o.ocp[X]
        for i in range(1, len(c)-1):
            vol += det3v(c[0], c[i], c[i+1])
    o.vol_div = vol / 6
    return o.vol_div

# ---------------------------------------------------------------- 3. method A: exact triangle tests
def ear_clip(c2):
    n = len(c2)
    s = sgn(sum(orient2((0, 0), c2[i], c2[(i+1) % n]) for i in range(n)))
    idx = list(range(n)); tris = []
    while len(idx) > 3:
        m = len(idx); done = False
        for k in range(m):
            a, b, cc = idx[k-1], idx[k], idx[(k+1) % m]
            if s * orient2(c2[a], c2[b], c2[cc]) <= 0:
                continue
            blocked = False
            for q in idx:
                if q in (a, b, cc):
                    continue
                p = c2[q]
                o1 = s*orient2(c2[a], c2[b], p); o2 = s*orient2(c2[b], c2[cc], p); o3 = s*orient2(c2[cc], c2[a], p)
                if o1 >= 0 and o2 >= 0 and o3 >= 0:
                    blocked = True; break
            if not blocked:
                tris.append((a, b, cc)); idx.pop(k); done = True; break
        if not done:
            raise RuntimeError('ear clipping failed')
    tris.append(tuple(idx))
    return tris, s

def clip_convex2(subject, clipper):
    out = list(subject); m = len(clipper)
    if orient2(*clipper[:3]) < 0:
        clipper = clipper[::-1]
    for i in range(m):
        a, b = clipper[i], clipper[(i+1) % m]
        inp = out; out = []
        if not inp:
            break
        for j in range(len(inp)):
            P, Q = inp[j], inp[(j+1) % len(inp)]
            sP, sQ = orient2(a, b, P), orient2(a, b, Q)
            if sP >= 0:
                out.append(P)
            if sP * sQ < 0:
                t = sP / (sP - sQ)
                out.append((P[0] + t*(Q[0]-P[0]), P[1] + t*(Q[1]-P[1])))
    return out

def tri_plane_section(tp, o, m):
    s = [o.h(m, p) for p in tp]
    out = [tp[i] for i in range(3) if s[i] == 0]
    for i in range(3):
        j = (i+1) % 3
        if s[i]*s[j] < 0:
            t = s[i] / (s[i]-s[j])
            out.append(add(tp[i], mul(t, sub(tp[j], tp[i]))))
    return out

def method_A(o):
    F = o.F; ok = True
    o.tris = {}
    for X in range(F):
        tris, s = ear_clip(o.c2[X])
        c2 = o.c2[X]; n = len(c2)
        area = sum(orient2((0, 0), c2[i], c2[(i+1) % n]) for i in range(n))
        tarea = sum(orient2(c2[a], c2[b], c2[cc]) for a, b, cc in tris)
        assert tarea == area and len(tris) == n-2 and all(s*orient2(c2[a], c2[b], c2[cc]) > 0 for a, b, cc in tris)
        o.tris[X] = tris
    ntri = sum(len(t) for t in o.tris.values())
    # same-face pairs (2D)
    same_bad = []
    for X in range(F):
        c2 = o.c2[X]; tl = o.tris[X]
        for t1, t2 in itertools.combinations(tl, 2):
            S = set(t1) & set(t2)
            Q = clip_convex2([c2[i] for i in t1], [c2[i] for i in t2])
            Sp = [c2[i] for i in S]
            for q in Q:
                if len(S) == 0:
                    good = False
                elif len(S) == 1:
                    good = (q == Sp[0])
                else:
                    good = orient2(Sp[0], Sp[1], q) == 0 and on_seg2(Sp[0], Sp[1], q)
                if not good:
                    same_bad.append((X, t1, t2)); break
    ok &= o.rec(not same_bad, 'A', f'{ntri} triangles; same-face triangle pairs meeting outside shared corners/diagonal: {len(same_bad)}')
    # different faces
    edges_by_pair = {}
    for key, hl in o.comb['edges']:
        p = tuple(sorted(key[0]))
        T1, T2 = tuple(key[1])
        edges_by_pair.setdefault(p, []).append((o.vpt[T1], o.vpt[T2]))
    bad = []; cover_fail = []; npairs = 0
    for X, Y in itertools.combinations(range(F), 2):
        u = cross(o.P[X][0], o.P[Y][0])
        k = max(range(3), key=lambda i: abs(u[i]))
        allowed = sorted((min(a[k], b[k]), max(a[k], b[k])) for a, b in edges_by_pair.get((X, Y), []))
        secX = []
        for t in o.tris[X]:
            tp = [o.cpts[X][i] for i in t]
            sec = tri_plane_section(tp, o, Y)
            if sec:
                secX.append((min(p[k] for p in sec), max(p[k] for p in sec)))
        secY = []
        for t in o.tris[Y]:
            tp = [o.cpts[Y][i] for i in t]
            sec = tri_plane_section(tp, o, X)
            if sec:
                secY.append((min(p[k] for p in sec), max(p[k] for p in sec)))
        got = []
        for a1, b1 in secX:
            for a2, b2 in secY:
                npairs += 1
                lo, hi = max(a1, a2), min(b1, b2)
                if lo > hi:
                    continue
                got.append((lo, hi))
                if not any(a <= lo and hi <= b for a, b in allowed):
                    bad.append(((X, Y), float(lo), float(hi), 'point' if lo == hi else 'segment'))
        # coverage: union of contacts must equal union of allowed edges
        got.sort(); merged = []
        for lo, hi in got:
            if merged and lo <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], hi)
            else:
                merged.append([lo, hi])
        for a, b in allowed:
            if not any(m0 <= a and b <= m1 for m0, m1 in merged):
                cover_fail.append((X, Y))
    o.rec(True, 'A', f'triangle pairs from different faces whose planes meet the other triangle: {npairs}')
    ok &= o.rec(not bad, 'A', f'forbidden contacts between different faces (crossing or touching): {len(bad)} {bad[:4]}')
    ok &= o.rec(not cover_fail, 'A', f'self-check: every shared edge recovered as a face-face contact: {not cover_fail} {cover_fail[:4]}')
    return ok

# ---------------------------------------------------------------- 4. method B: arrangement cells, winding numbers, volume, Euler
def sv(o, x):
    return tuple(sgn(o.h(m, x)) for m in range(o.F))

def small_delta(o, v, zeroset, dvec):
    """delta>0 such that v + delta*dvec keeps the signs of all planes not in zeroset"""
    best = None
    for m in range(o.F):
        if m in zeroset:
            continue
        hv = o.h(m, v); g = dot(o.P[m][0], dvec)
        assert hv != 0
        if g != 0:
            r = abs(hv) / abs(g)
            best = r if best is None else min(best, r)
    if best is None:
        return Fr(1)
    d = Fr(1)
    while d >= best:
        d /= 2
    return d / 2

def winding(o, q, rng):
    for attempt in range(50):
        d = (Fr(rng.randint(-997, 997)), Fr(rng.randint(-997, 997)), Fr(rng.randint(-997, 997)))
        if d == (0, 0, 0):
            continue
        w = 0; degenerate = False
        for X in range(o.F):
            n, dd = o.P[X]
            nd = dot(n, d)
            hq = o.h(X, q)
            if nd == 0:
                if hq == 0:
                    degenerate = True; break
                continue
            t = -hq / nd
            if t <= 0:
                if t == 0:
                    degenerate = True; break
                continue
            p = add(q, mul(t, d))
            r = point_in_poly2(to2(p, o.axis[X]), o.c2[X])
            if r == 'boundary':
                degenerate = True; break
            if r == 'in':
                w += sgn(dot(o.Avec[X], d))
        if not degenerate:
            return w
    raise RuntimeError('no generic ray found')

def method_B(o, seed=1):
    F = o.F; ok = True; rng = random.Random(seed)
    trip = [t for t in itertools.combinations(range(F), 3) if t not in o.dep3]   # finite triple points
    T = len(trip)
    tp = {t: o.meet(*t) for t in trip}
    # cells from octants at every finite triple point (every cell closure is pointed, so has such a vertex)
    cells = {}
    for t, v in tp.items():
        for s in itertools.product((1, -1), repeat=3):
            dv = o.solve_dir(*t, s)
            de = small_delta(o, v, t, dv)
            q = add(v, mul(de, dv))
            sig = sv(o, q)
            assert all(sig[t[i]] == s[i] for i in range(3)) and 0 not in sig
            cells.setdefault(sig, q)
    # unbounded cell <=> its recession cone {u: s_m n_m.u >= 0} contains an extreme ray +-(n_i x n_j)
    rays = []
    for i, j in itertools.combinations(range(F), 2):
        u0 = cross(o.P[i][0], o.P[j][0])
        rays += [u0, mul(-1, u0)]
    ray_s = [tuple(sgn(dot(o.P[m][0], u)) for m in range(F)) for u in rays]
    unb = set(s for s in cells if any(all(s[m]*rs[m] >= 0 for m in range(F)) for rs in ray_s))
    # expected number of unbounded cells = regions of the great-circle arrangement of the normals
    def normline(u):
        k = next(i for i in range(3) if u[i] != 0); return tuple(x / u[k] for x in u)
    lines_all = set(); per_plane_lines = {m: set() for m in range(F)}
    for i, j in itertools.combinations(range(F), 2):
        ln = normline(cross(o.P[i][0], o.P[j][0])); lines_all.add(ln)
    for m in range(F):
        for ln in lines_all:
            if dot(o.P[m][0], ln) == 0:
                per_plane_lines[m].add(ln)
    Vs = 2*len(lines_all); Es = sum(2*len(per_plane_lines[m]) for m in range(F)); expect_unb = 2 - Vs + Es
    n_cells = len(cells); n_unb = len(unb)
    expect_cells = 1 + F + math.comb(F, 2) + T
    # recession cone full-dimensional <=> sum of its candidate extreme rays satisfies all inequalities strictly
    full = 0
    for s in unb:
        usum = (Fr(0), Fr(0), Fr(0))
        for u, rs in zip(rays, ray_s):
            if all(s[m]*rs[m] >= 0 for m in range(F)):
                usum = add(usum, u)
        if all(s[m]*dot(o.P[m][0], usum) > 0 for m in range(F)):
            full += 1
    ok &= o.rec(n_cells == expect_cells and full == expect_unb, 'B',
                f'finite triple points {T}; arrangement cells {n_cells} (formula 1+n+C(n,2)+T = {expect_cells}); unbounded {n_unb}, '
                f'of which with full-dimensional recession cone {full} (regions of the normals\' great-circle arrangement: {expect_unb}), '
                f'lower-dimensional {n_unb-full}; bounded {n_cells-n_unb} (each checked closed below)')
    # winding numbers
    W = {s: winding(o, q, rng) for s, q in cells.items()}
    vals_b = sorted(set(W[s] for s in cells if s not in unb))
    vals_u = sorted(set(W[s] for s in unb))
    sgnv = sgn(o.vol_div)
    good_vals = set([0, sgnv])
    okw = set(vals_u) <= {0} and set(vals_b) <= good_vals
    ok &= o.rec(okw, 'B', f'winding numbers: unbounded cells {vals_u}, bounded cells {vals_b} (embedded needs {{0,{sgnv}}}); '
                f'cells inside: {sum(1 for s in cells if W[s] != 0)}')
    # exact volumes of bounded cells
    H = {t: tuple(sgn(o.h(m, tp[t])) for m in range(F)) for t in trip}
    vol_sum = Fr(0); vol_in = Fr(0); vol_all = Fr(0)
    for s, q in cells.items():
        if s in unb:
            continue
        verts = [t for t in trip if all(H[t][m] == s[m] for m in range(F) if m not in t)]
        vcell = Fr(0); nfac = 0; fedges = {}
        for m in range(F):
            fv = [tp[t] for t in verts if m in t]
            if len(fv) < 3:
                continue
            nfac += 1
            k = proj_axis(o.P[m][0])
            f2 = [to2(p, k) for p in fv]
            cx = sum(p[0] for p in f2) / len(f2); cy = sum(p[1] for p in f2) / len(f2)
            def half(w): return 0 if (w[1] > 0 or (w[1] == 0 and w[0] > 0)) else 1
            def cmpf(i1, i2):
                w1 = (f2[i1][0]-cx, f2[i1][1]-cy); w2 = (f2[i2][0]-cx, f2[i2][1]-cy)
                h1, h2 = half(w1), half(w2)
                if h1 != h2: return h1 - h2
                cr = w1[0]*w2[1] - w1[1]*w2[0]
                return -1 if cr > 0 else (1 if cr < 0 else 0)
            order = sorted(range(len(fv)), key=cmp_to_key(cmpf))
            dets = [det3v(sub(fv[order[0]], q), sub(fv[order[i]], q), sub(fv[order[i+1]], q)) for i in range(1, len(order)-1)]
            assert all(d != 0 for d in dets) and len(set(sgn(d) for d in dets)) == 1, 'facet ordering/interior point failure'
            vcell += sum(abs(d) for d in dets) / 6
            fvt = [t for t in verts if m in t]
            for r_ in range(len(order)):
                ekey = frozenset((fvt[order[r_]], fvt[order[(r_+1) % len(order)]]))
                fedges[ekey] = fedges.get(ekey, 0) + 1
        assert nfac >= 4 and vcell > 0
        assert all(c_ == 2 for c_ in fedges.values()), 'bounded cell polytope not closed'
        vol_all += vcell
        vol_sum += W[s] * vcell
        if W[s] != 0:
            vol_in += vcell
    okv = (vol_sum == o.vol_div) and (abs(vol_in) == abs(o.vol_div))
    ok &= o.rec(okv, 'B', f'volume: divergence theorem {float(o.vol_div):.9g} (exact {o.vol_div}); sum of w*vol(cell) {float(vol_sum):.9g}; '
                f'volume of inside cells {float(vol_in):.9g}; equal exactly: {okv}; bounded part of arrangement {float(vol_all):.6g}')
    # Euler characteristic of the solid S and of its boundary, from the arrangement face lattice
    inside = {s: (W[s] != 0) for s in cells}
    def status(tau):
        Z = [m for m in range(F) if tau[m] == 0]
        st = []
        for fill in itertools.product((1, -1), repeat=len(Z)):
            t = list(tau)
            for m, f in zip(Z, fill):
                t[m] = f
            t = tuple(t)
            assert t in cells, 'incident cell missing (arrangement not simple?)'
            st.append(inside[t])
        return any(st), any(st) and not all(st)
    # vertices
    vS = vB = 0; vtx_tau = {}
    for t in trip:
        tau = H[t]; vtx_tau[t] = tau
        a, b = status(tau); vS += a; vB += b
    # edges: pieces of each line
    eS = eB = 0; n_edges = 0
    for i, j in itertools.combinations(range(F), 2):
        u = cross(o.P[i][0], o.P[j][0])
        ps = sorted((tp[tuple(sorted((i, j, m)))] for m in range(F) if m not in (i, j) and tuple(sorted((i, j, m))) in tp), key=lambda p: dot(p, u))
        samples = [sub(ps[0], u), add(ps[-1], u)] + [mul(Fr(1, 2), add(ps[r], ps[r+1])) for r in range(len(ps)-1)]
        for x in samples:
            tau = sv(o, x)
            assert tau[i] == 0 and tau[j] == 0 and sum(1 for z in tau if z == 0) == 2
            n_edges += 1
            a, b = status(tau); eS += a; eB += b
    # 2-faces: quadrants at every vertex of every plane's line arrangement
    faces2 = {}
    for t in trip:
        v = tp[t]
        for pos in range(3):
            for s1, s2 in itertools.product((1, -1), repeat=2):
                s = [0, 0, 0]; others = [r for r in range(3) if r != pos]
                s[others[0]] = s1; s[others[1]] = s2
                dv = o.solve_dir(*t, s)
                de = small_delta(o, v, t, dv)
                x = add(v, mul(de, dv))
                tau = sv(o, x)
                assert sum(1 for z in tau if z == 0) == 1 and tau[t[pos]] == 0
                faces2.setdefault(tau, (t[pos], x))
    per_plane = [sum(1 for tau, (m, x) in faces2.items() if m == pl) for pl in range(F)]
    expect_pp = [F + sum(1 for t in trip if pl in t) for pl in range(F)]
    fS = fB = 0; mismatch = []
    for tau, (m, x) in faces2.items():
        a, b = status(tau); fS += a; fB += b
        r = point_in_poly2(to2(x, o.axis[m]), o.c2[m])
        if r == 'boundary' or (r == 'in') != b:
            mismatch.append((m, r, b))
    cS = sum(1 for s in cells if inside[s])
    counts_ok = (n_edges == math.comb(F, 2) + 3*T) and per_plane == expect_pp and \
                (len(trip) - n_edges + len(faces2) - n_cells == -1)
    ok &= o.rec(counts_ok, 'B', f'arrangement f-vector ({len(trip)},{n_edges},{len(faces2)},{n_cells}); alternating sum {len(trip)-n_edges+len(faces2)-n_cells} (R^3 compactly supported: -1); edges expected C(n,2)+3T={math.comb(F,2)+3*T}; 2-faces per plane {per_plane} (expect n+T_i {expect_pp})')
    chiS = vS - eS + fS - cS; chiB = vB - eB + fB
    o.rec(True, 'B', f'solid S: (v,e,f,c)=({vS},{eS},{fS},{cS}) chi(S)={chiS}; boundary: (v,e,f)=({vB},{eB},{fB}) chi(dS)={chiB}')
    ok &= o.rec(not mismatch, 'B', f'2-faces of the arrangement in dS == 2-faces inside the face polygons: {not mismatch} ({len(mismatch)} mismatches)')
    # manifold check of dS at arrangement edges and vertices
    nm_edges = 0
    for i, j in itertools.combinations(range(F), 2):
        u = cross(o.P[i][0], o.P[j][0])
        ps = sorted((tp[tuple(sorted((i, j, m)))] for m in range(F) if m not in (i, j) and tuple(sorted((i, j, m))) in tp), key=lambda p: dot(p, u))
        for r in range(len(ps)-1):
            x = mul(Fr(1, 2), add(ps[r], ps[r+1])); tau = list(sv(o, x))
            a, b = status(tuple(tau))
            if not b:
                continue
            cnt = 0
            for pl, oth in ((i, j), (j, i)):
                for sg in (1, -1):
                    t2 = list(tau); t2[oth] = sg
                    cnt += status(tuple(t2))[1]
            if cnt != 2:
                nm_edges += 1
    nm_vert = 0
    for t in trip:
        tau = vtx_tau[t]
        if not status(tau)[1]:
            continue
        nodes = {}
        for a_, b_ in itertools.combinations(range(3), 2):
            c_ = 3 - a_ - b_
            for sg in (1, -1):
                t2 = list(tau); t2[t[c_]] = sg; t2 = tuple(t2)
                if status(t2)[1]:
                    nodes[t2] = []
        links_ = 0
        for pos in range(3):
            others = [r for r in range(3) if r != pos]
            for s1, s2 in itertools.product((1, -1), repeat=2):
                f2 = list(tau); f2[t[others[0]]] = s1; f2[t[others[1]]] = s2; f2 = tuple(f2)
                if not status(f2)[1]:
                    continue
                e1 = list(tau); e1[t[others[0]]] = s1; e1 = tuple(e1)   # on line (t[pos], t[others[1]])
                e2 = list(tau); e2[t[others[1]]] = s2; e2 = tuple(e2)
                for e in (e1, e2):
                    if e not in nodes:
                        nm_vert += 1; break
                    nodes[e].append(f2)
                links_ += 1
        degs = [len(v_) for v_ in nodes.values()]
        if any(d != 2 for d in degs) or len(nodes) != links_:
            nm_vert += 1; continue
        # connected single cycle
        nb = {e: set() for e in nodes}
        for e, fl in nodes.items():
            for f2 in fl:
                for e2 in nodes:
                    if e2 != e and f2 in nodes[e2]:
                        nb[e].add(e2)
        seen = set(); st = [next(iter(nodes))]
        while st:
            e = st.pop()
            if e in seen: continue
            seen.add(e); st.extend(nb[e])
        if len(seen) != len(nodes):
            nm_vert += 1
    ok &= o.rec(nm_edges == 0 and nm_vert == 0, 'B', f'dS is a 2-manifold at every arrangement edge/vertex: non-manifold edges {nm_edges}, vertices {nm_vert}')
    o.chiS, o.chiB, o.W = chiS, chiB, W
    return ok

# ---------------------------------------------------------------- 5b. non-vertex triple points inside three faces
def triple_points_in_faces(o):
    bad = []
    verts = set(o.comb['corners'].keys())
    for t in itertools.combinations(range(o.F), 3):
        if frozenset(t) in verts:
            continue
        p = o.meet(*t)
        if p is None:
            continue
        st = [point_in_poly2(to2(p, o.axis[m]), o.c2[m]) for m in t]
        if all(r != 'out' for r in st):
            bad.append((t, st))
    return o.rec(not bad, 'degen', f'non-vertex triple points lying in all three of their faces (e.g. an edge through a face): {len(bad)} {bad[:3]}')

# ---------------------------------------------------------------- 6. local vertex check
def local_vertex(o):
    """At each vertex: corner reflexness per face; >=2 reflex corners => faces overlap along an edge extension."""
    bad = []; reflex_hist = {}
    nrefl_total = 0
    for T, cl in o.comb['corners'].items():
        nref = 0
        for X, i in cl:
            c2 = o.c2[X]; n = len(c2)
            s = sgn(sum(orient2((0, 0), c2[r], c2[(r+1) % n]) for r in range(n)))
            if s * orient2(c2[i-1], c2[i], c2[(i+1) % n]) < 0:
                nref += 1
        nrefl_total += nref
        reflex_hist[nref] = reflex_hist.get(nref, 0) + 1
        if nref >= 2:
            bad.append(sorted(T))
    return o.rec(not bad, 'local', f'reflex corners per vertex histogram {dict(sorted(reflex_hist.items()))}; vertices with >=2 reflex corners: {len(bad)} {bad[:4]}')

# ---------------------------------------------------------------- symmetry
def halfturn(o):
    img = []
    for n, d in o.P:
        img.append(((-n[0], -n[1], n[2]), d))
    perm = {}
    for X, (n, d) in enumerate(img):
        for Y, (m, e) in enumerate(o.P):
            # proportional (any nonzero factor)
            v1 = list(n) + [d]; v2 = list(m) + [e]
            r = next((v2[k]/v1[k] for k in range(4) if v1[k] != 0), None)
            if r and all(v2[k] == r*v1[k] for k in range(4)):
                perm[X] = Y
    if len(perm) != o.F:
        return o.rec(False, 'sym', 'planes not mapped to planes by (x,y,z)->(-x,-y,z)')
    same = rev = True
    OL = {X: (o.L[X][::-1] if o.comb['flip'][X] else list(o.L[X])) for X in range(o.F)}   # coherently oriented links
    for X in range(o.F):
        a = [perm[y] for y in OL[X]]; b = OL[perm[X]]; n = len(b)
        if len(a) != n:
            same = rev = False; break
        rots = [b[k:]+b[:k] for k in range(n)]
        if a not in rots: same = False
        if a[::-1] not in rots: rev = False
    return o.rec(same or rev, 'sym', f'half-turn permutes planes {perm}; coherently oriented links mapped to links with same cyclic direction: {same}, all reversed: {rev}')

# ---------------------------------------------------------------- 7. margins (float)
def margins(o):
    V = {T: tuple(float(x) for x in p) for T, p in o.vpt.items()}
    pts = list(V.values())
    def dist(a, b): return math.dist(a, b)
    diam = max(dist(a, b) for a, b in itertools.combinations(pts, 2))
    emin = min(dist(V[T1], V[T2]) for key, hl in o.comb['edges'] for T1, T2 in [tuple(key[1])])
    def seg_dist(p, a, b):
        ab = [b[i]-a[i] for i in range(3)]; ap = [p[i]-a[i] for i in range(3)]
        L2 = sum(x*x for x in ab); t = max(0.0, min(1.0, sum(ab[i]*ap[i] for i in range(3))/L2))
        return dist(p, [a[i]+t*ab[i] for i in range(3)])
    vf = math.inf; vf_at = None
    for T, p in V.items():
        for X in range(o.F):
            if X in T: continue
            n, d = o.P[X]; nf = [float(x) for x in n]; nn = math.sqrt(sum(x*x for x in nf))
            hd = (sum(nf[i]*p[i] for i in range(3)) + float(d))
            foot = tuple(p[i] - hd*nf[i]/nn**2 for i in range(3))
            k = o.axis[X]
            f2 = (Fr(foot[(k+1) % 3]), Fr(foot[(k+2) % 3]))
            inside = point_in_poly2(f2, o.c2[X]) != 'out'
            c = [tuple(float(x) for x in q) for q in o.cpts[X]]
            dd = abs(hd)/nn if inside else min(seg_dist(p, c[i-1], c[i]) for i in range(len(c)))
            if dd < vf: vf, vf_at = dd, (sorted(T), X)
    # corner angles
    amin = math.inf; dev180 = math.inf
    for X in range(o.F):
        c = [tuple(float(x) for x in q) for q in o.ocp[X]]; n = len(c)
        A = [float(x) for x in o.Avec[X]]
        for i in range(n):
            u = [c[i-1][r]-c[i][r] for r in range(3)]; w = [c[(i+1) % n][r]-c[i][r] for r in range(3)]
            cu = math.acos(max(-1, min(1, sum(u[r]*w[r] for r in range(3))/math.hypot(*u)/math.hypot(*w))))
            e1 = [c[i][r]-c[i-1][r] for r in range(3)]
            cr = [e1[1]*(-w[2])*0, 0, 0]  # unused
            turn = (e1[1]*w[2]-e1[2]*w[1])*A[0] + (e1[2]*w[0]-e1[0]*w[2])*A[1] + (e1[0]*w[1]-e1[1]*w[0])*A[2]
            ang = cu if turn > 0 else 2*math.pi - cu
            amin = min(amin, ang); dev180 = min(dev180, abs(ang - math.pi))
    # dihedral angles
    thmin = math.inf; th_kind = None
    sv_ = sgn(o.vol_div)
    for key, hl in o.comb['edges']:
        X, Y = hl[0][0], hl[1][0]
        T1, T2 = tuple(key[1])
        a, b = V[T1], V[T2]
        e = [b[r]-a[r] for r in range(3)]
        def inward(F_):
            A = [sv_*float(x) for x in o.Avec[F_]]  # outward
            # direction in face plane perpendicular to e, toward face interior: test both signs with a point
            m = [A[1]*e[2]-A[2]*e[1], A[2]*e[0]-A[0]*e[2], A[0]*e[1]-A[1]*e[0]]
            nm = math.hypot(*m); m = [x/nm for x in m]
            mid = [(a[r]+b[r])/2 for r in range(3)]
            L_ = math.hypot(*e) * 1e-4
            k = o.axis[F_]
            pt = [mid[r] + L_*m[r] for r in range(3)]
            r2 = point_in_poly2((Fr(pt[(k+1) % 3]), Fr(pt[(k+2) % 3])), o.c2[F_])
            return m if r2 == 'in' else [-x for x in m]
        uX, uY = inward(X), inward(Y)
        th = math.acos(max(-1, min(1, sum(uX[r]*uY[r] for r in range(3)))))
        AX = [sv_*float(x) for x in o.Avec[X]]
        convex = sum(uY[r]*AX[r] for r in range(3)) < 0
        if th < thmin: thmin, th_kind = th, ('interior (convex edge)' if convex else 'exterior (reflex edge)', sorted((X, Y)))
    # general-position margin: distance of triple points to fourth planes
    gp = math.inf
    for t in itertools.combinations(range(o.F), 3):
        p = o.meet(*t)
        if p is None:
            continue
        for m in range(o.F):
            if m in t: continue
            n, d = o.P[m]
            dd = abs(float(o.h(m, p))) / math.sqrt(sum(float(x)**2 for x in n))
            gp = min(gp, dd)
    return dict(diam=diam, emin=emin, vf=vf, vf_at=vf_at, amin=math.degrees(amin), dev180=math.degrees(dev180),
                dihedral=math.degrees(thmin), dih_kind=th_kind, gp=gp)

# ---------------------------------------------------------------- driver
def run(planes, links, do_B=True, do_margins=True, verbose=True, seed=1):
    o = Obj(planes, links)
    res = {}
    try:
        res['comb'] = combinatorics(o)
        if res['comb'] or (hasattr(o, 'comb') and o.comb['orientable']):   # keep testing disconnected controls
            res['gp'] = general_position(o)
            res['geom'] = face_geometry(o)
            if res['geom']:
                orient_faces(o)
                res['A'] = method_A(o)
                res['tri3'] = triple_points_in_faces(o)
                res['gp'] = res['gp'] and o.on4_ok
                res['local'] = local_vertex(o)
                res['sym'] = halfturn(o)
                if do_B and res['gp']:
                    try:
                        res['B'] = method_B(o, seed)
                    except (AssertionError, RuntimeError) as ex:
                        res['B'] = o.rec(False, 'B', f'method B aborted: {ex!r}')
                if do_margins:
                    o.marg = margins(o)
    except Exception as ex:
        import traceback; traceback.print_exc()
        res['crash'] = o.rec(False, 'crash', f'checker crashed: {ex!r}')
    if verbose:
        for okk, item, msg in o.log:
            print(f"[{'ok ' if okk else 'BAD'}] {item:6s} {msg}")
        if getattr(o, 'marg', None):
            m = o.marg
            print(f"[mrg] diam {m['diam']:.6g}; shortest edge {m['emin']:.4g} (ratio {m['emin']/m['diam']:.3g}); "
                  f"min vertex-face distance {m['vf']:.4g} (ratio {m['vf']/m['diam']:.3g}) at {m['vf_at']}; "
                  f"min corner angle {m['amin']:.4g} deg; min |angle-180| {m['dev180']:.4g} deg; "
                  f"min angle between face half-planes at an edge {m['dihedral']:.4g} deg {m['dih_kind']}; "
                  f"min distance triple point to 4th plane {m['gp']:.4g} (ratio {m['gp']/m['diam']:.3g})")
    return o, res

if __name__ == '__main__':
    d = json.load(open(sys.argv[1]))
    o, res = run(d['planes'], d['links'], do_B=('--noB' not in sys.argv))
    print('SUMMARY', {k: bool(v) for k, v in res.items()})
    if 'comb' in res and hasattr(o, 'comb'):
        print('vol_div', o.vol_div if hasattr(o, 'vol_div') else None)
