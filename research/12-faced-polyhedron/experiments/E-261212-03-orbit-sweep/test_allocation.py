"""Synthetic allocation and clock tests only. No experiment inputs."""
import unittest
from allocation import CASES, COUNTS, INVARIANT, PILOT, SECOND, SHARD_NS, allocate, allowance_ns


def fixtures():
    weights, orbits = {}, {}
    for parent, counts in COUNTS.items():
        unused = iter(q for q in range(4096) if q not in INVARIANT | PILOT[parent])
        groups = [(q,) for q in sorted(INVARIANT)]
        groups += [(q, 2000+i, 2100+i, 2200+i) for i, q in enumerate(sorted(PILOT[parent]))]
        groups += [tuple(next(unused) for _ in range(size)) for size, n in counts.items() for _ in range(n)]
        weights[parent] = {q: 80 + min(g) % 12 for g in groups for q in g}
        orbits[parent] = groups
    return weights, orbits


class AllocationTest(unittest.TestCase):
    def test_schedule(self):
        weights, orbits = fixtures()
        shards = allocate(weights, orbits)
        self.assertEqual(list(map(len, shards)), [28] * 8)
        self.assertEqual(shards, allocate(weights, {p: [g[::-1] for g in reversed(arr)] for p, arr in orbits.items()}))
        seen = {}
        for k, shard in enumerate(shards):
            order = [(c.eligible, c.parent, c.mask) for c in shard]
            self.assertEqual(order, sorted(order))
            for c in shard:
                self.assertNotIn(c.mask, PILOT[c.parent] | INVARIANT)
                seen[c.parent, c.mask] = k
        self.assertEqual(len(seen), 224)
        for parent, size, offset in [('P1', 2, 0), ('P1', 4, 6), ('P2', 2, 5), ('P2', 4, 0)]:
            group = sorted((weights[parent][min(g)], min(g)) for g in orbits[parent]
                           if len(g) == size and min(g) not in PILOT[parent])
            for i, (_, q) in enumerate(group):
                self.assertEqual(seen[parent, q], (offset + i) % 8)

    def test_reject_bad_inputs(self):
        weights, orbits = fixtures()
        bad = orbits['P1'][-1]
        with self.assertRaises(ValueError):
            allocate(weights, dict(orbits, P1=orbits['P1'][:-1]))
        with self.assertRaises(ValueError):
            allocate(weights, dict(orbits, P1=orbits['P1'] + [bad]))
        weights['P1'][bad[0]] += 1
        with self.assertRaises(ValueError):
            allocate(weights, orbits)

    def test_caps(self):
        self.assertEqual([allowance_ns(i, i * SECOND) for i in range(6)],
                         [s * SECOND for s in (6, 11, 16, 21, 26, 30)])
        self.assertEqual(allowance_ns(6, 35 * SECOND), 7 * SECOND)
        self.assertEqual(allowance_ns(1, 5 * SECOND + 1), 7 * SECOND - 1)
        self.assertEqual(allowance_ns(27, SHARD_NS), 0)
        with self.assertRaises(ValueError):
            allowance_ns(CASES, 0)
        for fast in range(CASES):
            spent = 0
            for i in range(CASES):
                cap = allowance_ns(i, spent)
                self.assertTrue(6 * SECOND <= cap <= 30 * SECOND)
                spent += SECOND if i < fast else cap
                self.assertLessEqual(spent + (CASES - i - 1) * 6 * SECOND, SHARD_NS)


if __name__ == '__main__':
    unittest.main()
