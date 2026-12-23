"""Write units.json.   usage: make_units.py first SECONDS | next SECONDS | small SECONDS
first: controls (seven faces from three pieces, eight faces from four tetrahedra) and all systems of five tetrahedra with nine planes; next: those of the systems with nine planes that are still open; small: four pieces with four or five planes, nine planes"""
import json
import os
import sys

import pieces
from systems import systems


def units(kind, n, m, sizes, seconds, wanted):
    return [dict(name='%s_%04d' % (kind, i), sides='+' * n, inside=1, corners=','.join(r), seconds=seconds, wanted=wanted) for i, r in enumerate(systems(n, m, sizes)) if len(r[0]) == 4]


what, seconds = sys.argv[1], int(sys.argv[2])
if what == 'first':
    U = units('7p3', 7, 3, (4, 5), 300, 0) + units('8t4', 8, 4, (4,), 300, 0) + units('9t5', 9, 5, (4,), seconds, 5)
elif what == 'small':
    U = units('9p4', 9, 4, (4, 5), seconds, 5)
else:
    done = {r['name'] for r in pieces.link.records() if r['complete'] or r['solutions']}
    U = [u for r in {r['name']: r for r in pieces.link.records()}.values() if r['faces'] == 9 and r['name'] not in done for u in [dict({k: r[k] for k in ('name', 'sides', 'inside', 'corners', 'wanted')}, seconds=seconds)]]
json.dump(U, open(os.path.join(pieces.HERE, 'units.json'), 'w'), indent=0)
print(len(U), 'units, at most %.1f core-hours' % (sum(u['seconds'] for u in U) / 3600))
