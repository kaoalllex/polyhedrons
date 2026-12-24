"""Which of the two known solids with eight faces does the rule give with the sizes (2, 2, 2, 2)?  Exact: a map is the set of the three faces at every vertex, and all 8! ways to rename the faces are tried.
usage: python3 eight_faces.py      the published solids are read from the viewer, index.html in the root of the repository"""
import itertools
import json
import os
import re
import subprocess
import sys
import tempfile
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))


def det(a, b, c):
    return a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])


def from_rule():
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, 'eight.json')
        subprocess.run([sys.executable, os.path.join(HERE, 'rule.py'), '2,2,2,2', out], check=True, capture_output=True)
        d = json.load(open(out))
    planes, solid, vertices = d['planes'], set(d['cells']), set()
    for t in itertools.combinations(range(8), 3):
        h = [planes[i] for i in t]
        p = [Fraction(det(*[[-x[3] if m == c else x[m] for m in range(3)] for x in h]), det(*h)) for c in range(3)]
        rest = sum(1 << s for s in range(8) if s not in t and sum(planes[s][i] * p[i] for i in range(3)) + planes[s][3] > 0)
        on = [rest | sum(1 << t[k] for k in range(3) if o >> k & 1) in solid for o in range(8)]
        if all(any(on[o] != on[o ^ 1 << k] for o in range(8)) for k in range(3)):      # all three planes carry a piece of the surface at this point
            vertices.add(t)
    return vertices


def from_viewer(name):
    page = open(os.path.join(HERE, '..', '..', '..', '..', 'index.html'), encoding='utf-8').read()
    entry = page[page.index('\n  %s: {' % name):]
    faces = json.loads(re.sub(r',(\s*\])', r'\1', re.search(r'faces: (\[\s*\[.*?\]\s*,?\s*\])', entry, re.S).group(1)))
    at = {}
    for f, walk in enumerate(faces):
        for v in walk:
            at.setdefault(v, []).append(f)
    assert len(faces) == 8 and all(len(t) == 3 for t in at.values())
    return {tuple(sorted(t)) for t in at.values()}


def renamings(a, b):
    return sum(all(tuple(sorted((q[x], q[y], q[z]))) in b for x, y, z in a) for q in itertools.permutations(range(8))) if len(a) == len(b) else 0


if __name__ == '__main__':
    maps = {'rule 2,2,2,2': from_rule(), 'Mizhaev': from_viewer('mizhaev'), 'Roest-Vigh': from_viewer('rost_vigh')}
    print('vertices:', {k: len(v) for k, v in maps.items()})
    for a, b in itertools.combinations(maps, 2):
        n = renamings(maps[a], maps[b])
        print('%s and %s: %s' % (a, b, 'the same map, %d renamings' % n if n else 'different maps'))
