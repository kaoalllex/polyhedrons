"""Write units.json.   usage: make_units.py pilot | night SECONDS      pilot: words of sides at the two equal corners; night: every word with nine faces in 24 parts, the orders of its first two and last two planes at corner 3"""
import itertools
import json
import os
import sys

import equal

FIRST = ['+--++-', '+-+-+-', '+-+--+', '-++-+-', '++--+-', '-+-++-']          # pilot: the word of the solids with 11 faces without their first pair, the alternating one, and four others


def words(n, a, b, seconds, wanted=0):
    for hi in itertools.combinations(range(a + b), a):
        w = ''.join('+' if i in hi else '-' for i in range(a + b))
        yield dict(name='%d_%d%d_%s' % (n, a, b, w), sides='+' * a + '-' * b + ',+,+,+', inside=1, corners=w, seconds=seconds, wanted=wanted)


U = []
if sys.argv[1] == 'pilot':
    for a, b in ((2, 2), (3, 1), (1, 3)):
        U += words(7, a, b, 60)
    for a, b in ((3, 2), (2, 3), (4, 1), (1, 4)):
        U += words(8, a, b, 900)
    U += sorted((u for u in words(9, 3, 3, 2400, 5) if u['corners'] in FIRST), key=lambda u: FIRST.index(u['corners']))
else:
    U = [u for u in words(10, 4, 3, 7200, 1) if u['corners'] == '+-+-+-+']
    for a, b in ((3, 3), (4, 2), (2, 4), (5, 1), (1, 5)):
        for u in sorted(words(9, a, b, int(sys.argv[2]), 5), key=lambda u: u['corners'] not in FIRST):
            kinds = {'+': iter(range(a)), '-': iter(range(a, 6))}
            names = [next(kinds[c]) for c in u['corners']]
            U += [dict(u, name='%s_%d%d%d%d' % (u['name'], *t), corners=u['corners'] + ':%d,%d,%d,%d' % t) for t in itertools.permutations([names[x] for x in (0, 1, 4, 5)])]
json.dump(U, open(os.path.join(equal.HERE, 'units.json'), 'w'), indent=0)
print(len(U), 'units, at most %.1f core-hours' % (sum(u['seconds'] for u in U) / 3600))
