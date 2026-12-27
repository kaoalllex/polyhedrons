"""E-261226-05 (PLAN.md): descents led by the number of missing pairs in the exact limits at a hub: 12 faces with at most 7 holes, and 13 faces.
usage: walks.py run SHARD SHARDS | walks.py status | walks.py test
A unit is one process of walk.cpp with its own seed and adds one record to results/<SHARD>/results.jsonl; units with a record never run again. Binaries, raw hits and solids stay in overnight/work/E-261226-05."""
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

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
PLANES = os.path.join(ROOT, 'reviews', '2026-12-24-balanced-planes')
WORK = os.path.join(ROOT, 'overnight', 'work', 'E-261226-05')
STOP = os.path.join(HERE, 'results', 'stop.requested')
UNIT = 600                                    # seconds
# nodes of a search, nodes of a deep search, deep searches from so many missing orbits on, their share
DEPTH = {'fast': (300, 80000, 3, .2), 'slow': (1000, 80000, 3, .2), 'eleven': (1000, 20000, 2, .3)}
FORMS = {12: ['', '0', '0 1', '0 0'], 13: ['', '0', '0 1', '0 0', '0 1 2', '0 0 1']}      # which points have a copy; the other planes are free points
# phase: faces, forms, depths, most holes (0: no limit), units, first seed; the first four as far as they had come before amendment 2
PHASES = {'control-11': (11, ['0'], ['eleven'], 0, 1, 1001), 'holes-8': (12, FORMS[12], ['fast', 'slow'], 8, 1, 2001),
          'holes-7': (12, FORMS[12], ['fast', 'slow'], 7, 6, 3001), 'thirteen': (13, FORMS[13], ['fast', 'slow'], 0, 13, 4001),
          'control-12': (12, ['0 1 2'], ['fast'], 0, 8, 5001), 'thirteen-b': (13, ['0 1 2', '0 0 1', '0 1 2', '0 0 1 1'], ['fast', 'slow'], 0, 160, 7001)}
LINE = re.compile(r': (\d+) s, (\d+) walks, (\d+) scores, (\d+) undecided, (\d+) deep, \d+ better solids on the same planes; (\d+) solids, .*?lowest:(.*?); start:(.*)')


def binary(name, n, san=False):
    src = [os.path.join(HERE, name + '.cpp'), os.path.join(HERE, 'search.hpp'), os.path.join(PLANES, 'arr21.hpp')]
    exe = os.path.join(WORK, '%s%d%s-%s' % (name, n, '-san' if san else '', hashlib.sha256(b''.join(open(f, 'rb').read() for f in src)).hexdigest()[:8]))
    if not os.path.exists(exe):
        tmp = '%s.%d' % (exe, os.getpid())
        subprocess.run(['bash', os.path.join(PLANES, 'cc.sh'), tmp, src[0], str(n), '-I', PLANES], check=True, env={**os.environ, 'SAN': '1' if san else ''})
        os.replace(tmp, exe)
    return exe


def walk(exe, n, form, depth, holes, seed, sec, out):
    lim, lim2, deep, share = DEPTH[depth]
    env = {**os.environ, 'GMAX': str(holes), 'LIM2': str(lim2), 'DEEPV': str(deep), 'Q': str(share), 'SAVE': '2' if n == 13 else '0'}
    return subprocess.run(['nice', '-n', '5', exe, str(seed), str(sec), str(lim), '16' if n == 13 else '14', '0.25', '3000', out, form], env=env, capture_output=True, text=True, timeout=sec + 300)


def records():
    return [json.loads(x) for f in sorted(glob.glob(os.path.join(HERE, 'results', '*', 'results.jsonl'))) for x in open(f) if x.endswith('}\n')]


