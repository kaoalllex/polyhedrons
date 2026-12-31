"""One command for the project's evidence base: positive controls, saved witnesses, negative controls,
certificates. Run it before claiming anything and in CI (.github/workflows/verify.yml).

Usage: python3 verify_all.py [--quick]     (--quick skips the 94-record archive re-check)
Exit status 0 iff every check gives its expected outcome."""
import glob
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
CODE = os.path.join(ROOT, 'code')
sys.path.insert(0, HERE)
from verify_candidate import passes, verify_file  # noqa: E402


def run(args, cwd, needle):
    p = subprocess.run([sys.executable] + args, cwd=cwd, capture_output=True, text=True)
    out = p.stdout + p.stderr
    ok = needle(out) if callable(needle) else needle in out
    return p.returncode == 0 and ok, (out.strip().splitlines() or [''])[-1][:110]


def files(expect, *paths, min_genus=None, genus=None):
    reps = [r for p in paths for r in verify_file(os.path.join(ROOT, p), min_genus=min_genus)]
    got = [r['EMBEDDED'] for r in reps]
    gs = sorted({(2 - r['V_E_F_chi'][3]) // 2 for r in reps if 'V_E_F_chi' in r})
    ok = bool(got) and all(g == expect for g in got) and (genus is None or gs == [genus])
    return ok, '%d record(s), EMBEDDED %s, genus %s' % (len(got), sorted(set(got)), gs)


def near_misses():
    """Embedded solids in which a few pairs of faces share no edge: genus and the number of adjacent pairs."""
    out, ok = [], True
    for path, genus, pairs in (('reviews/2026-12-27-day/fifteen-103-of-105.json', 17, 103), ('reviews/2026-12-27-day/twelve-62-of-66.json', 6, 62),
                               ('experiments/E-261227-04-fifteen-from-eleven/results/near/15-faces-103-of-105.json', 17, 103),
                               *(('witnesses/near_15_genus17_103pairs_%s.json' % x, 17, 103) for x in 'abc'),
                               ('witnesses/near_12_genus6_62pairs.json', 6, 62), ('witnesses/near_12_genus6_62pairs_open.json', 6, 62)):
        good, text = files(True, path, genus=genus)
        with open(os.path.join(ROOT, path), encoding='utf-8') as f:
            recs = json.load(f)
        got = {len({frozenset((int(x), y)) for x, ring in r['links'].items() for y in ring}) for r in (recs if isinstance(recs, list) else [recs])}
        ok = ok and good and got == {pairs}
        out.append('%s, %s pairs adjacent' % (text, sorted(got)))
    return ok, '; '.join(out)


def near_15_planes():
    """15 planes, every two share an edge of an embedded surface; two planes carry two faces each."""
    from check_pieces import check
    got = check(os.path.join(ROOT, 'witnesses', 'near_15_planes_105pairs.json'))
    want = {'EMBEDDED': True, 'planes': 15, 'V_E_F': (98, 147, 17), 'genus': 17, 'adjacent_pairs': 105, 'pairs': 105, 'planes_with_several_faces': [4, 5]}
    return got == want, 'V, E, F %s, genus %d, %d of %d pairs of planes adjacent' % (got['V_E_F'], got['genus'], got['adjacent_pairs'], got['pairs'])


def english_only():
    """Repository files are in English: no Cyrillic in any tracked text file."""
    top = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    tracked = subprocess.run(['git', 'ls-files', '-z'], cwd=top, capture_output=True, text=True).stdout.split('\0')
    bad = []
    for f in filter(None, tracked):
        try:
            text = open(os.path.join(top, f), encoding='utf-8').read()
        except (UnicodeDecodeError, OSError):
            continue
        if re.search('[\u0400-\u04ff]', text):
            bad.append(f)
    return not bad, '%d tracked file(s) with Cyrillic%s' % (len(bad), (': ' + ', '.join(bad[:3])) if bad else '')


def lutz_import_reproduces():
    """E-261110-02: re-import Lutz's untrusted list (parsed, never executed) and compare with the committed map file."""
    import tempfile
    exp = os.path.join(ROOT, 'experiments', 'E-261110-02-face-minimal-10-3-decision')
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, 'maps_10_3.json')
        ok, msg = run(['-I', os.path.join(CODE, 'lutz_import.py'),
                       os.path.join(ROOT, 'literature', 'lutz-manifold-page', 'manifolds_lex_d2_n10_o1_g3.txt'),
                       '10', '3', '20', out], ROOT, '20 maps, pairwise non-isomorphic')
        same = ok and open(out, 'rb').read() == open(os.path.join(exp, 'maps', 'maps_10_3.json'), 'rb').read()
    queues = run(['make_queue.py', '--check'], exp, 'queue.json sha256')
    rung = run(['make_queue.py', '--check'], os.path.join(ROOT, 'experiments', 'E-261113-02-s6-10-2-calibration-rung'),
               'seeded_formulas.json sha256')  # E-261113-02: the (10, 2) list re-imported, 50 maps redrawn
    return same and queues[0] and rung[0], '%s; identical %s; %s; E-261113-02 %s' % (msg, same, queues[1], rung[0])


def s6_10_2_controls():
    """Every committed control (witnesses and variants) passes --target S6 and the independent rational checker."""
    paths = sorted(glob.glob('s6_10_2_controls/**/*.json', root_dir=os.path.join(ROOT, 'witnesses'), recursive=True))
    reps = [r for p in paths for r in verify_file(os.path.join(ROOT, 'witnesses', p), target='S6')]
    s6 = len(reps) == 16 and all(r['PASS'] for r in reps)
    independent, _ = run(['verify_s6_10_2.py'] + paths, os.path.join(ROOT, 'witnesses'),
                         lambda out: out.count('"verdict": "ACCEPT"') == 16)
    return s6 and independent, '%d file(s), S6 PASS %d, independent ACCEPT %s' % (
        len(paths), sum(r['PASS'] for r in reps), independent)


def s0_rejects_roest_vigh():
    """The strict target must reject an embedded all-pairs object with doubled adjacencies."""
    sys.path.insert(0, CODE)
    from control_rost_vigh import build
    from verify_candidate import _verify
    H, links = build()
    rep = _verify({'planes': H, 'links': links})
    s1, s0, s5 = passes(rep, 'all-pairs'), passes(rep, 'S0'), passes(rep, 'S5')
    return s1 and not s0 and not s5, 'Roest-Vigh: all-pairs %s, S0 %s, S5 %s (8 faces at genus 3, maximum 9)' % (s1, s0, s5)


GL = 'experiments/E-261030-03-genus-ladder-type0-genus3/results/'
G4 = 'experiments/E-261030-04-type0-genus4-attempts/results/'
SF = 'experiments/E-261030-02-solid-first-exact-inner-n12/results/'
def external_s1_g11():
    """fransys-code P1/P2 (CC BY 4.0, pinned commit): conversion reproduces, --all-pairs PASS with (64, 96, 12, -20)."""
    E = 'experiments/E-261209-01-genus-reduction-patches'
    ok, msg = run([os.path.join(ROOT, E, 'import_p1p2.py'), '--check'], ROOT, 'import reproduces')
    reps = [r for n in ('P1', 'P2')
            for r in verify_file(os.path.join(ROOT, 'witnesses/external_s1_g11', n + '.json'), target='all-pairs')]
    good = len(reps) == 2 and all(r['PASS'] and tuple(r['V_E_F_chi']) == (64, 96, 12, -20) for r in reps)
    return ok and good, '%s; %d record(s), all-pairs PASS %s' % (msg, len(reps), [r['PASS'] for r in reps])


def s1_own(name, VEF, polished=True):
    """Own S1 object (all faces pairwise adjacent) and its polished copy, if any, with the same map: links by --all-pairs, cells by an independent checker."""
    names = [name + '.json'] + [name + '_polished.json'] * polished
    reps = [r for f in names for r in verify_file(os.path.join(ROOT, 'witnesses', f), target='all-pairs')]
    links = [json.load(open(os.path.join(ROOT, 'witnesses', f)))['links'] for f in names]
    cells = [run(['verify_s1_cells.py', f], os.path.join(ROOT, 'witnesses'), 'OK faces %d V E F %s' % (VEF[2], VEF)) for f in names]
    ok = len(reps) == len(names) and all(r['PASS'] and tuple(r['V_E_F_chi'][:3]) == VEF for r in reps) and links[0] == links[-1]
    return ok and all(c for c, _ in cells), 'all-pairs PASS %s; cells: %s; polished copy: %s' % ([r['PASS'] for r in reps], cells[0][1], 'same map' if polished else 'none')


def s1_sixteen_new():
    """13 solids with 16 pairwise adjacent faces from the night of 2026-12-28, each with another face map."""
    sys.path.insert(0, os.path.join(ROOT, 'reviews', '2026-12-22-joint-annealing'))
    from classify import canon
    name = os.path.join(ROOT, 'experiments', 'E-261227-04-fifteen-from-eleven', 'results', 'solids', '16-faces.json')
    reps = verify_file(name, target='all-pairs')
    maps = {repr(canon([d['links'][str(i)] for i in range(16)])) for d in json.load(open(name))}
    ok = len(reps) == len(maps) == 13 and all(r['PASS'] and tuple(r['V_E_F_chi']) == (112, 168, 16, -40) for r in reps)
    return ok, '%d solids, all-pairs PASS %d, face maps %d' % (len(reps), sum(r['PASS'] for r in reps), len(maps))


def s1_sixteen_walk():
    """More solids with 16 pairwise adjacent faces, 240 reached by walks from those 13, 31 with codes that the strategy review foretold; no face map twice."""
    from multiprocessing import Pool

    from verify_candidate import _verify
    sys.path.insert(0, os.path.join(ROOT, 'reviews', '2026-12-22-joint-annealing'))
    from classify import canon
    folder = os.path.join(ROOT, 'experiments', 'E-261227-04-fifteen-from-eleven', 'results', 'solids')
    codes = os.path.join(ROOT, 'reviews', 'strategy-review-2026-12-28-checks', '16-faces-three-codes.json')
    first, walk, foretold = (json.load(open(f)) for f in (os.path.join(folder, '16-faces.json'), os.path.join(folder, '16-faces-walk.json'), codes))
    more = walk + foretold
    with Pool(min(8, os.cpu_count())) as pool:
        reps = pool.map(_verify, more)
        maps = {repr(m) for m in pool.map(canon, [[d['links'][str(i)] for i in range(16)] for d in first + more])}
    good = sum(passes(r, 'all-pairs') and tuple(r['V_E_F_chi']) == (112, 168, 16, -40) for r in reps)
    return good == len(more) == 271 and len(maps) == len(first) + len(more), '%d solids, all-pairs PASS %d, face maps with the first 13: %d' % (len(more), good, len(maps))


def s1_no_core():
    """A solid with 12 faces that is not built around a tetrahedron of its planes (reviews/2026-12-27-outer-shape)."""
    sys.path.insert(0, os.path.join(ROOT, 'reviews', '2026-12-27-outer-shape'))
    from shape import cores
    ok, msg = s1_own('s1_12_genus10_no_core', (60, 90, 12), polished=False)
    found = [len(cores(12, set(json.load(open(os.path.join(ROOT, 'witnesses', f)))['cells']))) for f in ('s1_12_genus10_no_core.json', 's1_12_genus10.json')]
    return ok and found == [0, 1], '%s; cores %s (control: 1)' % (msg, found)


def s1_rule():
    """E-261222-04: the rule for every even number of faces. All sizes with 8 to 14 faces from the cells, the lists of PROOF.md, and two sizes with 20 and 24 faces."""
    E = os.path.join(ROOT, 'experiments', 'E-261222-04-the-rule')
    runs = [run(['rule.py', 'battery', '14'], E, 'sizes 31 faces 8 to 14 failed 0'), run(['proof_check.py', '14'], E, 'all lists agree'),
            run(['proof_check.py', '2,4,6,8', '100', '1000'], E, 'all lists agree'), run(['proof_check.py', '6,6,6,6'], E, 'all lists agree'),
            run(['local_check.py'], E, 'none diagonal')]
    return all(r[0] for r in runs), '; '.join(r[1] for r in runs[:2])


def planted_controls_s1_g11():
    """E-261209-01: planted P1/P2 accepted at 4 and 5 edge runs per pair, rejected at 3."""
    return run(['controls.py'], os.path.join(ROOT, 'experiments', 'E-261209-01-genus-reduction-patches'), 'controls PASS')


CHECKS = [
    ('repository: English only (no Cyrillic in tracked files)', english_only),
    ('research graph: ideas, hypotheses, experiments; links resolve; map/graph.json in sync',
     lambda: run(['trace.py', '--check'], HERE, 'in sync; ')),
    ('combinatorics: 59 types, independent checker + relabelling selftest',
     lambda: run(['check_triangulations.py', '../data/k12_triangulations.json', '--selftest'], CODE,
                 'OK: selftest')),
    ('combinatorics: S5 census, saved maps, sampler and K12 controls, C3 cross-check',
     lambda: run(['test_census.py'], os.path.join(ROOT, 'experiments', 'E-261103-01-s5-map-census'),
                 lambda out: '\nOK' in out)),
    ('combinatorics: Cayley census (8,3)/(9,4), K7/K12/Roest-Vigh controls, saved maps reproduce',
     lambda: run(['test_cayley.py'], os.path.join(ROOT, 'experiments', 'E-261117-01-cayley-census-9-4'),
                 lambda out: '\nOK' in out and 'skipped=' not in out)),
    ('combinatorics: Cayley census (9,7), rho_dfs vs brute, K7/K12 controls, saved counts',
     lambda: run(['test_cayley7.py'], os.path.join(ROOT, 'experiments', 'E-261119-03-cayley-nine-faces-genus-7'),
                 lambda out: '\nOK' in out and 'skipped=' not in out)),
    ('moved chart: Szilassi plane-only C2 control chain, gauge check, saved C2 / asym rung hits',
     lambda: run(['test_n2.py'], os.path.join(ROOT, 'experiments', 'E-261117-02-moved-chart-plane-symmetry'),
                 lambda out: '\nOK' in out and 'skipped=' not in out)),
    ('census-free P3 v2: pinch, ends, annulus, disk + annulus, Roest-Vigh face cycles',
     lambda: run(['test_p3.py'], os.path.join(ROOT, 'experiments', 'E-261116-07-census-free-s1-ladder'),
                 lambda out: '\nOK' in out and 'skipped=' not in out)),
    ('P3 guarded label breaking: lex chain, check B, encoding = predicate, relabelling, ALLOWED symmetry, end bits',
     lambda: run(['test_p3lb.py'], os.path.join(ROOT, 'experiments', 'E-261123-02-p3-guarded-label-breaking'),
                 lambda out: '\nOK' in out and 'skipped=' not in out)),
    ('P3-sym: orbit counts, forced zeros, normal forms, Roest-Vigh pinned under D2',
     lambda: run(['test_p3sym.py'], os.path.join(ROOT, 'experiments', 'E-261118-02-equivariant-census-free-formula'),
                 lambda out: '\nOK' in out and 'skipped=' not in out)),
    ('P3-sym map blocking: free-C2 normaliser, run predicate = decode, pinned blocking, same ends other pairing',
     lambda: run(['test_ladder.py'], os.path.join(ROOT, 'experiments', 'E-261119-01-p3sym-power-ladder'),
                 lambda out: '\nOK' in out and 'skipped=' not in out)),
    ('symmetric census: normalisers, 18 C3 demand classes, (7, 1) Szilassi and free-C2 (8, 2) exact, action check',
     lambda: run(['test_symcensus.py'], os.path.join(ROOT, 'experiments', 'E-261119-02-symmetric-nine-face-census'),
                 lambda out: '\nOK' in out and 'skipped=' not in out)),
    ('(11, 5) plane-only probe: 20 Aut+ = 2 involutions recomputed, draw and queues reproduce, gate selftest',
     lambda: run(['make_queue.py', '--check'], os.path.join(ROOT, 'experiments', 'E-261118-03-s5-11-5-plane-only-price-probe'),
                 'drawn [3634, 4096]') if run(['summary.py', '--selftest'], os.path.join(
                     ROOT, 'experiments', 'E-261118-03-s5-11-5-plane-only-price-probe'), 'selftest OK')[0]
     else (False, 'E-261118-03 summary selftest failed')),
    ('OM-SAT: multiple adjacencies, pinned controls, saved evidence and S0 regression',
     lambda: run(['test_encoder.py'], os.path.join(ROOT, 'experiments', 'E-261103-02-s5-omsat-multi-adjacency-encoder'),
                 lambda out: '\nOK' in out and 'skipped=' not in out)),
    ('OM-SAT: S5 (8,2)/(9,3) saved formulas, proofs and controls',
     lambda: run(['test_pilot.py', 'EvidenceTests'], os.path.join(ROOT, 'experiments', 'E-261103-03-s5-exact-decision-8-2-9-3'),
                 lambda out: '\nOK' in out)),
    ('OM-SAT: bounded S5 coverage scheduling, resume and process cleanup',
     lambda: run(['test_tranche.py'], os.path.join(ROOT, 'experiments', 'E-261103-03-s5-exact-decision-8-2-9-3'),
                 lambda out: '\nOK' in out)),
    ('solid-first: multirun disk model, known controls, random D2 recovery, independent checker',
     lambda: run(['test_pilot.py'], os.path.join(ROOT, 'experiments', 'E-261103-05-s5-symmetric-solid-first'),
                 lambda out: '\nOK' in out and 'skipped=' not in out)),
    ('ninth-plane Stage A: frozen cell list, lower-bound model, budget and runner branches',
     lambda: run(['test_stage_a.py'], os.path.join(ROOT, 'experiments', 'E-261112-01-ninth-plane-stage-a'),
                 lambda out: '\nOK' in out and 'skipped=' not in out)),
    ('Lemma 5.1 on perturbed Szilassi planes (n = 7, 0 mismatches)',
     lambda: run(['test_szilassi.py'], HERE, lambda out: re.findall(r"'trials': \d+", out) and not re.search(
         r"'zero_viol_NOT_embedded': [1-9]|'pos_viol_but_embedded': [1-9]", out))),
    ('positive control: Roest-Vigh 8 faces, doubled adjacencies, Gauss degree -2',
     lambda: run(['control_rost_vigh.py'], CODE, 'own degree -2 target -2')),
    ('positive control: Szilassi found without a map (solid-first)',
     lambda: files(True, 'experiments/E-261029-20-solid-first-n7/results/szilassi_found_without_map.json')),
    ('witness: type-0 genus-3 extendable realizations (5 files)',
     lambda: files(True, *[GL + 'type0_genus3_extendable%s.json' % s for s in ('', '_b', '_c', '_d', '_polished')],
                   genus=3)),
    ('witness: solid-first genus-3 (other map)',
     lambda: files(True, SF + 'genus3_12faces_48pairs.json',
                   SF + 'genus3_12faces_48pairs_polished.json', genus=3)),
    ('witness: solid-first genus-2',
     lambda: files(True, SF + 'genus2_12faces_42pairs.json', genus=2)),
    ('near misses, not S1: 15 faces with 103 of 105 pairs, 12 faces and 6 holes with 62 of 66',
     near_misses),
    ('near miss, not S1: 15 planes, all 105 pairs adjacent, two planes with two faces each', near_15_planes),
    ('witness: S6 (10,2), embedded and independent rational geometry/topology check',
     lambda: (lambda embedded, independent: (embedded[0] and independent[0], independent[1]))(
         files(True, 'witnesses/s6_10_2.json', genus=2),
         run(['verify_s6_10_2.py', 's6_10_2.json'], os.path.join(ROOT, 'witnesses'), '"verdict": "ACCEPT"'))),
    ('witness: S6 (10,2) polished (site copy), embedded and independent rational check',
     lambda: (lambda embedded, independent: (embedded[0] and independent[0], independent[1]))(
         files(True, 'witnesses/s6_10_2_polished.json', genus=2),
         run(['verify_s6_10_2.py', 's6_10_2_polished.json'], os.path.join(ROOT, 'witnesses'), '"verdict": "ACCEPT"'))),
    ('witness: 16 S6 (10,2) controls of E-261113-02 (13 maps), --target S6 and independent rational check',
     s6_10_2_controls),
    ('witness: external genus-11 S1 solids P1, P2 (fransys-code, CC BY 4.0), conversion and --all-pairs',
     external_s1_g11),
    ('witness: S1 with 11 pairwise adjacent faces, genus 8, --all-pairs and independent check from cells',
     lambda: s1_own('s1_11_genus8', (50, 75, 11))),
    ('witness: S1 with 16 pairwise adjacent faces, genus 21, --all-pairs and independent check from cells',
     lambda: s1_own('s1_16_genus21', (112, 168, 16))),
    ('witness: S1 with 16 pairwise adjacent faces, genus 21, a thicker solid (rule 2, 6, 2, 6), --all-pairs and independent check from cells',
     lambda: s1_own('s1_16_genus21_rule_polished', (112, 168, 16), polished=False)),
    ('witness: S1 with 24 pairwise adjacent faces, genus 55, --all-pairs and independent check from cells',
     lambda: s1_own('s1_24_genus55', (264, 396, 24), polished=False)),
    ('witness: S1 with 10 pairwise adjacent faces, genus 6 (rule 4, 2, 2, 2), --all-pairs and independent check from cells',
     lambda: s1_own('s1_10_genus6', (40, 60, 10))),
    ('witness: S1 with 10 pairwise adjacent faces, genus 6, a more compact solid on planes in the same position, --all-pairs and independent check from cells',
     lambda: s1_own('s1_10_genus6_compact', (40, 60, 10), polished=False)),
    ('witness: S1 with 12 pairwise adjacent faces, genus 10 (rule 4, 2, 4, 2), --all-pairs and independent check from cells',
     lambda: s1_own('s1_12_genus10', (60, 90, 12))),
    ('witness: S1 with 12 pairwise adjacent faces, genus 8, --all-pairs and independent check from cells',
     lambda: s1_own('s1_12_genus8', (52, 78, 12))),
    ('witness: S1 with 12 pairwise adjacent faces, genus 10, without a core tetrahedron, both checks and no core',
     s1_no_core),
    ('witness: S1 with 14 pairwise adjacent faces, genus 15 (rule 6, 2, 4, 2), --all-pairs and independent check from cells',
     lambda: s1_own('s1_14_genus15', (84, 126, 14))),
    ('witness: S1 with 14 pairwise adjacent faces, genus 13, --all-pairs and independent check from cells',
     lambda: s1_own('s1_14_genus13', (76, 114, 14))),
    ('witness: S1 with 16 pairwise adjacent faces, genus 19, --all-pairs and independent check from cells',
     lambda: s1_own('s1_16_genus19', (104, 156, 16))),
    ('witness: S1 with 20 pairwise adjacent faces, genus 34, --all-pairs and independent check from cells',
     lambda: s1_own('s1_20_genus34', (172, 258, 20))),
    ('witness: S1 with 18 pairwise adjacent faces, genus 25, --all-pairs and independent check from cells',
     lambda: s1_own('s1_18_genus25', (132, 198, 18))),
    ('witness: S1 with 16 pairwise adjacent faces, genus 17, --all-pairs and independent check from cells',
     lambda: s1_own('s1_16_genus17', (96, 144, 16))),
    ('S1 with 16 pairwise adjacent faces, genus 21: 13 solids with 13 more face maps (E-261227-04), --all-pairs',
     s1_sixteen_new),
    ('witness: S1 with 16 pairwise adjacent faces, genus 21, second kind, --all-pairs and independent check from cells',
     lambda: s1_own('s1_16_genus21_second_kind', (112, 168, 16), polished=False)),
    ('witness: S1 with 32 pairwise adjacent faces, genus 105, --all-pairs and independent check from cells',
     lambda: s1_own('s1_32_genus105', (480, 720, 32), polished=False)),
    ('archive: S1 with 16 pairwise adjacent faces, genus 21: 271 more face maps, walks from those 13 (E-261227-04) and three foretold codes, --all-pairs',
     s1_sixteen_walk),
    ('rule: S1 for every even number of faces >= 8 (E-261222-04), sizes with 8 to 14, 20 and 24 faces',
     s1_rule),
    ('external checker (fransys-code): our S1 solids accepted, broken copies rejected; same verdicts on 8-face solids',
     lambda: run(['test_external_checker.py'], HERE, lambda out: out.startswith('OK: ') and ', 0 different' in out)),
    ('controls: planted P1/P2 accepted at 4 and 5 runs per pair, rejected at 3 (E-261209-01)',
     planted_controls_s1_g11),
    ('negative control: --target S0 and S5 reject Roest-Vigh (doubled adjacencies; not maximal)', s0_rejects_roest_vigh),
    ('positive control: --target S5 accepts Szilassi (7 faces, genus 1, maximal)',
     lambda: (lambda r: (all(x['PASS'] for x in r), '%d record(s), S5 PASS %s' % (len(r), [x['PASS'] for x in r])))(
         verify_file(os.path.join(ROOT, 'experiments/E-261029-20-solid-first-n7/results/szilassi_found_without_map.json'), target='S5'))),
    ('controls: --target S6 accepts the (10,2) witness and Szilassi, rejects the 12-face genus-3 witness',
     lambda: (lambda r: (r == [True, True, False], 'S6 PASS %s' % r))(
         [verify_file(os.path.join(ROOT, p), target='S6')[0]['PASS'] for p in
          ('witnesses/s6_10_2.json', 'experiments/E-261029-20-solid-first-n7/results/szilassi_found_without_map.json',
           GL + 'type0_genus3_extendable.json')])),
    ('E-261110-02 / E-261113-02 inputs: the Lutz imports reproduce the map files; queues match make_queue.py',
     lutz_import_reproduces),
    ('site: lab models in index.html = exactly re-verified witnesses/witnesses.json',
     lambda: run(['export_site.py', '--check'], os.path.join(ROOT, 'witnesses'), 'in sync')),
    ('negative control: genus-4 attempts are NOT embedded',
     lambda: files(False, G4 + 'type0_genus4_attempt_4viol.json', G4 + 'type0_genus4_attempt_degenerate.json')),
    ('certificate: type-0 handle completion genus 3 -> 6 (combinatorial)',
     lambda: run(['verify.py', 'certificate.json', '--source', '../../../' + GL + 'type0_genus3_extendable.json',
                  '--catalog', '../../../data/k12_triangulations.json'],
                 os.path.join(HERE, 'certificates', 'type0_handle_completion'), 'PASS')),
    ('certificate: three biquadratic final polynomials (k-face SAT models of types 0, 53, 57), independent checker',
     lambda: run(['-I', 'verify.py', 'certificates.json', '--selftest'], os.path.join(HERE, 'certificates', 'final_polynomial'), 'ALL PASS')),
    ('archive: every genus-3 realization (nights 3-5)',
     lambda: files(True, 'experiments/E-261030-10-realization-archive-climb/results/arch/archive.json', min_genus=3, genus=3)),
]


def main():
    quick = '--quick' in sys.argv
    fails = 0
    for name, fn in CHECKS:
        if quick and name.startswith('archive'):
            print('SKIP  %s' % name)
            continue
        t = time.time()
        try:
            ok, detail = fn()
        except Exception as e:  # a crashing check is a failed check, never a silent pass
            ok, detail = False, '%s: %s' % (type(e).__name__, e)
        fails += not ok
        print('%s  %-72s %5.1fs  %s' % ('PASS' if ok else 'FAIL', name, time.time() - t, detail), flush=True)
    print('ALL PASS' if not fails else '%d FAILED' % fails)
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
