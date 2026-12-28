"""E-261227-04 (PLAN.md): growth to 15 faces, from 11 faces with two new pairs of planes and from 12 faces with a beam; controls from 7 to 11 and from 12 to 16.  From amendment 2 on with the rule about the axis.
usage: night.py run SHARD SHARDS | status | test
A unit is one process of grow.cpp and adds one record to results/<SHARD>/results.jsonl; units with a record never run again.  The processes of one phase share their states in overnight/work/E-261227-04, a restart goes on from there."""
import collections
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
HUB = os.path.join(ROOT, 'experiments', 'E-261226-05-walks-in-the-hub')      # exact.py
PLANES = os.path.join(ROOT, 'reviews', '2026-12-24-balanced-planes')
DAY = os.path.join(ROOT, 'reviews', '2026-12-27-day')                         # grow.cpp
WORK = os.path.join(ROOT, 'overnight', 'work', 'E-261227-04')
STOP = os.path.join(HERE, 'results', 'stop.requested')
# phase: faces, list of known solids, units, seconds of a unit, first seed, most missing pair orbits of a start, one pool for all units, AXIS (grow.cpp; None: a phase before amendment 2, closed)
PHASES = {'control-11': (11, 'bases7.txt', 8, 240, 1001, 22, False, None), 'control-16': (16, 'bases12.txt', 48, 600, 2001, 28, True, None),
          'from-11': (15, 'bases11.txt', 300, 600, 3001, 26, True, None), 'from-12': (15, 'bases12b.txt', 90, 600, 4001, 26, True, None),
          'axis-11': (15, 'bases11.txt', 130, 600, 5001, 32, True, 7), 'axis-11-any': (15, 'bases11.txt', 50, 600, 5501, 32, True, 1),
          'axis-12': (15, 'bases12c.txt', 130, 600, 6001, 32, True, 7), 'axis-12-any': (15, 'bases12c.txt', 50, 600, 6501, 32, True, 1), 'axis-16': (16, 'bases12.txt', 40, 600, 7001, 34, True, 1)}
ENV = dict(TYPE='1', NEARP='.95', WXY='0', WYY='0', OLDLOW='.2', LOWLV='6', ALL='4', MAXCH='160', MAXMID='48', MAXLOW='32', LIM2='20000', DEEPV='2', Q='.005', WIDE='.05', FRESH='.5', LOWER='.45', SPAN='9', VMAX='4')
GRID = [(t, k, o) for t in ('.25', '.5') for k in ('0', '2') for o in ('.1', '.3')]      # temperature, layers, share of moves of the old planes
LINE = re.compile(r': (\d+) s, (\d+) walks, (\d+) scores, (\d+) undecided, \d+ deep; (\d+) solids, first \S+ s; lowest:(.*?); start:')


def binary(n, san=False):
    src = [os.path.join(DAY, f) for f in ('grow.cpp', 'grow.hpp', 'fast.hpp', 'maps.hpp', 'code.hpp')] + [os.path.join(PLANES, 'arr21.hpp')]
    exe = os.path.join(WORK, 'grow%d%s-%s' % (n, '-san' if san else '', hashlib.sha256(b''.join(open(f, 'rb').read() for f in src)).hexdigest()[:8]))
    if not os.path.exists(exe):
        tmp = '%s.%d' % (exe, os.getpid())
        subprocess.run(['bash', os.path.join(PLANES, 'cc.sh'), tmp, src[0], str(n), '-I', DAY, '-I', PLANES, '-I', HUB], check=True, env={**os.environ, 'SAN': '1' if san else ''})
        os.replace(tmp, exe)
    return exe


def walk(exe, bases, pool, seed, sec, top, raw, axis):
    t, k, o = GRID[seed % len(GRID)]
    env = {**os.environ, **ENV, 'LAYERS': k, 'OLD': o, 'MAPS': raw + '.maps', 'AXIS': str(axis)}
    os.makedirs(pool, exist_ok=True)
    return subprocess.run(['nice', '-n', '5', exe, str(seed), str(sec), '60', str(top), t, '2500', raw, os.path.join(HERE, bases), pool], env=env, capture_output=True, text=True, timeout=sec + 600)


def exact_check(line, path, drop=0):
    """a hit of grow.cpp, 'n planes cells ..', to whole numbers and through both exact checks"""
    sys.path[:0] = [HUB]
    import exact
    head, cells = line.split(' cells ')
    return exact.verify([exact.whole([Fraction(x) for x in p.split(',')]) for p in head.split()[1:]], set(map(int, cells.split())), path, drop)


