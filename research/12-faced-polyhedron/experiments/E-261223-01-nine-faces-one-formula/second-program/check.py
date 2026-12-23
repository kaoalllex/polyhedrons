from itertools import combinations, product
from fractions import Fraction
from collections import defaultdict
from pathlib import Path
import sys


def det(rows):
    a,b,c,d=rows
    def minor(x,y,i,j):
        return x[i]*y[j]-x[j]*y[i]
    return sum(s*minor(a,b,i,j)*minor(c,d,k,l) for i,j,k,l,s in (
        (0,1,2,3,1),(0,2,1,3,-1),(0,3,1,2,1),
        (1,2,0,3,1),(1,3,0,2,-1),(2,3,0,1,1)))


def bits(t):
    return [i for i in range(10) if t>>i&1]


def mask(xs):
    return sum(1<<i for i in xs)


def subs(t):
    full=t
    while True:
        yield t
        if not t:return
        t=(t-1)&full


def orbit(h,r):
    a,b,z,t=h
    if r==2:return [h,(-a,-b,z,t)]
    # Coordinates are (x,y/sqrt(3),z); the actual second normal entry is b/sqrt(3).
    return [h,((-a-b)//2,(3*a-b)//2,z,t),((-a+b)//2,(-3*a-b)//2,z,t)]


def planes(x,n,r):
    m=n//r
    h=[]
    for i in range(m):
        a,b=x[2*i:2*i+2]
        if r==3:assert (a+b)%2==0
        h.extend(orbit((a,b,1,-x[2*m+i]),r))
    if n%r:h.append((0,0,1,-x[-1]))
    return h


def check(h,r,up,rule=None,model=None,save=None):
    n=len(h)
    I=range(n)
    H=h+[(0,0,0,1)]*(10-n)
    def rot(p,t):
        return mask(i//r*r+(i+p)%r if i<n//r*r else i for i in bits(t))
    def D(*q):
        return det([H[i] for i in q])
    out=['up '+up]
    ds={}
    for q in combinations([*I,9],4):
        t=mask(q)
        d=D(*q)
        forced=r==2 and n%2 and q[2:]==(n-1,9) and q[0]//2==q[1]//2
        assert (d==0)==bool(forced)
        if d and t==min(rot(p,t) for p in range(r)):
            ds[t]=int(d>0)
            out.append(f'd {t} {int(d>0)}')
    occ={}
    if model:
        for row in Path(model).read_text().splitlines():
            tag,*a=row.split()
            if tag=='d':assert ds.pop(int(a[0]))==int(a[1])
            if tag=='o':
                t,b,v=map(int,a)
                for p in range(r):
                    key=rot(p,t),rot(p,b)
                    assert occ.setdefault(key,v)==v
        assert not ds
    cells={}
    vertices=set()
    for q in combinations(I,3):
        d=D(*q,9)
        if not d:continue
        t=mask(q)
        base=mask(i for i in I if i not in q and D(*q,i)*d>0)
        for b in subs(t):
            s=b|base
            if rule:occ[t,b]=int(rule(s))
            v=occ[t,b]
            assert cells.setdefault(s,v)==v
            if (t,b)==min((rot(p,t),rot(p,b)) for p in range(r)):
                out.append(f'o {t} {b} {v}')
        for b in subs(t):
            for i in q:
                if b>>i&1:continue
                assert (occ[t,b]-occ[t,b|1<<i])*(1 if up[i]=='1' else -1)>=0
        essential=sum(any(occ[t,b]!=occ[t,b^(1<<i)] for b in subs(t)) for i in q)
        if essential==3:
            assert sum(occ[t,b] for b in subs(t)) in (1,3,5,7), (t,[(b,occ[t,b]) for b in subs(t)])
            vertices.add(t)
    graph=[defaultdict(set) for _ in I]
    edges=0
    missing=[]
    for i,j in combinations(I,2):
        ij=mask((i,j))
        order=[k for k in I if k not in (i,j) and D(i,j,k,9)]
        anchor=order[0]
        order.sort(key=lambda k:Fraction(-D(i,j,anchor,k),D(i,j,anchor,9)*D(i,j,k,9)))
        prev=[0]*4
        start=None
        count=0
        for k in order:
            t=ij|1<<k
            sides=[[occ[t,b|a] for b in subs(ij)] for a in (0,1<<k)]
            if D(i,j,k,9)<0:sides.reverse()
            left,right=sides
            assert prev==left
            prev=right
            if sum(left)%2!=sum(right)%2:
                assert t in vertices
                if start is None:start=t
                else:
                    for f in (i,j):
                        graph[f][start].add(t)
                        graph[f][t].add(start)
                    start=None
                    edges+=1
                    count+=1
        assert not any(prev) and start is None
        if not count:missing.append((i,j))
    for i,g in enumerate(graph):
        assert g and set(g)=={t for t in vertices if t>>i&1}
        assert all(len(adj)==2 for adj in g.values())
        todo=[next(iter(g))]
        seen=set()
        while todo:
            t=todo.pop()
            if t not in seen:
                seen.add(t)
                todo.extend(g[t])
        assert seen==set(g)
    reach={0}
    for _ in I:
        reach.update(j for j in I if any((min(i,j),max(i,j)) not in missing for i in reach))
    assert len(reach)==n
    assert 2*edges==3*len(vertices)
    g=Fraction(2-n+edges-len(vertices),2)
    assert g>=0 and g.denominator==1
    convex=all(not v or all((s>>i&1)!=int(up[i]) for i in I) for s,v in cells.items())
    if save:Path(save).write_text('\n'.join(out)+'\n')
    return (len(vertices),edges,int(g),convex,len(missing))


if __name__=='__main__':
    for name in sys.argv[1:]:
        up=Path(name).read_text().splitlines()[0].split()[1]
        x=list(map(int,Path(name+'.xyz').read_text().split()))
        r=3 if name.startswith('A') else 2
        result=check(planes(x,len(up),r),r,up,model=name,save=name+'.pin')
        print(name,result)
        if len(up)<9:assert result=={7:(14,21,1,False,0),8:(24,36,3,False,0)}[len(up)]
