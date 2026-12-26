"""E-261225-01 (PLAN.md): blind control with 11 faces, then 15 faces as a solid with 12 faces and a beam of three planes.
usage: beam.py day CORES | beam.py night SHARD SHARDS | beam.py status | beam.py test
A unit is one process of glue.cpp for UNIT seconds with its own seed. It adds one record to results/<day or SHARD>/results.jsonl, with walks,
types and searches of every place; units with a record never run again. Binaries, lists of places and raw solids stay in
overnight/work/E-261225-01/, which is not in git; solids that pass both exact checks go to results/solids/."""
import collections
import glob
import hashlib
import itertools
import json
import os
import random
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
REV = os.path.join(ROOT, 'reviews')
BLOCKS, FINAL = os.path.join(REV, '2026-12-25-blocks'), os.path.join(REV, '2026-12-25-final-checks')
WORK = os.path.join(ROOT, 'overnight', 'work', 'E-261225-01')
STOP = os.path.join(HERE, 'results', 'stop.requested')
sys.path[:0] = [os.path.join(ROOT, 'experiments', 'E-261222-02-fifteen-faces-by-merging')]
UNIT, GRACE, PASS = 300, 600, 8      # seconds of a unit, seconds a last search may take longer, walks with a solid that the control needs
ENV = dict(BAL='0', BURN='10000', PERWALK='40', XBLOCKS='2', NOCORE='2', JB='0 1', VERB='1', ROUND='1')
# a night: its places in random groups, every group once in each round; groups, rounds, control units per round, first seeds of both
NIGHTS = {'night1': (71, 13, 1, 10001, 4001), 'night2': (240, 3, 4, 20001, 5001)}
NIGHT_SHA = {'types-k12.txt': '485dead0aa93df5225da0a227f11aaef94d22ac1d9668e4b205d7bfbd47ac31f',
             'first.txt': '3c86e0ad75dc73f6e5c8a9d2271c98848d30a928d94ec449881e50545d2f7d53'}
LINE = re.compile(r'place (\d+): .*?: (\d+) walks, (\d+) reached, least off balance -?\d+, (\d+) types, (\d+) with a solid, (\d+) searched, (\d+) of them without a core, (\d+) cut')
TOTAL = re.compile(r'(\d+) types with a solid \((\d+) walks\)')
COLS = ('walks', 'reached', 'types', 'solids', 'searched', 'nocore', 'cut')


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def make(name, command, key=''):
    """Make a derived file once; processes and threads that start together each write their own copy and the last rename wins."""
    path = os.path.join(WORK, name + ('-' + hashlib.sha256(key.encode()).hexdigest()[:8] if key else ''))
    if not os.path.exists(path):
        tmp = '%s.%d.%d' % (path, os.getpid(), threading.get_ident())
        command(tmp)
        os.replace(tmp, path)
    return path


def write(name, text):
    return make(name, lambda t: open(t, 'w').write(text), text)


def binary(n, *flags, src='glue.cpp'):
    src = [os.path.join(BLOCKS, src), os.path.join(BLOCKS, 'blocks.hpp'), os.path.join(REV, '2026-12-24-balanced-planes', 'grp.hpp')]
    cmd = ['bash', os.path.join(REV, '2026-12-24-balanced-planes', 'cc.sh')]
    return make('%s%d' % (os.path.basename(src[0])[:-4], n), lambda t: subprocess.run([*cmd, t, src[0], str(n), *flags], check=True), ''.join(map(sha, src)))


def checks(*args):
    subprocess.run([sys.executable, os.path.join(FINAL, 'checks.py'), *args], check=True, stdout=subprocess.DEVNULL)


def solids8():
    """a folder with the binary solids8, as checks.py wants it"""
    d = os.path.join(WORK, 'bin8')
    os.makedirs(d, exist_ok=True)
    if not os.path.exists(os.path.join(d, 'solids8')):
        tmp = os.path.join(d, 'solids8.%d' % os.getpid())
        subprocess.run(['cp', binary(8, src='solids.cpp'), tmp], check=True)
        os.replace(tmp, os.path.join(d, 'solids8'))
    return d


def first_places(name, solids):
    return make(name, lambda t: checks('places', solids, os.path.join(FINAL, 'right-11.txt'), solids8(), t))


def lines(p):
    return open(p).read().split()


