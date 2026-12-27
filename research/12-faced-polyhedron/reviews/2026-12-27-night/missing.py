"""missing.py FILE.near ORDER   states of rot.cpp (SAVE): which pairs of faces have no common edge

Planes ORDER * k, ORDER * k + 1, ... are one orbit.  From the signs of all sets of four planes and the solid cells alone, no coordinates."""
import collections
import itertools
import pathlib
import sys


def edges(n, signs, cells):
    """number of common edges of every pair of planes, and the number of corners"""
    full = (1 << n) - 1
    chi = dict(zip(itertools.combinations(range(n), 4), signs))
    ends, corners = collections.Counter(), 0
    for t in itertools.combinations(range(n), 3):
        m = 0
        for q in set(range(n)) - set(t):
            plus = (chi[tuple(sorted((*t, q)))] == '+') == (sum(x > q for x in t) % 2 == 0)
            m |= plus << q
        around = [m | sum((o >> j & 1) << t[j] for j in range(3)) for o in range(8)]
        if sum(c in cells or full ^ c in cells for c in around) % 2:
            corners += 1
            ends.update(itertools.combinations(t, 2))
    return {p: ends[p] // 2 for p in itertools.combinations(range(n), 2)}, corners


if __name__ == '__main__':
    order, count = int(sys.argv[2]), collections.Counter()
    for line in pathlib.Path(sys.argv[1]).read_text().splitlines():
        head, _, signs, cells = line.split('|')
        n, miss = map(int, head.split()[:2])
        e, corners = edges(n, signs.strip(), set(map(int, cells.split())))
        orbit = [i // order if i < n // order * order else 'kept' for i in range(n)]
        inner = {p: k for p, k in e.items() if orbit[p[0]] == orbit[p[1]]}
        lost = [p for p, k in e.items() if not k]
        even = {orbit[p[0]] for p, k in inner.items() if k % 2 == 0}
        kinds = sorted({'inside an orbit' if p in inner else 'touches an even orbit' if {orbit[p[0]], orbit[p[1]]} & even else 'other' for p in lost})
        count[f'{n} faces, {miss} orbits of pairs missing: {", ".join(kinds)}; edges inside the orbits {sorted(inner.values())}; {1 - (corners - sum(e.values()) + n) // 2} holes'] += 1
    for text, c in count.most_common():
        print(c, text)
