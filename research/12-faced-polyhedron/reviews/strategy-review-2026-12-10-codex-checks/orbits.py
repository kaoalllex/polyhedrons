"""Count D2 orbits of orientations, classify the saved partial controls."""
from audit import EXP, HERE, records, p, support, it, json, Counter
from orient import screen

rows = [r for f in sorted((EXP / "results/full").glob("shard*.jsonl")) for r in records(f)]
for name in ("P1","P2"):
    a, T, h, parent, image, acts = p.NS.setup(str(p.SRC / (name + ".json")))
    masks = set(screen(a))
    def mask(s):
        return sum(1 << i for i,v in enumerate(s) if v == 1)
    def orbit(m):
        signs = tuple(1 if m >> i & 1 else -1 for i in range(12))
        return frozenset([m]+[mask(image(signs,act)) for act in acts])
    orbits = {orbit(m) for m in masks}
    assert set().union(*orbits) == masks and sum(map(len,orbits)) == len(masks)
    print(name,"orbits", len(orbits), "by size", sorted(Counter(map(len,orbits)).items()))
    change = {tuple(c) for r in rows if r["seed"] == name and r["neutral"] for c in r["cells"]}
    data = json.loads((HERE / "partial.json").read_text())
    def normalise(L):
        return tuple(min(tuple(t[k:]+t[:k]) for t in (L[i], L[i][::-1]) for k in range(len(t))) for i in range(12))
    wanted = {normalise({int(i):s for i,s in r["links"].items()}) for r in data if r['planes'] == h}
    matched = []
    for r in rows:
        if not (r["seed"].startswith(name) and r["genus"] == 10):
            continue
        S = parent if r["seed"] == name else parent ^ change
        new = S ^ set(map(tuple, r["cells"]))
        if normalise(p.base.extract_links(a,new)) not in wanted:
            continue
        signs = []
        for i in range(12):
            values = {c[i] for c in new if (d:=c[:i]+(-c[i],)+c[i+1:]) in a.cells and d not in new}
            assert len(values)==1
            signs.append(values.pop())
        matched.append(mask(signs))
    print("partial masks", matched)
