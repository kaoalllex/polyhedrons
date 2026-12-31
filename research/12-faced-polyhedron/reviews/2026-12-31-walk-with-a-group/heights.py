"""bundles of a solid with the quarter turn: heights of the sheets over the three corners, in coordinates in which the mean planes of the bundles are the coordinate planes"""
import sys, itertools, collections, numpy as np
def orders(l, show=False):
    w = l.split(); n = int(w[0]); H = np.array([[float(x) for x in h.split(',')] for h in w[1:n+1]]); k = n//4
    best = None
    # one sheet of every orbit in bundle 0: choose the element that makes the four mean planes as independent and the bundle as thin as possible
    for c in itertools.product(range(4), repeat=k-1):
        w4 = [0, 2, 1, 3]; B = []
        for b in range(4):          # bundle b = element b applied to bundle 0
            B.append([4*q + w4[(w4[b] + w4[e]) % 4] for q, e in enumerate((0,) + c)])
        for sg in itertools.product((1, -1), repeat=k-1):
            S = (1,) + sg; M = np.array([sum(s*H[i]/np.linalg.norm(H[i]) for s, i in zip(S, bb)) for bb in B])
            if abs(np.linalg.det(M)) < 1e-9: continue
            for _ in range(30):
                I = np.linalg.inv(M); N = []
                for b, bb in enumerate(B): X = np.array([H[i] @ I for i in bb]); X = X/X[:, [b]]; N.append(X.mean(0))
                M2 = np.array(N) @ M
                if not np.isfinite(M2).all() or abs(M2).max() > 1e6: break
                M = M2
            else:
                I = np.linalg.inv(M); X = np.array([H[i] @ I for i in B[0]]); side = np.sign(X[:, 0]); X = X/X[:, [0]]; t = np.abs(X[:, 1:]).max()
                if np.isfinite(t) and (best is None or t < best[0]): best = (t, B, side, X[:, 1:])
    return best
if __name__ == '__main__':
    T = collections.Counter(); ex = {}
    for l in list(open(sys.argv[1]))[:int(sys.argv[2])]:
        r = orders(l)
        if r is None: T['none'] += 1; continue
        t, B, side, X = r; key = []
        for j in range(3): o = np.argsort(X[:, j]); key.append(''.join('+-'[int(side[i] < 0)] + 'abcdef'[i] for i in o))
        T[tuple(key)] += 1; ex.setdefault(tuple(key), (t, B[0], side, X))
    for k, v in T.most_common(6):
        print(v, k); 
        if k in ex: print('   thickness %.3f bundle %s\n' % ex[k][:2], np.array2string(np.column_stack([ex[k][2], ex[k][3]]), precision=4, suppress_small=True).replace('\n', '\n   '))
