"""Annealing and formulas in turn (PLAN.md, stage 3): one shard, or the progress table.
usage: alternate.py SHARD SHARDS | alternate.py status
Units, records, start and stop as in night.py of E-261222-02; only units with "K" in night*.json belong to this program. One turn: the engine runs for "turn" seconds and saves the best state
of every run that comes down to energy 1.6 (EVERY=1), then every such state gets one formula: the signs of all determinants of four planes are kept except the K orbits closest to zero, all cells are free.
Solutions become planes (real_sym.py) and pass both exact checks of night.py. Independent unit for the statistics: a turn, since every turn starts from new random planes."""
import collections
import glob
import itertools
import json
import math
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'E-261222-02-fifteen-faces-by-merging'))
import night  # noqa: E402

FORMULA = os.path.join(HERE, '..', 'E-261223-01-nine-faces-one-formula', 'explore', 'anygroup.cpp')
CADICAL = os.path.expanduser('~/.cache/sat-build/cadical')
COUNTS = ('turns', 'anneal_s', 'formula_s', 'states', 'none', 'open', 'solved', 'solid_states', 'turns_annealing', 'turns_formula')


def units(exp):
    return [u for u in ALL(exp) if 'K' in u]


ALL, night.units = night.units, units          # night.todo sees only the units of this program


def unsolved(n):
    return n % 2 == 1 and n not in (7, 11)


