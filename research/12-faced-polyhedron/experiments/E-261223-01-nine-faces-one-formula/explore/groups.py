# all rotations of a group as permutations of the planes (normals are carried to normals).  usage: groups.py GROUP ORBITS OUT ; orbits: g free, z normal along the z axis, x normal along the x axis (a half-turn axis of D3), t normal along (1,1,1)
import numpy as np, sys, math
def rot(ax,t):
    ax=np.array(ax)/np.linalg.norm(ax); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
t=math.tau; gens={'1':[],'C2':[rot([0,0,1],t/2)],'C3':[rot([0,0,1],t/3)],'D2':[rot([0,0,1],t/2),rot([1,0,0],t/2)],'D3':[rot([0,0,1],t/3),rot([1,0,0],t/2)],'T':[rot([0,0,1],t/2),rot([1,1,1],t/3)]}[sys.argv[1]]
G=[np.eye(3)]
for a in G:
    for b in gens:
        c=b@a
        if not any(np.allclose(c,d) for d in G): G.append(c)
rng=np.random.default_rng(5); H=[]
for o in sys.argv[2].split(','):
    h={'g':lambda:rng.normal(size=4),'z':lambda:np.array([0,0,1.,.7]),'x':lambda:np.array([1.,0,0,.7]),'t':lambda:np.array([1.,1,1,.7])}[o]()
    for a in G:
        y=np.array([*(a@h[:3]),h[3]])
        if not any(np.allclose(y,k) for k in H): H.append(y)
n=len(H)
with open(sys.argv[3],'w') as f:
    for a in G: f.write(' '.join(str(next(j for j in range(n) if np.allclose(np.array([*(a@H[i][:3]),H[i][3]]),H[j]))) for i in range(n))+'\n')
print(n,len(G))
