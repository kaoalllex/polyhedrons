"""Which pairs are missing in D2 near-misses with 16 faces.  Orbits are renamed 1..4 by increasing s, planes p+,p- (near e), q+,q- (near e').
prints type of the missing pair orbit and the order of A and B"""
import sys, itertools, collections, numpy as np
from classify import solid_of, canon
cnt = collections.Counter(); seen = {}
for f in sys.argv[1:]:
    for l in open(f):
        w = l.split(); n = int(w[0]); H = np.array([list(map(float, x.split(','))) for x in w[1:n+1]]); r = solid_of(l)
        if r is None: continue
        L = r[1]; k = n // 4; inf = []
        for j in range(k):
            a, b, c, d = H[4*j]; c4 = [t * np.array(h) for h in [(a, b, c, d), (a, -b, -c, d), (-a, b, -c, d), (-a, -b, c, d)] for t in (1, -1)]; g = [h for h in c4 if h[0] > 0 and h[1] > 0]; g.sort(key=lambda h: -(h[2]+h[3])); h = g[0]; inf.append(((h[2]+h[3])/(h[0]+h[1]), (h[0]-h[1])/(h[0]+h[1]), (h[2]-h[3])/(h[2]+h[3]), j))
        inf.sort(); rank = {t[3]: i+1 for i, t in enumerate(inf)}; name = {}
        for j in range(k):
            for i in range(4):
                h = H[4*j+i]; near = h[0]*h[1] > 0; sg = '+' if h[2]*np.sign(h[0]) > 0 else '-'; name[4*j+i] = ('p' if near else 'q') + str(rank[j]) + sg
        miss = [p for p in itertools.combinations(range(n), 2) if p[1] not in L[p[0]]]; A = [t[1] for t in inf]; B = [t[2] for t in inf]; oA = ''.join(str(i+1) for i in np.argsort(A)); oB = ''.join(str(i+1) for i in np.argsort(B))
        if oA > oA[::-1]: oA = oA[::-1]
        E = sum(map(len, L.values())) // 2; ms = ' '.join(sorted({tuple(sorted((name[a][:2] if name[a][0] == 'p' else name[a][:2], name[b][:2]))) .__str__() for a, b in miss})); ms2=' '.join(sorted(name[a]+'-'+name[b] for a,b in miss)); key = (E, len(miss), ms2, 'A ' + oA, 'B ' + oB); cnt[key] += 1; seen.setdefault(key, set()).add(canon(L))
for k_, v in cnt.most_common(40): print(v, 'types', len(seen[k_]), *k_)
