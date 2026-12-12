"""Small review control, existing edge counts only. No target, no cells, maps or hints as input."""
import time
from orient import screen, rv
from audit import ROOT, p, json, HERE
import itertools as it
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from geomsat import Builder


def build(a, V, masks, missing=()):
    T = p.PL.Tables(a)
    C = Builder(a.n)
    c = [C.new() for _ in T.cells] + [-C.T]  # index -1 for the exterior
    add = C.clauses.append
    # positive q_i means positive is the inward side
    for m in sorted(set(range(1 << a.n)) - set(masks)):
        add([-(i+1) if m >> i & 1 else i+1 for i in range(a.n)])
    b = []
    for i, u, d in zip(T.fplane, T.fup, T.fdn):
        q = int(i)+1
        add([-q, -c[d], c[u]])
        add([q, -c[u], c[d]])
        b.append(C.XOR(c[d], c[u]))
    # xors of the two in-plane boundary facets agree on both planes.
    e = []
    for (r, s), (t, u) in zip(T.FX,T.FY):
        lit = C.XOR(b[r], b[s])
        also = C.XOR(b[t], b[u])
        add([-lit, also])
        add([lit, -also])
        e.append(lit)
    verts = {t: C.new() for t in a.P}
    through = {t: [] for t in a.P}
    graphs = [[] for _ in range(a.n)]
    j = 0
    for (x,y), seq in a.ones.items():
        edge = e[j:j+len(seq)]
        j += len(seq)
        if (x,y) in missing:
            for lit in edge:
                add([-lit])
        else:
            add(edge)
        points = [tuple(sorted((x,y,z))) for z in [s[1] for s in seq]+[seq[-1][2]]]
        for u, v, l in zip(points, points[1:], edge):
            for i in (x,y):
                graphs[i].append((u,v,l))
        for t, left, right in zip(points, [-C.T]+edge, edge+[-C.T]):
            w = C.XOR(left, right)
            add([-w, verts[t]])
            add([w, -verts[t]])
            through[t].append(C.AND([left,right]))
    # Exclude three intersecting straight edges (majority in the inward gauge).
    for ls in through.values():
        for u, v in it.combinations(ls, 2):
            add([-u, -v])
    count = CardEnc.equals(list(verts.values()), bound=V, top_id=C.nv, encoding=EncType.totalizer)
    return C.clauses + count.clauses, graphs, T.cells, c


def cuts(graphs, M):
    for g in graphs:
        active = [(u,v,l) for u,v,l in g if l in M]
        rem = {u for u,v,l in active} | {v for u,v,l in active}
        while rem:
            part = {min(rem)}
            while True:
                out = {z for u,v,_ in active if u in part or v in part for z in (u,v)}
                if out == part:
                    break
                part = out
            rem -= part
            if rem:
                inside = next(l for u,v,l in active if u in part)
                outside = next(l for u,v,l in active if u in rem)
                yield [-inside, -outside] + [l for u,v,l in g if (u in part) != (v in part)]


def control(name, rows, V):
    start = time.monotonic()
    a = p.base.arrangement(rows)
    masks = screen(a)
    cnf, graphs, cells, c = build(a, V, masks)
    numcuts = 0
    print(name, "clauses", len(cnf), "built", round(time.monotonic()-start,3), flush=True)
    with Solver(name='cadical195', bootstrap_with=cnf) as solver:
        while solver.solve():
            M = set(solver.get_model())
            bad = list(cuts(graphs, M))
            if bad:
                numcuts += len(bad)
                solver.append_formula(bad)
                continue
            S = {key for key, lit in zip(cells, c) if lit in M}
            links = p.base.extract_links(a,S)
            h = p.base.integer_planes(rows)
            check = p.verify(h, links, require_all_pairs=True)
            print(name, "cuts", numcuts, "wall", round(time.monotonic()-start,3),
                  "cells", len(S), "V E F chi", check["V_E_F_chi"], "embedded+all", check["EMBEDDED"],
                  "inward", ''.join(str(int(i+1 in M)) for i in range(a.n)), flush=True)
            assert check["EMBEDDED"] and check["V_E_F_chi"][0] == V
            return {"planes":h, "links":links}
        raise AssertionError("control rejected")


def controls():
    sz = json.loads((ROOT / "experiments/E-261029-20-solid-first-n7/results/szilassi_found_without_map.json").read_text())
    yield "Szilassi", [[round(1e9*x) for x in h] for h in sz["planes"]], 14
    yield "RV", rv.build()[0], 24
    for name in ("P1","P2"):
        yield name, json.loads((ROOT / f"witnesses/external_s1_g11/{name}.json").read_text())["planes"], 64


if __name__ == "__main__":
    for name, rows, V in controls():
        r = control(name, rows, V)
        (HERE / f"{name}_control.json").write_text(json.dumps(r)+"\n")
