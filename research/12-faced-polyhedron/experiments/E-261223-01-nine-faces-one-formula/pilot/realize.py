# From a type (signs of the thin determinants) to rational planes, then an exact check of the solid.
# usage: realize.py FILE OUTPREFIX   FILE = stdout of tsat2
import sys, random, json, math
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
def det(a): return np.linalg.det(a)
f=[l.split() for l in open(sys.argv[1])]
names=None
for l in f:
    if l[0]=='names':
        i=l.index('limits'); names=[tuple(map(int,x.split(','))) for x in l[1:i]]; H=np.array([list(map(float,x.split(','))) for x in l[i+1:]]); continue
    K=list(map(int,l[0].split(','))); sg=np.array([1 if c=='+' else -1 for c in l[l.index('type')+1]]); cells=list(map(int,l[l.index('cells')+1:]))
    N=sum(K); bun=[b for b,k in enumerate(K) for _ in range(k)]+[len(K)]
    last={b:sum(K[:b+1])-1 for b in range(len(K))}
    free=[p for p in range(N) if p!=last[bun[p]]]; idx={p:i for i,p in enumerate(free)}
    # leading coefficient of the determinant of four sheets, a polynomial in the w's
    def rows(t):
        B=[bun[x] for x in t]; out=[]; first={}
        for x,b in zip(t,B):
            if b in first: out.append(('d',x,first[b]))
            else: first[b]=x; out.append(('H',b))
        return out
    R=[rows(t) for t in names]
    def W(w,p): return w[idx[p]] if p in idx else np.zeros(4)
    def value(w,r):
        M=np.array([H[z[1]] if z[0]=='H' else W(w,z[1])-W(w,z[2]) for z in r]); n=np.linalg.norm(M,axis=1); return det(M)/max(1e-300,np.prod(n))
    def grad_rows(w,r):   # linear form of the determinant in each difference row
        M=np.array([H[z[1]] if z[0]=='H' else W(w,z[1])-W(w,z[2]) for z in r]); return M
    best=None; rnd=np.random.default_rng(1)
    for attempt in range(400):
        w=rnd.normal(size=(len(free),4))
        for p in free: w[idx[p]]*= math.exp(-1.5*abs(rnd.normal()))
        for it in range(60):
            v=np.array([value(w,r) for r in R]); bad=(v*sg<=1e-4).sum()
            if best is None or bad<best[0]: best=(bad,w.copy(),(v*sg).min())
            if bad==0: break
            # one bundle at a time: a linear program in its sheets (maximal margin, other bundles fixed)
            b=rnd.integers(len(K)); 
            if K[b]<2: continue
            ps=[p for p in free if bun[p]==b]; p0=ps[rnd.integers(len(ps))]
            A=[];rhs=[]
            for r,s in zip(R,sg):
                use=[i for i,z in enumerate(r) if z[0]=='d' and (z[1]==p0 or z[2]==p0)]
                if not use: continue
                M=np.array([H[z[1]] if z[0]=='H' else W(w,z[1])-W(w,z[2]) for z in r]); 
                # determinant as an affine function of the row p0 (multilinear; if p0 enters two rows it is still affine)
                base=w[idx[p0]].copy(); f0=None
                def F(x):
                    w[idx[p0]]=x; M=np.array([H[z[1]] if z[0]=='H' else W(w,z[1])-W(w,z[2]) for z in r]); return det(M)
                z0=F(np.zeros(4)); g=np.array([F(e)-z0 for e in np.eye(4)]); w[idx[p0]]=base
                nn=np.linalg.norm(g)+1e-300; A.append(list(-s*g/nn)+[1.0]); rhs.append(s*z0/nn)
            res=linprog([0,0,0,0,-1],A_ub=A,b_ub=rhs,bounds=[(-10,10)]*4+[(None,1)],method='highs')
            if res.status==0 and rnd.random()<.9: w[idx[p0]]=res.x[:4]+rnd.normal(size=4)*1e-3*max(0,res.x[4])
            else: w[idx[p0]]=rnd.normal(size=4)*math.exp(-1.5*abs(rnd.normal()))
        if best[0]==0: break
    print(l[0],'solution',l[l.index('solution')+1],'wrong signs',best[0],'smallest value %.3g'%best[2],'attempts',attempt+1)
    if best[0]==0:
        json.dump({'K':K,'H':H[:-1].tolist(),'w':{str(p):best[1][idx[p]].tolist() for p in free},'cells':cells},open(f"{sys.argv[2]}{l[l.index('solution')+1]}.json",'w'))
