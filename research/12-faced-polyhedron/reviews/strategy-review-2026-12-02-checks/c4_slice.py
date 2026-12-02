"""Cross-review 2026-12-02 (Claude), session checks for the draft's C4 slice; not ledger evidence.

K1  automorphisms of the two known (8, 3) maps (E-261117-04 maps/stageA.json), both senses, by face cycle type.
K2  the guarded adjacent-swap multiplicity key (E-261123-02 PLAN definition, own code) on both known maps:
    |Aut(M)| of the multiplicity matrix against the number of surviving labellings and distinct words.
K3  the 42122 admissible (8, 3) classes (E-261123-01) filtered by family, automorphisms of either sense: C4 = an
    element of face cycle type (4, 4); V4 = a Klein four group of free involutions on faces.
K4  the draft's construction under the fixed group (C4 = <(0123)(4567)>, V4 = <(01)(23)(45)(67), (02)(13)(46)(57)>):
    triple orbits, pair tests, matchings invariant under each pair stabilizer, face walks, orientability, classes
    up to relabelling and reversal; genus 3 compared with K3, genus 4 counted.
Own map code throughout (side darts: rot = next side of the face, alpha = the same edge on the other face).
Usage: python -I c4_slice.py <research root> <out dir> [processes]
"""
import itertools
import json
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

F = 8
SIGMA = (1, 2, 3, 0, 5, 6, 7, 4)
GROUPS = {'C4': [(0, 1, 2, 3, 4, 5, 6, 7), SIGMA, (2, 3, 0, 1, 6, 7, 4, 5), (3, 0, 1, 2, 7, 4, 5, 6)],
          'V4': [(0, 1, 2, 3, 4, 5, 6, 7), (1, 0, 3, 2, 5, 4, 7, 6), (2, 3, 0, 1, 6, 7, 4, 5), (3, 2, 1, 0, 7, 6, 5, 4)]}


# ----------------------------------------------------------------------------- maps from links

def sides(links):
    darts = [(f, k) for f in range(len(links)) for k in range(len(links[f]))]
    idx = {d: n for n, d in enumerate(darts)}
    rot = [idx[(f, (k + 1) % len(links[f]))] for f, k in darts]
    alpha = []
    for f, k in darts:
        L = links[f]
        w, a, b = L[k], L[k - 1], L[(k + 1) % len(L)]
        O = links[w]
        m = [j for j in range(len(O)) if O[j] == f and O[j - 1] == b and O[(j + 1) % len(O)] == a]
        assert len(m) == 1, ('side pairing not unique or links not coherent', f, k)
        alpha.append(idx[(w, m[0])])
    assert all(alpha[alpha[d]] == d != alpha[d] for d in range(len(darts)))
    return rot, alpha, [f for f, _ in darts]


def inverse(p):
    q = [0] * len(p)
    for i, x in enumerate(p):
        q[x] = i
    return q


def autos(rot, alpha, face):
    """All automorphisms as (sense, face permutation); sense -1 = orientation-reversing."""
    n = len(rot)
    irot = inverse(rot)
    size = Counter(face)
    out = []
    for sense, trot in ((1, rot), (-1, irot)):
        for r in range(n):
            if size[face[r]] != size[face[0]]:
                continue
            f = [-1] * n
            f[0] = r
            stack, ok = [0], True
            while stack and ok:
                d = stack.pop()
                e = f[d]
                for a, b in ((rot[d], trot[e]), (alpha[d], alpha[e])):
                    if f[a] == -1:
                        f[a] = b
                        stack.append(a)
                    elif f[a] != b:
                        ok = False
                        break
            if ok and -1 not in f and len(set(f)) == n:
                perm = [None] * F
                for d in range(n):
                    assert perm[face[d]] in (None, face[f[d]])
                    perm[face[d]] = face[f[d]]
                out.append((sense, tuple(perm)))
    return out


