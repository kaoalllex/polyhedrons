"""solids (lines 'n planes cells') into the chart with (0, 0, 1, 0) at infinity; those that are not bounded there are left out: chart.py IN OUT"""
import sys, itertools, numpy as np
k = m = 0
with open(sys.argv[2], 'w') as o:
    for l in open(sys.argv[1]):
        w = l.split(); n = int(w[0]); H = np.array([[float(x) for x in h.split(',')] for h in w[1:n+1]]); C = set(map(int, w[w.index('cells')+1:])); T = np.array(list(itertools.combinations(range(n), 3))); m += 1
        A = H[T]; y = np.stack([(-1)**(c+1)*np.linalg.det(np.delete(A, c, axis=2)) for c in range(4)], axis=1); S = (y @ H.T) > 0; good = []
        for t, v, s in zip(T, y, S):
            for sg in (1, -1):
                base = sum(1 << q for q in range(n) if q not in t and (s[q] if sg > 0 else not s[q]))
                if any(base | sum((e >> j & 1) << int(t[j]) for j in range(3)) in C for e in range(8)): good.append(sg*v[2])
        good = np.array(good); f = 1 if (good > 0).all() else -1 if (good < 0).all() else 0
        if f: H[:, 2] *= f; k += 1; o.write(' '.join([w[0]] + [','.join('%.17g' % x for x in h) for h in H] + w[n+1:]) + '\n')
print(sys.argv[1], 'kept', k, 'of', m)
