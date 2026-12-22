"""Exact boundary extraction for a solid given as a union of cells of a plane arrangement.
Planes are integer 4-tuples (a,b,c,d), value a x + b y + c z + d.  A solid is a function  inside(signs) -> bool
of the sign vector of a point off all planes."""
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache

def val(h, p): return h[0] * p[0] + h[1] * p[1] + h[2] * p[2] + h[3]

def solve3(h1, h2, h3):
    (a1, b1, c1, d1), (a2, b2, c2, d2), (a3, b3, c3, d3) = h1, h2, h3
    det = a1 * (b2 * c3 - b3 * c2) - b1 * (a2 * c3 - a3 * c2) + c1 * (a2 * b3 - a3 * b2)
    if det == 0: return None
    r1, r2, r3 = -d1, -d2, -d3
    x = r1 * (b2 * c3 - b3 * c2) - b1 * (r2 * c3 - r3 * c2) + c1 * (r2 * b3 - r3 * b2)
    y = a1 * (r2 * c3 - r3 * c2) - r1 * (a2 * c3 - a3 * c2) + c1 * (a2 * r3 - a3 * r2)
    z = a1 * (b2 * r3 - b3 * r2) - b1 * (a2 * r3 - a3 * r2) + r1 * (a2 * b3 - a3 * b2)
    return (F(x, det), F(y, det), F(z, det))

def cross(u, v): return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])

class Poly:
    """An embedded polyhedron given by planes and links; exact point membership by ray parity, cached by signs."""
    def __init__(self, H, links):
        self.H = [tuple(h) for h in H]; self.links = links; self.n = len(H); self.cache = {}
        self.poly = {}
        for X, L in links.items():
            m = len(L); self.poly[X] = [solve3(*[self.H[x] for x in sorted((X, L[i], L[(i + 1) % m]))]) for i in range(m)]
        self.drop = {X: max(range(3), key=lambda k: abs(self.H[X][k])) for X in range(self.n)}
        self.q2 = {X: [tuple(p[j] for j in range(3) if j != self.drop[X]) for p in self.poly[X]] for X in self.poly}
        self.dirs = [(F(3, 7), F(5, 11), F(13, 17)), (F(-7, 13), F(2, 3), F(19, 23)), (F(1, 5), F(-29, 31), F(3, 37))]
    def in_face(self, X, p):
        q = tuple(p[j] for j in range(3) if j != self.drop[X]); Q = self.q2[X]; c = False; m = len(Q)
        for i in range(m):
            a, b = Q[i], Q[(i + 1) % m]
            if (a[1] > q[1]) != (b[1] > q[1]):
                s = (b[0] - a[0]) * (q[1] - a[1]) - (q[0] - a[0]) * (b[1] - a[1])
                if s == 0: raise ZeroDivisionError
                if (s > 0) == (b[1] > a[1]): c = not c
        return c
    def inside(self, p):
        for d in self.dirs:
            try:
                par = 0
                for X in range(self.n):
                    h = self.H[X]; den = h[0] * d[0] + h[1] * d[1] + h[2] * d[2]
                    if den == 0: continue
                    t = -val(h, p) / den
                    if t > 0 and self.in_face(X, tuple(p[j] + t * d[j] for j in range(3))): par ^= 1
                return bool(par)
            except ZeroDivisionError:
                continue
        raise RuntimeError
    def signs(self, p): return tuple(1 if val(h, p) > 0 else -1 for h in self.H)