def cycle_type(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i in seen:
            continue
        c, j = 0, i
        while j not in seen:
            seen.add(j)
            j = p[j]
            c += 1
        out.append(c)
    return tuple(sorted(out, reverse=True))


def canon(rot, alpha, face):
    """Min BFS code over starts on the largest faces and both senses: a class invariant up to relabelling and reversal."""
    n = len(rot)
    irot = inverse(rot)
    size = Counter(face)
    big = max(size.values())
    starts = [d for d in range(n) if size[face[d]] == big]
    best = None
    for R in (rot, irot):
        for s in starts:
            num = [-1] * n
            num[s] = 0
            order = [s]
            code = []
            i = 0
            while i < len(order):
                d = order[i]
                for e in (R[d], alpha[d]):
                    if num[e] == -1:
                        num[e] = len(order)
                        order.append(e)
                code.append(num[R[d]])
                code.append(num[alpha[d]])
                if best is not None and code > best[:len(code)]:
                    break
                i += 1
            else:
                assert len(order) == n
                if best is None or code < best:
                    best = code
    return tuple(best)


def mult(links):
    M = [[0] * F for _ in range(F)]
    for i in range(F):
        for j in links[i]:
            M[i][j] += 1
    return M


# ----------------------------------------------------------------------------- K2: the M key

def key(M, p):
    return [M[p[a]][p[b]] for a, b in itertools.combinations(range(F), 2)]


def survivors(M):
    size = [sum(r) for r in M]
    out = []
    for p in itertools.permutations(range(F)):
        s = [size[x] for x in p]
        if any(s[a] < s[a + 1] for a in range(F - 1)):
            continue
        k = key(M, p)
        ok = True
        for a in range(F - 1):
            if s[a] != s[a + 1]:
                continue
            q = list(p)
            q[a], q[a + 1] = q[a + 1], q[a]
            if key(M, q) < k:
                ok = False
                break
        if ok:
            out.append(tuple(k))
    return out


def aut_matrix(M):
    return sum(all(M[p[i]][p[j]] == M[i][j] for i in range(F) for j in range(F))
               for p in itertools.permutations(range(F)))



# ----------------------------------------------------------------------------- K3: census filter

def compose(p, q):
    return tuple(p[q[i]] for i in range(F))


def in_family(perms, group):
    """C4: an element of cycle type (4, 4); V4: two commuting free involutions whose product is a free involution."""
    if group == 'C4':
        return any(cycle_type(p) == (4, 4) for p in perms)
    inv = [p for p in perms if cycle_type(p) == (2, 2, 2, 2)]
    s = set(inv)
    return any(p != q and compose(p, q) == compose(q, p) and compose(p, q) in s for p in inv for q in inv)


PERMS = {t: [p for p in itertools.permutations(range(F)) if cycle_type(p) == t] for t in ((4, 4), (2, 2, 2, 2))}


def census_member(args):
    links, group = args
    size = [len(l) for l in links]
    M = mult(links)
    t = (4, 4) if group == 'C4' else (2, 2, 2, 2)
    cand = [p for p in PERMS[t] if all(size[p[i]] == size[i] for i in range(F))
            and all(M[p[i]][p[j]] == M[i][j] for i in range(F) for j in range(i + 1, F))]
    if not cand or (group == 'V4' and len(cand) < 3):
        return None
    rot, alpha, face = sides(links)
    A = autos(rot, alpha, face)
    if not in_family({p for _, p in A}, group):
        return None
    return dict(canon=canon(rot, alpha, face), sizes=sorted(size, reverse=True),
                senses=sorted({s for s, p in A if cycle_type(p) == t}))


# ----------------------------------------------------------------------------- K4: the construction

def act(g, x):
    return tuple(sorted(g[i] for i in x))


def matchings(items):
    if not items:
        yield []
        return
    a = items[0]
    for k in range(1, len(items)):
        rest = items[1:k] + items[k + 1:]
        for m in matchings(rest):
            yield [(a, items[k])] + m


def move(g, m):
    return sorted(tuple(sorted((act(g, a), act(g, b)))) for a, b in m)


def build(T, edges):
    """Face walks, orientation and links from triples T and edges {pair: [(t, u), ...]}; None if invalid."""
    nbr = {}
    for (i, j), es in edges.items():
        for t, u in es:
            nbr[(t, (i, j))] = u
            nbr[(u, (i, j))] = t
    walks = {}
    for i in range(F):
        Ti = [t for t in T if i in t]
        t0 = Ti[0]
        b = [x for x in t0 if x != i][1]
        seq, t, out = [], t0, b
        while True:
            u = nbr[(t, tuple(sorted((i, out))))]
            seq.append((t, u, out))
            t, out = u, [x for x in u if x not in (i, out)][0]
            if t == t0 or len(seq) > len(Ti):
                break
        if t != t0 or len(seq) != len(Ti):
            return None
        walks[i] = seq
    dirs = {}
    for i, seq in walks.items():
        for t, u, j in seq:
            dirs.setdefault(frozenset((t, u)), {})[i] = 1 if t < u else -1
    s = {0: 1}
    todo = [0]
    while todo:
        i = todo.pop()
        for t, u, j in walks[i]:
            d = dirs[frozenset((t, u))]
            want = -s[i] * d[i] * d[j]
            if j in s:
                if s[j] != want:
                    return None
            else:
                s[j] = want
                todo.append(j)
    assert len(s) == F
    return [[j for _, _, j in walks[i]][::s[i]] for i in range(F)]


def subset_units(genus, G):
    triples = list(itertools.combinations(range(F), 3))
    orbits, seen = [], set()
    for t in triples:
        if t not in seen:
            o = sorted({act(g, t) for g in G})
            assert len(o) == 4
            seen.update(o)
            orbits.append(o)
    assert len(orbits) == 14
    k = (2 * (F - 2 + 2 * genus)) // 4
    pairs = list(itertools.combinations(range(F), 2))
    reps, seenp = [], set()
    for p in pairs:
        if p not in seenp:
            seenp.update(act(g, p) for g in G)
            reps.append(p)
    units, n_sub, bound = [], 0, 0
    for S in itertools.combinations(range(14), k):
        n_sub += 1
        T = sorted(t for o in S for t in orbits[o])
        cnt = {p: sum(1 for t in T if p[0] in t and p[1] in t) for p in pairs}
        if all(c > 0 and c % 2 == 0 for c in cnt.values()):
            b = 1
            for p in reps:
                b *= {2: 1, 4: 3, 6: 15}[cnt[p]]
            bound += b
            units.append(T)
    return dict(subsets=n_sub, passing=len(units), bound=bound, pair_orbits=len(reps)), units, reps


def unit_classes(args):
    T, reps, group = args
    G = GROUPS[group]
    per_rep = []
    for p in reps:
        Tp = [t for t in T if p[0] in t and p[1] in t]
        stab = [g for g in G[1:] if act(g, p) == p]
        per_rep.append((p, [m for m in matchings(Tp) if all(move(g, m) == move(G[0], m) for g in stab)]))
    out, choices, valid = {}, 0, 0
    for combo in itertools.product(*[ok for _, ok in per_rep]):
        choices += 1
        edges = {}
        for (p, _), m in zip(per_rep, combo):
            for g in G:
                q, em = act(g, p), move(g, m)
                assert edges.setdefault(q, em) == em
        links = build(T, edges)
        if links is None:
            continue
        valid += 1
        rot, alpha, face = sides(links)
        c = canon(rot, alpha, face)
        if c not in out:
            A = autos(rot, alpha, face)
            assert in_family({q for _, q in A}, group), 'constructed map outside the family'
            t = (4, 4) if group == 'C4' else (2, 2, 2, 2)
            out[c] = dict(links=links, senses=sorted({s for s, q in A if cycle_type(q) == t}),
                          sizes=sorted((len(l) for l in links), reverse=True), aut=len(A))
    return choices, valid, out


def construct(genus, group, procs):
    head, units, reps = subset_units(genus, GROUPS[group])
    with Pool(procs) as pool:
        res = pool.map(unit_classes, [(T, reps, group) for T in units], chunksize=1)
    classes = {}
    for _, _, out in res:
        for c, r in out.items():
            classes.setdefault(c, r)
    head.update(invariant_matching_choices=sum(r[0] for r in res), valid_surfaces=sum(r[1] for r in res),
                classes=len(classes))
    return head, classes


def summary(rows):
    return dict(senses=sorted(Counter(tuple(r['senses']) for r in rows).items()),
                sizes=sorted(Counter(tuple(r['sizes']) for r in rows).items()))


# ----------------------------------------------------------------------------- main

def main():
    root, out = Path(sys.argv[1]), Path(sys.argv[2])
    procs = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    out.mkdir(parents=True, exist_ok=True)
    report = {}
    stage_a = json.loads((root / 'experiments/E-261117-04-equivelar-price-pilot/maps/stageA.json').read_text())['maps']
    known = {r['known']: [list(l) for l in r['links']] for r in stage_a if r.get('known')}
    known_canon = {}
    for name, links in known.items():
        rot, alpha, face = sides(links)
        A = autos(rot, alpha, face)
        known_canon[name] = canon(rot, alpha, face)
        M = mult(links)
        surv = survivors(M)
        report['K1_' + name] = dict(
            aut_plus=sum(s == 1 for s, _ in A), aut_minus=sum(s == -1 for s, _ in A),
            by_sense_and_cycle_type=sorted([s, ''.join(map(str, c)), n]
                                           for (s, c), n in Counter((s, cycle_type(p)) for s, p in A).items()),
            c4_44_elements=sorted([s, list(p)] for s, p in A if cycle_type(p) == (4, 4)),
            in_C4=in_family({p for _, p in A}, 'C4'), in_V4=in_family({p for _, p in A}, 'V4'))
        report['K2_' + name] = dict(aut_M=aut_matrix(M), survivors=len(surv), distinct_words=len(set(surv)),
                                    per_word=sorted(Counter(surv).values()))
    census = json.loads((root / 'experiments/E-261123-01-full-8-3-classification/results/census_8_3/'
                         'admissible_8_3.json').read_text())['maps']
    for group in ('C4', 'V4'):
        with Pool(procs) as pool:
            flags = pool.map(census_member, [(m['links'], group) for m in census], chunksize=200)
        k3 = {f['canon']: f for f in flags if f}
        report['K3_' + group] = dict(admissible=len(census), members=len(k3), **summary(k3.values()),
                                     known_inside={n: c in k3 for n, c in known_canon.items()})
        for genus in (3, 4):
            head, classes = construct(genus, group, procs)
            head.update(**summary(classes.values()), aut=sorted(Counter(r['aut'] for r in classes.values()).items()))
            if genus == 3:
                head.update(equal_to_K3=set(classes) == set(k3), only_construction=len(set(classes) - set(k3)),
                            only_census=len(set(k3) - set(classes)),
                            known_inside={n: c in classes for n, c in known_canon.items()})
            report['K4_%s_genus_%d' % (group, genus)] = head
            (out / ('%s_classes_8_%d.json' % (group, genus))).write_text(
                json.dumps([r['links'] for r in classes.values()]) + '\n')
    (out / 'c4_slice.json').write_text(json.dumps(report, indent=1) + '\n')
    for k, v in report.items():
        print(k, json.dumps(v))


if __name__ == '__main__':
    main()
