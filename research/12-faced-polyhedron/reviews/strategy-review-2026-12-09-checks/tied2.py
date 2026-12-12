"""Review-session control: D2-tied cells (x[c] == x[image(c)]), E = 96 exact, <= 5 runs, enumerate all solids by
no-goods until INFEASIBLE or the cap. Genus 11 only (control), not a genus-10 search."""
import itertools, json, sys, time
from fractions import Fraction as Fr
from pathlib import Path
path, cap = sys.argv[1], float(sys.argv[2]); sys.argv = sys.argv[:1]
import planted as PL
base, Tables, verify = PL.base, PL.Tables, PL.verify
src = (PL.REPO / 'code/solid_cpsat.py').read_text()
a1 = "    model.Add(sum(x) >= 1)\n"
anchor = "        if target_edges is not None or not require_one_face or (f == 0 and dsk == 0) or cuts >= max_cuts:\n"
src = src.replace(a1, a1 + "    for i, j in TIE:\n        model.Add(x[i] == x[j])\n")
src = src.replace(anchor, "        if target_edges is not None and ENUM is not None:\n            info['valid'] = bool(f == 0 and dsk == 0 and diag == 0 and badv == 0)\n            ENUM.append((inS.copy(), dict(info)))\n            model.AddBoolOr([x[i].Not() if inS[i] else x[i] for i in range(nc)])\n            cuts += 1\n            continue\n" + anchor)
mod = {'__file__': str(PL.REPO / 'code/solid_cpsat.py'), '__name__': 'solid_tied', 'TIE': [], 'ENUM': []}
exec(compile(src, 'solid_tied', 'exec'), mod)
d = json.loads(Path(path).read_text())
rows = [[Fr(r[0]), Fr(r[1]), Fr(r[2]), -Fr(r[3])] for r in d['planes']]
a = base.arrangement(rows); T = Tables(a); h = base.integer_planes(rows)
idx = {k: i for i, k in enumerate(T.cells)}
for s, t in ((1, -1), (-1, 1), (-1, -1)):
    sig, eps = [], []
    for r in rows:
        img = [s * r[0], t * r[1], s * t * r[2], r[3]]
        j = next(j for j, q in enumerate(rows) if q == img or q == [-x for x in img])
        sig.append(j); eps.append(1 if rows[j] == img else -1)
    for k in T.cells:
        out = [0] * 12
        for i, v in enumerate(k):
            out[sig[i]] = eps[i] * v
        mod['TIE'].append((idx[k], idx[tuple(out)]))
t0 = time.monotonic()
r = mod['best_solid'](a, T, time_limit=cap, target_edges=96, edges_at_least=False, max_runs=5)
found = []
for inS, inf in mod['ENUM']:
    solid = {T.cells[i] for i, v in enumerate(inS) if v}
    links = base.extract_links(a, solid); g = verify(h, links, require_all_pairs=True)
    mult = {}
    for f, cyc in links.items():
        for o in set(cyc):
            if f < o:
                m = cyc.count(o); mult[m] = mult.get(m, 0) + 1
    found.append(dict(seconds=inf['seconds'], cells=len(solid), V_E_F_chi=g['V_E_F_chi'], EMBEDDED=g['EMBEDDED'],
                      all_pairs=g['all_pairs_adjacent'], face_sizes=sorted(set(len(c) for c in links.values())),
                      mult_hist=dict(sorted(mult.items()))))
sols = [{T.cells[i] for i, v in enumerate(inS) if v} for inS, _ in mod['ENUM']]
nest = None
if len(sols) == 2:
    A, B = sorted(sols, key=len)
    D = B - A
    comps = []
    left = set(D)
    while left:
        st = [left.pop()]; comp = set(st)
        while st:
            c = st.pop()
            for o in list(left):
                if sum(x != y for x, y in zip(c, o)) == 1:
                    left.discard(o); comp.add(o); st.append(o)
        comps.append(len(comp))
    nest = dict(small=len(A), large=len(B), contained=A <= B, sym_diff=len(A ^ B), diff_components=sorted(comps))
print(json.dumps(dict(nest=nest, source=path, cap=cap, final=r[1] if r else None, wall=round(time.monotonic() - t0, 2), found=found), default=str))
