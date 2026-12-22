"""Reads the tables of note-draft-11-faces.md (nothing else) and carries out the five steps of its section "How to check it" in exact fractions."""
import re, sys, itertools, collections, pathlib
from fractions import Fraction as F
T = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).with_name('note-draft-11-faces.md')).read_text()
row = lambda l: [c.strip() for c in l.strip().strip('|').split('|')]
P, V, On, C = {}, {}, {}, {}
sw = lambda i: i if i == 10 else i ^ 1
pr = lambda k: k[:-1] if k.endswith("'") else k + "'"
for l in T.split('\n'):
    if not re.match(r'\| \d', l): continue
    c = row(l)
    if len(c) == 3:
        for i, h in zip(map(int, c[0].split(',')), c[1:]): P[i] = tuple(map(int, h.split(',')))
    elif len(c) == 5:
        p = tuple(map(F, c[2:])); V[c[0]] = p; V[c[0] + "'"] = (-p[0], -p[1], p[2]); On[c[0]] = set(map(int, c[1].split(','))); On[c[0] + "'"] = {sw(i) for i in On[c[0]]}
    elif len(c) == 2:
        i = int(c[0]); C[i] = c[1].split()
        if i != 10: C[sw(i)] = [pr(k) for k in C[i]]
assert len(P) == 11 and len(V) == 50 and len(C) == 11 and len(set(V.values())) == 50
# step 1: every vertex lies on its three planes and on no other
for k, p in V.items(): assert {i for i, h in P.items() if h[0]*p[0] + h[1]*p[1] + h[2]*p[2] + h[3] == 0} == On[k], k
# step 2: consecutive vertices share a second plane; edges are met twice; all pairs of faces occur
E = collections.defaultdict(set); m = collections.Counter()
for i, c in C.items():
    assert len(set(c)) == len(c)
    for a, b in zip(c, c[1:] + c[:1]):
        s = On[a] & On[b]; assert i in s and len(s) == 2, (i, a, b); E[frozenset((a, b))].add((i, *(s - {i})))
for e, s in E.items(): assert len(s) == 2 and {x[0] for x in s} == {x[1] for x in s}
for s in E.values(): m[tuple(sorted(next(iter(s))))] += 1
assert set(m) == set(itertools.combinations(range(11), 2)); assert all(sum(k in c for c in C.values()) == 3 for k in V)
# steps 3 and 4: polygons are drawn in the plane by dropping a coordinate with a nonzero normal entry
def flat(i): d = max(range(3), key=lambda z: abs(P[i][z])); return [z for z in range(3) if z != d]
def orient(a, b, c): x = (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]); return (x > 0) - (x < 0)
def on(a, b, p): return orient(a, b, p) == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
def cut(a, b, c, d): return (orient(a, b, c) != orient(a, b, d) and orient(c, d, a) != orient(c, d, b)) or on(a, b, c) or on(a, b, d) or on(c, d, a) or on(c, d, b)
Q = {i: [tuple(V[k][z] for z in flat(i)) for k in C[i]] for i in C}
for i, q in Q.items():
    n = len(q)
    for s, t in itertools.combinations(range(n), 2):
        a, b, c, d = q[s], q[(s+1) % n], q[t], q[(t+1) % n]
        if (s+1) % n == t: assert not on(a, b, d) and not on(c, d, a)
        elif (t+1) % n == s: assert not on(c, d, b) and not on(a, b, c)
        else: assert not cut(a, b, c, d), (i, s, t)
def inside(q, p):
    """1 inside, 0 on the boundary, -1 outside"""
    r = -1
    for a, b in zip(q, q[1:] + q[:1]):
        if on(a, b, p): return 0
        if (a[1] > p[1]) != (b[1] > p[1]) and (p[0] < a[0] + (b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])): r = -r
    return r
for i, j in itertools.combinations(range(11), 2):
    u, v = P[i], P[j]; d = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]); par = lambda p: sum(x*y for x, y in zip(d, p))
    pts = {}                                       # points where the boundary of either face meets the common line
    for f, h in ((i, v), (j, u)):
        val = lambda p: h[0]*p[0] + h[1]*p[1] + h[2]*p[2] + h[3]
        for a, b in zip(C[f], C[f][1:] + C[f][:1]):
            x, y = val(V[a]), val(V[b])
            if x == 0: pts[par(V[a])] = V[a]
            if x*y < 0: t = x/(x-y); p = tuple(s + t*(w-s) for s, w in zip(V[a], V[b])); pts[par(p)] = p
    z = sorted(pts); fl = lambda f, p: inside(Q[f], tuple(p[w] for w in flat(f)))
    common = {(min(par(V[a]), par(V[b])), max(par(V[a]), par(V[b]))) for e in E if On[(a := sorted(e)[0])] & On[(b := sorted(e)[1])] == {i, j}}
    for x, y in zip(z, z[1:]):
        p = tuple((s+w)/2 for s, w in zip(pts[x], pts[y])); a, b = fl(i, p), fl(j, p); shared = any(l <= x and y <= r for l, r in common)
        assert (a == 0 and b == 0) if shared else (a == -1 or b == -1), (i, j, a, b)
    for x in z:
        p = pts[x]; a, b = fl(i, p), fl(j, p); assert a == -1 or b == -1 or any(V[k] == p for k in set(C[i]) & set(C[j])) or any(l <= x <= r for l, r in common), (i, j, p)
# step 5: Euler characteristic, connectedness
seen, todo = {0}, [0]
while todo: i = todo.pop(); new = {j for j in range(11) if m[tuple(sorted((i, j)))]} - seen - {i}; seen |= new; todo += new
chi = len(V) - len(E) + len(C); assert len(seen) == 11
print('OK: 11 faces, all 55 pairs adjacent,', dict(sorted(collections.Counter(m.values()).items())), 'V E chi genus', len(V), len(E), chi, (2-chi)//2)
