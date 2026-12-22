"""usage: mkpol.py NAME POLISHED.json   -> witnesses/NAME_polished.json (same links as witnesses/NAME.json, new planes, cells recomputed exactly)"""
import sys, os, json, time
H0 = os.path.dirname(os.path.abspath(__file__)); R = H0 + '/../../'; sys.path.insert(0, H0)
from links2cells import cells
name, f = sys.argv[1:]; b = json.load(open(R + 'witnesses/%s.json' % name)); P = json.load(open(f))['planes']; L = {int(k): v for k, v in b['links'].items()}; n = len(P); C = cells(P, L)
src = {'from': 'witnesses/%s.json' % name, 'method': 'same map; planes moved so that the narrowest places grow (reviews/2026-12-22-joint-annealing/shape.cpp), integers of size at most %d, %s' % (max(abs(x) for h in P for x in h), time.strftime('%Y-%m-%d'))}
s = '{\n "genus": %d,\n "source": %s,\n "planes": [\n%s\n ],\n "links": {\n%s\n },\n "cells": %s\n}\n' % (b['genus'], json.dumps(src), ',\n'.join('  ' + json.dumps(h) for h in P), ',\n'.join('  "%d": %s' % (k, json.dumps(L[k])) for k in range(n)), json.dumps(C))
json.loads(s); open(R + 'witnesses/%s_polished.json' % name, 'w').write(s); print(name, 'cells', len(C), 'registered', len(b['cells']))
