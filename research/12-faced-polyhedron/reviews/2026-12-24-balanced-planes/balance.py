"""Exact check: at every point where three planes of a solid meet, how many of the other planes have the point on the inner side?

    python3 balance.py ../../witnesses/s1_16_genus21.json ...      # planes and cells of solids
    python3 balance.py rule 4,2,2,2 6,2,2,2 ...                    # solids of the even rule (experiments/E-261222-04-the-rule/rule.py)

Points are counted in R^4: every triple of planes gives two opposite points.  "Balanced" for even n: always (n - 4)/2 or (n - 2)/2 of the other n - 3 planes.
In the language of Gale duality: the inner normals (vectors in R^4) are the Gale diagram of a neighbourly polytope with n vertices in dimension n - 5.
The lowest level is the least number of planes that have a cell of the arrangement on the inner side (same thing seen from the cells)."""
import collections, itertools, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def point(a, b, c):
    m = [[p[j] for j in range(4)] for p in (a, b, c)]
    d3 = lambda i, j, k: (m[0][i] * (m[1][j] * m[2][k] - m[1][k] * m[2][j]) - m[0][j] * (m[1][i] * m[2][k] - m[1][k] * m[2][i]) + m[0][k] * (m[1][i] * m[2][j] - m[1][j] * m[2][i]))
    return d3(1, 2, 3), -d3(0, 2, 3), d3(0, 1, 3), -d3(0, 1, 2)


def check(planes, cells):
    """cells: bit masks, bit p set where plane p is positive.  Returns (sides, counts of inner planes at triple points, lowest level and its cells)"""
    n, cells, full = len(planes), set(cells), (1 << len(planes)) - 1
    pts = {}
    for t in itertools.combinations(range(n), 3):
        y = point(*(planes[i] for i in t))
        s = [sum(a * b for a, b in zip(planes[q], y)) for q in range(n)]
        assert all(s[q] or q in t for q in range(n)), 'four planes through one point'
        pts[t] = sum(1 << q for q in range(n) if s[q] > 0)
    # the inner side of a plane: a solid cell next to an empty one across the plane
    side = {}
    for t, m in pts.items():
        base = sum(1 << i for i in t)
        for mm in (m, full ^ m ^ base):
            for o in range(8):
                c = mm | sum((o >> k & 1) << t[k] for k in range(3))
                if c in cells:
                    for p in t:
                        if c ^ (1 << p) not in cells:
                            assert side.setdefault(p, c >> p & 1) == c >> p & 1, 'solid on both sides of plane %d' % p
    flip = sum(1 << p for p in range(n) if not side[p])
    counts, lowest = collections.Counter(), collections.defaultdict(set)
    for t, m in pts.items():
        base = sum(1 << i for i in t)
        for mm in (m, full ^ m ^ base):
            q = (mm ^ flip) & ~base & full
            counts[bin(q).count('1')] += 1
            lowest[bin(q).count('1')].add(q)
    low = min(lowest)
    return side, dict(sorted(counts.items())), (low, len(lowest[low]))


def main(argv):
    jobs = []
    if argv[0] == 'rule':
        for size in argv[1:]:
            with tempfile.TemporaryDirectory() as d:
                f = os.path.join(d, 'x.json')
                subprocess.run([sys.executable, os.path.join(HERE, '../../experiments/E-261222-04-the-rule/rule.py'), size, f], check=True, stdout=subprocess.DEVNULL)
                jobs.append(('rule ' + size, json.load(open(f))))
    else:
        jobs = [(os.path.basename(f), json.load(open(f))) for f in argv]
    for name, d in jobs:
        planes = [tuple(int(x) for x in p) for p in d['planes']]
        n = len(planes)
        _, counts, low = check(planes, d['cells'])
        good = set(counts) <= {(n - 4) // 2, (n - 2) // 2} if n % 2 == 0 else set(counts) <= {(n - 5) // 2, (n - 3) // 2, (n - 1) // 2}
        print('%-28s n = %2d  %s  inner planes at the triple points: %s' % (name, n, 'balanced    ' if good else 'not balanced', counts))


if __name__ == '__main__':
    main(sys.argv[1:])