def records():
    return [json.loads(x) for f in sorted(glob.glob(os.path.join(HERE, 'results', '*', 'results.jsonl'))) for x in open(f) if x.endswith('}\n')]


def units():
    """mixed evenly"""
    out = [((k + .5) / v[2], name, k) for name, v in PHASES.items() if v[7] is not None for k in range(v[2])]
    return [(name, k) for _, name, k in sorted(out)]


def maps(files):
    """face maps by the number of missing pair orbits, every map once up to names and mirror images"""
    seen = collections.defaultdict(set)
    for f in files:
        L = open(f).read().split('\n')
        for i, x in enumerate(L):
            if not x.startswith('#'):
                continue
            n = int(L[i + 1])
            R = [list(map(int, y.split()))[1:] for y in L[i + 3:i + 3 + n]]
            if len(R) == n and all(R):
                seen[int(x.split()[2])].add(code(R))
    return {k: len(v) for k, v in sorted(seen.items())}


def code(R):
    """the least list of names over all starts and both senses: a walk over the edges, faces named as they are met"""
    at = [{} for _ in R]
    for a, r in enumerate(R):
        for i, b in enumerate(r):
            at[a].setdefault(b, []).append(i)
    best = None
    low = min(map(len, R))
    for a, r in enumerate(R):
        if len(r) != low:
            continue
        for i in range(len(r)):
            for d in (1, -1):
                name, out, todo = {a: 0}, [], [(a, i, d)]
                for x, j, e in todo:
                    q = R[x]
                    out.append(-1)
                    for s in range(len(q)):
                        k = (j + e * s) % len(q)
                        y, before, after = q[k], q[(k - e) % len(q)], q[(k + e) % len(q)]
                        if y not in name:
                            name[y] = len(name)
                            # the same edge seen from y: its neighbours there are after, x, before in the sense e
                            for m in at[y][x]:
                                w = R[y]
                                if w[m - 1] == after and w[(m + 1) % len(w)] == before:
                                    todo.append((y, m, 1))
                                    break
                                if w[m - 1] == before and w[(m + 1) % len(w)] == after:
                                    todo.append((y, m, -1))
                                    break
                        out.append(name[y])
                if best is None or out < best:
                    best = out
    return tuple(best)


def run(shard, shards):
    done = {r['unit'] for r in records()}
    for name, k in [u for u in units() if '%s-%d' % u not in done][shard::shards]:
        if os.path.exists(STOP):
            break
        n, bases, _, sec, first, top, shared, axis = PHASES[name]
        unit, seed = '%s-%d' % (name, k), first + k
        raw = os.path.join(WORK, unit + '.txt')
        for f in (raw, raw + '.maps'):
            if os.path.exists(f):             # an attempt that was killed
                os.replace(f, '%s.%d' % (f, time.time()))
        t = time.time()
        p = walk(binary(n), bases, os.path.join(WORK, 'pool-' + (name if shared else unit)), seed, sec, top, raw, axis)
        m, checks = LINE.search(p.stdout), []
        for i, x in enumerate(open(raw).read().splitlines()[:5 if n < 15 else 50] if os.path.exists(raw) else []):
            try:
                checks.append(exact_check(x, os.path.join(WORK, '%s-%d.json' % (unit, i))))
            except Exception as err:          # one odd line must not end the run; it stays in the raw file
                checks.append({'pass': False, 'error': repr(err)[:200]})
        rec = {'unit': unit, 'phase': name, 'faces': n, 'seed': seed, 'program': binary(n)[-8:], 'grid': GRID[seed % len(GRID)], 'lost': not m, 'seconds': round(time.time() - t), 'exact': checks, 'maps': maps([raw + '.maps']) if os.path.exists(raw + '.maps') else {}}
        rec.update({'walks': int(m[2]), 'scores': int(m[3]), 'undecided': int(m[4]), 'hits': int(m[5]), 'lowest': dict(x.split(':') for x in m[6].split())} if m else {'error': (p.stderr + p.stdout)[-300:]})
        with open(os.path.join(HERE, 'results', str(shard), 'results.jsonl'), 'a') as f:
            f.write(json.dumps(rec) + '\n')
        print(time.strftime('%H:%M'), unit, 'solids', rec.get('hits'), 'lowest', rec.get('lowest'), 'maps', rec['maps'], rec.get('error', ''), flush=True)
        if n == 15 and checks:
            print('*** RAW HIT WITH 15 FACES: %s   stop and use the skill candidate-check' % checks, flush=True)
            open(STOP, 'w').close()


