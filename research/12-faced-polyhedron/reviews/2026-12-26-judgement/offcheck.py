"""An OFF file of another author as planes and links in our format, and its touching faces, in exact arithmetic.  offcheck.py FILE.off OUT.json; then verification/verify_candidate.py OUT.json --all-pairs"""
import json, sys, itertools, collections
from fractions import Fraction as Q
L = [l.split() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
assert L[0] == ['OFF']; nv, nf = int(L[1][0]), int(L[1][1])
V = [tuple(Q(x).limit_denominator(5000) for x in l) for l in L[2:2 + nv]]
err = max(abs(float(Q(x)) - float(v)) for l, w in zip(L[2:2 + nv], V) for x, v in zip(l, w))
F = [[int(x) for x in l[1:1 + int(l[0])]] for l in L[2 + nv:2 + nv + nf]]
sub = lambda a, b: [x - y for x, y in zip(a, b)]
cross = lambda a, b: [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
H = []
for f in F:
    for a, b, c in itertools.combinations(f, 3):
        n = cross(sub(V[b], V[a]), sub(V[c], V[a]))
        if any(n): break
    d = -dot(n, V[a]); off = [v for v in f if dot(n, V[v]) + d != 0]
    m = 1
    from math import lcm, gcd
    for x in n + [d]: m = lcm(m, x.denominator)
    w = [int(x * m) for x in n + [d]]; g = gcd(*w); H.append([x // g for x in w])
    print(len(H) - 1, 'size', len(f), 'plane', H[-1], 'vertices off the plane', off)
E = collections.defaultdict(list)
for i, f in enumerate(F):
    for a, b in zip(f, f[1:] + f[:1]): E[frozenset((a, b))].append(i)
bad = {tuple(k): v for k, v in E.items() if len(v) != 2}
print('vertices', nv, 'edges', len(E), 'faces', nf, 'chi', nv - len(E) + nf, 'edges without two faces', bad, 'rounding of the file at most', err)
deg = collections.Counter(collections.Counter(v for f in F for v in f).values()); print('faces at a vertex', dict(deg))
pair = collections.Counter(tuple(sorted(v)) for v in E.values()); print('pairs that share an edge', len(pair), 'of', nf * (nf - 1) // 2, 'common edges', dict(collections.Counter(pair.values())), 'doubled', [p for p, k in pair.items() if k > 1])
links = {str(i): [next(x for x in E[frozenset((a, b))] if x != i) for a, b in zip(f, f[1:] + f[:1])] for i, f in enumerate(F)}
json.dump({'planes': H, 'links': links}, open(sys.argv[2], 'w'))
