"""E-261226-01 (PLAN.md): two new sheets in one thin plate of every known solid with 11 faces, to 13 faces, or in both, to 15 faces; controls: the same steps from 8 to 10 and to 12 faces.
usage: four.py run SHARD SHARDS | four.py status | four.py test
A unit is one process of reviews/2026-12-26-why-the-beam-fits/grow.cpp with its own seed and adds one record to results/<SHARD>/results.jsonl; units with a record never run again.
Binaries, starting solids and raw hits stay in overnight/work/E-261226-01/, which is not in git; solids that pass both exact checks go to results/solids/."""
import glob
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
FITS, CC = os.path.join(ROOT, 'reviews', '2026-12-26-why-the-beam-fits'), os.path.join(ROOT, 'reviews', '2026-12-24-balanced-planes', 'cc.sh')
STOP = os.path.join(HERE, 'results', 'stop.requested')
sys.path.insert(0, os.path.join(ROOT, 'experiments', 'E-261225-01-beam-on-twelve-faces'))
import beam  # noqa: E402   make() and the exact checks
beam.WORK = WORK = os.path.join(ROOT, 'overnight', 'work', 'E-261226-01')
GRACE = 600                          # seconds a last search may take longer
# faces, starting solids, units, seconds of a unit, first seed, types with a solid that a control needs
PHASES = {'control-10': (10, 'b8.txt', 8, 30, 3001, 20), 'target-13': (13, 'b11.txt', 24, 300, 4001, 0),
          'control-12': (12, 'b8.txt', 8, 60, 1001, 4), 'target-15': (15, 'b11.txt', 72, 300, 2001, 0)}
LINE = re.compile(r': (\d+) types, (\d+) with a solid \((\d+) solids\), .*? \| (.*)')


def binary(src, n, san=False):
    head = [os.path.join(os.path.dirname(CC), f) for f in ('grp.hpp', 'arr21.hpp')]
    name = '%s%d%s' % (os.path.basename(src)[:-4], n, '-san' if san else '')
    return beam.make(name, lambda t: subprocess.run(['bash', CC, t, src, str(n), *(['-DFREE'] if n in (10, 13) else [])], check=True, env={**os.environ, **({'SAN': '1'} if san else {})}), ''.join(map(beam.sha, [src, *head])))


def starts(name):
    """starting solids for grow.cpp, made by beam_frame.py from the 12 known types"""
    def command(tmp):
        d = tmp + '.d'
        os.makedirs(d)
        for n in (8, 11):
            os.symlink(binary(os.path.join(ROOT, 'reviews', '2026-12-25-blocks', 'solids.cpp'), n), os.path.join(d, 'solids%d' % n))
        subprocess.run([sys.executable, os.path.join(FITS, 'beam_frame.py'), 'bases', d, d], check=True)
        os.replace(os.path.join(d, name), tmp)
    return beam.make(name, command)


def grow(n, solids, seed, sec, raw, san=False):
    cmd = ['nice', '-n', '5', binary(os.path.join(FITS, 'grow.cpp'), n, san), solids, str(seed), str(sec), raw, '2', '6']
    return subprocess.run(cmd, capture_output=True, text=True, timeout=sec + GRACE)


def units():
    return [(phase, k) for phase in PHASES for k in range(PHASES[phase][2])]


def records():
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, 'results', '*', 'results.jsonl'))):
        for x in open(f):
            try:
                out.append(json.loads(x))
            except ValueError:       # a line cut by a kill: its unit runs again
                pass
    return out


def hit():
    return [r['unit'] for r in records() if r['phase'].startswith('target') and any(e['pass'] for e in r['exact'])]


def check(line, tag, keep):
    tmp = os.path.join(WORK, 'check-%s.json' % tag)
    try:
        e = beam.exact(line, tmp)
    except Exception as x:           # one odd line must not end the run; it stays in the raw file of the unit
        return {'pass': False, 'error': repr(x)[:200]}
    if e['pass'] and keep:
        os.makedirs(os.path.join(HERE, 'results', 'solids'), exist_ok=True)
        os.replace(tmp, os.path.join(HERE, 'results', 'solids', tag + '.json'))
    return e


