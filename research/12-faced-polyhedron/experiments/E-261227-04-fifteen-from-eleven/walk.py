"""E-261227-04, amendment 13 (PLAN.md): walks through solids in which every two faces are adjacent, with one half-turn. Which face maps are connected?
usage: walk.py START OUT ROUNDS SECONDS     START: lines "n planes cells .."; OUT: json, one solid for each face map, its family and its code on the axis
Every round starts the same number of walks from every face map found so far.  A family: face maps joined by single accepted steps."""
import collections
import glob
import hashlib
import json
import os
import random
import subprocess
import sys
from multiprocessing import Pool

import night
import patterns as P

sys.path[:0] = [os.path.join(night.ROOT, 'verification'), os.path.join(night.ROOT, 'reviews', '2026-12-22-joint-annealing')]
WORK = os.path.join(night.WORK, 'walk')
OLD = os.path.join(night.ROOT, 'experiments', 'E-261222-02-fifteen-faces-by-merging')
ENV = dict(TYPE='0', WXY='0', WYY='0', OLDLOW='.2', LOWLV='6', ALL='0', MAXCH='160', MAXMID='64', MAXLOW='32', DEEPV='-1', Q='0', WIDE='.02', FRESH='1', SPAN='0', AXIS='1')
# grow.cpp goes on after a full solid is reached, takes smaller steps, and writes every new face map with its solid and every change from one map to another
CHANGES = [
    ('.08 + OLD : .6', '.08 + OLD : 1.1'),
    ('exp(log(.002) + U(R) * log(500.))', 'exp(log(ZLO) + U(R) * log(1 / ZLO))'),
    ('static int level = 99;', 'static int level = 99; static const double ZLO = env("ZLO", 1e-7);'),
    ('now() < sec && v > 0) {', 'now() < sec) {'),
    ('int best = v, idle = 0;', '''FILE *notes = fopen(getenv("LOG"), "a"); set<u64> seen; omw::M B0; mapof(cur, B0); u64 last = 0;
      auto note = [&] { omw::M B; if (v || !mapof(cur, B)) return; const u64 q = omw::code(B) >> 1; if (q == last) return; if (last) fprintf(notes, "T %llx %llx\\n", (unsigned long long)last, (unsigned long long)q); last = q; if (!seen.insert(q).second) return;
        fprintf(notes, "M %llx %d", (unsigned long long)q, N); for (int i = 0; i < N; i++) { fprintf(notes, " "); for (int c = 0; c < 4; c++) fprintf(notes, "%s%.17g", c ? "," : "", (s.side >> (i / 2) & 1 ? -1 : 1) * s.H[i][c]); } fprintf(notes, " cells"); for (int m = 0; m < 1 << N; m++) if (cur[m] == 2) fprintf(notes, " %d", m); fprintf(notes, "\\n"); }; note(); int best = v, idle = 0;'''),
    ('ownmissed[h] = missed; keep(e);', 'ownmissed[h] = missed; note();'),
    ('low[best]++; if (v) continue;', 'fclose(notes); low[best]++; if (v) continue;')]


def read(*path):
    with open(os.path.join(*path)) as f:
        return f.read()


def program(n):
    text = read(night.DAY, 'grow.cpp')
    for a, b in CHANGES:
        assert text.count(a) == 1, a
        text = text.replace(a, b)
    exe = os.path.join(WORK, 'walk%d-%s' % (n, hashlib.sha256(text.encode()).hexdigest()[:8]))
    if not os.path.exists(exe):
        with open(exe + '.cpp', 'w') as f:
            f.write(text)
        subprocess.run(['bash', os.path.join(night.PLANES, 'cc.sh'), exe, exe + '.cpp', str(n), '-I', night.DAY, '-I', night.PLANES, '-I', night.HUB], check=True)
    return exe


def check(line):
    """both exact checks, the record, and the name of its face map as in E-261222-02"""
    from classify import canon
    path = os.path.join(WORK, hashlib.sha256(line.encode()).hexdigest()[:16] + '.json')
    r = night.exact_check(line, path)
    if not r['pass']:
        return None
    d = json.loads(read(path))
    os.remove(path)
    return hashlib.sha256(repr(canon([d['links'][str(i)] for i in range(len(d['links']))])).encode()).hexdigest()[:12], d


def pattern(line):
    head, cells = line.split(' cells ')
    H = [[float(y) for y in p.split(',')] for p in head.split()[1:]]
    return '-'.join(P.pattern(len(H), H, set(map(int, cells.split()))) or '?')


def main(start, out, rounds, seconds):
    os.makedirs(WORK, exist_ok=True)
    lines = [x for x in read(start).split('\n') if x[:1].isdigit()]
    n = int(lines[0].split()[0])
    exe, name, solids, up = program(n), {}, {}, {}

    def root(x):
        up.setdefault(x, x)
        while up[x] != x:
            x = up[x]
        return x

    with Pool(8) as pool:
        for r in range(rounds):
            base = os.path.join(WORK, 'base.txt')
            with open(base, 'w') as f:
                f.write('\n'.join(lines) + '\n')
            for x in glob.glob(os.path.join(WORK, 'log-*')):
                os.remove(x)
            jobs = []
            for i in range(8):
                os.makedirs(os.path.join(WORK, 'pool-%d' % i), exist_ok=True)
                for x in glob.glob(os.path.join(WORK, 'pool-%d' % i, '*')):
                    os.remove(x)
                env = {**os.environ, **ENV, 'LAYERS': '12'[i & 1], 'ZLO': ('1e-7', '1e-5', '1e-4', '1e-6')[i >> 1], 'LOG': os.path.join(WORK, 'log-%d' % i)}
                jobs.append(subprocess.Popen(['nice', '-n', '5', exe, str(5000 + 100 * r + i), seconds, '1000', '0', '.0001', '8000', '/dev/null', base, os.path.join(WORK, 'pool-%d' % i)], env=env, stdout=subprocess.DEVNULL))
            for j in jobs:
                j.wait()
            seen, steps = {}, set()
            for x in glob.glob(os.path.join(WORK, 'log-*')):
                for y in read(x).split('\n'):
                    w = y.split(' ', 2)
                    if w[0] == 'M':
                        seen.setdefault(w[1], w[2])
                    elif w[0] == 'T':
                        steps.add((w[1], w[2]))
            fresh = [k for k in seen if k not in name]
            before = len(solids)
            for k, c in zip(fresh, pool.map(check, [seen[k] for k in fresh])):
                if c:
                    name[k] = c[0]
                    solids.setdefault(c[0], (seen[k], c[1]))
            for a, b in steps:
                if a in name and b in name:
                    up[root(name[a])] = root(name[b])
            lines = [v[0] for v in solids.values()]
            random.Random(r).shuffle(lines)
            size = collections.Counter(root(k) for k in solids)
            print('round', r, 'maps', len(solids), 'new', len(solids) - before, 'families', sorted(size.values(), reverse=True), flush=True)
    old = set(json.loads(read(OLD, 'known_maps.json')).get(str(n), {})) | {x.split()[0] for x in read(OLD, 'results', 'walk-face-maps.txt').split('\n') if x and x[0] != '#'}
    print('of the known family:', len(old & set(solids)), 'of', len(old))
    with open(out, 'w') as f:
        json.dump([{**d, 'map': k, 'family': root(k), 'code': pattern(line)} for k, (line, d) in solids.items()], f)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4])
