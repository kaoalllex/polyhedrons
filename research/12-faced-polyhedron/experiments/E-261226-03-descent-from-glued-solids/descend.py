"""E-261226-03 (PLAN.md): descents led by the number of missing pairs, from glued solids: 11 faces (control), then 15.
usage: descend.py run SHARD SHARDS | descend.py status | descend.py test
A unit is one process of descend.cpp on starts made for it by glue.cpp, and adds one record to results/<SHARD>/results.jsonl; units with a record never run again.
Binaries, patched copies of grp.hpp, blocks.hpp and glue.cpp, starts and raw hits stay in overnight/work/E-261226-03/, which is not in git."""
import collections
import glob
import json
import os
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
STOP = os.path.join(HERE, 'results', 'stop.requested')
sys.path.insert(0, os.path.join(ROOT, 'experiments', 'E-261225-01-beam-on-twelve-faces'))
import beam  # noqa: E402   make() and the exact checks
NIGHT = beam.WORK                    # lists of the nights: types with 12 faces, first places
beam.WORK = WORK = os.path.join(ROOT, 'overnight', 'work', 'E-261226-03')
BLOCKS, PLANES = beam.BLOCKS, os.path.join(beam.REV, '2026-12-24-balanced-planes')
# faces, units, seconds with the making of the starts, seconds for the starts, first seed, LIM, BMAX, T, IDLE, env
PHASES = {'control': (11, 6, 600, 45, 8001, 5000, 14, 0.25, 4000, {'LAM': '0.1'}),
          'target': (15, 12, 1200, 30, 8101, 300, 40, 0.3, 20000, {'LAM': '0.1', 'HOT': '2'})}
GATE = 10                            # solids with 11 faces in the 60 core-minutes of the control
LINE = re.compile(r': (\d+) s, (\d+) walks .*?, (\d+) scores, .*?, (\d+) undecided; walks with a solid (\d+), .*?best score of the walks:(.*?); at the start:(.*)')


def patched(name, src, *changes):
    s = open(src).read()
    for a, b in changes:
        assert s.count(a) == 1, (name, a)
        s = s.replace(a, b)
    path = os.path.join(WORK, name)
    if not os.path.exists(path) or open(path).read() != s:
        tmp = '%s.%d.%d' % (path, os.getpid(), threading.get_ident())
        open(tmp, 'w').write(s)
        os.replace(tmp, path)
    return path


def binaries(n, san=False):
    """the descent and the maker of starts"""
    g = patched('grp_hint.hpp', os.path.join(PLANES, 'grp.hpp'), ('go(s, m, first, found); go(s, m, !first, found);', 'if (!hint.empty() && hint[mask[m]]) first = hint[mask[m]] == 2; go(s, m, first, found); go(s, m, !first, found);'),
                ('int16_t upper[N][NR];', 'int16_t upper[N][NR]; vector<char> hint;'))
    b = patched('blocks_hint.hpp', os.path.join(BLOCKS, 'blocks.hpp'), ('#include "../2026-12-24-balanced-planes/grp.hpp"', '#include "grp_hint.hpp"'))
    d = patched('gluedump.cpp', os.path.join(BLOCKS, 'glue.cpp'), ('if (NOS || b.open > OPENMAX || b.last < XBLOCKS) continue; done++;', 'if (b.last < XBLOCKS) continue; fprintf(out, "%s\\n", text(P).c_str()); fflush(out); continue;'))
    cc, inc = ['bash', os.path.join(PLANES, 'cc.sh')], ['-I', WORK, '-I', PLANES, '-I', BLOCKS]
    src = os.path.join(HERE, 'descend.cpp')
    env = {**os.environ, **({'SAN': '1'} if san else {})}
    key = ''.join(map(beam.sha, (src, g, b, os.path.join(PLANES, 'arr21.hpp'))))
    exe = beam.make('descend%d%s' % (n, '-san' if san else ''), lambda t: subprocess.run([*cc, t, src, str(n), *inc], check=True, env=env), key)
    return exe, beam.make('starts%d' % n, lambda t: subprocess.run([*cc, t, d, str(n), '-DNA=%d' % (n - 3), '-DNB=7', *inc], check=True), beam.sha(d) + beam.sha(os.path.join(BLOCKS, 'blocks.hpp')))


def starts(n, exe, seed, sec, path):
    solids = os.path.join(BLOCKS, 'solids-8.txt') if n == 11 else os.path.join(NIGHT, 'types-k12.txt')
    seven = beam.write('s7.txt', open(os.path.join(BLOCKS, 'solids-7.txt')).readline())
    env = {**os.environ, **beam.ENV, 'PERWALK': '1', 'ROUND': '1', **({'ONLY': os.path.join(NIGHT, 'first.txt')} if n == 15 else {})}
    subprocess.run([exe, solids, seven, str(seed), str(sec), path], env=env, check=True, stdout=subprocess.DEVNULL, timeout=sec + 300)


