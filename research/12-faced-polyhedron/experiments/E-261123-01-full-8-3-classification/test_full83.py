"""Unit tests of full83.py (PLAN.md), run before compute: python3 -m unittest test_full83"""
from collections import Counter
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import full83 as F


class Full83Tests(unittest.TestCase):
    def test_truncated_fixtures_pass_the_bare_verifier(self):
        for name, (cut, link8) in F.CUTS.items():
            planes, links = F.truncate(*F.source(name), cut, link8)
            self.assertEqual(F.pair_counts(links), F.STEP0_PAIRS)
            self.assertEqual(Counter(map(len, links)), Counter({9: 5, 10: 3, 3: 1}))
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / 'f.json'
                path.write_text(json.dumps(dict(planes=planes, links={str(i): v for i, v in enumerate(links)})))
                rep = F.bare(path)
            self.assertTrue(rep['PASS'], name)
            self.assertEqual(tuple(rep['V_E_F_chi']), F.STEP0_VEFC)
            self.assertFalse(rep['all_pairs_adjacent'])
            self.assertEqual(F.p6.violations(planes, dict(enumerate(links))), 0)

    def test_truncation_negatives(self):
        planes, links = F.source('roest_vigh')
        with self.assertRaises(ValueError):  # far away: separates no vertex
            F.truncate(planes, links, [7, 14, 21, -10 ** 6], [2, 6, 3])
        with self.assertRaises(ValueError):  # the right cut, a wrong face triple
            F.truncate(planes, links, [7, 14, 21, -57], [2, 6, 4])

    def test_unit_slices_partition_the_inputs(self):
        for case, total in (((8, 3), 1806), ((8, 2), 3)):
            idx = [i for u in range(F.UNITS[case]) for i in F.unit_inputs(*case, 's%02d' % u)]
            self.assertEqual(sorted(idx), list(range(total)))
        self.assertEqual(F.unit_inputs(8, 3, 'r0123'), [123])
        self.assertEqual(Counter(len(e) for e in F.inputs(8, 3)), Counter({8: 1806}))

    def test_input_bits(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / 'progress.txt').write_text(
                'pattern 1/3 complete=1 roots=5 nodes=9 classes=4 seconds=0.1\n'
                'pattern 2/3 complete=1 roots=5 nodes=9 classes=4 seconds=0.2\n'
                'pattern 3/3 complete=0 roots=5 nodes=9 classes=11 seconds=9.0\n')
            self.assertEqual(F.input_bits(Path(tmp)), [(True, 4), (True, 0), (False, 7)])
            self.assertEqual(F.input_bits(Path(tmp) / 'none'), [])

    def test_invariant_matches_the_input(self):
        ref = json.loads((F.p6.CENSUS / 'maps_8_3.json').read_text())['maps']
        pats = {F.p6.pattern(m['links']) for m in ref}
        for parts in F.p6.partitions(8):
            want = F.multigraph_invariant(F.p6.cycle_union(parts), 8)
            mine = [m for m in ref if F.p6.pattern(m['links']) == '+'.join(map(str, parts))]
            self.assertTrue(all(F.rec_invariant(m) == want for m in mine), parts)
            self.assertTrue(all(F.degree_sequence(m) == '22222222' for m in mine))
            others = [m for m in ref if F.p6.pattern(m['links']) != '+'.join(map(str, parts))]
            self.assertTrue(all(F.rec_invariant(m) != want for m in others))
        self.assertGreaterEqual(len(pats), 6)

    def test_census_8_2_through_the_same_path(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(F.os.environ, FULL83_RESULTS=tmp):
            line = F.census(8, 2, workers=3)
            self.assertEqual((line['stop_reason'], line['inputs_incomplete']), ('done', 0))
            out = F.merge(8, 2)
            self.assertTrue(all(v is True for v in out['controls'].values()), out['controls'])
            self.assertEqual((out['classes'], out['inputs']), (2, 3))
            for res in sorted(Path(tmp).glob('census_8_2/u/*/maps_8_2.json')):
                data = json.loads(res.read_text())
                if data['maps']:
                    data['maps'][0]['aut_plus'] += 1  # a doctored record no longer equals E-261103-01's
                    res.write_text(json.dumps(data))
                    break
            self.assertFalse(F.merge(8, 2)['controls']['e261103_01_census_reproduced'])

    def test_chunk0_plan(self):
        rng = __import__('random').Random(1)
        fake = []
        for i in range(400):
            code = [[i, j] for j in range(3)]
            fake.append(dict(code=code, links=[[0]], aut_plus=1, reflexible=False,
                             degree_sequence=rng.choice(['43322110', '53222110', '82111111']), equivelar=False))
        sa = {F.B.code_sha(r['code']): (k, 'UNSAT-SOLVER') for k, r in enumerate(fake[:30])}
        with mock.patch.object(F, 'admissible', lambda: fake), mock.patch.object(F, 'stage_a', lambda: sa), \
                mock.patch.object(F, 'CHUNK0_SIZE', 50):
            first, rest, new, old, _ = F.plan_records()
            again = F.plan_records()[0]
        hashes = [r['canonical_sha256'] for r in first + rest]
        self.assertEqual(len(hashes), len(set(hashes)))
        self.assertEqual((len(new), len(old)), (370, 30))
        self.assertEqual(set(hashes) - {r['canonical_sha256'] for r in old}, {r['canonical_sha256'] for r in new})
        self.assertEqual(sum(r['stage_a'] is not None for r in first), F.CONSISTENCY)
        self.assertEqual({r['degree_sequence'] for r in first[F.CONSISTENCY:]}, {r['degree_sequence'] for r in new})
        self.assertTrue(all(c >= F.CHUNK0_MIN for c in Counter(r['degree_sequence'] for r in first[F.CONSISTENCY:])
                            .values()))
        self.assertEqual([r['canonical_sha256'] for r in again], [r['canonical_sha256'] for r in first])

    def test_queue_layout(self):
        recs = [dict(links=[[1]], canonical_sha256='%064x' % i, seed=0) for i in range(3)]
        with tempfile.TemporaryDirectory(dir=F.HERE) as tmp:
            path = Path(tmp) / 'c9.json'
            path.write_text(json.dumps(dict(maps=recs)))
            q = F.queue(path, recs, F.SOLVER_CAP, 'test')
        self.assertEqual((q['case'], q['shards'], q['lean_unsat'], q['target_check']), ([8, 3], 10, True, 'all-pairs'))
        controls = [r for r in q['maps'] if 'control' in r]
        self.assertEqual(Counter(r['control'] for r in controls), Counter(positive=10, negative=10))
        self.assertEqual([r['index'] for r in q['maps'] if 'control' not in r], [0, 1, 2])
        self.assertTrue((F.B.RUNNER / q['control_file']).exists())


if __name__ == '__main__':
    unittest.main()
