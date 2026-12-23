"""Independent check of the theorem in ../PROOF.md, written by a second AI system (Codex) from the definitions in section 1, without project code.

Exact line sweeps in the barycentric chart L0 + ... + L3 = 1, delta = 1e-16, eps = 1e-32. For every size: general position, bounded, no alternation
around an edge line, three faces at every vertex, one simple polygon per plane, all pairs adjacent, V = n(n-2)/2, the places named in section 7,
and that every new polygon of section 6 meets the union of the earlier ones in one arc."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, lcm

D = 10**16  # delta = 1/D, eps = delta**2


def plane(x, i, k):
    h = [F(0)] * 4
    h[x] = F(1)
    if i < k:
        slope = g(i)
        f = F(9, 10) - slope/5 + slope*slope/100
        h[x^1], h[x^2], h[x^3] = f + slope, f - 1, f
        h[x] = F(D**(i+1))
    den = lcm(*(v.denominator for v in h))
    return tuple(int(v*den) for v in h)


def null(a, b, c):
    u, v, w, x, y, z = (a[i]*b[j] - b[i]*a[j] for i, j in combinations(range(4), 2))
    p, q, r, s = c
    return (x*s-y*r+z*q, -v*s+w*r-z*p, u*s-w*q+y*p, -u*r+v*q-x*p)


def connected(graph):
    todo = [next(iter(graph))]
    seen = set()
    while todo:
        t = todo.pop()
        if t not in seen:
            seen.add(t)
            todo.extend(graph[t])
    return len(seen) == len(graph)


def g(i):
    return F(-1,10) if i == 1 else F(3,2)-F(1,i)


def corner(i):
    return F(1,5)-(g(i)+g(i+1))/100


def cut(K,x,i,u,j):
    k = K[x]
    if x == u:
        if i == 1:
            a = F(1,5)
        elif i == k-1:
            a = corner(i-1)-F(1,1000)
        else:
            a = (corner(i-1)+corner(i))/2
        return x^1,a,None
    d = x^u
    if d == 2:
        if (i == k) == (j == K[u]):
            return x^1,F(1,2),3 if i == k else 1
        return x^1,F(6,5) if i == k else F(-1,5),1
    end = (i == k or (d == 3 and i == 1))
    other = (j == K[u] or (d == 3 and j == 1))
    if end == other:
        return x^2,F(1,2),3 if end else 1
    if end:
        return cut(K,u,j,x,i)

    def intercept(t):
        if not t:
            return 1
        v = g(t)
        f = F(9,10)-v/5+v*v/100
        return f if d == 1 else (f+v)/(1+v)
    return x^2,(intercept(i)+intercept(i-1))/2,1 if i%2 else 3


def witnesses(K, H, names, solid):
    for a,b in combinations(range(len(H)),2):
        axis,value,want = cut(K,*names[a],*names[b])
        row = tuple((j==axis)*value.denominator-value.numerator for j in range(4))
        q = null(H[a],H[b],row)
        assert sum(q)
        mask = 0
        for c,h in enumerate(H):
            if c in (a,b):
                continue
            sign = sum(s*t for s,t in zip(q,h))*sum(q)
            assert sign
            mask |= (sign<0)<<c
        count = sum(solid(mask|s) for s in (0,1<<a,1<<b,(1<<a)|(1<<b)))
        assert count in (1,3) and (want is None or count == want), (K,a,b,count,want)


def rank(i, k, label):
    # Section 6, table order. Zero denotes infinity.
    r, y, z, p = label
    if r == (i+1 if i < k else 0):
        if z:
            return 6 if y else 4 if p else 5
        return 3 if y else 2 if p > 1 else p
    if r:
        return 12 if z else 11
    return 7 if i % 2 == 0 else 8 if y and not z else 9 if p else 10


def check(K):
    assert max(K) <= 40 and all(k >= 2 and k%2 == 0 for k in K)
    names = [(x, i) for x, k in enumerate(K) for i in range(1, k+1)]
    H = [plane(x, i, K[x]) for x, i in names]
    n = len(H)
    offsets = [sum(K[:x]) for x in range(4)]

    def first(m, x):
        bits = (m >> offsets[x]) & ((1 << K[x])-1)
        return (bits & -bits).bit_length()

    @lru_cache(None)
    def solid(m):
        a,b,c,d = (first(m, x) for x in range(4))
        if max(a,b,c,d) == 0 or any(i > 1 and i%2 for i in (a,b,c,d)):
            return False
        return all((i != 1 and j != 1) or max(i,j) >= 2 for i,j in ((a,d),(b,c)))

    def label(a, m):
        x, i = names[a]
        return tuple(first(m, x^j) for j in range(4))

    witnesses(K,H,names,solid)
    vertices = {}
    for t in combinations(range(n), 3):
        q = null(*(H[a] for a in t))
        assert sum(q)
        vertices[t] = q

    # Each atomic segment records the two boundary sectors in each plane.
    faces = [defaultdict(set) for _ in H]
    patches = [defaultdict(set) for _ in H]
    seams = [defaultdict(set) for _ in H]
    links = defaultdict(list)
    for a,b in combinations(range(n), 2):
        direction = null(H[a], H[b], (1,1,1,1))
        axis = next(j for j in range(4) if direction[j])
        events = []
        mask = 0
        for c,h in enumerate(H):
            if c in (a,b):
                continue
            t = tuple(sorted((a,b,c)))
            q = vertices[t]
            slope = sum(x*y for x,y in zip(direction,h))
            if (slope > 0) == (direction[axis] > 0):
                mask |= 1 << c
            events.append((F(q[axis],sum(q)), t, c))
        events.sort()
        A,B = 1<<a, 1<<b
        adjacent = False
        prev = None
        for pos,t,c in events + [(None,None,None)]:
            v,w,x,y = (solid(mask|s) for s in (0,A,B,A|B))
            if not prev or not t:
                assert not any((v,w,x,y)), ('solid ray',a,b)
            else:
                assert last < pos, ('four planes',prev,t)
                assert not (v == y != w == x), ('alternation',a,b)
                edge = (v+w+x+y)%2
                if edge:
                    adjacent = True
                    for end,other in ((prev,t),(t,prev)):
                        links[end].append((a,b))
                        for sheet in (a,b):
                            faces[sheet][end].add(other)
                for sheet,bit,left,right in ((a,B,v!=w,x!=y),(b,A,v!=x,w!=y)):
                    here = set()
                    if left:
                        here.add(label(sheet,mask))
                    if right:
                        here.add(label(sheet,mask|bit))
                    for key in here:
                        patches[sheet][key].update((prev,t))
                    if len(here) == 2:
                        seams[sheet][frozenset(here)].add((prev,t))
            if t:
                mask ^= 1 << c
                prev,last = t,pos
        assert adjacent, ('missing pair',a,b)

    V = 0
    for t,pairs in links.items():
        if len(pairs) == 3:
            assert set(pairs) == set(combinations(t,2))
            V += 1
        else:
            assert len(pairs) == 2 and pairs[0] == pairs[1]
    assert V == n*(n-2)//2
    for a,G in enumerate(faces):
        assert all(len(v) == 2 for v in G.values()) and connected(G), ('cycle',a)
        x,i = names[a]
        old = set()
        for key in sorted(patches[a],key=lambda q:(rank(i,K[x],q),q)):
            if old:
                arc = defaultdict(set)
                for pair,segments in seams[a].items():
                    if key in pair and pair <= old | {key}:
                        for u,v in segments:
                            arc[u].add(v)
                            arc[v].add(u)
                common = patches[a][key] & set.union(*(patches[a][o] for o in old))
                assert set(arc) == common, ('isolated touch',names[a],key,common-set(arc))
                assert arc and connected(arc) and sorted(map(len,arc.values())) == [1,1]+[2]*(len(arc)-2)
            old.add(key)
    assert solid.cache_info().currsize == sum(comb(n,j) for j in range(4))
    return n,V,3*V//2,comb(n,2),sum(map(len,patches))


if __name__ == '__main__':
    print('K  n V E pairs pieces')
    for K in [(2,2,2,2),(2,4,6,8),(8,2,2,2),(2,2,2,10),(4,8,2,6),
              (4,4,4,4),(2,2,4,4),(10,12,4,6),(40,2,2,2)]:
        print(K,*check(K),flush=True)

    cases = [k for k in product(range(2,11,2),repeat=4)
             if k == min(tuple(k[i^j] for i in range(4)) for j in range(4))]
    for k in cases:
        check(k)
    print('OK',len(cases),'XOR orbits, 625 sizes')
