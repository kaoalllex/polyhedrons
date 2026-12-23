"""All signs of some planes of a known solid (the arrangement is given, only the cells are unknown).  usage: subset.py OUTDIR < list ; a line: CASE FILE PLANES (old names, new order); writes CASE.fix, prints CASE and the number of planes"""
import sys, itertools, functools
sys.path.insert(0, sys.path[0])
from grow import read, det4, sg, INF
from bundle import sign
@functools.lru_cache(maxsize=2)
def signs(f):
    H, _ = read(f); n = len(H); E = H + [INF]; return n, {t: sg(det4([E[i] for i in t])) for t in itertools.combinations(range(n+1), 4)}
for l in sys.stdin:
    c, f, p = l.split(); n, X = signs(f); p = [int(x) for x in p.split(',')]; N = len(p); q = p + [n]
    with open(f'{sys.argv[1]}/{c}.fix', 'w') as h:
        for t in itertools.combinations(range(N+1), 4):
            s = sign(X, *[q[i] for i in t])
            if s: h.write('%d %d %d %d %d\n' % (*t, s))
    print(c, N, flush=True)
