"""E-261227-02 (PLAN.md): new sheets on the known solids with 11 faces, towards 13 and 15 faces; controls from 8 to 10 and 12.
usage: grow.py run SHARD SHARDS | grow.py status | grow.py test
A unit is one process of grow.cpp and adds one record to results/<SHARD>/results.jsonl; units with a record never run again.  Binaries, raw hits and solids stay in overnight/work/E-261227-02."""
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
HUB = os.path.join(ROOT, 'experiments', 'E-261226-05-walks-in-the-hub')      # search.hpp and exact.py
PLANES = os.path.join(ROOT, 'reviews', '2026-12-24-balanced-planes')
WORK = os.path.join(ROOT, 'overnight', 'work', 'E-261227-02')
STOP = os.path.join(HERE, 'results', 'stop.requested')
BASES = os.path.join(HERE, 'bases.txt')      # 70 solids with 8 faces, 30 with 11
UNIT = 240                                   # seconds
ANY = ['%d %d %d %d' % (i, i, j, j) for i in range(11) for j in range(i, 11)]
# phase: faces, new planes, half-turn, lists of the old planes that get new sheets, runs of each list, first seed, most missing pair orbits at the start, steps without gain
PHASES = {'control-10': (10, 2, 0, ['0 0', '2 2', '4 4', '6 6'], 2, 1001, 24, 1500), 'control-12': (12, 4, 1, ['0 0', '2 2', '4 4', '6 6'], 2, 2001, 24, 2000),
          'target-13': (13, 2, 0, ['0 0', '2 2', '4 4', '6 6', '8 8', '10 10'], 6, 3001, 30, 1500), 'target-15': (15, 4, 1, ['0 0', '2 2', '4 4', '6 6', '8 8'], 8, 4001, 36, 2500),
          'target-15-any': (15, 4, 0, ANY, 1, 5001, 60, 1500)}
LINE = re.compile(r': (\d+) s, (\d+) walks, (\d+) scores, (\d+) undecided; (\d+) solids, .*?lowest:(.*)')


def binary(n, new, half, san=False):
    src = [os.path.join(HERE, 'grow.cpp'), os.path.join(HUB, 'search.hpp'), os.path.join(PLANES, 'arr21.hpp')]
    exe = os.path.join(WORK, 'grow%d-%d-%d%s-%s' % (n, new, half, '-san' if san else '', hashlib.sha256(b''.join(open(f, 'rb').read() for f in src)).hexdigest()[:8]))
    if not os.path.exists(exe):
        tmp = '%s.%d' % (exe, os.getpid())
        subprocess.run(['bash', os.path.join(PLANES, 'cc.sh'), tmp, src[0], str(n), '-DNEW=%d' % new, '-DHALF=%d' % half, '-I', PLANES, '-I', HUB], check=True, env={**os.environ, 'SAN': '1' if san else ''})
        os.replace(tmp, exe)
    return exe


def walk(exe, planes, bmax, idle, seed, sec, out):
    env = {**os.environ, 'LIM2': '20000', 'DEEPV': '3', 'Q': '.3', 'SAVE': '4'}
    return subprocess.run(['nice', '-n', '5', exe, str(seed), str(sec), '1000', str(bmax), '0.25', str(idle), out, planes, BASES], env=env, capture_output=True, text=True, timeout=sec + 300)


def exact_check(line, path, drop=0):
    """a state of grow.cpp to planes with whole numbers (the new sheets at the largest distance 2^-k that keeps all signs), then the checks of E-261226-05"""
    sys.path[:0] = [HUB]
    import exact
    head, P, W, cells, _ = line.split('|')
    P, W = ([[Fraction(x) for x in p.split(',')] for p in t.split()] for t in (P, W))
    old = len(P) - len(W)
    at = lambda k: [exact.whole([a + (W[i - old][c] / 2 ** k if i >= old else 0) for c, a in enumerate(h)]) for i, h in enumerate(P)]
    goal = exact.signs(at(300))
    assert goal and goal == exact.signs(at(400))
    k = next(k for k in range(2, 300) if exact.signs(at(k)) == goal)
    return {**exact.verify(at(k), set(map(int, cells.split())), path, drop), 'e': k}


def records():
    return [json.loads(x) for f in sorted(glob.glob(os.path.join(HERE, 'results', '*', 'results.jsonl'))) for x in open(f) if x.endswith('}\n')]


def units():
    """the phases mixed evenly, so that a run that ends early has seen a part of each"""
    out = []
    for name, (n, new, half, lists, runs, seed, bmax, idle) in PHASES.items():
        many = runs * len(lists)
        out += [((k + .5) / many, seed + k, name, n, new, half, lists[k % len(lists)], bmax, idle) for k in range(many)]
    return [('%s-%d' % (u[2], u[1]), *u[1:]) for u in sorted(out)]


