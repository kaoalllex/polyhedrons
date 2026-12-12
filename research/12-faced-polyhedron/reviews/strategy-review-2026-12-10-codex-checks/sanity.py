"""Small cross-checks of the ordered discovery control. No twelve-plane genus search."""
from recovery import build, cuts, screen, rv
from audit import ROOT, HERE, p, it, json, Counter
from pysat.solvers import Solver
from time import monotonic


def local():
    # Dedekind's 20 monotone Boolean functions on 3 bits, then remove through-crossings.
    table = Counter()
    for vals in it.product((0,1), repeat=8):
        if any(vals[i] > vals[i | b] for i in range(8) for b in (1,2,4)):
            continue
        rays = [[sum(vals[i] for i in range(8) if bool(i & b) == s) % 2 for s in (0,1)] for b in (1,2,4)]
        assert all((u ^ v) == sum(vals)%2 for u,v in rays)
        table[sum(vals),sum(u & v for u,v in rays)] += 1
    print("monotone (occupied octants, straight crossings) counts", sorted(table.items()))
    assert sum(table.values()) == 20
    assert sum(n for (_,k),n in table.items() if k > 1) == 1


def flip_check():
    data = json.loads((HERE / "partial.json").read_text())
    for k,row in enumerate(data):
        L = {int(i):v for i,v in row['links'].items()}
        misses = [ij for ij in it.combinations(range(12),2) if ij[1] not in L[ij[0]]]
        donors = Counter()
        for u,w in L.items():
            for a,v in enumerate(w):
                if u < v and w.count(v) > 1:
                    donors[tuple(sorted((w[a-1],w[(a+1)%len(w)])))] += 1
        print("partial", k, "missing", misses, "actual repeated-edge donors", [donors[ij] for ij in misses],
              "distinct endpoint pairs across repeated edges",len(donors))
        assert donors and all(donors[ij] == 0 for ij in misses)


def negative():
    # R-a, all even V in [ceil(2*28/3),20]. The single possible V is 20.
    a = p.base.arrangement(rv.build()[0])
    t = monotonic()
    cnf, graphs, cells, c = build(a, 20, screen(a))
    n = 0
    with Solver(name='cadical195', bootstrap_with=cnf) as solver:
        while solver.solve():
            reject = list(cuts(graphs,set(solver.get_model())))
            assert reject, "unexpected model, check geometry"
            n += len(reject)
            solver.append_formula(reject)
    print("RV 20 vertices, 28 pairs, UNSAT-SOLVER, cuts", n, "wall", round(monotonic()-t,3))


def planted():
    for name in ("P1","P2"):
        a, T, h, parent, image, acts = p.NS.setup(str(p.SRC / (name + ".json")))
        cnf, graphs, cells, c = build(a, 64, screen(a))
        fix = [v if k in parent else -v for k,v in zip(cells,c)]
        with Solver(name='cadical195', bootstrap_with=cnf) as solver:
            assert solver.solve(assumptions=fix)
            M = set(solver.get_model())
            assert not list(cuts(graphs, M))
            # Each line occurs on two planes. Forbid any four starts on its nine finite segments.
            # At the first position a start only needs that segment.
            for i,g in enumerate(graphs):
                for j in range(i+1,12):
                    es = [l for u,v,l in g if j in u and j in v]
                    assert len(es) == 9
                    for idx in it.combinations(range(9),4):
                        solver.add_clause([-es[k] for k in idx] + [es[k-1] for k in idx if k])
            assert not solver.solve(assumptions=fix)
        print(name, "published fixed selection accepted at natural cap, 3 runs rejected (UNSAT-SOLVER)")


if __name__ == "__main__":
    local()
    flip_check()
    negative()
    planted()
