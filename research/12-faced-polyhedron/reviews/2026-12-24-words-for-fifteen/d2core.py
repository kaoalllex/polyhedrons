"""Solids with coordinate half-turns -> core coordinates with the half-turn a <-> c, b <-> d.  Needs numpy.

    python3 d2core.py ../2026-12-22-joint-annealing/families/12-faces-16-solids.txt > OUT"""
import itertools, sys
import numpy as np
from common import cells, inner
def readv(f):
    for line in open(f):
        w=line.replace('|',' ').split(); 
        if not w: continue
        n=int(w[0]); P=[tuple(map(float,x.split(','))) for x in w[1:1+n]]; C=set(map(int,w[w.index('cells')+1:])); yield n,P,C
tot=0
for no,(n,P,C) in enumerate(readv(sys.argv[1])):
    S=cells(P); C=C&S; sg=inner(P,C,S); Q=[np.array(p)*(-1 if sg>>i&1 else 1) for i,p in enumerate(P)]; CI={c^sg for c in C}
    cores=[K for K in itertools.combinations(range(n),4) if all(sum(not c>>p&1 for p in K)<=1 for c in CI)]
    for ax,D in enumerate(((-1,-1,1,1),(-1,1,-1,1),(1,-1,-1,1))):
        g=[]
        for q in Q:
            r=q*np.array(D); m=[j for j,s in enumerate(Q) if np.allclose(s/np.linalg.norm(s),r/np.linalg.norm(r),atol=1e-6)]; g.append(m[0] if len(m)==1 else -1)
        if -1 in g: print(no,ax,'no half-turn',file=sys.stderr); continue
        for K in cores:
            if any(g[k] not in K or g[k]==k for k in K): print(no,ax,'core not kept',file=sys.stderr); continue
            p=K[0]; q=[k for k in K if k not in(p,g[p])][0]
            for a,b,c,d in ((p,q,g[p],g[q]),(p,g[q],g[p],q)):
                M=np.array([Q[a],Q[b],Q[c],Q[d]]).T; co=[np.linalg.solve(M,Q[i]) for i in range(n)]; h=np.linalg.solve(M,np.array([0,0,0,1.]))
                rest=[i for i in range(n) if i not in(a,b,c,d)]; sheet=[i for i in rest if co[i][0]>0 and co[i][1]>0 and co[i][2]<0 and co[i][3]<0]; other=[i for i in rest if co[i][0]<0 and co[i][1]<0 and co[i][2]>0 and co[i][3]>0]
                if len(sheet)+len(other)!=len(rest): continue
                if not (abs(h[0]/h[2]-1)<1e-6 and abs(h[1]/h[3]-1)<1e-6 and min(h)>0): print(no,ax,'infinity',h,file=sys.stderr); continue
                names=[a,b,c,d]; new=[tuple(float(i==j) for j in range(4)) for i in range(4)]
                for i in sheet: names+= [i,g[i]]; v=co[i]/h; v=v/abs(v).max(); new+=[tuple(v),(v[2],v[3],v[0],v[1])]
                CC=sorted(sum((c1>>names[j]&1)<<j for j in range(n)) for c1 in CI)
                S1=cells(new); assert set(CC)<=S1,('cells do not fit')
                print('%d %s | 1,1,1,1 | %s | 0'%(n,' '.join(','.join('%.17g'%x for x in v) for v in new),' '.join(map(str,CC)))); tot+=1
print(tot,'plane sets with cells',file=sys.stderr)
