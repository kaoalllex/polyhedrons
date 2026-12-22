"""Invariants of D2 solutions in the corner: orbit M = (1+a,1-a,b,g), orbits p_j = (l(1+A),l(1-A),m(1+B),m(1-B)), s=m/l.
gauge: A shift, B shift, s scale.  Prints A_j-a, (B_j-B_k)*s?, b/s2, g/s2, s ratios"""
import sys, math, collections
from classify import solid_of, canon
import known
nm = {canon(known.ALL[k]()[1]): k for k in ('P1', 'P2', 'RV', 'MZ')}
out = []
for f in sys.argv[1:]:
    for l in open(f):
        w = l.split(); n = int(w[0]); H = [list(map(float, x.split(','))) for x in w[1:n+1]]; O = []
        for j in range(0, n, 4):
            a, b, c, d = H[j]; c4 = [(a, b, c, d), (a, -b, -c, d), (-a, b, -c, d), (-a, -b, c, d)]; c4 = [[t*x for x in h] for h in c4 for t in (1, -1)]
            # choose the representative with a,b > 0; of the two such, c+d>0 where possible
            r = [h for h in c4 if h[0] > 0 and h[1] > 0]; r.sort(key=lambda h: -(h[2]+h[3])); O.append(r[0])
        small = min(range(len(O)), key=lambda j: abs(O[j][2]) + abs(O[j][3])); M = O.pop(small); O.sort(key=lambda h: (h[2]+h[3])/(h[0]+h[1])); r = solid_of(l); name = nm.get(canon(r[1]), 'new') if r else '?'
        s = [(h[2]+h[3])/(h[0]+h[1]) for h in O]; A = [(h[0]-h[1])/(h[0]+h[1]) for h in O]; B = [(h[2]-h[3])/(h[2]+h[3]) for h in O]; a = (M[0]-M[1])/(M[0]+M[1]); t = 2/(M[0]+M[1]); b, g = M[2]*t, M[3]*t
        # b and g relative to gauge s: divide by s[0]
        v = [A[j]-a for j in range(len(O))] + [B[j]-B[0] for j in range(1, len(O))] + [b/s[0], g/s[0]]; u = max(map(abs, v)); out.append((name, [round(x/u, 3) for x in v], 'log s', [round(math.log10(s[j]/s[0]), 2) for j in range(1, len(O))], 'log unit %.2f' % math.log10(u)))
c = collections.Counter((o[0], ''.join('+' if x > 0 else '-' for x in o[1])) for o in out); print(len(out), 'solutions'); [print(k, v) for k, v in sorted(c.items())]
for o in sorted(out, key=lambda o: (o[0], ''.join('+' if x > 0 else '-' for x in o[1])))[::max(1, len(out)//45)]: print(*o)
