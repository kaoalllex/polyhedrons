"""Independent exact check of a solid given as a union of cells of a plane arrangement. Uses signs of points only:
no polygons, no links, no code shared with ladder_exact.py.
usage: verify_s1_cells.py WITNESS.json                  planes and cells (sign masks, bit i set where plane i is positive)
       verify_s1_cells.py SOLFILE INDEX [PLANES.json]   cells come from the search file, planes from the JSON when given"""
import sys, json, itertools, collections
from fractions import Fraction as F
if len(sys.argv) == 2:
    d = json.load(open(sys.argv[1])); H = [tuple(h) for h in d['planes']]; n = len(H); S = set(d['cells'])
else:
    w = open(sys.argv[1]).read().split('\n')[int(sys.argv[2])].split(); n = int(w[0]); S = set(map(int, w[n+2:]))
    H = [tuple(h) for h in json.load(open(sys.argv[3]))['planes']] if len(sys.argv) > 3 else [tuple(round(float(x) * 10**12) for x in t.split(',')) for t in w[1:n+1]]
det = lambda a, b, c: a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
val = lambda h, p: h[0]*p[0] + h[1]*p[1] + h[2]*p[2] + h[3]
def comps(nodes, adj):
    nodes = set(nodes); c = 0
    while nodes:
        c += 1; q = [nodes.pop()]
        while q:
            for y in adj[q.pop()]:
                if y in nodes: nodes.remove(y); q.append(y)
    return c
bad = []; P = {}; cells = set(); V = V3 = 0
cube = {o: [o ^ 1, o ^ 2, o ^ 4] for o in range(8)}
for t in itertools.combinations(range(n), 3):
    h = [H[i] for i in t]; D = det(*h)
    if D == 0: continue
    p = P[t] = tuple(F(det(*[tuple(-x[3] if m == c else x[m] for m in range(3)) for x in h]), D) for c in range(3))
    v = [val(x, p) for x in H]
    if any(v[s] == 0 for s in range(n) if s not in t): bad.append(('four planes through a point', t))
    b = sum(1 << s for s in range(n) if s not in t and v[s] > 0); m = [b | sum(1 << t[k] for k in range(3) if o >> k & 1) for o in range(8)]; cells.update(m)
    on = {o for o in range(8) if m[o] in S}
    if 0 < len(on) < 8:
        V += 1
        if comps(on, cube) != 1 or comps(set(range(8)) - on, cube) != 1: bad.append(('vertex not a manifold point', t))
        for k in range(3):      # quadrants of plane t[k] on the surface
            a, c = [1 << z for z in range(3) if z != k]; q = [((o in on) != (o | 1 << k in on)) for o in (0, a, a | c, c)]
            if q in ([True, False, True, False], [False, True, False, True]): bad.append(('pinched face', t))
        r = 0
        for k in range(3):
            a, c = [1 << z for z in range(3) if z != k]; r += sum(sum(o in on for o in (s, s | a, s | c, s | a | c)) in (1, 3) for s in (0, 1 << k))
        V3 += r == 3
        if r not in (0, 2, 3): bad.append(('vertex degree', t, r))
if not S <= cells: bad.append(('listed cells missing from the arrangement', len(S - cells)))
solid = lambda m: m in S
E = 0; cnt = {}; adj = [collections.defaultdict(set) for _ in range(n)]; surf = collections.defaultdict(set)
for i, j in itertools.combinations(range(n), 2):
    a, b = H[i], H[j]; d = (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]); L = sorted((sum(x*y for x, y in zip(p, d)), p) for t, p in P.items() if i in t and j in t); L = [p for _, p in L]
    mids = [tuple(x - y for x, y in zip(L[0], d))] + [tuple((x + y) / 2 for x, y in zip(p, q)) for p, q in zip(L, L[1:])] + [tuple(x + y for x, y in zip(L[-1], d))]; run = 0; prev = False
    for k, q in enumerate(mids):
        v = [val(x, q) for x in H]; assert all(v[s] != 0 for s in range(n) if s not in (i, j)); m = sum(1 << s for s in range(n) if s not in (i, j) and v[s] > 0); I, J = 1 << i, 1 << j; ray = k in (0, len(mids) - 1)
        c = [solid(m), solid(m | I), solid(m | I | J), solid(m | J)]; tot = sum(c)
        if ray and tot: bad.append(('unbounded', i, j))
        if tot == 2 and c[0] == c[2]: bad.append(('faces cross along an edge', i, j))
        for x, X, Y in ((i, I, J), (j, J, I)):
            adj[x][m].add(m | Y); adj[x][m | Y].add(m)
            if ray:
                for f in (m, m | Y): adj[x][f].add('inf'); adj[x]['inf'].add(f)
        if tot not in (0, 4):
            E += 1; fs = [(x, f) for x, X, Y in ((i, I, J), (j, J, I)) for f in (m, m | Y) if solid(f) != solid(f | X)]; assert len(fs) == 2; surf[fs[0]].add(fs[1]); surf[fs[1]].add(fs[0])
        on = tot in (1, 3); run += on and not prev; prev = on
    cnt[i, j] = run
Fc = 0
for i in range(n):
    A = {f for f in adj[i] if f != 'inf' and solid(f) != solid(f | 1 << i)}; Fc += len(A); c, h = comps(A, adj[i]), comps(set(adj[i]) - A, adj[i])
    if c != 1 or h != 1: bad.append(('face is not one disk', i, 'pieces', c, 'outside pieces', h))
chi = V - E + Fc; e = sum(cnt.values()); miss = [p for p, c in cnt.items() if not c]
if comps(set(surf), surf) != 1: bad.append('surface not connected')
if V3 - e + n != chi: bad.append(('coarse count differs', V3 - e + n, chi))
ok = not bad and not miss
print('OK' if ok else 'NOT OK', 'faces', n, 'V E F', (V3, e, n), 'chi', chi, 'genus', 1 - chi / 2, 'missing pairs', miss, 'multiplicities', dict(sorted(collections.Counter(cnt.values()).items())), 'problems', bad[:4])
sys.exit(not ok)
