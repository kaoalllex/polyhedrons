"""E-261226-04 (PLAN.md): joint annealing of planes and cells from random planes with a half-turn, without any rule taken from known solids.
usage: anneal.py run SHARD SHARDS | anneal.py status | anneal.py test
A unit is one process of the annealer with its own seed and adds one record to results/<SHARD>/results.jsonl; units with a record never run again. Binaries and raw solids stay in overnight/work/E-261226-04.
The engine is ../../reviews/2026-12-22-joint-annealing/an19.cpp with two more kinds of planes (PATCH) for the variants "hub": q passes the point (1, 0, 0) at a distance of at most DL, Q is the kept plane z = 0 at most DL away."""
import collections
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'reviews', '2026-12-22-joint-annealing')
WORK = os.path.join(ROOT, 'overnight', 'work', 'E-261226-04')
STOP = os.path.join(HERE, 'results', 'stop.requested')
sys.path[:0] = [SRC, os.path.join(ROOT, 'code')]
UNIT = 600                                    # seconds
BASE = dict(RB='1', PR='.5', PD='.5', MD='1', EM='3.3', S2='300000', T2A='.35', T2B='.48', TRY='60', ZM='.15', TD='1e-9', TV='1e-11', PW='.6')
# DL: all planes within this distance of one point and its image; T: first and last temperature of a run; steps: length of a run; the rest goes to the engine as it is
VARIANTS = {'free': {}, 'hub-02': {'DL': '.02'}, 'hub-10': {'DL': '.1'}, 'long': {'steps': '3000000', 'S2': '1000000'}, 'short': {'steps': '300000', 'S2': '100000'},
            'starts': {'PR': '1'}, 'restarts': {'PR': '.2'}, 'cool': {'T': ('.45', '.35'), 'T2A': '.3', 'T2B': '.42'},
            # two steps (amendment 1), for odd numbers: near-solids without the plane across the axis, energy at most ES, then this plane at every height (addx.cpp)
            'steps-hub': {'ES': '2.7', 'DL': '.02'},
            'hub-005': {'DL': '.005'}, 'hub-001': {'DL': '.001'}, 'hub-cool': {'DL': '.02', 'T': ('.45', '.35'), 'T2A': '.3', 'T2B': '.42'}, 'hub-short': {'DL': '.02', 'steps': '300000', 'S2': '100000'}}
# phase: faces, variants (taken in turn), units, first seed
PHASES = {'tune-12': (12, ['free', 'hub-02', 'hub-10', 'long', 'short', 'starts', 'restarts', 'cool'], 40, 1001),
          'scale-12': (12, ['hub-005', 'hub-001', 'hub-cool', 'hub-short'], 16, 2001), 'rung-11': (11, ['hub-02', 'steps-hub'], 12, 3001),
          'first-13': (13, ['hub-02'], 6, 4001), 'first-15': (15, ['hub-02'], 6, 5001)}
OPEN = (13, 15)                               # a solid with so many faces stops everything
LINE = re.compile(r'runs (\d+) steps ([\d.e+]+)M .*?hits (\d+) .*?best:((?: [\d.]+:\d+)*)')
PATCH = (
    ("if(b=='g'||b=='i')return true;if(b=='A')", "if(b=='q')return fabs(h[0]+h[3])<=DL;if(b=='Q')return fabs(h[3])<=DL;"),
    ("if(b=='g'||b=='i')return E.I.rnd(o,rng);if(b=='A'||b=='H')",
     "if(b=='q')for(;;){V4 q={rng.g(),rng.g(),rng.g(),0};q=pn(q,o);q[3]=-q[0]+.4*DL*rng.g();q=pn(q,o);if(inbox(o,q))return q;}if(b=='Q')for(;;){V4 q={0,0,1,.4*DL*rng.g()};q=pn(q,o);if(inbox(o,q))return q;}"),
    ("if(BS[o]=='x'||BS[o]=='y'||BS[o]=='X'||BS[o]=='Y'){const bool X=",
     "if(BS[o]=='q'){double d=h[0]+h[3];if(rot){double s2=pow(10.,.1-3*rng.u());int z=rng.below(5);for(int x=0;x<3;x++)if(z>2||z==x)h[x]+=s2*rng.g();}else d+=sg*rng.g();h[3]=-h[0]+d;return;}if(BS[o]=='Q'){if(!rot)h[3]+=sg*rng.g();return;}"))


