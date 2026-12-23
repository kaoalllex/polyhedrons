"""The local statements of PROOF.md, section 5, by complete enumeration over the states (no geometry).

(1) No line on two sheets has a diagonal pattern: solid and empty cells never alternate around it.
(2) Every triple point that section 5 lists has the number of edges stated there: 3 for a vertex, 0 or 2 otherwise, and its solid octants and
    its empty octants are both connected."""
import itertools

ST = 'OWCI'


def solid(s):
    return 'C' not in s and list(s) != ['I'] * 4 and all('W' in (s[a], s[b]) or s[a] == s[b] == 'I' for a, b in ((0, 3), (1, 2)))


def lines():
    """(1): four cells around a line in cyclic order"""
    seen = 0
    for X, Y in itertools.combinations(range(4), 2):
        rest = [Z for Z in range(4) if Z not in (X, Y)]
        for a, b, c, d in itertools.product(ST, repeat=4):
            for o in itertools.product(ST, repeat=2):
                def f(x, y):
                    s = [None] * 4
                    s[X], s[Y], s[rest[0]], s[rest[1]] = x, y, o[0], o[1]
                    return solid(s)
                seen += 1
                assert [f(a, c), f(b, c), f(b, d), f(a, d)] not in ([1, 0, 1, 0], [0, 1, 0, 1]), (X, Y, a, b, c, d, o)
    return seen                                                       # two sheets of one bundle: the values are a, a, b, c


def connected(S):
    S = set(S)
    todo = [S.pop()] if S else []
    while todo:
        o = todo.pop()
        for z in (1, 2, 4):
            if o ^ z in S:
                S.remove(o ^ z)
                todo.append(o ^ z)
    return not S


def edges(on):
    """on: the solid octants, bit z set on the positive side of plane z; number of edges at the point"""
    assert connected(on) and connected(set(range(8)) - on)
    e = 0
    for z in (1, 2, 4):
        a, b = [w for w in (1, 2, 4) if w != z]
        for side in (0, z):
            e += sum(side | t in on for t in (0, a, b, a | b)) % 2
    return e


def two_one(X, U, fixed, x, u):
    """sheets i < j of X (states x = i, j, behind both) and one sheet of U (states u = outer, inner)"""
    on = set()
    for o in range(8):
        s = dict(fixed)
        s[X] = x[0] if not o & 1 else x[1] if not o & 2 else x[2]
        s[U] = u[o >> 2 & 1]
        if solid([s[Y] for Y in range(4)]):
            on.add(o)
    return edges(on)


def main():
    pairs, points = lines(), 0
    for X in range(4):
        Y, Z, P = X ^ 1, X ^ 2, X ^ 3
        sheets = [(a, b) for a, b in (('O', 'W'), ('W', 'C'), ('C', 'W'), ('W', 'I'))]        # what a sheet separates in a full bundle
        for u in sheets:
            first, last = u[0] == 'O', u[1] == 'I'
            for i in ('OWI', 'WCI', 'CWI'):                                                    # sheets i, i+1 where v_(i+1) < 0
                odd = i != 'WCI'
                points += 1
                assert two_one(X, Y, {Z: 'I', P: 'I'}, i, u) == (3 if not odd or last else 2)
                assert two_one(X, P, {Y: 'I', Z: 'I'}, i, u) == (3 if not odd or first or last else 0 if i == 'OWI' else 2)
                if i != 'OWI':
                    assert two_one(X, Z, {Y: 'O', P: 'I'}, i, u) == (2 if odd else 3)
        for b, c in (('W', 'C'), ('C', 'W'), ('W', 'I')):                                      # sheets 1, j of X at E2, sheets 1 and 2 of Z
            points += 2
            assert two_one(X, Z, {Y: 'I', P: 'O'}, ('O', b, c), ('O', 'W')) == 3
            assert two_one(X, Z, {Y: 'I', P: 'O'}, ('O', b, c), ('W', 'I')) == 2
        for x in sheets:                                                                       # the corner L_X = 1: sheets (Y, i), (Z, 1), (P, j)
            for y in sheets:
                on = set()
                for o in range(8):
                    s = {X: 'I', Y: x[o & 1], Z: 'OI'[o >> 1 & 1], P: y[o >> 2]}
                    if solid([s[V] for V in range(4)]):
                        on.add(o)
                points += 1
                assert edges(on) == (3 if x == ('W', 'I') else 0 if y == ('W', 'I') else 2)
        for a in 'OWC':                                                                        # three sheets i, i+1, j of X: P = O, Y = Z = I
            b = 'C' if a == 'W' else 'W'
            for c, d in (('W', 'C'), ('C', 'W'), ('W', 'I')):
                on = set()
                for o in range(8):
                    x = a if not o & 1 else b if not o & 2 else c if not o & 4 else d
                    if solid([{X: x, Y: 'I', Z: 'I', P: 'O'}[V] for V in range(4)]):
                        on.add(o)
                points += 1
                assert edges(on) == 3
    print('lines: %d state patterns, none diagonal; triple points: %d state patterns, numbers of edges as listed' % (pairs, points))


if __name__ == '__main__':
    main()
