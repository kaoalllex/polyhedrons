# FIX file: the planes of a known solid keep all their signs; EXTRA more planes are free.  usage: extra.py WITNESS.json EXTRA OUT.fix ; prints the number of planes
import json, sys, itertools
from fractions import Fraction as Q
d=json.load(open(sys.argv[1])); H=[[Q(str(x)) for x in h] for h in d['planes']]; n=len(H); N=n+int(sys.argv[2])
def det3(a,b,c): return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def det4(m): return sum((-1)**j*m[0][j]*det3(*[[r[k] for k in range(4) if k!=j] for r in m[1:]]) for j in range(4))
E=H+[[0,0,0,1]]; idx=list(range(n))+[N]; z=0
with open(sys.argv[3],'w') as f:
    for t in itertools.combinations(range(n+1),4):
        x=det4([E[i] for i in t])
        if x: f.write('%d %d %d %d %d\n'%(*[idx[i] for i in t],1 if x>0 else -1))
        else: z+=1
print(N,'zeros',z)
