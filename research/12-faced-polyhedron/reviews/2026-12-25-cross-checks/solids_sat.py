"""All solids on given planes, by a program that shares no code with the searches it checks (cross-review of 2026-12-25).  Exact signs, a SAT solver, cuts for faces in several pieces.

    python3 solids_sat.py inside FILE.json 7,8      sets of 7 and of 8 planes of a known solid that carry a solid with the same inner sides, and the pairs that cover all planes
    python3 solids_sat.py controls PART PARTS       the 40 control problems of the nine-face searches (180 solutions), about 22 s for each
    python3 solids_sat.py chance SEED SECONDS       a solid with 8 faces and three random planes: how often do they hold a solid with 7 faces over four common planes?
    python3 solids_sat.py kinds                     which solid with 8 faces is the part inside 11 faces, and which of K1 to K4 are the same planes and sides

A plane is an integer vector h in Z^4, a cell a sign vector (bit i: h_i > 0) of the arrangement in R^4, a solid a set of cells without two opposite ones.
Only the definition is used: every face is one disc with the solid on one side of its plane, every two planes share an edge, no corner where three faces meet twice, a plane at infinity misses the solid.
Needs numpy, scipy and python-sat (requirements.txt)."""
import collections, itertools, json, math, os, random, sys, time
from fractions import Fraction
from pysat.solvers import Solver
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..'); sys.path.insert(0, os.path.join(ROOT, 'experiments', 'E-261222-04-the-rule'))


def det3(a, b, c): return a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
def ray(a, b, c):
    """v with h_a v = h_b v = h_c v = 0"""
    m = [[r[j] for j in range(4)] for r in (a, b, c)]
    return tuple((-1)**k * det3(*[[r[j] for j in range(4) if j != k] for r in m]) for k in range(4))
def dot(u, v): return sum(x*y for x, y in zip(u, v))
class Arr:
    def __init__(self, H, chi=None):
        self.H, self.n = H, len(H); n = self.n; self.rays = {}; cells = set()           # chi: signs of the determinants instead of planes (then H is range(n))
        for t in itertools.combinations(range(n), 3):
            v = ray(*(H[i] for i in t)) if chi is None else (); s = 0
            for q in range(n):
                if q in t: continue
                d = dot(H[q], v) if chi is None else chi(q, *t)
                if d == 0: raise ValueError('four planes through one point')
                s |= (d > 0) << q
            full = ((1 << n) - 1) & ~sum(1 << i for i in t)
            for sg, w in ((s, v), (full ^ s, tuple(-x for x in v))):
                self.rays[t, sg] = w
                for k in range(8): cells.add(sg | sum((k >> j & 1) << t[j] for j in range(3)))
        self.cells = sorted(cells); self.id = {c: i + 1 for i, c in enumerate(self.cells)}
        assert len(cells) == 2 * sum(math.comb(n - 1, k) for k in range(4)), len(cells)
        self.walls = {p: [c for c in self.cells if not c >> p & 1 and c | 1 << p in cells] for p in range(n)}      # lower cell of the wall
        self.segs = {(p, q): [c for c in self.cells if not c >> p & 1 and not c >> q & 1 and all(c | x in cells for x in (1 << p, 1 << q, 1 << p | 1 << q))] for p, q in itertools.combinations(range(n), 2)}
