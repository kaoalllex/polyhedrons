"""Integer base planes from a shape log -> all planes in the order of the input solid, exact check. usage: expand.py LOG IN.txt SRC.json OUT.json"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../../code')
from ladder_exact import verify
log, inp, src, out = sys.argv[1:]; l = [x for x in open(log) if x.startswith('M ')][-1]; B = [list(map(int, x.split(','))) for x in re.findall(r'\[([-\d,]+)\]', l)]
w = open(inp).read().split('\n'); n, nb = map(int, w[0].split()); P = []
for r in w[1+nb:1+nb+n]: v = list(map(int, r.split())); P.append([a // 2 * B[v[0]][c ^ 1] if abs(a) == 2 else a * B[v[0]][c] for c, a in enumerate(v[1:5])])
d = json.load(open(src)); L = {int(k): v for k, v in d['links'].items()}; v = verify(P, L); print(log, 'EMBEDDED', v['EMBEDDED'], 'all pairs', v['all_pairs_adjacent'], v['V_E_F_chi']); json.dump({'planes': P, 'links': d['links']}, open(out, 'w'))
