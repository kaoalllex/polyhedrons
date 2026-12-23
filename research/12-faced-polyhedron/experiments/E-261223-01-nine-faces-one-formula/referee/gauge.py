from audit import read
from fractions import Fraction
from itertools import combinations
from random import Random

rng=Random(261223)
inf=(0,0,0,1)
def cross(u,v):
    a,b,c=u[:3]
    x,y,z=v[:3]
    return (b*z-c*y,c*x-a*z,a*y-b*x)

def dot(u,v):
    return sum(a*b for a,b in zip(u,v))

def det(a,b,c,d):
    ab=cross(a,b)
    cd=cross(c,d)
    return dot(ab,c)*d[3]-dot(ab,d)*c[3]+dot(cd,a)*b[3]-dot(cd,b)*a[3]

def turn(h):
    x,y,z,d=h
    return (x,-y,-z,d)

def make(order):
    def orbit(h):
        x,y,z,d=h
        if order==2:
            return [h,(-x,-y,z,d)]
        return [h,(z,x,y,d),(y,z,x,d)]
    axis=(0,0,1) if order==2 else (1,1,1)
    def height(h):
        return Fraction(-h[3],dot(h,axis))
    while True:
        r=lambda:rng.randint(-99,99)
        heads=[(r(),r(),r(),r()) for _ in range(9//order)]
        if order==2:
            heads.append((0,0,r(),r()))
        if any(not dot(h,axis) for h in heads):
            continue
        H=sum([orbit(h) for h in heads[:9//order]],[])+heads[9//order:]+[inf]
        zeros={t for t in combinations(range(10),4) if not det(*(H[i] for i in t))}
        if zeros==({(i,i+1,8,9) for i in (0,2,4,6)} if order==2 else set()):
            break
    flipped=order==2 and sum(height(h)<height(heads[-1]) for h in heads[:-1])>2
    if flipped:
        heads=list(map(turn,heads))
    heads=[h if dot(h,axis)>0 else tuple(-x for x in h) for h in heads]
    H=[]
    for h in sorted(heads[:9//order],key=height):
        block=orbit(h)
        if H:
            u=cross(*H[:2])
            for i in range(order):
                if all(dot(u,a)>0 or dot(u,b)<0 for a,b in zip(block,block[1:])):
                    break
                block=block[1:]+block[:1]
            else:
                raise AssertionError
        H+=block
    H+=heads[9//order:]
    masks=[sum(1<<j for j,h in enumerate(H) if height(h)<=v) for v in sorted(set(map(height,H)))[:-1]]
    return H+[inf],flipped,masks

def ok(c,V):
    return any(V[abs(x)]==(x>0) for x in c)

def geometry(H):
    pts={}
    regions=[set() for _ in range(9)]
    far=[set() for _ in range(9)]
    directions={}
    for i,j in combinations(range(9),2):
        u=cross(H[j],H[i])
        directions[i,j]=sum(1<<a for a,h in enumerate(H[:9]) if dot(h,u)>0)
    for t in combinations(range(9),3):
        a,b,c=[H[i] for i in t]
        u,v,w=cross(b,c),cross(c,a),cross(a,b)
        D=dot(a,u)
        if not D:
            continue
        point=tuple(-dot(z,(a[3],b[3],c[3])) for z in zip(u,v,w))+(D,)
        q=pts[t]=sum(1<<j for j,h in enumerate(H[:9]) if dot(point,h)*D>0)
        for i in t:
            j,k=[x for x in t if x!=i]
            regions[i].update([q,q|1<<j,q|1<<k,q|1<<j|1<<k])
    for i,h in enumerate(H[:9]):
        for j,g in enumerate(H[:9]):
            if j==i:
                continue
            u=cross(h,g)
            for s in (-1,1):
                pos=sum(1<<a for a,b in enumerate(H[:9]) if s*dot(u,b)>0)
                neg=sum(1<<a for a,b in enumerate(H[:9]) if s*dot(u,b)<0)
                far[i].update(q for q in regions[i] if q&pos==pos and not q&neg)
    return pts,regions,far,directions

def check(H,S,geo,names,clauses,V):
    pts,regions,far,directions=geo
    absent=0
    for i,(k,a) in enumerate(names[1:],1):
        if k in ('chi','same','true'):
            continue
        if k=='at':
            x=pts[a[:3]]==a[3]
        elif k=='infinity':
            x=directions[a[:2]]==a[2]
        elif k=='cell':
            x=a[0]==S
        elif k=='octant':
            x=(pts[a[:3]]|sum(1<<j for r,j in enumerate(a[:3]) if a[3]>>r&1))==S
        elif k=='edge':
            p,b,c,s=a
            x=(S&~((1<<p)|(1<<b)))==(pts[tuple(sorted(a[:3]))]|s<<c)
        else:
            p,q=a
            e=q in regions[p]
            active=S&~(1<<p)==q
            absent+=k=='active' and active and not e
            x={'exists':e,'active':active,'face':e and active,'hole':e and not active,'unbounded':q in far[p]}[k]
        V[i]=x
    for k in ('b','c'):
        assert all(ok(c,V) for c in clauses[k])
    for c in clauses['p']:
        if not ok(c,V):
            assert all(x>0 and names[x][0]=='edge' for x in c)
    return absent

for order in [2,3]:
    names,clauses=read('C'+str(order))
    V=[None]*len(names)
    V[1]=True
    defs=[(i,k,a) for i,(k,a) in enumerate(names[1:],1) if k in ('chi','same')]
    flips=cells=absent=0
    for trial in range(500):
        H,f,masks=make(order)
        flips+=f
        for i,k,a in defs:
            V[i]=det(*(H[j] for j in a))>0 if k=='chi' else V[a[0]]==V[a[1]]
        assert all(ok(c,V) for c in clauses['g'])
        if trial<6:
            geo=geometry(H)
            for S in masks:
                absent+=check(H,S,geo,names,clauses,V)
                cells+=1
    print(order,'gauges 500 flips',flips,'cells',cells,'active without region',absent)
