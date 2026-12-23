"""Stage 1 of E-261222-02 (PLAN.md): controls, then eight engine processes; prints a table and writes OUT/summary.json.
usage: pilot.py OUT [SECONDS | controls]
The binary, the start states and the raw states go to overnight/work/E-261222-02/, which is not in git."""
import collections
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'reviews', '2026-12-22-joint-annealing')
WORK = os.path.join(ROOT, 'overnight', 'work', 'E-261222-02')
sys.path[:0] = [SRC, os.path.join(ROOT, 'code'), os.path.join(ROOT, 'verification')]
from tocand import solve  # noqa: E402
from verify_candidate import verify_file  # noqa: E402

INPUTS = ['an19.cpp', 'eng4.hpp', 'grp.hpp', 'merge_seeds.py', 'families/16-faces-112-solids.txt',
          'near-misses/nm_a9_C2_g.g.g.g.g.i_501_2158.txt']
FLAGS = '-O3 -march=native -ffast-math -std=c++17'.split()
BASE = dict(RB='1', SG='-1', PD='.5', PR='.5', MD='1', EM='3.3', S2='300000', TRY='60', TD='1e-9', TV='1e-11',
            ZM='.1', ZF='0', T2A='.25', T2B='.35')
FREE = dict(ZM='.15', T2A='.35', T2B='.48')          # random starts, as in the review's README
SHORT, LONG = ('.5', '.4', '1000000'), ('.5', '.35', '3000000')
C15, C11 = 'g,g,g,g,g,g,g,i', 'g,g,g,g,g,i'
POOL = dict(EM='9.9')                                # keep good states at any energy seen at 15 faces
# name: group, plane orbits, schedule of random starts, settings that differ from BASE, seed
UNITS = {
    '15-merge-short': ('C2', C15, SHORT, dict(POOL, MERGE='m15.txt', GD='1', GR='.3'), 1),
    '15-merge-hot': ('C2', C15, SHORT, dict(POOL, MERGE='m15.txt', GD='1', GR='.3', S2='1000000', T2A='.35', T2B='.5'), 2),
    '15-merge-cold': ('C2', C15, SHORT, dict(POOL, MERGE='m15.txt', GD='.1', GR='.3', S2='1000000', T2A='.2', T2B='.3'), 3),
    '15-random': ('C2', C15, LONG, dict(POOL, PR='.3', S2='1000000', T2A='.3', T2B='.45'), 4),
    '15-two-lines': ('C2', C15, LONG, dict(POOL, PR='.3', S2='1000000', T2A='.3', T2B='.45', BASES='yyyyxxxX', DL='.3'), 5),
    '11-merge-a': ('C2', C11, SHORT, dict(MERGE='m11.txt', GD='1', GR='.3'), 6),
    '11-merge-b': ('C2', C11, SHORT, dict(MERGE='m11.txt', GD='1', GR='.3'), 7),
    '16-two-lines': ('D2', 'g,g,g,g', SHORT, dict(BASES='pppp', DL='.3', T2A='.35', T2B='.48'), 8),
}
LINE = re.compile(r'N=(\d+) .*?runs (\d+) steps ([\d.e+]+)M .*?hits (\d+) .*?best:((?: [\d.]+:\d+)+)')


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def engine(name, group, orbits, sched, env, seed, sec):
    """One engine process in its own folder; returns the parsed result line, or the text of an engine stop."""
    cwd = os.path.join(WORK, name)
    os.makedirs(cwd, exist_ok=True)
    e = dict(BASE, **env)
    if 'MERGE' in e:
        e['MERGE'] = os.path.join(WORK, e['MERGE'])
    cmd = ['nice', '-n', '5', os.path.join(WORK, 'an19'), group, orbits, str(sec), str(seed), *sched, '.93', '1', '1.6', '1.6', '1']
    r = subprocess.run(cmd, cwd=cwd, env=dict(os.environ, **e), capture_output=True, text=True, timeout=sec + 60)
    open(os.path.join(cwd, 'log.txt'), 'a').write('%s seed %d %d s rc %d\n%s%s\n' % (name, seed, sec, r.returncode, r.stderr, r.stdout))
    m = LINE.search(r.stdout)
    if r.returncode or not m:
        return {'stopped': (r.stdout.strip().split('\n') or [''])[-1][:80], 'rc': r.returncode}
    n, runs, steps, hits, best = m.groups()
    hist = {float(k): int(v) for k, v in (x.split(':') for x in best.split())}
    return {'n': int(n), 'runs': int(runs), 'steps': float(steps) * 1e6, 'hits': int(hits), 'best': hist}


def raw(name):
    return [x for f in sorted(glob.glob(os.path.join(WORK, name, 'a9_*.txt'))) for x in open(f)]


def exact(line, path, drop=0):
    """Raw state to a candidate file (planes rounded at 1e-12), then two exact checks that share no code."""
    w = line.split()
    n = int(w[0])
    H = [tuple(round(float(x) * 10**12) for x in p.split(',')) for p in w[1:n + 1]]
    cells = sorted(map(int, w[n + 2:]))[drop:]
    r = solve(H, set(cells))
    if not r:
        return {'faces': n, 'valid': False, 'pass': False}
    json.dump({'planes': H, 'links': {str(k): list(v) for k, v in r[0].items()}, 'cells': cells}, open(path, 'w'))
    (rep,) = verify_file(path, target='all-pairs')
    c = subprocess.run([sys.executable, os.path.join(ROOT, 'witnesses', 'verify_s1_cells.py'), path], capture_output=True, text=True)
    return {'faces': n, 'valid': True, 'V_E_F_chi': rep['V_E_F_chi'], 'all_pairs': bool(rep['PASS']), 'cells': c.returncode == 0,
            'pass': bool(rep['PASS']) and c.returncode == 0}


