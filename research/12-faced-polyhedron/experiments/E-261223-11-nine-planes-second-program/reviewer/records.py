"""Reconcile both sets of saved chunks against the binary inputs."""
import hashlib
import json
import struct
from collections import Counter
from pathlib import Path

second = Path(__file__).resolve().parents[1]
first = second.parent / "E-261223-10-all-arrangements-of-nine-planes"
work = first.parents[1] / "overnight/work/E-261223-10"
mask = (1 << 64) - 1


def mix(x):
    x = ((x ^ (x >> 30)) * 0xbf58476d1ce4e5b9) & mask
    x = ((x ^ (x >> 27)) * 0x94d049bb133111eb) & mask
    return x ^ (x >> 31)


def expected(file):
    data = (work / file).read_bytes()
    print(file, len(data), hashlib.sha256(data).hexdigest())
    chunks = {}
    for i in range(0, len(data), 160000):
        block = data[i:i+160000]
        total = sum(mix(lo ^ mix(hi)) for lo, hi in struct.iter_unpack("<QQ", block))
        chunks[i // 16] = (len(block) // 16, total & mask)
    return chunks


full = expected("planes9.bin")
seed = expected("seed.bin")
controls = (first / "controls.txt").read_text().splitlines()
print("controls", len(controls), sum(int(line.split()[-1]) for line in controls))
for folder in (first, second):
    manifests = [p.read_text() for p in (folder / "results").glob("*/manifest.txt")]
    for key in ("core_hours", "exit_status", "restarted_utc", "commit"):
        vals = [line.split()[1] for m in manifests for line in m.splitlines() if line.startswith(key + ":")]
        print(key, sum(map(float, vals)) if key == "core_hours" else Counter(vals) if key != "restarted_utc" else len(vals))
    rows = [json.loads(line) for p in (folder / "results").glob("*/results.jsonl")
            for line in p.read_text().splitlines()]
    for name, reference in [("all", full), ("seed", seed)]:
        group = [r for r in rows if r.get("list", "all") == name]
        if folder == second and name == "seed":
            continue
        assert len(group) == len(reference)
        assert {r["first"] for r in group} == reference.keys()
        for r in group:
            assert (r["arrangements"], int(r["sum"], 16)) == reference[r["first"]]
            assert r["last"] == r["first"] + r["arrangements"]
            assert r["controls"] == (40 if folder == first else 5)
            assert r["controls_wrong"] == 0 and not r["solutions"]
            assert r["control_solutions"] == 180 if folder == first else r["before_infinity"] == 0
        print(name, len(group), {k: sum(r[k] for r in group)
                                 for k in ("arrangements", "controls", "control_solutions", "seconds")})
