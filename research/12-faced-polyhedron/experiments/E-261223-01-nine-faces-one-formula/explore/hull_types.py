# which types of hull facets do known solids have?  types.py FILE...   (planes with rational numbers, cells = masks or sign strings of solid cells)
import json, itertools, sys, collections, numpy as np
from fractions import Fraction as Q
from scipy.spatial import ConvexHull
def det3(a,b,c): return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def load(f):
    d=json.load(open(f)); H=[[Q(str(x)) for x in h] for h in d['planes']]; n=len(H); c=d['cells']
    if isinstance(c[0],str): c=[sum(1<<i for i,x in enumerate(s) if x in '+1') for s in c]
    elif isinstance(c[0],list): c=[sum(1<<i for i,x in enumerate(s) if x>0) for s in c]
    return H,set(c)
def corners(H,S):
    n=len(H); out={}
    for t in itertools.combinations(range(n),3):
        a,b,c=[H[i] for i in t]; D=det3(a,b,c)
        if D==0: continue
        r=[-a[3],-b[3],-c[3]]; M=[a[:3],b[:3],c[:3]]
        x=[det3(*[[r[i] if j==k else M[i][j] for j in range(3)] for i in range(3)])/D for k in range(3)]
        s=[sum(h[j]*x[j] for j in range(3))+h[3] for h in H]
        q=sum(1<<i for i in range(n) if i not in t and s[i]>0)
        loc=[(q|sum(1<<t[k] for k in range(3) if o>>k&1)) in S for o in range(8)]
        if all(any(loc[o]!=loc[o^1<<k] for o in range(8)) for k in range(3)): out[t]=(x,s,sum(loc))
    return out
def facets(C):
    ts=list(C); P=np.array([[float(z) for z in C[t][0]] for t in ts]); m=P.mean(0); P=(P-m)/np.abs(P-m).max(); h=ConvexHull(P); g=collections.defaultdict(set)
    for s,e in zip(h.simplices,h.equations): g[tuple(np.round(e,7))]|=set(s)
    return [[ts[i] for i in s] for s in g.values()]
def kind(F):
    c=set(F[0]).intersection(*map(set,F))
    if c: return 'S%d'%min(c)            # in a face plane
    x=sorted((len(set(a)&set(b)) for a,b in itertools.combinations(F,2)),reverse=True)
    return {(0,0,0):'0',(1,0,0):'1',(1,1,0):'2',(1,1,1):'3',(2,0,0):'4',(2,1,0):'5',(2,1,1):'6'}.get(tuple(x),'?%s'%x)
if __name__=='__main__':
    for f in sys.argv[1:]:
        H,S=load(f); C=corners(H,S); fs=facets(C); k=[kind(F) for F in fs]; sup=[i for i in range(len(H)) if all(C[t][1][i]<=0 for t in C) or all(C[t][1][i]>=0 for t in C)]
        ab=[]
        for p in sup:
            onp={t for t in C if p in t}
            line=[e for e in range(len(H)) if e!=p and (all(C[t][1][e]<=0 for t in onp) or all(C[t][1][e]>=0 for t in onp))]; ab.append('%d:%s'%(p,'A' if line else 'B only'))
        print(f.split('/')[-1],'n',len(H),'corners',len(C),'extreme with one octant',sum(1 for F in fs for t in F if C[t][2] not in (1,7)) == 0,'supporting planes',ab,'facets',dict(collections.Counter(x for x in k if x[0]!='S')))