def merge(src_lines, out):
    p = os.path.join(WORK, out + '.src')
    open(p, 'w').write(''.join(src_lines))
    r = subprocess.run([sys.executable, os.path.join(SRC, 'merge_seeds.py'), p, os.path.join(WORK, out)], capture_output=True, text=True, check=True)
    return int(r.stdout.split()[0])


def controls(out):
    """8 -> 7 faces must give many solids and one that passes both checks; a damaged solid and a near-miss must fail."""
    engine('base8', 'D2', 'g,g', ('.5', '.4', '300000'), FREE, 1, 2)
    s8 = raw('base8')[:56]
    starts = merge(s8, 'm7.txt')
    r = engine('7-merge', 'C2', 'g,g,g,i', SHORT, dict(MERGE='m7.txt', GD='1', GR='.3'), 1, 5)
    line = raw('7-merge')[0]
    near = open(os.path.join(SRC, INPUTS[5])).readline()
    res = {'solids_8': len(s8), 'starts_7': starts, 'hits_7': r.get('hits'), 'good': exact(line, os.path.join(out, 'control_7_faces.json')),
           'damaged': exact(line, os.path.join(WORK, 'damaged.json'), drop=1), 'near_miss_11': exact(near, os.path.join(WORK, 'near.json'))}
    res['pass'] = res['hits_7'] >= 100 and res['good']['pass'] and not res['damaged']['pass'] and not res['near_miss_11']['pass']
    return res


def main():
    out = sys.argv[1]
    arg = sys.argv[2] if len(sys.argv) > 2 else '500'
    t0 = time.monotonic()
    os.makedirs(out, exist_ok=True)
    if glob.glob(os.path.join(WORK, '*', 'a9_*')):
        sys.exit('raw states of an earlier run are in %s; move them away first' % WORK)
    os.makedirs(WORK, exist_ok=True)
    subprocess.run(['clang++', *FLAGS, '-o', os.path.join(WORK, 'an19'), os.path.join(SRC, 'an19.cpp')], check=True, capture_output=True)
    S = {'inputs': {f: sha(os.path.join(SRC, f)) for f in INPUTS}, 'pilot.py': sha(os.path.abspath(__file__)), 'flags': FLAGS}
    S['controls'] = controls(out)
    print('controls', json.dumps(S['controls']), flush=True)
    if not S['controls']['pass'] or arg == 'controls':
        json.dump(S, open(os.path.join(out, 'summary.json'), 'w'), indent=1)
        sys.exit(0 if S['controls']['pass'] else 'CONTROL FAILED')
    sec = int(arg)
    T = [threading.Thread(target=engine, args=('base12-%d' % i, 'D2', 'g,g,g', SHORT, FREE, 100 + i, 20)) for i in range(8)]
    [t.start() for t in T], [t.join() for t in T]
    s12 = [x for i in range(8) for x in raw('base12-%d' % i)]
    S['starts'] = {'solids_12': len(s12), '11': merge(s12, 'm11.txt'), '15': merge(open(os.path.join(SRC, INPUTS[4])).readlines(), 'm15.txt')}
    print('start states', S['starts'], 'after %.0f s' % (time.monotonic() - t0), flush=True)
    R = collections.defaultdict(list)

    def lane(name):
        group, orbits, sched, env, seed = UNITS[name]
        end = time.monotonic() + sec
        while end - time.monotonic() > 20:           # an engine stop loses its slice; go on with the next seed
            t = time.monotonic()
            r = engine(name, group, orbits, sched, env, seed, int(end - t))
            R[name].append(dict(r, seed=seed, seconds=round(time.monotonic() - t)))
            seed += 1000
    T = [threading.Thread(target=lane, args=(u,)) for u in UNITS]
    [t.start() for t in T], [t.join() for t in T]
    S['units'] = {}
    print('%-15s %7s %9s %5s %6s %11s %9s  %s' % ('unit', 'runs', 'steps', 'hits', 'lost s', 'near/core-h', 'lowest', 'runs by best energy'))
    for u in UNITS:
        ok = [r for r in R[u] if 'runs' in r]
        h = collections.Counter()
        for r in ok:
            h.update(r['best'])
        core = sum(r['seconds'] for r in ok) / 3600
        near = sum(c for e, c in h.items() if e <= 1.65)
        hits = [exact(x, os.path.join(out, '%s_%d.json' % (u, i))) for i, x in enumerate(raw(u)[:5])]
        S['units'][u] = d = {'slices': R[u], 'runs': sum(r['runs'] for r in ok), 'steps': sum(r['steps'] for r in ok), 'hits': sum(r['hits'] for r in ok),
                             'lost_s': sum(r['seconds'] for r in R[u] if 'runs' not in r), 'near_per_core_h': round(near / core) if core else None,
                             'lowest': min(h) if h else None, 'exact': hits}
        print('%-15s %7d %9.2e %5d %6d %11s %9s  %s' % (u, d['runs'], d['steps'], d['hits'], d['lost_s'], d['near_per_core_h'], d['lowest'],
                                                       ' '.join('%.1f:%d' % x for x in sorted(h.items())[:6])))
        for x in hits:
            print('    exact', x)
    S['wall_s'] = round(time.monotonic() - t0)
    json.dump(S, open(os.path.join(out, 'summary.json'), 'w'), indent=1)
    print('wall', S['wall_s'], 's')


if __name__ == '__main__':
    main()
