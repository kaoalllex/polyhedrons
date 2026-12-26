"""Write the integer certificates that Lean checks (PairwiseAdjacentFaces/Checker.lean) for known solids.
Nothing here has to be trusted: a wrong certificate is refused by Lean.
usage: python3 generate.py            rewrites Data.lean and WrongData.lean in PairwiseAdjacentFaces (half a minute)"""
import itertools, json, os, random
from fractions import Fraction
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
dot = lambda h, p: sum(a * b for a, b in zip(h, p))
add = lambda p, q: tuple(a + b for a, b in zip(p, q))
neg = lambda p: tuple(-a for a in p)
cross = lambda h, g: (h[1] * g[2] - h[2] * g[1], h[2] * g[0] - h[0] * g[2], h[0] * g[1] - h[1] * g[0], 0)


def prim(p):
    g = gcd(*p) * (-1 if p[3] < 0 else 1)
    return tuple(a // g for a in p)


def meet(a, b, c):
    """The plane through three points, or the point on three planes."""
    m = lambda i: [[v[j] for j in range(4) if j != i] for v in (a, b, c)]
    d = lambda t: (t[0][0] * (t[1][1] * t[2][2] - t[1][2] * t[2][1]) - t[0][1] * (t[1][0] * t[2][2] - t[1][2] * t[2][0])
                   + t[0][2] * (t[1][0] * t[2][1] - t[1][1] * t[2][0]))
    return (d(m(0)), -d(m(1)), d(m(2)), -d(m(3)))


def join(h, X, Y):
    c, e = cross(h, X), cross(h, Y)
    return tuple(c[i] * Y[3] - e[i] * X[3] for i in range(3)) + (dot(X[:3], e[:3]),)


def sep_closed(h, a, b, c, d):
    a, b, c, d = (dot(h, v) for v in (a, b, c, d))
    return (a >= 0 and b >= 0 and c < 0 and d < 0) or (a <= 0 and b <= 0 and c > 0 and d > 0) or \
        (a > 0 and b > 0 and c <= 0 and d <= 0) or (a < 0 and b < 0 and c >= 0 and d >= 0)


def sep_open(h, A, B, C, D):
    a, b, c, d = (dot(h, v) for v in (A, B, C, D))
    return sep_closed(h, A, B, C, D) or (a >= 0 and b >= 0 and a + b > 0 and c <= 0 and d <= 0) or \
        (a <= 0 and b <= 0 and a + b < 0 and c >= 0 and d >= 0)


class Solid:
    def __init__(self, planes, corners, more=()):
        self.H, self.C, self.n, self.K = planes, corners, len(planes), planes + list(more)
        self.E = [list(zip(c, c[1:] + c[:1])) for c in corners]
        self.near = {}
        self.by = [[[h for h in self.K if dot(h, u) == 0 == dot(h, v) and h != self.H[i]] for u, v in e] for i, e in enumerate(self.E)]

    def seg_free(self, i, X, Y):
        j = join(self.H[i], X, Y)      # this plane or the one through the edge will do, unless the two segments lie on one line
        return all(sep_closed(j, X, Y, u, v) or any(sep_closed(h, X, Y, u, v) for h in hs)
                   or (dot(j, u) == 0 == dot(j, v) and any(sep_closed(h, X, Y, u, v) for h in self.K))
                   for (u, v), hs in zip(self.E[i], self.by[i]))

    def cell_free(self, i, X, Y):
        return all(any(sep_open(h, X, Y, u, v) for h in self.K) for u, v in self.E[i])

    def rays(self, i):
        """Short directions in plane i."""
        out = {tuple(a // gcd(*d) for a in d) for m in range(self.n) if m != i for d in [cross(self.H[i], self.H[m])] if any(d)}
        base = list(out)
        for a, b in itertools.combinations(base, 2):
            for s in (1, -1):
                d = tuple(x + s * y for x, y in zip(a, b))
                if any(d): out.add(tuple(x // gcd(*d) for x in d))
        out |= {neg(d) for d in out}
        return sorted(out, key=lambda d: (sum(map(abs, d)), d))

    def free_points(self, i, more):
        """Points of plane i that see infinity, with the direction, then further points by breadth;
        with `more` also the middle between any two corners, for narrow pockets."""
        if (i, more) not in self.near:
            rnd, pts = random.Random(i), set()
            while len(pts) < 400:
                w = [rnd.randint(-3, 6) for _ in range(3)]; q = rnd.sample(self.C[i], 3)
                k = [Fraction(a, v[3]) for a, v in zip(w, q)]
                if sum(w) <= 0: continue
                den = 1
                for f in k: den = den * f.denominator // gcd(den, f.denominator)
                pts.add(prim(tuple(sum(int(f * den) * v[c] for f, v in zip(k, q)) for c in range(4))))
            if more:
                pts |= {prim(tuple(a * q[3] + b * p[3] for a, b in zip(p[:3], q[:3])) + (2 * p[3] * q[3],))
                        for p, q in itertools.combinations(self.C[i], 2)}
            pts = sorted(pts, key=lambda p: (max(map(abs, p)), p)); D = self.rays(i); path = {}
            for p in pts:
                d = next((d for d in D if self.seg_free(i, p, d)), None)
                if d: path[p] = [d]
            layer = list(path)
            while layer:
                new = {}
                for p in pts:
                    if p not in path:
                        q = next((q for q in layer if self.seg_free(i, p, q)), None)
                        if q: new[p] = [q] + path[q]
                path.update(new); layer = list(new)
            self.near[i, more] = sorted(path.items(), key=lambda t: len(t[1]))
        return self.near[i, more]

    def escape(self, i, A, B, more=False):
        if not self.cell_free(i, A, B): return None
        X = add(A, B)
        if X[3] <= 0: return None
        for d in self.rays(i):
            if self.seg_free(i, X, d): return [d]
        for p, path in self.free_points(i, more):
            if self.seg_free(i, X, p): return [p] + path
        return None

    def label(self, i, j, A, B):
        for u, v in self.E[i]:
            if ((u, v) in self.E[j] or (v, u) in self.E[j]) and A in (u, v) and B in (u, v): return '.common'
        a = self.escape(i, A, B)
        b = self.escape(j, A, B) if a is None or len(a) > 1 else None
        if a is None and b is None: a = self.escape(i, A, B, True); b = None if a else self.escape(j, A, B, True)
        if a is None and b is None: raise SystemExit('no reason for faces %d %d between %s and %s' % (i, j, A, B))
        return '.first ' + show(a) if b is None or (a is not None and len(a) <= len(b)) else '.second ' + show(b)

    def cover(self, i, j):
        D = cross(self.H[i], self.H[j]); P = set()
        for x, y in ((i, j), (j, i)):
            for u, v in self.E[x]:
                a, b = dot(self.H[y], u), dot(self.H[y], v)
                if a == 0: P.add(u)
                if b == 0: P.add(v)
                if a * b < 0: P.add(prim(tuple(abs(b) * p + abs(a) * q for p, q in zip(u, v))))
        if not P: P.add(next(prim(p) for p in (meet(self.H[i], self.H[j], h) for h in self.K) if p[3]))
        P = sorted(P, key=lambda p: Fraction(dot(D, p), p[3]))
        ends = P[1:] + [D]
        return '(%s, [%s])' % (self.label(i, j, P[0], neg(D)), ',\n      '.join(
            '⟨%s, %s, %s⟩' % (vec(p), self.label(i, j, p, p), self.label(i, j, p, q)) for p, q in zip(P, ends)))


vec = lambda p: '⟨%d, %d, %d, %d⟩' % tuple(p)
show = lambda ps: '[%s]' % ', '.join(map(vec, ps))


def from_points(V, F, more=()):
    V = [tuple(Fraction(str(x)) for x in v) for v in V]; P = []
    for v in V:
        d = 1
        for x in v: d = d * x.denominator // gcd(d, x.denominator)
        P.append(prim(tuple(int(x * d) for x in v) + (d,)))
    corners = [[P[k] for k in f] for f in F]
    return Solid([prim_plane(meet(*c[:3])) for c in corners], corners, more)


def prim_plane(h):
    g = gcd(*h)
    return tuple(a // g for a in h)


def from_witness(name):
    d = json.load(open(os.path.join(HERE, '..', 'witnesses', name))); H = [tuple(h) for h in d['planes']]
    L = [d['links'][str(i)] for i in range(len(H))]
    return Solid(H, [[prim(meet(H[i], H[l[k - 1]], H[l[k]])) for k in range(len(l))] for i, l in enumerate(L)])


# Szilassi's polyhedron with the coordinates of the viewer (index.html), as in verification/test_szilassi.py
SZ_V = [[-1.2, 0, 1.2], [1.2, 0, 1.2], [0, -1.26, -1.2], [0, 1.26, -1.2], [0.2, -0.5, -0.8], [-0.2, 0.5, -0.8],
        [-0.375, -0.375, -0.3], [0.375, 0.375, -0.3], [0.45, -0.25, 0.2], [-0.45, 0.25, 0.2], [-0.7, 0, 0.2],
        [0.7, 0, 0.2], [-0.7, -0.25, 0.2], [0.7, 0.25, 0.2]]
SZ_F = [[9, 7, 5, 2, 1, 13], [10, 8, 6, 1, 2, 14], [7, 8, 10, 11, 3, 5], [8, 7, 9, 12, 4, 6], [6, 4, 3, 11, 13, 1],
        [9, 12, 14, 10, 11, 13], [3, 5, 2, 14, 12, 4]]
SOLIDS = {
    'tetrahedron': ('The tetrahedron.', lambda: from_points([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]],
                                                            [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]])),
    'szilassi': ("Szilassi's polyhedron, 7 faces, genus 1.",
                 lambda: from_points(SZ_V, [[k - 1 for k in f] for f in SZ_F])),
    'ten': ('The solid with 10 faces and genus 6, `witnesses/s1_10_genus6_polished.json`.',
            lambda: from_witness('s1_10_genus6_polished.json')),
    'eleven': ('The solid with 11 faces and genus 8, `witnesses/s1_11_genus8_polished.json`.',
               lambda: from_witness('s1_11_genus8_polished.json')),
    'twelve': ('The solid with 12 faces and genus 8, `witnesses/s1_12_genus8_polished.json`.',
               lambda: from_witness('s1_12_genus8_polished.json')),
}
A = (0, 0), (4, 0), (0, 4), (1, 1)      # the corners and the centre of a triangle, all pairs joined by straight lines
Q = Fraction(1, 4)
WRONG = {       # name: (text, solid, with a certificate for `embedded`)
    'prism': ('A triangular prism with a slanted top: a closed polyhedron, but its top and bottom share no edge.',
              lambda: from_points([[0, 0, 0], [2, 0, 0], [0, 2, 0], [0, 0, 1], [2, 0, 2], [0, 2, 3]],
                                  [[0, 1, 2], [3, 4, 5], [0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]]), True),
    'walls': ('Six upright walls over the six lines that join four points of the ground. Three walls meet at every upright\nedge; '
              'the other edges are free.',
              lambda: from_points([[*a, z] for z in (0, 1) for a in A], [[i, j, j + 4, i + 4] for i, j in
                                  itertools.combinations(range(4), 2)], [(0, 0, 1, 0), (0, 0, 1, -1)]), True),
    'crossing': ('Two tetrahedra that pass through each other.',
                 lambda: from_points([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1], [Q, Q, -1], [Q, Q, 5], [3, 1, 2], [1, 3, 1]],
                                     [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3], [4, 5, 6], [4, 5, 7], [4, 6, 7], [5, 6, 7]]), False),
    'pyramid': ('A pyramid over a square: four faces meet at the top.',
                lambda: from_points([[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 1]],
                                    [[0, 1, 2, 3], [0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]), False),
    'bowTie': ('One face whose contour crosses itself.',
               lambda: from_points([[0, 0, 0], [1, 1, 0], [1, 0, 0], [0, 1, 0]], [[0, 1, 2, 3]]), False),
    'straight': ('One face with a straight corner.',
                 lambda: Solid([(0, 0, 1, 0)], [[(0, 0, 0, 1), (1, 0, 0, 1), (2, 0, 0, 1), (0, 1, 0, 1)]]), False),
}


def lean(name, doc, s, cert):
    n = s.n
    out = ['/-- %s -/' % doc, 'def %s : Model %d where' % (name, n),
           '  plane i := [\n    %s].get i' % ',\n    '.join(map(vec, s.H)),
           '  helpers := [\n    %s]' % ',\n    '.join(map(vec, s.K)),
           '  corners i := [\n    %s].get i' % ',\n    '.join(map(show, s.C)),
           '  nonempty i := ⟨by revert i; decide +kernel⟩', '',
           '/-- For faces `i < j` the pieces of their common line, entry `%d i + j`. -/' % n,
           'def %sCert (i j : Fin %d) : Label × List Node :=' % (name, n), '  [']
    if not cert: return '\n'.join(out[:-4]) + '\n'
    rows = ['    %s' % s.cover(i, j) if i < j else '    (.common, [])' for i in range(n) for j in range(n)]
    return '\n'.join(out) + '\n' + ',\n'.join(rows) + '].getD (%d * i.val + j.val) (.common, [])\n' % n


def count(name, s):
    """every corner and every edge once"""
    corners = sorted({p for c in s.C for p in c})
    edges = sorted({tuple(sorted(e)) for c in s.E for e in c})
    edges = [e if any(e in c for c in s.E) else e[::-1] for e in edges]
    return '\n/-- Every corner once. -/\ndef %sCorners : List V4 := [\n    %s]\n' % (name, ',\n    '.join(map(vec, corners))) + \
        '\n/-- Every edge once. -/\ndef %sEdges : List (V4 × V4) := [\n    %s]\n' % (name, ',\n    '.join('(%s, %s)' % (vec(a), vec(b)) for a, b in edges))


def write(name, title, solids, counted=False):
    body = '\n'.join(lean(k, doc, s, cert) + (count(k, s) if counted else '') for k, (doc, f, cert) in solids.items() for s in [f()])
    open(os.path.join(HERE, 'PairwiseAdjacentFaces', name), 'w').write(
        'import PairwiseAdjacentFaces.Checker\n\n/-!\n# %s\n\nWritten by `generate.py`; not meant for reading.\n-/\n\n'
        'namespace PairwiseAdjacentFaces\n\nopen Model\n\n' % title + body + '\nend PairwiseAdjacentFaces\n')


if __name__ == '__main__':
    write('Data.lean', 'Certificates of the solids', {k: (d, f, True) for k, (d, f) in SOLIDS.items()}, counted=True)
    write('WrongData.lean', 'Objects that are not such polyhedra', WRONG)