def phases():
    """name: (faces, solids A, list of places or None, settings that differ, number of units, first seed)"""
    rule = os.path.join(BLOCKS, 'solid-12-rule.txt')
    near = first_places('rule-first.txt', rule)
    rest = write('rule-rest.txt', '\n'.join(str(i) for i in range(120) if str(i) not in lines(near)) + '\n')
    c = (11, os.path.join(BLOCKS, 'solids-8.txt'), None, {})
    return {'control': (*c, 8, 1001), 'rule-first': (15, rule, near, {'BURN': '30000'}, 72, 2001), 'rule-rest': (15, rule, rest, {'BURN': '30000'}, 48, 3001)}


def night_units():
    control = phases()['control'][:4]
    out = os.path.join(WORK, 'types-k12.txt')
    if not os.path.exists(out):
        def types(tmp):
            os.makedirs(tmp + '.d', exist_ok=True)
            checks('sample', os.path.join(BLOCKS, 'state', 's12.txt'), solids8(), tmp + '.d')
            os.replace(os.path.join(tmp + '.d', 'types-k12.txt'), tmp)
        make('types-k12.txt', types)
    first = first_places('first.txt', out)
    for f, h in NIGHT_SHA.items():
        assert sha(os.path.join(WORK, f)) == h, '%s differs from the list of the plan' % f
    first = lines(first)
    rest = sorted({str(i) for i in range(120 * len(open(out).readlines()))} - set(first), key=int)
    assert len(rest) == 55328, len(rest)
    U = []
    for (night, (groups, rounds, controls, seed, cseed)), L in zip(NIGHTS.items(), (first, rest)):
        random.Random(15).shuffle(L)
        G = [write('group%02d.txt' % g if night == 'night1' else '%s-group%03d.txt' % (night, g), '\n'.join(sorted(L[g::groups], key=int)) + '\n') for g in range(groups)]
        k = 0
        for r in range(rounds):
            for g in range(groups):
                if g % (groups // controls) == 0:
                    U.append(('night-control' if night == 'night1' else night + '-control', k, *control, cseed + k))
                    k += 1
                U.append((night, r * groups + g, 15, out, G[g], {}, seed + r * groups + g))
    return U


def records():
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, 'results', '*', 'results.jsonl'))):
        for x in open(f):
            try:
                out.append(json.loads(x))
            except ValueError:       # a line cut by a kill: its unit runs again
                pass
    return out


def exact(line, path, drop=0):
    """A line of glue.cpp to affine planes with 12 decimals, then the two exact checks of E-261222-02, which share no code."""
    import numpy as np
    from scipy.optimize import linprog
    import pilot
    a = line.split('|')
    w = a[0].split()
    n = int(w[0])
    P = np.array([[float(x) for x in p.split(',')] for p in w[1:n + 1]])
    C, full, Y = set(map(int, a[2].split())), (1 << n) - 1, []
    for t in itertools.combinations(range(n), 3):      # corners of solid cells as vectors; the plane at infinity must have all of them on one side
        y = np.array([(-1) ** (k + 1) * np.linalg.det(np.delete(P[list(t)], k, 1)) for k in range(4)])
        base = sum(1 << i for i in t)
        m = sum(1 << q for q in range(n) if q not in t and P[q] @ y > 0)
        for s, c in ((1, m), (-1, full ^ m ^ base)):
            if any(c | sum((o >> k & 1) << t[k] for k in range(3)) in C for o in range(8)):
                Y.append(s * y / np.linalg.norm(y))
    Y = np.array(Y)
    r = linprog([0, 0, 0, 0, -1], A_ub=np.hstack([-Y, np.ones((len(Y), 1))]), b_ub=np.zeros(len(Y)), bounds=[(-1, 1)] * 4 + [(None, None)])
    h = r.x[:4]                      # the plane with the widest gap to the corners; the gap can be small (3e-3 in some solids with 11 faces)
    if (Y @ h).min() <= 0:
        return {'faces': n, 'pass': False, 'error': 'no plane at infinity found'}
    h /= np.linalg.norm(h)
    A = P @ np.linalg.inv(np.vstack([np.linalg.svd(h[None, :])[2][1:], h]))
    A /= np.linalg.norm(A, axis=1)[:, None]
    return pilot.exact('%d %s - %s' % (n, ' '.join(','.join('%.17g' % x for x in p) for p in A), ' '.join(map(str, sorted(C)))), path, drop)


