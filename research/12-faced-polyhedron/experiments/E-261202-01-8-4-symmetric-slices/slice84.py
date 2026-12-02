"""E-261202-01: S1 at (8, 4) on the C4 and free Klein-four map slices, and the known arrangements at E >= 42 (PLAN.md).

  slice84.py stagea [--check] [--workers W]
        Arm A stage A: the review's construction (c4_slice.py K4, its SHA-256 recorded) at genus 3 and 4 for both
        groups; every class by the census.py canonical code; genus 3 against an independent family filter of the
        E-261123-01 admissible list (own automorphisms from census.py codes) and its recorded statuses; genus 4 code for
        code against the review's class lists -> results/stageA/stagea.json; on PASS the formula records
        maps/slices.json and queue_slices.json (--check: compare them with the committed files instead of writing)
  slice84.py retry
        queue_retry.json: every TIMEOUT of the pass at 600 s
  slice84.py summary
        Coverage and statuses of the formula pass (results/slices/, a retry at 600 s replaces a TIMEOUT), the shards'
        pinned controls, every SAT with its bridge outcome and (V, E, F, chi), and arm B's records (armb.py) -> stdout

Formulas: the E-261123-01 plain sub-map formula (tranche.submap_formula, 9 elements, the code's orientation), kissat
seed 0, no proof, through run.sh (the E-261119-02 shard runner run_b.sh, 8 shards)."""
from collections import Counter
import importlib.util
import itertools
import json
from multiprocessing import Pool
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'experiments/E-261123-01-full-8-3-classification'))
import full83  # noqa: E402  (p6, tranche, stageb as B, symcensus as S, census on sys.path)

B, S, p6 = full83.B, full83.S, full83.p6
census = S.census
REVIEW = ROOT / 'reviews/strategy-review-2026-12-02-checks'
_spec = importlib.util.spec_from_file_location('c4_slice', REVIEW / 'c4_slice.py')
K = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(K)

F = 8
GROUPS = ('C4', 'V4')
EXPECTED = {('C4', 3): 38, ('V4', 3): 25, ('C4', 4): 112, ('V4', 4): 201}
GENUS3_SAT = {'C4': 2, 'V4': 1}
KNOWN_IN = {'C4': ['mizhaev', 'roest_vigh'], 'V4': ['roest_vigh']}
SHARDS, SOLVER_CAP, CHECKER_CAP = 8, 60, 360
TARGET_VEFC = [28, 42, 8, -6]
E83 = ROOT / 'experiments/E-261123-01-full-8-3-classification/results'


# ---------------------------------------------------------------- classes and automorphisms from census.py codes

def code_of(links):
    """The census.py canonical code (up to relabelling and reversal) of a map given by face links."""
    return [list(x) for x in census.from_links(links).canon()[0]]


def face_autos(code):
    """Every automorphism of the map with this canonical code, either sense, as (sense, face permutation): two roots
    with the minimal code give an automorphism dart by dart (own construction from census.py's TriMap.code)."""
    m = census.from_code(code)
    best, _, _, _, (r0, m0) = m.canon()
    _, base = m.code(r0, m0)
    out = set()
    for mirror in (False, True):
        for r in m.pos:
            c, order = m.code(r, mirror)
            if c != best:
                continue
            # a reversing correspondence (step = prv against nxt) sends the tail of a dart to the head of its image
            end = m.tail.__getitem__ if mirror == m0 else m.head
            perm = [None] * F
            for d, e in zip(base, order):
                assert perm[m.tail[d]] in (None, end(e)), 'dart correspondence is not a map automorphism'
                perm[m.tail[d]] = end(e)
            assert sorted(perm) == list(range(F))
            out.add((1 if mirror == m0 else -1, tuple(perm)))
    return sorted(out)


def cycle_type(p):
    seen, out = set(), []
    for i in range(F):
        n, j = 0, i
        while j not in seen:
            seen.add(j)
            j = p[j]
            n += 1
        if n:
            out.append(n)
    return tuple(sorted(out, reverse=True))


def in_family(perms, group):
    """C4: an element of face cycle type (4, 4); V4: two distinct commuting free involutions whose product is one."""
    if group == 'C4':
        return any(cycle_type(p) == (4, 4) for p in perms)
    inv = {p for p in perms if cycle_type(p) == (2, 2, 2, 2)}
    return any(p != q and tuple(p[q[i]] for i in range(F)) in inv for p in inv for q in inv)


def _prefilter(code):
    """Necessary for both families: every face-size class has a multiple of 4 faces (orbits of size 4)."""
    m = census.from_code(code)
    size = Counter(m.tail[d] for d in m.pos)
    return all(n % 4 == 0 for n in Counter(size.values()).values())


