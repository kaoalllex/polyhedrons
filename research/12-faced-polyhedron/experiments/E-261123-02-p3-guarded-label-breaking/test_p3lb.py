"""Unit tests of the guarded label breaking (PLAN: lex chain, check B, encoding vs predicate, end bits, relabelling)."""
import itertools
import json
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import p3lb  # noqa: E402
from ortools.sat.python import cp_model  # noqa: E402


def record_51():
    maps = json.loads(p3lb.STAGE_A.read_text())['maps']
    return next(r for r in maps if r['canonical_sha256'] == p3lb.RECORD_51)['links']


class LabelBreaking(unittest.TestCase):
    def test_lex_chain(self):
        rng = random.Random(1)
        for _ in range(300):
            n = rng.randint(1, 5)
            xs, ys = [rng.randint(0, 2) for _ in range(n)], [rng.randint(0, 2) for _ in range(n)]
            for guard in (True, False):
                m = cp_model.CpModel()
                g = m.NewBoolVar('g'); m.Add(g == int(guard))
                p3lb.lex_leq(m, [m.NewConstant(x) for x in xs], [m.NewConstant(y) for y in ys], g)
                feasible = cp_model.CpSolver().Solve(m) in (cp_model.OPTIMAL, cp_model.FEASIBLE)
                self.assertEqual(feasible, (xs <= ys) or not guard, (xs, ys, guard))

    def test_check_b_record_51(self):
        links = record_51(); M, V = p3lb.mult(links, 8), p3lb.verts(links, 8)
        L = list(p3lb.sorted_labellings(M))
        self.assertEqual(len(L), 96)
        self.assertEqual(sum(p3lb.survives(M, V, p, vertex_word=False) for p in L), 4)
        self.assertEqual(sum(p3lb.survives(M, V, p, guarded=False, vertex_word=False) for p in L), 0)
        self.assertEqual(sum(p3lb.survives(M, V, p, vertex_word=True) for p in L), 4)

    def test_encoding_matches_predicate(self):
        links = record_51(); M, V = p3lb.mult(links, 8), p3lb.verts(links, 8)
        rng = random.Random(2)
        sample = list(p3lb.sorted_labellings(M)) + [rng.sample(range(8), 8) for _ in range(50)]
        for vw in (False, True):
            self.assertTrue(all(p3lb.encoding_agrees(M, V, p, vw) for p in sample))

    def test_canonical_survives_and_relabel(self):
        links = {i: c for i, c in enumerate(record_51())}
        p = p3lb.canonical(links, 8)
        planes = [[i, 0, 0, 0] for i in range(8)]
        h, L = p3lb.relabel(planes, links, p)
        self.assertEqual([row[0] for row in h], p)
        M, ML = p3lb.mult(links, 8), p3lb.mult(L, 8)
        self.assertTrue(all(ML[a][b] == M[p[a]][p[b]] for a, b in itertools.product(range(8), repeat=2)))
        self.assertTrue(p3lb.survives(ML, p3lb.verts(L, 8), list(range(8))))

    def test_allowed_invariant_under_cube_symmetries(self):
        """Relabelling the three planes of a vertex permutes the octant bits; reorienting one flips a bit."""
        allowed = p3lb.p3.ALLOWED_SET
        for perm in itertools.permutations(range(3)):
            for flip in range(8):
                img = lambda q: sum(((q >> perm[r] & 1) ^ (flip >> r & 1)) << r for r in range(3))
                for occ in allowed:
                    self.assertIn(sum((occ >> q & 1) << img(q) for q in range(8)), allowed)

    def test_end_bits_all_or_none(self):
        for occ in p3lb.p3.ALLOWED:
            q = sum(b << i for i, b in enumerate(occ))
            self.assertIn(sum(p3lb.p3.pattern_ends(q)), (0, 3))


if __name__ == '__main__':
    unittest.main()
