"""Control with free cells. Try invariant inward signs first, without excluding any mask."""
from recovery import controls, HERE, json, build
import recovery
from pysat.solvers import Solver
import time


def ordered(name, rows, V, missing=()):
    start = time.monotonic()
    a = recovery.p.base.arrangement(rows)
    masks = recovery.screen(a, missing=missing)
    cnf, graphs, cells, c = build(a, V, masks, missing)
    # D2 flips two coordinates. The three four-row blocks in these input files are its plane orbits.
    for i in range(0, len(rows), 4):
        x,y,z,d = rows[i]
        assert {tuple(row) for row in rows[i:i+4]} == {(s*x,t*y,s*t*z,d) for s in (-1,1) for t in (-1,1)}
    invariant = [q for q in masks if all((q >> i) & 15 in (0,15) for i in range(0,a.n,4))]
    print(name, "D2-invariant inward signs among survivors", invariant, flush=True)
    order = invariant + sorted(set(masks) - set(invariant))
    numcuts = 0
    with Solver(name='cadical195', bootstrap_with=cnf) as solver:
        for index, m in enumerate(order):
            assumption = [i+1 if m >> i & 1 else -(i+1) for i in range(a.n)]
            while solver.solve(assumptions=assumption):
                M = set(solver.get_model())
                bad = list(recovery.cuts(graphs, M))
                if bad:
                    numcuts += len(bad)
                    solver.append_formula(bad)
                    continue
                S = {key for key, lit in zip(cells, c) if lit in M}
                links = recovery.p.base.extract_links(a,S)
                ex = recovery.p.verify(rows, links, require_all_pairs=not missing)
                gaps = {(i,j) for i in links for j in range(i+1, a.n) if j not in links[i]}
                assert gaps == set(missing)
                print(name, "found at rank", index+1, "mask", m, "cuts", numcuts, "wall",
                      round(time.monotonic()-start,3), "cells",len(S), "V E F chi",ex['V_E_F_chi'],
                      "geometry" if missing else "embedded+all",ex['EMBEDDED'], flush=True)
                assert ex['EMBEDDED'] and ex['V_E_F_chi'][0] == V
                return dict(planes=rows, links=links)
            print("exhausted control mask",m,round(time.monotonic()-start,3),"cuts",numcuts,flush=True)
        raise AssertionError("control rejected")


if __name__ == "__main__":
    for name, rows, V in controls():
        if name == "Szilassi":
            continue
        r = ordered(name, rows, V)
        (HERE / f"{name}_ordered.json").write_text(json.dumps(r)+"\n")