def run(shard, shards):
    done = {r['unit'] for r in records()}
    for unit, seed, name, n, new, half, planes, bmax, idle in [u for u in units() if u[0] not in done][shard::shards]:
        if os.path.exists(STOP):
            break
        raw = os.path.join(WORK, unit + '.txt')
        for f in (raw, raw + '.near'):
            if os.path.exists(f):             # an attempt that was killed
                os.replace(f, '%s.%d' % (f, time.time()))
        t = time.time()
        p = walk(binary(n, new, half), planes, bmax, idle, seed, UNIT, raw)
        m, checks = LINE.search(p.stdout), []
        for i, x in enumerate(open(raw).read().splitlines() if os.path.exists(raw) else []):
            try:
                checks.append(exact_check(x, os.path.join(WORK, '%s-%d.json' % (unit, i))))
            except Exception as err:          # one odd line must not end the run; it stays in the raw file
                checks.append({'pass': False, 'error': repr(err)[:200]})
        rec = {'unit': unit, 'phase': name, 'faces': n, 'planes': planes, 'half_turn': half, 'seed': seed, 'lost': not m, 'seconds': round(time.time() - t), 'exact': checks}
        rec.update({'walks': int(m[2]), 'scores': int(m[3]), 'undecided': int(m[4]), 'hits': int(m[5]), 'lowest': dict(x.split(':') for x in m[6].split())} if m else {'error': (p.stderr + p.stdout)[-300:]})
        with open(os.path.join(HERE, 'results', str(shard), 'results.jsonl'), 'a') as f:
            f.write(json.dumps(rec) + '\n')
        print(time.strftime('%H:%M'), unit, repr(planes), 'solids', rec.get('hits'), 'lowest', rec.get('lowest'), rec.get('error', ''), flush=True)
        if n in (13, 15) and checks:
            print('*** RAW HIT WITH %d FACES: %s   stop and use the skill candidate-check' % (n, checks), flush=True)
            open(STOP, 'w').close()


def status():
    R = [r for r in records() if not r['lost']]
    print('%-14s %-10s %5s %7s %7s  %s' % ('phase', 'planes', 'units', 'walks', 'solids', 'V/genus of the solids; fewest missing orbits of the walks (98, 99: no start)'))
    for name, (n, new, half, lists, *_) in PHASES.items():
        for f in (lists if len(lists) < 9 else [None]):
            r = [x for x in R if x['phase'] == name and f in (None, x['planes'])]
            good = collections.Counter('%d/%d' % (c['V'], c['genus']) for x in r for c in x['exact'] if c['pass'])
            low = collections.Counter()
            for x in r:
                low.update({int(k): int(v) for k, v in x['lowest'].items()})
            print('%-14s %-10s %5d %7d %7d  %s; %s' % (name, f or 'any two', len(r), sum(x['walks'] for x in r), sum(good.values()), dict(good), ' '.join('%d:%d' % t for t in sorted(low.items())[:8])))
    bad = [(x['unit'], c) for x in R for c in x['exact'] if not c['pass']]
    print('%d of %d units, lost %d; raw hits that fail an exact check %d %s' % (len(records()), len(units()), len(records()) - len(R), len(bad), bad[:3]))
    for r in R:
        if r['faces'] in (13, 15) and r['exact']:
            print('*** HIT in', r['unit'], r['exact'])


def test():
    """the stored bases are solids with all pairs adjacent; both controls find a solid that passes the exact checks and a damaged copy fails; short sanitized walks"""
    sys.path[:0] = [HUB]
    import exact
    ok = True

    def say(what, good, more=''):
        nonlocal ok
        ok &= bool(good)
        print(what + ':', 'ok' if good else 'FAILED', more, flush=True)
    with tempfile.TemporaryDirectory(dir=WORK) as t:
        L = open(BASES).read().splitlines()
        good = [exact.verify([exact.whole([Fraction(x) for x in p.split(',')]) for p in L[i].split()[1:1 + int(L[i].split()[0])]], set(map(int, L[i].split(' cells ')[1].split())), os.path.join(t, 'b.json'))['pass'] for i in (0, 35, 69, 70, 85, 99)]
        say('six of the stored solids pass the exact checks', all(good), good)
        for n, new, half, planes in ((10, 2, 0, '6 6'), (12, 4, 1, '0 0')):
            raw = os.path.join(t, 'h%d' % n)
            walk(binary(n, new, half), planes, 24, 1500, 5 if n == 10 else 1, 45, raw)
            x = open(raw).readline() if os.path.exists(raw) else ''
            r = [exact_check(x, os.path.join(t, 'x.json'), d) for d in (0, 1)] if x else []
            say('a solid with %d faces from 8, and its damaged copy' % n, r and r[0]['pass'] and not r[1]['pass'], r and (r[0]['V'], r[0]['genus']))
        for n, new, half, planes in ((13, 2, 0, '2 2'), (15, 4, 1, '2 2')):
            p = walk(binary(n, new, half, san=True), planes, 36, 500, 1, 8, os.path.join(t, 's'))
            say('sanitized walk, %d planes' % n, p.returncode == 0 and LINE.search(p.stdout), p.stderr[-300:])
    return ok


if __name__ == '__main__':
    os.makedirs(WORK, exist_ok=True)
    if sys.argv[1] == 'run':
        run(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == 'test':
        sys.exit(not test())
    else:
        status()
