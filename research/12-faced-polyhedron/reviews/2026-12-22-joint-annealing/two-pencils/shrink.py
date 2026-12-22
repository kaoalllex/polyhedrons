"""Does the 11-face solid survive when its planes are pushed towards two pencils?  Pair k = (r cos f, r sin f, 1, -z) and its half-turn image: direction f, height z, slope r.
Two clusters of pairs are shrunk in f and z by the factor t (two factors: t1 for cluster 1, t2 for cluster 2).  The type stays fixed; exact embedding check."""
import json, sys, itertools, math
R='/Users/a.konyaev/src/my/polyhedrons/research/12-faced-polyhedron/'
sys.path.insert(0, R+'code')
from ladder_exact import verify
W=json.load(open(R+'witnesses/s1_11_genus8.json')); L={int(k):v for k,v in W['links'].items()}; P=W['planes']
par=[]
for k in range(5):
    a,b,c,d=[x/P[2*k][2] for x in P[2*k]]; f=math.atan2(b,a); r=math.hypot(a,b)
    f%=math.pi*2
    if f>=math.pi: f-=math.pi; r=-r
    par.append([math.degrees(f),-d,r])
z5=-P[10][3]/P[10][2]
print('pair: direction, height, slope'); [print(k,'%.1f %.3f %.3f'%tuple(p)) for k,p in enumerate(par)]; print('fixed plane height',z5)
def planes(par,z5):
    H=[]
    for f,z,r in par:
        a,b=r*math.cos(math.radians(f)),r*math.sin(math.radians(f)); H+=[[a,b,1,-z],[-a,-b,1,-z]]
    H.append([0,0,1,-z5]); return [[x/math.sqrt(h[0]**2+h[1]**2+h[2]**2) for x in h] for h in H]
def ok(par,z5):
    try: r=verify(planes(par,z5),L)
    except Exception as e: return False
    return r['EMBEDDED'] and r['all_pairs_adjacent']
if __name__=='__main__':
    print('start embedded',ok(par,z5))
    g1=[1,3]; g2=[0,2,4]
    # directions of cluster 2 around 150 degrees: pair 2 (14 deg) counted as 194
    q=[list(p) for p in par]
    if q[2][0]<90: q[2][0]+=180; q[2][2]*=-1
    print('start again',ok(q,z5))
    c1=(sum(q[k][0] for k in g1)/2,sum(q[k][1] for k in g1)/2); c2=(sum(q[k][0] for k in g2)/3,(sum(q[k][1] for k in g2)+z5)/4)
    print('centres',c1,c2)
    for t1,t2 in [(x,1) for x in (.9,.7,.5,.3,.1,.03,.01)]+[(1,x) for x in (.95,.9,.8,.7,.5,.3,.1)]+[(x,x) for x in (.9,.8,.5,.2)]:
        p=[list(x) for x in q]
        for k in g1: p[k][0]=c1[0]+t1*(q[k][0]-c1[0]); p[k][1]=c1[1]+t1*(q[k][1]-c1[1])
        for k in g2: p[k][0]=c2[0]+t2*(q[k][0]-c2[0]); p[k][1]=c2[1]+t2*(q[k][1]-c2[1])
        for w,zz in (('F in 2',c2[1]+t2*(z5-c2[1])),('F fixed',z5)): print('t1 %.2f t2 %.2f %s: embedded %s'%(t1,t2,w,ok(p,zz)))