def run_unit(phase, k, out):
    n, solids, _, sec, seed, _ = PHASES[phase]
    tag = '%s-%d' % (phase, k)
    raw = os.path.join(WORK, tag + '.txt')
    if os.path.exists(raw):          # an attempt that was killed
        os.replace(raw, '%s.%d' % (raw, time.time()))
    rec, t = {'unit': tag, 'phase': phase, 'seed': seed + k, 'lost': True}, time.monotonic()
    try:
        p = grow(n, starts(solids), seed + k, sec, raw)
        m = LINE.search(p.stdout)
        if p.returncode == 0 and m:
            rec.update(lost=False, types=int(m[1]), hits=int(m[2]), solids=int(m[3]), starts=m[4].split())      # starts: types with a solid / types, for every starting solid
        else:
            rec['error'] = (p.stderr + p.stdout)[-300:]
    except subprocess.TimeoutExpired:
        rec['error'] = 'no end %d s after its time' % GRACE
    rec['seconds'] = round(time.monotonic() - t)
    found = open(raw).read().splitlines() if os.path.exists(raw) else []
    rec['exact'] = [check(x, '%s-%d' % (tag, i), phase.startswith('target')) for i, x in enumerate(found)]
    with open(os.path.join(out, 'results.jsonl'), 'a') as f:
        f.write(json.dumps(rec) + '\n')
    print(time.strftime('%H:%M'), tag, rec.get('error') or '%d types, %d with a solid' % (rec['types'], rec['hits']), rec['exact'] or '', flush=True)


def run(shard, shards):
    done = {r['unit'] for r in records()}
    for phase, k in [u for u in units() if '%s-%d' % u not in done][shard::shards]:
        if hit() or os.path.exists(STOP):
            break
        run_unit(phase, k, os.path.join(HERE, 'results', str(shard)))


def status():
    R = records()
    for phase, (n, _, count, _, _, need) in PHASES.items():
        r = [x for x in R if x['phase'] == phase]
        ok = [x for x in r if not x['lost']]
        per = [sum(int(s.split('/')[1]) for s in c) for c in zip(*(x['starts'] for x in ok))]
        e = [y['pass'] for x in r for y in x['exact']]
        print('%-10s to %d faces: %d of %d units, %d lost, %d types of planes, %d with a solid; exact checks passed %d of %d; types per starting solid: least %d, mean %d'
              % (phase, n, len(r), count, len(r) - len(ok), sum(x['types'] for x in ok), sum(x['hits'] for x in ok), sum(e), len(e), min(per, default=0), sum(per) / max(len(per), 1)))
        if need and len(r) == count:
            print('          ', 'control PASSED' if sum(x['hits'] for x in ok) >= need and all(e) else 'control FAILED: the next line says nothing', '(needed %d, all exact)' % need)
    if hit():
        print('SOLID WITH 13 OR 15 FACES, both exact checks passed:', hit(), 'Next: candidate-check')


def sanitized(job):
    name, n, sec = job
    raw = os.path.join(WORK, 'test-%d.txt' % n)
    open(raw, 'w').close()
    p = grow(n, starts(name), 1, sec, raw, san=True)
    L = open(raw).read().splitlines()
    E = [(check(x, 'test-%d' % n, False)['pass'], beam.exact(x, os.path.join(WORK, 'test-%d-damaged.json' % n), drop=1)['pass']) for x in L]
    clean = p.returncode == 0 and bool(LINE.search(p.stdout))
    print('sanitized growth to %d faces: %s; %d solids, exact %s' % (n, 'clean' if clean else p.stderr[-600:], len(L), E), flush=True)
    return clean and all(a and not b for a, b in E) and (n > 12 or bool(L))


def test():
    """beam.test() covers all known solids, those with a small gap and damaged copies"""
    with ThreadPoolExecutor(4) as ex:
        return beam.test() and all(list(ex.map(sanitized, (('rule.txt', 10, 30), ('b11.txt', 13, 20), ('rule.txt', 12, 40), ('b11.txt', 15, 40)))))


if __name__ == '__main__':
    os.makedirs(WORK, exist_ok=True)
    if sys.argv[1] == 'run':
        run(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == 'test':
        sys.exit(not test())
    else:
        status()