def _census_member(code):
    if not _prefilter(code):
        return None
    perms = {p for _, p in face_autos(code)}
    return [g for g in GROUPS if in_family(perms, g)]


def family_filter(codes, workers):
    with Pool(workers) as pool:
        flags = pool.map(_census_member, codes, chunksize=200)
    return {g: {text(c) for c, f in zip(codes, flags) if f and g in f} for g in GROUPS}


def text(code):
    """The code's JSON text as symcensus.known_8_3_codes writes it."""
    return json.dumps(code)


# ---------------------------------------------------------------- stage A

def genus3_statuses():
    """canonical SHA-256 -> status of every admissible (8, 3) class (E-261123-01: stage A of E-261117-04 or the pass)."""
    out = {h: s for h, (_, s) in full83.stage_a().items()}
    dirs = [d for d in (E83 / 'c0', E83 / 'c1', E83 / 'c2', E83 / 'retry') if d.exists()]
    for rec, r in full83.chunk_results(dirs).values():
        if rec.get('stage_a') is None:
            out[rec['canonical_sha256']] = r['status']
    return out


def construct(group, genus, workers):
    head, classes = K.construct(genus, group, workers)
    codes = {}
    for c, r in classes.items():
        codes.setdefault(text(code_of(r['links'])), []).append(c)
    head.update(census_codes=len(codes), one_code_per_class=all(len(v) == 1 for v in codes.values()))
    return head, set(codes)


def stagea(check=False, workers=8):
    known = {v: k for k, v in S.known_8_3_codes().items()}
    adm = full83.admissible()
    adm_codes = [r['code'] for r in adm]
    flt = family_filter(adm_codes, workers)
    st3 = genus3_statuses()
    report = dict(c4_slice_sha256=B.sha(REVIEW / 'c4_slice.py'), admissible_8_3=len(adm), checks={})
    ok = report['checks']
    slice4 = {}
    for g in GROUPS:
        h3, c3 = construct(g, 3, workers)
        h4, c4 = construct(g, 4, workers)
        rev = json.loads((REVIEW / f'{g}_classes_8_4.json').read_text())
        r4 = {text(code_of(links)) for links in rev}
        stat = Counter(st3.get(B.code_sha(json.loads(t)), 'MISSING') for t in c3)
        fam4 = Counter(tuple(_census_member(json.loads(t)) or ()) for t in c4)
        report[g] = dict(genus3=h3, genus4=h4, filter3=len(flt[g]), genus3_statuses=dict(stat),
                         known_inside=sorted(known[t] for t in c3 if t in known), review_lists=len(rev),
                         genus4_families=sorted([list(k), n] for k, n in fam4.items()))
        ok[f'{g}_genus3_count'] = len(c3) == EXPECTED[(g, 3)] == len(flt[g])
        ok[f'{g}_genus3_equals_filter'] = c3 == flt[g]
        ok[f'{g}_genus3_known'] = sorted(known[t] for t in c3 if t in known) == KNOWN_IN[g]
        ok[f'{g}_genus3_statuses'] = stat.get('SAT') == GENUS3_SAT[g] and stat['SAT'] + stat.get('UNSAT-SOLVER', 0) == len(c3)
        ok[f'{g}_genus4_count'] = len(c4) == EXPECTED[(g, 4)] == len(rev) == len(r4)
        ok[f'{g}_genus4_equals_review'] = c4 == r4
        ok[f'{g}_one_code_per_class'] = h3['one_code_per_class'] and h4['one_code_per_class']
        ok[f'{g}_genus4_in_family'] = all(g in k for k in fam4)
        for t in c4:
            slice4.setdefault(t, []).append(g)
    report['genus4_union'] = len(slice4)
    report['genus4_both'] = sum(len(v) == 2 for v in slice4.values())
    report['status'] = 'PASS' if all(ok.values()) else 'MISMATCH'
    out = HERE / 'results/stageA'
    out.mkdir(parents=True, exist_ok=True)
    (out / 'stagea.json').write_text(json.dumps(report, indent=1) + '\n')
    print(json.dumps(report, indent=1))
    if report['status'] == 'PASS':
        emit(slice4, check)
    return report


def records(slice4):
    recs = []
    for t, groups in slice4.items():
        code = json.loads(t)
        r = census.record(code, F, 4)
        assert r['admissible'] and B.code_sha(r['code']) == B.code_sha(code)
        autos = face_autos(code)
        recs.append(dict(config='SLICE_8_4', links=r['links'], canonical_sha256=B.code_sha(code), families=groups,
                         face_sizes=sorted((len(x) for x in r['links']), reverse=True), aut=len(autos),
                         aut_minus=sum(s == -1 for s, _ in autos), seed=0))
    return sorted(recs, key=lambda r: r['canonical_sha256'])


