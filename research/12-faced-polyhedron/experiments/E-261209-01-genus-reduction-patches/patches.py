"""Stage 2 of E-261209-01: every facet-connected pure patch of 1-4 bounded cells added to or removed from a seed solid.
Each valid patch (boundary of 12 cubic face cycles) is checked by exact ladder_exact.verify with all pairs and its genus
change is compared with the Euler prediction chi(S cap C) - chi(C) taken from the cell complex of the arrangement.
Usage: patches.py run  SEEDS SHARD SHARDS OUT [LIMIT]   (SEEDS: comma list of P1,P1~,P2,P2~; ~ = D2 partner)
       patches.py gate OUT...                           (positive-control gate on shard outputs)
       patches.py rv    OUT                             (negative control: eight-face genus-3 solid, no genus-2 hit)"""
import itertools, json, sys, time
from collections import defaultdict
from fractions import Fraction as Fr
from pathlib import Path
import nesting as NS
PL, base, verify = NS.PL, NS.base, NS.verify
REPO = PL.REPO
SRC = REPO / 'literature/fransys-face-neighborly-polyhedra'
MAXSIZE = 4


class Complex:
    """Faces of the (simple) arrangement with the sets of cells around them: vertices (8), edges (4), 2-faces (2)."""
    def __init__(self, a, rows):
        self.cells = set(a.cells)
        inc = {}
        for t, p in PL.exact_points(rows).items():
            sv = [PL.sgn(sum(x * y for x, y in zip(rw[:3], p)) + rw[3]) for rw in rows]
            keys = []
            for oc in itertools.product((-1, 1), repeat=3):
                k = sv[:]
                for i, s in zip(t, oc):
                    k[i] = s
                keys.append(tuple(k))
            inc[('v', t)] = frozenset(keys)
        for (x, y), segs in a.ones.items():
            for k, (sv, _, _) in enumerate(segs):
                inc[('e', x, y, k)] = frozenset(tuple(sx if i == x else sy if i == y else v for i, v in enumerate(sv))
                                                for sx, sy in itertools.product((-1, 1), repeat=2))
        for c in self.cells:
            for x in range(a.n):
                if c[x] == 1:
                    o = c[:x] + (-1,) + c[x + 1:]
                    if o in self.cells:
                        inc[('f', x, c[:x] + (0,) + c[x + 1:])] = frozenset((c, o))
        assert all(k <= self.cells for k in inc.values()), 'face incident to a missing cell'
        self.inc = inc; self.of_cell = defaultdict(list)
        for e, ks in inc.items():
            for k in ks:
                self.of_cell[k].append(e)

    def chi_closure(self, P):
        els = {e for c in P for e in self.of_cell[c]}
        return sum({'v': 1, 'e': -1, 'f': 1}[e[0]] for e in els) - len(P)

    def chi_between(self, S, C):
        els = {e for c in C for e in self.of_cell[c] if not self.inc[e].isdisjoint(S)}
        return sum({'v': 1, 'e': -1, 'f': 1}[e[0]] for e in els)


def connected_sets(pool, nb, kmax):
    """All facet-connected subsets of pool with 1..kmax cells: size k+1 is every size-k set plus one adjacent cell."""
    layer = {frozenset([c]) for c in pool}; out = [sorted(layer, key=sorted)]
    for _ in range(kmax - 1):
        layer = {s | {o} for s in layer for c in s for o in nb[c] if o in pool and o not in s}
        out.append(sorted(layer, key=sorted))
    return out


def neighbours(cells):
    cs = set(cells)
    return {c: [c[:i] + (-c[i],) + c[i + 1:] for i in range(len(c)) if c[:i] + (-c[i],) + c[i + 1:] in cs] for c in cs}


def genus(chi):
    return 1 - chi // 2


def evaluate(ctx, S, ch, add, g0):
    a, h, cx = ctx['a'], ctx['h'], ctx['cx']
    new = (S | ch) if add else (S - ch)
    rec = dict(sign='add' if add else 'remove', size=len(ch), cells=sorted(ch))
    try:
        links = base.extract_links(a, new)
    except (ValueError, KeyError, StopIteration) as exc:
        return dict(rec, valid=False, why=type(exc).__name__)
    chiC = cx.chi_closure(ch)
    chiI = cx.chi_between(S if add else new, ch)
    pred = chiI - chiC if add else chiC - chiI
    try:
        g = verify(h, links, require_all_pairs=True)
    except Exception as exc:
        return dict(rec, valid=True, error=type(exc).__name__ + ': ' + str(exc)[:80])
    V, E, F, chi = g['V_E_F_chi']
    return dict(rec, valid=True, embedded=bool(g['EMBEDDED']), all_pairs=bool(g['all_pairs_adjacent']), VEFchi=[V, E, F, chi],
                genus=genus(chi), chiC=chiC, chiInter=chiI, pred=pred, recount=genus(chi) - g0, agree=pred == genus(chi) - g0)


