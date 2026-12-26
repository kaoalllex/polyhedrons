"""Our exact verifier against a checker by another author (fransys-code, see literature/fransys-eight-face-polyhedra/ATTRIBUTION.md).

1. That checker accepts our solids with 10, 11, 12, 14, 16 and 24 faces and P1, P2, and rejects copies of them with one plane moved or two
   vertices of a face swapped.
2. Our verifier accepts all 1325 solids with 8 faces of that author, each with the stated genus.
3. Both give the same verdict on copies of these solids with moved planes.

Usage: python3 test_external_checker.py [COPIES]     (moved copies per solid, default 1)"""
import copy
import hashlib
import importlib.util
import json
import os
import random
import subprocess
import sys
import tempfile
from collections import Counter
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
FOLDER = os.path.join(ROOT, 'literature', 'fransys-eight-face-polyhedra')
CONVERTER = os.path.join(ROOT, 'reviews', '2026-12-22-joint-annealing', 'to_fransys.py')
sys.path.insert(0, HERE)
from verify_candidate import _verify  # noqa: E402

# Third-party code: only the version that was read is ever executed.
SHA256 = '0bd02e3a7eefb71377607f39a9d07ec8bb6bfb0fdf96a90df8805ea7226c901c'
with open(os.path.join(FOLDER, 'verify.py'), 'rb') as f:
    assert hashlib.sha256(f.read()).hexdigest() == SHA256, 'verify.py is not the version that was read'
spec = importlib.util.spec_from_file_location('external_checker', os.path.join(FOLDER, 'verify.py'))
external = importlib.util.module_from_spec(spec)
spec.loader.exec_module(external)
external.canonical_map = lambda faces: None  # slow, and not part of the verdict

# witness -> vertices, edges, genus; every two faces share an edge
OWN = {'s1_11_genus8': (50, 75, 8), 's1_11_genus8_polished': (50, 75, 8), 's1_16_genus21': (112, 168, 21),
       's1_16_genus21_polished': (112, 168, 21), 's1_24_genus55': (264, 396, 55),
       's1_10_genus6': (40, 60, 6), 's1_10_genus6_polished': (40, 60, 6), 's1_12_genus8': (52, 78, 8), 's1_12_genus8_polished': (52, 78, 8), 's1_12_genus10': (60, 90, 10), 's1_12_genus10_polished': (60, 90, 10),
       's1_14_genus15': (84, 126, 15), 's1_14_genus15_polished': (84, 126, 15),
       's1_16_genus21_rule_polished': (112, 168, 21), 's1_10_genus6_compact': (40, 60, 6),
       'external_s1_g11/P1': (64, 96, 11), 'external_s1_g11/P2': (64, 96, 11)}


def external_verdict(solid):
    """What the external checker finds, or None if it rejects the solid."""
    try:
        return external.check(solid)
    except external.Invalid:
        return None


def own_genus(solid):
    """Genus of a solid given in the external format, or None if our verifier rejects it."""
    at_edge = {}
    for face, cycle in enumerate(solid['faces']):
        for v, w in zip(cycle, cycle[1:] + cycle[:1]):
            at_edge.setdefault(frozenset((v, w)), []).append(face)
    links = {str(face): [next(g for g in at_edge[frozenset((v, w))] if g != face) for v, w in zip(cycle, cycle[1:] + cycle[:1])]
             for face, cycle in enumerate(solid['faces'])}
    try:
        report = _verify({'planes': [[a, b, c, -d] for a, b, c, d in solid['planes']], 'links': links})
    except AssertionError as error:  # our verifier stops when the three planes of a vertex have no common point
        assert 'general position' in str(error)
        return None
    return (2 - report['V_E_F_chi'][3]) // 2 if report['EMBEDDED'] else None


def own_solids():
    for name, (V, E, genus) in OWN.items():
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, 'solid.json')
            subprocess.run([sys.executable, CONVERTER, os.path.join(ROOT, 'witnesses', name + '.json'), out], check=True, stdout=subprocess.DEVNULL)
            with open(out) as f:
                solid = json.load(f)
        found, F = external_verdict(solid), len(solid['planes'])
        assert found and (found['V'], found['E'], found['F'], found['genus']) == (V, E, F, genus), name
        assert found['pairs_sharing_edges'] == F * (F - 1) // 2, name
        moved, swapped = copy.deepcopy(solid), copy.deepcopy(solid)
        moved['planes'][2] = [str(3 * external.Fr(x)) for x in moved['planes'][2][:3]] + [moved['planes'][2][3]]
        swapped['faces'][3][1], swapped['faces'][3][4] = swapped['faces'][3][4], swapped['faces'][3][1]
        assert external_verdict(moved) is None and external_verdict(swapped) is None, 'broken copy accepted: ' + name


def compare(job):
    """Verdicts of both programs on a solid (copy 0) or on a copy with one, two or all planes moved a little or a lot."""
    solid, number = job
    if number:
        rng = random.Random('%s %d' % (solid['key'], number))
        size, planes = rng.choice((.02, .1, .4, 1.5)), [[1000 * x for x in p] for p in solid['planes']]
        for p in rng.sample(planes, rng.choice((1, 1, 2, 8))):
            p[:] = [x + round(rng.uniform(-size, size) * (abs(x) + 1000)) for x in p]
        corners = {}
        for face, cycle in enumerate(solid['faces']):
            for v in cycle:
                corners.setdefault(v, []).append(face)
        solid = {'planes': planes, 'faces': solid['faces'], 'tri': [corners[v] for v in sorted(corners)], 'genus': solid['genus']}
    found = external_verdict(solid)
    return number > 0, found and found['genus'] == solid['genus'], own_genus(solid) == solid['genus']


def main():
    copies = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    own_solids()
    solids = [json.loads(line) for genus in (0, 1, 2) for line in open(os.path.join(FOLDER, 'octahedra_genus%d.jsonl' % genus))]
    assert len(solids) == 1325 and len({s['key'] for s in solids}) == 1325
    with Pool(min(8, os.cpu_count())) as pool:
        verdicts = Counter((moved, bool(theirs), ours) for moved, theirs, ours in
                           pool.map(compare, [(s, k) for s in solids for k in range(copies + 1)], chunksize=16))
    accepted, rejected = verdicts[True, True, True], verdicts[True, False, False]
    assert verdicts[False, True, True] == 1325, verdicts
    assert accepted + rejected == 1325 * copies and min(accepted, rejected) > 100, verdicts
    print('OK: %d solids of this project and P1, P2 accepted, broken copies rejected; 1325 solids with 8 faces accepted by both; '
          'moved copies: %d accepted and %d rejected by both, 0 different' % (len(OWN) - 2, accepted, rejected))


if __name__ == '__main__':
    main()
