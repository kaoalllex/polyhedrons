"""E-261227-04, amendment 4 (PLAN.md): a tournament of axis patterns.
usage: patterns.py harvest N | run SHARD SHARDS | status
The axis pattern of a state (RING, TYPES in grow.cpp) says where the edges through the axis of the half-turn end and whether they are convex.  harvest collects the patterns of all saved states;
a job is one process of grow.cpp that stays inside one pattern.  A genetic search: selection (only patterns with few missing orbits get the next, longer round), mutation of single pairs of the best patterns.
The value of a pattern: what the tournament itself found per second, a family with v missing orbits counts 8^-v."""
import collections
import fcntl
import glob
import hashlib
import itertools
import json
import math
import os
import pickle
import random
import subprocess
import sys
import time
from multiprocessing import Pool

import night

SEC = [12, 40, 120, 360, 600, 600, 600, 600]                    # seconds of a job by round
GOAL = [4, 3, 2, 1, 1, 1, 1]                                 # a pattern goes on only with so few missing orbits after round 0, 1, ...
WALL = {1: 150, 2: 60}                                          # so many families (25 from three missing orbits on) at the lowest level and none below: the pattern gets no more time
BASES = {(15, 11): 'bases11.txt', (15, 12): 'bases12c.txt', (16, 12): 'bases12.txt'}
OUT = os.path.join(night.WORK, 'patterns')
FIXED = dict(night.ENV, OLD='.1', LAYERS='2', AXIS='1')


def numbers(N, H):
    """the pairs in their order on the axis: from X on, first the side where the solid is, and how many are on that side; without X from infinity on; None if the axis rule fails"""
    K, pts = N // 2, []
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
        num = [num[(x - j) % M] if x % 2 else num[(x + j) % M] for j in range(1, M)] + [x if x % 2 else K - x]
    return num


def pattern(N, H, C):
    """RING and TYPES of a solid (cells C on the planes H, solid on the positive side), None if the axis rule fails"""
    K, full, num = N // 2, (1 << N) - 1, numbers(N, H)
    if not num:
        return None
    side = num.pop() if N & 1 else 0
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
    return ring, types + (str(side) if side not in (0, K // 2 | 1) else '')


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


def parents(N, k, places, out):
    """the 30 lowest families of the pattern k, the pairs at these places moved to the end: starts for a child whose pattern differs there"""
    low, K = {}, N // 2
    for f in glob.glob(os.path.join(folder(k), 's-*.txt')):
        for v, fam, na, H, C, x in read(f, N):
            if fam not in low or v < low[fam][0]:
                low[fam] = (v, H, x)
    with open(out, 'w') as f:
        for v, H, x in sorted(low.values(), key=lambda y: y[0])[:30]:
            num = numbers(N, H)
            last = [num[p - 1] for p in places]
            old = [i for i in range(K) if i not in last] + last
            planes = [q for i in old for q in (2 * i, 2 * i + 1)] + [N - 1] * (N & 1)
            w = x.split()
            side, hs, n = int(w[2]), w[4:4 + 4 * N], int(w[4 + 4 * N])
            bits = lambda m, L: sum((m >> i & 1) << j for j, i in enumerate(L))
            f.write(' '.join([w[0], w[1], str(bits(side, old + [K])), str(N - 2 * len(places))] + [y for q in planes for y in hs[4 * q:4 * q + 4]] + [str(n)] + [str(bits(int(c), planes)) for c in w[5 + 4 * N:5 + 4 * N + n]] + ['.']) + '\n')


def corners(N, H, C):
    """triples of planes that meet in a corner of the solid"""
    full = (1 << N) - 1
    det = lambda a, b, c: a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])
    for t in itertools.combinations(range(N), 3):
        p = [(-1) ** j * det(*([H[i][k] for k in range(4) if k != j] for i in t)) for j in range(4)]
        r = sum(1 << j for j in range(N) if j not in t and sum(x * y for x, y in zip(H[j], p)) > 0)
        s = []
        for e in range(8):
            c = r | sum(1 << i for b, i in enumerate(t) if e >> b & 1)
            s.append(c in C or full ^ c in C)
        if all(any(s[e] != s[e ^ a] for e in range(8)) for a in (1, 2, 4)):
            yield t


MISSING = {}