def boundary(H, inside):
    """inside(point, signs)->bool for a generic point.  Returns (segments per plane pair, faces as cycles, vertices)."""
    n = len(H); H = [tuple(h) for h in H]
    trip = {}
    for t in combinations(range(n), 3): trip[t] = solve3(*[H[i] for i in t])
    memo = {}
    def ins(p):
        s = tuple(1 if val(h, p) > 0 else -1 for h in H)
        assert all(val(h, p) != 0 for h in H)
        if s not in memo: memo[s] = inside(p, s)
        return memo[s]
    edges = {}     # (X,Y) -> list of maximal edge segments (vertex triple keys)
    for X, Y in combinations(range(n), 2):
        d = cross(H[X][:3], H[Y][:3])
        if d == (0, 0, 0): continue
        k = max(range(3), key=lambda j: abs(d[j]))
        pts = []
        for Z in range(n):
            if Z in (X, Y): continue
            p = trip[tuple(sorted((X, Y, Z)))]
            if p is not None: pts.append((p[k] / d[k], Z, p))
        pts.sort()
        assert len({t for t, _, _ in pts}) == len(pts), ('four planes concurrent', X, Y)
        # test segments between consecutive points (and the two unbounded rays)
        segs = []
        mids = [(None, 0)] 
        for a in range(-1, len(pts)):
            if a == -1: tm = pts[0][0] - 1; base = pts[0]
            elif a == len(pts) - 1: tm = pts[-1][0] + 1; base = pts[-1]
            else: tm = (pts[a][0] + pts[a + 1][0]) / 2; base = pts[a]
            m = tuple(base[2][j] + (tm - base[0]) * d[j] for j in range(3))
            # directions in the plane orthogonal to d separating the four cells
            nx, ny = H[X][:3], H[Y][:3]
            # u: along plane X into positive side of Y; v: along plane Y into positive side of X
            u = cross(d, nx); s = u[0] * ny[0] + u[1] * ny[1] + u[2] * ny[2]; u = tuple(c if s > 0 else -c for c in u)
            v = cross(d, ny); s = v[0] * nx[0] + v[1] * nx[1] + v[2] * nx[2]; v = tuple(c if s > 0 else -c for c in v)
            # small step: stay on the same side of every other plane
            eps = None
            for Z in range(n):
                if Z in (X, Y): continue
                h = H[Z]; vm = abs(val(h, m)); g = max(abs(h[0] * w[0] + h[1] * w[1] + h[2] * w[2]) for w in ((u[0] + v[0], u[1] + v[1], u[2] + v[2]), (u[0] - v[0], u[1] - v[1], u[2] - v[2])))
                if g: e = vm / (2 * g); eps = e if eps is None or e < eps else eps
            c = {}
            for su in (1, -1):
                for sv in (1, -1):
                    c[(sv, su)] = ins(tuple(m[j] + eps * (su * u[j] + sv * v[j]) for j in range(3)))   # (sign X, sign Y)
            tot = sum(c.values())
            if tot == 2 and c[(1, 1)] == c[(-1, -1)]: raise ValueError(('nonmanifold edge', X, Y))
            isedge = tot in (1, 3)
            if a in (-1, len(pts) - 1) and tot not in (0,): raise ValueError(('unbounded', X, Y, tot))
            segs.append(isedge)
        lst = []; a = 0
        while a < len(segs):
            if segs[a]:
                b = a
                while b + 1 < len(segs) and segs[b + 1]: b += 1
                lst.append((tuple(sorted((X, Y, pts[a - 1][1]))), tuple(sorted((X, Y, pts[b][1])))))
                a = b + 1
            else: a += 1
        if lst: edges[(X, Y)] = lst
    # chain the edges of every plane into cycles
    faces = {}
    for X in range(n):
        adj = {}
        for (A, B), lst in edges.items():
            if X in (A, B):
                Y = B if A == X else A
                for s, t in lst:
                    adj.setdefault(s, []).append((t, Y)); adj.setdefault(t, []).append((s, Y))
        if any(len(v) != 2 for v in adj.values()): raise ValueError(('bad vertex', X, [k for k, v in adj.items() if len(v) != 2]))
        cyc = []; seen = set()
        for s in adj:
            if s in seen: continue
            c = [s]; seen.add(s); prev = None; cur = s; lab = []
            nxt, Y = adj[s][0]
            while True:
                lab.append(Y)
                if nxt == s: break
                c.append(nxt); seen.add(nxt)
                a, b = adj[nxt]
                back, fwd = (a, b) if (a[0] == cur and a[1] == Y) else (b, a)
                cur, (nxt, Y) = nxt, fwd
            cyc.append((c, lab))
        faces[X] = cyc
    return edges, faces

def links_of(faces):
    """links as in ladder_exact: links[X][i] = neighbour across edge i, corner i between edges i and i+1."""
    if any(len(c) != 1 for c in faces.values()): return None
    return {X: list(c[0][1]) for X, c in faces.items()}
