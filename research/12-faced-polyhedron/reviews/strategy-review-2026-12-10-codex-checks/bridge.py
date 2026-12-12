"""Recover one observed partial map by specifying its two missing pairs. Never an S1 instance."""
import sys
from order import ordered, HERE, json, controls

name = sys.argv[1]
assert name in ("P1","P2")
rows = next(h for n,h,_ in controls() if n==name)
missing = ((0,11), (2,4))
print("prescribed missing pairs",missing)
rec = ordered(name, rows, 60, missing=missing)
(HERE / f"{name}_partial_control.json").write_text(json.dumps(rec)+"\n")