def queue(maps_file, recs, cap=SOLVER_CAP, label='formula pass'):
    c = dict(control_sha256=B.sha(p6.CONTROL), solver_cap=60, checker_cap=120)
    rows = [dict(index=f'control-rv8{neg}-s{s}', control=kind, **c)
            for neg, kind in [('', 'positive'), ('-neg', 'negative')] for s in range(SHARDS)]
    rows += [dict(index=i, seed=r['seed'], solver_cap=cap, checker_cap=CHECKER_CAP,
                  canonical_sha256=r['canonical_sha256']) for i, r in enumerate(recs)]
    return dict(target=f'E-261202-01 {label} {maps_file.stem}, kissat, no proof', target_check='all-pairs',
                case=[8, 4], maps_file=str(maps_file.relative_to(ROOT)), maps_sha256=B.sha(maps_file), shards=SHARDS,
                control_file=os.path.relpath(p6.CONTROL, B.RUNNER), lean_unsat=True, maps=rows)


def emit(slice4, check, name='slices', recs=None, cap=SOLVER_CAP, label='formula pass'):
    recs = records(slice4) if recs is None else recs
    path = HERE / 'maps' / f'{name}.json'
    full83.write(path, json.dumps(dict(note=f'E-261202-01 {label}: plain sub-map formula records, seed 0', maps=recs),
                                  separators=(',', ':')) + '\n', check)
    full83.write(HERE / f'queue_{name}.json', json.dumps(queue(path, recs, cap, label), indent=1) + '\n', check)
    print(json.dumps(dict(maps=name, records=len(recs), checked=check)))


def retry():
    """queue_retry.json: every TIMEOUT of the pass, cap 600 s (PLAN, follow-up tree)."""
    recs = json.loads((HERE / 'maps/slices.json').read_text())['maps']
    res = p6.results([HERE / 'results/slices'])
    todo = [dict(recs[i], origin=i) for i, r in sorted((k, v) for k, v in res.items() if isinstance(k, int))
            if r['status'] == 'TIMEOUT']
    if todo:
        emit(None, False, 'retry', todo, 600, 'retry at 600 s')
    print(json.dumps(dict(retry=len(todo))))


# ---------------------------------------------------------------- summary

def summary():
    recs = json.loads((HERE / 'maps/slices.json').read_text())['maps']
    res = {k: v for k, v in p6.results([HERE / 'results/slices']).items()}
    if (HERE / 'results/retry').exists():
        rq = json.loads((HERE / 'maps/retry.json').read_text())['maps']
        for k, v in p6.results([HERE / 'results/retry']).items():
            if isinstance(k, int):
                res[rq[k]['origin']] = v
            else:
                res[k] = v
    units = {i: res.get(i) for i in range(len(recs))}
    ctrl = {k: r['status'] for k, r in res.items() if not isinstance(k, int)}
    sat = [dict(index=i, sha=recs[i]['canonical_sha256'][:12], families=recs[i]['families'],
                realized=p6.realized(r), status_note=r.get('status_note'),
                V_E_F_chi=p6.vefc(r) if p6.realized(r) else None,
                success=p6.realized(r) and p6.vefc(r) == TARGET_VEFC)
           for i, r in units.items() if r and r['status'] == 'SAT']
    per = {g: dict(Counter(r['status'] if r else 'MISSING' for i, r in units.items() if g in recs[i]['families']))
           for g in GROUPS}
    arm = [json.loads(line) for p in sorted((HERE / 'results/armB').glob('armb_E*.jsonl'))
           for line in p.read_text().splitlines()]
    out = dict(records=len(recs), covered=sum(r is not None for r in units.values()),
               statuses=dict(Counter(r['status'] for r in units.values() if r)), per_family=per, sat=sat,
               controls=len(ctrl), controls_pass=bool(ctrl) and all(
                   s == ('SAT' if '-neg' not in k else 'UNSAT-SOLVER') for k, s in ctrl.items()),
               solver_seconds=dict(total=round(sum(r['seconds'] for r in units.values() if r), 1),
                                   max=round(max((r['seconds'] for r in units.values() if r), default=0), 2)),
               arm_b=[{k: r[k] for k in ('unit', 'edges_min', 'verdict', 'V_E_F_chi', 'wall_seconds')} for r in arm])
    print(json.dumps(out, indent=1))
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['stagea']:
        w = int(a[a.index('--workers') + 1]) if '--workers' in a else 8
        sys.exit(0 if stagea('--check' in a, w)['status'] == 'PASS' else 3)
    elif a[:1] == ['retry']:
        retry()
    elif a[:1] == ['summary']:
        summary()
    else:
        sys.exit(__doc__)