def engine(san=False):
    text = open(os.path.join(SRC, 'an19.cpp')).read()
    for place, new in PATCH:
        assert text.count(place) == 1, place
        text = text.replace(place, new + place)
    text = text.replace('#include "eng4.hpp"', '#include "%s"' % os.path.join(SRC, 'eng4.hpp'))
    key = hashlib.sha256((text + ''.join(open(os.path.join(SRC, f)).read() for f in ('eng4.hpp', 'grp.hpp'))).encode()).hexdigest()[:8]
    exe = os.path.join(WORK, 'hub%s-%s' % ('-san' if san else '', key))
    if not os.path.exists(exe):
        tmp = '%s.%d' % (exe, os.getpid())
        with open(tmp + '.cpp', 'w') as f:
            f.write(text)
        flags = ['-O1', '-g', '-fsanitize=address,undefined', '-fno-sanitize-recover=all'] if san else ['-O3', '-march=native', '-ffast-math']
        subprocess.run(['clang++', *flags, '-std=c++17', '-o', tmp, tmp + '.cpp'], check=True)
        os.replace(tmp, exe)
        os.remove(tmp + '.cpp')
    return exe


def addx(n, san=False):
    """the program of the second step for n planes"""
    here = os.path.join(ROOT, 'reviews', '2026-12-26-judgement', 'addx.cpp')
    deps = [here] + [os.path.join(ROOT, 'reviews', *p) for p in (('2026-12-25-blocks', 'blocks.hpp'), ('2026-12-24-balanced-planes', 'grp.hpp'))]
    exe = os.path.join(WORK, 'addx%d%s-%s' % (n, '-san' if san else '', hashlib.sha256(b''.join(open(f, 'rb').read() for f in deps)).hexdigest()[:8]))
    if not os.path.exists(exe):
        tmp = '%s.%d' % (exe, os.getpid())
        subprocess.run(['bash', os.path.join(ROOT, 'reviews', '2026-12-24-balanced-planes', 'cc.sh'), tmp, here, str(n)], check=True, env={**os.environ, 'SAN': '1' if san else ''})
        os.replace(tmp, exe)
    return exe


