"""Necessary orientation screen on existing control arrangements. No target solve."""
from audit import p, it
from functools import reduce
from operator import or_, and_
import control_rost_vigh as rv


def screen(a, plant=None, missing=()):
    n = a.n
    # Bit q of a bitset indexes the choice of inward sides q, bit i = 1 for positive.
    masks = range(1 << n)
    full = (1 << len(masks)) - 1
    pos = [sum(1 << q for q in masks if q >> i & 1) for i in range(n)]
    def side(i, s):
        return pos[i] if s == 1 else ~pos[i] & full
    flip = lambda c, i: c[:i] + (-c[i],) + c[i+1:]
    # A cell u can be inside only if all its inward neighbours can be inside.
    ok = {c: full if c in a.bounded else 0 for c in a.cells}
    edges = [(c, d, side(i, d[i])) for c in sorted(a.bounded) for i in range(n)
             if (d := flip(c, i)) in ok]
    for _ in range(n):
        for c, d, inward in edges:
            ok[c] &= ok[d] | ~inward
    assert all(ok[c] & inward & ~ok[d] == 0 for c, d, inward in edges)
    # A segment on line ij needs at least the cell on both inward sides.
    per_line = []
    for (i,j), segs in a.ones.items():
        line = 0
        for sv, _, _ in segs:
            w = list(sv)
            for w[i], w[j] in it.product((-1,1), repeat=2):
                line |= ok[tuple(w)] & side(i,w[i]) & side(j,w[j])
        if (i,j) not in missing:
            per_line.append(line)
    candidates = reduce(and_, per_line)
    print("orientations total / any cell / all lines", len(masks), reduce(or_, ok.values()).bit_count(),
          candidates.bit_count())
    candidates = [m for m in masks if candidates >> m & 1]
    pool = {q: sum(x >> q & 1 for x in ok.values()) for q in candidates}
    if pool:
        print("eligible cells min/max", min(pool.values()), max(pool.values()))
    if plant:
        q = full
        for c, d, inward in edges:
            if c in plant and d not in plant:
                q &= ~inward
        assert q.bit_count() == 1
        m = q.bit_length()-1
        assert m in candidates and all(ok[c] >> m & 1 for c in plant)
        print("control inward signs, selected, eligible", format(m, f"0{n}b")[::-1], len(plant), pool[m])
    return candidates


if __name__ == "__main__":
    ctx = p.rost_vigh()
    print("RV")
    screen(ctx['a'], ctx['S'])
    for name in ("P1","P2"):
        print(name)
        a, T, h, parent, image, acts = p.NS.setup(str(p.SRC / (name + ".json")))
        screen(a, parent)
