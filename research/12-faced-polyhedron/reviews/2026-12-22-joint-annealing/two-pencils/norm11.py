"""The 11-face solid in the frame of the two pencils: projective map fixed by the two axes, cluster y shrunk by t1, transverse scale s.  Writes one line: planes and solid cells."""
import json, math, sys, itertools
import numpy as np
sys.argv=[sys.argv[0]]
import shrink as S
from middle import polys, inside
from ladder_exact import verify
q=[list(p) for p in S.par]; q[2][0]+=180; q[2][2]*=-1; g1=[1,3]
c1=(sum(q[k][0] for k in g1)/2,sum(q[k][1] for k in g1)/2); t1=1e-4
for k in g1: q[k][0]=c1[0]+t1*(q[k][0]-c1[0]); q[k][1]=c1[1]+t1*(q[k][1]-c1[1])
H=np.array(S.planes(q,S.z5)); z1=c1[1]; z2=-.5; f1,f2=math.radians(c1[0]),math.radians(c1[0]+90)
B=np.array([[math.cos(f2),math.cos(f1)],[math.sin(f2),math.sin(f1)]]); Bi=np.linalg.inv(B)
best=None
for s,sp in itertools.product((1e-2,-1e-2),repeat=2):
    N=[]
    for h in H:
        al,be=Bi@h[:2]; qq=(-h[3]-h[2]*z2)/(z1-z2); p=h[2]-qq; N.append([al,s*be,p+sp*qq,p-sp*qq])
    N=np.array(N); N/=np.linalg.norm(N[:,:3],axis=1)[:,None]
    try: r=verify([list(h) for h in N],S.L)
    except Exception as e: r={'EMBEDDED':str(e)[:50]}
    print('signs',s,sp,'embedded',r['EMBEDDED']); 
    if r['EMBEDDED'] is True: best=N
if best is not None:
    N=best; n=11; Q=polys(N,S.L); rng=np.random.default_rng(3); pts=[]
    cells=set(); V=[]
    for t in itertools.combinations(range(n),3):
        A=N[list(t)][:,:3]
        if abs(np.linalg.det(A))<1e-12: continue
        V.append((t,np.linalg.solve(A,-N[list(t)][:,3])))
    # centre of a cell: mean of its vertices
    import collections
    C=collections.defaultdict(list)
    for t,p in V:
        v=N[:,:3]@p+N[:,3]; m=sum(1<<i for i in range(n) if i not in t and v[i]>0)
        for o in range(8): C[m|sum(1<<t[a] for a in range(3) if o>>a&1)].append(p)
    for m,ps in C.items():
        if len(ps)<4: continue
        c=np.mean(ps,axis=0); v=N[:,:3]@c+N[:,3]
        if sum(1<<i for i in range(n) if v[i]>0)!=m: continue
        if inside(c,N,Q,rng) and inside(c,N,Q,rng): cells.add(m)
    open('eleven.txt','w').write(str(n)+' '+' '.join(','.join('%.17g'%x for x in h) for h in N)+' cells '+' '.join(map(str,sorted(cells)))+'\n'); print('cells',len(cells))
