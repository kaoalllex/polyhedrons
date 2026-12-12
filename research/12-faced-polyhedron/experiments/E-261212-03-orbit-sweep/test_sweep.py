"""Lane runner and reconciliation on synthetic shell jobs. No experiment inputs, no encoder, no solver."""
import tempfile, time, unittest
from pathlib import Path
import sweep
from allocation import SECOND

ANSWER = 'echo \'{"status": "UNSAT-SOLVER"}\' > result.json'


def lanes(root, *scripts):
    return [[dict(name=f'{k}/{i}', dir=root / f'{k}/{i}', cmd=['sh', '-c', f'cd {root}/{k}/{i}; {s}'], cap_ns=SECOND)
             for i, s in enumerate(lane)] for k, lane in enumerate(scripts)]


def halt(j, r):
    return None if r['status'] in ('UNSAT-SOLVER', 'UNKNOWN') else r['status']


class LaneTest(unittest.TestCase):
    def go(self, *scripts, room=100, wall=30):
        with tempfile.TemporaryDirectory() as t:
            rows, ls = {}, lanes(Path(t).resolve(), *scripts)
            stop = sweep.run_lanes(ls, rows, room, time.monotonic() + wall, halt)
            said, _ = sweep.verdict([j['name'] for l in ls for j in l], rows, stop)
            return {n: r['status'] for n, r in rows.items()}, said, rows

    def test_timeout_continues(self):
        status, said, rows = self.go(['sleep 9', ANSWER], [ANSWER])
        self.assertEqual(status, {'0/0': 'UNKNOWN', '0/1': 'UNSAT-SOLVER', '1/0': 'UNSAT-SOLVER'})
        self.assertEqual(said, 'incomplete')
        self.assertLessEqual(rows['0/0']['charge_ns'], SECOND)
        self.assertEqual(self.go([ANSWER, ANSWER])[1], 'exhausted')

    def test_model_stops_all(self):
        status, said, _ = self.go(['sleep .3; echo [] > model.cells.json', ANSWER], ['sleep 9', ANSWER])
        self.assertEqual(status, {'0/0': 'MODEL', '1/0': 'INTERRUPTED'})
        self.assertEqual(said, 'stopped: MODEL')

    def test_model_survives_a_cap(self):
        self.assertEqual(self.go(['echo [] > model.cells.json; sleep 9', ANSWER])[0], {'0/0': 'MODEL'})

    def test_failure_and_shared_limits(self):
        self.assertEqual(self.go(['exit 3', ANSWER])[:2], ({'0/0': 'ERROR'}, 'stopped: ERROR'))
        self.assertEqual(self.go(['sleep 9'], ['sleep 9'], room=.5)[:2], ({'0/0': 'INTERRUPTED', '1/0': 'INTERRUPTED'}, 'stopped: core limit'))
        self.assertEqual(self.go(['sleep 9', ANSWER], wall=.3)[:2], ({'0/0': 'INTERRUPTED'}, 'stopped: wall limit'))


if __name__ == '__main__':
    unittest.main()