def seeds(names):
    """name -> context. P1/P2 are the published solids; a trailing ~ is the D2-invariant 8-cell partner (nesting.py)."""
    out = {}
    for name in names:
        pf = name.rstrip('~')
        a, T, h, S, image, acts = NS.setup(str(SRC / (pf + '.json')))
        rows = NS.solid(json.loads((SRC / (pf + '.json')).read_text()))[0]
        ctx = dict(a=a, h=h, cx=Complex(a, rows), arr=pf, cells=set(T.cells))
        grow = pf == 'P2'
        sizes, tried, found = NS.scan(a, T, h, S, image, acts, grow)
        assert len(found) == 1, 'the D2 scan must give exactly one partner'
        ch, new, _ = found[0]
        if name.endswith('~'):
            S, other = new, S
        else:
            other = new
        ctx.update(name=name, S=S, other=other)
        # neutral components: facet-connected components of the 8-cell change, each applied alone to the larger/smaller solid
        left = set(ch); comps = []
        while left:
            st = [left.pop()]; comp = set(st)
            while st:
                c = st.pop()
                for o in list(left):
                    if sum(x != y for x, y in zip(c, o)) == 1:
                        left.discard(o); comp.add(o); st.append(o)
            comps.append(frozenset(comp))
        ctx['neutral'] = {c: ('remove' if len(S) > len(other) else 'add') for c in comps}
        out[name] = ctx
    return out


def enumerate_patches(ctx):
    nb = neighbours(ctx['cells']); S = ctx['S']
    add = [s for lay in connected_sets(ctx['cells'] - S, nb, MAXSIZE) for s in lay]
    rem = [s for lay in connected_sets(S, nb, MAXSIZE) for s in lay]
    return [(s, True) for s in add] + [(s, False) for s in rem]


def run(names, shard, shards, out, limit=None):
    ctxs = seeds(names); t0 = time.monotonic(); n = 0
    summary = defaultdict(lambda: defaultdict(int)); fout = open(out, 'w')
    for name, ctx in ctxs.items():
        a, h, S = ctx['a'], ctx['h'], ctx['S']
        g0 = genus(verify(h, base.extract_links(a, S), require_all_pairs=True)['V_E_F_chi'][3])
        pl = enumerate_patches(ctx)
        total = len(pl)
        for i, (ch, add) in enumerate(pl):
            if i % shards != shard or (limit is not None and n >= limit):
                continue
            n += 1
            r = evaluate(ctx, S, ch, add, g0); r['seed'] = name
            r['neutral'] = ctx['neutral'].get(ch) == r['sign']
            key = '%s %s %d' % (name, r['sign'], r['size'])
            s = summary[key]; s['patches'] += 1
            if not r['valid']:
                s['invalid'] += 1
            elif 'error' in r:
                s['checker_error'] += 1; fout.write(json.dumps(r) + '\n')
            else:
                s['valid'] += 1; s['embedded_all_pairs'] += r['embedded'] and r['all_pairs']
                s['pred_mismatch'] += not r['agree']
                s['genus_%d' % r['genus'] if r['embedded'] and r['all_pairs'] else 'genus_unchecked_%d' % r['genus']] += 1
                fout.write(json.dumps({k: v for k, v in r.items() if k != 'cells'} | dict(cells=[list(c) for c in r['cells']])) + '\n')
        summary[name + ' total'] = {'patches_all_shards': total}
    fout.close()
    res = dict(seeds=names, shard=shard, shards=shards, evaluated=n, wall=round(time.monotonic() - t0, 2),
               summary={k: dict(v) for k, v in summary.items()})
    Path(out + '.summary.json').write_text(json.dumps(res, indent=1))
    print(json.dumps(res))


