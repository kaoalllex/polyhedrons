// All solids on ONE given simple arrangement of N planes, every genus.  README.md explains why the rules lose nothing.
// Sides: every face has the solid on one side, sigma says which.  A cell is written as the set of planes that have it on their solid side; the solid is then an up-set.
// Cells: both lifts, numbers 2i and 2i + 1 are opposite.  Region k of plane p: the wall between two cells.  Option of the line of p and q: a segment and the quarter (x, y) that differs from the three others,
// so the face of p is on side y of q and the face of q on side x of p; the quarter is solid at a convex edge and empty at a reflex edge.
#pragma once
#include "arrangements.hpp"
#include <type_traits>
template <int N> struct Search {
  static constexpr int choose(int n, int k) { return k == 0 ? 1 : choose(n - 1, k - 1) * n / k; }
  static constexpr int S = 1 << N, NC = 2 * (choose(N - 1, 3) + choose(N - 1, 2) + N), CW = (NC + 63) / 64, NR = 2 * (choose(N - 1, 2) + 1), L = N * (N - 1) / 2, H = N - 2, NK = 2 * choose(N, 3), KW = (NK + 63) / 64, NO = 8 * H;
  typedef unsigned __int128 u128;
  typedef typename conditional<(NR <= 64), u64, u128>::type Reg;
  typedef typename conditional<(NO <= 64), u64, u128>::type Opt;
  static int ctz(u64 x) { return __builtin_ctzll(x); }
  static int ctz(u128 x) { return u64(x) ? __builtin_ctzll(u64(x)) : 64 + __builtin_ctzll(u64(x >> 64)); }
  static int pop(u64 x) { return __builtin_popcountll(x); }
  static int pop(u128 x) { return __builtin_popcountll(u64(x)) + __builtin_popcountll(u64(x >> 64)); }
  struct Set { u64 w[CW]; bool has(int c) const { return w[c >> 6] >> (c & 63) & 1; } void set(int c) { w[c >> 6] |= 1ULL << (c & 63); } };
  static u64 swap2(u64 x) { constexpr u64 E = 0x5555555555555555ULL; return (x & E) << 1 | (x >> 1 & E); }

  // geometry, the same for all orientations
  int mask[NC], idx[S], line[N][N], pa[L], qa[L]; int16_t nb[NC][N]; int8_t rid[NC][N]; Reg adj[N][NR]; Opt uses[N][NR][N]; int8_t preg[L][NO], qreg[L][NO]; int16_t quarter[L][2 * H][4];
  struct Use { int line; Opt mask; } ulist[N][NR][N]; int8_t ucount[N][NR]; Set STAR[NK];
  int nr[N], cplane[NK][3]; u64 cornersof[NC][KW]; int8_t cline[NK][3], cpos[NK][3]; int16_t circle[L][2 * H], star[NK][8]; uint32_t window[2 * H];
  void geometry(const OM &A) {
    Cells C; C.make(A); memset(idx, -1, sizeof idx); int n = 0; for (int q = 0; q < S / 2; q++) if (C.at(q) >= 0) { mask[n] = q; idx[q] = n++; mask[n] = S - 1 - q; idx[S - 1 - q] = n++; }
    if (n != NC) { fprintf(stderr, "cells %d\n", n); exit(1); }
    for (int c = 0; c < NC; c++) for (int p = 0; p < N; p++) nb[c][p] = idx[mask[c] ^ 1 << p];
    memset(rid, -1, sizeof rid); int base[N][NR]; for (int p = 0; p < N; p++) { int k = 0; for (int c = 0; c < NC; c++) if (!(mask[c] >> p & 1) && nb[c][p] >= 0) { base[p][k] = mask[c]; rid[c][p] = rid[nb[c][p]][p] = k++; } if (k != NR) { fprintf(stderr, "regions %d\n", k); exit(1); } nr[p] = k; }
    int l = 0; for (int p = 0; p < N; p++) for (int q = p + 1; q < N; q++, l++) line[p][q] = line[q][p] = l, pa[l] = p, qa[l] = q;
    memset(uses, 0, sizeof uses); memset(adj, 0, sizeof adj);
    vector<int> segid(S); map<array<int, 2>, int> cid; int k = 0; memset(cornersof, 0, sizeof cornersof); memset(cline, -1, sizeof cline);
    for (int p = 0; p < N; p++) for (int q = p + 1; q < N; q++) for (int r = q + 1; r < N; r++) { int s = 1 << p | 1 << q | 1 << r; for (int c = 0; c < NC; c++) { int v = mask[c]; if (v & s) continue; bool all = true; for (int y = s;; y = (y - 1) & s) { if (idx[v | y] < 0) all = false; if (!y) break; } if (!all || cid.count({s, v})) continue;
          for (int x : {v, (S - 1) ^ s ^ v}) { cid[{s, x}] = k; cplane[k][0] = p; cplane[k][1] = q; cplane[k][2] = r; int j = 0; for (int y = s;; y = (y - 1) & s) { int d = idx[x | y]; cornersof[d][k >> 6] |= 1ULL << (k & 63); star[k][j++] = d; if (!y) break; } k++; } } }
    if (k != NK) { fprintf(stderr, "corners %d\n", k); exit(1); }
    for (l = 0; l < L; l++) { int p = pa[l], q = qa[l], P = 1 << p, Q = 1 << q, s = 0; vector<int> seg; for (int c = 0; c < NC; c++) { int v = mask[c]; if (!(v & (P | Q)) && idx[v | P] >= 0 && idx[v | Q] >= 0 && idx[v | P | Q] >= 0) seg.push_back(v); } if ((int)seg.size() != 2 * H) { fprintf(stderr, "segments\n"); exit(1); }
      ::set<int> G(seg.begin(), seg.end()); int v = seg[0], last = -1;
      for (s = 0; s < 2 * H; s++) { for (int x = 0; x < 2; x++) for (int y = 0; y < 2; y++) { quarter[l][s][x + 2 * y] = idx[v | x << p | y << q]; int o = 4 * s + x + 2 * y, a = rid[idx[v | y << q]][p], b = rid[idx[v | x << p]][q]; preg[l][o] = a; qreg[l][o] = b; uses[p][a][q] |= Opt(1) << o; uses[q][b][p] |= Opt(1) << o; }
        int a = rid[idx[v]][p], b = rid[idx[v | Q]][p]; adj[p][a] |= Reg(1) << b; adj[p][b] |= Reg(1) << a; a = rid[idx[v]][q], b = rid[idx[v | P]][q]; adj[q][a] |= Reg(1) << b; adj[q][b] |= Reg(1) << a;
        int r = 0; for (; r < N; r++) if (r != p && r != q && r != last && G.count(v ^ 1 << r)) break; if (r == N) { fprintf(stderr, "line\n"); exit(1); }
        int c = cid.at({P | Q | 1 << r, v & ~(1 << r)}); circle[l][s] = c; for (int j = 0; j < 3; j++) if (cline[c][j] < 0) { cline[c][j] = l; cpos[c][j] = s; break; } v ^= 1 << r; last = r; }
      for (int i = 0; i < H; i++) if ((circle[l][i] ^ circle[l][i + H]) != 1) { fprintf(stderr, "circle\n"); exit(1); } }
    for (int p = 0; p < N; p++) for (int k = 0; k < NR; k++) { int j = 0; for (int q = 0; q < N; q++) if (uses[p][k][q]) ulist[p][k][j++] = {line[p][q], uses[p][k][q]}; ucount[p][k] = j; }
    memset(STAR, 0, sizeof STAR); for (int k = 0; k < NK; k++) for (int j = 0; j < 8; j++) STAR[k].set(star[k][j]);
    for (int j = 0; j < 2 * H; j++) { window[j] = 0; for (int d = 0; d < H; d++) window[j] |= 1u << (j - d + 2 * H) % (2 * H); }
  }

  // one orientation: planes in sigma are turned over
  // Euler characteristic: a wall, segment or corner lies inside the solid if and only if the lowest cell around it is solid, so 1 - genus = sum of wt over the solid cells.
  // With an edge for every pair of N faces the genus is at least 1 + (N (N - 1) / 6 - N) / 2.
  static constexpr int GOAL = -((N * (N - 1) - 6 * N + 11) / 12), VM = 30; int8_t wt[NC]; Set NEG[VM + 2], POS[VM + 2]; int allneg, goal = GOAL; u64 open = 0;      // open: pairs of planes that need not share an edge (only for controls, with their own goal)
  Set UP[NC], DN[NC]; uint16_t low[NC], high[NC]; int sigma; Opt allowed[L]; int8_t npos[NC];      // low, high: walls whose region has the cell on its lower (empty) or upper (solid) side
  void orient(int sg) {
    sigma = sg; int start[N + 2] = {}, order[NC]; for (int c = 0; c < NC; c++) { npos[c] = __builtin_popcount(mask[c] ^ sigma); start[N - npos[c] + 1]++; } for (int i = 0; i <= N; i++) start[i + 1] += start[i]; for (int c = 0; c < NC; c++) order[start[N - npos[c]]++] = c;
    for (int i = 0; i < NC; i++) { int c = order[i], m = mask[c] ^ sigma; uint16_t lo = 0, hi = 0; Set u; memset(&u, 0, sizeof u); u.set(c); for (int p = 0; p < N; p++) if (int d = nb[c][p]; d >= 0) { if (m >> p & 1) hi |= 1 << p; else { lo |= 1 << p; for (int j = 0; j < CW; j++) u.w[j] |= UP[d].w[j]; } } low[c] = lo; high[c] = hi; UP[c] = u; for (int j = 0; j < CW; j++) DN[c ^ 1].w[j] = swap2(u.w[j]); }
    for (int l = 0; l < L; l++) { int x = 1 ^ (sigma >> pa[l] & 1), y = 1 ^ (sigma >> qa[l] & 1); allowed[l] = 0; for (int s = 0; s < 2 * H; s++) allowed[l] |= Opt(1) << (4 * s + x + 2 * y) | Opt(1) << (4 * s + (1 - x) + 2 * (1 - y)); }
  }
  void weights() {
    int w[NC]; for (int c = 0; c < NC; c++) w[c] = 1 - __builtin_popcount(low[c]);
    for (int l = 0; l < L; l++) { int z = (sigma >> pa[l] & 1) + 2 * (sigma >> qa[l] & 1); for (int s = 0; s < 2 * H; s++) w[quarter[l][s][z]]++; }
    for (int k = 0; k < NK; k++) w[star[k][7 - (sigma >> cplane[k][0] & 1) - 2 * (sigma >> cplane[k][1] & 1) - 4 * (sigma >> cplane[k][2] & 1)]]--;
    memset(NEG, 0, sizeof NEG); memset(POS, 0, sizeof POS); allneg = 0;
    for (int c = 0; c < NC; c++) { if (abs(w[c]) > VM) { fprintf(stderr, "weight %d\n", w[c]); exit(1); } wt[c] = w[c]; if (w[c] < 0) { allneg += w[c]; for (int v = 1; v <= -w[c]; v++) NEG[v].set(c); } for (int v = 1; v <= w[c]; v++) POS[v].set(c); }
  }
  bool convex(int l, int o) const { return (o & 1) != (sigma >> pa[l] & 1); }

  struct St { Set I, O; Reg PF[N], FF[N]; Opt opt[L]; u64 pos[KW], done; uint16_t cand[L]; int16_t sum, left; };      // sum of the weights of the solid cells, sum of the negative weights still open
  long nodes = 0; int qi[2 * NC], ni, qo[2 * NC], no; uint32_t planes; bool dead;
  void solid(St &s, int c) { u64 bad = 0; for (int j = 0; j < CW; j++) { u64 a = UP[c].w[j] & ~s.I.w[j]; s.I.w[j] |= a; u64 b = swap2(a) & ~s.O.w[j]; s.O.w[j] |= b; for (; a; a &= a - 1) qi[ni++] = 64 * j + ctz(a); for (; b; b &= b - 1) qo[no++] = 64 * j + ctz(b); bad |= s.I.w[j] & s.O.w[j]; } if (bad) dead = true; }
  void empty(St &s, int c) { u64 bad = 0; for (int j = 0; j < CW; j++) { u64 b = DN[c].w[j] & ~s.O.w[j]; s.O.w[j] |= b; for (; b; b &= b - 1) qo[no++] = 64 * j + ctz(b); bad |= s.I.w[j] & s.O.w[j]; } if (bad) dead = true; }
  void drop(St &s, int p, int k) { s.PF[p] &= ~(Reg(1) << k); planes |= 1u << p; const Use *u = ulist[p][k]; for (int j = ucount[p][k]; j--; u++) { Opt &o = s.opt[u->line]; o &= ~u->mask; if (!o && !(open >> u->line & 1)) dead = true; } }
  bool good(const St &s, int p, Reg x) const { Opt r[N] = {}; for (; x; x &= x - 1) { const Opt *u = uses[p][ctz(x)]; for (int q = 0; q < N; q++) r[q] |= u[q]; } for (int q = 0; q < N; q++) if (q != p && !(r[q] & s.opt[line[p][q]]) && !(open >> line[p][q] & 1)) return false; return true; }
  Reg flood(int p, Reg x, Reg in) const { for (Reg f = x; f;) { int r = ctz(f); f &= f - 1; Reg n = adj[p][r] & in & ~x; x |= n; f |= n; } return x; }
  bool corner(St &s, int c0) {                                                 // corner c0 is on the good side of infinity
    int st[NK], n = 0; if (s.pos[c0 >> 6] >> (c0 & 63) & 1) return true; s.pos[c0 >> 6] |= 1ULL << (c0 & 63); st[n++] = c0; constexpr uint32_t FULL = (1u << 2 * H) - 1;
    while (n) { int c = st[--n], a = c ^ 1; if (s.pos[a >> 6] >> (a & 63) & 1) return false; for (int j = 0; j < CW; j++) while (u64 x = STAR[a].w[j] & ~s.O.w[j]) empty(s, 64 * j + ctz(x)); if (dead) return false;
      for (int j = 0; j < 3; j++) { int l = cline[c][j]; uint32_t old = s.cand[l], m = old & window[cpos[c][j]]; if (!m) return false; if (m == old) continue; s.cand[l] = m; for (int i = 0; i < 2 * H; i++) if (!(m & ~window[i] & FULL)) { int d = circle[l][i]; if (!(s.pos[d >> 6] >> (d & 63) & 1)) { s.pos[d >> 6] |= 1ULL << (d & 63); st[n++] = d; } } } }
    return true; }
  bool prop(St &s) {
    for (;;) {
      while (ni || no) {
        if (dead) return false;
        if (ni) { int c = qi[--ni]; s.sum += wt[c]; if (wt[c] < 0) s.left -= wt[c]; for (uint32_t w = low[c]; w; w &= w - 1) { int p = __builtin_ctz(w), k = rid[c][p]; if (s.PF[p] >> k & 1) drop(s, p, k); }
          for (uint32_t w = high[c]; w; w &= w - 1) { int p = __builtin_ctz(w), k = rid[c][p], d = nb[c][p]; if (!(s.PF[p] >> k & 1)) { if (!s.I.has(d)) solid(s, d); } else if (s.O.has(d)) s.FF[p] |= Reg(1) << k; }
          for (int j = 0; j < KW; j++) for (u64 x = cornersof[c][j] & ~s.pos[j]; x; x &= x - 1) if (!corner(s, 64 * j + ctz(x))) return false; }
        else { int c = qo[--no]; if (wt[c] < 0) s.left -= wt[c]; for (uint32_t w = high[c]; w; w &= w - 1) { int p = __builtin_ctz(w), k = rid[c][p]; if (s.PF[p] >> k & 1) drop(s, p, k); }
          for (uint32_t w = low[c]; w; w &= w - 1) { int p = __builtin_ctz(w), k = rid[c][p], d = nb[c][p]; if (!(s.PF[p] >> k & 1)) { if (!s.O.has(d)) empty(s, d); } else if (s.I.has(d)) s.FF[p] |= Reg(1) << k; } }
      }
      if (dead) return false;
      { int slack = goal - s.sum - s.left; if (slack < 0) return false; if (slack < VM) for (int j = 0; j < CW; j++) { u64 kn = s.I.w[j] | s.O.w[j]; for (u64 a = NEG[slack + 1].w[j] & ~kn; a; a &= a - 1) { int c = 64 * j + ctz(a); if (!s.I.has(c)) solid(s, c); } for (u64 a = POS[slack + 1].w[j] & ~kn; a; a &= a - 1) { int c = 64 * j + ctz(a); if (!s.O.has(c)) empty(s, c); } if (dead) return false; } if (ni || no) continue; }
      for (int l = 0; l < L; l++) if (!(s.done >> l & 1) && !(s.opt[l] & (s.opt[l] - 1))) {      // the only possible edge of this pair
        int o = ctz(s.opt[l]), x = o & 1, y = o >> 1 & 1; const int16_t *q = quarter[l][o >> 2]; s.done |= 1ULL << l; if (convex(l, o)) { solid(s, q[x + 2 * y]); empty(s, q[1 - x + 2 * y]); empty(s, q[x + 2 * (1 - y)]); } else { empty(s, q[x + 2 * y]); solid(s, q[1 - x + 2 * y]); solid(s, q[x + 2 * (1 - y)]); } if (dead) return false; }
      if (ni || no) continue;
      if (!planes) return true;
      while (planes && !ni && !no) { int p = __builtin_ctz(planes); planes &= planes - 1; Reg bad = 0;
        if (s.FF[p]) { Reg x = flood(p, s.FF[p] & -s.FF[p], s.PF[p]); if (s.FF[p] & ~x) return false; bad = s.PF[p] & ~x; }
        else { bool some = false; for (Reg rem = s.PF[p]; rem;) { Reg x = flood(p, rem & -rem, rem); if (good(s, p, x)) some = true; else bad |= x; rem &= ~x; } if (!some) return false; }
        for (; bad; bad &= bad - 1) { int k = ctz(bad); drop(s, p, k); if (dead) return false; int a = upper[p][k], b = nb[a][p]; if (s.I.has(a) && !s.I.has(b)) solid(s, b); if (s.O.has(b) && !s.O.has(a)) empty(s, a); if (dead) return false; } planes &= ~(1u << p); }
    }
  }
  int16_t upper[N][NR];
  template <class F> void go(const St &s0, int cell, bool sol, F &found) {
    nodes++; St s = s0; ni = no = 0; planes = 0; dead = false; if (cell >= 0) { if (sol) solid(s, cell); else empty(s, cell); } else { for (int c = 0; c < NC; c++) if (npos[c] <= 3 && !s.O.has(c)) empty(s, c); planes = (1u << N) - 1; }
    if (dead) return;
    if (cell >= 0) { int sum = s.sum, left = s.left; for (int i = 0; i < ni; i++) { int w = wt[qi[i]]; sum += w; if (w < 0) left -= w; } for (int i = 0; i < no; i++) { int w = wt[qo[i]]; if (w < 0) left -= w; } if (sum + left > goal) return; }
    if (!prop(s)) return;
    int best = -1, few = 1 << 20; for (int l = 0; l < L; l++) if (!(s.done >> l & 1)) { int k = pop(s.opt[l]); if (k >= few) continue; int p = pa[l], q = qa[l]; bool d = false; for (Opt o = s.opt[l]; o; o &= o - 1) { int i = ctz(o); if (s.FF[p] >> preg[l][i] & 1 && s.FF[q] >> qreg[l][i] & 1) { d = true; break; } } if (d) { s.done |= 1ULL << l; continue; } few = k; best = l; }
    Set kn; for (int j = 0; j < CW; j++) kn.w[j] = s.I.w[j] | s.O.w[j]; int m = -1; bool first = false; long val = -1;
    for (int j = 0; j < CW; j++) for (u64 a = NEG[1].w[j] & ~kn.w[j]; a; a &= a - 1) { int c = 64 * j + ctz(a), x = 0, y = 0; for (int i = 0; i < CW; i++) { x += __builtin_popcountll((UP[c].w[i] | swap2(UP[c].w[i])) & ~kn.w[i]); y += __builtin_popcountll(DN[c].w[i] & ~kn.w[i]); } long z = min(x, y) * 1000 + x + y; if (z > val) { val = z; m = c; first = x >= y; } }      // cells with a negative weight first, the one that decides most in both cases
    if (m >= 0) ; else if (best >= 0) { Set rel; memset(&rel, 0, sizeof rel); for (Opt o = s.opt[best]; o; o &= o - 1) { int i = ctz(o); const int16_t *q = quarter[best][i >> 2]; int x = i & 1, y = i >> 1 & 1; rel.set(q[x + 2 * y]); rel.set(q[1 - x + 2 * y]); rel.set(q[x + 2 * (1 - y)]); }
      for (int j = 0; j < CW; j++) for (u64 a = rel.w[j] & ~kn.w[j]; a; a &= a - 1) { int c = 64 * j + ctz(a), x = 0, y = 0; for (int i = 0; i < CW; i++) { x += __builtin_popcountll((UP[c].w[i] | swap2(UP[c].w[i])) & ~kn.w[i]); y += __builtin_popcountll(DN[c].w[i] & ~kn.w[i]); } long z = min(x, y) * 1000 + x + y; if (z > val) { val = z; m = c; first = x >= y; } } }
    else { for (int c = 0; c < NC; c++) if (!kn.has(c)) { m = c; break; } if (m < 0) { found(s); return; } }
    if (m < 0) { fprintf(stderr, "no cell\n"); exit(1); }
    go(s, m, first, found); go(s, m, !first, found);
  }
  // Which cells are solid is known (colour of a cell and of its opposite may differ, solid in one lift is solid).  Every plane carries one open disc, every corner is allowed, pairs with an edge are counted.
  struct Report { bool discs, corners, bounded; int pairs, edges, vertices, genus2; };
  Report test(const OM &A, const Set &I) const {
    Report r = {true, true, true, 0, 0, 0, 0}; auto in = [&](int c) { return I.has(c) || I.has(c ^ 1); }; auto cell = [&](int m) { return idx[m]; };
    for (int c = 0; c < NC; c += 2) if (I.has(c) && I.has(c + 1)) r.bounded = false;
    vector<array<int, 3>> seg; int faces = 0;                                  // counted on the sphere, every stratum twice
    for (int p = 0; p < N; p++) { int n2 = 0, n1 = 0, n0 = 0; vector<int> reg; for (int m = 0; m < S; m++) if (!(m >> p & 1) && cell(m) >= 0 && cell(m | 1 << p) >= 0 && in(cell(m)) != in(cell(m | 1 << p))) reg.push_back(m); n2 = reg.size(); ::set<int> F(reg.begin(), reg.end());
      for (int m : reg) for (int q = 0; q < N; q++) if (q != p && !(m >> q & 1) && F.count(m | 1 << q) && in(cell(m)) == in(cell(m | 1 << q))) n1++;
      for (int m : reg) for (int q = 0; q < N; q++) for (int t = q + 1; t < N; t++) if (q != p && t != p && !(m >> q & 1) && !(m >> t & 1)) { int Q = 1 << q, T = 1 << t; if (F.count(m | Q) && F.count(m | T) && F.count(m | Q | T) && in(cell(m)) == in(cell(m | Q)) && in(cell(m)) == in(cell(m | T)) && in(cell(m)) == in(cell(m | Q | T))) n0++; }
      if (reg.empty()) { r.discs = false; continue; } ::set<int> seen = {reg[0]}; vector<int> st = {reg[0]}; while (!st.empty()) { int m = st.back(); st.pop_back(); for (int q = 0; q < N; q++) if (q != p) if (int w = m ^ 1 << q; F.count(w) && !seen.count(w)) { seen.insert(w); st.push_back(w); } }
      if (2 * seen.size() != reg.size() || n2 - n1 + n0 != 2) r.discs = false; faces++; }      // a disc has two lifts; a band or a plane with everything has one
    for (int k = 0; k < NK; k += 2) { int f = 0; for (int j = 0; j < 8; j++) f |= in(star[k][7 - j]) << j; bool ok = false; for (int t = 0; t < 8 && !ok; t++) { bool mono = true; for (int j = 0; j < 8; j++) for (int b = 1; b < 8; b *= 2) if (!(j & b) && (f >> (j ^ t) & 1) && !(f >> ((j | b) ^ t) & 1)) mono = false; int g = 0; for (int j = 0; j < 8; j++) g |= (f >> (j ^ t) & 1) << j; ok = mono && g != 0b11101000; } if (!ok) r.corners = false; r.vertices += __builtin_popcount(f) & 1; }
    for (int l = 0; l < L; l++) { bool e = false; for (int s = 0; s < H; s++) { int k = 0; for (int j = 0; j < 4; j++) k += in(quarter[l][s][j]); e |= k & 1; } r.pairs += e; }
    r.edges = r.vertices * 3 / 2; r.genus2 = 2 - (r.vertices - r.edges + N);
    if (r.bounded) { Extender E(A); vector<pair<int, int>> given; for (int k = 0; k < NK; k++) { bool any = false; for (int j = 0; j < 8; j++) any |= I.has(star[k][j]); if (!any) continue; int a = cplane[k][0], b = cplane[k][1], c = cplane[k][2], d = 0; while (d == a || d == b || d == c) d++; int up = mask[star[k][0]] >> d & 1; given.push_back({E.id.at({a, b, c}), A.chi[a][b][c][d] * (up ? 1 : -1)}); }
      map<int, int> sg; for (auto [t, v] : given) if (sg.count(t) && sg[t] != v) r.bounded = false; else sg[t] = v; if (r.bounded) r.bounded = E.possible(given); }
    return r; }
  template <class F> void one(int sg, F found) { orient(sg); weights(); for (int p = 0; p < N; p++) for (int c = 0; c < NC; c++) if (high[c] >> p & 1) upper[p][rid[c][p]] = c; St s; memset(&s, 0, sizeof s); s.left = allneg; s.done = open; for (int p = 0; p < N; p++) s.PF[p] = NR == 8 * sizeof(Reg) ? ~Reg(0) : (Reg(1) << NR) - 1; for (int l = 0; l < L; l++) s.opt[l] = allowed[l], s.cand[l] = (1u << 2 * H) - 1; go(s, -1, false, found); }
  template <class F> void all(const OM &A, F found) { geometry(A); for (int sg = 0; sg < S / 2; sg++) if (idx[sg] < 0) one(sg, found); }      // a cell on the solid side of all planes: star-shaped, genus 0
};
static OM read_om(int n, const char *s) { OM A; A.n = n; memset(A.chi, 0, sizeof A.chi); for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) for (int d = c + 1; d < n; d++) A.set(a, b, c, d, *s++ == '+' ? 1 : -1); return A; }
