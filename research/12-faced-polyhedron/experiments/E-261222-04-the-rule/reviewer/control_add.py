import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from check import load, check, verdict, solve3
from itertools import combinations
P, cells, links, g = load('../../../witnesses/s1_24_genus55.json')
nonempty = set()
for t in combinations(range(24), 3):
    D, nums = solve3(P, t); sD = 1 if D > 0 else -1
    b = 0
    for l in range(24):
        if l not in t and (P[l][0]*nums[0]+P[l][1]*nums[1]+P[l][2]*nums[2]+P[l][3]*D)*sD > 0: b |= 1 << l
    for a in range(8):
        nonempty.add(b | ((a & 1) << t[0]) | ((a >> 1 & 1) << t[1]) | ((a >> 2 & 1) << t[2]))
cand = sorted(x for x in nonempty - cells if any((x ^ (1 << i)) in cells for i in range(24)))
print('void nonempty cells adjacent to solid:', len(cand))
for x in (cand[0], cand[len(cand)//2]):
    info, d = check(P, cells | {x}, links)
    print('add cell', x, verdict(info, d, {"V":264,"E":396,"F":24,"genus":55}), info.get('V'), info.get('E'), info.get('F'), info.get('genus'), info.get('n_defects', 0), d[:2])