def rost_vigh():
    """Eight-face genus-3 control (code/control_rost_vigh.py data) as a seed context; faces are vertex cycles, vertices the triple points."""
    sys.path.insert(0, str(REPO / 'code'))
    import control_rost_vigh as RV
    idx = {nm: i for i, nm in enumerate(RV.NAMES)}
    vf = {}
    for nm, cyc in RV.CYCLES.items():
        for v in cyc:
            vf.setdefault(v, set()).add(idx[nm])
    ids = sorted(vf); pos = {v: i for i, v in enumerate(ids)}; verts = []
    for v in ids:
        A = [[Fr(x) for x in RV.PLANES[i][:3]] for i in sorted(vf[v])]; b = [Fr(RV.PLANES[i][3]) for i in sorted(vf[v])]
        D = PL.det3(A); p = []
        for c in range(3):
            M = [r[:] for r in A]
            for r in range(3):
                M[r][c] = b[r]
            p.append(PL.det3(M) / D)
        verts.append(p)
    d = dict(planes=[list(p) for p in RV.PLANES], vertices=verts, tri=[sorted(vf[v]) for v in ids],
             faces=[[pos[v] for v in RV.CYCLES[nm]] for nm in RV.NAMES])
    rows, a, T, h, S = NS.solid(d)
    return dict(a=a, h=h, cx=Complex(a, rows), cells=set(T.cells), S=S, name='RV')


def rv_control(out):
    """Negative control: every pure connected patch of 1-4 cells on the eight-face genus-3 solid; no embedded all-pairs genus <= 2."""
    ctx = rost_vigh(); a, h, S = ctx['a'], ctx['h'], ctx['S']
    g = verify(h, base.extract_links(a, S), require_all_pairs=True); g0 = genus(g['V_E_F_chi'][3])
    seed_ok = bool(g['EMBEDDED'] and g['all_pairs_adjacent'] and g0 == 3 and ctx['cx'].chi_closure(S) == g['V_E_F_chi'][3] // 2)
    stats = defaultdict(int); hits = []; mism = 0
    for ch, add in enumerate_patches(ctx):
        r = evaluate(ctx, S, ch, add, g0); stats['patches'] += 1
        if not r['valid']:
            stats['invalid'] += 1
        elif 'error' in r:
            stats['checker_error'] += 1
        else:
            stats['valid'] += 1; stats['embedded_all_pairs'] += r['embedded'] and r['all_pairs']
            mism += not r['agree']
            if r['embedded'] and r['all_pairs'] and r['genus'] <= 2:
                hits.append(r)
    res = dict(seed=dict(cells=len(S), genus=g0, VEFchi=g['V_E_F_chi'], EMBEDDED=bool(g['EMBEDDED']), all_pairs=bool(g['all_pairs_adjacent']), ok=seed_ok),
               stats=dict(stats), pred_mismatch=mism, genus_le_2_hits=len(hits), PASS=seed_ok and not hits and not stats['checker_error'])
    Path(out).write_text(json.dumps(res, indent=1)); print(json.dumps(res))
    return res['PASS']


def gate(paths):
    """Positive-control gate and coverage on the shard outputs (each OUT has OUT.summary.json)."""
    recs = []; ev = defaultdict(int); tot = {}; shards = set(); errors = 0
    for p in paths:
        sm = json.loads(Path(p + '.summary.json').read_text()); shards.add(sm['shard'])
        for k, v in sm['summary'].items():
            if k.endswith(' total'):
                tot[k[:-6]] = v['patches_all_shards']
            else:
                ev[k.split()[0]] += v['patches']; errors += v.get('checker_error', 0)
        recs += [json.loads(l) for l in Path(p).read_text().splitlines()]
    ok = shards == set(range(sm['shards'])) and dict(ev) == tot and not errors
    neutral = defaultdict(list)
    for r in recs:
        if r.get('neutral'):
            neutral[r['seed']].append(r)
    for name in tot:
        good = [r for r in neutral[name] if r['embedded'] and r['all_pairs'] and r['VEFchi'] == [64, 96, 12, -20] and r['recount'] == 0 and r['pred'] == 0]
        ok &= len(good) == 4 and len(neutral[name]) == 4
    hits = [r for r in recs if r.get('embedded') and r.get('all_pairs') and r['genus'] <= 10]
    gen = defaultdict(int)
    for r in recs:
        if r.get('embedded') and r.get('all_pairs'):
            gen[(r['seed'], r['sign'], r['genus'])] += 1
    print(json.dumps(dict(coverage_complete=shards == set(range(sm['shards'])) and dict(ev) == tot, evaluated=dict(ev), expected=tot,
                          checker_errors=errors, neutral_per_seed={k: len(v) for k, v in neutral.items()}, controls_PASS=ok,
                          embedded_all_pairs_genus={'%s %s g%d' % k: v for k, v in sorted(gen.items())}, hits_genus_le_10=len(hits))))
    for r in hits:
        print('HIT', json.dumps(r))
    return ok


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'run':
        run(sys.argv[2].split(','), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], int(sys.argv[6]) if len(sys.argv) > 6 else None)
    elif cmd == 'rv':
        sys.exit(0 if rv_control(sys.argv[2]) else 1)
    elif cmd == 'gate':
        sys.exit(0 if gate(sys.argv[2:]) else 1)
