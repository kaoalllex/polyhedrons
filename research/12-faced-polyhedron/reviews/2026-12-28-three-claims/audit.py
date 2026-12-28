"""Run from this directory. The private walk cache is optional."""
import gzip
import json
import sys
from collections import Counter, defaultdict
from math import lcm
from geometry import cross, control
from pathlib import Path
from multiprocessing import Pool
from geometry import Q, key, verify, edges, from_cells, choose, point, dot
from maps import inspect, legacy

base = Path('../..')
new = Path('reviews/strategy-review-2026-12-28-checks/16-faces-three-codes.json')
cache = Path('reviews/2026-12-25-blocks/state/s12.txt')
old = Path('experiments/E-261222-02-fifteen-faces-by-merging')


def integer(row,scale=None):
    if all(type(x)==int for x in row):
        return tuple(row)
    v = list(map(Q,row))
    if scale:
        return tuple(round(x*scale) for x in v)
    m = lcm(*(x.denominator for x in v))
    return tuple(int(x*m) for x in v)


def rechart(P,C,balanced):
    # A positive infinity covector on every ray of every selected cone.
    # Restrict it to the two invariant coordinates, so the turn stays orthogonal.
    rays = []
    for t in choose(range(len(P)),3):
        a,b,c = (P[i] for i in t)
        m = [dot(a[j:]+a[:j],cross(b[j:]+b[:j],c[j:]+c[:j]))*(-1)**j for j in (1,2,3,0)]
        bits = [1<<i for i in t]
        offsets = [0]
        for x in bits:
            offsets += [v+x for v in offsets]
        for s in (-1,1):
            mask = sum(1<<j for j,h in enumerate(P) if s*(dot(h,m)+h[3]*m[3])>0)
            if any(mask|x in C for x in offsets):
                x,y,z,w = (s*u for u in m)
                rays.append((x+z,y+w) if balanced else (z,w))
    for sign in (1,-1):
        if any(sign*y<=0 for x,y in rays if not x):
            continue
        lo = max((-Q(sign*y,x) for x,y in rays if x>0),default=None)
        hi = min((-Q(sign*y,x) for x,y in rays if x<0),default=None)
        if lo is None or hi is None or lo<hi:
            t = (lo+hi)/2 if None not in (lo,hi) else lo+1 if lo is not None else hi-1 if hi is not None else 0
            u,v = t.numerator,sign*t.denominator
            if balanced:
                return [(a-c,b-d,v*(a+c)-u*(b+d),u*(a+c)+v*(b+d)) for a,b,c,d in P]
            return [(a,b,v*c-u*d,u*c+v*d) for a,b,c,d in P]
    raise ValueError('no chart')


def raw(line):
    a,*extra = line.split('|')
    w = a.split()
    n = int(w[0])
    rows = [h.split(',') for h in w[1:1+n]]
    if extra:
        # Barycentric chart sum x_i=1, with orthogonal axes.
        chart = tuple(map(int,extra[0].strip().split(',')))
        cells = extra[1].split()
        if chart==(1,1,1,1):
            rows = [(a+b-c-d,a-b+c-d,a-b-c+d,a+b+c+d)
                    for a,b,c,d in (integer(h,10**12) for h in rows)]
        else:
            assert chart==(0,0,0,1)
    else:
        assert w[n+1]=='cells'
        cells = w[n+2:]
    return dict(planes=rows,cells=list(map(int,cells)),raw=True,balanced=bool(extra),original=w[1:1+n])


def records(x):
    if isinstance(x,dict):
        p = x.get('planes')
        if isinstance(p,list) and p and isinstance(p[0],list) and len(p[0])==4:
            if any(x.get(k) for k in ('links','solid','tri','triangles','map','cells')):
                yield x
        for v in x.values():
            if isinstance(v,(dict,list)):
                yield from records(v)
    elif isinstance(x,list):
        for v in x:
            if isinstance(v,(dict,list)):
                yield from records(v)


def inputs(f):
    path = base/f
    if f.suffix=='.txt':
        for i,line in enumerate(path.read_text(errors='replace').splitlines()):
            if (' cells ' in line or ' | ' in line) and line.split()[0].isdigit() and ',' in line.split()[1]:
                yield i,raw(line)
        return
    data = gzip.open(path).read() if f.suffix=='.gz' else path.read_bytes()
    if b'"planes"' in data:
        if '.jsonl' in f.suffixes:
            for i,line in enumerate(data.splitlines()):
                if b'"planes"' in line:
                    for r in records(json.loads(line,parse_float=str)):
                        yield i,r
        else:
            yield from enumerate(records(json.loads(data,parse_float=str)))


