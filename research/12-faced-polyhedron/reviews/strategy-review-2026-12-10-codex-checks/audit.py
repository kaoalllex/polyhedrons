"""Cross-review diagnostics only. Read saved decisions, do not extend the patch search."""
import itertools as it
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXP = ROOT / "experiments/E-261209-01-genus-reduction-patches"
DRAFT = HERE.parent / "strategy-review-2026-12-10-checks"
sys.path.insert(0, str(EXP))
import patches as p


def records(path):
    return [json.loads(row) for row in path.read_text().splitlines()]


def support(a, S):
    # Per-line bit masks in the exact order. The rays have no occupied interval.
    out = {}
    for (i, j), segs in a.ones.items():
        bits = 0
        for k, (sv, _, _) in enumerate(segs):
            w = list(sv)
            parity = 0
            for w[i], w[j] in it.product((-1, 1), repeat=2):
                parity ^= tuple(w) in S
            bits |= parity << k
        out[i, j] = bits
    return out


def singles(b):
    return {ij: x for ij, x in b.items() if x.bit_count() and (x & ~(x << 1)).bit_count() == 1}


def loss(base, other):
    return sum(bool(x & ~other[ij]) for ij, x in singles(base).items())


def corners(L):
    return {tuple(sorted([i, j, seq[k-1]])) for i, seq in L.items() for k, j in enumerate(seq)}


def audit():
    saved = EXP / "results/full"
    shards = sorted(saved.glob("shard*.jsonl"))
    summaries = [json.loads(Path(str(s) + ".summary.json").read_text()) for s in shards]
    assert [r["shard"] for r in summaries] == list(range(8))
    assert all(r["shards"] == 8 for r in summaries)
    print("evaluated", sum(r["evaluated"] for r in summaries))
    rows = [r for s in shards for r in records(s)]
    assert len(rows) == len({(r['seed'], r['sign'], str(r['cells'])) for r in rows})
    print("records, gated embedded, Euler disagreements", len(rows), sum(r['embedded'] for r in rows),
          sum(not r['agree'] for r in rows))
    print("lower by recount (g,all pairs)", Counter((r['genus'], r['all_pairs']) for r in rows if r['genus'] <= 10))
    print("R-b reference wall s and core-s, R-c maximum core-s, draft total core-s")
    runs = [r for f in sorted(DRAFT.glob("budget*.jsonl")) for r in records(f) if r["K"] in (1, 2, 4, 6, 8)]
    assert len(runs) == 10 and all((r["status"], r["edge_runs"]) == ("OPTIMAL", 96) for r in runs)
    print(round(sum(r["wall"] for r in runs), 2), round(sum(r["wall"]*r["workers"] for r in runs), 2), 8*600, 1800)
    lower = Counter()
    details = Counter()
    neutral = Counter()
    allgeom = Counter()
    for name in ("P1", "P2"):
        a, T, h, parent, image, acts = p.NS.setup(str(p.SRC / (name + ".json")))
        # The four logged neutral 2-cell changes are the disjoint partner components.
        moves = [set(map(tuple, r["cells"])) for r in rows if r["seed"] == name and r["neutral"]]
        change = set.union(*moves)
        assert len(change) == 8 and len(moves) == 4
        partner = parent ^ change
        base = support(a, parent)
        other = support(a, partner)
        bpins = singles(base)
        frozen = {int(c) for q, x in enumerate(base) for k in range(9)
                  if bpins.get(x, 0) >> k & 1 for c in T.C4[9*q+k] if c >= 0}
        assert list(base) == list(it.combinations(range(12), 2))
        rel = records(DRAFT / f"release1_{name}.jsonl")
        assert rel.pop()["units"] == len(bpins)
        assert sorted(r["released"][0] for r in rel) == [i for i, ij in enumerate(base) if ij in bpins]
        assert all((r["status"], r["edge_runs"]) == ("OPTIMAL", 96) for r in rel)
        print(name, "singles, pinned segments, unfrozen cells, K to partner / reverse",
              len(bpins), sum(v.bit_count() for v in bpins.values()), len(T.cells)-len(frozen),
              loss(base, other), loss(other, base))
        for seed, S in ((name, parent), (name+"~", partner)):
            t0 = corners(p.base.extract_links(a, S))
            for r in rows:
                if r['seed'] != seed:
                    continue
                new = S ^ set(map(tuple, r['cells']))
                L = p.base.extract_links(a, new)
                pairs = {(i, j) for i in L for j in L[i] if j > i}
                assert (len(pairs) == 66) == r['all_pairs']
                if r['neutral']:
                    delta = t0 ^ corners(L)
                    labels = sorted(set().union(*delta))
                    assert len(labels) == 4 and delta == set(it.combinations(labels, 3))
                    neutral[(seed, loss(base, support(a, new)))] += 1
                # Separate embeddedness from adjacency for the first time.
                g = p.verify(h, L, require_all_pairs=False)
                assert list(g['V_E_F_chi']) == r['VEFchi']
                assert (g['EMBEDDED'] and len(pairs) == 66) == r['embedded']
                allgeom[(g['EMBEDDED'], r['agree'])] += 1
                if r['genus'] <= 10:
                    lower[(r['genus'], g['EMBEDDED'], 66-len(pairs))] += 1
                    if g['EMBEDDED']:
                        details[(seed, r['genus'], len(pairs), loss(base, support(a, new)))] += 1
    print("neutral tetrahedron changes by seed and K from parent", sorted(neutral.items()))
    print("all (geometry passes, Euler agrees)", sorted(allgeom.items()))
    print("lower (recount g, geometry passes, missing pairs)", sorted(lower.items()))
    print("geometric lower (seed, g, pairs, K from published)", sorted(details.items()))


if __name__ == "__main__":
    audit()
