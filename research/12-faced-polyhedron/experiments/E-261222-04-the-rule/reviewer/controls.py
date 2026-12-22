import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from check import load, check, verdict, solve3
from itertools import combinations
W = '../../../witnesses/s1_24_genus55.json'
P, cells, links, g = load(W)
claim = {"V": 264, "E": 396, "F": 24, "genus": 55}
def vtype(P):
    out = {}
    for t in combinations(range(len(P)), 3):
        D, nums = solve3(P, t); sD = 1 if D > 0 else -1
        out[t] = tuple((P[l][0]*nums[0]+P[l][1]*nums[1]+P[l][2]*nums[2]+P[l][3]*D)*sD > 0 for l in range(len(P)) if l not in t)
    return out
base = vtype(P)
def run(name, P2, c2):
    info, d = check(P2, c2, links)
    ch = sum(1 for t, s in vtype(P2).items() if s != base[t]) if P2 is not P else 0
    print(name, verdict(info, d, claim), 'V,E,F,g=', info.get('V'), info.get('E'), info.get('F'), info.get('genus'),
          'type-changed-vertices=', ch, '| defects:', info.get('n_defects', 0), d[:2])
cl = sorted(cells)
run('remove cell %d' % cl[0], P, cells - {cl[0]})
run('remove cell %d' % cl[400], P, cells - {cl[400]})
# add a nonempty void cell adjacent to the solid (flip one bit of a solid cell)
added = None
for c in cl:
    for b in range(24):
        x = c ^ (1 << b)
        if x not in cells:
            added = x; break
    if added: break
run('add cell %d' % added, P, cells | {added})
P2 = list(P); p = P2[0]; P2[0] = (p[0], p[1], p[2], p[3] + 3 * abs(p[3]) // 10)
run('plane0 d +30%', P2, cells)
P3 = list(P); p = P3[7]; P3[7] = (p[0] + abs(p[0]) // 5, p[1], p[2], p[3])
run('plane7 a +20%', P3, cells)