def solids(H, sides=None, need=None, limit=None, bounded=True, arr=None):
    """sides: bit i set if the solid lies on the positive side of plane i (None: free).  need: pairs that must share an edge (default all)."""
    A = arr or Arr(H); n = A.n; X = A.id; top = [len(X)]
    def new(): top[0] += 1; return top[0]
    S = Solver('minisat22'); add = S.add_clause
    side = [new() for _ in range(n)]
    if sides is not None:
        for i in range(n): add([side[i] if sides >> i & 1 else -side[i]])
    else: add([side[0]])                                                             # all signs changed: the same solid
    full = (1 << n) - 1
    for c in A.cells:
        if c < full ^ c: add([-X[c], -X[full ^ c]])
    W = {}
    for p in range(n):
        for c in A.walls[p]:
            a, b = X[c], X[c | 1 << p]; w = W[p, c] = new()                          # wall in the surface
            add([-w, a, b]); add([-w, -a, -b]); add([w, -a, b]); add([w, a, -b]); add([-a, b, -side[p]]); add([a, -b, side[p]])
        add([W[p, c] for c in A.walls[p]])
    adj = {p: {c: [] for c in A.walls[p]} for p in range(n)}
    for (p, q), L in A.segs.items():
        es = []
        for c in L:
            adj[p][c].append(c | 1 << q); adj[p][c | 1 << q].append(c); adj[q][c].append(c | 1 << p); adj[q][c | 1 << p].append(c)
            e = new(); es.append(e); wp, wp2, wq, wq2 = W[p, c], W[p, c | 1 << q], W[q, c], W[q, c | 1 << p]
            # an edge: one wall of p and one wall of q; four walls at one line would be a double line
            add([-wp, -wp2, -wq, -wq2]); add([-e, wp, wp2]); add([-e, -wp, -wp2]); add([-e, wq, wq2]); add([-e, -wq, -wq2])
        if need is None or (p, q) in need: add(es)
    for (t, sg) in A.rays:                                                            # no face with two opposite sectors at a corner
        p, q, r = t
        for a, b, c in ((p, q, r), (q, p, r), (r, p, q)):
            w = [W[a, sg | (i << b) | (j << c)] for i, j in ((0, 0), (1, 1), (0, 1), (1, 0))]
            add([-w[0], -w[1], w[2], w[3]]); add([w[0], w[1], -w[2], -w[3]])
    if bounded is not False:                                                          # S lies in an open half-space: never two opposite corners
        R = {}
        for (t, sg) in A.rays:
            r = R[t, sg] = new()
            for k in range(8): add([-X[sg | sum((k >> j & 1) << t[j] for j in range(3))], r])
        for (t, sg), r in R.items():
            o = full & ~sum(1 << i for i in t) & ~sg
            if sg < o: add([-r, -R[t, o]])
    out = []
    while S.solve():
        M = S.get_model(); val = lambda v: M[v - 1] > 0; cuts = 0
        for p in range(n):
            for sgn in (True, False):
                part = {c for c in A.walls[p] if val(W[p, c]) == sgn}; comps = []; left = set(part)
                while left:
                    st = [left.pop()]; K = set(st)
                    while st:
                        for d in adj[p][st.pop()]:
                            if d in left: left.remove(d); K.add(d); st.append(d)
                    comps.append(K)
                if len(comps) > 1:
                    for K in comps:
                        bd = {d for c in K for d in adj[p][c]} - K; w = next(iter(K)); w2 = next(iter(next(o for o in comps if o is not K))); s = 1 if sgn else -1
                        add([-s * W[p, w], -s * W[p, w2]] + [s * W[p, d] for d in bd]); cuts += 1
        if cuts: continue
        sol = frozenset(c for c in A.cells if val(X[c])); g = sum(val(side[i]) << i for i in range(n))
        add([-X[c] if c in sol else X[c] for c in A.cells])
        if not bounded or finite(A, sol): out.append((g, sol))
        if limit and len(out) >= limit: break
    S.delete(); return out
def finite(A, sol):
    """is there a plane at infinity: w with w v > 0 for all corners of solid cells?"""
    import numpy as np
    from scipy.optimize import linprog
    R = [w for (t, sg), w in A.rays.items() if any(sg | sum((k >> j & 1) << t[j] for j in range(3)) in sol for k in range(8))]
    V = np.array([[x / max(map(abs, r)) for x in r] for r in R], float); V /= np.linalg.norm(V, axis=1)[:, None]
    r = linprog([0, 0, 0, 0, -1], A_ub=np.hstack([-V, np.ones((len(V), 1))]), b_ub=np.zeros(len(V)), bounds=[(-1, 1)] * 4 + [(None, 1)])
    return r.status == 0 and r.x[4] > 1e-12
