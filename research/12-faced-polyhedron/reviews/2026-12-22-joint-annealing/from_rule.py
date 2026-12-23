"""A solid of the rule (E-261222-04) as SOLID.json with links, checked exactly, and as input for shape.cpp.
usage: from_rule.py K0,K1,K2,K3 1/EPS 1/DELTA SOLID.json IN.txt D2|C2|C2x|C2y|C1      thick spacings such as 14 5 start well, 100 100 is too thin for shape.cpp"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sizes, eps, delta, solid, text, group = sys.argv[1:]; solid, text = os.path.abspath(solid), os.path.abspath(text); os.chdir(HERE)
sys.path[:0] = [HERE, os.path.join(HERE, '..', '..', 'experiments', 'E-261222-04-the-rule')]
from rule import build
from tocand import solve
d = build([int(k) for k in sizes.split(',')], int(eps), int(delta)); r = solve([tuple(h) for h in d['planes']], set(d['cells']))
assert r and r[1]['all_pairs_adjacent'], 'not a solid with these spacings'
json.dump({'planes': d['planes'], 'links': {str(k): list(l) for k, l in r[0].items()}}, open(solid, 'w')); print(sizes, r[1]['V_E_F_chi'], 'EMBEDDED, all pairs adjacent')
subprocess.run([sys.executable, 'shape_io.py', 'to', solid, text, group], check=True)