def two_steps(exe, n, v, seed, sec, folder, second=None):
    """annealing with n - 1 planes for 70 % of the time, then the second step on its states of low energy, the lowest first; solids go to a9_steps.txt"""
    t0 = time.time()
    p = subprocess.run(['nice', '-n', '5', exe, 'C2', ','.join('g' * (n // 2)), str(int(.7 * sec)), str(seed), '.5', '.4', '1000000', '.93', '1', '1.6', '1.6', '1'],
                       cwd=folder, env={**os.environ, **BASE, 'EVERY': '1', **v, **({'BASES': 'q' * (n // 2)} if 'DL' in v else {})}, capture_output=True, text=True, timeout=sec + 300)
    states = [x.rsplit(' ', 1) for f in glob.glob(os.path.join(folder, 'ev_*.txt')) for x in open(f).read().splitlines()] + [(x, '0') for x in solids(folder)]
    for f in glob.glob(os.path.join(folder, 'a9_*.txt')):      # solids with n - 1 faces are starts, not hits
        os.rename(f, os.path.join(folder, 'even_' + os.path.basename(f)))
    states.sort(key=lambda t: float(t[1]))
    total = collections.Counter()
    for i in range(0, len(states), 20):
        if time.time() - t0 > sec:
            break
        with open(os.path.join(folder, 'states.txt'), 'w') as f:
            f.write(''.join(x + '\n' for x, _ in states[i:i + 20]))
        q = subprocess.run(['nice', '-n', '5', second or addx(n), 'states.txt', '1', '20000', 'x.txt'], cwd=folder, capture_output=True, text=True, timeout=sec + 300)
        m = re.search(r'(\d+) states, (\d+) with a place for x; (\d+) places, (\d+) cut', q.stdout)
        if q.returncode or not m:
            return subprocess.CompletedProcess(p.args, 1, p.stdout, 'second step: ' + (q.stderr + q.stdout)[-250:])
        total.update(dict(zip(('states', 'repaired', 'places', 'cut'), map(int, m.groups()))))
    if os.path.exists(os.path.join(folder, 'x.txt')):
        with open(os.path.join(folder, 'a9_steps.txt'), 'w') as f:
            for x in open(os.path.join(folder, 'x.txt')):
                _, planes, cells = x.split('|')
                f.write('%s cells %s\n' % (planes.strip(), cells.strip()))
    p.second = {**total, 'kept': len(states)}
    return p


def anneal(exe, n, variant, seed, sec, folder):
    """one process; it writes its solids to a9_*.txt in its own folder"""
    os.makedirs(folder, exist_ok=True)
    v = dict(VARIANTS[variant])
    if variant.startswith('steps'):
        return two_steps(exe, n, v, seed, sec, folder)
    hot, cold = v.pop('T', ('.5', '.4'))
    steps = v.pop('steps', '1000000')
    if 'DL' in v:
        v['BASES'] = 'q' * (n // 2) + 'Q' * (n % 2)
    orbits = ','.join('g' * (n // 2) + 'i' * (n % 2))
    return subprocess.run(['nice', '-n', '5', exe, 'C2', orbits, str(sec), str(seed), hot, cold, steps, '.93', '1', '1.6', '1.6', '1'], cwd=folder, env={**os.environ, **BASE, **v}, capture_output=True, text=True, timeout=sec + 300)


def exact(line, name, drop=0):
    """both exact checks for one raw solid; drop: without its first cells"""
    from tocand import solve
    w = line.split()
    n = int(w[0])
    planes = [tuple(round(float(x) * 10**12) for x in p.split(',')) for p in w[1:n + 1]]
    cells = sorted(map(int, w[n + 2:]))[drop:]
    r = solve(planes, set(cells))
    if not r:
        return {'pass': False}
    links, v = r
    file = os.path.join(WORK, name + '.json')
    with open(file, 'w') as f:
        json.dump({'planes': planes, 'links': {str(k): list(x) for k, x in links.items()}, 'cells': cells}, f)
    a = subprocess.run([sys.executable, os.path.join(ROOT, 'verification', 'verify_candidate.py'), file, '--all-pairs'], capture_output=True, text=True)
    b = subprocess.run([sys.executable, os.path.join(ROOT, 'witnesses', 'verify_s1_cells.py'), file], capture_output=True, text=True)
    V, E, F, chi = v['V_E_F_chi']
    return {'pass': ' 1 PASS, 0 fail' in a.stdout and b.stdout.startswith('OK '), 'V': V, 'E': E, 'faces': F, 'genus': 1 - chi // 2, 'file': os.path.basename(file)}


def solids(folder):
    return [x for f in sorted(glob.glob(os.path.join(folder, 'a9_*.txt'))) for x in open(f).read().splitlines()]


def records():
    return [json.loads(x) for f in sorted(glob.glob(os.path.join(HERE, 'results', '*', 'results.jsonl'))) for x in open(f) if x.endswith('}\n')]


def units():
    """the phases mixed evenly, so that a run that ends early has seen a part of each"""
    out = []
    for name, (n, variants, many, seed) in PHASES.items():
        out += [((k + .5) / many, seed + k, name, n, variants[k % len(variants)]) for k in range(many)]
    return [('%s-%d' % (name, seed), name, n, v, seed) for _, seed, name, n, v in sorted(out)]


def run(shard, shards):
    exe, done = engine(), {r['unit'] for r in records()}
    for unit, name, n, variant, seed in [u for u in units() if u[0] not in done][shard::shards]:
        if os.path.exists(STOP):
            break
        folder = os.path.join(WORK, unit)
        if os.path.exists(folder):            # an attempt that was killed
            os.replace(folder, '%s.%d' % (folder, time.time()))
        p = anneal(exe, n, variant, seed, UNIT, folder)
        m = LINE.search(p.stdout)
        checks = []
        for i, x in enumerate(solids(folder)):
            try:
                checks.append(exact(x, '%s-%d' % (unit, i)))
            except Exception as err:          # one odd line must not end the run; it stays in the raw file
                checks.append({'pass': False, 'error': repr(err)[:200]})
        rec = {'unit': unit, 'phase': name, 'faces': n, 'variant': variant, 'seed': seed, 'lost': not m, 'exact': checks}
        rec.update({'runs': int(m[1]), 'msteps': float(m[2]), 'hits': int(m[3]), 'lowest': dict(x.split(':') for x in m[4].split()), **getattr(p, 'second', {})} if m else {'error': (p.stderr + p.stdout)[-300:]})
        with open(os.path.join(HERE, 'results', str(shard), 'results.jsonl'), 'a') as f:
            f.write(json.dumps(rec) + '\n')
        print(time.strftime('%H:%M'), unit, variant, 'hits', rec.get('hits'), 'lowest', rec.get('lowest'), rec.get('error', ''), flush=True)
        if n in OPEN and any(c['pass'] for c in checks):
            print('*** SOLID WITH %d FACES, both exact checks passed: stop and use the skill candidate-check' % n, flush=True)
            open(STOP, 'w').close()


def status():
    R = [r for r in records() if not r['lost']]
    print('energies: 0 a solid, 1 a missing pair of faces, 1.6 a face in two pieces\n%-10s %-9s %5s %7s %8s %6s  %s' % ('phase', 'variant', 'units', 'runs', 'steps', 'solids', 'V/genus of the solids; lowest energies of the units without a solid'))
    for name, (n, variants, many, _) in PHASES.items():
        for i, v in enumerate(variants):
            r = [x for x in R if x['phase'] == name and x['variant'] == v]
            good = collections.Counter('%d/%d' % (c['V'], c['genus']) for x in r for c in x['exact'] if c['pass'])
            low = collections.Counter(min(x['lowest'], key=float) for x in r if x['lowest'] and not x['hits'])
            print('%-10s %-9s %2d/%-2d %7d %7.1fG %6d  %s; %s' % (name, v, len(r), len(range(i, many, len(variants))), sum(x['runs'] for x in r), sum(x['msteps'] for x in r) / 1000, sum(good.values()), dict(sorted(good.items())), dict(sorted(low.items(), key=lambda t: float(t[0])))))
    bad = [(x['unit'], c) for x in R for c in x['exact'] if not c['pass']]
    print('lost units %d; raw solids that fail an exact check %d %s' % (len(records()) - len(R), len(bad), bad[:3]))


def test():
    """a short sanitized run; solids with 8 faces from random planes pass both exact checks and are refused without a cell; every variant and 15 planes start"""
    import tempfile
    ok = True
    with tempfile.TemporaryDirectory(dir=WORK) as t:
        p = subprocess.run([addx(11, san=True), os.path.join(HERE, 'near-10-known.txt'), '1', '0', os.path.join(t, 'x.txt')], capture_output=True, text=True)
        lines = ['%s cells %s' % tuple(y.strip() for y in x.split('|')[1:]) for x in open(os.path.join(t, 'x.txt'))][:2]
        good = p.returncode == 0 and '16 states, 16 with a place for x' in p.stdout and all(exact(x, 'test')['pass'] and not exact(x, 'test-damaged', drop=1)['pass'] for x in lines)
        print('second step on 16 near-solids from known solids with 11 faces:', 'ok' if good else 'FAILED ' + (p.stdout + p.stderr)[-500:], flush=True)
        ok &= good
        for exe, n, v, sec in [(engine(True), 8, 'hub-02', 15), (engine(), 15, 'free', 3), (engine(), 11, 'steps-hub', 10)] + [(engine(), 8, v, 3) for v in VARIANTS if not v.startswith('steps')]:
            folder = os.path.join(t, '%s-%d-%s' % (os.path.basename(exe), n, v))
            p = anneal(exe, n, v, 1, sec, folder)
            raw = solids(folder)[:2]
            checks = [(exact(x, 'test')['pass'], exact(x, 'test-damaged', drop=1)['pass']) for x in raw]
            good = p.returncode == 0 and bool(LINE.search(p.stdout)) and (n != 8 or bool(raw)) and all(a and not b for a, b in checks)
            print(os.path.basename(exe), n, 'planes', v + ':', 'ok' if good else 'FAILED %s %s' % (p.returncode, p.stderr[-500:]), len(raw), 'solids, (whole, without a cell):', checks, flush=True)
            ok &= good
    return ok


if __name__ == '__main__':
    os.makedirs(WORK, exist_ok=True)
    if sys.argv[1] == 'run':
        run(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == 'test':
        sys.exit(not test())
    else:
        status()
