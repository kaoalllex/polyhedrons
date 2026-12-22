"""A night of joint annealing (PLAN.md, stage 2): one shard of it, the progress table, or the list of known face maps.
usage: night.py EXPERIMENT_DIR SHARD SHARDS | night.py EXPERIMENT_DIR status | night.py EXPERIMENT_DIR known
The units come from night<k>.json in EXPERIMENT_DIR. A unit is one engine process for a fixed time. Every slice of it adds a record to
results/SHARD/results.jsonl, and only time that no shard has recorded is run again. `launch.sh stop` ends the engine within seconds: the slice
is recorded, the rest of the unit runs after the next start. Raw states stay in overnight/work/<experiment>/, which is not in git."""
import collections
import glob
import hashlib
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
KNOWN = os.path.join(HERE, 'known_maps.json')
NEAR = 1.65        # a run whose best energy is at most this is a near-miss (PLAN.md)
CAP = 40           # exact checks per slice; the rest is counted as unchecked


def units(exp):
    out = []
    for f in sorted(glob.glob(os.path.join(exp, 'night*.json'))):
        c = json.load(open(f))
        k = int(os.path.basename(f)[5:-5])
        for b in range(c['blocks']):
            p = 0
            for lane in c['lanes']:
                for j in range(lane['share']):
                    v = lane['variants'][(b * lane['share'] + j) % len(lane['variants'])]
                    out.append({**lane, **v, 'unit': '%d-%02d-%d' % (k, b, p), 'seconds': c['unit_seconds'], 'seed': k * 100000 + 10 * b + p})
                    p += 1
    return out


def records(exp):
    out = []
    for f in sorted(glob.glob(os.path.join(exp, 'results', '[0-9]*', 'results.jsonl'))):
        for x in open(f):
            try:
                out.append(json.loads(x))
            except ValueError:      # a line cut by a kill: its slice runs again
                pass
    return out


def todo(exp):
    """(unit, seconds left, slices recorded) for every unit with more than a minute left."""
    done, tries = collections.Counter(), collections.Counter()
    for r in records(exp):
        done[r['unit']] += r['seconds']
        tries[r['unit']] += r['slices']
    return [(u, u['seconds'] - done[u['unit']], tries[u['unit']]) for u in units(exp) if u['seconds'] - done[u['unit']] > 60]


def map_code(links):
    from classify import canon
    return hashlib.sha256(repr(canon([links[str(i)] for i in range(len(links))])).encode()).hexdigest()[:12]