def units():
    """the phases mixed evenly, so that a run that ends early has seen a part of each"""
    out = []
    for name, (n, forms, depths, holes, many, seed) in PHASES.items():
        out += [((k + .5) / many, seed + k, name, n, forms[k % len(forms)], depths[k // len(forms) % len(depths)], holes) for k in range(many)]
    return [('%s-%d' % (u[2], u[1]), *u[1:]) for u in sorted(out)]


def wanted(n, c):
    return c['pass'] and (n == 13 or (n == 12 and c['genus'] <= 7))


def run(shard, shards):
    import exact
    done = {r['unit'] for r in records()}
    for unit, seed, name, n, form, depth, holes in [u for u in units() if u[0] not in done][shard::shards]:
        if os.path.exists(STOP):
            break
        raw = os.path.join(WORK, unit + '.txt')
        for f in (raw, raw + '.near'):
            if os.path.exists(f):             # an attempt that was killed
                os.replace(f, '%s.%d' % (f, time.time()))
        t = time.time()
        p = walk(binary('walk', n), n, form, depth, holes, seed, UNIT, raw)
        m, checks = LINE.search(p.stdout), []
        for i, x in enumerate(open(raw).read().splitlines() if os.path.exists(raw) else []):
            try:
                checks.append(exact.checks(x, n, [int(b) for b in form.split()], os.path.join(WORK, '%s-%d.json' % (unit, i))))
            except Exception as err:          # one odd line must not end the run; it stays in the raw file
                checks.append({'pass': False, 'error': repr(err)[:200]})
        rec = {'unit': unit, 'phase': name, 'faces': n, 'form': form, 'depth': depth, 'holes': holes, 'seed': seed, 'lost': not m, 'seconds': round(time.time() - t), 'exact': checks}
        rec.update({'walks': int(m[2]), 'scores': int(m[3]), 'undecided': int(m[4]), 'deep': int(m[5]), 'hits': int(m[6]), 'lowest': dict(x.split(':') for x in m[7].split()), 'start': dict(x.split(':') for x in m[8].split())} if m else {'error': (p.stderr + p.stdout)[-300:]})
        with open(os.path.join(HERE, 'results', str(shard), 'results.jsonl'), 'a') as f:
            f.write(json.dumps(rec) + '\n')
        print(time.strftime('%H:%M'), unit, repr(form), depth, 'solids', rec.get('hits'), 'lowest', rec.get('lowest'), rec.get('error', ''), flush=True)
        if any(wanted(n, c) for c in checks) or (n == 13 and checks):
            print('*** %s: %s   stop and use the skill candidate-check' % ('FOUND' if any(wanted(n, c) for c in checks) else 'RAW HIT WITH 13 FACES, exact checks not passed', checks), flush=True)
            open(STOP, 'w').close()


def status():
    R = [r for r in records() if not r['lost']]
    print('%-10s %-7s %-6s %5s %7s %9s  %s' % ('phase', 'copies', 'depth', 'units', 'walks', 'solids', 'V/genus of the solids; fewest missing pair orbits of the walks'))
    for name, (n, forms, depths, holes, many, _) in PHASES.items():
        for d in depths:
            for f in dict.fromkeys(forms):
                r = [x for x in R if (x['phase'], x['form'], x['depth']) == (name, f, d)]
                good = collections.Counter('%d/%d' % (c['V'], c['genus']) for x in r for c in x['exact'] if c['pass'])
                low = collections.Counter()
                for x in r:
                    low.update({int(k): int(v) for k, v in x['lowest'].items()})
                print('%-10s %-7s %-6s %5d %7d %9d  %s; %s' % (name, f or 'none', d, len(r), sum(x['walks'] for x in r), sum(good.values()), dict(good), ' '.join('%d:%d' % t for t in sorted(low.items())[:7])))
    bad = [(x['unit'], c) for x in R for c in x['exact'] if not c['pass']]
    print('%d of %d units, lost %d; raw hits that fail an exact check %d %s' % (len(records()), len(units()), len(records()) - len(R), len(bad), bad[:3]))
    for r in R:
        if any(wanted(r['faces'], c) for c in r['exact']):
            print('*** FOUND in', r['unit'], r['exact'])


def test():
    """the fast tables equal the old ones; the limit for the holes on planes of known solids; the exact chain on two stored hits and on damaged copies; short sanitized walks"""
    import exact
    ok = True

    def say(what, good, more=''):
        nonlocal ok
        ok &= bool(good)
        print(what + ':', 'ok' if good else 'FAILED', more, flush=True)
    with tempfile.TemporaryDirectory(dir=WORK) as t:
        for n in (11, 12, 13):
            p = subprocess.run([binary('tables', n), '1'], capture_output=True, text=True)
            say('tables, %d planes' % n, 'all tables equal' in p.stdout)
        for n, want in ((11, ['8']), (12, ['8', '11', '11'])):
            f = os.path.join(t, 'known.txt')
            with open(f, 'w') as g:
                g.writelines(x for x in open(os.path.join(HERE, 'known.txt')) if x.split()[0] == str(n))
            p = subprocess.run([binary('least', n), f, '5', '12'], capture_output=True, text=True)
            got = re.findall(r'^\d+: (\S+)', p.stdout, re.M)
            say('least number of holes on known planes, %d faces' % n, got == want, got)
        for i, x in enumerate(open(os.path.join(HERE, 'solid-11.txt'))):
            a, b = (exact.checks(x, 11, [0], os.path.join(t, 'x.json'), drop) for drop in (0, 1))
            say('exact chain, stored hit %d and its damaged copy' % i, a['pass'] and a['genus'] == 8 and not b['pass'])
        for n, form in ((11, '0'), (12, '0 0'), (13, '0 1')):
            p = walk(binary('walk', n, san=True), n, form, 'slow', 7 if n == 12 else 0, 1, 8, os.path.join(t, 'raw.txt'))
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
