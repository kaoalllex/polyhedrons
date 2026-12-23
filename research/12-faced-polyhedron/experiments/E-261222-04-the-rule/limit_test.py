# Is the 16-face solid in the limit where the 16 planes form four bundles?  Scale the deviations from a common base plane by eps and compare the signs of all 4x4 determinants.
import numpy as np, itertools, sys, os
l=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../reviews/2026-12-22-joint-annealing/hits/a9_D2_g.g.g.g_1402_91047.txt')).read().split('\n')[0].split()
n=int(l[0]); H=np.array([[float(x) for x in p.split(',')] for p in l[1:n+1]])
rep=H[::4]; rep=rep/rep[:,3:4]; print(np.round(rep,4))
D2=np.array([[1,1,1,1],[1,-1,-1,1],[-1,1,-1,1],[-1,-1,1,1]],float)
Q=np.array(list(itertools.combinations(range(n),4)))
def planes(u): return np.concatenate([np.concatenate([1+u,np.ones((len(u),1))],1)[i:i+1]*D2 for i in range(len(u))])
def dets(P): return np.linalg.det(P[Q])
sg=np.sign(rep[0,:3])
def U(base): return rep[:,:3]/base-1
rng=np.random.default_rng(0)
b0=rep[:3,:3].mean(0); ref=np.sign(dets(planes(U(b0))))
def score(base,eps): 
    d=dets(planes(eps*U(base))); return int((np.sign(d)!=ref).sum())
best=(10**9,None)
for it in range(4000):
    b=(b0 if it<2000 else best[1])*(1+(.3 if it<2000 else .03)*rng.normal(size=3)); s=score(b,1e-3)
    if s<best[0]: best=(s,b)
print('4-subsets',len(Q),'sign changes in the limit, best base',best); 
b=best[1]
for e in (1,.8,.6,.4,.2,.1,.01,.001): print(e,score(b,e),end=' | ')
print(); print('u=',np.round(U(b),4))