def rotations(F):
    """The rotations about the z axis (by 120 or 180 degrees, or none) that permute the planes F, as permutations of 0..n; n is the plane at infinity."""
    n = len(F)
    for m in (3, 2, 1):
        c, s = math.cos(2 * math.pi / m), math.sin(2 * math.pi / m)
        D = np.abs((F @ np.array([[c, s, 0, 0], [-s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]))[:, None] - F[None]).max(axis=2)
        turn = [int(x) for x in D.argmin(axis=1)] + [n]
        if D.min(axis=1).max() < 1e-9 and len(set(turn)) == n + 1:
            break
    group = [list(range(n + 1))]
    while (g := [turn[i] for i in group[-1]]) != group[0]:
        group.append(g)
    return group


def closest(F, group, K):
    """All sets of four planes with the signs of their determinants, and the K orbits whose normalized determinant is closest to zero."""
    n = len(F)
    T = np.array(list(itertools.combinations(range(n + 1), 4)))
    orbits = {}
    orbit = np.array([orbits.setdefault(min(tuple(sorted(g[i] for i in t)) for g in group), len(orbits)) for t in T.tolist()])
    three = np.array(list(itertools.combinations(range(n), 3)))
    three = three[np.abs(np.linalg.det(F[three][:, :, :3])) > 1e-6]
    size = np.median(np.linalg.norm(np.linalg.solve(F[three][:, :, :3], -F[three][:, :, 3:])[:, :, 0], axis=1))
    U = np.vstack([F * [1, 1, 1, 1 / size], [0, 0, 0, 1]])
    U /= np.linalg.norm(U, axis=1)[:, None]
    det = np.linalg.det(np.vstack([F, [0, 0, 0, 1]])[T])
    gram = U[T] @ U[T].transpose(0, 2, 1)
    base = np.max([np.sqrt(np.maximum(np.linalg.det(gram[:, s][:, :, s]), 0)) for s in map(list, itertools.combinations(range(4), 3))], axis=0)
    near = np.full(len(orbits), np.inf)
    live = np.abs(det) > 1e-9                  # the others vanish because of the rotation, or their sign is not safe here: they are never fixed
    np.minimum.at(near, orbit[live], (np.abs(np.linalg.det(U[T])) / base)[live])
    free = set(np.argsort(near)[:min(K, int(np.isfinite(near).sum()))].tolist())
    return [(t, 1 if d > 0 else -1) for t, d, o, ok in zip(T.tolist(), det, orbit.tolist(), live) if ok and o not in free]


class Turns(night.Shard):
    def __init__(self, shard, shards):
        super().__init__(HERE, shard, shards)
        flags = ['-O3', '-march=native', '-std=c++17', '-I' + CADICAL + '/src']
        self.solver = self.build('anygroup', self.pilot.sha(FORMULA), lambda tmp: ['clang++', *flags, '-o', tmp, FORMULA, CADICAL + '/build/libcadical.a'])

    def formula(self, line, u, tmp):
        """'none', 'open' or the solids found: states of night.check that pass both exact checks."""
        w = line.split()
        n = int(w[0])
        F = np.array([[float(x) for x in p.split(',')] for p in w[1:n + 1]])
        group = rotations(F)
        open(tmp + '.grp', 'w').writelines(' '.join(map(str, g[:n])) + '\n' for g in group)
        open(tmp + '.fix', 'w').writelines('%d %d %d %d %d\n' % (*t, s) for t, s in closest(F, group, u['K']))
        env = dict(os.environ, NOGAUGE='1', MAX=str(u.get('solutions', 6)), GROUP=tmp + '.grp', FIX=tmp + '.fix')
        r = subprocess.run(['nice', '-n', '5', self.solver, 'G', str(n), str(u['cap'])], env=env, capture_output=True, text=True)
        if '\nsolution' not in r.stdout:
            return 'none' if ' complete, 0 solutions' in r.stderr else 'open'
        open(tmp + '.sol', 'w').write(r.stdout)
        open(tmp + '.txt', 'w').write(line + '\n')
        for f in glob.glob(tmp + '_*.json'):
            os.remove(f)
        subprocess.run([sys.executable, os.path.join(HERE, 'real_sym.py'), tmp + '.txt', '0', tmp, tmp + '.sol', tmp + '_'], check=True, capture_output=True)
        out = []
        for f in sorted(glob.glob(tmp + '_*.json')):
            s = json.load(open(f))
            out.append(self.check('%d %s cells %s' % (n, ' '.join(','.join(repr(x / 10**12) for x in h) for h in s['planes']), ' '.join(map(str, s['cells']))), os.path.dirname(tmp)))
        return out

    def slice(self, u, left, k):
        cwd = os.path.join(self.work, u['unit'])
        os.makedirs(cwd, exist_ok=True)
        rec = {'unit': u['unit'], 'faces': u['faces'], 'setting': u['name'], 'seed': u['seed'] + 1000 * k, 'slices': 0, 'seconds': 0, 'lost': 0, 'runs': 0, 'steps': 0, 'hits': 0, 'near': 0,
               **dict.fromkeys(COUNTS, 0), 'solids': [], 'unchecked': 0, 'formula_solids': []}
        best, begin = collections.Counter(), time.monotonic()
        end = begin + left
        going = lambda: end - time.monotonic() > 20 and not os.path.exists(self.stop)
        while going():
            r = self.engine({**u, 'env': {**u['env'], 'EVERY': '1'}}, cwd, int(min(u['turn'], end - time.monotonic())), u['seed'] + 1000 * (k + rec['slices']))
            rec['slices'] += 1
            for x in ('lost', 'runs', 'steps', 'hits'):
                rec[x] += r[x]
            best.update({e: int(c) for e, c in r['best'].items()})
            if r['lost'] and r['seconds'] < 5:
                sys.exit('the engine fails at once: %s' % r['log'][-200:])
            rec['turns'] += 1
            rec['anneal_s'] += r['seconds']
            hits = [self.check(x, cwd) for f in glob.glob(cwd + '/a9_*') for x in open(f) if x.endswith('\n')]
            rec['solids'] += hits
            rec['turns_annealing'] += any(s['pass'] for s in hits)
            states = [x.split() for f in glob.glob(cwd + '/ev_*') for x in open(f) if x.endswith('\n')]      # the last word is the energy
            for f in glob.glob(cwd + '/*a9_*'):
                os.remove(f)                   # solids are recorded, and every state is made again by the seed
            t, found = time.monotonic(), False
            for w in sorted(states, key=lambda w: float(w[-1])):
                if not going():
                    break
                x = self.formula(' '.join(w[:-1]), u, os.path.join(cwd, 'near'))
                rec['states'] += 1
                if isinstance(x, str):
                    rec[x] += 1
                    continue
                good = [s for s in x if s['pass']]
                rec['solved'] += 1
                rec['solid_states'] += bool(good)
                found |= bool(good)
                rec['formula_solids'].append({'seed': u['seed'] + 1000 * (k + rec['slices'] - 1), 'energy': float(w[-1]), 'planes_found': len(x), 'maps': sorted({s['map'] for s in good}), 'new': any(not s['known'] for s in good)})
            rec['turns_formula'] += found
            if unsolved(u['faces']) and (found or any(s['pass'] for s in hits)):
                print('NEW NUMBER OF FACES: %d, all processes stop' % u['faces'], flush=True)
                open(self.stop, 'w').close()
            rec['formula_s'] += round(time.monotonic() - t)
        rec['seconds'] = round(time.monotonic() - begin)
        rec['best'] = {e: best[e] for e in sorted(best, key=float)}
        rec['near'] = sum(c for e, c in best.items() if float(e) <= night.NEAR)
        with open(os.path.join(HERE, 'results', str(self.shard), 'results.jsonl'), 'a') as f:
            f.write(json.dumps(rec) + '\n')
        return rec


def status():
    U = units(HERE)
    R = [r for r in night.records(HERE) if 'turns' in r]
    print('%.1f of %.1f core-hours done' % (sum(r['seconds'] for r in R) / 3600, sum(u['seconds'] for u in U) / 3600))
    print('%5s %-10s %6s %8s %8s %6s %6s %6s | %26s | %26s' % ('faces', 'setting', 'core-h', 'annealed', 'states', 'none', 'open', 'solved', 'turns with a solid: formula', 'annealing, of all turns'))
    for f, s in sorted({(u['faces'], u['name']) for u in U}, reverse=True):
        r = [x for x in R if (x['faces'], x['setting']) == (f, s)]
        t = {c: sum(x[c] for x in r) for c in (*COUNTS, 'seconds')}
        print('%5d %-10s %6.1f %7.0f%% %8d %6d %6d %6d | %26d | %12d of %d' % (f, s, t['seconds'] / 3600, 100 * t['anneal_s'] / max(1, t['seconds']), t['states'], t['none'], t['open'], t['solved'],
              t['turns_formula'], t['turns_annealing'], t['turns']))
    maps = collections.Counter((r['faces'], m) for r in R for s in r['formula_solids'] for m in s['maps'])
    print('face maps from formulas:', ', '.join('%d %s x%d' % (*m, c) for m, c in sorted(maps.items())) or 'none')
    for f in sorted(glob.glob(os.path.join(HERE, 'results', 'solids', '*.json'))):
        n = int(os.path.basename(f).split('_')[0])
        print('NEW NUMBER OF FACES, run candidate-check:' if unsolved(n) else 'face map outside the list of known ones:', os.path.relpath(f, HERE))


if __name__ == '__main__':
    if sys.argv[1] == 'status':
        status()
    else:
        Turns(int(sys.argv[1]), int(sys.argv[2])).run()
