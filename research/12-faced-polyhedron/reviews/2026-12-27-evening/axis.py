"""The axis pattern of a solid with a half-turn: where the edge through the axis ends on the common line of every pair p, p'.

axis.py N FILE..     lines "n a,b,c,d .. cells .." or states as grow.cpp saves them; prints missing orbits, pattern, how often
Pattern: the pairs get the numbers 1, 2, .. along the axis from the kept plane X on (through infinity); place i holds the number of the pair whose
planes end the edge of pair i that crosses the axis, - if there is none.  Of the two directions the smaller name is taken.  Odd N only."""
import os
import sys
from collections import Counter


def look(P, C):
    n = len(P); K = n//2; full = (1 << n)-1; C = C | {full ^ c for c in C}; z = [-P[2*k][3]/P[2*k][2] for k in range(K)]; order = sorted(range(K), key=lambda k: z[k]); X = -P[n-1][3]/P[n-1][2] if n % 2 else None
    val = lambda h, p: h[0]*p[0]+h[1]*p[1]+h[2]*p[2]+h[3]; res = {}
    for k in range(K):
        a, b, c, d = P[2*k]; base = (0, 0, z[k]); u = (b, -a, 0); T = []
        for j in range(n if n % 2 == 0 else n-1):
            if j//2 != k:
                s = P[j][0]*u[0]+P[j][1]*u[1]; t = -val(P[j], base)/s
                if t > 0: T.append((t, j))
        T.sort(); ts = [0]+[t for t, _ in T]+[2*T[-1][0]+1]; seg = []
        for i in range(len(ts)-1):
            m = (ts[i]+ts[i+1])/2; q = tuple(base[e]+m*u[e] for e in range(3)); r = sum(1 << j for j in range(n) if j//2 != k and val(P[j], q) > 0)
            seg.append(sum((r | x << 2*k | y << 2*k+1) in C for x in (0, 1) for y in (0, 1)) % 2)
        ends = [T[i][1]//2 for i in range(len(T)) if seg[i] != seg[i+1]]; res[k] = (seg[0], ''.join(map(str, seg)), ends)
    pos = {k: i for i, k in enumerate(order)}; return res, pos, order, X, z


def norm(P, C):
    """the pairs numbered from X along the axis (through infinity), in the direction with the smaller name; - : no edge through the axis"""
    n = len(P); K = n//2; res, pos, order, X, z = look(P, C); xp = sum(z[k] < X for k in range(K)); out = []
    for ring in (order[xp:]+order[:xp], (order[xp:]+order[:xp])[::-1]):
        nr = {k: i for i, k in enumerate(ring)}; out.append(''.join(str(nr[res[k][2][0]]+1) if res[k][0] and res[k][2] else '-' for k in ring))
    return min(out, key=lambda s: (s.count('-'), s))


def read(line, n):
    w = line.split()
    if 'cells' in w:
        at = w.index('cells')
        return 0, [[float(x) for x in h.split(',')] for h in w[:at] if h.count(',') == 3], {int(x) for x in w[at + 1:] if x[0].isdigit()}
    side = int(w[2])
    return int(w[0]), [[(-1 if side >> (k // 2) & 1 else 1) * float(x) for x in w[4 + 4 * k:8 + 4 * k]] for k in range(n)], {int(x) for x in w[5 + 4 * n:-1]}


if __name__ == '__main__':
    table = Counter()
    for f in sys.argv[2:]:
        for line in open(f):
            if len(line) > 20 and ('cells' in line or line.rstrip().endswith('.')):
                v, P, C = read(line, int(sys.argv[1]))
                table[v, norm(P, C)] += 1
    for (v, p), c in sorted(table.items(), key=lambda x: (x[0][0], -x[1]))[:int(os.getenv('TOP', 40))]:
        print(v, p, c)
