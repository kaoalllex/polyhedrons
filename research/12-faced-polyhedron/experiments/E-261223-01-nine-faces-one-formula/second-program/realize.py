import numpy as np
from scipy.optimize import minimize
import sys
name=sys.argv[1]
ls=open(name).read().splitlines()
n=len(ls[0].split()[1])
m=n//2
data=[list(map(int,l.split()[1:])) for l in ls if l.startswith('d ')]
idx=np.array([[i for i in range(10) if t>>i&1] for t,v in data])
sign=np.array([v*2-1 for t,v in data])
def planes(x):
    p=np.zeros((10,4))
    p[:n,2]=1
    p[9,3]=1
    p[:2*m:2,:2]=x[:2*m].reshape(m,2)
    p[1:2*m:2,:2]=-p[:2*m:2,:2]
    p[:2*m,3]=-np.repeat(x[2*m:3*m],2)
    if n%2:p[n-1,3]=-x[-1]
    return p
def obj(x):
    d=np.linalg.det(planes(x)[idx])*sign
    return np.sum(np.minimum(d-1,0)**2)+1e-4*x.dot(x)
rng=np.random.default_rng(42)
for _ in range(50):
    x=rng.normal(size=2*m+(n+1)//2)
    x[2*m:3*m]=np.arange(m)-1
    res=minimize(obj,x,method='BFGS',tol=1e-5)
    for k in (1,2,3,5,10,20,50,100,1000):
        z=np.rint(res.x*k).astype(int)
        if min(np.linalg.det(planes(z)[idx])*sign)>.5:
            print(*z)
            open(name+'.xyz','w').write(' '.join(map(str,z))+'\n')
            exit()
raise ValueError(name)
