"""Review-session check (local variant, genus-11 control only): the published solid as a fixed (planted) cell selection in the repository's CP-SAT model,
and discovery with more workers or a warm start. Usage: planted.py P.json MODE MAX_RUNS CAP [WORKERS]
MODE: fix (cells fixed to the published solid) | free (no hint) | hint (published solid as a CP-SAT hint)."""
import itertools, json, sys, time
from fractions import Fraction as Fr
from pathlib import Path

REPO = Path('/Users/a.konyaev/src/my/polyhedrons/research/12-faced-polyhedron')
sys.path.insert(0, str(REPO / 'code'))
sys.path.insert(0, str(REPO / 'experiments/E-261103-05-s5-symmetric-solid-first'))
import pilot as base                                   # noqa: E402
from solid_fast import Tables                          # noqa: E402
from ladder_exact import verify                        # noqa: E402

src = (REPO / 'code/solid_cpsat.py').read_text()
a1 = "    model.Add(sum(x) >= 1)\n"
a2 = "solver.parameters.num_workers = 1"
assert src.count(a1) == 1 and src.count(a2) == 1
src = src.replace(a1, a1 + "    if FIX is not None:\n        for i, v in enumerate(FIX):\n            model.Add(x[i] == v)\n")
src = src.replace(a2, "solver.parameters.num_workers = WORKERS")
mod = {'__file__': str(REPO / 'code/solid_cpsat.py'), '__name__': 'solid_fix', 'FIX': None, 'WORKERS': 1, 'LOCAL': None, 'ENUM': None}
anchor = '        if target_edges is not None or not require_one_face or (f == 0 and dsk == 0) or cuts >= max_cuts:\n'
assert src.count(anchor) == 1
src = src.replace(anchor, "        if target_edges is not None and ENUM is not None:\n            info['valid'] = bool(f == 0 and dsk == 0 and diag == 0 and badv == 0)\n            ENUM.append((inS.copy(), dict(info)))\n            model.AddBoolOr([x[i].Not() if inS[i] else x[i] for i in range(nc)])\n            cuts += 1\n            continue\n" + anchor)
exec(compile(src, 'solid_fix', 'exec'), mod)


def exact_points(rows):
    pts = {}
    for t in itertools.combinations(range(len(rows)), 3):
        A = [rows[i][:3] for i in t]; b = [-rows[i][3] for i in t]
        D = det3(A); p = []
        for c in range(3):
            M = [r[:] for r in A]
            for r in range(3):
                M[r][c] = b[r]
            p.append(det3(M) / D)
        pts[t] = p
    return pts


def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
            + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))


def sgn(x):
    return (x > 0) - (x < 0)


def inside(q, faces, verts, rows, plane_of):
    """Exact parity of crossings of the ray q + s r (s > 0) with the polygon faces; None if the ray is degenerate."""
    r = [Fr(1), Fr(1, 7), Fr(1, 13)]
    hits = 0
    for f, cyc in enumerate(faces):
        n = rows[plane_of[f]][:3]; d0 = rows[plane_of[f]][3]
        den = sum(a * b for a, b in zip(n, r))
        if den == 0:
            return None
        s = -(sum(a * b for a, b in zip(n, q)) + d0) / den
        if s <= 0:
            continue
        p = [q[k] + s * r[k] for k in range(3)]
        drop = max(range(3), key=lambda k: abs(n[k])); ax = [k for k in range(3) if k != drop]
        P2 = [(verts[v][ax[0]], verts[v][ax[1]]) for v in cyc]; x, y = p[ax[0]], p[ax[1]]
        c = False
        for (x1, y1), (x2, y2) in zip(P2, P2[1:] + P2[:1]):
            if (y1 > y) != (y2 > y):
                xi = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
                if xi == x:
                    return None
                if xi > x:
                    c = not c
            elif y1 == y == y2 and min(x1, x2) <= x <= max(x1, x2):
                return None
        hits += c
    return hits % 2 == 1


def main(path, mode, max_runs, cap, workers):
    d = json.loads(Path(path).read_text())
    rows = [[Fr(r[0]), Fr(r[1]), Fr(r[2]), -Fr(r[3])] for r in d['planes']]
    verts = [[Fr(x) for x in v] for v in d['vertices']]
    plane_of = []
    for cyc in d['faces']:
        common = set(d['tri'][cyc[0]])
        for v in cyc:
            common &= set(d['tri'][v])
        assert len(common) == 1; plane_of.append(common.pop())
    a = base.arrangement(rows); T = Tables(a); h = base.integer_planes(rows)
    pts = exact_points(rows)
    by_cell = {}
    for t, p in pts.items():
        sv = [sgn(sum(a_ * b for a_, b in zip(rw[:3], p)) + rw[3]) for rw in rows]
        for octant in itertools.product((-1, 1), repeat=3):
            key = sv[:]
            for i, s in zip(t, octant):
                key[i] = s
            by_cell.setdefault(tuple(key), []).append(p)
    sel = []
    for key in T.cells:
        P = by_cell[key]; q = [sum(p[k] for p in P) / len(P) for k in range(3)]
        assert all(sgn(sum(a_ * b for a_, b in zip(rw[:3], q)) + rw[3]) == key[i] for i, rw in enumerate(rows))
        v = inside(q, d['faces'], verts, rows, plane_of)
        assert v is not None
        sel.append(int(v))
    mod['WORKERS'] = workers
    mod['FIX'] = sel if mode == 'fix' else None
    if mode.startswith('local'):
        mod['LOCAL'] = (sel, int(mode[5:])); mod['ENUM'] = []
    hint = {k for k, v in zip(T.cells, sel) if v} if mode == 'hint' else None
    t0 = time.monotonic()
    sol, info = mod['best_solid'](a, T, time_limit=cap, target_edges=96, edges_at_least=False, max_runs=max_runs,
                                  hint=hint)
    out = dict(source=path, mode=mode, max_runs=max_runs, cap=cap, workers=workers, planted_cells=sum(sel),
               wall=round(time.monotonic() - t0, 2), solver=info)
    if sol is not None:
        solid = {T.cells[i] for i, v in enumerate(sol) if v}
        links = base.extract_links(a, solid); g = verify(h, links, require_all_pairs=True)
        out.update(V_E_F_chi=g['V_E_F_chi'], EMBEDDED=g['EMBEDDED'], all_pairs=g['all_pairs_adjacent'],
                   same_as_planted=[int(v) for v in sol] == sel,
                   face_sizes=sorted(len(c) for c in links.values()))
    if mod['ENUM'] is not None:
        out['enumerated'] = []
        for inS, inf in mod['ENUM']:
            solid = {T.cells[i] for i, v in enumerate(inS) if v}
            links = base.extract_links(a, solid); g = verify(h, links, require_all_pairs=True)
            out['enumerated'].append(dict(seconds=inf['seconds'], cells=len(solid), dist=sum(int(u) != w for u, w in zip(inS, sel)), V_E_F_chi=g['V_E_F_chi'], EMBEDDED=g['EMBEDDED'], all_pairs=g['all_pairs_adjacent'], face_sizes=sorted(len(c) for c in links.values())))
    print(json.dumps(out, default=str))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else 1)
