"""Tests a formula of onesat.cpp on real solids: it must accept every solid that has the symmetry and satisfies all conditions except the adjacency of all pairs.
usage: evaluate.py GROUP PREFIX TRIALS SEED     (GROUP C2 or C3; PREFIX.cnf and PREFIX.names from onesat)
Exact integers.  The solids: a random convex polytope with n faces, or a polytope with a pit, then random steps that add or remove one or two orbits of cells; a separate test
(function valid) decides which sets of cells are such solids.  Every variable gets the value that its name says, computed from the planes, and every clause is evaluated.  The names and the orientation of the planes are
searched by brute force until the symmetry-breaking clauses hold.  Controls: a set of cells that is wrong at a point of three planes or at infinity must violate some clause; a set that
is wrong only in the number of polygons in a plane may pass, since the lazy clauses are necessary conditions and not all of them are in the file."""
import sys, itertools, random
import numpy as np
group, prefix, trials, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); rng = random.Random(seed)
names, kinds = [None], ''
for line in open(prefix + '.names'):
    w = line.split()
    if w[0] == 'kinds': kinds = np.frombuffer(w[1].encode(), dtype='S1')
    else: assert int(w[0]) == len(names); names.append((w[1], *map(int, w[2:])))
lits, starts = [], []
with open(prefix + '.cnf') as f:
    head = f.readline().split()
    for line in f: starts.append(len(lits)); lits.extend(map(int, line.split()[:-1]))
