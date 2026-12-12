"""Deterministic allocation for E-261212-03. No input loading, solver or timers."""
from collections import Counter
from typing import NamedTuple

SHARDS, CASES = 8, 28
SECOND = 1_000_000_000
RESERVE_NS = 6 * SECOND
LIMIT_NS = 30 * SECOND
SHARD_NS = CASES * RESERVE_NS
INVARIANT = {0, 15, 240, 255}
PILOT = {'P1': {820, 22}, 'P2': {407, 24}}
COUNTS = {'P1': {2: 22, 4: 87}, 'P2': {2: 19, 4: 96}}


class Case(NamedTuple):
    parent: str
    mask: int
    eligible: int
    orbit: tuple[int, ...]


def allocate(weights, orbits):
    """Use complete per-parent mask -> eligible counts and D2 partitions.

    Check both sources for exact agreement before calling. The caller derives
    the group action. This function checks the partition and the exclusions.
    """
    if set(weights) != set(PILOT) or set(orbits) != set(PILOT):
        raise ValueError('expected P1 and P2')
    cases = []
    for parent in sorted(PILOT):
        pools = weights[parent]
        used, singletons, prior = set(), set(), set()
        remaining = Counter()
        for members in orbits[parent]:
            orbit = tuple(sorted(members))
            if len(orbit) not in (1, 2, 4) or len(set(orbit)) != len(orbit) or used.intersection(orbit):
                raise ValueError(f'{parent}: invalid or overlapping orbit')
            if any(type(q) is not int or not 0 <= q < 4096 or q not in pools for q in orbit):
                raise ValueError(f'{parent}: invalid mask')
            used.update(orbit)
            q = orbit[0]
            count = pools[q]
            if type(count) is not int or not 0 < count <= 165 or any(pools[m] != count for m in orbit):
                raise ValueError(f'{parent}: inconsistent eligible count for {orbit}')
            if len(orbit) == 1:
                singletons.add(q)
            elif q in PILOT[parent] and len(orbit) == 4:
                prior.add(q)
            else:
                remaining[len(orbit)] += 1
                cases.append(Case(parent, q, count, orbit))
        if used != set(pools) or singletons != INVARIANT or prior != PILOT[parent] or remaining != COUNTS[parent]:
            raise ValueError(f'{parent}: incomplete or unexpected inventory')

    # A single round-robin cursor runs across all four groups.
    cases.sort(key=lambda c: (c.parent, len(c.orbit), c.eligible, c.mask))
    if len(cases) != SHARDS * CASES:
        raise ValueError('unexpected number of cases')
    return [sorted(cases[k::SHARDS], key=lambda c: (c.eligible, c.parent, c.mask)) for k in range(SHARDS)]


def allowance_ns(completed, spent_ns):
    """Upper bound before the next case, including setup and shutdown margin.

    completed counts ended attempts, including local timeouts. spent_ns is
    the sum of max(wall_ns, cpu_ns) for those attempts on this shard.
    The driver also enforces global caps. Zero means no time to start.
    """
    if type(completed) is not int or not 0 <= completed < CASES or type(spent_ns) is not int or spent_ns < 0:
        raise ValueError('invalid case index or charge')
    future = CASES - completed - 1
    return max(0, min(LIMIT_NS, SHARD_NS - spent_ns - future * RESERVE_NS))
