# FIX file for onesat: the planes of a known solid, plane i replaced by k_i almost equal planes.  Determinants of four planes from four different bundles keep their sign; the rest is free.
# usage: bundle.py WITNESS.json K0,K1,... OUT.fix ; prints N
import json, sys, itertools, random
from fractions import Fraction as Q
d=json.load(open(sys.argv[1])); H=[[Q(str(x)) for x in h] for h in d['planes']]; K=[int(k) for k in sys.argv[2].split(',')]; assert len(K)==len(H)
def det(m):
    m=[list(r) for r in m]; s=Q(1)
    for i in range(4):
        p=next((r for r in range(i,4) if m[r][i]),None)
        if p is None: return Q(0)
        if p!=i: m[i],m[p]=m[p],m[i]; s=-s
        s*=m[i][i]
        for r in range(i+1,4):
            f=m[r][i]/m[i][i]
            for c in range(i,4): m[r][c]-=f*m[i][c]
    return s
H.append([Q(0),Q(0),Q(0),Q(1)]); bun=[i for i,k in enumerate(K) for _ in range(k)]; N=len(bun); bun.append(len(K)); zero=0; val={}
first=[bun.index(i) for i in range(len(K)+1)]
with open(sys.argv[3],'w') as f:
    for t in itertools.combinations(range(N+1),4):
        b=tuple(bun[i] for i in t)
        if len(set(b))<4: continue
        if b not in val: val[b]=det([H[i] for i in b])
        if val[b]: f.write('%d %d %d %d %d\n'%(*t,1 if val[b]>0 else -1))
        else: zero+=1
    # order of the almost equal planes at one corner (their names are free)
    for i,k in enumerate(K):
        o=[j for j in range(len(K)) if j!=i]
        for a,c in itertools.combinations(o,2):
            if all(det([H[i],H[a],H[c],H[x]]) for x in (len(K),)): break
        for p in range(k):
            for q in range(p+1,k):
                t=[first[i]+p,first[i]+q,first[a],first[c]]; s=1
                for x in range(4):
                    for y in range(3-x):
                        if t[y]>t[y+1]: t[y],t[y+1]=t[y+1],t[y]; s=-s
                f.write('%d %d %d %d %d\n'%(*t,s))
# the thick cells keep their state (file OUT.cells: mask, 1 solid or 0 empty)
if len(sys.argv)>4:
    n=len(K); old=set(); solid=set(d['cells'])
    def solve(a,b,c):
        v=[]
        for i in range(4):
            m=[[H[r][j] for j in range(4) if j!=i] for r in (a,b,c)]
            v.append((-1)**i*(m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])))
        return v
    for t in itertools.combinations(range(n),3):
        v=solve(*t)
        if not v[3]: continue
        s=[sum(x*y for x,y in zip(H[i],v))*(1 if v[3]>0 else -1) for i in range(n)]
        if any(s[i]==0 for i in range(n) if i not in t): continue
        q=sum(1<<i for i in range(n) if s[i]>0 and i not in t)
        for o in range(8): old.add(q|sum(1<<t[k] for k in range(3) if o>>k&1))
    with open(sys.argv[4],'w') as f:
        for q in sorted(old): f.write('%d %d\n'%(sum(1<<i for i in range(N) if q>>bun[i]&1),q in solid))
    assert solid<=old,'cells of the solid that are no regions'
print(N,'zeros',zero)
