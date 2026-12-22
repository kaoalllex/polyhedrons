# type of a known solid with a half-turn in the numbering of tsat.  usage: known.py WITNESS.json KEEPPAIRS OUT.fix : writes the signs of all determinants of the first KEEPPAIRS pairs, the invariant plane and infinity; prints PERM and FLIP
import json, sys, itertools
from fractions import Fraction as Q
d=json.load(open(sys.argv[1])); H=[tuple(Q(str(x)) if not isinstance(x,int) else Q(x) for x in h) for h in d['planes']]; keep=int(sys.argv[2])
def norm(h):
    s=next(x for x in h if x); return tuple(x/abs(s) for x in h)
def same(a,b):
    a,b=norm(a),norm(b)
    return 1 if a==b else -1 if a==tuple(-x for x in b) else 0
for ax in range(3):
    im=[]
    for h in H:
        g=tuple(x if i in (ax,3) else -x for i,x in enumerate(h)); r=[(i,same(g,k)) for i,k in enumerate(H) if same(g,k)]
        im.append(r[0] if r else None)
    if all(im): break
else: sys.exit('no half-turn about a coordinate axis')
pairs=[(i,im[i][0]) for i in range(len(H)) if im[i][0]>i]; inv=[i for i in range(len(H)) if im[i][0]==i]
order=[x for p in pairs for x in p]+inv; N=len(H)
# orient the second plane of every pair as the image of the first
K=[]
for p,q in pairs: K+= [H[p],tuple(im[p][1]*x for x in H[q])]
K+=[H[i] for i in inv]; kind=[im[i][1] for i in inv]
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
E=K+[(Q(0),Q(0),Q(0),Q(1))]; use=list(range(2*keep))+list(range(2*len(pairs),N))+[N]; zero=0
with open(sys.argv[3],'w') as f:
    for t in itertools.combinations(use,4):
        x=det([E[i] for i in t])
        if x: f.write(' '.join(map(str,t))+(' 1' if x>0 else ' -1')+'\n')
        else: zero+=1
print(','.join(str(i^1) if i<2*len(pairs) else str(i) for i in range(N)), ','.join(str(2*len(pairs)+k) for k,s in enumerate(kind) if s<0) or '-', 'N',N,'pairs',len(pairs),'invariant',len(inv),'zeros',zero,file=sys.stderr)
print(','.join(str(i^1) if i<2*len(pairs) else str(i) for i in range(N)))
