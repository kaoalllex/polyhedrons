"""Pieces of the faces of a state (line format) in exact arithmetic: for every plane with several pieces the size of each piece and the neighbours that only this piece gives.  usage: parts.py FILE [MAX]"""
import sys, itertools, collections
from fractions import Fraction as F
def read(l):
    a,h,c=l.split('|')[:3]; w=a.split(); n=int(w[0]); H=[]
    for p in w[1:n+1]:
        v=[F(float(x)) for x in p.split(',')]; H.append(v)
    if n%2 and H[-1][0]==H[-1][2]: H[-1]=[y*(1+F(k,10**9)) for y,k in zip(H[-1],(1,-2,3,5))]      # a plane fixed by the half-turn meets every swapped pair at infinity; moved a little
    return H,[F(float(x)) for x in h.split(',')],set(map(int,c.split()))
def det3(a,b,c): return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def cross(a,b,c): return [(-1)**j*det3(*[[r[i] for i in range(4) if i!=j] for r in (a,b,c)]) for j in range(4)]
def pieces(H,h,S):
    n=len(H); V={}; full=(1<<n)-1; inf=0
    for t in itertools.combinations(range(n),3):
        v=cross(*[H[i] for i in t]); s=sum(a*b for a,b in zip(v,h)); assert s!=0; s=1 if s>0 else -1; y=[s*sum(a*b for a,b in zip(v,H[i])) for i in range(n)]
        assert all(y[i]!=0 for i in range(n) if i not in t); V[t]=(sum(1<<i for i in range(n) if i not in t and y[i]>0),[a*s for a in v])
    # edges on every plane: segments of the line (p,q); two corners are joined when they are neighbours on the line; here: walk along each line in affine order
    adj=[collections.defaultdict(set) for _ in range(n)]; pair=collections.defaultdict(list)
    for p,q in itertools.combinations(range(n),2):
        pts=[]
        for r in range(n):
            if r in (p,q): continue
            t=tuple(sorted((p,q,r))); m,v=V[t]; w=sum(a*b for a,b in zip(v,h)); pts.append((t,m,r,[a/w for a in v]))
        # order along the line
        d=None; a0=pts[0][3]; far=max(pts,key=lambda z:sum(abs(float(x-y)) for x,y in zip(z[3],a0))); d=[x-y for x,y in zip(far[3],a0)]; k=next(i for i in range(4) if d[i]!=0); pts.sort(key=lambda z:(z[3][k]-a0[k])/d[k])
        for z1,z2 in zip(pts,pts[1:]):
            # cell pattern of the segment: signs of the others between z1 and z2: from corner z1 with the sign of z1's own plane taken from z2
            m=z1[1]|(z2[1]>>z1[2]&1)<<z1[2]; f=[(m|(o&1)<<p|(o>>1)<<q) in S for o in range(4)]
            if sum(f)%2: pair[p,q].append((z1[0],z2[0])); adj[p][z1[0]].add(z2[0]); adj[p][z2[0]].add(z1[0]); adj[q][z1[0]].add(z2[0]); adj[q][z2[0]].add(z1[0])
    out=[]
    for p in range(n):
        left=set(adj[p]); P=[]
        while left:
            st=[left.pop()]; c={st[0]}
            while st:
                x=st.pop()
                for y in adj[p][x]:
                    if y not in c: c.add(y); left.discard(y); st.append(y)
            nb=collections.Counter()
            for x in c:
                for y in adj[p][x]:
                    if x<y: o=[r for r in set(x)&set(y) if r!=p][0]; nb[o]+=1
            P.append((len(c),nb))
        out.append(sorted(P,key=lambda z:-z[0]))
    return out,pair,V
if __name__=='__main__':
    L=[l for l in open(sys.argv[1]) if l.strip()][:int(sys.argv[2]) if len(sys.argv)>2 else 99]
    for i,l in enumerate(L):
        H,h,S=read(l); n=len(H); out,pair,V=pieces(H,h,S); miss=[t for t in itertools.combinations(range(n),2) if t not in pair]; verts={x for e in pair.values() for s in e for x in s}
        print(f'state {i}: planes {n}, corners {len(verts)}, edges {sum(map(len,pair.values()))}, pairs without an edge {miss}, pieces {[len(o) for o in out]}')
        for p,o in enumerate(out):
            if len(o)>1:
                for k,(c,nb) in enumerate(o):
                    rest=collections.Counter(); [rest.update(x[1]) for j,x in enumerate(o) if j!=k]; print('   plane',p,'signs',''.join('+' if x>0 else '-' for x in H[p]),'piece with',c,'corners, neighbours',sorted(nb),'only here',[q for q in sorted(nb) if q not in rest])
