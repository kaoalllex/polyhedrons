"""Pass two saved controls to program 1 using exact determinant signs."""
import json
import subprocess
from fractions import Fraction
from itertools import combinations
from pathlib import Path

root = Path(__file__).resolve().parents[3]
ten = json.loads((root / "witnesses/s1_10_genus6.json").read_text())
near = (root / "reviews/2026-12-22-joint-annealing/near-misses/9-faces-C1-35-of-36.txt").read_text().split()


def det(rows):
    if not rows:
        return 1
    return sum((-1)**i * a * det([r[:i] + r[i+1:] for r in rows[1:]])
               for i, a in enumerate(rows[0]))


def check(planes, cells):
    signs = [det(q) for q in combinations(planes, 4)]
    assert all(signs)
    data = "".join("+" if v > 0 else "-" for v in signs) + " " + " ".join(map(str, cells))
    subprocess.run(["./audit_witnesses"], input=data, text=True, check=True)


check([list(map(Fraction, p.split(","))) for p in near[1:10]], near[11:])
check(ten["planes"], ten["cells"])
