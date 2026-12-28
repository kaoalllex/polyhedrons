"""Electric resistance between the faces of every missing pair, read from a sign table and a solid; no coordinates.

resistance.py STATES OUT PER_LEVEL      STATES as signwalk.cpp reads them.  A line of OUT: number of the state, missing pairs, edges, then mean
resistance, mean number of cells on the shortest way, least resistance, least number of cells.  99: no way through bounded cells.
Checked on the way: signs, solid and the list of missing pairs agree."""
import random
import sys
from collections import Counter, defaultdict
from heapq import heappop, heappush
from itertools import combinations, product

import numpy as np

L = open(sys.argv[1]).read().split('\n'); ST = [(int(L[i]), L[i+1].strip(), list(map(int, L[i+2].split()))) for i in range(0, len(L)-2, 3)]
def sgn(t):
    s = 1
    for i in range(4):
        for j in range(i+1, 4): s = -s if t[i] > t[j] else s
    return s
def build(n, chi, mk):
    X = dict(zip(combinations(range(n+1), 4), ({'+': 1, '-': -1, '0': 0}[c] for c in chi)))
    C = lambda *t: 0 if len(set(t)) < 4 else sgn(t)*X[tuple(sorted(t))]
    tri = list(combinations(range(n), 3)); M = dict(zip(tri, mk)); face = {}; cor = defaultdict(set)
    rays = set()
    for a, b in combinations(range(n), 2):
        s = tuple(C(a, b, n, e) for e in range(n)); rays |= {s, tuple(-x for x in s)}
    for t in tri:
        w = C(*t, n)
        if not w: continue
        v = [0 if e in t else C(*t, e)*w for e in range(n)]
        for i in range(3):
            o = [k for k in range(3) if k != i]
            for q in product((0, 1), repeat=2):
                z = v[:]; b = 0
                for k, e in zip(o, q): z[t[k]] = 1 if e else -1; b |= e << k
                on = (M[t] >> b & 1) != (M[t] >> (b | 1 << i) & 1); key = (t[i], tuple(z)); assert face.setdefault(key, on) == on, 'signs and solid do not fit'
    unb = {(h, z) for h, z in face if any(s[h] == 0 and all(x == 0 or x == y for x, y in zip(s, z)) for s in rays)}
    return face, unb
def pairs(n, face):
    c = Counter()
    for (h, z), on in face.items():
        if on:
            for j in range(n):
                if j != h and not face.get((h, z[:j]+(-z[j],)+z[j+1:]), True): c[h, j] += 1
    return c
def resist(n, face, unb, x, y):
    """resistance and fewest cells between face x and face y: cells of both planes, joined at the pieces of their common line"""
    id, edges = {'x': 0, 'y': 1}, []
    def node(h, z): return ('x' if h == x else 'y') if face[h, z] else (h, z)
    num = lambda k: id.setdefault(k, len(id))
    for (h, z), on in face.items():
        if h not in (x, y) or (h, z) in unb: continue
        for j in range(n):
            if j == h or z[j] < 0: continue
            w = (h, z[:j]+(-z[j],)+z[j+1:])
            if w not in face or w in unb: continue
            if j in (x, y):
                s = ('s', z[:j]+(0,)+z[j+1:]); edges += [(num(node(h, z)), num(s), 2.), (num(node(*w)), num(s), 2.)]
            elif node(h, z) != node(*w): edges.append((num(node(h, z)), num(node(*w)), 1.))
    N = len(id); G = np.zeros((N, N)); nb = defaultdict(set)
    for a, b, c in edges: G[a, b] -= c; G[b, a] -= c; G[a, a] += c; G[b, b] += c; nb[a].add(b); nb[b].add(a)
    names = {v: k for k, v in id.items()}
    q = [(0, 0)]; dist = {0: 0}
    while q:
        d, a = heappop(q)
        if d > dist[a]: continue
        for b in nb[a]:
            e = d+(b > 1 and names[b][0] != 's')
            if e < dist.get(b, 1e9): dist[b] = e; heappush(q, (e, b))
    if 1 not in dist: return 99., 99
    keep = [i for i in dist if i != 1]; rhs = np.zeros(len(keep)); rhs[keep.index(0)] = 1
    v = np.linalg.solve(G[np.ix_(keep, keep)], rhs); return float(v[keep.index(0)]), dist[1]
if __name__ == '__main__':
    info = []; levels = defaultdict(list); random.seed(1)
    for k, (n, chi, mk) in enumerate(ST):
        real = Counter()
        for t, m in zip(combinations(range(n), 3), mk):
            if m not in (0, 255) and all(any((m >> b & 1) != (m >> (b ^ 1 << i) & 1) for b in range(8)) for i in range(3)):
                for p in combinations(t, 2): real[p] += 1
        miss = [p for p in combinations(range(n), 2) if not real[p]]; levels[len(miss)].append((k, miss, sum(real.values())//2))
    print('states by missing pairs', {m: len(v) for m, v in sorted(levels.items())})
    out = open(sys.argv[2], 'w')
    for m in sorted(levels):
        if m == 0 or m > 8: continue
        for k, miss, E in random.sample(levels[m], min(int(sys.argv[3]), len(levels[m]))):
            n, chi, mk = ST[k]; face, unb = build(n, chi, mk); c = pairs(n, face); assert sorted(p for p in combinations(range(n), 2) if not c[p]) == miss, (k, 'pairs differ')
            r = [resist(n, face, unb, *p) for p in miss]; print(k, m, E, round(sum(a for a, b in r)/m, 4), sum(b for a, b in r)/m, round(min(a for a, b in r), 4), min(b for a, b in r), file=out, flush=True)
