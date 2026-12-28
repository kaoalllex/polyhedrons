"""E-261227-04, amendment 10 (PLAN.md): growth in two stages, nothing known about the patterns.
usage: stage.py grow N BASES NAME SECONDS      eight processes of free growth (rule of the axis only) from the solids BASES, states in pool-NAME
       stage.py test N BASES NAME MINUTES SEC  every pattern in pool-NAME gets SEC seconds of its own, the lowest first; solids in stage-NAME/*/hits.txt"""
import collections
import glob
import hashlib
import os
import subprocess
import sys
import time
from multiprocessing import Pool

import night
import patterns as P

MODE, N, BASES, NAME = sys.argv[1], int(sys.argv[2]), os.path.join(night.HERE, sys.argv[3]), sys.argv[4]
OUT, POOL = os.path.join(night.WORK, 'stage-' + NAME), os.path.join(night.WORK, 'pool-' + NAME)


def one(a):
    (ring, types), lines, sec, end = a
    d = os.path.join(OUT, ring + '-' + types)
    if time.time() > end or os.path.exists(os.path.join(d, 'done')):
        return None
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 's-0.txt'), 'w').writelines(lines)
    hits = os.path.join(d, 'hits.txt')
    env = {**os.environ, **P.FIXED, 'RING': ring, 'TYPES': types, 'ALL': '-1'}
    env.pop('MAPS', None)
    seed = int(hashlib.sha256((ring + types).encode()).hexdigest()[:7], 16)
    subprocess.run(['nice', '-n', '5', night.binary(N), str(seed), str(sec), '60', '40', '.4', '2500', hits, BASES, d], env=env, capture_output=True, timeout=sec + 600)
    low = {}
    for f in glob.glob(os.path.join(d, 's-*.txt')):
        for x in open(f):
            w = x.split(' ', 2)
            if len(w) == 3 and w[0].isdigit():
                low[w[1]] = min(low.get(w[1], 99), int(w[0]))
    open(os.path.join(d, 'done'), 'w').close()
    return ring, types, sum(1 for _ in open(hits)) if os.path.exists(hits) else 0, sorted(collections.Counter(low.values()).items())[:4]


def grow(sec):
    os.makedirs(POOL, exist_ok=True)
    env = {**os.environ, **P.FIXED, 'SPAN': '9', 'ALL': '-1'}
    ps = [subprocess.Popen(['nice', '-n', '5', night.binary(N), str(700 + i), sec, '60', '40', '.4', '2500', os.path.join(POOL, 'hits-%d.txt' % i), BASES, POOL], env=env, stdout=subprocess.PIPE, text=True) for i in range(8)]
    for p in ps:
        print(p.communicate()[0].split('; start')[0][:200], flush=True)


if __name__ == '__main__' and MODE == 'grow':
    night.binary(N)
    grow(sys.argv[5])
elif __name__ == '__main__':
    end, sec = time.time() + 60 * float(sys.argv[5]), int(sys.argv[6])
    T = {}
    with Pool(8) as pool:
        for r in pool.imap_unordered(P.collect, [(f, N) for f in glob.glob(os.path.join(POOL, 's-*.txt'))]):
            for k, d in r.items():
                T.setdefault(k[2:], {}).update({(f, i): y for i, (f, y) in enumerate(d.items())})
        jobs = sorted(((k, [x for _, x in sorted(d.values())[:30]], sec, end) for k, d in T.items()), key=lambda j: int(j[1][0].split(' ', 1)[0]))
        print(len(jobs), 'patterns', collections.Counter(int(j[1][0].split(' ', 1)[0]) for j in jobs).most_common(8), flush=True)
        n = 0
        for r in pool.imap_unordered(one, jobs):
            if r:
                n += 1
                if r[2]:
                    print(*r, flush=True)
    print(n, 'patterns tried')
