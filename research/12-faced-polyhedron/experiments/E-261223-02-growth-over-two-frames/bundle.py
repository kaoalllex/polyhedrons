"""New planes inside bundles of a known solid.  Every old plane keeps its place, so all old signs are fixed.  A new plane belongs to a bundle B of old planes (turned so that they look nearly equal from the other planes):
where all planes of B lie on the same side of a point of three planes outside B, the new plane does too.  A cell on which all planes of B have the same sign, and the new planes of B as well, keeps its state.  All other signs and cells are free.
usage: bundle.py OUTDIR < list ; a line of the list: CASE FILE ORDER B1/B2/...     ORDER: old planes in the new order; for a half-turn partners at 2k, 2k+1, a fixed plane last with a trailing "!" (it stays last)
A bundle is a list of old planes; the first one gives the orientation; under a half-turn B2 is the image of B1 in the same order.  Writes CASE.fix, CASE.cells, prints CASE and the number of planes."""
import sys, itertools, functools, collections
sys.path.insert(0, sys.path[0])
from grow import load, corners, det4, sg, INF, Q
@functools.lru_cache(maxsize=4)
def solid(f):
    H, cells, out = load(f); n = len(H); E = H + [INF]; X = {t: sg(det4([E[i] for i in t])) for t in itertools.combinations(range(n+1), 4)}
    old = {}
    for t, q in corners([[x*out[i] for x in H[i]] for i in range(n)]):
        for o in range(8): y = q | sum(1 << t[k] for k in range(3) if o >> k & 1); old[tuple(1 if (y >> i & 1) == (out[i] > 0) else -1 for i in range(n))] = y in cells
    return n, X, old
def sign(X, *t):
    t = list(t); s = 1
    for i in range(4):
        for j in range(3-i):
            if t[j] > t[j+1]: t[j], t[j+1] = t[j+1], t[j]; s = -s
    return s*X[tuple(t)]
def make(case, f, order, bundles, outdir):
    n, X, old = solid(f); last = order.endswith('!'); order = [int(x) for x in order.rstrip('!').split(',')]; m = len(bundles); N = n + m
    new = {e: (i if not (last and i == n-1) else N-1) for i, e in enumerate(order)}; new[n] = N; names = [n-1+i if last else n+i for i in range(m)]
    def put(h, t, s):
        t = list(t)
        for i in range(4):
            for j in range(3-i):
                if t[j] > t[j+1]: t[j], t[j+1] = t[j+1], t[j]; s = -s
        if s: h.append('%d %d %d %d %d\n' % (*t, s))
    fix = []; turn = []
    for t, s in X.items(): put(fix, [new[i] for i in t], s)
    for x, B in zip(names, bundles):
        T = list(itertools.combinations([i for i in range(n+1) if i not in B], 3)); v = [[sign(X, b, *t) for t in T] for b in B]; o = [1 if sum(a*c for a, c in zip(v[0], w)) >= 0 else -1 for w in v]; turn.append(o)
        for k, t in enumerate(T):
            c = {o[i]*v[i][k] for i in range(len(B))}
            if len(c) == 1: put(fix, [x] + [new[i] for i in t], c.pop())
    lines = []
    for q, s in old.items():
        side = [{o*q[b] for o, b in zip(turn[i], B)} for i, B in enumerate(bundles)]
        if any(len(c) > 1 for c in side): continue
        lines.append('%d %d\n' % (sum(1 << new[i] for i in range(n) if q[i] > 0) | sum(1 << x for x, c in zip(names, side) if c == {1}), s))
    open(f'{outdir}/{case}.fix', 'w').writelines(fix); open(f'{outdir}/{case}.cells', 'w').writelines(lines); return N
if __name__ == '__main__':
    for l in sys.stdin:
        c, f, o, b = l.split(); print(c, make(c, f, o, [[int(x) for x in y.split(',')] for y in b.split('/')], sys.argv[1]), flush=True)
