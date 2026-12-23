"""All systems of m pieces with n planes up to the names of planes and pieces: every plane is a non-empty set of pieces, every piece has one of the allowed sizes, no piece lies inside another one.
systems(n, m, sizes) -> list of lists of strings (planes a, b, ...), the piece with the planes 0..3 first if there is a tetrahedron"""
import functools, itertools, sys


def systems(n, m, sizes):
    V = list(range(1, 1 << m)); perms = list(itertools.permutations(range(m))); image = [[sum(1 << p[i] for i in range(m) if v >> i & 1) for v in range(1 << m)] for p in perms]; big, small = max(sizes), min(sizes); seen, out = set(), []
    def go(i, left, size, chosen):
        if not left:
            if all(s in sizes for s in size) and all(any(v >> a & 1 and not v >> b & 1 for v in chosen) for a in range(m) for b in range(m) if a != b):
                key = min(tuple(sorted(im[v] for v in chosen)) for im in image)
                if key not in seen: seen.add(key); out.append(key)
            return
        if i == len(V): return
        if any(small - s > left for s in size): return
        v = V[i]; t = [size[k] + (v >> k & 1) for k in range(m)]
        if max(t) <= big: go(i, left - 1, t, chosen + [v])
        go(i + 1, left, size, chosen)
    go(0, n, [0] * m, [])
    res = []
    for key in out:
        T = [[p for p, v in enumerate(key) if v >> k & 1] for k in range(m)]; T.sort(key=len); name = {p: i for i, p in enumerate(T[0] + [p for p in range(n) if p not in T[0]])}; res.append([''.join(str(x) for x in sorted(name[p] for p in t)) for t in T])
    return res


if __name__ == '__main__':
    for n, m, sizes in ((7, 3, (4, 5)), (8, 4, (4,)), (8, 4, (4, 5)), (9, 4, (4, 5)), (9, 5, (4,))): R = systems(n, m, sizes); print(n, 'planes,', m, 'pieces of', sizes, ':', len(R), R[0])
