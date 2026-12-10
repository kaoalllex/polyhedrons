"""Review-session count for idea N3: cells left free when the 4-cell neighbourhoods of every 1-cell on the single
interval of each multiplicity-1 pair are frozen at the published solid. Usage: freeze.py P.json"""
import json, sys
from fractions import Fraction as Fr
from pathlib import Path
sys.argv, path = sys.argv[:1], sys.argv[1]
import lns
PL = lns.PL
d = json.loads(Path(path).read_text())
rows = [[Fr(r[0]), Fr(r[1]), Fr(r[2]), -Fr(r[3])] for r in d['planes']]
a = PL.base.arrangement(rows); T = PL.Tables(a)
S = lns.planted(d, rows, T)
x = [1 if k in S else 0 for k in T.cells]
lit = lambda c: x[c] if c >= 0 else 0
runs = {}
prev = {}
for j in range(T.C4.shape[0]):
    p = int(T.PAIR[j]); e = sum(lit(int(c)) for c in T.C4[j]) % 2
    if e and not prev.get(p, 0):
        runs.setdefault(p, []).append([])
    if e:
        runs[p][-1].append(j)
    prev[p] = e
mult = {p: len(r) for p, r in runs.items()}
single = [p for p, m in mult.items() if m == 1]
frozen = set()
for p in single:
    for j in runs[p][0]:
        frozen.update(int(c) for c in T.C4[j] if int(c) >= 0)
print(json.dumps(dict(source=Path(path).name, pairs=len(mult), hist={m: list(mult.values()).count(m) for m in sorted(set(mult.values()))},
                      single=len(single), bounded=len(T.cells), frozen=len(frozen), free=len(T.cells) - len(frozen))))
