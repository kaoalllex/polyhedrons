"""planes + links -> coherently oriented links and the inside cells as sign masks (bit i set where plane i is positive).
usage: links2cells.py IN.json [SOLUTION_LINE_OUT]"""
import sys, json, itertools, numpy as np
from fractions import Fraction as Fr
def det(a, b, c): return a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
def orient(L):
    n = len(L); done = {0}; q = [0]
    def dirs(X): return {(frozenset((X, L[X][i-1], L[X][i])), frozenset((X, L[X][i], L[X][(i+1) % len(L[X])]))): L[X][i] for i in range(len(L[X]))}
    while q:
        X = q.pop()
        for (a, b), Y in dirs(X).items():
            D = dirs(Y); same = (a, b) in D
            if Y not in done:
                if same: L[Y] = L[Y][::-1]
                done.add(Y); q.append(Y)
            else: assert not same, 'not orientable'
    assert len(done) == n; return L
def cells(H, L):
    n = len(H); H = [[Fr(x) for x in h] for h in H]; P = {}
    def pt(t):
        t = tuple(sorted(t))
        if t not in P:
            h = [H[i] for i in t]; D = det(*h); P[t] = [det(*[tuple(-x[3] if m == c else x[m] for m in range(3)) for x in h]) / D for c in range(3)] if D else None
        return P[t]
    poly = [[pt((X, L[X][i], L[X][(i+1) % len(L[X])])) for i in range(len(L[X]))] for X in range(n)]
    val = lambda h, p: h[0]*p[0] + h[1]*p[1] + h[2]*p[2] + h[3]
    d = [Fr(101, 997), Fr(-307, 1009), Fr(911, 1013)]; res = {}
    def inside(p):
        w = 0
        for X in range(n):
            h = H[X]; s = h[0]*d[0] + h[1]*d[1] + h[2]*d[2]; t = -val(h, p) / s
            if t <= 0: continue
            q = [p[k] + t*d[k] for k in range(3)]; a = max(range(3), key=lambda k: abs(h[k])); u, v = [k for k in range(3) if k != a]; c = 0; Q = poly[X]
            for i in range(len(Q)):
                A, B = Q[i-1], Q[i]
                if (A[v] > q[v]) != (B[v] > q[v]) and q[u] < (B[u]-A[u])*(q[v]-A[v])/(B[v]-A[v]) + A[u]: c ^= 1
            w ^= c
        return w
    for t in itertools.combinations(range(n), 3):
        p = pt(t)
        if p is None: continue
        h = [H[i] for i in t]; D = det(*h)
        for o in range(8):
            r = [1 if o >> k & 1 else -1 for k in range(3)]; v = [det(*[tuple(Fr(r[m2]) if m == c else h[m2][m] for m in range(3)) for m2 in range(3)]) / D for c in range(3)]
            e = Fr(1)
            for s in range(n):
                if s in t: continue
                a = val(H[s], p); b = sum(H[s][k]*v[k] for k in range(3))
                if a*b < 0: e = min(e, -a/b/2)
            q = [p[k] + e*v[k] for k in range(3)]; m = sum(1 << s for s in range(n) if val(H[s], q) > 0)
            if m not in res: res[m] = inside(q)
    return sorted(m for m in res if res[m])
if __name__ == '__main__':
    d = json.load(open(sys.argv[1])); L = orient({int(k): v for k, v in d['links'].items()}); C = cells(d['planes'], L); print(len(C), 'cells inside', C)
    if len(sys.argv) > 2: open(sys.argv[2], 'w').write(' '.join([str(len(L))] + [','.join(map(str, h)) for h in d['planes']] + [str(len(C))] + list(map(str, C))) + '\n')
    json.dump({'planes': d['planes'], 'links': {str(k): v for k, v in L.items()}, 'cells': C}, open(sys.argv[1].replace('.json', '_o.json'), 'w'))
