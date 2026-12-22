"""Exercise mask bits with equivalent descriptions of fixed positive controls.
All chambers are supplied. No target solve, optimization or branching.
"""
from pathlib import Path
import sys
from archive import RESULTS, ROOT, read

sys.path.insert(0, str(ROOT / 'experiments/E-261212-01-inward-orientations'))
import orient12 as lab


def complete(clauses, initial):
    # Propagate fixed values. Require an explicit satisfying assignment.
    known = set(initial)
    remaining = clauses
    while remaining:
        size = len(known)
        later = []
        for clause in remaining:
            if any(lit in known for lit in clause):
                continue
            left = [lit for lit in clause if -lit not in known]
            assert left, 'inconsistent fixed chambers'
            if len(left) == 1:
                known.add(left[0])
            else:
                later.append(clause)
        if len(known) == size:
            break
        remaining = later
    assert not any(-lit in known for lit in known)
    # Assign any unconstrained auxiliary outputs false and verify every clause.
    truth = {v for v in known if v > 0}
    assert all(any((abs(l) in truth) == (l > 0) for l in c) for c in clauses)
    return truth


def trial(rows, cells, q):
    # The source mask was 15. Changing a row sign changes the corresponding
    # chamber coordinate and inward bit, but leaves every point fixed.
    signs = [-1 if (q ^ 15) >> i & 1 else 1 for i in range(12)]
    planes = [[s * x for x in row] for s, row in zip(signs, rows)]
    inside = {tuple(s * x for s, x in zip(signs, c)) for c in cells}
    a = lab.base.arrangement(planes)
    assert inside <= a.bounded and q in lab.screen(a)
    F = lab.Formula(a, 64, True, [q])
    assert F.clauses[0] == [13]
    mask_units = [i+1 if q >> i & 1 else -i-1 for i in range(12)]
    assert F.clauses[1:13] == [[v] for v in mask_units]
    fixed = {v if c in inside else -v for c, v in zip(F.cells, F.c)}
    full = complete(F.clauses, fixed)
    assert sum(v in full for v in F.verts) == 64 and not list(F.cuts(full))
    # With chambers pinned, a wrong bit must violate a base clause even
    # after removing the twelve sign requirements. No auxiliary values used.
    for bit in mask_units:
        pins = fixed | {13, -bit}
        assert any(all(-v in pins for v in clause) for clause in F.clauses[13:])


def action(rows, cells):
    orders = [[rows.index([x*s, y*t, z*s*t, d]) for x, y, z, d in rows]
              for s, t in [(1, 1), (-1, 1), (1, -1), (-1, -1)]]
    return sum({tuple(c[j] for j in idx) for c in cells} == cells for idx in orders)


def check(parent):
    rows = lab.planes(parent)
    chosen = read(RESULTS / f'prepare/select_{parent}/selection.json')['chosen']
    for version in ('baseline', 'enhanced'):
        directory = RESULTS / f'controls/full64_{parent}/{version}'
        record, = read(directory / 'checks.json')
        assert record['V'] == 64 and record['mask'] == 15 and record['ok']
        assert read(directory / f'{parent}_V64.json')['planes'] == rows
        cells = set(map(tuple, read(directory / f'{parent}_V64.cells.json')))
        print(parent, version, 'cells / D2 stabilizer', len(cells), action(rows, cells))
        for slot in ('first', 'median'):
            q = chosen[slot]['mask']
            trial(rows, cells, q)
            print('  equivalent row signs', q, 'screen + pinned V64 clauses + connected PASS, 12 wrong bits rejected')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    lab.load()
    for name in ('P1', 'P2'):
        check(name)