assert len(starts) == int(head[3]) == len(kinds) and len(names) - 1 == int(head[2])
lits = np.array(lits); starts = np.array(starts); var, sign = np.abs(lits), lits > 0
n = max(max(x[1:]) for x in names[1:] if x[0] == 'chi'); ALL = (1 << n) - 1
R = (lambda h: (h[2], h[0], h[1], h[3])) if group == 'C3' else (lambda h: (-h[0], -h[1], h[2], h[3]))     # order 3: cyclic change of the coordinates
order = 3 if group == 'C3' else 2
G = [[i // order * order + (i + k) % order if i < n // order * order else i for i in range(n)] for k in range(order)]
def det3(a, b, c): return a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
def det4(m): return sum((-1) ** j * m[0][j] * det3(*[[r[k] for k in range(4) if k != j] for r in m[1:]]) for j in range(4))
image = lambda q, g: sum(1 << g[i] for i in range(n) if q >> i & 1)
orbit = lambda q: frozenset(image(q, g) for g in G)

class Arrangement:
    def __init__(s, H):
        s.H = H; E = H + [(0, 0, 0, 1)]
        s.chi = {t: (d > 0) - (d < 0) for t in itertools.combinations(range(n + 1), 4) for d in [det4([E[i] for i in t])]}
        s.vertex = {}
        for t in itertools.combinations(range(n), 3):
            if s.chi[(*t, n)]:
                D = det3(*[H[i] for i in t]); p = [det3(*[tuple(-h[3] if m == c else h[m] for m in range(3)) for h in (H[i] for i in t)]) for c in range(3)]     # point p / D
                v = [(h[0]*p[0] + h[1]*p[1] + h[2]*p[2] + h[3]*D) * (1 if D > 0 else -1) for h in H]
                assert all((v[i] == 0) == (i in t) for i in range(n)), 'four planes through a point'
                s.vertex[t] = sum(1 << i for i in range(n) if v[i] > 0)
        s.cells = {q | sum(1 << t[k] for k in range(3) if o >> k & 1) for t, q in s.vertex.items() for o in range(8)}
        s.region = [set() for _ in range(n)]
        for t, q in s.vertex.items():
            for p in t:
                a, b = [i for i in t if i != p]
                for y in range(4): s.region[p].add(q | (y & 1) << a | (y >> 1) << b)
        s.far = [{q for q in s.region[p] if s.unbounded(q, p)} for p in range(n)]
        s.farcells = {c for p in range(n) for q in s.far[p] for c in (q, q | 1 << p)}
    def unbounded(s, q, p):             # some direction of plane p keeps all signs of the region
        a = s.H[p]
        for d in range(n):
            if d != p:
                b = s.H[d]; u = (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
                for z in (1, -1):
                    if all((1 if q >> e & 1 else -1) * z * sum(x * y for x, y in zip(s.H[e], u)) >= 0 for e in range(n) if e != p): return True
        return False

def fault(A, S):                        # '' for one closed surface with simple faces, three at a vertex, one polygon in every plane; else what is wrong first
    if S & A.farcells: return 'infinity'
    for t, q in A.vertex.items():
        st = [q | sum(1 << t[k] for k in range(3) if o >> k & 1) in S for o in range(8)]
        arcs = [(o, k) for o in range(8) for k in range(3) if not o >> k & 1 and st[o] != st[o | 1 << k]]          # quadrant of plane t[k]
        if not arcs: continue
        ends = {a: [(j, a[0] >> j & 1) for j in range(3) if j != a[1]] for a in arcs}                       # a quadrant of plane k ends at two half-lines
        # half-line along axis m, direction s, met by quadrants of the two planes that contain it
        at = {}
        for (o, k) in arcs:
            for m in range(3):
                if m != k: at.setdefault((m, o >> m & 1), []).append((o, k))
        if any(len(x) != 2 for x in at.values()): return 'point'
        seen, todo = {arcs[0]}, [arcs[0]]
        while todo:
            o, k = todo.pop()
            for m in range(3):
                if m != k:
                    for y in at[(m, o >> m & 1)]:
                        if y not in seen: seen.add(y); todo.append(y)
        if len(seen) != len(arcs): return 'point'
        for k in range(3):
            mine = [o for o, j in arcs if j == k]
            if len(mine) == 2 and bin(mine[0] ^ mine[1]).count('1') == 2: return 'point'
    for p in range(n):
        act = {q for q in A.region[p] if (q in S) != ((q | 1 << p) in S)}
        def component(start, pool):
            seen, todo = set(start), list(start)
            while todo:
                q = todo.pop()
                for e in range(n):
                    z = q ^ 1 << e
                    if e != p and z in pool and z not in seen: seen.add(z); todo.append(z)
            return seen
        if not act or component([next(iter(act))], act) != act: return 'disc'
        rest = A.region[p] - act
        if component(A.far[p], rest) != rest: return 'disc'
    near = adjacency(A, S); seen, todo = {0}, [0]
    while todo:
        p = todo.pop()
        for a, b in near:
            for x, y in ((a, b), (b, a)):
                if x == p and y not in seen: seen.add(y); todo.append(y)
    return '' if len(seen) == n else 'several surfaces'
valid = lambda A, S: not fault(A, S)
def adjacency(A, S):                    # pairs of planes with a common edge
    return {(a, b) for a, b in itertools.combinations(range(n), 2) for t, q in A.vertex.items() if a in t and b in t for c in t if c not in (a, b) for z in (0, 1)
            if sum((q | (y & 1) << a | (y >> 1) << b | z << c) in S for y in range(4)) % 2}


def assignment(A, S):
    v = np.zeros(len(names), dtype=bool); st = lambda q: q in S
    for i in range(1, len(names)):
        w, a = names[i][0], names[i][1:]
        if w == 'true': x = True
        elif w == 'chi': x = A.chi[a] > 0; assert A.chi[a]
        elif w == 'same': x = v[a[0]] == v[a[1]]
        elif w == 'cell': x = st(a[0])
        elif w == 'at': x = A.vertex[a[:3]] == a[3]
        elif w == 'octant': x = st(A.vertex[a[:3]] | sum(1 << a[k] for k in range(3) if a[3] >> k & 1))
        elif w == 'infinity':
            E = A.H + [(0, 0, 0, 1)]; x = sum(1 << e for e in range(n) if e not in a[:2] and det4([E[a[0]], E[a[1]], E[n], E[e]]) > 0) == a[2]
        elif w == 'edge': t = tuple(sorted(a[:3])); x = sum(st(A.vertex[t] | (y & 1) << a[0] | (y >> 1) << a[1] | a[3] << a[2]) for y in range(4)) % 2 == 1
        elif w == 'exists': x = a[1] in A.region[a[0]]
        elif w == 'active': x = st(a[1]) != st(a[1] | 1 << a[0])
        elif w == 'face': x = a[1] in A.region[a[0]] and st(a[1]) != st(a[1] | 1 << a[0])
        elif w == 'hole': x = a[1] in A.region[a[0]] and st(a[1]) == st(a[1] | 1 << a[0])
        elif w == 'unbounded': x = a[1] in A.far[a[0]]
        else: raise SystemExit('unknown name ' + w)
        v[i] = x
    return v
violated = lambda v: np.flatnonzero(~np.logical_or.reduceat(v[var] == sign, starts))
clause = lambda i: [int(x) for x in lits[starts[i]:starts[i + 1] if i + 1 < len(starts) else len(lits)]]
pairorbits = {frozenset(tuple(sorted((g[a], g[b]))) for g in G) for a, b in itertools.combinations(range(n), 2)}; listof = {}         # orbit of pairs: its clause "some edge"
for i in np.flatnonzero(kinds == b'p'):
    c = clause(i)
    if all(x > 0 and names[x][0] == 'edge' for x in c): o = next(o for o in pairorbits if names[c[0]][1:3] in o); assert o not in listof and all(names[x][1:3] in o for x in c); listof[o] = i
assert set(listof) == pairorbits, 'a pair of planes without its clause'
gauge = [[int(x) for x in lits[starts[i]:starts[i+1] if i + 1 < len(starts) else len(lits)]] for i in np.flatnonzero(kinds == b'g')]

def named(P, X):                        # all names, orientations and both ways up of the same planes; the first that satisfies the symmetry-breaking clauses
    def lit(H, x):
        w = names[abs(x)]
        if w[0] == 'chi': d = det4([(H + [(0, 0, 0, 1)])[i] for i in w[1:]]); assert d; r = d > 0
        else: r = lit(H, w[1]) == lit(H, w[2])
        return r == (x > 0)
    neg = lambda h: tuple(-x for x in h); turns = [lambda h: h] + ([lambda h: (h[0], -h[1], -h[2], h[3])] if order == 2 else []); tried = 0
    for turn in turns:
        Q = [turn(h) for h in P]; Y = [turn(h) for h in X]
        for perm in itertools.permutations(range(len(Q))):
            for shift in itertools.product(range(order), repeat=len(Q)):
                for flip in itertools.product((0, 1), repeat=len(Q) + len(Y)):
                    H = []
                    for j, i in enumerate(perm):
                        h = Q[i]
                        for _ in range(shift[j]): h = R(h)
                        if flip[j]: h = neg(h)
                        for _ in range(order): H.append(h); h = R(h)
                    for j, h in enumerate(Y): H.append(neg(h) if flip[len(Q) + j] else h)
                    tried += 1
                    if all(any(lit(H, x) for x in c) for c in gauge): return H, tried
    raise SystemExit('no names satisfy the symmetry-breaking clauses: ' + str(P))

total = {'solids': 0, 'non-convex': 0, 'clauses violated': 0}; wrong = {w: [0, 0] for w in ('infinity', 'point', 'disc', 'several surfaces')}; pairs = []; most = 0       # wrong sets: [rejected, accepted]
for trial in range(trials):
    while True:                         # planes near a sphere; solid: the polytope of all planes, or the polytope of some orbits minus a pit bounded by the other orbits
        P = []; pit = [rng.random() < .4 for _ in range(n // order)] if trial % 3 else [False] * (n // order)
        for z in pit:
            u = [rng.gauss(0, 1) for _ in range(3)]; r = sum(x * x for x in u) ** .5; P.append(tuple(round(1000 * x / r) for x in u) + (rng.randint(-600, 600) if z else rng.randint(700, 1300),))
        X = [(0, 0, 1000, rng.randint(700, 1300))] if n % order else []
        full = [h for h0 in P for h in ([h0, R(h0)] if order == 2 else [h0, R(h0), R(R(h0))])] + X
        try: A = Arrangement(full)
        except AssertionError: continue
        if any(c == 0 and not (n % order and t[2] == n - 1 and t[3] == n and t[0] // 2 == t[1] // 2) for t, c in A.chi.items()): continue
        hollow = [sum(1 << i for i in range(order * j, order * j + order)) for j, z in enumerate(pit) if z]; outer = ALL & ~sum(hollow)
        solid = lambda q: q & outer == outer and not any(q & m == 0 for m in hollow)
        if valid(A, {q for q in A.cells if solid(q)}): break
    H, tried = named(P, X); A = Arrangement(H); most = max(most, tried); rows = [None] * n         # rows[i]: plane i of H is plane rows[i] of the list full, flipped or not
    for i, h in enumerate(H):
        for turned in ([h] if order == 3 else [h, (h[0], -h[1], -h[2], h[3])]):
            for j, k in enumerate(full):
                for z in (1, -1):
                    if turned == tuple(z * x for x in k) and rows[i] is None and (order == 3 or (turned == h) == (H[n - 1][2] * H[n - 1][3] * full[n - 1][2] * full[n - 1][3] > 0 if n % order else turned == h)): rows[i] = (j, z)
    assert None not in rows
    back = lambda q: sum(1 << rows[i][0] for i in range(n) if (q >> i & 1) == (rows[i][1] > 0))
    S = {q for q in A.cells if solid(back(q))}; assert valid(A, S)
    pool = sorted({orbit(q) for q in A.cells - A.farcells}, key=sorted); far = sorted({orbit(q) for q in A.farcells}, key=sorted); states = [frozenset(S)]
    for step in range(600):
        T = S ^ set(rng.choice(pool))
        if rng.random() < .5: T = T ^ set(rng.choice(pool))
        if step % 150 == 0: T = T | set(rng.choice(far))
        why = fault(A, T)
        if not why: S = T; states.append(frozenset(S))
        elif rng.random() < .02 or step % 150 == 0: bad = [i for i in violated(assignment(A, T)) if kinds[i] != b'p']; wrong[why][0 if bad else 1] += 1
    distinct = sorted(set(states), key=sorted)
    for S in {states[0], *rng.sample(distinct, min(4, len(distinct)))}:
        v = assignment(A, S); bad = [i for i in violated(v) if kinds[i] != b'p']; total['solids'] += 1; total['non-convex'] += len(S) > 1; total['clauses violated'] += len(bad)
        for i in bad[:3]: print('VIOLATED', kinds[i], [names[abs(x)] for x in lits[starts[i]:starts[i + 1]]][:6], 'planes', H, 'cells', sorted(S))
        adjacent = adjacency(A, S); pairs.append(len(adjacent))
        if {i for i in violated(v) if kinds[i] == b'p'} != {listof[o] for o in pairorbits if not o & adjacent}: print('ADJACENCY CLAUSES DIFFER'); total['clauses violated'] += 1
print(group, prefix.split('/')[-1], 'variables', len(names) - 1, 'clauses', len(starts), {k.decode(): int((kinds == k).sum()) for k in sorted(set(kinds))}, total, 'wrong sets [rejected, accepted]', wrong, 'adjacent pairs', min(pairs), 'to', max(pairs), 'most names tried', most)
print('RESULT', 'OK' if not total['clauses violated'] and wrong['infinity'][0] and wrong['point'][0] and not wrong['infinity'][1] and not wrong['point'][1] else 'PROBLEM')
