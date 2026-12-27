"""E-261227-04, amendment 4 (PLAN.md): a tournament of axis patterns.
usage: patterns.py harvest N | run SHARD SHARDS | status
The axis pattern of a state (RING, TYPES in grow.cpp) says where the edges through the axis of the half-turn end and whether they are convex.  harvest collects the patterns of all saved states;
a job is one process of grow.cpp that stays inside one pattern.  Round 0 gives every pattern SEC[0] seconds, every later round the best quarter of the patterns more; the rank is the rate of families, a family with v missing orbits counts 8^-v."""
import collections
import fcntl
import glob
import hashlib
import json
import math
import os
import pickle
import subprocess
import sys
import time
from multiprocessing import Pool

import night

SEC = [12, 40, 120, 360, 600, 600, 600, 600]                    # seconds of a job by round
KEEP = 4
BASES = {(15, 11): 'bases11.txt', (15, 12): 'bases12c.txt', (16, 12): 'bases12.txt'}
OUT = os.path.join(night.WORK, 'patterns')
FIXED = dict(night.ENV, OLD='.1', LAYERS='2', AXIS='1')


def pattern(N, H, C):
    """RING and TYPES of a solid (cells C on the planes H, solid on the positive side), None if the axis rule fails"""
    K, full, pts = N // 2, (1 << N) - 1, []
    for i in range(K + (N & 1)):
        h = H[2 * i] if i < K else H[N - 1]
        a = math.atan2(-h[2], h[3])
        pts.append((a + math.pi, i, -1) if a < 0 else (a, i, 1))
    pts.sort()
    M, t = len(pts), [p[2] for p in pts]
    breaks = [j for j in range(M) if t[j] == (t[j + 1] if j + 1 < M else -t[0])]
    if len(breaks) != 1:
        return None
    num = [pts[(breaks[0] + 1 + j) % M][1] for j in range(M)]
    if N & 1:
        x = num.index(K)
        if abs(2 * x - K) != 1:
            return None
        num = [num[(x - j) % M] if x % 2 else num[(x + j) % M] for j in range(1, M)]
    no, ring, types = {i: j + 1 for j, i in enumerate(num)}, '', ''
    solid = lambda q: q in C or full ^ q in C
    for i in num:
        h = H[2 * i]
        z, w = h[3], -h[2]
        cross = []
        for k in range(K):
            if k != i:
                al, be = H[2 * k][2] * z + H[2 * k][3] * w, H[2 * k][0] * h[1] - H[2 * k][1] * h[0]
                cross.append((abs(al / be), k, 2 * k + (al * be > 0)))
        cross.sort()
        r = sum(1 << j for j in range(N) if j // 2 != i and H[j][2] * z + H[j][3] * w > 0)
        for s in range(len(cross) + 1):
            m = sum(solid(r | b << 2 * i) for b in range(4))
            if s == 0:
                if m % 2 == 0:
                    return None
                types += 'c' if m == 1 else 'r'
            elif m % 2 == 0:
                ring += str(no[cross[s - 1][1]])
                break
            if s < len(cross):
                r ^= 1 << cross[s][2]
        else:
            return None
    return ring, types


def read(f, N):
    """states of grow.cpp: missing orbits, family, old planes, planes, cells, the line"""
    for x in open(f):
        w = x.split()
        if len(w) > 4 * N + 6 and w[-1] == '.':
            side, k = int(w[2]), int(w[4 + 4 * N])
            H = [[(-1 if side >> (i // 2) & 1 else 1) * float(y) for y in w[4 + 4 * i:8 + 4 * i]] for i in range(N)]
            yield int(w[0]), int(w[1]), int(w[3]), H, set(map(int, w[5 + 4 * N:5 + 4 * N + k])), x


def collect(a):
    f, N = a
    out = {}
    for v, fam, na, H, C, x in read(f, N):
        p = pattern(N, H, C) if 0 < v <= 12 else None
        if p:
            d = out.setdefault((N, na) + p, {})
            if fam not in d or v < d[fam][0]:
                d[fam] = (v, x)
    return out


def harvest(N):
    T = {}
    with Pool(8) as P:
        for r in P.imap_unordered(collect, [(f, N) for f in glob.glob(os.path.join(night.WORK, 'pool-*', 's-*.txt')) if ('control-11' not in f) and (('16' in f.split('/')[-2]) == (N == 16))]):
            for k, d in r.items():
                t = T.setdefault(k, {})
                for fam, y in d.items():
                    if fam not in t or y[0] < t[fam][0]:
                        t[fam] = y
    os.makedirs(OUT, exist_ok=True)
    pickle.dump({k: [x for _, x in sorted(d.values())[:30]] for k, d in T.items() if (k[0], k[1]) in BASES}, open(os.path.join(OUT, 'harvest%d.pkl' % N), 'wb'))
    print(N, 'faces:', len(T), 'patterns')


def folder(k):
    return os.path.join(OUT, '%d-%d-%s-%s' % k)


def weight(k):
    low = {}
    for f in glob.glob(os.path.join(folder(k), 's-*.txt')):
        for x in open(f):
            w = x.split(' ', 2)
            if len(w) == 3 and w[0].isdigit():
                low[w[1]] = min(low.get(w[1], 99), int(w[0]))
    return sum(8. ** -v for v in low.values()), collections.Counter(low.values())


def records():
    return [r for r in night.records() if r['phase'] == 'pattern']


def plan(N, first):
    """the jobs of all rounds that can be known now: a round starts when the one before is complete"""
    name = lambda r, k: 'pattern-%d-%d-%d-%s-%s' % ((r,) + k)
    done = {r['unit']: r for r in records()}
    keys = sorted(first, key=lambda k: (int(first[k][0].split(' ', 1)[0]), k))[:600 if N == 16 else None]      # the lowest first; the control has one shard
    for r in range(len(SEC)):
        jobs = [(name(r, k), r, k) for k in keys]
        left = [j for j in jobs if j[0] not in done]
        if left:
            return left, len(jobs), r
        spent = {k: sum(SEC[q] for q in range(r + 1)) for k in keys}
        rank = sorted(keys, key=lambda k: -done[name(r, k)]['weight'] / spent[k])
        keys = rank[:max(4, len(rank) // KEEP)]
    return [], 0, len(SEC)


def claim(name):
    """one shard only: the name goes into the list of taken jobs"""
    with open(os.path.join(OUT, 'taken.txt'), 'a+') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        old = dict(x.split() for x in f.read().splitlines())
        if name in old and time.time() - float(old[name]) < 1500:
            return False
        f.write('%s %.0f\n' % (name, time.time()))
        return True


def run(shard, shards):
    first = {N: pickle.load(open(os.path.join(OUT, 'harvest%d.pkl' % N), 'rb')) for N in (15, 16) if os.path.exists(os.path.join(OUT, 'harvest%d.pkl' % N))}
    here = 16 if 16 in first and shard == shards - 1 and shards > 2 else 15             # one shard for the control with 16 faces
    while not os.path.exists(night.STOP):
        left, _, r = plan(here, first[here])
        job = next((j for j in left[:400] if claim(j[0])), None)
        if job is None:
            if not left:
                break
            time.sleep(5)
            continue
        name, r, k = job
        N, na, ring, types = k
        d = folder(k)
        if not os.path.isdir(d):
            os.makedirs(d)
            open(os.path.join(d, 's-0.txt'), 'w').writelines(first[here][k])
        seed = int(hashlib.sha256(name.encode()).hexdigest()[:7], 16)
        raw = os.path.join(d, 'hits-%d.txt' % r)
        env = {**os.environ, **FIXED, 'RING': ring, 'TYPES': types, 'MAPS': os.path.join(night.WORK, 'pattern-%d-%d.txt.maps' % (N, shard)), 'ALL': '2'}
        t = time.time()
        p = subprocess.run(['nice', '-n', '5', night.binary(N), str(seed), str(SEC[r]), '60', '40', '.4', '2500', raw, os.path.join(night.HERE, BASES[N, na]), d], env=env, capture_output=True, text=True, timeout=SEC[r] + 600)
        checks = []
        for i, x in enumerate(open(raw).read().splitlines()[:20] if os.path.exists(raw) else []):
            try:
                checks.append(night.exact_check(x, os.path.join(night.WORK, '%s-%d.json' % (name, i))))
            except Exception as err:
                checks.append({'pass': False, 'error': repr(err)[:200]})
        w, low = weight(k)
        m = night.LINE.search(p.stdout)
        rec = {'unit': name, 'phase': 'pattern', 'faces': N, 'round': r, 'program': night.binary(N)[-8:], 'seconds': round(time.time() - t), 'weight': w, 'levels': {str(a): b for a, b in sorted(low.items())[:4]}, 'scores': int(m[3]) if m else 0,
               'hits': len(checks), 'exact': checks, 'lost': not m, 'walks': int(m[2]) if m else 0, 'lowest': {}}
        if not m:
            rec['error'] = (p.stderr + p.stdout)[-200:]
        with open(os.path.join(night.HERE, 'results', str(shard), 'results.jsonl'), 'a') as f:
            f.write(json.dumps(rec) + '\n')
        if checks:
            print('***' if N == 15 else 'control:', 'RAW HIT WITH %d FACES' % N, name, checks[:3], flush=True)
            if N == 15:
                open(night.STOP, 'w').close()


def status():
    R = records()
    for N in (15, 16):
        f = os.path.join(OUT, 'harvest%d.pkl' % N)
        if not os.path.exists(f):
            continue
        first = pickle.load(open(f, 'rb'))
        left, jobs, r = plan(N, first)
        mine = [x for x in R if x['faces'] == N]
        last = max((x['round'] for x in mine), default=0)
        best = sorted((x for x in mine if x['round'] == last), key=lambda x: -x['weight'])[:6]
        print('%d faces: %d patterns, %d jobs done, round %d with %d of %d jobs left; hits %d, that pass %d, lost %d' % (N, len(first), len(mine), r, len(left), jobs, sum(x['hits'] for x in mine), sum(c['pass'] for x in mine for c in x['exact']), sum(x['lost'] for x in mine)))
        print('   lowest level: patterns', sorted(collections.Counter(min(map(int, x['levels']), default=99) for x in mine if x['round'] == last).items())[:5], '; best of round %d:' % last)
        for x in best:
            print('   ', x['unit'][10:], x['levels'])
    for x in R:
        if x['faces'] == 15 and x['hits']:
            print('*** HIT in', x['unit'], x['exact'])


if __name__ == '__main__':
    if sys.argv[1] == 'harvest':
        harvest(int(sys.argv[2]))
    elif sys.argv[1] == 'run':
        run(int(sys.argv[2]), int(sys.argv[3]))
    else:
        status()
