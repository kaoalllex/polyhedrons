"""starts without a symmetry: a pair of sheets along the arc in one of the four bundles of any solid, bundles found by nearness: more.py SOLIDS OUT COUNT SEED [SMALL]      SMALL=1: only the bundles with the fewest sheets"""
import sys, collections, numpy as np
from groups_lib import groups
src = open('ones.py').read(); ns = {}; exec("import numpy as np\n" + src[src.index('def frame'):src.index('def prepare')], ns); frame = ns['frame']
rng = np.random.default_rng(int(sys.argv[4])); small = len(sys.argv) > 5; P = []; S = collections.Counter()
for l in open(sys.argv[1]):
    w = l.split(); n = int(w[0]); H = np.array([[float(x) for x in h.split(',')] for h in w[1:n+1]]); G = [sorted(g) for g in groups(w[1:n+1])]; r = frame(H, G)
    if r is None: S['no frame'] += 1; continue
    t, B, M = r; U = []
    for k, (s, X) in enumerate(B):
        o = [0] if len(s) < 2 else np.argsort((X - X.mean(0)) @ np.linalg.svd(X - X.mean(0))[2][0]); U.append((s[o], X[o]))
    S[tuple(sorted(''.join('+-'[int(x < 0)] for x in s) for s, X in U))] += 1; P.append((n, H, [int(c) for c in w[w.index('cells')+1:]], U, M, t))
print('usable', len(P), 'thickness', np.round(np.quantile([p[5] for p in P], [0, .5, 1]), 3), 'bundles', S.most_common(4))
with open(sys.argv[2], 'w') as f:
    for k in range(int(sys.argv[3])):
        n, H, C, B, M, _ = P[rng.integers(len(P))]; sz = [len(s) for s, X in B]; ok = [b for b in range(4) if sz[b] > 1 and (not small or sz[b] == min(sz))]; b = int(rng.choice(ok)); s, X = B[b]; m = len(s); at = int(rng.integers(1, m)) if rng.random() < .2 else int(rng.choice([1, m - 1])); u, v = np.sort(rng.random(2)); D = X[at] - X[at-1]; no = .15*np.linalg.norm(D); new = []
        for x, sg in ((X[at-1] + u*D, -s[at-1]), (X[at-1] + v*D, s[at-1])): x = x + rng.normal(size=4)*no; x[b] = 1; h = sg*(x @ M); h /= abs(h).max(); new.append(h)
        f.write(' '.join(['60', str(k + 1), '0'] + ['%.17g' % x for h in np.vstack([H, new]) for x in h] + ['-%d' % n] + list(map(str, C))) + ' .\n')
