"""Incidences of the 64-pair records. Inspect existing records only, do not complete them."""
from audit import EXP, HERE, records, p, support, loss, corners, it, json, Counter

rows = [r for f in sorted((EXP / "results/full").glob("shard*.jsonl")) for r in records(f)]
for name in ("P1","P2"):
    a, T, h, parent, image, acts = p.NS.setup(str(p.SRC / (name + ".json")))
    change = {tuple(c) for r in rows if r["seed"] == name and r["neutral"] for c in r["cells"]}
    B = support(a,parent)
    mats = []
    for r in rows:
        if not (r["seed"].startswith(name) and r["genus"] == 10 and r["agree"]):
            continue
        S = parent if r["seed"] == name else parent ^ change
        new = S ^ set(map(tuple, r["cells"]))
        A = support(a, new)
        missing = [ij for ij,x in A.items() if not x]
        if len(missing) != 2 or not (r["seed"], loss(B,A)) in (("P1",3),("P2~",17)):
            continue
        L = p.base.extract_links(a, new)
        m = {ij: L[ij[0]].count(ij[1]) for ij in A}
        vs = corners(L)
        before = corners(p.base.extract_links(a,S))
        assert len(vs) == 60 and len(before) == 64
        print(name,r["seed"],r["sign"],r["size"],"missing",missing,"lost",sorted(before-vs),
              "gained",sorted(vs-before),"hist",sorted(Counter(m.values()).items()))
        mats.append(vs)
    assert len(mats) == len(set(map(frozenset,mats))) == 4
    sig = {frozenset(tuple(sorted(pi[i] for i in t)) for t in mats[0]) for pi,_ in acts}
    assert sig | {frozenset(mats[0])} == set(map(frozenset,mats))
    ordered = json.loads((HERE / (name+"_ordered.json")).read_text())
    w = corners({int(k):v for k,v in ordered["links"].items()})
    fixed = sum({tuple(sorted(pi[i] for i in t)) for t in w} == w for pi,_ in acts)
    print("ordered nonidentity half-turns fixing triples",fixed)
    example = min(mats, key=lambda ts:sorted(ts))
    if name == "P1":
        first = example
    else:
        print("same labelled triple set for corresponding orbit representatives", first == example)