def on_lines(A, sol):
    """The same for signs without planes, necessary only: on every line the corners of solid cells fit into one half of the circle of corners."""
    m = 2 * (A.n - 2)
    for (p, q), L in A.segs.items():
        G = set(L); c = L[0]; last = None; near = []
        for _ in range(m):
            r = next(r for r in range(A.n) if r not in (p, q, last) and c ^ 1 << r in G); t = tuple(sorted((p, q, r))); sg = c & ~(1 << r)
            near.append(any(sg | sum((k >> j & 1) << t[j] for j in range(3)) in sol for k in range(8))); c ^= 1 << r; last = r
        if all(any(near[(i + j) % m] for j in range(m // 2)) for i in range(m)): return False
    return True


def inner(A, C):
    """bit i: the solid lies on the positive side of plane i"""
    C = set(C); C = C if C <= set(A.cells) else {(1 << A.n) - 1 ^ c for c in C}; g = 0
    for p in range(A.n):
        s = {c >> p & 1 for c in C if c ^ 1 << p in A.id and c ^ 1 << p not in C}; assert len(s) == 1; g |= s.pop() << p
    return g


def sides_from_links(H, L):
    """the same from the corners of the faces: a ray from an inner point of a face crosses the surface an odd number of times on the inner side"""
    def point(a, b, c): v = ray(H[a], H[b], H[c]); return tuple(Fraction(x, v[3]) for x in v[:3])
    poly = [[point(p, l[i], l[(i + 1) % len(l)]) for i in range(len(l))] for p, l in enumerate(L)]; R = random.Random(3); g = 0
    def inside(P, q, nv):
        k = max(range(3), key=lambda i: abs(nv[i])); i, j = [x for x in range(3) if x != k]; r = False
        for a, b in zip(P, P[1:] + P[:1]):
            if (a[j] > q[j]) != (b[j] > q[j]) and q[i] < a[i] + (q[j] - a[j]) * (b[i] - a[i]) / (b[j] - a[j]): r = not r
        return r
    for p in range(len(H)):
        d = H[p][:3]; q = None
        while q is None or not inside(poly[p], q, d):
            a, b, c = R.sample(poly[p], 3); u, v = Fraction(R.randint(1, 98), 100), Fraction(R.randint(1, 98), 100); q = tuple(x + u * (y - x) + v * (z - x) for x, y, z in zip(a, b, c)) if u + v < 1 else None
        k = 0
        for r in range(len(H)):
            den = sum(x * y for x, y in zip(H[r][:3], d))
            if r == p or den == 0: continue
            t = -(sum(x * y for x, y in zip(H[r][:3], q)) + H[r][3]) / Fraction(den); k += t > 0 and inside(poly[r], tuple(x + t * y for x, y in zip(q, d)), H[r][:3])
        g |= (k & 1) << p
    return g


def witness(name):
    J = json.load(open(name)); H = [tuple(int(x) for x in p) for p in J['planes']]
    return H, inner(Arr(H), J['cells']) if 'cells' in J else sides_from_links(H, [J['links'][str(i)] for i in range(len(H))] if isinstance(J['links'], dict) else J['links'])


def part(H, g, s): return [H[i] for i in s], sum((g >> i & 1) << j for j, i in enumerate(s))


def inside_solids(name, ks):
    H, g = witness(name); n = len(H); al = []
    for k in ks:
        F = [s for s in itertools.combinations(range(n), k) if solids(*part(H, g, s), limit=1)]; al += F; print('%d planes: %d of %d sets carry a solid with the same sides' % (k, len(F), math.comb(n, k)), F[:6], flush=True)
    print('pairs that cover all planes:', dict(collections.Counter('%d and %d over %d' % (len(a), len(b), len(set(a) & set(b))) for a, b in itertools.combinations(al, 2) if len(set(a) | set(b)) == n)))


def controls(part_, parts):
    Q4 = {q: i for i, q in enumerate(itertools.combinations(range(9), 4))}; PQ = list(itertools.combinations(range(9), 2)); right = 0; k = 0
    for i, l in enumerate(open(os.path.join(ROOT, 'experiments/E-261223-10-all-arrangements-of-nine-planes/controls.txt'))):
        if i % parts != part_: continue
        s, op, _, want = l.split()
        def chi(*q): o = sorted(range(4), key=lambda i: q[i]); odd = sum(o[i] > o[j] for i in range(4) for j in range(i + 1, 4)) & 1; return 1 if (s[Q4[tuple(q[i] for i in o)]] == '+') != bool(odd) else -1
        A = Arr(range(9), chi); need = {p for j, p in enumerate(PQ) if not int(op) >> j & 1}; r = [x for g in range(256, 512) for _, x in solids(range(9), sides=g, need=need, bounded=None, arr=A)]; ok = sum(on_lines(A, x) for x in r)      # the last plane positive: all signs changed is the same solid
        k += 1; right += ok == int(want); print('problem %d: wanted %s, found %d (%d before infinity)' % (i, want, ok, len(r)), flush=True)
    print('%d of %d right' % (right, k))


def chance(seed, seconds):
    H, g = witness(os.path.join(ROOT, 'witnesses/s1_11_genus8.json')); R = random.Random(seed); t = time.time(); k = c = 0
    while time.time() - t < seconds:
        P = H[2:10] + [tuple(R.randint(-9, 9) for _ in range(4)) for _ in range(3)]; w = g >> 2 & 255 | R.randrange(8) << 8
        try: Arr(P)
        except (ValueError, AssertionError): continue
        k += 1; c += any(solids(*part(P, w, four + (8, 9, 10)), limit=1) for four in itertools.combinations(range(8), 4))
    print('%d sets of three random planes, %d hold a solid with 7 faces over four common planes' % (k, c))


def same(P, Q):
    """planes turned inwards: the same signs of all determinants, up to names and one common sign"""
    n = len(P); T = [{q: dot(X[q[0]], ray(*(X[i] for i in q[1:]))) > 0 for q in itertools.combinations(range(n), 4)} for X in (P, Q)]
    def val(q): o = sorted(range(4), key=lambda i: q[i]); return T[1][tuple(q[i] for i in o)] ^ bool(sum(o[i] > o[j] for i in range(4) for j in range(i + 1, 4)) & 1)
    def grow(m, flip): return len(m) == n or any(all(T[0][t + (len(m),)] ^ flip == val(tuple(m[i] for i in t) + (x,)) for t in itertools.combinations(range(len(m)), 3)) and grow(m + [x], flip) for x in range(n) if x not in m)
    return grow([], False) or grow([], True)


def kinds():
    import rule
    turned = lambda H, g: [h if g >> i & 1 else tuple(-x for x in h) for i, h in enumerate(H)]; K = {}
    for l in open(os.path.join(HERE, '../2026-12-25-blocks/solids-8.txt')):
        a = l.split('|'); w = a[0].split(); K['K%d' % (len(K) + 1)] = turned([tuple(Fraction(float(x)).limit_denominator(10 ** 9) for x in y.split(',')) for y in w[1:9]], 255 ^ int(a[3].split()[0]))
    H, g = witness(os.path.join(ROOT, 'witnesses/s1_11_genus8.json')); B = rule.build((2, 2, 2, 2)); E = [tuple(int(Fraction(x) * math.lcm(*(Fraction(y).denominator for y in p))) for x in p) for p in B['planes']]; Z = json.load(open(os.path.join(ROOT, 'literature/mizhaev2026-planes.json')))['planes_abcd_zero_form']; Z = [tuple(int(x) for x in p) for p in Z]
    for name, P in (('part with 8 faces inside 11', turned(H, g)[2:10]), ('even rule with 8 faces', turned(E, inner(Arr(E), B['cells']))), ('Mizhaev', turned(Z, solids(Z, limit=1)[0][0]))): print(name + ':', ', '.join(k for k in K if same(P, K[k])))


if __name__ == '__main__':
    a = sys.argv; {'inside': lambda: inside_solids(a[2], map(int, a[3].split(','))), 'controls': lambda: controls(int(a[2]), int(a[3])), 'chance': lambda: chance(int(a[2]), float(a[3])), 'kinds': kinds}[a[1]]()
