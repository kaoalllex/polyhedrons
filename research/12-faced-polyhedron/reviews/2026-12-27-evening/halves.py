"""The solids with 8 faces and the half-turn on parts of the planes of solids with 12 faces, their cores, and how many of them there are.

halves.py ONPLANES8 [LINES]     ONPLANES8: onplanes8.cpp built with -DPLANES=8 (README); LINES: 11,39,42 to print these lines of the list
Default list: the 64 solids of E-261226-04; planes 2k and 2k+1 are images of each other."""
import os
import subprocess
import sys
import tempfile
from collections import Counter
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../2026-12-27-outer-shape'))
from shape import FILE, cores  # noqa: E402

show = {int(x) for x in sys.argv[2].split(',')} if len(sys.argv) > 2 else {11, 39, 42}
part, tab = os.path.join(tempfile.mkdtemp(), 'part.txt'), Counter()
for no, line in enumerate(open(FILE), 1):
    w = line.split()
    whole, inside = cores(12, {int(x) for x in w[w.index('cells') + 1:]}), []
    for q in combinations(range(6), 4):
        ids = [i for k in q for i in (2 * k, 2 * k + 1)]
        with open(part, 'w') as f:
            f.write('8 0\n' + '\n'.join(w[1 + i].replace(',', ' ') for i in ids) + '\n')
        out = subprocess.run([sys.argv[1], part, '200000', '0', '1'], capture_output=True, text=True, env=dict(os.environ, TOP='0', LOW='0')).stdout
        for x in out.split('\n'):
            if x.startswith('CELLS'):
                inside.append((ids, [tuple(ids[i] for i in k) for k in cores(8, {int(y) for y in x.split()[2:]})]))
    tab[len(whole), len(inside), len({k for _, ks in inside for k in ks})] += 1
    if no in show:
        print('line', no, 'cores', whole, 'solids with 8 faces: planes, cores', inside)
print('(cores of the solid, solids with 8 faces inside, different cores of these): number of solids')
for k, v in sorted(tab.items()):
    print('  ', k, v)
