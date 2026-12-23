from check import *
import random
rng=random.Random(23)


def canon(h,r):
    if r==2:
        def cross(a,b):
            return a[0]*b[1]-a[1]*b[0]
        for j in (2,4,6):
            if cross(h[0],h[j])<0:h[j],h[j+1]=h[j+1],h[j]
        if cross(h[2],h[4])<0:
            h=[(a,-b,z,d) for a,b,z,d in h]
            for j in (2,4,6):h[j],h[j+1]=h[j+1],h[j]
        return h
    def key(q):
        return [det([q[u],q[u+1],q[v+p],(0,0,0,1)])>0
                for i in (3,6) for u,v in ((0,i),(i,0)) for p in range(3)]
    def pick(f,j,k):
        q=[]
        for i in (0,3+j,6+k):
            a,b,z,d=h[i]
            q+=orbit((a,f*b,z,d),3)
        return q
    return min((pick(*p) for p in product((1,-1),range(3),range(3))),key=key)


for r in (3,2):
    for notch in (False,True):
        name=('A' if r==3 else 'B')+('concave' if notch else 'convex')
        up='000111111' if r==3 else '000011111'
        inner=mask(i for i,d in enumerate(up) if d=='0')
        group=mask(range(r,2*r)) if notch else 0
        def rule(s):
            bad=s^inner
            return not (bad&~group) and (not group or bad&group!=group)
        for i in range(1000):
            x=[2*rng.randint(-10,10) for _ in range(2*(9//r))]
            x+=[0,5,8] if r==3 else [0,2,7,9,5]
            h=canon(planes(x,9,r),r)
            try:result=check(h,r,up,rule=rule,save=name+'.pin')
            except AssertionError:continue
            assert result[3]!=notch and result[-1]>0
            print(name,result, [h[j] for j in range(0,9,r)])
            break
        else:raise ValueError(name)
