# permutations and side changes of the planes for a rotation group.  usage: grp.py GROUP ORBITS, orbits like g,g,z  (g: free orbit, z: the plane z = 0, a: plane through the x axis, p: plane across the x axis)
import numpy as np, sys, math
def rot(ax,t):
    ax=np.array(ax)/np.linalg.norm(ax); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
t=math.tau; gens={'C2':[rot([0,0,1],t/2)],'C3':[rot([0,0,1],t/3)],'D2':[rot([0,0,1],t/2),rot([1,0,0],t/2)],'D3':[rot([0,0,1],t/3),rot([1,0,0],t/2)],'T':[rot([1,1,1],t/3),rot([0,0,1],t/2)]}[sys.argv[1]]
rng=np.random.default_rng(3); H=[]
def find(h,L):
    for i,k in enumerate(L):
        for s in (1,-1):
            if np.allclose(h,s*k,atol=1e-9): return i,s
    return None
for o in sys.argv[2].split(','):
    h={'g':lambda:rng.normal(size=4),'z':lambda:np.array([0,0,1.,0]),'a':lambda:np.array([0,*rng.normal(size=2),0]),'p':lambda:np.array([1.,0,0,rng.normal()])}[o]()
    orb=[h]; 
    for k in orb:
        for R in gens:
            x=np.array([*(R@k[:3]),k[3]])
            if find(x,orb) is None: orb.append(x)
    H+=orb
P=[];F=[]
for R in gens:
    im=[find(np.array([*(R@k[:3]),k[3]]),H) for k in H]; P.append(','.join(str(i) for i,_ in im)); F.append(','.join(str(im[a][0]) if False else str(a) for a in range(len(H)) if im[a][1]<0))
print(len(H),';'.join(P),';'.join(F))
