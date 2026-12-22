"""Repair preconditions in the recorded best partial maps. No target reconstruction."""
from audit import EXP, HERE, records, p, support, corners, it, json, Counter

rows = [r for f in sorted((EXP / "results/full").glob("shard*.jsonl")) for r in records(f)]
partial = []
def words(L):
    return [min(tuple(t[k:]+t[:k]) for t in (L[i], L[i][::-1]) for k in range(len(t))) for i in range(12)]
maps = {}
for name in ("P1","P2"):
    a, T, h, parent, image, acts = p.NS.setup(str(p.SRC / (name + ".json")))
    change = {tuple(c) for r in rows if r["seed"] == name and r["neutral"] for c in r["cells"]}
    for r in rows:
        if not (r["seed"].startswith(name) and r["genus"] == 10):
            continue
        S = parent if r["seed"] == name else parent ^ change
        new = S ^ set(map(tuple, r["cells"]))
        A = support(a, new)
        missing = tuple(ij for ij,x in A.items() if not x)
        if len(missing) != 2:
            continue
        L = p.base.extract_links(a,new)
        if not p.verify(h,L,require_all_pairs=False)['EMBEDDED']:
            continue
        assert len(set().union(*missing)) == 4
        partial.append(dict(planes=h,links=L))
        if missing in maps:
            assert maps[missing] == words(L)
        else:
            maps[missing] = words(L)
        vs = corners(L)
        donors = {}
        for i,j in missing:
            donors[i,j] = [(u,v) for u,v in it.combinations(range(12),2)
                           if L[u].count(v) >= 2 and
                           all(tuple(sorted([q,u,v])) in vs for q in (i,j))]
        print(len(partial)-1, name, missing, "opposite repeated pairs for each gap", donors)
assert len(partial) == 8 and len(maps)==4
print("four labelled maps in common, words matched up to cyclic rotation and reversal")
(HERE / "partial.json").write_text(json.dumps(partial)+"\n")
