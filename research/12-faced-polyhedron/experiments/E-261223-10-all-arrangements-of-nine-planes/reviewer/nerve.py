"""Necessary tests for nine planes and five tetrahedra, in systems.py order."""
from itertools import combinations
from systems import systems


def mask(s):
    return sum(1 << i for i in s)


def possible_blocks(pieces):
    # A minimal empty set of inward half-spaces positively spans, just like a tetrahedron.
    blocks = list(map(frozenset, combinations(range(9), 4)))
    for axis in combinations(range(9), 2):
        axis = frozenset(axis)
        supports = [mask(a - axis) for a in pieces]
        signs = [x for x in range(256) if not x & mask(axis)
                 and all(x & t and ~x & t for t in supports)]
        if not signs:
            return []
        blocks = [b for b in blocks if any(x & t and ~x & t for t in [mask(b - axis)] for x in signs)]
    return blocks


def survives(pieces):
    blocks = possible_blocks(pieces)
    if not blocks:
        return False
    edges = list(combinations(range(5), 2))
    triples = list(combinations(range(5), 3))
    pairs = [pieces[i] | pieces[j] for i, j in edges]
    triangles = [pieces[i] | pieces[j] | pieces[k] for i, j, k in triples]
    cycles = [mask(i for i, e in enumerate(edges) if set(e) <= set(t)) for t in triples]

    # Every pair of labels without a common owner needs an exposed overlap.
    required = [1 << i for i, u in enumerate(pairs) if len(u) == 5]
    for labels in combinations(range(9), 2):
        labels = frozenset(labels)
        if not any(labels <= a for a in pieces):
            required.append(mask(i for i, u in enumerate(pairs) if labels <= u
                                 and not any(a <= u - labels for a in pieces)))

    # An edge guarantees feasibility of every subset of its union of labels.
    covered = {b: mask(i for i, u in enumerate(pairs) if b <= u) for b in blocks}
    tests = {u: [covered[b] for b in blocks if b <= u] for u in pairs + triangles}
    for graph in range(1023, 0, -1):
        m = graph.bit_count()
        if m < 7 or not all(graph & r for r in required):
            continue
        if any(not graph & (1 << i) and all(graph & h for h in tests[u])
               for i, u in enumerate(pairs)):
            continue
        basis = {}
        for cycle, u in zip(cycles, triangles):
            if all(graph & h for h in tests[u]):
                while cycle and cycle.bit_length() in basis:
                    cycle ^= basis[cycle.bit_length()]
                if cycle:
                    basis[cycle.bit_length()] = cycle
        if m - len(basis) >= 7:
            return True
    return False


if __name__ == '__main__':
    families = systems(9, 5, (4,))
    kept = [i for i, family in enumerate(families) if survives([frozenset(map(int, a)) for a in family])]
    print(len(families), len(kept))
    print(*kept)