def missing(k, r=0):
    """how often each pair (by its place on the axis) belongs to a missing pair of faces in the lowest states of the pattern; and: do at least 12 families at the lowest level all lack the same pairs?"""
    if (k, r) not in MISSING:
        N, low, cnt, sets = k[0], {}, collections.Counter(), []
        for f in glob.glob(os.path.join(folder(k), 's-*.txt')):
            for v, fam, na, H, C, x in read(f, N):
                if v and (fam not in low or v < low[fam][0]):
                    low[fam] = (v, H, C)
        for v, H, C in sorted(low.values(), key=lambda y: y[0])[:24]:
            place = {i: j + 1 for j, i in enumerate(numbers(N, H)[:N // 2])}
            met = {p for t in corners(N, H, C) for p in itertools.combinations(t, 2)}
            lack = [tuple(sorted(place.get(a // 2, 0) for a in p)) for p in itertools.combinations(range(N), 2) if p not in met]
            cnt.update(a for p in lack for a in p if a)
            sets.append((v, tuple(sorted(lack))))
        MISSING[k, r] = cnt, len(sets) > 11 and len(set(sets[:12])) == 1
    return MISSING[k, r]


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


def key(r):
    w = r['unit'].split('-')
    return int(w[2]), int(w[3]), w[4], w[5]


class Table:
    """all jobs done so far; the value of a pattern in a round: weight of what the tournament itself found (without the harvested states) per second"""
    def __init__(self, N, first):
        self.N, self.first, self.value, self.low, self.round = N, first, {}, {}, collections.defaultdict(list)
        for r in records():
            if r['faces'] == N:
                k, low = key(r), {}
                for x in first.get(k, []):
                    w = x.split(' ', 2)
                    low[w[1]] = min(low.get(w[1], 99), int(w[0]))
                self.value[k, r['round']] = max(0, r['weight'] - sum(8. ** -v for v in low.values())) / sum(SEC[:r['round'] + 1])
                self.low[k, r['round']] = min(map(int, r['levels']), default=99)
                self.round[r['round']].append(k)
        self.wall = {key(r) for r in records() if r['faces'] == N and r['levels'] and min((int(v), n) for v, n in r['levels'].items())[1] >= WALL.get(min(map(int, r['levels'])), 25)}
        self.last = {}
        for (k, r), v in sorted(self.value.items(), key=lambda y: y[0][1]):
            self.last[k] = v
        self.best = sorted((k for k in self.last if self.last[k] > 0), key=lambda k: -self.last[k])

    def promotions(self):
        for r in range(len(SEC) - 2, -1, -1):
            for k in sorted(self.round[r], key=lambda k: -self.value[k, r]):
                if (k, r + 1) not in self.value and self.low[k, r] <= GOAL[r] and self.value[k, r] > 0 and k not in self.wall and not missing(k, r)[1]:
                    yield r + 1, k

    def harvested(self):
        for k in sorted(self.first, key=lambda k: (int(self.first[k][0].split(' ', 1)[0]), k)):
            if (k, 0) not in self.value and int(self.first[k][0].split(' ', 1)[0]) <= 6:
                yield 0, k

    def children(self):
        """one pair of a good pattern gets another end and type, sometimes two pairs do: mostly pairs that belong to a missing pair of faces"""
        for _ in range(1000):
            parent = self.best[int(min(300, len(self.best)) ** random.random()) - 1]
            N, na, ring, types = parent
            K, ring, types, lack = N // 2, list(ring), list(types), missing(parent)[0]
            for _ in range(1 + (random.random() < .2)):
                p = random.choices(list(lack), list(lack.values()))[0] - 1 if lack and random.random() < .85 else random.randrange(K)
                ring[p], types[p] = str(random.choice([e for e in range(1, K + 1) if e != p + 1])), random.choice('cr')
            k = (N, na, ''.join(ring), ''.join(types))
            if (k, 0) not in self.value and k not in self.first:
                self.parent = parent
                yield 0, k


def name(r, k):
    return 'pattern-%d-%d-%d-%s-%s' % ((r,) + k)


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


def choose(T):
    """a promotion (35 %), a harvested pattern with at most six missing orbits (35 %), a child (5 %); else, or when there is none, free growth"""
    u = random.random()
    order = [T.promotions, T.harvested] if u < .35 else [T.harvested, T.promotions] if u < .7 else [T.children] if u < .75 else []
    for f in order:
        for r, k in f() if T.best or f == T.harvested else []:
            if claim(name(r, k)):
                return r, k, f.__name__
    return None


FREE = [(5, 11), (5, 12), (1, 12)]                               # pairs on the side of X where the solid is, faces of the old solid


def free(shard):
    """growth with 15 faces inside one position of X but with any pattern; its patterns join the tournament"""
    side, na = random.choice(FREE)
    seed = random.randrange(10 ** 6, 10 ** 9)
    unit, pool = 'free-%d-%d-%d' % (side, na, seed), os.path.join(night.WORK, 'pool-side%d-%d' % (side, na))
    raw, t = os.path.join(pool, 'hits-%d.txt' % seed), time.time()
    os.makedirs(pool, exist_ok=True)
    env = {**os.environ, **FIXED, 'SIDE': str(side), 'SPAN': '9', 'MAPS': os.path.join(night.WORK, 'pattern-15-%d.txt.maps' % shard), 'ALL': '2'}
    p = subprocess.run(['nice', '-n', '5', night.binary(15), str(seed), '120', '60', '40', '.4', '2500', raw, os.path.join(night.HERE, BASES[15, na]), pool], env=env, capture_output=True, text=True, timeout=900)
    new = collect((os.path.join(pool, 's-%d.txt' % seed), 15))
    with open(os.path.join(OUT, unit + '.tmp'), 'wb') as f:
        pickle.dump({k: [x for _, x in sorted(d.values())[:30]] for k, d in new.items()}, f)
    os.replace(os.path.join(OUT, unit + '.tmp'), os.path.join(OUT, unit + '.pkl'))
    low = collections.Counter(min(v for v, _ in d.values()) for d in new.values())
    m = night.LINE.search(p.stdout)
    return write(shard, raw, {'unit': unit, 'phase': 'free', 'faces': 15, 'program': night.binary(15)[-8:], 'seconds': round(time.time() - t), 'patterns': {str(v): n for v, n in sorted(low.items())}, 'scores': int(m[3]) if m else 0, 'walks': int(m[2]) if m else 0, 'lost': not m, 'lowest': {}})


def join(first, seen):
    """the patterns of free growth that nobody has met before"""
    for f in sorted(glob.glob(os.path.join(OUT, 'free-*.pkl'))):
        if f not in seen:
            seen.add(f)
            for k, L in pickle.load(open(f, 'rb')).items():
                first.setdefault(k, L)


def run(shard, shards):
    first = {N: pickle.load(open(os.path.join(OUT, 'harvest%d.pkl' % N), 'rb')) for N in (15, 16)}
    N = 16 if shard == shards - 1 and shards > 2 else 15             # one shard for the control with 16 faces
    seen = set()
    while N == 16 and not os.path.exists(night.STOP):             # the control: how long do the right patterns need?
        done = [x for x in night.records() if x['phase'] == 'known']
        if len(done) >= 7:
            N = 15
            break
        k, parent = CONTROL[len(done) % 3]
        if parent and not os.path.exists(os.path.join(folder(k), 'place.txt')):
            os.makedirs(folder(k), exist_ok=True)
            start(k, parent)
        job(shard, k, 'known-%d-%s' % (len(done), k[2]), 0, 'known', [300])
    while not os.path.exists(night.STOP):
        join(first[15], seen)
        T = Table(N, first[N])
        what = choose(T)
        if not what:
            if free(shard)['hits']:
                open(night.STOP, 'w').close()
            continue
        r, k, how = what
        unit, d = name(r, k), folder(k)
        if not os.path.isdir(d):
            os.makedirs(d)
            open(os.path.join(d, 's-0.txt'), 'w').writelines(first[N].get(k, []))
            if how == 'children':
                start(k, T.parent)
        rec = job(shard, k, unit, r, how, [4, SEC[0] - 4] if how == 'children' else [SEC[r]])             # no start with this pattern in 4 s: give up
        if rec['hits'] and N == 15:
            open(night.STOP, 'w').close()


def start(k, parent):
    """a child starts from the states of its parent, only the pairs with another end or type are drawn anew"""
    places = [p + 1 for p in range(k[0] // 2) if (k[2][p], k[3][p]) != (parent[2][p], parent[3][p])]
    parents(k[0], parent, places, os.path.join(folder(k), 'parents.txt'))
    open(os.path.join(folder(k), 'place.txt'), 'w').write(''.join(map(str, places)))


def job(shard, k, unit, r, how, seconds):
    N, na, ring, types = k
    d = folder(k)
    seed = int(hashlib.sha256(unit.encode()).hexdigest()[:7], 16)
    raw = os.path.join(d, 'hits-%s.txt' % unit)
    env = {**os.environ, **FIXED, 'RING': ring, 'TYPES': types, 'MAPS': os.path.join(night.WORK, 'pattern-%d-%d.txt.maps' % (N, shard)), 'ALL': '2'}
    if os.path.exists(os.path.join(d, 'place.txt')):
        env.update(PARENTS=os.path.join(d, 'parents.txt'), PLACE=open(os.path.join(d, 'place.txt')).read(), TYPE='0')
    t, walks, scores, lost = time.time(), 0, 0, ''
    for part, sec in enumerate(seconds):
        if part and not weight(k)[0]:
            break
        p = subprocess.run(['nice', '-n', '5', night.binary(N), str(seed + part), str(sec), '60', '40', '.4', '2500', raw, os.path.join(night.HERE, BASES[N, na]), d], env=env, capture_output=True, text=True, timeout=sec + 600)
        m = night.LINE.search(p.stdout)
        if m:
            walks, scores = walks + int(m[2]), scores + int(m[3])
        else:
            lost = (p.stderr + p.stdout)[-200:] or 'no output'
    w, low = weight(k)
    rec = {'unit': unit, 'phase': 'known' if how == 'known' else 'pattern', 'faces': N, 'round': r, 'how': how, 'program': night.binary(N)[-8:], 'seconds': round(time.time() - t), 'weight': w, 'levels': {str(a): b for a, b in sorted(low.items())[:4]}, 'scores': scores,
           'lost': bool(lost), 'walks': walks, 'lowest': {}}
    if lost:
        rec['error'] = lost
    return write(shard, raw, rec)


def write(shard, raw, rec):
    """the exact checks of all hits, then the record"""
    checks, N, unit = [], rec['faces'], rec['unit']
    for i, x in enumerate(open(raw).read().splitlines()[:20] if os.path.exists(raw) else []):
        try:
            checks.append(night.exact_check(x, os.path.join(night.WORK, '%s-%d.json' % (unit, i))))
        except Exception as err:
            checks.append({'pass': False, 'error': repr(err)[:200]})
    rec.update(hits=len(checks), exact=checks)
    with open(os.path.join(night.HERE, 'results', str(shard), 'results.jsonl'), 'a') as f:
        f.write(json.dumps(rec) + '\n')
    if checks:
        print('***' if N == 15 else 'control:', 'RAW HIT WITH %d FACES' % N, unit, checks[:3], flush=True)
    return rec


CONTROL = [((16, 12, '41236785', 'rrcrrcrr'), (16, 12, '43236765', 'rccrrccr')), ((16, 12, '53436564', 'ccrrrrcc'), (16, 12, '53236764', 'cccrrccc')), ((16, 12, '53236564', 'cccrrrcc'), None)]             # a known pattern and the best one near it; the third one gave a solid in this run
KNOWN = [(16, 12, '41236785', 'rrcrrcrr'), (16, 12, '53436564', 'ccrrrrcc'), (16, 12, '23281767', 'cccrrccc')]


def status():
    for N in (15, 16):
        first = pickle.load(open(os.path.join(OUT, 'harvest%d.pkl' % N), 'rb'))
        if N == 15:
            join(first, set())
            g = [x for x in night.records() if x['phase'] == 'free']
            print('free growth: %d units, patterns by lowest level' % len(g), sorted(sum((collections.Counter({int(v): n for v, n in x['patterns'].items()}) for x in g), collections.Counter()).items())[:6], 'hits', sum(x['hits'] for x in g))
        T = Table(N, first)
        mine = [x for x in records() if x['faces'] == N]
        print('%d faces: %d jobs, patterns by round %s of %d harvested and %d children; hits %d, that pass %d, lost %d' % (N, len(mine), [len(T.round[r]) for r in range(len(SEC)) if T.round[r]], len(T.first), sum(x.get('how') == 'children' and x['round'] == 0 for x in mine),
              sum(x['hits'] for x in mine), sum(c['pass'] for x in mine for c in x['exact']), sum(x['lost'] for x in mine)), '; walls %d' % len(T.wall))
        print('   lowest level: patterns', sorted(collections.Counter(min(map(int, x['levels']), default=99) for x in mine).items())[:4])
        levels = {key(x): x['levels'] for x in mine}
        for k in T.best[:6] + [k for k in KNOWN if k[0] == N]:
            print('   place %d' % (T.best.index(k) + 1) if k in T.best else '   not met', *k[1:], 'known' if k in KNOWN else '' if k in T.first else 'child', levels.get(k, ''))
        for x in night.records() if N == 16 else []:
            if x['phase'] == 'known':
                print('   ', x['unit'], x['seconds'], 's, walks', x['walks'], 'levels', x['levels'], 'hits', x['hits'], 'that pass', sum(c['pass'] for c in x['exact']))
        for x in mine:
            if N == 15 and x['hits']:
                print('*** HIT in', x['unit'], x['exact'])


if __name__ == '__main__':
    if sys.argv[1] == 'harvest':
        harvest(int(sys.argv[2]))
    elif sys.argv[1] == 'run':
        run(int(sys.argv[2]), int(sys.argv[3]))
    else:
        status()
