"""Raw solids (planes + cells) -> JSON with links after an exact check. usage: conv.py RAW OUTDIR PART PARTS"""
import sys, json, os
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H0, H0 + '/../../code']
from tocand import solve
raw, out, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); os.makedirs(out, exist_ok=True)
for i, l in enumerate(open(raw)):
    if i % b != a: continue
    w = l.split(); n = int(w[0]); P = [[float(x) for x in p.split(',')] for p in w[1:n+1]]; cells = set(map(int, w[n+2:]))
    r = solve([tuple(int(round(x * 10**12)) for x in p) for p in P], cells)
    if not r: print(i, 'not valid'); continue
    L, v = r; miss = sum(1 for x in range(n) for y in range(x) if y not in L[x])
    json.dump({'planes': P, 'links': {str(k): list(x) for k, x in L.items()}, 'cells': sorted(cells), 'chi': v['V_E_F_chi'], 'missing': miss}, open('%s/%03d.json' % (out, i), 'w'))
