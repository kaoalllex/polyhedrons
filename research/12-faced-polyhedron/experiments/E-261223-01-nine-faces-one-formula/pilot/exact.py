# weights of the thin bundles -> integer planes, the same cells, exact check.  usage: exact.py IN.json OUT.json [1/eps]
import sys, json
from fractions import Fraction as Q
from math import lcm
d=json.load(open(sys.argv[1])); K=d['K']; inv=int(sys.argv[3]) if len(sys.argv)>3 else 1000
N=sum(K); bun=[b for b,k in enumerate(K) for _ in range(k)]
pl=[]
for p in range(N):
    H=[Q(x).limit_denominator(10**6) for x in d['H'][bun[p]]]; w=[Q(x).limit_denominator(10**6) for x in d['w'][str(p)]] if str(p) in d['w'] else [Q(0)]*4
    h=[a+b/inv for a,b in zip(H,w)]; m=1
    for x in h: m=lcm(m,x.denominator)
    pl.append([int(x*m) for x in h])
json.dump({'planes':pl,'cells':d['cells']},open(sys.argv[2],'w'))
