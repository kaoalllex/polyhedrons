"""Two frames of a solid (idea I-261223-06) and formulas for more faces over the same frames.  Exact arithmetic on the recorded planes.
usage: grow.py show FILE...                          the frames of known solids: planes, place of infinity in the order, direction of every other plane relative to each frame
       grow.py make FILE BASE TYPES OUT [free]       OUT.fix (known signs) and OUT.cells (known cells) for the solver anygroup of E-261223-01
FILE: JSON with planes and cells, or LIST.txt:K (line K of a family file).  BASE: the eight frame planes of FILE in the new order; under a half-turn the new planes 2k and 2k+1 are partners.
TYPES: one item for every further plane, an old plane that lies in the same way, or two signs (direction relative to the frame of BASE[0] and to the other one; + = like the reference plane of the other frame).
The cells of the eight planes that are completely solid (empty) in FILE stay so, unless "free" is given."""
import json, sys, itertools, collections
from fractions import Fraction as Q
INF = [Q(0), Q(0), Q(0), Q(1)]
def det3(a, b, c): return a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
def det4(m): return sum((-1)**j * m[0][j] * det3(*[[r[k] for k in range(4) if k != j] for r in m[1:]]) for j in range(4))
def sg(d): return (d > 0) - (d < 0)
def read(f):
    if f.endswith('.json'): d = json.load(open(f)); return [[Q(str(x)) for x in h] for h in d['planes']], set(d['cells'])
    f, k = f.rsplit(':', 1); x = open(f).read().splitlines()[int(k)].split(); n = int(x[0]); return [[Q(v) for v in h.split(',')] for h in x[1:1+n]], {int(v) for y in x[2+n:] for v in y.split(',') if v}
def corners(H):                  # (three planes, mask of the planes below the point) for every point of three planes
    n = len(H)
    for t in itertools.combinations(range(n), 3):
        a, b, c = (H[i] for i in t); D = det3(a, b, c)
        if not D: continue
        p = [det3(*[tuple(-h[3] if m == k else h[m] for m in range(3)) for h in (a, b, c)]) for k in range(3)]; q = 0
        for i in range(n):
            if i in t: continue
            v = (sum(H[i][k]*p[k] for k in range(3)) + H[i][3]*D) * sg(D); assert v, 'four planes through a point'
            if v > 0: q |= 1 << i
        yield t, q
def load(f):                     # planes with outward vectors, cells as masks over the planes as recorded, +1 / -1 for turned planes
    H, cells = read(f); n = len(H); out = [0]*n
    for t, q in corners(H):
        for o in range(8):
            z = q | sum(1 << t[k] for k in range(3) if o >> k & 1)
            for k in range(3):
                if not o >> k & 1 and (z in cells) != (z | 1 << t[k] in cells): s = 1 if z in cells else -1; assert out[t[k]] in (0, s); out[t[k]] = s
    return [[x*out[i] for x in H[i]] for i in range(n)], cells, out
def frames(H):                   # (planes, order of the five coefficients with infinity = 4, {other plane: +1 or -1})
    n = len(H); r = []
    for w in itertools.combinations(range(n), 4):
        G = [H[i] for i in w] + [INF]; c = [(-1)**i * det4([G[j] for j in range(5) if j != i]) for i in range(5)]
        if not all(c): continue
        g = [[c[i]*sg(c[4])*x for x in G[i]] for i in range(5)]; D = det4(g[:4]); first = None; way = {}
        for e in range(n):
            if e in w: continue
            x = [det4([H[e] if j == i else g[j] for j in range(4)])/D for i in range(4)] + [Q(0)]; o = sorted(range(5), key=lambda i: x[i]); first = first or o
            if len(set(x)) < 5 or o not in (first, first[::-1]): break
            way[e] = 1 if o == first else -1
        else: r.append((w, first, way, ''.join('+' if c[i]*c[4] > 0 else '-' for i in first)))
    return r
def show(f):
    H, cells, out = load(f); F = frames(H); print(f.split('/')[-1], 'planes', len(H), 'frames', len(F), 'pairs without a common plane', sum(not set(a[0]) & set(b[0]) for a, b in itertools.combinations(F, 2)))
    for w, o, way, s in F: print('  ', w, 'order', ' '.join('inf' if i == 4 else str(w[i]) for i in o), 'signs', s, '+', [e for e in way if way[e] > 0], '-', [e for e in way if way[e] < 0])
def put(h, t, s):
    t = list(t)
    for i in range(4):
        for j in range(3-i):
            if t[j] > t[j+1]: t[j], t[j+1] = t[j+1], t[j]; s = -s
    if s: h.write('%d %d %d %d %d\n' % (*t, s))
def make(f, base, types, out, free):
    H, cells, turned = load(f); N = 8 + len(types); A = [H[i] for i in base] + [INF]; name = list(range(8)) + [N]
    W = next([x, y] for x in frames(H) for y in frames(H) if base[0] in x[0] and set(x[0]) | set(y[0]) == set(base)); W = [[base.index(x) for x in w[0]] + [8] for w in W]
    def pattern(v, w): return [sg(det4([v] + [A[j] for j in t])) for t in itertools.combinations(w, 3)]
    r1 = min(W[1][:4]); r2 = r1 ^ 1 if r1 ^ 1 in W[0] else W[0][0]; ref = [pattern(A[r1], W[0]), pattern(A[r2], W[1])]
    with open(out + '.fix', 'w') as h:
        for t in itertools.combinations(range(9), 4): put(h, [name[i] for i in t], sg(det4([A[i] for i in t])))
        for i, x in enumerate(types):
            p = [pattern(H[int(x)], w) for w in W] if x.isdigit() else [[(1 if x[k] == '+' else -1)*v for v in ref[k]] for k in (0, 1)]
            for w, v in zip(W, p):
                for t, s in zip(itertools.combinations(w, 3), v): put(h, [8 + i] + [name[j] for j in t], s)
    kind = {e: ''.join('+' if pattern(H[e], w) == r else '-' if pattern(H[e], w) == [-v for v in r] else '?' for w, r in zip(W, ref)) for e in range(len(H)) if e not in base}
    state = collections.defaultdict(set)
    for t, q in corners([[x*turned[i] for x in H[i]] for i in range(len(H))]):
        for o in range(8): y = q | sum(1 << t[k] for k in range(3) if o >> k & 1); state[sum(1 << i for i, e in enumerate(base) if (y >> e & 1) == (turned[e] > 0))].add(y in cells)
    with open(out + '.cells', 'w') as h:
        for m, s in sorted(state.items()):
            if len(s) == 1 and not free:
                for x in range(1 << len(types)): h.write('%d %d\n' % (m | x << 8, s == {True}))
    print(N, 'planes; types of the old further planes', kind, '; cells of the frame planes', len(state), 'kept', 0 if free else sum(len(s) == 1 for s in state.values()))
if __name__ == '__main__':
    if sys.argv[1] == 'show': [show(f) for f in sys.argv[2:]]
    else: make(sys.argv[2], [int(x) for x in sys.argv[3].split(',')], sys.argv[4].split(','), sys.argv[5], 'free' in sys.argv[6:])