def status():
    R = [r for r in records() if not r['lost']]
    print('%-11s %5s %7s %7s  %s' % ('phase', 'units', 'walks', 'solids', 'V/genus of the solids that pass both exact checks; walks by fewest missing orbits; different maps with 0 to 4'))
    for name, (n, *_) in PHASES.items():
        r = [x for x in R if x['phase'] == name]
        good = collections.Counter('%d/%d' % (c['V'], c['genus']) for x in r for c in x['exact'] if c['pass'])
        low = collections.Counter()
        for x in r:
            low.update({int(k): int(v) for k, v in x['lowest'].items()})
        print('%-11s %5d %7d %7d  %s; %s; maps %s' % (name, len(r), sum(x['walks'] for x in r), sum(x['hits'] for x in r), dict(good), ' '.join('%d:%d' % t for t in sorted(low.items())[:7]),
                                                  maps(glob.glob(os.path.join(WORK, name + '-*.txt.maps')))))
    bad = [(x['unit'], c) for x in R for c in x['exact'] if not c['pass']]
    old = sum(PHASES[r['phase']][7] is None for r in records())
    print('%d of %d units, lost %d; raw hits that fail an exact check %d %s' % (len(records()) - old, len(units()), len(records()) - len(R), len(bad), bad[:3]))
    for r in R:
        if r['faces'] == 15 and r['exact']:
            print('*** HIT in', r['unit'], r['exact'])


def test():
    """the stored bases are solids with all pairs adjacent; the control finds a solid that passes the exact checks and a damaged copy fails; the names of a map do not matter; short sanitized walks"""
    ok = True

    def say(what, good, more=''):
        nonlocal ok
        ok &= bool(good)
        print(what + ':', 'ok' if good else 'FAILED', more, flush=True)
    with tempfile.TemporaryDirectory(dir=WORK) as t:
        for f in ('bases7.txt', 'bases11.txt', 'bases12.txt', 'bases12c.txt'):
            L = open(os.path.join(HERE, f)).read().splitlines()
            r = [exact_check(L[i], os.path.join(t, 'b.json'), d) for i, d in ((0, 0), (len(L) // 2, 0), (len(L) - 1, 0), (0, 1))]
            say('three solids of %s pass the exact checks, a damaged copy fails' % f, all(x['pass'] for x in r[:3]) and not r[3]['pass'], [(x['V'], x['genus']) for x in r[:3]])
        raw = os.path.join(t, 'h')
        for seed in range(1, 7):
            walk(binary(11), 'bases7.txt', os.path.join(t, 'p%d' % seed), seed, 30, 22, raw, 7)
            if os.path.exists(raw) and os.path.getsize(raw):
                break
        x = open(raw).readline() if os.path.exists(raw) else ''
        r = [exact_check(x, os.path.join(t, 'x.json'), d) for d in (0, 1)] if x else []
        say('a solid with 11 faces from 7 within three minutes, and its damaged copy', r and r[0]['pass'] and not r[1]['pass'], r and (r[0]['V'], r[0]['genus']))
        L = json.load(open(os.path.join(t, 'x.json')))['links'] if r else {}
        R = [L[str(i)] for i in range(len(L))]
        s = [(3 * i + 2) % 11 for i in range(11)]
        Q = [None] * len(R)
        for i, y in enumerate(R):
            Q[s[i]] = [s[z] for z in (y[4:] + y[:4])[::-1]]
        say('the code of a map does not depend on names, starts and senses', R and code(R) == code(Q))
        for n, b, top in ((11, 'bases7.txt', 22), (15, 'bases11.txt', 32), (15, 'bases12c.txt', 32), (16, 'bases12.txt', 34)):
            p = walk(binary(n, san=True), b, os.path.join(t, 's' + b), 5, 12, top, os.path.join(t, 's'), 1 if n == 16 else 7)
            say('sanitized walk, %d planes, %s' % (n, b), p.returncode == 0 and LINE.search(p.stdout), p.stderr[-300:] if p.returncode else '')
    return ok


if __name__ == '__main__':
    os.makedirs(WORK, exist_ok=True)
    if sys.argv[1] == 'run':
        run(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == 'test':
        sys.exit(not test())
    else:
        status()
