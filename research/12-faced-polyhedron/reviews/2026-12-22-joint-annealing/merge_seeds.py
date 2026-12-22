"""Start states with one face less: a D2 solid with n = 4k faces, one half-turn axis kept, one swapped pair (p, rp) replaced by one plane perpendicular to the axis.
usage: merge_seeds.py RAW OUT     line: n-1, planes in the C2 order (pairs first, the fixed plane last), 'cells', solid cells of the old solid with bits: pairs, then p, rp"""
import sys, numpy as np
out = open(sys.argv[2], 'w'); k = 0
pr = {'z': [(0, 1), (2, 3)], 'x': [(0, 2), (1, 3)], 'y': [(0, 3), (1, 2)]}; cyc = {'z': [0, 1, 2], 'x': [1, 2, 0], 'y': [2, 0, 1]}
for l in open(sys.argv[1]):
    w = l.split(); n = int(w[0]); H = np.array([[float(x) for x in p.split(',')] for p in w[1:n+1]]); C = list(map(int, w[n+2:]))
    for a in 'xyz':
        Q = np.c_[H[:, cyc[a]], H[:, 3]]; pairs = [(4*j + u, 4*j + v) for j in range(n // 4) for u, v in pr[a]]
        for u, v in pairs: assert np.abs(Q[v] - Q[u] * [-1, -1, 1, 1]).sum() < 1e-6
        for m in range(len(pairs)):
            p, rp = pairs[m]; order = [i for q in pairs if q != (p, rp) for i in q] + [p, rp]; s = -1 if Q[p][2] < 0 else 1; z0 = -Q[p][3] / Q[p][2]
            P = [Q[i] for i in order[:-2]] + [np.array([0, 0, 1, -z0])]; old = []
            for c in C:
                b = 0
                for t, i in enumerate(order):
                    x = c >> i & 1
                    if t >= n - 2 and s < 0: x ^= 1
                    b |= x << t
                old.append(b)
            out.write('%d %s cells %s\n' % (n - 1, ' '.join(','.join('%.17g' % x for x in h) for h in P), ' '.join(map(str, old)))); k += 1
print(k, 'start states')