def build(r):
    rows = r.get('moved_planes',r['planes'])
    P = [integer(h,10**12 if 'raw' in r else None) for h in rows]
    n = len(P)
    if 'links' in r:
        L = r['links']
        L = [L[str(i)] for i in range(n)] if isinstance(L,dict) else L
        assert all(len(set(row))==n-1 for row in L), 'missing'
        F = [[key(i,a,b) for a,b in edges(row)] for i,row in enumerate(L)]
    elif 'tri' in r:
        F = [[key(*r['tri'][v]) for v in row] for row in r['faces']]
    elif 'triangles' in r or 'map' in r:
        T = r.get('triangles') or [list(map(int,t.split(','))) for t in r['map'].split(';')]
        assert len({key(a,b) for t in T for a,b in choose(t,2)})==n*(n-1)//2, 'missing'
        from geometry import cycle
        F = []
        for i in range(n):
            adj = defaultdict(list)
            for t in T:
                if i in t:
                    a,b = set(t)-{i}
                    adj[a].append(b)
                    adj[b].append(a)
            F.append([key(i,a,b) for a,b in edges(cycle(adj))])
    else:
        C = r.get('cells')
        if C is None:
            C = [sum(1<<j for j,x in enumerate(v) if x>0) for v in r['solid']]
        try:
            F = from_cells(P,set(C))
        except AssertionError:
            if not r.get('balanced') and not (r.get('raw') and n==16):
                raise
            P = rechart([integer(h.split(',')) for h in r['original']],set(C),r['balanced'])
            F = from_cells(P,set(C))
    return P,F


def surface(f,r):
    P,F = build(r)
    assert len(F)==len(P)
    assert len({key(*(set(u)&set(v))) for row in F for u,v in edges(row)})==len(P)*(len(P)-1)//2, 'missing'
    data = verify(P,F)
    for t in choose(range(len(P)),3):
        x = point(*(P[j] for j in t))
        if x:
            assert all(dot(h,x)+h[3]*x[3] for h in P[t[-1]+1:]), 'four planes'
        elif f==new:
            raise AssertionError('parallel lines')
    if f==new:
        assert len(P)==16 and len(data[1])==112 and len(data[3])==168
        assert len({key(*(set(u)&set(v))) for u,v in data[3]})==120
        assert set().union(*from_cells(P,set(r['cells'])))==set(data[1])
    return data


def laws(f,r,data):
    word,g,bad,axes = inspect(data)
    if f==new:
        assert g==21 and len(axes)==1 and r['code'] in axes[0][-1] and legacy(word)==r['map']
    return len(data[0]),g,word,bad,axes


def batch(chunk):
    for f,i,r in chunk:
        try:
            data = surface(f,r)
        except (AssertionError,ValueError,TypeError,KeyError,IndexError,StopIteration) as e:
            if not str(e) or f==new or f.name.startswith('16-faces-112'):
                raise
            yield f,i,str(e)
        else:
            yield f,i,laws(f,r,data)


def shard(chunk):
    return list(batch(chunk))


def files():
    yield new
    for d in [base/'witnesses',*(base/'experiments').glob('*/results'),
              *(p for p in (base/'reviews').iterdir() if p.name not in (new.parent.name,Path.cwd().name))]:
        for f in (d.rglob('*') if d.is_dir() else [d]):
            if f.suffix in ('.txt','.json','.jsonl') or f.name.endswith(('.json.gz','.jsonl.gz')):
                if f.relative_to(base)!=cache:
                    yield f.relative_to(base)


def main():
    control()
    local = 'cache' in sys.argv
    jobs = [(f,i,r) for f in ([cache] if local else files()) for i,r in inputs(f)]
    print('inputs',len(jobs),flush=True)
    stats,counts,turns,cases,fail,codes = (Counter() for _ in range(6))
    maps = defaultdict(set)
    byfile = defaultdict(list)
    with Pool(4) as pool:
        for chunk in pool.imap_unordered(shard,[jobs[j::8] for j in range(8)]):
            for f,i,result in chunk:
                if isinstance(result,str):
                    fail[result]+=1
                    if result!='missing':
                        print('skip',f,i,result)
                    continue
                n,g,w,b,axes = result
                counts[n]+=1
                stats[n,g,len(axes)]+=1
                maps[n].add(w)
                byfile[f].append((i,w))
                if b:
                    print('A',f,i,b)
                for s,c,e,z in axes:
                    turns[n,g,s]+=1
                    cases.update(c)
                    if e:
                        print('B',f,i,e)
                    if f==new:
                        codes.update([min(z)])
    print('records',sum(counts.values()),counts,'maps',sum(map(len,maps.values())),{k:len(v) for k,v in maps.items()})
    print('stats',sorted(stats.items()),'axes',sum(turns.values()),sorted(turns.items()),cases,'skips',fail)
    for f,rows in sorted(byfile.items()):
        print('file',f,len(rows),len(set(w for _,w in rows)))
    print('twelve',sorted(map(legacy,maps[12])))
    if local:
        return
    fresh = {w for _,w in byfile[new]}
    previous = {w for f,rows in byfile.items() if f.name in ('16-faces.json','16-faces-walk.json')
                and f.parts[1].startswith('E-261227-04') for _,w in rows}
    family = json.loads((base/old/'known_maps.json').read_text())['16']
    walk = {line.split()[0] for line in (base/old/'results/walk-face-maps.txt').read_text().splitlines() if not line.startswith('#')}
    source, = [rows for f,rows in byfile.items() if f.name=='16-faces-112-solids.txt']
    assert all(family[legacy(w)].endswith('line '+str(i+1)) for i,w in source)
    library = set(family)|walk
    print('new',len(fresh),codes,'old',len(previous),'family',len(source),len(walk),len(library))
    assert (len(fresh),len(previous),len(source),len(library))==(31,253,112,128)
    assert fresh.isdisjoint(previous) and library.isdisjoint(map(legacy,fresh|previous))


if __name__=='__main__':
    main()
