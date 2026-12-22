"""For every DIR/*.flat* of flat.cpp: replace the two flat faces by one and check the result exactly. usage: mergecheck.py DIR   (needs the DIR/NNN.json of conv.py)"""
import sys, os, json, glob
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H0, H0 + '/../../code']
from links2cells import cells
from tocand import solve
cyc = {'z': [0, 1, 2], 'x': [1, 2, 0], 'y': [2, 0, 1]}
for f in sorted(glob.glob(sys.argv[1] + '/*.flat*')):
    w = open(f).read().split('\n'); n = len([l for l in w if len(l.split()) == 4]); H = [list(map(float, l.split())) for l in w[:n]]; a, b = map(int, w[n].split())
    src = f.split('.fin')[0]; L = {int(k): v for k, v in json.load(open(src[:-2] + '.json'))['links'].items()}; S = 10**12
    P = [[round(x * S) for x in h] for h in H]; C = cells(P, L); rest = [i for i in range(n) if i not in (a, b)]; s = 1 if H[a][2] > 0 else -1; z0 = -H[a][3] / H[a][2]
    Q = [P[i] for i in rest] + [[0, 0, S, -round(z0 * S)]]; new = set()
    for c in C:
        x, y = (c >> a & 1), (c >> b & 1)
        if x == y: new.add(sum((c >> i & 1) << t for t, i in enumerate(rest)) | ((x if s > 0 else 1 - x) << len(rest)))
    r = solve([tuple(h) for h in Q], new); print(f.split('/')[-1], 'cells', len(C), '->', len(new), 'merged solid:', None if not r else (r[1]['V_E_F_chi'], 'pairs not adjacent', sum(1 for x in range(n-1) for y in range(x) if y not in r[0][x])))
