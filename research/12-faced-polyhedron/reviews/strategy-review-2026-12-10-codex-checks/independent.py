"""Cross-check only the two recovered genus-11 controls with the existing standalone
rational polygon-section checker. Run from this directory with python3 independent.py.
The only changes in the checker are the expected counts and descriptions.
"""
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
src = ROOT / "experiments/E-261103-05-s5-symmetric-solid-first/verify_independent.py"
data = src.read_bytes()
digest = hashlib.sha256(data).hexdigest()
if digest != "4699042ea18cc391ddcf5b9a5f2dded08fcf5e6837f32829386b809e38deeff2":
    raise ValueError("review the changed checker before adapting it")
text = data.decode()
for old, new in (("n == 8 and", "n == 12 and"),
                 ("expected eight valid planes", "expected twelve valid planes"),
                 ("(24, 36, 8, -4)", "(64, 96, 12, -20)"),
                 ("auxiliary S1 (8,3); not S5", "auxiliary S1 (12,11)")):
    if text.count(old) != 1:
        raise ValueError(old)
    text = text.replace(old, new)
ns = {"__name__": "independent_control"}
exec(compile(text, str(src), "exec"), ns)


def cyclic(a, b):
    return any(a == w[k:] + w[:k] for w in (b, b[::-1]) for k in range(len(w)))


def d2_count(record):
    h = record["planes"]
    L = {int(i): q for i, q in record["links"].items()}
    kept = 0
    for s, t in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        perm = [h.index([s*x, t*y, s*t*z, d]) for x, y, z, d in h]
        if all(cyclic([perm[j] for j in q], L[perm[i]]) for i, q in L.items()):
            kept += 1
    return kept


for name in ("P1", "P2"):
    path = HERE / f"{name}_ordered.json"
    raw = path.read_bytes()
    record = json.loads(raw)
    result = ns["check"](record)
    source = json.loads((ROOT / "witnesses/external_s1_g11" / f"{name}.json").read_bytes())
    if source["planes"] != record["planes"]:
        raise ValueError("control plane mismatch")
    result.update(file=path.name, sha256=hashlib.sha256(raw).hexdigest(),
                  d2_stabilizer_order=d2_count(record),
                  matches_source_links=all(cyclic(q, source["links"][i]) for i, q in record["links"].items()))
    print(json.dumps(result, default=str, sort_keys=True))
