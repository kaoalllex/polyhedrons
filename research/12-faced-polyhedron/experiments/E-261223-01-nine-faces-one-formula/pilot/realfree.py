# all signs free: from the chirotope found by tsat (one bundle, m = 1) to planes with the same signs, then integers.  usage: realfree.py FILE OUTPREFIX SECONDS [SEED]
import sys, json, time, itertools, math
import numpy as np
from scipy.optimize import minimize
f=[l.split() for l in open(sys.argv[1])]; names=None; T=float(sys.argv[3]); rng=np.random.default_rng(int(sys.argv[4]) if len(sys.argv)>4 else 1)
P24=[(p,(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))) for p in itertools.permutations(range(4))]
def run(names,sg,N):
    Q=np.array(names); E=N+1; t0=time.time(); best=None
    def unpack(x): 
        H=np.vstack([x.reshape(N,4),[0,0,0,1]]); return H
    def f(x,tau):
        H=unpack(x); n=np.linalg.norm(H,axis=1,keepdims=True); U=H/n; M=U[Q]                      # k x 4 x 4
        # cofactors
        C=np.empty_like(M)
        for i in range(4):
            r=[a for a in range(4) if a!=i]
            for j in range(4):
                c=[b for b in range(4) if b!=j]; A=M[:,r][:,:,c]
                C[:,i,j]=(-1)**(i+j)*(A[:,0,0]*(A[:,1,1]*A[:,2,2]-A[:,1,2]*A[:,2,1])-A[:,0,1]*(A[:,1,0]*A[:,2,2]-A[:,1,2]*A[:,2,0])+A[:,0,2]*(A[:,1,0]*A[:,2,1]-A[:,1,1]*A[:,2,0]))
        d=(M[:,0]*C[:,0]).sum(1)*sg; z=np.clip(-(d-tau)/tau,-50,50); L=np.logaddexp(0,z); w=-1/(1+np.exp(-z))/tau*sg
        G=np.zeros((E,4)); np.add.at(G,Q.ravel(),(C*w[:,None,None]).reshape(-1,4)); G=G/n; G-= (G*U).sum(1,keepdims=True)*U
        return L.sum(),G[:N].ravel(),d
    tries=0
    while time.time()-t0<T:
        tries+=1; x=rng.normal(size=4*N)
        for tau in (.1,.03,.01,.003,.001):
            r=minimize(lambda x:f(x,tau)[:2],x,jac=True,method='L-BFGS-B',options=dict(maxiter=300)); x=r.x; d=f(x,tau)[2]; bad=int((d<=0).sum())
            if best is None or (bad,-d.min())<best[:2]: best=(bad,-d.min(),x.copy())
            if bad==0: break
        if best[0]==0: break
    return best,tries,unpack(best[2]),time.time()-t0
for l in f:
    if l[0]=='names': i=l.index('limits'); names=[tuple(map(int,x.split(','))) for x in l[1:i]]; continue
    N=int(l[0]); sg=np.array([1. if c=='+' else -1. for c in l[l.index('type')+1]]); cells=list(map(int,l[l.index('cells')+1:])); k=l[l.index('solution')+1]
    # with a symmetry only one determinant of every orbit is listed: PERM expands them
    import os
    if os.environ.get('PERM'):
        g=list(map(int,os.environ['PERM'].split(',')))+[N]; full={}
        for q,s in zip(names,sg):
            z=list(q); t=s
            for _ in range(60):
                o=sorted(z); p=sum(z[i]>z[j] for i in range(4) for j in range(i+1,4))%2; v=-t if p else t
                assert full.setdefault(tuple(o),v)==v; z=[g[a] for a in z]
        nm=sorted(full); s2=np.array([full[q] for q in nm])
    else: nm,s2=names,sg
    assert len(nm)==math.comb(N+1,4)
    b,tries,H,t=run(nm,s2,N); print(l[0],'solution',k,'wrong signs',b[0],'of',len(nm),'smallest %.2g'%-b[1],'starts',tries,'%.0f s'%t,flush=True)
    if b[0]==0:
        H=H[:N]/np.abs(H[:N]).max(axis=1,keepdims=True); json.dump({'planes':[[int(round(x*10**9)) for x in h] for h in H],'cells':cells},open(f"{sys.argv[2]}{k}.json",'w'))
