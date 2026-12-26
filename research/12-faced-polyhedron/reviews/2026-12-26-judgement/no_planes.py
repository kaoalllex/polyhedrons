"""The eight sign patterns around the 12 known types with 11 faces have no planes: exact check of two short proofs.  Standard library only.

    python3 no_planes.py TYPES      the table written by `types closure`

Planes E e C c A a B b D d F; small letters are the images under the half-turn, F is its own image; |WXYZ| is the size of the determinant of four planes.
For planes a, b and four others c, d, e, f:  [abcd][abef] - [abce][abdf] + [abcf][abde] = 0.  If one of the three products has a sign of its own, it is larger in size than each of the others.
A list of such inequalities whose left sides have the same factors as the right sides says 1 > 1, so there are no planes with these signs."""
import collections
import itertools
import sys

NAMES = 'EeCcAaBbDdF'
INDEX = {q: i for i, q in enumerate(itertools.combinations(range(11), 4))}
# with the half-turn, where |EecB| = |EeCb| and |cBDd| = |CbDd|
TURN = 'EeCc EcBD > EecB ECcD | EeCb ECcD > EeCc ECbD | ECBD cBDd > EcBD CBDd | ECbD CBDd > ECBD CbDd'
# for any planes
ANY = ('EeCc EeBD > EeCD EecB | EeCb Ccbd > ECbd eCcb | EeCD eCbd > EeCb eCDd | EecB eCcD > EeCc ecBD | EebD ecBD > EeBD ecbD | ECAB CBDd > ECBD CABd | '
       'ECBb CABd > ECAB CBbd | ECBD CcBb > ECBb CcBD | ECbd eCDd > ECDd eCbd | ECDd BbDd > EbDd CBDd | EbDd ecbD > EebD cbDd | eCca CcBD > eCcD CcaB | '
       'eCcb CcaB > eCca CcBb | Ccab cbDd > Ccbd cabD | Cabd cabD > Ccab abDd | CBbd abDd > Cabd BbDd')


def sign(table, planes):
    swaps = sum(planes[i] > planes[j] for i in range(4) for j in range(i + 1, 4))
    return (-1) ** swaps * (1 if table[INDEX[tuple(sorted(planes))]] == '+' else -1)


def holds(table, big, small):
    """is |big| > |small| a consequence of one three-term relation with these signs?"""
    big, small = ([frozenset(map(NAMES.index, w)) for w in side] for side in (big, small))
    common = big[0] & big[1]
    assert len(common) == 2 and small[0] & small[1] == common and big[0] | big[1] == small[0] | small[1]
    a, b = sorted(common)
    c, d, e, f = sorted((big[0] | big[1]) - common)
    term = {frozenset((frozenset((a, b, *x)), frozenset((a, b, *y)))): s * sign(table, (a, b, *x)) * sign(table, (a, b, *y))
            for s, x, y in ((1, (c, d), (e, f)), (-1, (c, e), (d, f)), (1, (c, f), (d, e)))}
    own = term[frozenset(big)]
    return list(term.values()).count(own) == 1 and term[frozenset(small)] == -own


def name(word, image):
    """one name for a set of four planes, with image also for its image under the half-turn"""
    names = {''.join(sorted(word))}
    if image:
        names.add(''.join(sorted(c if c == 'F' else c.swapcase() for c in word)))
    return min(names)


def proof(table, text, image):
    left, right = collections.Counter(), collections.Counter()
    for line in text.split(' | '):
        big, small = (side.split() for side in line.split(' > '))
        if not holds(table, big, small):
            return False
        for words, count in ((big, left), (small, right)):
            count.update(name(w, image) for w in words)
    return left == right


bad = 0
for line in open(sys.argv[1]):
    number, solids, _, _, table = line.split()
    if number != '0':
        r = proof(table, TURN, True), proof(table, ANY, False)
        known = int(number) <= 12
        bad += r != (not known, not known)
        print('type %2s: %s; proof with the half-turn (4 lines) %s, for any planes (16 lines) %s' % (number, 'known planes' if known else 'signs only', *('applies' if x else 'does not apply' for x in r)))
print('OK: no planes for the eight sign patterns, no contradiction for the 12 known types' if not bad else 'FAILED for %d types' % bad)
sys.exit(bad > 0)
