// search.hpp of E-261226-05 for the growth: the same rules and the same answers in about half the time.
//   geometry: the corners on a line are sorted by the signs, no scan over all cells;  quick: the three conditions of test that decide, without the counts (and without the plane at infinity that test looks for with up to 11 planes);
//   the tables of one orientation are kept until the planes change;  the budget may fall during a search, so one search finds the best solid.
// Compared on 2,308 searches of a growth with 15 planes: all tables equal to those of geometry_slow, all values equal to those of the old version.
// All solids on ONE given simple arrangement of N planes, every genus.  README.md explains why the rules lose nothing.
// Sides: every face has the solid on one side, sigma says which.  A cell is written as the set of planes that have it on their solid side; the solid is then an up-set.
// Cells: both lifts, numbers 2i and 2i + 1 are opposite.  Region k of plane p: the wall between two cells.  Option of the line of p and q: a segment and the quarter (x, y) that differs from the three others,
// so the face of p is on side y of q and the face of q on side x of p; the quarter is solid at a convex edge and empty at a reflex edge.
#pragma once
#include "arr21.hpp"
#include <type_traits>
template <int N> struct Search {
  static constexpr int choose(int n, int k) { return k == 0 ? 1 : choose(n - 1, k - 1) * n / k; }
  static constexpr int S = 1 << N, NC = 2 * (choose(N - 1, 3) + choose(N - 1, 2) + N), CW = (NC + 63) / 64, NR = 2 * (choose(N - 1, 2) + 1), L = N * (N - 1) / 2, H = N - 2, NK = 2 * choose(N, 3), KW = (NK + 63) / 64, NO = 8 * H;
  typedef unsigned __int128 u128;
  typedef unsigned _BitInt(192) u192; typedef unsigned _BitInt(256) u256; typedef unsigned _BitInt(512) u512;
  template <int K> using Bits = typename conditional<(K <= 64), u64, typename conditional<(K <= 128), u128, typename conditional<(K <= 192), u192, typename conditional<(K <= 256), u256, u512>::type>::type>::type>::type;
  typedef Bits<NR> Reg; typedef Bits<NO> Opt; typedef Bits<L> Lin; typedef Bits<2 * H + 1> Seg;
  static int ctz(u64 x) { return __builtin_ctzll(x); }
  static int ctz(u128 x) { return u64(x) ? __builtin_ctzll(u64(x)) : 64 + __builtin_ctzll(u64(x >> 64)); }
  template <class T> static constexpr int words = is_same<T, u192>::value ? 3 : sizeof(T) / 8;      // _BitInt(192) takes 32 bytes here
  template <class T> static int ctz(T x) { for (int i = 0; i < words<T>; i++) if (u64 w = u64(x >> (64 * i))) return 64 * i + __builtin_ctzll(w); return 64 * words<T>; }
  template <class T> static int pop(T x) { int k = 0; for (int i = 0; i < words<T>; i++) k += __builtin_popcountll(u64(x >> (64 * i))); return k; }
  static int pop(u64 x) { return __builtin_popcountll(x); }
  static int pop(u128 x) { return __builtin_popcountll(u64(x)) + __builtin_popcountll(u64(x >> 64)); }
  struct Set { u64 w[CW]; bool has(int c) const { return w[c >> 6] >> (c & 63) & 1; } void set(int c) { w[c >> 6] |= 1ULL << (c & 63); } };
  static u64 swap2(u64 x) { constexpr u64 E = 0x5555555555555555ULL; return (x & E) << 1 | (x >> 1 & E); }

  // geometry, the same for all orientations
  int mask[NC], idx[S], line[N][N], pa[L], qa[L]; int16_t nb[NC][N]; int16_t rid[NC][N]; Reg adj[N][NR]; Opt uses[N][NR][N]; int16_t preg[L][NO], qreg[L][NO]; int16_t quarter[L][2 * H][4];
  struct Use { int line; Opt mask; } ulist[N][NR][N]; int8_t ucount[N][NR]; Set STAR[NK];
  int nr[N], cplane[NK][3]; u64 cornersof[NC][KW]; int16_t cline[NK][3], cpos[NK][3]; int16_t circle[L][2 * H], star[NK][8]; Seg window[2 * H];
  void geometry_slow(const OM &A) {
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
    for (int j = 0; j < 2 * H; j++) { window[j] = 0; for (int d = 0; d < H; d++) window[j] |= Seg(1) << (j - d + 2 * H) % (2 * H); }
  }

  bool kept = false;      // the tables of orientation 0 belong to these planes
  void geometry(const OM &A) { kept = false;
    Cells C; C.make(A); memset(idx, -1, sizeof idx); int n = 0; for (int q = 0; q < S / 2; q++) if (C.at(q) >= 0) { mask[n] = q; idx[q] = n++; mask[n] = S - 1 - q; idx[S - 1 - q] = n++; }
    if (n != NC) { fprintf(stderr, "cells %d\n", n); exit(1); }
    for (int c = 0; c < NC; c++) for (int p = 0; p < N; p++) nb[c][p] = idx[mask[c] ^ 1 << p];
    memset(rid, -1, sizeof rid); int base[N][NR]; for (int p = 0; p < N; p++) { int k = 0; for (int c = 0; c < NC; c++) if (!(mask[c] >> p & 1) && nb[c][p] >= 0) { base[p][k] = mask[c]; rid[c][p] = rid[nb[c][p]][p] = k++; } if (k != NR) { fprintf(stderr, "regions %d\n", k); exit(1); } nr[p] = k; }
    int l = 0; for (int p = 0; p < N; p++) for (int q = p + 1; q < N; q++, l++) line[p][q] = line[q][p] = l, pa[l] = p, qa[l] = q;
    memset(uses, 0, sizeof uses); memset(adj, 0, sizeof adj); memset(ucount, 0, sizeof ucount); auto touch = [&](int p, int r, int q, Opt m) { uses[p][r][q] |= m; int8_t &n = ucount[p][r]; if (!n || ulist[p][r][n - 1].line != l) ulist[p][r][n++] = {l, m}; else ulist[p][r][n - 1].mask |= m; };
    int k = 0; memset(cornersof, 0, sizeof cornersof); memset(cline, -1, sizeof cline); static int tri[N][N][N]; int foot[NK];
    for (int p = 0; p < N; p++) for (int q = p + 1; q < N; q++) for (int r = q + 1; r < N; r++) { const int s = 1 << p | 1 << q | 1 << r; int v = 0; for (int d = 0; d < N; d++) if (!(s >> d & 1) && A.chi[p][q][r][d] > 0) v |= 1 << d; if (idx[(S - 1) ^ s ^ v] < idx[v]) v = (S - 1) ^ s ^ v; tri[p][q][r] = k;
          for (int x : {v, (S - 1) ^ s ^ v}) { foot[k] = x; cplane[k][0] = p; cplane[k][1] = q; cplane[k][2] = r; int j = 0; for (int y = s;; y = (y - 1) & s) { int d = idx[x | y]; if (d < 0) { fprintf(stderr, "corner\n"); exit(1); } cornersof[d][k >> 6] |= 1ULL << (k & 63); star[k][j++] = d; if (!y) break; } k++; } }
    if (k != NK) { fprintf(stderr, "corners %d\n", k); exit(1); }
    for (l = 0; l < L; l++) { const int p = pa[l], q = qa[l], P = 1 << p, Q = 1 << q; const auto &X = A.chi[p][q]; const int r0 = p ? 0 : q > 1 ? 1 : 2; int order[H], v0 = 0; for (int d = 0; d < N; d++) if (d != p && d != q && d != r0 && X[r0][d] > 0) v0 |= 1 << d;
      { int rank[N] = {}; for (int a = 0; a < N; a++) if (a != p && a != q && a != r0) for (int b = a + 1; b < N; b++) if (b != p && b != q && b != r0) (X[a][b] * X[a][r0] * X[b][r0] > 0 ? rank[b] : rank[a])++; for (int a = 0; a < N; a++) if (a != p && a != q && a != r0) order[rank[a] + 1] = a; order[0] = r0; }
      // the 2 H segments: cross r0, then the others in this order or in the opposite one
      int walk[2 * H], cross[2 * H], v = v0; if (const int z = v0 ^ 1 << r0 ^ 1 << order[1]; idx[z] < 0 || idx[z | P] < 0 || idx[z | Q] < 0 || idx[z | P | Q] < 0) reverse(order + 1, order + H);
      for (int s = 0; s < 2 * H; s++) { walk[s] = v; cross[s] = order[s % H]; v ^= 1 << cross[s]; }
      int s0 = 0; for (int s = 1; s < 2 * H; s++) if (idx[walk[s]] < idx[walk[s0]]) s0 = s; const bool forward = cross[s0] < cross[(s0 + 2 * H - 1) % (2 * H)];
      for (int s = 0; s < 2 * H; s++) { const int z = forward ? (s0 + s) % (2 * H) : (s0 + 2 * H - s) % (2 * H), v = walk[z], r = forward ? cross[z] : cross[(z + 2 * H - 1) % (2 * H)]; const int cell[4] = {idx[v], idx[v | P], idx[v | Q], idx[v | P | Q]}; if (cell[0] < 0 || cell[1] < 0 || cell[2] < 0 || cell[3] < 0) { fprintf(stderr, "segments\n"); exit(1); }
        const int wp[2] = {rid[cell[0]][p], rid[cell[2]][p]}, wq[2] = {rid[cell[0]][q], rid[cell[1]][q]}; for (int j = 0; j < 4; j++) { const int o = 4 * s + j; quarter[l][s][j] = cell[j]; preg[l][o] = wp[j >> 1]; qreg[l][o] = wq[j & 1]; } for (int y = 0; y < 2; y++) touch(p, wp[y], q, Opt(3) << (4 * s + 2 * y)), touch(q, wq[y], p, Opt(5) << (4 * s + y));
        adj[p][wp[0]] |= Reg(1) << wp[1]; adj[p][wp[1]] |= Reg(1) << wp[0]; adj[q][wq[0]] |= Reg(1) << wq[1]; adj[q][wq[1]] |= Reg(1) << wq[0];
        int t0 = p, t1 = q, t2 = r; if (t2 < t1) swap(t1, t2); if (t1 < t0) swap(t0, t1); int c = tri[t0][t1][t2]; if (foot[c] != (v & ~(1 << r))) c++; if (foot[c] != (v & ~(1 << r))) { fprintf(stderr, "circle corner\n"); exit(1); } circle[l][s] = c; for (int j = 0; j < 3; j++) if (cline[c][j] < 0) { cline[c][j] = l; cpos[c][j] = s; break; } }
      for (int i = 0; i < H; i++) if ((circle[l][i] ^ circle[l][i + H]) != 1) { fprintf(stderr, "circle\n"); exit(1); } }
    memset(STAR, 0, sizeof STAR); for (int k = 0; k < NK; k++) for (int j = 0; j < 8; j++) STAR[k].set(star[k][j]);
    for (int j = 0; j < 2 * H; j++) { window[j] = 0; for (int d = 0; d < H; d++) window[j] |= Seg(1) << (j - d + 2 * H) % (2 * H); }
  }

  // gens: permutations of the planes, the positive side goes to the positive side; ties: planes Z through one point, pattern M of the others there
  vector<array<int, N>> gens; vector<pair<int, int>> ties; int cls[NC]; vector<vector<int>> mem; vector<int> tiecls; bool twin[NC];
  static int moved(const array<int, N> &g, int m) { int r = 0; for (int p = 0; p < N; p++) if (m >> p & 1) r |= 1 << g[p]; return r; }
  void classes() { if (gens.size() == 1 && ties.empty()) { const auto &g = gens[0]; bool pairs = true; for (int p = 0; p < N; p++) pairs &= g[g[p]] == p; if (pairs) { static int to[S]; static array<int, N> have{}; static bool ready = false; if (!ready || have != g) { for (int m = 0; m < S; m++) to[m] = moved(g, m); have = g; ready = true; }
        mem.clear(); mem.reserve(NC); for (int c = 0; c < NC; c++) { const int d = idx[to[mask[c]]]; if (d < 0) { fprintf(stderr, "the planes do not have the symmetry\n"); exit(1); } if (d < c) cls[c] = cls[d]; else { cls[c] = mem.size(); if (d == c) mem.push_back({c}); else mem.push_back({c, d}); } } tiecls.clear(); for (int c = 0; c < NC; c++) twin[c] = cls[c] == cls[c ^ 1]; return; } }
    vector<int> f(NC); for (int c = 0; c < NC; c++) f[c] = c; function<int(int)> root = [&](int x) { return f[x] == x ? x : f[x] = root(f[x]); };
    vector<char> tied(NC); vector<int> first; for (auto [Z, M] : ties) for (int o = 0; o < 2; o++) { int q = o ? (S - 1) & ~M & ~Z : M, r = -1; for (int c = 0; c < NC; c++) if ((mask[c] & ~Z) == q) { tied[c] = 1; if (r < 0) r = c, first.push_back(c); f[root(c)] = root(r); } if (r < 0) { fprintf(stderr, "empty tie\n"); exit(1); } }
    for (auto &g : gens) for (int c = 0; c < NC; c++) { int d = idx[moved(g, mask[c])]; if (d < 0) { if (!tied[c]) { fprintf(stderr, "the planes do not have the symmetry\n"); exit(1); } continue; } f[root(c)] = root(d); }
    mem.clear(); map<int, int> no; for (int c = 0; c < NC; c++) { int r = root(c); if (!no.count(r)) { no[r] = mem.size(); mem.push_back({}); } cls[c] = no[r]; mem[cls[c]].push_back(c); } tiecls.clear(); for (int c : first) tiecls.push_back(cls[c]); sort(tiecls.begin(), tiecls.end()); tiecls.erase(unique(tiecls.begin(), tiecls.end()), tiecls.end());
    for (int c = 0; c < NC; c++) twin[c] = cls[c] == cls[c ^ 1]; }

  // one orientation: planes in sigma are turned over
  // Euler characteristic: a wall, segment or corner lies inside the solid if and only if the lowest cell around it is solid, so 1 - genus = sum of wt over the solid cells.
  // With an edge for every pair of N faces the genus is at least 1 + (N (N - 1) / 6 - N) / 2.
  static constexpr int GOAL = -((N * (N - 1) - 6 * N + 11) / 12), VM = 250; int16_t wt[NC], wo[NC]; Set NEG[VM + 2], POS[VM + 2]; int allneg, allpos, gmin = -32000, goal = GOAL; Lin open = 0;      // open: pairs of planes that need not share an edge (only for controls, with their own goal)
  Set UP[NC], DN[NC]; uint32_t low[NC], high[NC]; int sigma; Opt allowed[L]; int8_t npos[NC];      // low, high: walls whose region has the cell on its lower (empty) or upper (solid) side
  void orient(int sg) {
    sigma = sg; int start[N + 2] = {}, order[NC]; for (int c = 0; c < NC; c++) { npos[c] = __builtin_popcount(mask[c] ^ sigma); start[N - npos[c] + 1]++; } for (int i = 0; i <= N; i++) start[i + 1] += start[i]; for (int c = 0; c < NC; c++) order[start[N - npos[c]]++] = c;
    for (int i = 0; i < NC; i++) { int c = order[i], m = mask[c] ^ sigma; uint32_t lo = 0, hi = 0; Set u; memset(&u, 0, sizeof u); u.set(c); for (int p = 0; p < N; p++) if (int d = nb[c][p]; d >= 0) { if (m >> p & 1) hi |= 1 << p; else { lo |= 1 << p; for (int j = 0; j < CW; j++) u.w[j] |= UP[d].w[j]; } } low[c] = lo; high[c] = hi; UP[c] = u; }
    if (gens.empty() && ties.empty()) ; else { vector<Set> U(mem.size()); auto add = [](Set &x, const Set &y) { for (int j = 0; j < CW; j++) x.w[j] |= y.w[j]; }; for (size_t k = 0; k < mem.size(); k++) { memset(&U[k], 0, sizeof(Set)); for (int c : mem[k]) add(U[k], UP[c]); }
      if (!tiecls.empty()) for (bool more = true; more;) { more = false; for (size_t k = 0; k < mem.size(); k++) for (int t : tiecls) { bool in = false, all = true; for (int c : mem[t]) in |= U[k].has(c); if (!in) continue; for (int j = 0; j < CW; j++) all &= !(U[t].w[j] & ~U[k].w[j]); if (!all) { add(U[k], U[t]); more = true; } } }
      for (int c = 0; c < NC; c++) UP[c] = U[cls[c]]; }
    for (int c = 0; c < NC; c++) for (int j = 0; j < CW; j++) DN[c ^ 1].w[j] = swap2(UP[c].w[j]);
    for (int l = 0; l < L; l++) { int x = 1 ^ (sigma >> pa[l] & 1), y = 1 ^ (sigma >> qa[l] & 1); allowed[l] = 0; for (int s = 0; s < 2 * H; s++) allowed[l] |= Opt(1) << (4 * s + x + 2 * y) | Opt(1) << (4 * s + (1 - x) + 2 * (1 - y)); }
  }
  void weights() {
    int w[NC]; for (int c = 0; c < NC; c++) w[c] = 1 - __builtin_popcount(low[c]);
    for (int l = 0; l < L; l++) { int z = (sigma >> pa[l] & 1) + 2 * (sigma >> qa[l] & 1); for (int s = 0; s < 2 * H; s++) w[quarter[l][s][z]]++; }
    for (int k = 0; k < NK; k++) w[star[k][7 - (sigma >> cplane[k][0] & 1) - 2 * (sigma >> cplane[k][1] & 1) - 4 * (sigma >> cplane[k][2] & 1)]]--;
    if (!mem.empty()) for (auto &m : mem) { int t = 0; for (int c : m) t += w[c], w[c] = 0; w[m[0]] = t; for (int c : m) wo[c] = t; } else for (int c = 0; c < NC; c++) wo[c] = w[c];
    memset(NEG, 0, sizeof NEG); memset(POS, 0, sizeof POS); allneg = allpos = 0;
    for (int c = 0; c < NC; c++) { if (abs(w[c]) > VM) { fprintf(stderr, "weight %d\n", w[c]); exit(1); } wt[c] = w[c]; if (w[c] < 0) allneg += w[c]; else allpos += w[c]; int o = wo[c]; for (int v = 1; v <= min(-o, VM + 1); v++) NEG[v].set(c); for (int v = 1; v <= min(o, VM + 1); v++) POS[v].set(c); }
  }
  bool convex(int l, int o) const { return (o & 1) != (sigma >> pa[l] & 1); }

  struct St { Set I, O; Reg PF[N], FF[N]; Opt opt[L]; u64 pos[KW]; Lin done; Seg cand[L]; int16_t sum, left, leftp, exc; Lin gone; int8_t miss; };
  Set wantsolid, wantempty; int allow = -1;      // allow >= 0: at most so many cells of wantsolid are empty or of wantempty solid (a guess that narrows the search)
  int budget = 0; Lin lorb[L]; void lineorbits() { for (int l = 0; l < L; l++) { lorb[l] = Lin(1) << l; for (bool more = true; more;) { more = false; for (int m = 0; m < L; m++) if (lorb[l] >> m & 1) for (auto &g : gens) { int k = line[g[pa[m]]][g[qa[m]]]; if (!(lorb[l] >> k & 1)) lorb[l] |= Lin(1) << k, more = true; } } } }
  void setbudget(int b) { budget = b; int big = 1; for (int l = 0; l < L; l++) big = max(big, pop(lorb[l])); int e = L - pop(open) - b * big, z = 3 * N - e; goal = z >= 0 ? z / 6 : -((-z + 5) / 6); }      // sum of the weights of the solid cells, sum of the negative weights still open
  bool halt = false, cut = false; long nodes = 0, limit = 0; int qi[2 * NC], ni, qo[2 * NC], no; uint32_t planes; bool dead;
  void solid(St &s, int c) { u64 bad = 0; for (int j = 0; j < CW; j++) { u64 a = UP[c].w[j] & ~s.I.w[j]; s.I.w[j] |= a; u64 b = swap2(a) & ~s.O.w[j]; s.O.w[j] |= b; if (allow >= 0) s.exc += __builtin_popcountll(a & wantempty.w[j]) + __builtin_popcountll(b & wantsolid.w[j]); for (; a; a &= a - 1) qi[ni++] = 64 * j + ctz(a); for (; b; b &= b - 1) qo[no++] = 64 * j + ctz(b); bad |= s.I.w[j] & s.O.w[j]; } if (bad || (allow >= 0 && s.exc > allow)) dead = true; }
  void empty(St &s, int c) { u64 bad = 0; for (int j = 0; j < CW; j++) { u64 b = DN[c].w[j] & ~s.O.w[j]; s.O.w[j] |= b; if (allow >= 0) s.exc += __builtin_popcountll(b & wantsolid.w[j]); for (; b; b &= b - 1) qo[no++] = 64 * j + ctz(b); bad |= s.I.w[j] & s.O.w[j]; } if (bad || (allow >= 0 && s.exc > allow)) dead = true; }
  void drop(St &s, int p, int k) { s.PF[p] &= ~(Reg(1) << k); planes |= 1u << p; const Use *u = ulist[p][k]; for (int j = ucount[p][k]; j--; u++) { Opt &o = s.opt[u->line]; o &= ~u->mask; if (!o && !((open | s.gone) >> u->line & 1)) { s.gone |= lorb[u->line]; s.done |= lorb[u->line]; if (++s.miss > budget) dead = true; } } }
  bool good(const St &s, int p, Reg x) const { Opt r[N] = {}; for (; x; x &= x - 1) { const Opt *u = uses[p][ctz(x)]; for (int q = 0; q < N; q++) r[q] |= u[q]; } Lin lost = 0; int k = s.miss; for (int q = 0; q < N; q++) if (q != p && !(r[q] & s.opt[line[p][q]]) && !((open | s.gone | lost) >> line[p][q] & 1)) { if (++k > budget) return false; lost |= lorb[line[p][q]]; } return true; }
  Reg flood(int p, Reg x, Reg in) const { for (Reg f = x; f;) { int r = ctz(f); f &= f - 1; Reg n = adj[p][r] & in & ~x; x |= n; f |= n; } return x; }
  bool corner(St &s, int c0) {                                                 // corner c0 is on the good side of infinity
    int st[NK], n = 0; if (s.pos[c0 >> 6] >> (c0 & 63) & 1) return true; s.pos[c0 >> 6] |= 1ULL << (c0 & 63); st[n++] = c0; constexpr Seg FULL = (Seg(1) << 2 * H) - 1;
    while (n) { int c = st[--n], a = c ^ 1; if (s.pos[a >> 6] >> (a & 63) & 1) return false; for (int j = 0; j < CW; j++) while (u64 x = STAR[a].w[j] & ~s.O.w[j]) empty(s, 64 * j + ctz(x)); if (dead) return false;
      for (int j = 0; j < 3; j++) { int l = cline[c][j]; Seg old = s.cand[l], m = old & window[cpos[c][j]]; if (!m) return false; if (m == old) continue; s.cand[l] = m; for (int i = 0; i < 2 * H; i++) if (!(m & ~window[i] & FULL)) { int d = circle[l][i]; if (!(s.pos[d >> 6] >> (d & 63) & 1)) { s.pos[d >> 6] |= 1ULL << (d & 63); st[n++] = d; } } } }
    return true; }
  bool prop(St &s) {
    for (;;) {
      while (ni || no) {
        if (dead) return false;
        if (ni) { int c = qi[--ni]; s.sum += wt[c]; if (wt[c] < 0) s.left -= wt[c]; else s.leftp -= wt[c]; for (uint32_t w = low[c]; w; w &= w - 1) { int p = __builtin_ctz(w), k = rid[c][p]; if (s.PF[p] >> k & 1) drop(s, p, k); }
          for (uint32_t w = high[c]; w; w &= w - 1) { int p = __builtin_ctz(w), k = rid[c][p], d = nb[c][p]; if (!(s.PF[p] >> k & 1)) { if (!s.I.has(d)) solid(s, d); } else if (s.O.has(d)) s.FF[p] |= Reg(1) << k; }
          for (int j = 0; j < KW; j++) for (u64 x = cornersof[c][j] & ~s.pos[j]; x; x &= x - 1) if (!corner(s, 64 * j + ctz(x))) return false; }
        else { int c = qo[--no]; if (wt[c] < 0) s.left -= wt[c]; else s.leftp -= wt[c]; for (uint32_t w = high[c]; w; w &= w - 1) { int p = __builtin_ctz(w), k = rid[c][p]; if (s.PF[p] >> k & 1) drop(s, p, k); }
          for (uint32_t w = low[c]; w; w &= w - 1) { int p = __builtin_ctz(w), k = rid[c][p], d = nb[c][p]; if (!(s.PF[p] >> k & 1)) { if (!s.O.has(d)) empty(s, d); } else if (s.I.has(d)) s.FF[p] |= Reg(1) << k; } }
      }
      if (dead) return false;
      { int slack = goal - s.sum - s.left; if (slack < 0) return false; if (slack < VM) for (int j = 0; j < CW; j++) { u64 kn = s.I.w[j] | s.O.w[j]; for (u64 a = NEG[slack + 1].w[j] & ~kn; a; a &= a - 1) { int c = 64 * j + ctz(a); if (!s.I.has(c)) solid(s, c); } for (u64 a = POS[slack + 1].w[j] & ~kn; a; a &= a - 1) { int c = 64 * j + ctz(a); if (!s.O.has(c)) empty(s, c); } if (dead) return false; } if (ni || no) continue; }
      if (gmin > -32000) { int slack = s.sum + s.leftp - gmin; if (slack < 0) return false; if (slack < VM) for (int j = 0; j < CW; j++) { u64 kn = s.I.w[j] | s.O.w[j]; for (u64 a = POS[slack + 1].w[j] & ~kn; a; a &= a - 1) { int c = 64 * j + ctz(a); if (!s.I.has(c)) solid(s, c); } for (u64 a = NEG[slack + 1].w[j] & ~kn; a; a &= a - 1) { int c = 64 * j + ctz(a); if (!s.O.has(c)) empty(s, c); } if (dead) return false; } if (ni || no) continue; }
      if (s.miss == budget) for (int l = 0; l < L; l++) if (!(s.done >> l & 1) && !(s.opt[l] & (s.opt[l] - 1))) {      // the only possible edge of this pair
        int o = ctz(s.opt[l]), x = o & 1, y = o >> 1 & 1; const int16_t *q = quarter[l][o >> 2]; s.done |= Lin(1) << l; if (convex(l, o)) { solid(s, q[x + 2 * y]); empty(s, q[1 - x + 2 * y]); empty(s, q[x + 2 * (1 - y)]); } else { empty(s, q[x + 2 * y]); solid(s, q[1 - x + 2 * y]); solid(s, q[x + 2 * (1 - y)]); } if (dead) return false; }
      if (ni || no) continue;
      if (!planes) return true;
      while (planes && !ni && !no) { int p = __builtin_ctz(planes); planes &= planes - 1; Reg bad = 0;
        if (s.FF[p]) { Reg x = flood(p, s.FF[p] & -s.FF[p], s.PF[p]); if (s.FF[p] & ~x) return false; bad = s.PF[p] & ~x; }
        else { bool some = false; for (Reg rem = s.PF[p]; rem;) { Reg x = flood(p, rem & -rem, rem); if (good(s, p, x)) some = true; else bad |= x; rem &= ~x; } if (!some) return false; }
        for (; bad; bad &= bad - 1) { int k = ctz(bad); drop(s, p, k); if (dead) return false; int a = upper[p][k], b = nb[a][p]; if (s.I.has(a) && !s.I.has(b)) solid(s, b); if (s.O.has(b) && !s.O.has(a)) empty(s, a); if (dead) return false; } planes &= ~(1u << p); }
    }
  }
  int16_t upper[N][NR]; vector<char> hint;
  template <class F> void go(const St &s0, int cell, bool sol, F &found) {
    if (halt || s0.miss > budget) return; nodes++; if (limit && nodes > limit) { cut = halt = true; return; } St s = s0; ni = no = 0; planes = 0; dead = false; if (cell >= 0) { if (sol) solid(s, cell); else empty(s, cell); } else { for (int c = 0; c < NC; c++) if ((npos[c] <= 3 || (!mem.empty() && twin[c])) && !s.O.has(c)) empty(s, c); planes = (1u << N) - 1; }
    if (cell < 0) { for (int c : force0) if (!s.O.has(c)) empty(s, c); for (int c : force1) if (!s.I.has(c)) solid(s, c); }
    if (dead) return;
    if (cell >= 0) { int sum = s.sum, left = s.left; for (int i = 0; i < ni; i++) { int w = wt[qi[i]]; sum += w; if (w < 0) left -= w; } for (int i = 0; i < no; i++) { int w = wt[qo[i]]; if (w < 0) left -= w; } if (sum + left > goal) return; if (gmin > -32000) { int lp = s.leftp; for (int i = 0; i < ni; i++) if (int w = wt[qi[i]]; w > 0) lp -= w; for (int i = 0; i < no; i++) if (int w = wt[qo[i]]; w > 0) lp -= w; if (sum + lp < gmin) return; } }
    if (!prop(s)) return;
    int best = -1, few = 1 << 20; for (int l = 0; l < L; l++) if (!(s.done >> l & 1)) { int k = pop(s.opt[l]); if (k >= few) continue; int p = pa[l], q = qa[l]; bool d = false; for (Opt o = s.opt[l]; o; o &= o - 1) { int i = ctz(o); if (s.FF[p] >> preg[l][i] & 1 && s.FF[q] >> qreg[l][i] & 1) { d = true; break; } } if (d) { s.done |= Lin(1) << l; continue; } few = k; best = l; }
    Set kn; for (int j = 0; j < CW; j++) kn.w[j] = s.I.w[j] | s.O.w[j]; int m = -1; bool first = false; long val = -1;
    for (int j = 0; j < CW; j++) for (u64 a = NEG[1].w[j] & ~kn.w[j]; a; a &= a - 1) { int c = 64 * j + ctz(a), x = 0, y = 0; for (int i = 0; i < CW; i++) { x += __builtin_popcountll((UP[c].w[i] | swap2(UP[c].w[i])) & ~kn.w[i]); y += __builtin_popcountll(DN[c].w[i] & ~kn.w[i]); } long z = min(x, y) * 1000 + x + y; if (z > val) { val = z; m = c; first = x >= y; } }      // cells with a negative weight first, the one that decides most in both cases
    if (m >= 0) ; else if (best >= 0) { Set rel; memset(&rel, 0, sizeof rel); for (Opt o = s.opt[best]; o; o &= o - 1) { int i = ctz(o); const int16_t *q = quarter[best][i >> 2]; int x = i & 1, y = i >> 1 & 1; rel.set(q[x + 2 * y]); rel.set(q[1 - x + 2 * y]); rel.set(q[x + 2 * (1 - y)]); }
      for (int j = 0; j < CW; j++) for (u64 a = rel.w[j] & ~kn.w[j]; a; a &= a - 1) { int c = 64 * j + ctz(a), x = 0, y = 0; for (int i = 0; i < CW; i++) { x += __builtin_popcountll((UP[c].w[i] | swap2(UP[c].w[i])) & ~kn.w[i]); y += __builtin_popcountll(DN[c].w[i] & ~kn.w[i]); } long z = min(x, y) * 1000 + x + y; if (z > val) { val = z; m = c; first = x >= y; } } }
    else { for (int c = 0; c < NC; c++) if (!kn.has(c)) { m = c; break; } if (m < 0) { found(s); return; } }
    if (m < 0) { fprintf(stderr, "no cell\n"); exit(1); }
    if (!hint.empty() && hint[mask[m]]) first = hint[mask[m]] == 2; go(s, m, first, found); go(s, m, !first, found);
  }
  // the conditions of test that decide: bounded, every plane carries one open disc, every corner is allowed
  bool quick(const Set &I) const {
    for (int j = 0; j < CW; j++) if (I.w[j] & I.w[j] >> 1 & 0x5555555555555555ULL) return false;
    static const auto fine = [] { array<bool, 256> g{}; for (int f = 0; f < 256; f++) for (int t = 0; t < 8 && !g[f]; t++) { bool mono = true; int k = 0; for (int j = 0; j < 8; j++) { k |= (f >> (j ^ t) & 1) << j; for (int b = 1; b < 8; b *= 2) if (!(j & b) && (f >> (j ^ t) & 1) && !(f >> ((j | b) ^ t) & 1)) mono = false; } g[f] = mono && k != 0b11101000; } return g; }();
    bool in[NC]; for (int c = 0; c < NC; c += 2) in[c] = in[c + 1] = I.has(c) || I.has(c + 1); for (int k = 0; k < NK; k += 2) { int f = 0; for (int j = 0; j < 8; j++) f |= in[star[k][7 - j]] << j; if (!fine[f]) return false; }
    int8_t low2[N][NR]; Reg F[N]; int chi[N]; for (int p = 0; p < N; p++) { F[p] = 0; chi[p] = 0; for (int k = 0; k < NR; k++) { const int a = upper[p][k], b = nb[a][p]; low2[p][k] = in[a] == in[b] ? -1 : (mask[a] >> p & 1 ? in[b] : in[a]); if (low2[p][k] >= 0) F[p] |= Reg(1) << k, chi[p]++; } if (!F[p]) return false; }
    for (int l = 0; l < L; l++) { const int p = pa[l], q = qa[l]; for (int s = 0; s < 2 * H; s++) { const int o = 4 * s, a = low2[p][preg[l][o]], b = low2[p][preg[l][o + 2]], c = low2[q][qreg[l][o]], d = low2[q][qreg[l][o + 1]]; chi[p] -= a >= 0 && a == b; chi[q] -= c >= 0 && c == d; } }
    for (int k = 0; k < NK; k++) for (int j = 0; j < 3; j++) { const int p = cplane[k][j], b = 1 << j, u = j == 0 ? 2 : 1, w = j == 2 ? 2 : 4; const int x = 7; (void)b; int e = -2; bool same = true; for (int m : {0, u, w, u | w}) { const int g = low2[p][rid[star[k][x - m]][p]]; if (g < 0 || (e != -2 && g != e)) { same = false; break; } e = g; } chi[p] += same; }
    for (int p = 0; p < N; p++) { if (chi[p] != 2) return false; const Reg one = flood(p, F[p] & -F[p], F[p]); if (2 * pop(one) != pop(F[p])) return false; }
    return true; }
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
    if (r.bounded && N <= 11 && ties.empty()) { Extender E(A); vector<pair<int, int>> given; for (int k = 0; k < NK; k++) { bool any = false; for (int j = 0; j < 8; j++) any |= I.has(star[k][j]); if (!any) continue; int a = cplane[k][0], b = cplane[k][1], c = cplane[k][2], d = 0; while (d == a || d == b || d == c) d++; int up = mask[star[k][0]] >> d & 1; given.push_back({E.id.at({a, b, c}), A.chi[a][b][c][d] * (up ? 1 : -1)}); }
      map<int, int> sg; for (auto [t, v] : given) if (sg.count(t) && sg[t] != v) r.bounded = false; else sg[t] = v; if (r.bounded) r.bounded = E.possible(given); }
    return r; }
  template <class F> void one(int sg, F found) { if (!kept || sg) { orient(sg); weights(); for (int p = 0; p < N; p++) for (int c = 0; c < NC; c++) if (high[c] >> p & 1) upper[p][rid[c][p]] = c; kept = !sg; } St s; memset(&s, 0, sizeof s); s.left = allneg; s.leftp = allpos; s.done = open; s.gone = 0; s.miss = 0; for (int p = 0; p < N; p++) s.PF[p] = NR == 64 * words<Reg> ? ~Reg(0) : (Reg(1) << NR) - 1; for (int l = 0; l < L; l++) s.opt[l] = allowed[l], s.cand[l] = (Seg(1) << 2 * H) - 1; go(s, -1, false, found); }
  vector<int> force0, force1; long orientations = 0; function<void(Search &)> extra;
  template <class F> void all(const OM &A, F found) { geometry(A); mem.clear(); if (!gens.empty() || !ties.empty()) classes(); lineorbits();
    // sides are the same in every orbit of planes
    vector<int> orb; vector<char> seen(N); for (int p = 0; p < N; p++) if (!seen[p]) { int m = 0; vector<int> st = {p}; seen[p] = 1; while (!st.empty()) { int q = st.back(); st.pop_back(); m |= 1 << q; for (auto &g : gens) if (!seen[g[q]]) seen[g[q]] = 1, st.push_back(g[q]); } orb.push_back(m); }
    for (int k = 0; k < 1 << (orb.size() - 1); k++) { int sg = 0; for (size_t i = 0; i < orb.size(); i++) if (k >> i & 1) sg |= orb[i]; if (idx[sg] < 0 && !halt) orientations++, one(sg, found); } }      // a cell on the solid side of all planes: star-shaped, genus 0
};
static OM read_om(int n, const char *s) { OM A; A.n = n; memset(A.chi, 0, sizeof A.chi); for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) for (int d = c + 1; d < n; d++) A.set(a, b, c, d, *s++ == '+' ? 1 : -1); return A; }
