"""New planes that are like an old plane x of a known solid.  Take all partitions of the old planes into four or five bundles of nearly equal planes (bundles.cpp).  In each of them a new plane may stand in the bundle of x, so
its signs with three planes from three other bundles are those of x.  All these signs are fixed, the other signs of the new planes are free; a cell keeps its state if all new planes lie on the same side as their old planes.
usage: like.py OUTDIR < list ; a line: CASE FILE ORDER x/y/... [free]     ORDER as in bundle.py; x, y: the old planes; free: all cells free.  Writes CASE.fix, CASE.cells, prints CASE and the number of planes.  BUNDLES: the program bundles."""
import sys, re, os, itertools, functools, subprocess
sys.path.insert(0, sys.path[0])
from bundle import solid, sign
@functools.lru_cache(maxsize=4)
def known(f):       # for every plane x the triples whose sign a plane like x shares with x
    n, X, _ = solid(f); T = {x: set() for x in range(n)}; lines = ''.join('%d %d %d %d %d\n' % (*t, s) for t, s in X.items())
    for K in (4, 5):
        for l in subprocess.run([os.environ['BUNDLES'], str(n), str(K)], input=lines, capture_output=True, text=True).stdout.splitlines():
            b = [[int(x) for x in g.split()] for g in re.findall(r'\(([^)]*)\)', l)]
            if len(b) != K or sum(map(len, b)) != n: continue
            block = {x: i for i, g in enumerate(b) for x in g}; block[n] = -1
            for x in range(n): T[x].update(t for t in itertools.combinations([i for i in range(n+1) if i != x], 3) if len({block[i] for i in t} | {block[x]}) == 4)
    return T
if __name__ == '__main__':
    for l in sys.stdin:
        case, f, order, b, *free = l.split(); n, X, old = solid(f); T = known(f); last = order.endswith('!'); order = [int(x) for x in order.rstrip('!').split(',')]; like = [int(x) for x in b.split('/')]; m = len(like); N = n + m
        new = {e: (i if not (last and i == n-1) else N-1) for i, e in enumerate(order)}; new[n] = N; names = [n-1+i if last else n+i for i in range(m)]; fix = []
        def put(t, s):
            t = list(t)
            for i in range(4):
                for j in range(3-i):
                    if t[j] > t[j+1]: t[j], t[j+1] = t[j+1], t[j]; s = -s
            if s: fix.append('%d %d %d %d %d\n' % (*t, s))
        for t, s in X.items(): put([new[i] for i in t], s)
        for x, p in zip(names, like):
            for t in T[p]: put([x] + [new[i] for i in t], sign(X, p, *t))
        open(f'{sys.argv[1]}/{case}.fix', 'w').writelines(fix)
        open(f'{sys.argv[1]}/{case}.cells', 'w').writelines([] if free else ['%d %d\n' % (sum(1 << new[i] for i in range(n) if q[i] > 0) | sum(1 << x for x, p in zip(names, like) if q[p] > 0), s) for q, s in old.items()])
        print(case, N, flush=True)
