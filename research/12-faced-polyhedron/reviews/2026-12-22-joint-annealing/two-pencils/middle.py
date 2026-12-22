"""Pattern of solid cells around the axis of a tight pencil: rows = sectors between its planes (all half-planes), columns = intervals of the axis between the cuts with the other planes."""
import json, math, sys, itertools
import numpy as np
sys.argv=[sys.argv[0]]
import shrink as S
def vertices(H,L):
    V={}
    for X,l in L.items():
        for i in range(len(l)):
            t=tuple(sorted((X,l[i],l[(i+1)%len(l)])))
            if t not in V: A=np.array([H[k][:3] for k in t]); V[t]=np.linalg.solve(A,-np.array([H[k][3] for k in t]))
    return V
def polys(H,L):
    V=vertices(H,L); return {X:[V[tuple(sorted((X,l[i],l[(i+1)%len(l)])))] for i in range(len(l))] for X,l in L.items()}
def inside(p,H,Q,rng):
    """parity of the crossings of a random ray with the face polygons"""
    d=rng.normal(size=3); c=0
    for X,q in Q.items():
        h=np.array(H[X]); den=h[:3]@d; t=-(h[:3]@p+h[3])/den
        if t<=0: continue
        y=p+t*d; k=int(np.argmax(abs(h[:3]))); ax=[a for a in range(3) if a!=k]; z=[(v[ax[0]],v[ax[1]]) for v in q]; a,b=y[ax[0]],y[ax[1]]; w=False
        for (x1,y1),(x2,y2) in zip(z,z[1:]+z[:1]):
            if (y1>b)!=(y2>b) and a<x1+(x2-x1)*(b-y1)/(y2-y1): w=not w
        c+=w
    return c%2
if __name__=='__main__':
    q=[list(p) for p in S.par]; q[2][0]+=180; q[2][2]*=-1; g1=[1,3]
    c1=(sum(q[k][0] for k in g1)/2,sum(q[k][1] for k in g1)/2); t1=1e-3
    for k in g1: q[k][0]=c1[0]+t1*(q[k][0]-c1[0]); q[k][1]=c1[1]+t1*(q[k][1]-c1[1])
    print('embedded at t1=0.001:',S.ok(q,S.z5)); H=S.planes(q,S.z5); Q=polys(H,S.L); rng=np.random.default_rng(1)
    n=np.array([math.cos(math.radians(c1[0])),math.sin(math.radians(c1[0])),0]); ez=np.array([0,0,1.]); e=np.cross(n,ez); o=np.array([0,0,c1[1]])   # axis: o + s e
    cuts=sorted((-(H[j][:3]@o+H[j][3])/(np.array(H[j][:3])@e),j) for j in range(11) if j not in (2,3,6,7) and abs(np.array(H[j][:3])@e)>1e-9); print('cuts of the axis:',[(round(s,3),j) for s,j in cuts])
    ang=sorted((math.atan2(-(np.array(H[j][:3])@n)*sg,(np.array(H[j][:3])@ez)*sg)%(2*math.pi),j) for j in (2,3,6,7) for sg in (1,-1))
    print('half-planes (angle from n towards z):',[(round(math.degrees(a)),j) for a,j in ang])
    ss=[cuts[0][0]-1]+[(a[0]+b[0])/2 for a,b in zip(cuts,cuts[1:])]+[cuts[-1][0]+1]
    for (a,j),(b,k) in zip(ang,ang[1:]+[(ang[0][0]+2*math.pi,ang[0][1])]):
        m=(a+b)/2; row=[inside(o+s*e+.03*(math.cos(m)*n+math.sin(m)*ez),H,Q,rng) for s in ss]; print('sector %4d..%4d between %d and %d: %s'%(math.degrees(a),math.degrees(b),j,k,''.join('#' if x else '.' for x in row)))