def unit(phase, k, san=False, sec=None):
    n, _, total, made, seed, lim, bmax, T, idle, env = PHASES[phase]
    t = time.monotonic()
    tag = ('test-' if san else '') + '%s-%d' % (phase, k)
    raw, st = os.path.join(WORK, tag + '.txt'), os.path.join(WORK, tag + '.starts')
    for f in (raw, st):              # an attempt that was killed
        if os.path.exists(f):
            os.replace(f, '%s.%d' % (f, time.time()))
    exe, dump = binaries(n, san)
    starts(n, dump, seed + k, made if not san else 15, st)
    left = sec or int(total - (time.monotonic() - t))
    p = subprocess.run(['nice', '-n', '5', exe, str(seed + k), str(left), str(lim), str(bmax), str(T), str(idle), raw], env={**os.environ, 'PLANES': st, **env}, capture_output=True, text=True, timeout=left + 600)
    m = LINE.search(p.stdout)
    e = []
    for i, x in enumerate(open(raw).read().splitlines() if os.path.exists(raw) else []):
        try:
            e.append(beam.exact(x, os.path.join(WORK, 'check-%s-%d.json' % (tag, i))))
        except Exception as err:     # one odd line must not end the run; it stays in the raw file
            e.append({'pass': False, 'error': repr(err)[:200]})
    rec = {'unit': '%s-%d' % (phase, k), 'phase': phase, 'seed': seed + k, 'lost': not m, 'seconds': round(time.monotonic() - t), 'starts': len(open(st).readlines()), 'exact': e}
    rec.update(dict(walks=int(m[2]), scores=int(m[3]), undecided=int(m[4]), hits=int(m[5]), best=dict(x.split(':') for x in m[6].split()), begin=dict(x.split(':') for x in m[7].split())) if m else {'error': (p.stderr + p.stdout)[-300:]})
    return rec, p, raw


def records():
    return [json.loads(x) for f in sorted(glob.glob(os.path.join(HERE, 'results', '*', 'results.jsonl'))) for x in open(f) if x.endswith('}\n')]


def control():
    """None while units of the control are missing, else whether it passed"""
    r = [x for x in records() if x['phase'] == 'control']
    return None if len(r) < PHASES['control'][1] else sum(e['pass'] for x in r for e in x['exact']) >= GATE and all(e['pass'] for x in r for e in x['exact'])


def hit():
    return [r['unit'] for r in records() if r['phase'] == 'target' and any(e['pass'] for e in r['exact'])]


def run(shard, shards):
    for phase in PHASES:
        done = {r['unit'] for r in records()}
        for k in [k for k in range(PHASES[phase][1]) if '%s-%d' % (phase, k) not in done][shard::shards]:
            while phase == 'target' and control() is None and not os.path.exists(STOP):
                time.sleep(5)
            if os.path.exists(STOP) or hit() or (phase == 'target' and not control()):
                return
            rec, p, _ = unit(phase, k)
            with open(os.path.join(HERE, 'results', str(shard), 'results.jsonl'), 'a') as f:
                f.write(json.dumps(rec) + '\n')
            print(time.strftime('%H:%M'), rec['unit'], p.stdout.strip() or rec.get('error'), flush=True)


def status():
    for phase in PHASES:
        r, best, begin = [x for x in records() if x['phase'] == phase and not x['lost']], collections.Counter(), collections.Counter()
        for x in r:
            best.update({int(k): int(v) for k, v in x['best'].items()})
            begin.update({int(k): int(v) for k, v in x['begin'].items()})
        e = [y['pass'] for x in r for y in x['exact']]
        print('%s, %d faces: %d of %d units, %.0f core-minutes, %d walks, %d of %d solids exact; missing pair orbits at the start %s, at the best %s' % (
            phase, PHASES[phase][0], len(r), PHASES[phase][1], sum(x['seconds'] for x in r) / 60, sum(x['walks'] for x in r), sum(e), len(e), dict(sorted(begin.items())), dict(sorted(best.items()))))
    print('control:', {None: 'not finished', True: 'PASSED', False: 'FAILED, nothing is searched for 15'}[control()], '(needed %d)' % GATE)
    if hit():
        print('SOLID WITH 15 FACES, both exact checks passed:', hit(), 'Next: candidate-check')


def test():
    """beam.test() covers the exact checks; here short sanitized units of both phases"""
    with ThreadPoolExecutor(3) as ex:
        a, b, c = ex.submit(beam.test), ex.submit(unit, 'control', 99, True, 40), ex.submit(unit, 'target', 99, True, 30)
        ok = a.result()
        for x in (b, c):
            rec, p, _ = x.result()
            print('sanitized:', 'clean' if p.returncode == 0 else p.stderr[-600:], {k: v for k, v in rec.items() if k != 'exact'}, 'exact', [e['pass'] for e in rec['exact']], flush=True)
            ok = ok and p.returncode == 0 and not rec['lost'] and all(e['pass'] for e in rec['exact'])
    return ok


if __name__ == '__main__':
    os.makedirs(WORK, exist_ok=True)
    if sys.argv[1] == 'run':
        run(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == 'test':
        sys.exit(not test())
    else:
        status()
