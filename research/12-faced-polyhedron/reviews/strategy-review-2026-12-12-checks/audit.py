"""Audit the recorded E-261212-01 formulas and cuts. No solver calls or new search.
Run in the research environment with assertions enabled, from any working directory.
"""
from collections import defaultdict
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[1] / 'experiments/E-261212-01-inward-orientations'
RESULTS = LAB / 'results'
sys.path.insert(0, str(LAB))
import orient12 as lab


def read(path):
    return json.loads(path.read_text())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def manifest_check():
    code = digest(LAB / 'orient12.py')
    inputs = {p: digest(lab.ROOT / f'witnesses/external_s1_g11/{p}.json') for p in ('P1', 'P2')}
    runs = [json.loads(line) for line in (RESULTS / 'budget.jsonl').read_text().splitlines()]
    assert [(r['gate'], len(r['units'])) for r in runs] == [('PASS', 7), ('exhausted', 8)]
    files = checks = 0
    for run in runs:
        assert run['commit'] == 'e92fbc6612899c6b93903d7461c750df8e540159' and run['code_sha256'] == code
        assert abs(sum(u['core_s'] for u in run['units']) + run['driver_core_s'] - run['core_s']) < .011
        for unit in run['units']:
            d = RESULTS / run['run'] / unit['unit']
            m = read(d / 'manifest.json')
            assert all(m[key] == v for key, v in unit.items())
            assert m['commit'] == run['commit'] and m['inputs'] == inputs and m['code_sha256'] == code
            assert not m['tracked_changes'] and m['workers'] == 1 and m['ended_by'] == 'exit'
            assert m['exit_status'] == 0 and m['wall_s'] <= m['cap_s']
            assert m['status'] == ('PASS' if run['stage'] == 'controls' else 'UNSAT-SOLVER')
            for name, value in m['outputs'].items():
                assert digest(d / name) == value, (d, name)
                files += 1
            rows = read(d / 'checks.json')
            assert rows and all(c['ok'] for c in rows)
            if run['stage'] == 'target':
                assert [c['status'] for c in rows] == ['SAT', 'UNSAT-SOLVER']
            checks += len(rows)
    print('15 manifests, verified output hashes', files, 'passing checks', checks)
    print('Two driver launches: core-s, wall-s', *(round(sum(r[k] for r in runs), 2) for k in ('core_s','wall_s')))


def check_edges(F, arrangement):
    # Decode the Tseitin XORs, without calling the encoder's XOR helper.
    # Bit i represents the presence of chamber variable i in a linear form over GF(2).
    forms = {v: 1 << v for v in F.c}
    forms[-13] = 0  # exterior is the negation of the dedicated true literal
    clauses = set(map(tuple, F.clauses))
    assert (13,) in clauses
    for cl in F.clauses:
        if len(cl) != 3:
            continue
        neg, x, y = cl
        v = -neg
        if x in forms and y in forms and v > 0 and all(row in clauses for row in
                [(-v, -x, -y), (v, -x, y), (v, x, -y)]):
            forms[v] = forms[x] ^ forms[y]
    cells = {c: forms[v] for c, v in zip(F.cells, F.c)}
    assert len(cells) == 165 and len(F.verts) == 220
    for face, edges in enumerate(F.graphs):
        assert len(edges) == 99
        for u, v, lit in edges:
            i, j = sorted(set(u) & set(v))
            assert face in (i, j)
            # Directly enumerate the incident chambers, with no facet-index table.
            sv, = [sv for sv, a, b in arrangement.ones[i, j]
                   if tuple(sorted((i, j, a))) == u and tuple(sorted((i, j, b))) == v]
            cell = list(sv)
            parity = 0
            for cell[i], cell[j] in product((-1, 1), repeat=2):
                parity ^= cells.get(tuple(cell), 0)
            assert forms[lit] == parity
    for i, j in combinations(range(12), 2):
        line = tuple(l for u, v, l in F.graphs[i] if j in u and j in v)
        assert len(line) == 9 and line in clauses


def separated(graphs, cut):
    # If both anchor literals hold while all the terms in the tail are false,
    # are two forced segments disconnected even in the full remaining graph?
    # Literals can be shared by multiple segments. One such pair suffices.
    a, b = -cut[0], -cut[1]
    forbidden = set(cut[2:])
    for bylit, graph in graphs:
        if a not in bylit or b not in bylit or not forbidden <= bylit.keys():
            continue
        for source in bylit[a]:
            seen, todo = {source}, [source]
            while todo:
                for v, label in graph[todo.pop()]:
                    if label not in forbidden and v not in seen:
                        seen.add(v)
                        todo.append(v)
            if bylit[b] - seen:
                return True
    return False


def adjacency(edges):
    bylit, graph = defaultdict(set), defaultdict(list)
    for u, v, label in edges:
        bylit[label].update((u, v))
        graph[u].append((v, label))
        graph[v].append((u, label))
    return bylit, graph


def add_rows(h, rows):
    for row in rows:
        h.update((' '.join(map(str, row)) + ' 0\n').encode())


def targets():
    total = rounds = 0
    for index, name in enumerate(('P1', 'P2')):
        a = lab.base.arrangement(lab.planes(name))
        pooled = set()
        for k, mask in enumerate((0, 15, 240, 255), 4 * index):
            d = RESULTS / 'target' / f'shard{k}'
            r, m = read(d / 'result.json'), read(d / 'manifest.json')
            assert (r['planes'], r['mask'], r['bound'], r['missing']) == (name, mask, 60, [])
            assert r['status'] == m['status'] and r['masks'] == 1
            F = lab.Formula(a, 60, True, [mask])
            signs = [[i+1 if mask & (1 << i) else -i-1] for i in range(12)]
            assert F.clauses[1:13] == signs
            if mask == 0:
                reference = F.clauses[13:]
                edges = F.graphs
                check_edges(F, a)
                graphs = [adjacency(g) for g in edges]
            assert reference == F.clauses[13:] and edges == F.graphs
            h = sha256()
            add_rows(h, F.clauses)
            assert h.hexdigest() == r['base_sha256'] == read(d / 'formula.json')['base_sha256']
            lines = (d / 'cuts.jsonl').read_text().splitlines()
            assert len(lines) == m['cut_rounds'] == r['calls'] - 1
            count = 0
            for line in lines:
                batch = json.loads(line)
                assert batch
                add_rows(h, batch)
                for cut in batch:
                    assert separated(graphs, cut), (d, cut)
                    pooled.add(frozenset(cut))
                    count += 1
            assert count == r['cuts'] and h.hexdigest() == r['formula_sha256']
            print(name, mask, 'wall', m['wall_s'], 'rounds', len(lines), 'separators', count, 'hashes OK')
            total += count
            rounds += len(lines)
        print(name, 'distinct cuts by literal set', len(pooled))
    print('total verified separators', total, 'rounds', rounds)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    manifest_check()
    lab.load()
    targets()
