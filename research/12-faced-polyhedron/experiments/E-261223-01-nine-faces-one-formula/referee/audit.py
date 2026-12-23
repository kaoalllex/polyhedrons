from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from random import Random

def link(mask):
    # On a sphere, each separating quadrant is an arc between signed axes.
    graph = defaultdict(list)
    for k in range(3):
        for o in range(8):
            if o & (1 << k) or ((mask >> o) ^ (mask >> (o | 1 << k))) & 1 == 0:
                continue
            a, b = [(j, (o >> j) & 1) for j in range(3) if j != k]
            graph[a].append((b,k))
            graph[b].append((a,k))
    if not graph:
        return True
    if any(len(x) != 2 for x in graph.values()):
        return False
    start = v = next(iter(graph))
    prev = None
    labels = []
    while True:
        u,k = next(e for e in graph[v] if e[0] != prev)
        labels.append(k)
        prev,v = v,u
        if v == start:
            break
    runs = [k for i,k in enumerate(labels) if labels[i-1] != k]
    return len(labels) == len(graph) and len(runs) == len(set(runs))

pictures = {m for m in range(256) if link(m)}
print('links',len(pictures),sorted(Counter(m.bit_count() for m in pictures).items()))
def orbit(m):
    for p in permutations(range(3)):
        for f in range(8):
            yield sum(1 << sum(((o^f)>>p[i]&1)<<i for i in range(3)) for o in range(8) if m>>o&1)
print('classes', sorted(Counter(min(orbit(m)) for m in pictures).items()))

def read(group):
    names = [None]
    for row in open(group+'.names'):
        i,k,*a = row.split()
        if i == 'kinds':
            kinds=k
            break
        assert int(i) == len(names)
        names.append((k,tuple(map(int,a))))
    cnf=open(group+'.cnf')
    _,_,nv,nc=next(cnf).split()
    assert int(nv)==len(names)-1 and int(nc)==len(kinds)
    clauses=defaultdict(list)
    local=defaultdict(list)
    for kind,row in zip(kinds,cnf,strict=True):
        *c,last=map(int,row.split())
        assert last==0 and c and all(0<abs(x)<len(names) for x in c)
        clauses[kind].append(c)
        if all(names[abs(x)][0]=='octant' for x in c):
            terms=[names[abs(x)][1] for x in c]
            t=terms[0][:3]
            assert all(a[:3]==t for a in terms)
            local[t].append([(a[3],x>0) for x,a in zip(c,terms)])
    for rules in local.values():
        assert pictures=={m for m in range(256) if all(any((m>>o&1)==v for o,v in r) for r in rules)}
    print(group,'local blocks',len(local),'clauses', {k:len(v) for k,v in clauses.items()})
    return names,clauses

if __name__ == '__main__':
    for g in ['C2','C3']:
        read(g)
