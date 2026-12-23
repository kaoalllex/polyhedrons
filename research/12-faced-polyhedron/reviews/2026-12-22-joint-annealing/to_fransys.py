"""Convert a witness (planes a x + b y + c z + d = 0, neighbour lists) to the format of the fransys-code checkers
(a x + b y + c z = d, vertices as plane triples, faces as vertex cycles).

Usage: python3 to_fransys.py WITNESS.json OUT.json"""
import json
import sys
from fractions import Fraction

src, dst = sys.argv[1:]
d = json.load(open(src))
links = {int(k): v for k, v in d['links'].items()}
index, faces = {}, []
for X in range(len(links)):
    walk = links[X]
    corners = [tuple(sorted((X, a, b))) for a, b in zip(walk, walk[1:] + walk[:1])]
    faces.append([index.setdefault(t, len(index)) for t in corners])
planes = [[str(a), str(b), str(c), str(-Fraction(e))] for a, b, c, e in d['planes']]
json.dump({'planes': planes, 'tri': [list(t) for t in index], 'faces': faces}, open(dst, 'w'))
print(src, 'faces', len(faces), 'vertices', len(index))
