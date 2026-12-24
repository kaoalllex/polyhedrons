"""Direct named sign assignments, then orbits under all permutations."""
from itertools import combinations, permutations
from math import factorial


def count(n):
    labels = range(n)
    quads = sorted(combinations(labels, 4), key=lambda q: q[::-1])
    index = {q: i for i, q in enumerate(quads)}
    # Fix the five minors on 0..4 and then 012i. Check this gauge by enumeration.
    fixed = [i for i, q in enumerate(quads) if q[-1] < 5 or q[:3] == (0, 1, 2)]
    changes = {}
    for mask in range(1 << (n + 1)):
        delta = sum(((mask >> n) + sum(mask >> i for i in q)) % 2 << j
                    for j, q in enumerate(quads))
        key = sum(delta & (1 << j) for j in fixed)
        assert changes.setdefault(key, delta) == delta
    assert len(changes) == 1 << n

    def minor(q):
        odd = sum(a > b for a, b in combinations(q, 2)) % 2
        return index[tuple(sorted(q))], odd

    tests = [[] for q in quads]
    for a, b in combinations(labels, 2):
        for c, d, e, f in combinations(set(labels) - {a, b}, 4):
            terms = [minor((a, b, i, j)) for i, j in
                     [(c, d), (e, f), (c, e), (d, f), (c, f), (d, e)]]
            ix, parity = zip(*terms)
            # The first and third products must equal the negated middle to fail.
            tests[max(ix)].append([(sum(1 << i for i in ix[k:k+4]),
                                    1 ^ (sum(parity[k:k+4]) % 2)) for k in (0, 2)])
    names = [0]
    for i, constraints in enumerate(tests):
        names = [x for y in names for x in ([y] if i in fixed else [y, y | (1 << i)])
                 if not any((x & a).bit_count() % 2 == b and (x & c).bit_count() % 2 == d
                            for (a, b), (c, d) in constraints)]
    todo = set(names)
    sizes = []
    gauge = sum(1 << j for j in fixed)
    while todo:
        x = next(iter(todo))
        orbit = set()
        for p in permutations(labels):
            y = 0
            for j, q in enumerate(quads):
                i, sign = minor(tuple(p[k] for k in q))
                y |= (sign ^ (x >> i & 1)) << j
            orbit.add(y ^ changes[y & gauge])
        assert orbit <= todo
        todo -= orbit
        sizes.append(factorial(n) // len(orbit))
    print(n, len(names), len(sizes), sorted(sizes))


for n in (6, 7):
    count(n)
