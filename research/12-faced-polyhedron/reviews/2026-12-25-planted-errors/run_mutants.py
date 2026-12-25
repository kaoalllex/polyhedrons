#!/usr/bin/env python3
"""Mutation test of the CONTROLS of the two searches over all simple arrangements of nine planes.

Program 1 is search.hpp + solids9.cpp of E-261223-10, program 2 is second.cpp of E-261223-11.  Every mutant is a small,
plausible slip that makes one pruning or forcing rule a little too STRONG, so that true solids could be lost.  The question
is whether the controls would notice.  The script copies the sources into a work folder, applies each mutant as exact text
replacements (every old text must occur exactly once in the unchanged file), builds the mutant and runs the controls:

  C1  the 11 simple arrangements of 7 planes:   program 1 `solids9 text 7 LIST`, program 2 the reviewer's small.cpp;
      right answer: one solid, on arrangement 3 (Szilassi).
  C2  the 2,628 simple arrangements of 8 planes, as C1; right answer: one solid on each of the arrangements 2063 and 2132.
  C3  the 40 relaxed problems of controls.txt in the form each program checks them before every piece:
      program 1 `solids9 LIST controls.txt 0 0` (all 40), program 2 `second LIST controls.txt 0 0 0 40`; 180 solutions.
  C4  (with --new) the same 40 problems at each program's OWN goal for nine planes (the Euler sum at most -2, genus at
      least 3), not the goal 1 of the file.  Right answer: 21 solutions (genus 3) in problems 3, 21, 23, 26, 30 and none in
      the others.  Drivers: P1C3 with "own" (program 1) and C4P2 (program 2) below.
  C5  (with --new) the 40 problems at the goals 0 and -1 written into the controls file (80 problems, 255 solutions), so
      that every solution of genus 1 or 2 lies exactly at the bound once; checked like C3 by the unchanged drivers.
  C6  (with --new) every problem twice more, planes renamed i -> 8 - i and turned over so that one of its solutions lies
      in the first orientation class (sigma 0) or in the last one (sigma 255); 80 problems, 360 solutions, like C3.

C1/C2 pass if the set of solids (arrangement and solid cells; for program 2 arrangement and the count after the test for
infinity) equals that of the unchanged program; C3 to C6 pass if every problem has the wanted count (program 2 also checks
the run that stops at the first solution).  The wanted counts of C4 and C5 are the Euler sums of the 180 solutions found by
the unchanged program 1 at goal 1; program 2 reproduces them independently.  The unchanged programs must give the recorded
answers (and, with --new, pass C4 to C6), or the script stops.  A run that crashes or exceeds the time limit counts as
caught (the real runner would have stopped or stalled).  Each mutant is a hypothetical slip: none is in the code that ran.

usage: run_mutants.py REPO WORK [--only NAME,...] [--program 1|2] [--new] [--timeout SECONDS] [--force] [--list]
  REPO  the repository root (or its folder research/12-faced-polyhedron)
  WORK  a folder for copies, builds and results; results are cached per mutant (keyed by the hash of the mutated
        sources), so the table can be built in several short runs.  All builds and runs use `nice -n 19`, one at a time.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

NICE = ['nice', '-n', '19']
CXX = ['clang++', '-O3', '-march=native', '-std=c++17']
E08 = 'experiments/E-261223-08-all-solids-with-eight-faces'
E10 = 'experiments/E-261223-10-all-arrangements-of-nine-planes'
E11 = 'experiments/E-261223-11-nine-planes-second-program'
C4_WANT = {3: 4, 21: 8, 23: 4, 26: 4, 30: 1}          # genus-3 solutions of the 40 problems (Euler sum -2, the bound)
C5_WANT_M1 = [1, 1, 0, 9, 0, 1, 2, 1, 0, 0, 0, 0, 3, 0, 1, 0, 0, 2, 0, 0, 6, 10, 0, 4, 0, 3, 5, 6, 0, 2, 3, 7, 0, 1, 0, 0, 3, 0, 0, 4]
# (solutions of Euler sum <= -1 per problem; at goal 0 the counts are those of controls.txt, every Euler sum is <= 0)
# orientation class (sigma: the planes turned over) of the first solution of each problem, found by the unchanged program 1
FIRST_SIGMA = [224, 95, 62, 141, 53, 169, 80, 46, 33, 164, 48, 166, 45, 69, 143, 243, 127, 210, 246, 188,
               19, 40, 57, 164, 60, 20, 61, 107, 44, 69, 36, 85, 74, 132, 47, 91, 129, 245, 16, 149]

# name, program, rule, file, [(old, new), ...], what the slip does.  Rule numbers: see RULES.
MUTANTS = [
    # ---------------------------------------------------------------- program 1: search.hpp
    ('P1-01', 1, 'R1', 'search.hpp', [('for (int j = 0; j < CW; j++) DN[c ^ 1].w[j] = swap2(u.w[j]);', 'for (int j = 0; j < CW; j++) DN[c].w[j] = swap2(u.w[j]);')], 'down-set stored under c instead of its opposite c^1'),
    ('P1-02', 1, 'R2', 'search.hpp', [('if (npos[c] <= 3 && !s.O.has(c)) empty(s, c);', 'if (npos[c] <= 4 && !s.O.has(c)) empty(s, c);')], 'cells with 4 positive planes also forced empty'),
    ('P1-03', 1, 'R3', 'search.hpp', [('for (int d = 0; d < H; d++) window[j]', 'for (int d = 0; d < H - 1; d++) window[j]')], 'front half-circle of H-1 corners instead of H'),
    ('P1-04', 1, 'R3', 'search.hpp', [('m = old & window[cpos[c][j]];', 'm = old & window[cpos[c][0]];')], 'position of a front corner taken on its first line for all three lines'),
    ('P1-05', 1, 'R3', 'search.hpp', [('if (!(m & ~window[i] & FULL)) {', 'if (m & window[i]) {')], 'corner forced front if it is in SOME remaining window, not in all'),
    ('P1-06', 1, 'R5', 'search.hpp', [('Reg n = adj[p][r] & in & ~x; x |= n; f |= n; }', 'Reg n = adj[p][r] & in & ~x; x |= n; }')], 'flood does not continue from newly reached walls'),
    ('P1-07', 1, 'R5', 'search.hpp', [('if (good(s, p, x)) some = true; else bad |= x;', 'if (!some && good(s, p, x)) some = true; else bad |= x;')], 'only the first good component of a face kept'),
    ('P1-08', 1, 'R5', 'search.hpp', [('const Opt *u = uses[p][ctz(x)]; for (int q = 0; q < N; q++) r[q] |= u[q]; }', 'const Opt *u = uses[p][ctz(x)]; for (int q = 0; q < N - 1; q++) r[q] |= u[q]; }')], 'reach test forgets the last plane'),
    ('P1-09', 1, 'R5', 'search.hpp', [('Reg x = flood(p, s.FF[p] & -s.FF[p], s.PF[p]);', 'Reg x = flood(p, s.FF[p] & -s.FF[p], s.FF[p]);')], 'forced walls must be connected through forced walls only'),
    ('P1-10', 1, 'R4', 'search.hpp', [('else if (s.O.has(d)) s.FF[p] |= Reg(1) << k; }', 'else if (!s.I.has(d)) s.FF[p] |= Reg(1) << k; }')], 'wall forced as soon as its lower cell is not known solid'),
    ('P1-11', 1, 'R4', 'search.hpp', [('if (s.O.has(b) && !s.O.has(a)) empty(s, a);', 'if (!s.I.has(b) && !s.O.has(a)) empty(s, a);')], 'dropped wall: upper cell emptied when the lower is merely not solid'),
    ('P1-12', 1, 'R6', 'search.hpp', [('if (!o && !(open >> u->line & 1)) dead = true;', 'if (!(o & (o - 1)) && !(open >> u->line & 1)) dead = true;')], 'pair dead with one option left instead of none'),
    ('P1-13', 1, 'R6', 'search.hpp', [('allowed[l] |= Opt(1) << (4 * s + x + 2 * y) | Opt(1) << (4 * s + (1 - x) + 2 * (1 - y));', 'allowed[l] |= Opt(1) << (4 * s + x + 2 * y);')], 'reflex edges not allowed (convex only)'),
    ('P1-14', 1, 'R6', 'search.hpp', [('for (int s = 0; s < 2 * H; s++) allowed[l] |=', 'for (int s = 0; s < H; s++) allowed[l] |=')], 'edges only on the first half of each line circle'),
    ('P1-15', 1, 'R6', 'search.hpp', [('y = 1 ^ (sigma >> qa[l] & 1); allowed[l] = 0;', 'y = 1 ^ (sigma >> pa[l] & 1); allowed[l] = 0;')], 'inner side of the second plane read from the first'),
    ('P1-16', 1, 'R7', 'search.hpp', [('if (!(s.done >> l & 1) && !(s.opt[l] & (s.opt[l] - 1))) {', 'if (!(s.done >> l & 1) && pop(s.opt[l]) <= 2) {')], 'only-one rule fires with two options left'),
    ('P1-17', 1, 'R8', 'search.hpp', [('if (slack < 0) return false;', 'if (slack <= 0) return false;')], 'Euler bound: prune at equality'),
    ('P1-18', 1, 'R8', 'search.hpp', [('NEG[slack + 1]', 'NEG[slack]')], 'Euler forcing: negative cells of weight exactly -slack forced solid'),
    ('P1-19', 1, 'R8', 'search.hpp', [('POS[slack + 1]', 'POS[slack]')], 'Euler forcing: positive cells with w = slack forced empty'),
    ('P1-20', 1, 'R8', 'search.hpp', [('if (sum + left > goal) return; }', 'if (sum + left >= goal) return; }')], 'early Euler bound in go(): prune at equality'),
    ('P1-21', 1, 'R8', 'search.hpp', [('for (int k = 0; k < NK; k++) w[star[k]', 'for (int k = 0; k < NK / 2; k++) w[star[k]')], 'corner charges only for half of the corners ("both lifts counted twice")'),
    ('P1-22', 1, 'R8', 'search.hpp', [('- 2 * (sigma >> cplane[k][1] & 1) - 4 * (sigma >> cplane[k][2] & 1)]]--;', '- 2 * (sigma >> cplane[k][2] & 1) - 4 * (sigma >> cplane[k][1] & 1)]]--;')], 'corner charged to a wrong cell (two planes swapped)'),
    ('P1-23', 1, 'R8', 'search.hpp', [('- 6 * N + 11) / 12)', '- 6 * N + 12) / 12)')], 'GOAL rounded up once too often'),
    ('P1-24', 1, 'R9', 'search.hpp', [('for (int sg = 0; sg < S / 2; sg++)', 'for (int sg = 0; sg < S / 2 - 1; sg++)')], 'last orientation class skipped'),
    ('P1-25', 1, 'R9', 'search.hpp', [('for (int sg = 0; sg < S / 2; sg++)', 'for (int sg = 1; sg < S / 2; sg++)')], 'first orientation class (no plane turned) skipped'),
    ('P1-26', 1, 'R10', 'search.hpp', [('go(s, m, first, found); go(s, m, !first, found);', 'go(s, m, first, found); go(s, m, first, found);')], 'second branch repeats the first value'),
    ('P1-27', 1, 'R11', 'search.hpp', [('for (int t = 0; t < 8 && !ok; t++)', 'for (int t = 0; t < 7 && !ok; t++)')], 'final test: one corner orientation never tried'),
    ('P1-28', 1, 'R12', 'search.hpp', [('adj[p][a] |= Reg(1) << b; adj[p][b] |= Reg(1) << a; a = rid', 'adj[p][a] |= Reg(1) << b; a = rid')], 'wall adjacency of the first plane one-way only'),
    ('P1-29', 1, 'R12', 'search.hpp', [('uses[p][a][q] |= Opt(1) << o; uses[q][b][p] |= Opt(1) << o; }', 'uses[p][a][q] |= Opt(1) << o; }')], 'options not linked to the walls of the second plane'),
    # ---------------------------------------------------------------- program 2: second.cpp
    ('P2-01', 2, 'Q2', 'second.cpp', [('if(__builtin_popcount(r)<4){out.set(i);continue;}', 'if(__builtin_popcount(r)<5){out.set(i);continue;}')], 'cells with 4 positive planes also excluded'),
    ('P2-02', 2, 'Q4', 'second.cpp', [('goal=n==9?-2:n==8?-1:0;', 'goal=n==9?-3:n==8?-1:0;')], 'goal for nine planes one lower'),
    ('P2-03', 2, 'Q4', 'second.cpp', [('calls++;\n    if(e+left>goal)return false;', 'calls++;\n    if(e+left>=goal)return false;')], 'search(): bound prunes at equality'),
    ('P2-04', 2, 'Q4', 'second.cpp', [('left-=wt[a];\n      if(e+left>goal)return false;', 'left-=wt[a];\n      if(e+left>=goal)return false;')], 'search(): bound after a rejection prunes at equality'),
    ('P2-05', 2, 'Q4', 'second.cpp', [('if(e==goal){', 'if(e<=goal){')], 'finish(): positive cells forbidden below the goal too'),
    ('P2-06', 2, 'Q4', 'second.cpp', [('return (f<=goal&&solve(', 'return (f<goal&&solve(')], 'solve(): selection allowed only strictly below the goal'),
    ('P2-07', 2, 'Q4', 'second.cpp', [('for(int d=1;d<=3;d++)for(auto [t,z]:sub[d])wt[', 'for(int d=1;d<3;d++)for(auto [t,z]:sub[d])wt[')], 'weights without the corner charges'),
    ('P2-08', 2, 'Q4', 'second.cpp', [('for(;j<nn;j++){', 'for(;j<nn-1;j++){')], 'last negative cell never branched in search()'),
    ('P2-09', 2, 'Q5', 'second.cpp', [('if(!((c.hi|c.lo)&free))return false;', 'if(!(c.hi&free))return false;')], 'forbidden corner declared once the two-plus cells are decided'),
    ('P2-10', 2, 'Q6', 'second.cpp', [('for(int h=0;h<j;h++){', 'for(int h=0;h<j-1;h++){')], 'wall adjacency: the previous wall never compared'),
    ('P2-11', 2, 'Q6', 'second.cpp', [('f.label[j]|=r;f.label[h]|=r;', 'f.label[j]|=r;')], 'reached planes recorded on one wall of a pair only'),
    ('P2-12', 2, 'Q6', 'second.cpp', [('if(mandatory)return false;', 'return false;')], 'only the first component of possible walls tried'),
    ('P2-13', 2, 'Q6', 'second.cpp', [('if(final){', 'if(true){')], 'complement of the forced walls must be connected at every node'),
    ('P2-14', 2, 'Q7', 'second.cpp', [('for(;j<2*(n-2);j++){', 'for(;j<n-2;j++){'), ('if(j==2*(n-2))return false;', 'if(j==n-2)return false;')], 'edge looked for on half of each line circle'),
    ('P2-15', 2, 'Q7', 'second.cpp', [('!(in.has(b)&&out.has(c))&&!(in.has(c)&&out.has(b))){', '!in.has(b)&&!in.has(c)){')], 'reflex edges not allowed (mixed quarters must be empty)'),
    ('P2-16', 2, 'Q8', 'second.cpp', [('for(flip=0;flip<(1<<(n-1));flip++){', 'for(flip=0;flip<(1<<(n-1))-1;flip++){')], 'last orientation class skipped'),
    ('P2-17', 2, 'Q8', 'second.cpp', [('for(flip=0;flip<(1<<(n-1));flip++){', 'for(flip=1;flip<(1<<(n-1));flip++){')], 'first orientation class skipped'),
    ('P2-18', 2, 'Q3', 'second.cpp', [('if(flip>>k&1){a=a&~pos[k];v=v&nonpos[k];}', 'if(flip>>k&1){a=a&~pos[k];v=v&nonneg[k];}')], 'corners of a cone: copy-paste sign on turned planes'),
    ('P2-19', 2, 'Q1', 'second.cpp', [('d=d&(flip>>k&1?pos[k]:~pos[k]);', 'd=d&(flip>>k&1?~pos[k]:pos[k]);')], 'down-set of a rejected cell with inverted sides'),
    ('P2-20', 2, 'Q9', 'second.cpp', [('int d=__builtin_ctz(all^sub[3][j].z);', 'int d=__builtin_ctz(all^z);')], 'test for infinity: fourth plane read from the consumed z'),
    ('P2-21', 2, 'Q10', 'second.cpp', [('return (f<=goal&&solve(in|up[choice],out|block[choice],f))||solve(in,out|down[choice],e);', 'return f<=goal?solve(in|up[choice],out|block[choice],f):solve(in,out|down[choice],e);')], 'branch: rejection tried only when selection is over the goal'),
]

RULES = {
    'R1': 'upward closure, opposite of a solid cell empty', 'R2': 'infinity: <= 3 positive planes empty',
    'R3': 'front corners, star of the opposite corner empty, windows of H corners', 'R4': 'walls: dropped / forced / equal cells',
    'R5': 'one connected face that reaches all planes (flood, good)', 'R6': 'every pair keeps a possible edge (options)',
    'R7': 'only possibility left is an edge', 'R8': 'Euler sum: weights, GOAL, slack, early bound',
    'R9': 'orientations: star-shaped and opposite skipped', 'R10': 'branching and leaf', 'R11': 'final test of a full solution (controls only)',
    'R12': 'geometry tables (adjacency, options)',
    'Q1': 'up/down closure', 'Q2': 'infinity: < 4 positive planes out', 'Q3': 'no opposite corners in two cones (block)',
    'Q4': 'Euler sum: weights, goal, bounds, finish', 'Q5': 'forbidden corner', 'Q6': 'connected faces reaching all planes, final complement',
    'Q7': 'every pair keeps a possible edge', 'Q8': 'orientations skipped', 'Q9': 'test for infinity (controls only)',
    'Q10': 'branching and early returns',
}

P1C3 = r'''// Program 1 on every problem of a controls file, one line each: index, wanted, found (sets that pass the full test).
// usage: p1c3 CONTROLS [own]     own: the goal of the program for nine planes (GOAL), not the goal of the file
#include "search.hpp"
#include <string>
int main(int argc, char **a) {
  static Search<9> X; FILE *f = fopen(a[1], "r"); if (!f) return 2; char line[1000]; int k = 0, wrong = 0;
  while (fgets(line, sizeof line, f)) { char s[200]; unsigned long long open; int goal; long want; if (sscanf(line, "%199s %llu %d %ld", s, &open, &goal, &want) != 4) return 3;
    OM A = read_om(9, s); X.open = open; X.goal = argc > 2 ? X.GOAL : goal; long got = 0;
    X.all(A, [&](const Search<9>::St &t) { auto r = X.test(A, t.I); got += r.discs && r.corners && r.bounded; });
    printf("%d %ld %ld\n", k++, want, got); wrong += got != want; }
  printf("wrong %d\n", wrong); return wrong ? 1 : 0;
}
'''
# C4 for program 2: the problems at the goal that make() sets for nine planes (the file's goal is not used)
C4P2 = r'''// Program 2 on every problem of a controls file at its own goal for nine planes: index, wanted, found, found by the run that stops.
#define main driver
#include "second.cpp"
#undef main
int main(int argc, char **a) {
  FILE *f = fopen(a[1], "r"); if (!f) return 2; char text[1000]; int k = 0, wrong = 0;
  while (fgets(text, sizeof text, f)) { char s[200]; unsigned long long open; int goal; long want; if (sscanf(text, "%199s %llu %d %ld", s, &open, &goal, &want) != 4) return 3;
    OM A = readSigns(s); Test t{}; t.make(A); t.count = true;
    int l = 0; for (int p = 0; p < 9; p++) for (int q = p + 1; q < 9; q++, l++) if (open >> l & 1) { t.need[p] &= ~(1 << q); t.need[q] &= ~(1 << p); }
    Test u = t; u.count = false; bool first = u.run() && !u.kept.empty(); t.run();
    printf("%d %ld %ld %d\n", k++, want, t.viableFinite, (int)first); wrong += t.viableFinite != want || first != (want > 0); }
  printf("wrong %d\n", wrong); return wrong ? 1 : 0;
}
'''


def orbit_copies(lines):
    """C6: each problem renamed i -> 8 - i, turned so that its first solution has sigma 0, and so that it has sigma 255"""
    from itertools import combinations
    quads, pairs, n = list(combinations(range(9), 4)), list(combinations(range(9), 2)), 9
    pi = [n - 1 - i for i in range(n)]                                # new name of old plane i (an involution)
    out = []
    for (signs, op, goal, want), sg in zip(lines, FIRST_SIGMA):
        old = {q: (1 if c == '+' else -1) for q, c in zip(quads, signs)}
        for flip in (sg, sg ^ 1 << pi.index(n - 1)):                 # turned: sigma -> sigma ^ flip, i.e. 0, or {8} = 255 after the renaming
            new = []
            for Q in quads:
                a = [pi[x] for x in Q]
                v = old[tuple(sorted(a))] * (-1) ** sum(a[i] > a[j] for i in range(4) for j in range(i + 1, 4)) * (-1) ** sum(flip >> x & 1 for x in a)
                new.append('+' if v > 0 else '-')
            o = sum(1 << pairs.index(tuple(sorted((pi[p], pi[q])))) for l, (p, q) in enumerate(pairs) if int(op) >> l & 1)
            out.append('%s %d %s %s\n' % (''.join(new), o, goal, want))
    return ''.join(out)


def run(cmd, timeout, stdin=None, env=None):
    """one process under nice; returns (status, stdout, stderr) with status 'ok', 'exit N' or 'timeout'"""
    try:
        p = subprocess.run(NICE + cmd, stdin=stdin, capture_output=True, text=True, timeout=timeout, env=env)
    except subprocess.TimeoutExpired:
        return 'timeout', '', ''
    return ('ok' if p.returncode == 0 else 'exit %d' % p.returncode), p.stdout, p.stderr


def build(out, src, include, timeout=300):
    st, o, e = run(CXX + ['-I', str(include), '-o', str(out), str(src)], timeout)
    if st != 'ok':
        raise SystemExit('build failed: %s\n%s' % (src, e[-3000:]))


# ------------------------------------------------------------------ controls of program 1
def p1_lists(d, inputs, n, timeout):
    st, out, err = run([str(d / 'solids9'), 'text', str(n), str(inputs / ('planes%d.txt' % n))], timeout)
    if st != 'ok':
        return {'status': st}
    sols, leaves, dec = [], 0, json.JSONDecoder()
    for line in out.splitlines():
        m = re.match(r'arrangement (\d+) (.*)$', line)
        if not m:
            continue
        rest = m.group(2)
        while rest:
            obj, k = dec.raw_decode(rest)
            rest = rest[k:]
            leaves += 1
            if obj['discs'] and obj['corners'] and obj['bounded']:
                sols.append([int(m.group(1)), sorted(obj['cells'])])
    return {'status': 'ok', 'solids': sorted(sols), 'leaves': leaves}


def p1_controls(d, inputs, timeout, name='controls.txt', count=40, total=180):
    st, out, err = run([str(d / 'solids9'), str(inputs / 'empty.bin'), str(inputs / name), '0', '0'], timeout)
    if st == 'ok':
        r = json.loads(out)
        if r['controls'] == count and r['controls_wrong'] == 0 and r['control_solutions'] == total:
            return {'status': 'ok'}
    if st == 'timeout' or 'a control is wrong' not in err:
        return {'status': st if st != 'ok' else 'exit 0, wrong output', 'stderr': err[-200:]}
    ensure(d, 'p1c3')                                               # which problems are wrong
    st2, out2, _ = run([str(d / 'p1c3'), str(inputs / name)], timeout)
    bad = [l.split() for l in out2.splitlines() if l[:1].isdigit()]
    return {'status': 'wrong', 'wrong': [[int(a), int(b), int(c)] for a, b, c in bad if b != c]}


def p1_c4(d, inputs, timeout):
    st, out, _ = run([str(d / 'p1c3'), str(inputs / 'controls-c4.txt'), 'own'], timeout)
    if st == 'timeout':
        return {'status': st}
    bad = [l.split() for l in out.splitlines() if l[:1].isdigit()]
    wrong = [[int(a), int(b), int(c)] for a, b, c in bad if b != c]
    return {'status': 'ok' if st == 'ok' and len(bad) == 40 else ('wrong' if wrong else st), 'wrong': wrong}


# ------------------------------------------------------------------ controls of program 2
def p2_lists(d, inputs, n, timeout):
    with open(inputs / ('planes%d.txt' % n)) as f:
        st, out, err = run([str(d / 'small2')], timeout, stdin=f)
    if st != 'ok':
        return {'status': st}
    rows = [list(map(int, l.split())) for l in out.splitlines() if l.strip()]
    return {'status': 'ok', 'solids': sorted([i, fin] for i, v, fin in rows if fin > 0), 'viable': sorted(rows)}


def p2_controls(d, inputs, timeout, name='controls.txt', count=40):
    env = dict(os.environ, SHOW='1')
    st, out, err = run([str(d / 'second'), str(inputs / 'empty.bin'), str(inputs / name), '0', '0', '0', str(count)], timeout, env=env)
    if st == 'timeout':
        return {'status': st}
    wrong = []
    for l in err.splitlines():
        m = re.match(r'control (\d+): (\d+), wanted (\d+), first (\d)', l)
        if m:
            k, got, want, first = map(int, m.groups())
            if got != want or first != (want > 0):
                wrong.append([k - 1, want, got])
    ok = st == 'ok' and json.loads(out)['controls_wrong'] == 0
    return {'status': 'ok' if ok else ('wrong' if wrong else st), 'wrong': wrong}


def p2_c4(d, inputs, timeout):
    st, out, _ = run([str(d / 'c4p2'), str(inputs / 'controls-c4.txt')], timeout)
    if st == 'timeout':
        return {'status': st}
    rows = [l.split() for l in out.splitlines() if l[:1].isdigit()]
    wrong = [[int(a), int(b), int(c)] for a, b, c, f in rows if b != c or (f == '1') != (int(b) > 0)]
    return {'status': 'ok' if st == 'ok' and len(rows) == 40 else ('wrong' if wrong else st), 'wrong': wrong}


# ------------------------------------------------------------------ one mutant
def sources(research):
    e10, e11 = research / E10, research / E11
    src = {f: (e10 / f).read_text() for f in ('search.hpp', 'solids9.cpp', 'arrangements.hpp')}
    src['second.cpp'] = (e11 / 'second.cpp').read_text()
    small = (e11 / 'reviewer' / 'small.cpp').read_text()
    assert small.count('#include "../second.cpp"') == 1
    src['small2.cpp'] = small.replace('#include "../second.cpp"', '#include "second.cpp"')      # the reviewer's driver, include path only
    src['p1c3.cpp'], src['c4p2.cpp'] = P1C3, C4P2
    return src


def mutate(src, mutant):
    name, prog, rule, file, reps, what = mutant
    text, lines = src[file], []
    for old, new in reps:
        if src[file].count(old) != 1:
            raise SystemExit('%s: the old text occurs %d times in %s: %r' % (name, src[file].count(old), file, old))
        lines.append(src[file][:src[file].index(old)].count('\n') + 1)
        text = text.replace(old, new)
    out = dict(src)
    out[file] = text
    return out, lines


def ensure(d, exe):
    """build d/exe from d/exe.cpp once"""
    if not (d / exe).exists():
        build(d / exe, d / (exe + '.cpp'), d)


def evaluate(work, inputs, name, prog, src, new, timeout, force):
    d = work / name
    key = hashlib.sha256(json.dumps([prog, sorted(src.items())]).encode()).hexdigest()[:16]
    key_new = hashlib.sha256((key + open(inputs / 'controls-c4.txt').read() + open(inputs / 'controls-c5.txt').read() + open(inputs / 'controls-c6.txt').read()).encode()).hexdigest()[:16]
    res_file = d / 'result.json'
    res = json.loads(res_file.read_text()) if res_file.exists() and not force else {}
    if res.get('key') != key:
        res = {'key': key}
        if d.exists():
            shutil.rmtree(d)
    if res.get('key_new') != key_new:
        res = {k: v for k, v in res.items() if k not in ('C4', 'C5', 'C6')}
        res['key_new'] = key_new
    if 'C3' in res and (not new or 'C6' in res):
        return res
    d.mkdir(parents=True, exist_ok=True)
    for f, t in src.items():
        (d / f).write_text(t)
    if prog == 1:
        ensure(d, 'solids9')
        if 'C3' not in res:
            res['C1'] = p1_lists(d, inputs, 7, timeout)
            res['C2'] = p1_lists(d, inputs, 8, timeout)
            res['C3'] = p1_controls(d, inputs, timeout)
        if new and 'C6' not in res:
            ensure(d, 'p1c3')
            res['C4'] = p1_c4(d, inputs, timeout)
            res['C5'] = p1_controls(d, inputs, timeout, 'controls-c5.txt', 80, 255)
            res['C6'] = p1_controls(d, inputs, timeout, 'controls-c6.txt', 80, 360)
    else:
        ensure(d, 'second')
        ensure(d, 'small2')
        if 'C3' not in res:
            res['C1'] = p2_lists(d, inputs, 7, timeout)
            res['C2'] = p2_lists(d, inputs, 8, timeout)
            res['C3'] = p2_controls(d, inputs, timeout)
        if new and 'C6' not in res:
            ensure(d, 'c4p2')
            res['C4'] = p2_c4(d, inputs, timeout)
            res['C5'] = p2_controls(d, inputs, timeout, 'controls-c5.txt', 80)
            res['C6'] = p2_controls(d, inputs, timeout, 'controls-c6.txt', 80)
    res_file.write_text(json.dumps(res))
    if name not in ('base1', 'base2'):                                  # keep the result, not the binaries
        for exe in ('solids9', 'p1c3', 'second', 'small2', 'c4p2'):
            if (d / exe).exists():
                (d / exe).unlink()
    return res


def verdict_cell(r, base, control):
    """'pass', or why the control fails"""
    if r is None:
        return '-'
    if r['status'] in ('timeout',) or r['status'].startswith('exit'):
        return 'FAIL(%s)' % r['status']
    if control in ('C1', 'C2'):
        if r['solids'] == base['solids']:
            extra = ''
            if 'leaves' in r and r['leaves'] != base['leaves']:
                extra = ' (leaves %d->%d)' % (base['leaves'], r['leaves'])
            if 'viable' in r and r['viable'] != base['viable']:
                extra = ' (before infinity %s->%s)' % (sum(v for _, v, _ in base['viable']), sum(v for _, v, _ in r['viable']))
            return 'pass' + extra
        lost = [s[0] for s in base['solids'] if s not in r['solids']]
        more = [s[0] for s in r['solids'] if s not in base['solids']]
        return 'FAIL(' + ', '.join(x for x in ('lost %s' % lost if lost else '', 'extra %s' % more if more else '') if x) + ')'
    if r['status'] == 'ok':
        return 'pass'
    w = r.get('wrong', [])
    return 'FAIL(%d wrong: %s)' % (len(w), ' '.join('#%d %d/%d' % (k, got, want) for k, want, got in w[:4]) + (' ...' if len(w) > 4 else ''))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('repo')
    ap.add_argument('work')
    ap.add_argument('--only', default='')
    ap.add_argument('--program', type=int, default=0)
    ap.add_argument('--new', action='store_true', help='also run the proposed controls C4, C5, C6')
    ap.add_argument('--timeout', type=int, default=240, help='seconds for one build or control run')
    ap.add_argument('--force', action='store_true', help='ignore cached results')
    ap.add_argument('--list', action='store_true', help='list the mutants and exit')
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    research = repo / 'research' / '12-faced-polyhedron' if (repo / 'research' / '12-faced-polyhedron').is_dir() else repo
    work = Path(a.work).resolve()
    src = sources(research)
    if a.list:
        for m in MUTANTS:
            print('%s  %-4s %s:%s  %s' % (m[0], m[2], m[3], ','.join(map(str, mutate(src, m)[1])), m[5]))
        for k, v in RULES.items():
            print('%-4s %s' % (k, v))
        return
    inputs = work / 'inputs'
    inputs.mkdir(parents=True, exist_ok=True)
    if not (inputs / 'planes8.txt').exists():                     # the lists of 7 and 8 planes, made by the program of E-261223-08
        shutil.copy(research / E08 / 'arrangements.cpp', inputs)
        shutil.copy(research / E08 / 'arrangements.hpp', inputs)
        build(inputs / 'arrangements', inputs / 'arrangements.cpp', inputs)
        for n, count in ((7, 11), (8, 2628)):
            st, out, _ = run([str(inputs / 'arrangements'), str(n), str(inputs / ('planes%d.txt' % n))], 300)
            assert st == 'ok' and 'n = %d: %d classes' % (n, count) in out, out
    shutil.copy(research / E10 / 'controls.txt', inputs)
    (inputs / 'empty.bin').write_bytes(b'')                       # no arrangement is read after the controls
    lines = (inputs / 'controls.txt').read_text().split('\n')
    rows = [l.split() for l in lines if l.strip()]
    (inputs / 'controls-c6.txt').write_text(orbit_copies(rows))
    (inputs / 'controls-c5.txt').write_text(''.join('%s %s 0 %s\n' % (r[0], r[1], r[3]) for r in rows) + ''.join('%s %s -1 %d\n' % (r[0], r[1], k) for r, k in zip(rows, C5_WANT_M1)))
    (inputs / 'controls-c4.txt').write_text(''.join('%s %s -2 %d\n' % (l.split()[0], l.split()[1], C4_WANT.get(i, 0)) for i, l in enumerate(lines) if l.strip()))

    base = {}
    for prog in (1, 2):
        base[prog] = evaluate(work, inputs, 'base%d' % prog, prog, src, a.new, a.timeout, a.force)
        b = base[prog]
        recorded = {'C1': [[3]], 'C2': [[2063], [2132]]}
        for c in ('C1', 'C2'):
            assert b[c]['status'] == 'ok' and [[s[0]] for s in b[c]['solids']] == recorded[c], ('unchanged program %d, %s' % (prog, c), b[c])
        assert b['C3']['status'] == 'ok', ('unchanged program %d, C3' % prog, b['C3'])
        if a.new:
            for c in ('C4', 'C5', 'C6'):
                assert b[c]['status'] == 'ok', ('unchanged program %d fails the new control %s' % (prog, c), b[c])
    print('unchanged programs: C1, C2, C3%s right (program 2 before infinity on 8 planes: %s)' % (', C4, C5, C6' if a.new else '', base[2]['C2']['viable']))

    only = set(filter(None, a.only.split(',')))
    rows = []
    for m in MUTANTS:
        name, prog, rule, file, reps, what = m
        if (only and name not in only) or (a.program and prog != a.program):
            continue
        msrc, at = mutate(src, m)
        r = evaluate(work, inputs, name, prog, msrc, a.new, a.timeout, a.force)
        controls = ('C1', 'C2', 'C3') + (('C4', 'C5', 'C6') if a.new else ())
        cells = [verdict_cell(r.get(c), base[prog][c], c) for c in controls]
        caught = [c for c, v in zip(controls, cells) if v.startswith('FAIL') and c in ('C1', 'C2', 'C3')]
        new_caught = [c for c, v in zip(controls, cells) if v.startswith('FAIL') and c in ('C4', 'C5', 'C6')]
        verdict = 'caught by ' + '+'.join(caught) if caught else 'SURVIVED' + (' C1-C3, caught by ' + '+'.join(new_caught) if new_caught else '')
        rows.append((name, rule, '%s:%s' % (file, ','.join(map(str, at))), what, cells, verdict))
        print('%-6s %-4s %-18s %-60s | %s | %s' % (rows[-1][0], rows[-1][1], rows[-1][2], what[:60], ' | '.join(cells), rows[-1][5]), flush=True)
    surv = [r for r in rows if r[5].startswith('SURVIVED')]
    print('%d mutants, %d caught by C1-C3, %d survived C1-C3%s' % (len(rows), len(rows) - len(surv), len(surv),
          ', of which %d are caught by C4-C6' % sum('caught' in r[5] for r in surv) if a.new else ''))


if __name__ == '__main__':
    main()
