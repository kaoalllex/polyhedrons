"""sign table of the solid when all heights in the bundles are multiplied by a factor: how many of the fours change?"""
import sys, itertools, numpy as np
from heights import orders
w4 = [0, 2, 1, 3]
def full(l):
    t, B, side, X = orders(l); return B, side, X
def planes(side, X, perm):
    """bundle b: the sheet (1, x) of bundle 0 moved by the element b; perm[b][j]: the coordinate to which coordinate j goes"""
    P = []
    for i in range(len(side)):
        for b in range(4):
            v = np.zeros(4); v[perm[b][0]] = 1
            for j in range(3): v[perm[b][1 + j]] = X[i, j]
            P.append(side[i]*v)
    return np.array(P)
# the group acts on the four bundles 0, 1 = h, 2 = s, 3 = s^3: element b sends bundle j to after(b, j)
perm = [[w4[(w4[b] + w4[j]) % 4] for j in range(4)] for b in range(4)]
if __name__ == '__main__':
    for f in sys.argv[1:]:
        l = open(f).readline(); B, side, X = full(l); n = 4*len(side); Q = np.array(list(itertools.combinations(range(n), 4)))
        P0 = planes(side, X, perm); w = l.split(); H = np.array([[float(x) for x in h.split(',')] for h in w[1:n+1]]); order = [B[b][i] for i in range(len(side)) for b in range(4)]
        s0, sH = np.sign(np.linalg.det(P0[Q])), np.sign(np.linalg.det(H[np.array(order)][Q])); print(f, 'the solid in these coordinates: changed signs', min((s0 != sH).sum(), (s0 == sH).sum()), 'of', len(Q))
        for lam in (.8, .5, .3, .2, .1, .05, .02, .01, .001): print('  factor %g: %d' % (lam, (np.sign(np.linalg.det(planes(side, lam*X, perm)[Q])) != s0).sum()), end='')
        print()
