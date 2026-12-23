# nested scales inside a bundle: orbit 4 | orbit 1 | orbits 2, 3
import os
import numpy as np
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'limit_test.py')).read().split("rng=np.random")[0].replace("print(np.round(rep,4))",""))
base=np.array([1.5170185,1.99598745,1.15032864]); u=U(base); 
b0=base; ref=np.sign(dets(planes(1e-2*u)))
def sc(u): return int((np.sign(dets(planes(u)))!=ref).sum())
print('start',sc(1e-2*u))
def nested(d1,d2,perm=(3,0,1,2),wt=(1/3,1/3,1/3)):
    a,b,c,d=[u[i] for i in perm]           # a far, b middle, c,d closest
    m=(c+d)/2; return m
rng=np.random.default_rng(1)
# u4 = v + w1, u1 = v + d1*w2, u2,3 = v + d1*d2*(+-w3/2) + shift; shifts of the inner clusters are free at the scale of the outer one
best=(10**9,None)
import itertools
for it in range(3000):
    a,b,c,d=u[3],u[0],u[1],u[2]
    x=rng.normal(size=6)*(1.0 if it%2 else .3)
    v=c+(b-c)*x[0]+(d-c)*x[1]              # centre of the inner cluster {1,2,3} within its span
    w1=a-v; bb=b-v; cc=c-v; dd=d-v
    m=cc+(dd-cc)*x[2]                      # centre of {2,3}
    def make(d1,d2): return np.array([v+d1*bb, v+d1*(m+d2*(cc-m)), v+d1*(m+d2*(dd-m)), v+w1])
    s=sc(1e-2*make(1e-2,1e-1))
    if s<best[0]: best=(s,(v,w1,bb,m,cc,dd),x)
    if s==0: break
print('nested',best[0]); v,w1,bb,m,cc,dd=best[1]
for d1 in (1,.1,.01,.001):
    print(d1,[sc(1e-2*make2) for make2 in [np.array([v+d1*bb, v+d1*(m+d2*(cc-m)), v+d1*(m+d2*(dd-m)), v+w1]) for d2 in (1,.3,.1,.03,.01)]])
# the three lines in the plane x+y+z+1=0 of the bundle: values of the differences at the triangle's vertices and zeros on the three edge lines
V={'V1':(1,-1,-1),'V2':(-1,1,-1),'V3':(-1,-1,1)}
M={'M1':(-1,0,0),'M2':(0,-1,0),'M3':(0,0,-1)}
for nm,w in (('4-(1)',w1-bb*0),('1-(23)',bb-m),('2-3',cc-dd)):
    w=w/np.abs(w).max(); print(nm,'w',np.round(w,3),' at V:',[round(float(np.dot(w,p)),3) for p in V.values()],' at M:',[round(float(np.dot(w,p)),3) for p in M.values()])
