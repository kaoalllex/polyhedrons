"""Exact sections of polygons on their pairwise intersection lines."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations as choose


def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]


def cross(a,b):
    x,y,z = a[:3]
    u,v,w = b[:3]
    return y*w-z*v, z*u-x*w, x*v-y*u


def diff(p,q):
    return tuple(p[i]*q[3]-q[i]*p[3] for i in range(3))


def point(a,b,c):
    u,v,w = cross(b,c),cross(c,a),cross(a,b)
    d = dot(a,u)
    if not d:
        return None
    s = -1 if d > 0 else 1
    return tuple(s*(a[3]*u[i]+b[3]*v[i]+c[3]*w[i]) for i in range(3))+(abs(d),)


def key(*args):
    return tuple(sorted(args))


def cycle(adj):
    v = next(iter(adj))
    path = [v]
    while True:
        a,b = adj[path[-1]]
        w = b if len(path)>1 and a==path[-2] else a
        if w==v:
            assert len(path)==len(adj), 'split face'
            return path
        assert w not in path, 'bad cycle'
        path.append(w)


def from_cells(P,C,complete=True):
    # A true corner has odd occupancy in the local Boolean cube.
    groups = defaultdict(list)
    for i,j,k in choose(range(len(P)),3):
        p = point(P[i],P[j],P[k])
        if not p:
            continue
        base = sum(1<<l for l,h in enumerate(P) if dot(h,p)+h[3]*p[3]>0)
        a,b,c = 1<<i,1<<j,1<<k
        if sum((base|t) in C for t in (0,a,b,c,a+b,a+c,b+c,a+b+c))%2:
            for pair in ((i,j),(i,k),(j,k)):
                groups[pair].append(((i,j,k),p))
    n = len(P)
    if complete:
        assert len(groups)==n*(n-1)//2, 'missing'
    adj = [defaultdict(list) for _ in P]
    for (i,j),row in groups.items():
        axis = next(t for t,x in enumerate(cross(P[i],P[j])) if x)
        vs = [v for v,p in sorted(row,key=lambda item: Q(item[1][axis],item[1][3]))]
        assert len(vs)%2==0, 'unpaired'
        for a,b in zip(vs[::2],vs[1::2]):
            for f in (i,j):
                adj[f][a].append(b)
                adj[f][b].append(a)
    return [cycle(row) for row in adj]


def edges(row):
    return zip(row[-1:]+row[:-1],row)


def topology(F):
    # Orient polygons by cancellation of directed boundary edges.
    where = defaultdict(list)
    for i,row in enumerate(F):
        assert len(row)==len(set(row))>=3 and all(i in v for v in row)
        for u,v in edges(row):
            where[key(u,v)].append((i,u<v))
    graph = [[] for _ in F]
    for (u,v),ends in where.items():
        (i,a),(j,b) = ends
        assert i!=j and set(u)&set(v)=={i,j}
        graph[i].append((j,a==b))
        graph[j].append((i,a==b))
    flip = {0:False}
    queue = [0]
    for i in queue:
        for j,t in graph[i]:
            if j not in flip:
                queue.append(j)
            assert flip.setdefault(j,flip[i]^t)==flip[i]^t
    assert len(queue)==len(F)
    return [row[::-1] if flip[i] else row for i,row in enumerate(F)]


def sections(F,P,X):
    # Sweep just to the positive side in each polygon. On the line itself
    # keep closed shared segments separately. A transverse event there is a self-hit.
    val = {v:[dot(h,p)+h[3]*p[3] for h in P] for v,p in X.items()}
    for v,row in val.items():
        assert tuple(i for i,d in enumerate(row) if not d)==v, 'four at corner'
    for i,j in choose(range(len(F)),2):
        t = next((k for k,a in enumerate(cross(P[i],P[j])) if a),None)
        if t is None:
            continue
        events = defaultdict(int)
        for bit,f,g in ((1,i,j),(2,j,i)):
            for u,v in edges(F[f]):
                a,b = val[u][g],val[v][g]
                if (a>0)==(b>0):
                    continue
                p,q = X[u],X[v]
                z = Q(b*p[t]-a*q[t],b*p[3]-a*q[3])
                events[z] ^= bit
                if a and b:
                    assert events[z] < 4, 'coincident cuts'
                    events[z] |= 8
                else:
                    assert events[z]<8, 'cut at endpoint'
        runs = []
        for u,v in edges(F[i]):
            if j in u and j in v:
                runs.append(sorted(Q(X[w][t],X[w][3]) for w in (u,v)))
                for w in (u,v):
                    z = Q(X[w][t],X[w][3])
                    assert events[z]<4, 'bad shared edge'
                    events[z] |= 4
        runs.sort()
        assert all(a[1]<b[0] for a,b in zip(runs,runs[1:])), 'overlapping edges'
        state = 0
        for z,e in sorted(events.items()):
            assert not (state&4 and e&8), 'self-hit'
            state ^= e&7
            assert state!=3, 'face overlap'
        assert state==0


def verify(P,faces):
    F = topology(faces)
    X = {v:point(*(P[i] for i in v)) for v in set().union(*F)}
    assert all(X.values()), 'infinite vertex'
    assert len(X)*3==sum(map(len,F))
    sections(F,P,X)
    # At a lexicographic minimum the polygon turns towards its interior.
    pos = {v:tuple(Q(x,p[3]) for x in p[:3]) for v,p in X.items()}
    normal = []
    for i,row in enumerate(F):
        k = min(range(len(row)),key=lambda t:pos[row[t]])
        u,v,w = X[row[k-1]],X[row[k]],X[row[(k+1)%len(row)]]
        a = dot(P[i],cross(diff(v,u),diff(w,v)))
        assert a
        normal.append(tuple(x if a>0 else -x for x in P[i]))
    # At the global extreme the third ray points inward.
    v = min(pos,key=pos.get)
    i,j = v[:2]
    w = next(b if a==v else a for a,b in edges(F[j]) if v in (a,b) and i not in (b if a==v else a))
    sign = 1 if dot(normal[i],diff(X[w],X[v]))<0 else -1
    outward = [tuple(sign*x for x in h) for h in normal]
    convex = {}
    for i,row in enumerate(F):
        for u,v in edges(row):
            j, = (set(u)&set(v))-{i}
            a = dot(cross(outward[i],outward[j]),diff(X[v],X[u]))*sign
            assert a and convex.setdefault(key(u,v),a>0)==(a>0)
    return F,X,outward,convex


def control():
    # Unit octant cut out of the high corner of [0,2]^3.
    planes = [tuple(int(i==j) for j in range(3))+(-k,) for i in range(3) for k in range(3)]
    masks = {x+8*y+64*z for x in (1,3) for y in (1,3) for z in (1,3)}-{219}
    _,X,_,B = verify(planes,from_cells(planes,masks,complete=False))
    assert [v for v in X if not any(c for e,c in B.items() if v in e)]==[(1,4,7)]
    assert sum(not c for c in B.values())==3