def save(line, tag, keep=True):
    d = os.path.join(HERE, 'results', 'solids')
    os.makedirs(d, exist_ok=True)
    tmp = os.path.join(WORK, 'check-%s.json' % tag)
    try:
        e = exact(line, tmp)
    except Exception as x:           # one odd line must not end the run; it stays in the raw file of the unit
        return {'pass': False, 'error': repr(x)[:200]}
    if e['pass'] and keep:
        os.replace(tmp, os.path.join(d, '%s.json' % tag))
    return e


def run_unit(u, out):
    phase, k, n, solids, only, extra, seed = u
    raw = os.path.join(WORK, '%s-%d.txt' % (phase, k))
    if os.path.exists(raw):          # an attempt that was killed: keep its solids aside, the unit starts anew with the same seed
        os.replace(raw, '%s.%d' % (raw, time.time()))
    env = {**{x: v for x, v in os.environ.items() if x not in ('ONLY', 'EXC', 'LIM', 'NOSEARCH', 'CLEAR', 'JA')}, **ENV, **extra}
    if only:
        env['ONLY'] = only
    seven = write('s7.txt', open(os.path.join(BLOCKS, 'solids-7.txt')).readline())
    cmd = ['nice', '-n', '5', binary(n, '-DNA=%d' % (n - 3), '-DNB=7'), solids, seven, str(seed), str(UNIT), raw]
    t = time.monotonic()
    rec = {'unit': '%s-%d' % (phase, k), 'phase': phase, 'seed': seed, 'lost': True}
    try:
        p = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=UNIT + GRACE)
        rows = [list(map(int, m.groups())) for m in LINE.finditer(p.stdout)]
        m = TOTAL.search(p.stdout)
        if p.returncode == 0 and rows and m:
            num = list(map(int, lines(only))) if only else None
            rec.update(lost=False, hitwalks=int(m[2]), **{c: sum(r[i + 1] for r in rows) for i, c in enumerate(COLS)})
            rec['places'] = [[num[r[0]] if num else r[0], *r[1:]] for r in rows]
        else:
            rec['error'] = (p.stderr + p.stdout)[-300:]
    except subprocess.TimeoutExpired:
        rec['error'] = 'no end %d s after its time' % GRACE
    rec['seconds'] = round(time.monotonic() - t)
    found = open(raw).read().splitlines() if os.path.exists(raw) else []
    rec['exact'] = [save(x, '%s-%d-%d' % (phase, k, i), n == 15 or i == 0) for i, x in enumerate(found[:20])]
    with open(os.path.join(out, 'results.jsonl'), 'a') as f:
        f.write(json.dumps(rec) + '\n')
    print('%s %s: %s%s' % (time.strftime('%H:%M'), rec['unit'], rec.get('error') or '%d walks, %d types, %d searched, %d walks with a solid' % (rec['walks'], rec['types'], rec['searched'], rec['hitwalks']),
          '; exact: %s' % rec['exact'] if found else ''), flush=True)
    return rec


def hit():
    return [r['unit'] for r in records() if not r['phase'].endswith('control') and any(e['pass'] for e in r['exact'])]


def control_passed(name):
    R = [r for r in records() if r['phase'] == name]
    w, ok = sum(r.get('hitwalks', 0) for r in R), any(e['pass'] for r in R for e in r['exact'])
    print('control: %d units, %d walks with a solid with 11 faces (needed %d), a solid passed both exact checks: %s' % (len(R), w, PASS, ok), flush=True)
    return w >= PASS and ok


def both(line):
    tag = hashlib.sha256(line.encode()).hexdigest()[:12]
    return exact(line, os.path.join(WORK, 'test-%s.json' % tag))['pass'], exact(line, os.path.join(WORK, 'damaged-%s.json' % tag), drop=1)['pass']


def test():
    """The exact checks accept all known solids with 11 faces, and nine of the control whose gap to the plane at infinity is below 0.005, and refuse each of them without one of its cells."""
    L = [x for f in (os.path.join(REV, '2026-12-24-words-for-fifteen', 'solids-11.txt'), os.path.join(HERE, 'thin-gap-11.txt')) for x in open(f)]
    with ProcessPoolExecutor(6) as ex:
        R = list(ex.map(both, L))
    print('known solids: %d of %d accepted; with one cell taken away: %d accepted' % (sum(g for g, _ in R), len(R), sum(b for _, b in R)), flush=True)
    return all(g and not b for g, b in R)


