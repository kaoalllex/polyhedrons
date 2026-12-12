"""Stage 1 planted-selection controls: each published parent, cells fixed to the published solid, E = 96 in the
repository's CP-SAT model. Accepted at 4 and 5 edge runs per pair, rejected at 3. Usage: controls.py"""
import json, sys
from planted import main, REPO

SRC = REPO / 'literature/fransys-face-neighborly-polyhedra'
ok = True
for name in ('P1', 'P2'):
    for runs in (3, 4, 5):
        r = main(str(SRC / (name + '.json')), 'fix', runs, 60.0, 1)
        accepted = r.get('EMBEDDED') is True and r.get('all_pairs') is True and list(r.get('V_E_F_chi', ())) == [64, 96, 12, -20] \
            and r.get('same_as_planted') is True
        rejected = r['solver']['status'] == 'INFEASIBLE'
        good = rejected if runs == 3 else accepted
        ok &= good
        print(json.dumps(dict(parent=name, max_runs=runs, expected='rejected' if runs == 3 else 'accepted',
                              status=r['solver']['status'], ok=good, wall=r['wall'])))
print('controls', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
