#!/usr/bin/env python3
"""Controls for exact_check.py: positive control P1, broken copies of the candidate, single-coefficient scan."""
import json, sys, copy, itertools, time
from fractions import Fraction as Fr
import exact_check as ec
from pathlib import Path

ROOT = str(Path(__file__).resolve().parents[3]) + '/'
CAND = ROOT + 'reviews/2026-12-22-joint-annealing/hits/candidate-11-faces.json'
P1 = ROOT + 'witnesses/external_s1_g11/P1.json'

VALID_ITEMS = ('comb', 'gp', 'geom', 'A', 'tri3', 'local')

def verdict(res, need_B=True):
    items = VALID_ITEMS + (('B',) if need_B else ())
    if 'crash' in res:
        return 'CRASH'
    failed = [k for k in items if k in res and not res[k]]
    missing = [k for k in items if k not in res]
    if failed or missing:
        return 'REJECT (failed: %s; not reached: %s)' % (failed, missing)
    return 'ACCEPT'

def show(name, o, res, need_B=True):
    print(f'== {name}: {verdict(res, need_B)}')
    for ok, item, msg in o.log:
        if not ok and not msg.startswith('given link orientation'):
            print(f'   BAD {item}: {msg[:300]}')

def run(planes, links, B=True):
    return ec.run(planes, links, do_B=B, do_margins=False, verbose=False)

def main():
    cand = json.load(open(CAND))
    P, L = cand['planes'], cand['links']

    # positive control
    d = json.load(open(P1))
    o, res = ec.run(d['planes'], d['links'], do_B=True, do_margins=False, verbose=False)
    show('positive control P1.json (expect ACCEPT, (64,96,12), genus 11)', o, res)
    for ok, item, msg in o.log:
        if item in ('comb', 'B') and ('(V,E,F)' in msg or 'chi(S)' in msg or 'winding' in msg or 'volume' in msg):
            print('   ', item, msg[:260])

    # broken copy 1: swap two entries of a link list
    L1 = copy.deepcopy(L); L1['0'][1], L1['0'][2] = L1['0'][2], L1['0'][1]
    o, res = run(P, L1); show('control 1: links[0] entries 1 and 2 swapped', o, res)

    # broken copy 2: swap two entries in a symmetric pair of faces far apart in the list
    L2 = copy.deepcopy(L); L2['10'][3], L2['10'][9] = L2['10'][9], L2['10'][3]
    o, res = run(P, L2); show('control 2: links[10] entries 3 and 9 swapped', o, res)

    # broken copy 3: four planes through one point (plane 10 moved through vertex {0,2,7})
    ob = ec.Obj(P, L); v = ob.meet(0, 2, 7)
    z = v[2]; P3 = copy.deepcopy(P); P3[10] = [0, 0, -22 * z.denominator, 22 * z.numerator]
    o, res = run(P3, L); show(f'control 3: plane 10 moved to z = {z} (through vertex 0,2,7)', o, res)

    # broken copy 4: one face reversed (a NEUTRAL control: still a valid surface, must be accepted)
    L4 = copy.deepcopy(L); L4['0'] = L4['0'][::-1]
    o, res = run(P, L4); show('neutral control 4: links[0] reversed (must still be ACCEPT)', o, res)

    # single-coefficient scan: classify every change of one coefficient by +-1..+-3
    t0 = time.time(); found = {}
    tally = {}
    for p in range(len(P)):
        for c in range(4):
            for dlt in (-3, -2, -1, 1, 2, 3):
                Pq = copy.deepcopy(P); Pq[p][c] += dlt
                o, res = run(Pq, L, B=False)
                v_ = verdict(res, need_B=False)
                if v_ == 'ACCEPT':
                    key = 'ACCEPT'
                else:
                    failed = [k for k in VALID_ITEMS if k in res and not res[k]]
                    key = failed[0] if failed else v_
                tally[key] = tally.get(key, 0) + 1
                found.setdefault(key, []).append((p, c, dlt))
    print(f'== single-coefficient scan (+-1..+-3 on each of 44 coefficients, 264 copies, A only) in {time.time()-t0:.0f}s:')
    print('   first failing item -> count:', tally)
    # the crossing controls: faces simple and in general position, but forbidden contacts
    for key in ('A', 'geom', 'gp', 'tri3', 'local'):
        if key in found:
            p, c, dlt = found[key][0]
            Pq = copy.deepcopy(P); Pq[p][c] += dlt
            o, res = run(Pq, L, B=True)
            show(f'scan example first failing at {key}: plane {p} coefficient {c} {dlt:+d}', o, res)
    if 'ACCEPT' in found:
        print('   copies still valid (A-level):', found['ACCEPT'][:20])
    json.dump(found, open('scan_found.json', 'w'))

if __name__ == '__main__':
    main()