def sanitized(sec=20):
    """The search for 11 and 15 faces in binaries that stop at an array overrun or an overflow (SAN=1 of cc.sh)."""
    def one(n):
        src = os.path.join(BLOCKS, 'glue.cpp')
        exe = make('glue%d-san' % n, lambda t: subprocess.run(['bash', os.path.join(REV, '2026-12-24-balanced-planes', 'cc.sh'), t, src, str(n), '-DNA=%d' % (n - 3), '-DNB=7'], check=True, env={**os.environ, 'SAN': '1'}),
                   ''.join(map(sha, (src, os.path.join(BLOCKS, 'blocks.hpp'), os.path.join(REV, '2026-12-24-balanced-planes', 'grp.hpp')))))
        solids = os.path.join(BLOCKS, 'solids-8.txt' if n == 11 else 'solid-12-rule.txt')
        p = subprocess.run([exe, solids, write('s7.txt', open(os.path.join(BLOCKS, 'solids-7.txt')).readline()), '1', str(sec), os.devnull], env={**os.environ, **ENV}, capture_output=True, text=True, timeout=sec + GRACE)
        print('sanitized search, %d faces: %s' % (n, 'clean' if p.returncode == 0 and TOTAL.search(p.stdout) else p.stderr[-600:]), flush=True)
        return p.returncode == 0
    with ThreadPoolExecutor(2) as ex:
        return all(list(ex.map(one, (11, 15))))


def day(cores):
    out, P = os.path.join(HERE, 'results', 'day'), phases()
    if not test():
        sys.exit('EXACT CHECKS FAILED THEIR TEST')
    for name in ('control', 'rule-first', 'rule-rest'):
        n, solids, only, extra, count, seed = P[name]
        done = {r['unit'] for r in records()}
        U = [(name, k, n, solids, only, extra, seed + k) for k in range(count) if '%s-%d' % (name, k) not in done]
        binary(n, '-DNA=%d' % (n - 3), '-DNB=7')
        with ThreadPoolExecutor(cores) as ex:
            list(ex.map(lambda u: None if hit() or os.path.exists(STOP) else run_unit(u, out), U))
        if hit():
            sys.exit('SOLID WITH 15 FACES, both exact checks passed: %s. Next: candidate-check' % hit())
        if os.path.exists(STOP):
            sys.exit('stopped; the next start goes on')
        if name == 'control' and not control_passed(name):
            sys.exit('CONTROL FAILED: no search for 15')


def night(shard, shards):
    done = {r['unit'] for r in records()}
    if not control_passed('control'):
        sys.exit('the control of the day has not passed')
    for u in [u for u in night_units() if '%s-%d' % u[:2] not in done][shard::shards]:
        if hit() or os.path.exists(STOP):
            break
        run_unit(u, os.path.join(HERE, 'results', str(shard)))


def status():
    R = records()
    print('%-14s %6s %5s %8s %9s %9s %8s %5s %7s %s' % ('phase', 'units', 'lost', 'walks', 'types', 'searched', 'no core', 'cut', 'solids', 'walks per place: least, mean'))
    for name, total in (('control', 8), ('rule-first', 72), ('rule-rest', 48), ('night-control', 13), ('night1', 923), ('night2-control', 12), ('night2', 720)):
        r = [x for x in R if x['phase'] == name]
        if not r:
            continue
        per, s = collections.Counter(), {c: sum(x.get(c, 0) for x in r) for c in (*COLS, 'hitwalks')}
        for x in r:
            for p in x.get('places', []):
                per[p[0]] += p[1]
        print('%-14s %3d/%-3d %4d %8d %9d %9d %8d %5d %7d %s' % (name, len(r), total, sum(x['lost'] for x in r), s['walks'], s['types'], s['searched'], s['nocore'], s['cut'],
              s['hitwalks'], '%d, %.0f over %d places' % (min(per.values()), sum(per.values()) / len(per), len(per)) if per else ''))
    if hit():
        print('SOLID WITH 15 FACES, both exact checks passed:', hit())
    odd = [r['unit'] for r in R if any(not e['pass'] for e in r['exact']) and r['unit'] != 'night-control-8']      # explained in CONCLUSION.md, passes now
    if odd:
        print('look at these: a line of the search failed the exact checks in', odd)


if __name__ == '__main__':
    os.makedirs(WORK, exist_ok=True)
    a = sys.argv
    if a[1] == 'day':
        day(int(a[2]))
    elif a[1] == 'night':
        night(int(a[2]), int(a[3]))
    elif a[1] == 'test':
        sys.exit(not (test() and sanitized()))
    else:
        status()
