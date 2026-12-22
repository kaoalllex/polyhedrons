"""Compare the recovered partial controls against the labelled maps in the archive."""
import json
from pathlib import Path
from itertools import combinations

HERE = Path(__file__).resolve().parent
def words(record):
    return [min(tuple(t[k:]+t[:k]) for t in (L,L[::-1]) for k in range(len(t)))
            for _,L in sorted(record['links'].items())]


previous = json.loads((HERE / "partial.json").read_text())
for name in ("P1","P2"):
    r = json.loads((HERE / (name+"_partial_control.json")).read_text())
    w = words(r)
    L = {int(i):s for i,s in r["links"].items()}
    gaps = [(i,j) for i,j in combinations(range(12),2) if j not in L[i]]
    assert gaps == [(0,11),(2,4)]
    print(name, "equal labelled maps in archive", [k for k,t in enumerate(previous) if words(t)==w],
          "missing", gaps, "degrees", [len(L[i]) for i in range(12)])
    if name == "P1":
        one = w
    else:
        print("same labelled cycles across recoveries", w == one)
