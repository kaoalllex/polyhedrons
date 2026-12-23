"""Annealing over planes and convex pieces (PLAN.md).
usage: run_pan.py SHARD SHARDS | run_pan.py status
The mix of jobs is in jobs.json: name, faces n, pieces m, largest piece, steps of one run, first and last temperature, share of the time.  A shard always takes the job that is furthest behind its share,
runs pan for one slice, checks every solid exactly and writes one record.  A solid with a number of faces for which none is known stops all shards."""
import collections
import glob
import hashlib
import itertools
import json
import os
import subprocess
import sys
import time
from decimal import Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
WORK = os.path.join(ROOT, 'overnight', 'work', 'E-261223-09-annealing')
STOP = os.path.join(HERE, 'results', 'stop.requested')
sys.path[:0] = [os.path.join(ROOT, d) for d in ('reviews/2026-12-22-joint-annealing', 'code', 'verification', 'experiments/E-261222-02-fifteen-faces-by-merging')]
SLICE = 100                                              # seconds; a slice ends with the run that is going on


def program():
    src = open(os.path.join(HERE, 'pan.cpp'), 'rb').read()
    out = os.path.join(WORK, 'pan-' + hashlib.sha256(src).hexdigest()[:8])
    if not os.path.exists(out):
        tmp = '%s.%d' % (out, os.getpid())
        subprocess.run(['clang++', '-O3', '-march=native', '-std=c++17', '-o', tmp, os.path.join(HERE, 'pan.cpp')], check=True)
        os.replace(tmp, out)
    return out


def solid(line, path):
    """integer planes and cells of one output line, both exact checks; returns (map code, V E F chi) or None"""
    import night
    from tocand import solve
    from verify_candidate import verify_file
    w = line.split()
    i, j = w.index('planes'), w.index('pieces')
    H = [tuple(int(Decimal(v) * 10**12) for v in p.split(',')) for p in w[i + 1:j]]
    T = [sum(1 << (ord(c) - 97) for c in t) for t in w[j + 1:]]
    n, cells = len(H), set()

    def d3(r):
        return r[0][0] * (r[1][1] * r[2][2] - r[1][2] * r[2][1]) - r[0][1] * (r[1][0] * r[2][2] - r[1][2] * r[2][0]) + r[0][2] * (r[1][0] * r[2][1] - r[1][1] * r[2][0])

    for t in itertools.combinations(range(n), 3):           # every cell of a simple arrangement has a corner
        p = [(-1) ** x * d3([[H[r][y] for y in range(4) if y != x] for r in t]) for x in range(4)]
        if p[3] < 0:
            p = [-v for v in p]
        q = sum(1 << x for x in range(n) if x not in t and sum(u * v for u, v in zip(H[x], p)) > 0)
        cells |= {q | sum(1 << t[y] for y in range(3) if o >> y & 1) for o in range(8)}
    cells = sorted(q for q in cells if any(t & q == t for t in T))
    r = solve(H, set(cells))
    if not r:
        return None
    json.dump({'planes': H, 'links': {str(a): list(v) for a, v in r[0].items()}, 'cells': cells}, open(path, 'w'))
    (rep,) = verify_file(path, target='all-pairs')
    c = subprocess.run([sys.executable, os.path.join(ROOT, 'witnesses', 'verify_s1_cells.py'), path], capture_output=True, text=True)
    if not rep['PASS'] or c.returncode:
        return None
    return night.map_code(json.load(open(path))['links']), rep['V_E_F_chi']


def known(n):
    return n in (4, 7, 11) or n % 2 == 0


def records():
    return [json.loads(x) for f in sorted(glob.glob(os.path.join(HERE, 'results', '[0-9]*', 'results.jsonl'))) for x in open(f) if x.endswith('\n')]


def main(shard):
    os.makedirs(WORK, exist_ok=True)
    os.makedirs(os.path.join(HERE, 'results', 'solids'), exist_ok=True)
    pan, plan = program(), json.load(open(os.path.join(HERE, 'jobs.json')))
    end, mine = time.monotonic() + plan['minutes'] * 60, collections.Counter()
    slices = sum(1 for r in records() if r['shard'] == shard)
    while time.monotonic() < end and not os.path.exists(STOP):
        job = min(plan['jobs'], key=lambda u: mine[u['name']] / u['share'])
        seed = 1000003 * (shard + 1) + slices
        slices += 1
        t = time.monotonic()
        a = [pan, job['n'], job['m'], min(SLICE, max(5, end - t)), seed, job['steps'], job['hi'], job['lo']]
        out = os.path.join(WORK, '%d.out' % shard)
        with open(out, 'w') as o, open(out + '.err', 'w') as e:
            q = subprocess.Popen(['nice', '-n', '5'] + [str(x) for x in a], env=dict(os.environ, BIG=str(job['big']), W=job.get('weights', '1,1,0,1,.3')), stdout=o, stderr=e)
            while q.poll() is None:
                time.sleep(1)
                if os.path.exists(STOP):
                    q.terminate()
        wall = time.monotonic() - t
        mine[job['name']] += wall
        lines = [x for x in open(out) if x.startswith('solid') and x.rstrip().split(' pieces ')[-1].count(' ') == job['m'] - 1]
        err = open(out + '.err').read().strip()
        rec = dict(shard=shard, job=job['name'], n=job['n'], seed=seed, wall=round(wall, 1), found=len(lines), maps=[], failed=0, best=err.split('best energies')[-1].split() if 'best energies' in err else [])
        for k, line in enumerate(lines[:200 if not known(job['n']) else 5]):
            path = os.path.join(HERE if not known(job['n']) else WORK, *(['results', 'solids'] if not known(job['n']) else []), '%s_%d_%d.json' % (job['name'], seed, k))
            r = solid(line, path)
            if r is None:
                rec['failed'] += 1
                continue
            rec['maps'].append([r[0], r[1][0]])
            if not known(job['n']):
                open(path[:-5] + '.txt', 'w').write(line)
                open(STOP, 'w').close()
                print('%s SOLID WITH %d FACES, V E F chi %s, %s' % (time.strftime('%H:%M'), job['n'], r[1], os.path.basename(path)), flush=True)
        open(os.path.join(HERE, 'results', str(shard), 'results.jsonl'), 'a').write(json.dumps(rec) + '\n')
        print('%s %s: %d solids, %.0f s, best energies %s' % (time.strftime('%H:%M'), job['name'], len(lines), wall, ' '.join(rec['best'][:4])), flush=True)


def status():
    R = records()
    for name in dict.fromkeys(r['job'] for r in R):
        r = [x for x in R if x['job'] == name]
        s, best = sum(x['wall'] for x in r), collections.Counter()
        for x in r:
            for b in x['best']:
                e, c = b.split(':')
                best[int(e)] += int(c)
        maps = {tuple(m) for x in r for m in x['maps']}
        print('%-10s %6.1f core-min, %5d solids (%.3f for one core-min), %d failed a check, %d maps among the checked ones; runs by best energy %s' % (
            name, s / 60, sum(x['found'] for x in r), sum(x['found'] for x in r) / max(s / 60, 1e-9), sum(x['failed'] for x in r), len(maps), {e: best[e] for e in range(5)}))


if __name__ == '__main__':
    if sys.argv[1] == 'status':
        status()
    else:
        main(int(sys.argv[1]))
