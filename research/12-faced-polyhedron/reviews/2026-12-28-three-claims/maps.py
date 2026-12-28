"""Root a map at a flag. Keep ties to recover every possible half-turn."""
from collections import Counter
from geometry import Q, key, dot, cross, diff, edges
from hashlib import sha256


def rooted(F):
    # Index oriented boundaries once. A root determines all neighbour origins.
    d = { (u,v):(i,k) for i,row in enumerate(F) for k,(u,v) in enumerate(edges(row)) }
    twin = [[d[v,u] for u,v in edges(row)] for row in F]
    size = list(map(len,F))
    least = min(size)
    best = None
    roots = []
    for i,m in enumerate(size):
        if m!=least:
            continue
        for start in range(m):
            for s in (1,-1):
                order = [i]
                idx = {i:(0,start)}
                word = []
                for f in order:
                    w = [size[f]]
                    for t in range(size[f]):
                        j,k = twin[f][(idx[f][1]+s*t)%size[f]]
                        if j not in idx:
                            idx[j] = len(order),k
                            order.append(j)
                        a,b = idx[j]
                        w.extend((a, s*(k-b)%size[j]))
                    word.extend(w)
                    if best and word>best[:len(word)]:
                        break
                else:
                    if word!=best:
                        roots = []
                        best = word
                    roots.append((order,s))
    first,orientation = roots[0]
    perms = [dict(zip(first,row)) for row,s in roots[1:] if s==orientation]
    return tuple(best),[p for p in perms if all(p[p[i]]==i for i in p)]


def legacy(word):
    # Only for the old lists for which full maps were not deposited.
    return sha256(repr(word).encode()).hexdigest()[:12]


def rotation(X,p):
    # An involution is a rotation iff all chords have a common perpendicular bisector line.
    seq = [(x,X[key(*(p[i] for i in v))]) for v,x in X.items()]
    a,b = seq[0]
    d = diff(a,b)
    if not any(d):
        return
    for x,y in seq:
        h = cross(d,diff(x,y))
        if any(h):
            break
    else:
        return
    for x,y in seq:
        if dot(h,diff(x,y)):
            return
        delta = tuple(u*y[3]*b[3]+v*x[3]*a[3] for u,v in zip(diff(x,a),diff(y,b)))
        if any(cross(h,delta)):
            return
    return h


def inspect(data):
    F,X,N,B = data
    n = len(F)
    assert (2-n+len(X)//2)%2==0
    g = (2-n+len(X)//2)//2
    word,perms = rooted(F)
    count = Counter(v for e in B if B[e] for v in e)
    bad = [v for v in X if not count[v]]
    axes = []
    for p in perms:
        h = rotation(X,p)
        if not h:
            continue
        fixed = sum(p[i]==i for i in p)
        assert fixed==n%2
        hits = {}
        mult = Counter()
        for (u,v),cv in B.items():
            i,j = sorted(set(u)&set(v))
            if p[i]!=j:
                continue
            mult[i]+=1
            if key(*(p[k] for k in u))!=v:
                continue
            assert i not in hits
            k, = set(u)-set(v)
            l, = set(v)-set(u)
            enter = dot(N[k],diff(X[u],X[v]))<0
            assert enter==(dot(N[l],diff(X[v],X[u]))<0)
            assert (not cv and enter)==(count[u]==0)==(count[v]==0)
            assert (cv and not enter)==(count[u]==3)==(count[v]==3)
            hits[i] = Q(dot(h,X[u]),X[u][3]),min(k,p[k]),cv,enter
        assert len(mult)==n//2 and set(hits)=={i for i,m in mult.items() if m%2}
        silent = n//2-len(hits)
        c = len(hits)+fixed
        assert (2*g+2-c)%4==0 and 2*g+2>=c
        order = sorted(hits,key=hits.get)
        cases,exceptions = Counter(),[]
        # Also test the reading that includes silent plane pairs in the order.
        plane_order = {}
        for i in mult:
            a = dot(N[i],h)
            x,y = next(iter(X.items()))
            u = X[key(*(p[k] for k in x))]
            plane_order[i] = -Q(dot(N[i],y)*u[3]+dot(N[i],u)*y[3]+2*N[i][3]*y[3]*u[3],a*y[3]*u[3])
        for i in order:
            z,j,cv,enter = hits[i]
            end = i in (order[0],order[-1])
            cases[end,cv,enter]+=1
            if cv and not enter and plane_order[i] not in (min(plane_order.values()),max(plane_order.values())):
                cases['silent beyond']+=1
            if cv!=enter and not (end and cv):
                exceptions.append((i,p[i],j,cv,enter))
        codes = []
        if not silent:
            for seq in (order,order[::-1]):
                codes.append(''.join(str(seq.index(hits[i][1])+1) for i in seq)+'-'+
                             ''.join('c' if hits[i][2] else 'r' for i in seq))
        axes.append((silent,cases,exceptions,codes))
    return word,g,bad,axes