class Shard:
    def __init__(self, exp, shard, shards):
        import pilot                       # exact checks and engine constants, the code path of the pilot
        self.pilot, self.exp, self.shard, self.shards = pilot, exp, shard, shards
        self.work = os.path.join(ROOT, 'overnight', 'work', '-'.join(os.path.basename(exp).split('-')[:3]))
        self.stop = os.path.join(exp, 'results', 'stop.requested')
        self.known = json.load(open(KNOWN))
        os.makedirs(self.work, exist_ok=True)
        src = [os.path.join(pilot.SRC, f) for f in ('an19.cpp', 'eng4.hpp', 'grp.hpp')]
        self.binary = self.build('an19', ''.join(pilot.sha(f) for f in src), lambda tmp: ['clang++', *pilot.FLAGS, '-o', tmp, src[0]])

    def build(self, name, key, command):
        """Make a derived file once; shards that start together each write their own copy and the last rename wins."""
        path = os.path.join(self.work, '%s-%s' % (name, hashlib.sha256(key.encode()).hexdigest()[:8]))
        if not os.path.exists(path):
            tmp = '%s.%d' % (path, os.getpid())
            subprocess.run(command(tmp), check=True, capture_output=True)
            os.replace(tmp, path)
        return path

    def starts(self, solids):
        src = os.path.join(ROOT, solids)
        return self.build('starts', self.pilot.sha(src), lambda tmp: [sys.executable, os.path.join(self.pilot.SRC, 'merge_seeds.py'), src, tmp])

    def engine(self, u, cwd, sec, seed):
        env = {**os.environ, **self.pilot.BASE, **u['env']}
        if 'starts' in u:
            env['MERGE'] = self.starts(u['starts'])
        cmd = ['nice', '-n', '5', self.binary, u['group'], u['orbits'], str(sec), str(seed), *u['sched'], '.93', '1', '1.6', '1.6', '1']
        t = time.monotonic()
        p = subprocess.Popen(cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        asked = False
        while True:
            try:
                out = p.communicate(timeout=2)[0]
                break
            except subprocess.TimeoutExpired:
                if not asked and os.path.exists(self.stop):
                    p.terminate()          # the engine ends its step and prints its summary
                    asked = True
                if time.monotonic() - t > sec + 120:
                    p.kill()
        r = {'seconds': round(time.monotonic() - t), 'log': out.strip()}
        m = self.pilot.LINE.search(out)
        if p.returncode or not m:
            return dict(r, lost=r['seconds'], runs=0, steps=0, hits=0, best={})
        _, runs, steps, hits, best = m.groups()
        return dict(r, lost=0, runs=int(runs), steps=float(steps) * 1e6, hits=int(hits), best=dict(x.split(':') for x in best.split()))

    def check(self, line, cwd):
        """Two exact checks that share no code, then the face map; a solid with a new map is saved in results/solids/."""
        tmp = os.path.join(cwd, 'check.json')
        try:
            e = self.pilot.exact(line, tmp)
            if e['valid']:
                e['map'] = map_code(json.load(open(tmp))['links'])
        except Exception as x:             # one odd state must not end the night; its raw line stays in checked_*.txt
            return {'pass': False, 'error': repr(x)[:200]}
        if e['valid']:
            e['known'] = e['map'] in self.known.get(str(e['faces']), {})
            if e['pass'] and not e['known']:
                os.makedirs(os.path.join(self.exp, 'results', 'solids'), exist_ok=True)
                os.replace(tmp, os.path.join(self.exp, 'results', 'solids', '%d_%s.json' % (e['faces'], e['map'])))
        return e

    def slice(self, u, left, k):
        cwd = os.path.join(self.work, u['unit'])
        os.makedirs(cwd, exist_ok=True)
        rec = {'unit': u['unit'], 'faces': u['faces'], 'setting': u['name'], 'seed': u['seed'] + 1000 * k, 'slices': 0, 'seconds': 0, 'lost': 0,
               'runs': 0, 'steps': 0, 'hits': 0, 'near': 0, 'best': {}}
        best, quick, end = collections.Counter(), 0, time.monotonic() + left
        while end - time.monotonic() > 20 and not os.path.exists(self.stop):       # after an engine stop go on with the next seed
            r = self.engine(u, cwd, int(end - time.monotonic()), u['seed'] + 1000 * (k + rec['slices']))
            open(os.path.join(cwd, 'log.txt'), 'a').write(r['log'] + '\n')
            rec['slices'] += 1
            for x in ('seconds', 'lost', 'runs', 'steps', 'hits'):
                rec[x] += r[x]
            best.update({e: int(c) for e, c in r['best'].items()})
            quick = quick + 1 if r['lost'] and r['seconds'] < 5 else 0
            if quick == 5:
                sys.exit('the engine fails at once: %s' % r['log'][-200:])
        rec['best'] = {e: best[e] for e in sorted(best, key=float)}
        rec['near'] = sum(c for e, c in best.items() if float(e) <= NEAR)
        raw = glob.glob(os.path.join(cwd, 'a9_*.txt'))
        lines = list(dict.fromkeys(x for f in raw for x in open(f) if x.endswith('\n')))
        rec['solids'] = [self.check(x, cwd) for x in lines[:CAP]]
        rec['unchecked'] = max(0, len(lines) - CAP)
        with open(os.path.join(self.exp, 'results', str(self.shard), 'results.jsonl'), 'a') as f:
            f.write(json.dumps(rec) + '\n')
        for f in raw:                      # only now: a kill before this line repeats the checks, it never loses a solid
            os.replace(f, os.path.join(cwd, 'checked_' + os.path.basename(f)))
        return rec

    def run(self):
        mine = todo(self.exp)[self.shard::self.shards]
        print('%d units, %.1f h' % (len(mine), sum(x[1] for x in mine) / 3600), flush=True)
        for u, left, k in mine:
            if os.path.exists(self.stop):
                break
            print('%s unit %s: %d faces, %s, %d s' % (time.strftime('%H:%M'), u['unit'], u['faces'], u['name'], left), flush=True)
            r = self.slice(u, left, k)
            print('%s unit %s: %d s, %.0fM steps, %d near-misses, %d solids%s' % (time.strftime('%H:%M'), u['unit'], r['seconds'], r['steps'] / 1e6, r['near'],
                  r['hits'], ', NEW FACE MAP' if any(s['pass'] and not s['known'] for s in r['solids']) else ''), flush=True)


def status(exp):
    U, R = units(exp), records(exp)
    left = sum(x[1] for x in todo(exp)) / 3600
    print('%.1f of %.1f core-hours done, %.1f h left with 10 processes' % (sum(r['seconds'] for r in R) / 3600, sum(u['seconds'] for u in U) / 3600, left / 10))
    print('%5s %-12s %6s %8s %8s %11s %7s %6s %9s %6s' % ('faces', 'setting', 'core-h', 'runs', 'steps', 'near/core-h', 'solids', 'maps', 'new maps', 'lost %'))
    for f, s in sorted({(u['faces'], u['name']) for u in U}, reverse=True):
        r = [x for x in R if (x['faces'], x['setting']) == (f, s)]
        h = sum(x['seconds'] for x in r) / 3600
        ok = [x for y in r for x in y['solids'] if x['pass']]
        print('%5d %-12s %6.1f %8d %8.1e %11s %7d %6d %9d %6s' % (f, s, h, sum(x['runs'] for x in r), sum(x['steps'] for x in r), '%.0f' % (sum(x['near'] for x in r) / h) if h else '-',
              sum(x['hits'] for x in r), len({x['map'] for x in ok}), len({x['map'] for x in ok if not x['known']}), '%.0f' % (sum(x['lost'] for x in r) / h / 36) if h else '-'))
    work = os.path.join(ROOT, 'overnight', 'work', '-'.join(os.path.basename(exp).split('-')[:3]))
    wait = collections.Counter(x.split()[0] for f in glob.glob(os.path.join(work, '[0-9]-[0-9][0-9]-[0-9]', 'a9_*.txt')) for x in open(f))
    if wait:
        print('not checked yet (units still running):', ', '.join('%d with %s faces' % (c, n) for n, c in sorted(wait.items())))
    odd = sum(not x['pass'] for r in R for x in r['solids']), sum(r['unchecked'] for r in R)
    if any(odd):
        print('look at these in the morning: %d states failed the exact checks, %d were not checked' % odd)
    for f in sorted(glob.glob(os.path.join(exp, 'results', 'solids', '*.json'))):
        print('NEW FACE MAP, both exact checks passed:', os.path.relpath(f, exp))


def one_known(line):
    import pilot
    w = line.split()
    n = int(w[0])
    r = pilot.solve([tuple(round(float(x) * 10**12) for x in p.split(',')) for p in w[1:n + 1]], set(map(int, w[n + 2:])))
    return map_code({str(k): list(v) for k, v in r[0].items()})


def write_known():
    import pilot
    from concurrent.futures import ProcessPoolExecutor
    out = {}
    for n, f in (('11', '11-faces-16-solids.txt'), ('16', '16-faces-112-solids.txt')):
        lines = [x for x in open(os.path.join(pilot.SRC, 'families', f)) if not x.startswith('#')]
        out[n] = {}
        with ProcessPoolExecutor(8) as ex:
            for i, m in enumerate(ex.map(one_known, lines)):
                out[n].setdefault(m, '%s line %d' % (f, i + 1))
    json.dump(out, open(KNOWN, 'w'), indent=0)
    print({n: len(v) for n, v in out.items()})


if __name__ == '__main__':
    E = os.path.abspath(sys.argv[1])
    sys.path.insert(0, HERE)
    if sys.argv[2] == 'status':
        status(E)
    elif sys.argv[2] == 'known':
        write_known()
    else:
        Shard(E, int(sys.argv[2]), int(sys.argv[3])).run()
