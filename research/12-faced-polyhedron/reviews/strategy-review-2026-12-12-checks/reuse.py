"""Check cross-mask cut reuse on archived disclosures only. Does not call a solver.
A violated clause reveals that every literal in it was false in the current model.
The union for one cut round is therefore a partial description of that model.
"""
from collections import defaultdict
from itertools import chain
import json
from audit import lab, RESULTS, read


def strengthen(graphs, cut):
    # A full face needs a segment on each of its 11 incident lines.
    # Delete the tail literals. A component missing one line cannot host
    # a selected edge if the entire face must lie in that component.
    tail = frozenset(cut[2:])
    for bylit, graph in graphs:
        if not tail <= bylit or -cut[0] not in bylit or -cut[1] not in bylit:
            continue
        remaining, bad, possible = set(graph), set(), 0
        while remaining:
            todo = [remaining.pop()]
            lines, labels = set(), set()
            while todo:
                for v, label, line in graph[todo.pop()]:
                    if label in tail:
                        continue
                    lines.add(line)
                    labels.add(label)
                    if v in remaining:
                        remaining.remove(v)
                        todo.append(v)
            if len(lines) < 11:
                bad.update(labels)
            else:
                possible += 1
        if not possible:
            yield tail
        else:
            for label in bad:
                yield tail | {-label}


def index(edges):
    bylit, graph = set(), defaultdict(list)
    for u, v, label in edges:
        bylit.add(label)
        line = frozenset(u) & frozenset(v)
        graph[u].append((v, label, line))
        graph[v].append((u, label, line))
    return bylit, graph


def coverage(banks, disclosed, held_out):
    # Sufficient, not necessary. No inference from literals outside the log.
    lookup = defaultdict(list)
    pool = set().union(*(cuts for m, cuts in banks.items() if m != held_out))
    for cl in pool:
        assert cl
        lookup[min(cl)].append(cl)
    return sum(any(cl <= known for v in known for cl in lookup[v]) for known in disclosed[held_out])


def compact(banks, disclosed, held_out):
    # Fit the selection to training rounds only. A bit position denotes a
    # recorded round where a literal is known to have been false.
    masks = [m for m in disclosed if m != held_out]
    samples = [s for m in masks for s in disclosed[m]]
    occur = defaultdict(int)
    for i, sample in enumerate(samples):
        for v in sample:
            occur[v] |= 1 << i
    pool = set().union(*(banks[m] for m in masks))
    first = (1 << len(samples)) - 1
    patterns = {}
    for c in pool:
        support = first
        for v in c:
            support &= occur[v]
            if not support:
                break
        if support:
            key = len(c), tuple(sorted(c))
            if support not in patterns or key < patterns[support]:
                patterns[support] = key
    selected = []
    rem = first
    while rem:
        best = min(patterns, key=lambda x: (-(x & rem).bit_count(), patterns[x]))
        assert best & rem
        selected.append(frozenset(patterns[best][1]))
        rem &= ~best
    hits = sum(any(c <= s for c in selected) for s in disclosed[held_out])
    return len(selected), hits


def measure(name, offset):
    a = lab.base.arrangement(lab.planes(name))
    F = lab.Formula(a, 60, True, [0])
    graphs = [index(g) for g in F.graphs]
    by_pair = defaultdict(list)
    for face, edges in enumerate(F.graphs):
        for u, v, label in edges:
            i, j = sorted(set(u) & set(v))
            if i == face:
                by_pair[i, j].append(label)
    # Negative test: no clause may reject the archived full V=64 control.
    cells = set(map(tuple, read(RESULTS / f'controls1/full64_{name}/{name}_V64.cells.json')))
    values = {}
    for (i, j), segs in a.ones.items():
        for label, (sv, _, _) in zip(by_pair[i, j], segs, strict=True):
            on = sum(all(c[k] == s for k, s in enumerate(sv) if k not in (i, j)) for c in cells) % 2
            assert values.setdefault(label, on) == on
    false = {v if not on else -v for v, on in values.items()}
    plain, single, enhanced, disclosed = {}, {}, {}, {}
    for k, mask in enumerate((0, 15, 240, 255), offset):
        path = RESULTS / f'target/shard{k}/cuts.jsonl'
        plain[mask], single[mask], enhanced[mask], disclosed[mask] = set(), set(), set(), []
        for line in path.read_text().splitlines():
            batch = json.loads(line)
            known = set(chain.from_iterable(batch))
            assert not any(-x in known for x in known)
            disclosed[mask].append(known)
            for cut in batch:
                original = frozenset(cut)
                plain[mask].add(original)
                candidates = set(strengthen(graphs, cut))
                enhanced[mask].update(candidates)
                # Keep at most one clause per source cut, always a subset of it.
                best = min((c for c in candidates | {original} if c <= original),
                           key=lambda c: (len(c), tuple(sorted(c))))
                single[mask].add(best)
        enhanced[mask] |= plain[mask]
        assert not any(c <= false for c in enhanced[mask])
    print(name, 'V=64 all-pairs control retained. Pooled clauses, original / one per cut / all strengthened',
          *(len(set().union(*b.values())) for b in (plain, single, enhanced)))
    for m in disclosed:
        print(name, 'held out', m, 'rounds', len(disclosed[m]), 'blocked using the other three masks',
              *(coverage(b, disclosed, m) for b in (plain, single, enhanced)),
              'compact (clauses, blocked)', compact(enhanced, disclosed, m))
    print(name, 'compact clauses trained on all four masks', compact(enhanced, dict(disclosed, test=[]), 'test')[0])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    lab.load()
    measure('P1', 0)
    measure('P2', 4)
