"""E-261226-02 (PLAN.md): do walks from random planes, led by the number of missing pairs, reach solids with 11 faces?
usage: temp.py run SHARD SHARDS | temp.py status | temp.py test
A unit is one process of climb.cpp with its own seed and adds one record to results/<SHARD>/results.jsonl; units with a record never run again. Binaries and raw hits stay in overnight/work/E-261226-02/, which is not in git."""
import collections
import json
import glob
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
STOP = os.path.join(HERE, 'results', 'stop.requested')
sys.path.insert(0, os.path.join(ROOT, 'experiments', 'E-261225-01-beam-on-twelve-faces'))
import beam  # noqa: E402   make() and the exact checks
beam.WORK = WORK = os.path.join(ROOT, 'overnight', 'work', 'E-261226-02')
REV, KNOWN = os.path.join(ROOT, 'reviews'), os.path.join(ROOT, 'reviews', '2026-12-24-words-for-fifteen', 'solids-11.txt')
UNIT, UNITS, NEED = 600, 30, 15      # seconds of a unit, units, solids with 11 faces that the gate needs
LINE = re.compile(r': (\d+) s, (\d+) walks .*?, (\d+) scores, .*?walks with a solid (\d+), .*?best score of the walks:(.*)')


def binary(n, san=False):
    cc = os.path.join(REV, '2026-12-24-balanced-planes', 'cc.sh')
    src = [os.path.join(HERE, 'climb.cpp'), os.path.join(REV, '2026-12-25-blocks', 'blocks.hpp'), os.path.join(REV, '2026-12-24-balanced-planes', 'grp.hpp'), os.path.join(REV, '2026-12-24-balanced-planes', 'arr21.hpp')]
    return beam.make('climb%d%s' % (n, '-san' if san else ''), lambda t: subprocess.run(['bash', cc, t, src[0], str(n)], check=True, env={**os.environ, **({'SAN': '1'} if san else {})}), ''.join(map(beam.sha, src)))


def climb(exe, seed, sec, raw, lam=0.0, bmax=8, **env):
    e = {k: v for k, v in os.environ.items() if k not in ('START', 'FAR')}
    return subprocess.run(['nice', '-n', '5', exe, str(seed), str(sec), '5000', str(bmax), '0.25', '6000', raw], env={**e, 'LAM': str(lam), **env}, capture_output=True, text=True, timeout=sec + 300)


def exact(raw, tag):
    """both exact checks for every line"""
    out = []
    for i, x in enumerate(open(raw).read().splitlines() if os.path.exists(raw) else []):
        try:
            out.append(beam.exact(x, os.path.join(WORK, 'check-%s-%d.json' % (tag, i))))
        except Exception as err:     # one odd line must not end the run; it stays in the raw file
            out.append({'pass': False, 'error': repr(err)[:200]})
    return out


def records():
    return [json.loads(x) for f in sorted(glob.glob(os.path.join(HERE, 'results', '*', 'results.jsonl'))) for x in open(f) if x.endswith('}\n')]


def run(shard, shards):
    done = {r['unit'] for r in records()}
    for k in [k for k in range(UNITS) if k not in done][shard::shards]:
        if os.path.exists(STOP):
            break
        lam, raw = 0.1 * (k % 2), os.path.join(WORK, 'unit-%d.txt' % k)
        if os.path.exists(raw):      # an attempt that was killed
            os.replace(raw, '%s.%d' % (raw, time.time()))
        p = climb(binary(11), 7001 + k, UNIT, raw, lam)
        m, e = LINE.search(p.stdout), exact(raw, 'unit-%d' % k)
        rec = {'unit': k, 'seed': 7001 + k, 'lam': lam, 'lost': not m, 'exact': e}
        rec.update(dict(seconds=int(m[1]), walks=int(m[2]), scores=int(m[3]), hits=int(m[4]), best=dict(x.split(':') for x in m[5].split())) if m else {'error': (p.stderr + p.stdout)[-300:]})
        with open(os.path.join(HERE, 'results', str(shard), 'results.jsonl'), 'a') as f:
            f.write(json.dumps(rec) + '\n')
        print(time.strftime('%H:%M'), 'unit', k, p.stdout.strip() or rec.get('error'), flush=True)


def status():
    R = [r for r in records() if not r['lost']]
    for lam in (0.0, 0.1):
        r, best = [x for x in R if x['lam'] == lam], collections.Counter()
        for x in r:
            best.update({int(k): int(v) for k, v in x['best'].items()})
        print('balance weight %.1f: %d of %d units, %d walks, %d solids with 11 faces; best temperature of the walks: %s' % (lam, len(r), UNITS // 2, sum(x['walks'] for x in r), sum(x['hits'] for x in r), dict(sorted(best.items()))))
    e = [y['pass'] for x in R for y in x['exact']]
    print('%d solids passed both exact checks of %d; %.0f core-minutes; the gate needs %d in %d' % (sum(e), len(e), sum(x['seconds'] for x in R) / 60, NEED, UNIT * UNITS // 60))


def test():
    """8 faces from random planes, 11 faces from known solids with 5 changed signs; both sanitized; every hit is checked exactly, and refused without one cell"""
    def one(job):
        n, sec, bmax, env = job
        raw = os.path.join(WORK, 'test-%d.txt' % n)
        open(raw, 'w').close()
        p = climb(binary(n, True), 1, sec, raw, 0.1, bmax, **env)
        L = open(raw).read().splitlines()[:5]
        E = [(beam.exact(x, os.path.join(WORK, 'test.%d.json' % n))['pass'], beam.exact(x, os.path.join(WORK, 'damaged.%d.json' % n), drop=1)['pass']) for x in L]
        print('sanitized, %d faces: %s %s; exact %s' % (n, 'clean' if p.returncode == 0 else p.stderr[-600:], p.stdout.strip(), E), flush=True)
        return p.returncode == 0 and bool(L) and all(a and not b for a, b in E)
    with ThreadPoolExecutor(2) as ex:
        return all(list(ex.map(one, [(8, 20, 6, {}), (11, 50, 8, {'START': KNOWN, 'FAR': '3'})])))


if __name__ == '__main__':
    os.makedirs(WORK, exist_ok=True)
    if sys.argv[1] == 'run':
        run(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == 'test':
        sys.exit(not test())
    else:
        status()
