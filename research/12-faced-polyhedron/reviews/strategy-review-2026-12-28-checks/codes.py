"""Growth with a given code on the axis (grow.cpp, options RING and TYPES), one process for each code.
    codes.py run N SECONDS OUT BASES CODE..     BASES: files of E-261227-04, joined by commas; CODE as 23254817:cccccrrc, with 15 faces 2345171:crcrcrr5 (the digit: pairs on the side of X where the solid is); CORES=8
    codes.py list five|three|halves             the codes with 15 faces tried in this review
    codes.py check OUT                          all solids with 16 faces in OUT through both exact checks, and which face maps are new"""
import collections
import glob
import hashlib
import itertools
import json
import os
import subprocess
import sys
from multiprocessing import Pool

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
NIGHT = os.path.join(ROOT, 'experiments', 'E-261227-04-fifteen-from-eleven')
sys.path[:0] = [NIGHT, os.path.join(ROOT, 'reviews', '2026-12-22-joint-annealing')]
import night  # noqa: E402
import patterns as P  # noqa: E402

LISTS = {  # ends and types for the pairs 1 to 7; side 5, side 3: every end next to the pair on the axis; halves: below X half a code with 16 (side 3) or 8 faces (side 5), above X as with 11 or half a code with 16
    'five': [(5, ['2c'], ['3r', '1c'], ['4c', '2r'], ['5r', '3c'], ['1c', '3c', '4c'], ['7c', '7r'], ['1r'])],
    'three': [(3, ['2c'], ['3r', '1c'], ['1c', '2c'], ['5c', '5r'], ['6c', '4r'], ['5c', '7r'], ['1r', '6r'])],
    'halves': [(3, ['2c'], ['3r'], ['1c'], ['5c', '5r', '7r', '7c'], ['6c', '4r'], ['5c', '7r'], ['1r', '6r', '3r']), (5, ['2c'], ['3r'], ['4c', '2r'], ['3c', '5r'], ['2r', '4r'], ['7c', '7r'], ['1r'])]}


def grow(a):
    n, sec, out, bases, code = a
    ring, types = code.split(':')
    d = os.path.join(out, ring + '-' + types)
    os.makedirs(d, exist_ok=True)
    env = {**os.environ, **P.FIXED, 'RING': ring, 'TYPES': types, 'ALL': '-1'}
    env.pop('MAPS', None)
    r = subprocess.run(['nice', '-n', '5', night.binary(n), '801', sec, '60', '40', '.4', '2500', os.path.join(d, 'hits.txt'), bases, d], env=env, capture_output=True, text=True)
    return code, r.stdout.split('deep; ')[-1].split('; start')[0][:110]


def exact(a):
    import walk
    code, line, tmp = a
    walk.WORK = tmp
    return code, walk.check(line)


if __name__ == '__main__' and sys.argv[1] == 'run':
    n, sec, out = int(sys.argv[2]), sys.argv[3], sys.argv[4]
    night.binary(n)
    os.makedirs(out, exist_ok=True)
    bases = os.path.join(out, 'bases.txt')
    with open(bases, 'w') as f:
        f.writelines(open(os.path.join(NIGHT, b)).read() for b in sys.argv[5].split(','))
    with Pool(int(os.getenv('CORES', 8))) as pool:
        for r in pool.imap_unordered(grow, [(n, sec, out, bases, c) for c in sys.argv[6:]]):
            print(*r, flush=True)
elif __name__ == '__main__' and sys.argv[1] == 'list':
    for side, *pairs in LISTS[sys.argv[2]]:
        for p in itertools.product(*pairs):
            print(''.join(x[0] for x in p) + ':' + ''.join(x[1] for x in p) + ('5' if side == 5 else ''))
elif __name__ == '__main__':
    from classify import canon
    out, old = sys.argv[2], os.path.join(ROOT, 'experiments', 'E-261222-02-fifteen-faces-by-merging')
    known = set(json.load(open(os.path.join(old, 'known_maps.json')))['16']) | {x.split()[0] for x in open(os.path.join(old, 'results', 'walk-face-maps.txt')) if x.strip() and x[0] != '#'}
    known |= {x['map'] for x in json.load(open(os.path.join(NIGHT, 'results', 'solids', '16-faces-walk.json')))}
    known |= {hashlib.sha256(repr(canon([x['links'][str(i)] for i in range(16)])).encode()).hexdigest()[:12] for x in json.load(open(os.path.join(NIGHT, 'results', 'solids', '16-faces.json')))}
    jobs, by = [(os.path.basename(os.path.dirname(f)), x.strip(), out) for f in sorted(glob.glob(os.path.join(out, '*', 'hits.txt'))) for x in open(f)], collections.defaultdict(list)
    with Pool(int(os.getenv('CORES', 8))) as pool:
        for code, r in pool.imap_unordered(exact, jobs):
            by[code].append(r and r[0])
    for code, m in sorted(by.items()):
        print(code, len(m), 'solids,', sum(x is not None for x in m), 'pass both exact checks,', len(set(m) - {None}), 'face maps,', len(set(m) - {None} - known), 'of them new')
