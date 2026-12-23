// All sets of cells of a simple arrangement of n <= 9 (pseudo)planes in projective 3-space whose boundary has three faces at every vertex, one connected face with connected complement in every plane,
// and an edge on every line of two planes.  A set and its complement have the same boundary: cell 0 is outside.
#pragma once
#include "om.hpp"
static uint8_t im0[6561], im1[6561]; static bool dead[6561]; static int left3[6561]; static int pow3[8] = {1, 3, 9, 27, 81, 243, 729, 2187}; static int goodpatterns;
static bool good(int P) {                          // P: the octants in the set; octant o has bit k set on the positive side of plane k
  int at[3][2] = {}, arcs = 0, first = -1, link[12][2], num[12]; int id[8][3]; for (auto &r : id) for (int &x : r) x = -1;
  int who[3][2][2]; int cnt[3] = {}; int opp[3] = {};
  for (int o = 0; o < 8; o++) for (int k = 0; k < 3; k++) if (!(o >> k & 1) && (P >> o & 1) != (P >> (o | 1 << k) & 1)) { id[o][k] = arcs; num[arcs] = 0; cnt[k]++; opp[k] ^= o; for (int m = 0; m < 3; m++) if (m != k) { int s = o >> m & 1; if (at[m][s] < 2) who[m][s][at[m][s]] = arcs; at[m][s]++; } arcs++; if (first < 0) first = 0; }
  if (!arcs) return true;                          // half-line (m, s): on the line of the two other planes, on side s of plane m
  for (int m = 0; m < 3; m++) for (int s = 0; s < 2; s++) { if (at[m][s] != 0 && at[m][s] != 2) return false; if (at[m][s]) { int x = who[m][s][0], y = who[m][s][1]; link[x][num[x]++] = y; link[y][num[y]++] = x; } }
  int seen = 1, todo = 1; while (todo) { int x = __builtin_ctz(todo); todo &= todo - 1; for (int i = 0; i < num[x]; i++) if (!(seen >> link[x][i] & 1)) { seen |= 1 << link[x][i]; todo |= 1 << link[x][i]; } }
  if (seen != (1 << arcs) - 1) return false;
  for (int k = 0; k < 3; k++) if (cnt[k] == 2 && __builtin_popcount(opp[k]) == 2) return false;    // two opposite quadrants of one plane
  return true;
}
static void tables() {
  bool g[256]; for (int P = 0; P < 256; P++) goodpatterns += g[P] = good(P);
  for (int i = 0; i < 6561; i++) { int kn = 0, v = 0; for (int o = 0; o < 8; o++) { int d = i / pow3[o] % 3; if (d) { kn |= 1 << o; if (d == 2) v |= 1 << o; } } int a = 255, r = 0, c = 0; for (int P = 0; P < 256; P++) if (g[P] && (P & kn) == v) { a &= P; r |= P; c++; } dead[i] = !c; left3[i] = c; im1[i] = c ? a & ~kn : 0; im0[i] = c ? ~r & ~kn & 255 : 0; }
}
struct Arr {
  int n, C, V, L, G;                               // cells, vertices, lines, segments
  uint8_t cell[84][8]; uint8_t seg[252][4]; uint8_t segline[252];
  uint8_t cv[93][56][2], ncv[93]; uint8_t cs[93][28], ncs[93];     // cell -> vertices and octants, segments
  uint8_t fr[93][9]; uint8_t fo[93][9];            // cell, plane -> region of the plane (255: none), cell on the other side
  int R; uint32_t adj[9][29]; uint32_t full;       // regions of a plane, their neighbours
  uint8_t rc[9][29][2]; uint16_t sign[93];         // region -> two cells; sign vector of a cell with plane 0 positive
  void build(const OM &M) {
    n = M.n; V = C3[n]; L = C2[n]; int all = (1 << n) - 1; static thread_local short id[512]; memset(id, -1, sizeof id); C = 0; memset(ncv, 0, sizeof ncv); memset(ncs, 0, sizeof ncs);
    for (int t = 0; t < V; t++) { auto &T = sub3[t]; int q = 0; for (int e = 0; e < n; e++) if (e != T[0] && e != T[1] && e != T[2] && M(T[0], T[1], T[2], e) > 0) q |= 1 << e;
      for (int o = 0; o < 8; o++) { int z = q | (o & 1) << T[0] | (o >> 1 & 1) << T[1] | (o >> 2) << T[2]; if (!(z & 1)) z ^= all; if (id[z] < 0) { sign[C] = z; id[z] = C++; } int c = id[z]; cell[t][o] = c; cv[c][ncv[c]][0] = t; cv[c][ncv[c]++][1] = o; } }
    memset(fr, 255, sizeof fr); int nr[9] = {}; G = 0; memset(adj, 0, sizeof adj);
    for (int t = 0; t < V; t++) for (int k = 0; k < 3; k++) { int p = sub3[t][k]; for (int o = 0; o < 8; o++) if (!(o >> k & 1)) { int x = cell[t][o], y = cell[t][o | 1 << k]; if (fr[x][p] == 255) { int r = nr[p]++; fr[x][p] = fr[y][p] = r; fo[x][p] = y; fo[y][p] = x; rc[p][r][0] = x; rc[p][r][1] = y; } } }
    R = nr[0]; full = (1u << R) - 1; static thread_local uint8_t have[36][93]; memset(have, 0, sizeof have);
    for (int t = 0; t < V; t++) for (int k = 0; k < 3; k++) { int i = k == 0 ? 1 : 0, j = k == 2 ? 1 : 2, a = sub3[t][i], b = sub3[t][j], l = a + C2[b];
      for (int s = 0; s < 2; s++) { int c[4]; for (int y = 0; y < 4; y++) c[y] = cell[t][s << k | (y & 1) << i | (y >> 1) << j]; if (have[l][c[0]]) continue; for (int y = 0; y < 4; y++) { have[l][c[y]] = 1; seg[G][y] = c[y]; cs[c[y]][ncs[c[y]]++] = G; } segline[G++] = l;
        int r0 = fr[c[0]][a], r1 = fr[c[2]][a]; adj[a][r0] |= 1u << r1; adj[a][r1] |= 1u << r0; r0 = fr[c[0]][b]; r1 = fr[c[1]][b]; adj[b][r0] |= 1u << r1; adj[b][r1] |= 1u << r0; } }
  }
  string check() const { int cells = 1 + (n - 1) + C2[n - 1] + C3[n - 1]; char b[200]; snprintf(b, 200, "cells %d (%d) segments %d (%d) regions %d (%d)", C, cells, G, L * (n - 2), R, 1 + C2[n - 1]); return b; }
};
struct State { uint8_t val[93]; uint16_t idx[84]; uint8_t cnt[252], par[252]; uint8_t alive[36], odd[36]; uint32_t act[9], ina[9]; int known; };     // val: 0 outside, 1 inside, 2 open
struct Solver {
  Arr A; long nodes = 0, solutions = 0, limit = 1L << 60; function<void(const State &)> found; bool needpairs = true;
  static uint32_t flood(const uint32_t *adj, uint32_t start, uint32_t pool) { uint32_t seen = start, todo = start; while (todo) { int x = __builtin_ctz(todo); todo &= todo - 1; uint32_t z = adj[x] & pool & ~seen; seen |= z; todo |= z; } return seen; }
  bool put(State &s, int c, int v) {
    uint8_t queue[93]; int head = 0, tail = 0; if (s.val[c] != 2) return s.val[c] == v; s.val[c] = v; queue[tail++] = c; int dirty = 0;
    auto force = [&](int d, int w) { if (s.val[d] == 2) { s.val[d] = w; queue[tail++] = d; return true; } return s.val[d] == w; };
    while (true) {
      while (head < tail) {
        int x = queue[head++], w = s.val[x]; s.known++;
        for (int i = 0; i < A.ncv[x]; i++) { int t = A.cv[x][i][0]; int k = s.idx[t] += (w + 1) * pow3[A.cv[x][i][1]]; if (dead[k]) return false; for (int m = im1[k]; m; m &= m - 1) if (!force(A.cell[t][__builtin_ctz(m)], 1)) return false; for (int m = im0[k]; m; m &= m - 1) if (!force(A.cell[t][__builtin_ctz(m)], 0)) return false; }
        for (int i = 0; i < A.ncs[x]; i++) { int g = A.cs[x][i], l = A.segline[g]; s.par[g] ^= w; if (!--s.cnt[g]) { if (s.par[g]) s.odd[l] = 1; else if (!--s.alive[l] && needpairs) return false; } if (needpairs && s.alive[l] == 1 && !s.odd[l]) for (int j = 0; j < 1; j++) lonely(s, l, dirty); }
        for (int p = 0; p < A.n; p++) if (A.fr[x][p] != 255) { int y = A.fo[x][p]; if (s.val[y] != 2 && !(in(queue, head, tail, y))) { uint32_t b = 1u << A.fr[x][p]; if (s.val[y] != w) s.act[p] |= b; else s.ina[p] |= b; dirty |= 1 << p; } }
      }
      if (!dirty) return true;
      int p = __builtin_ctz(dirty); dirty &= dirty - 1; uint32_t a = s.act[p], b = s.ina[p];
      uint32_t ra = A.full & ~b, rb = A.full & ~a;
      if (a) { ra = flood(A.adj[p], a & -a, ra); if (a & ~ra) return false; } else if (!ra) return false;
      if (b) { rb = flood(A.adj[p], b & -b, rb); if (b & ~rb) return false; } else if (!rb) return false;
      // a region that cannot be reached from the known active ones is inactive, and vice versa
      if (a) for (uint32_t z = A.full & ~ra & ~b; z; z &= z - 1) { int r = __builtin_ctz(z); int x = A.rc[p][r][0], y = A.rc[p][r][1]; if (s.val[x] != 2) { if (!force(y, s.val[x])) return false; } else if (s.val[y] != 2) { if (!force(x, s.val[y])) return false; } }
      if (b) for (uint32_t z = A.full & ~rb & ~a; z; z &= z - 1) { int r = __builtin_ctz(z); int x = A.rc[p][r][0], y = A.rc[p][r][1]; if (s.val[x] != 2) { if (!force(y, !s.val[x])) return false; } else if (s.val[y] != 2) { if (!force(x, !s.val[y])) return false; } }
    }
  }
  static bool in(const uint8_t *q, int h, int t, int y) { for (int i = h; i < t; i++) if (q[i] == y) return true; return false; }
  void lonely(State &, int, int &) {}
  int choose(const State &s) const {               // open cell with the most constrained points
    int best = -1; float top = -1; for (int c = 0; c < A.C; c++) if (s.val[c] == 2) { float w = 0; for (int i = 0; i < A.ncv[c]; i++) w += weight[s.idx[A.cv[c][i][0]]]; if (w > top) { top = w; best = c; } } return best;
  }
  static float weight[6561];
  static void weights() { for (int i = 0; i < 6561; i++) weight[i] = left3[i] <= 1 ? 0 : 1.0f / (left3[i] * left3[i]); }
  void go(State &s) {
    nodes++; if (nodes > limit) return; if (s.known == A.C) { solutions++; if (found) found(s); return; }
    int c = choose(s); for (int v = 0; v < 2; v++) { State t = s; if (put(t, c, v)) go(t); }
  }
  void solve(const OM &M) { A.build(M); State s; memset(&s, 0, sizeof s); memset(s.val, 2, sizeof s.val); memset(s.cnt, 4, sizeof s.cnt); memset(s.alive, M.n - 2, sizeof s.alive); if (put(s, 0, 0)) go(s); }
};
float Solver::weight[6561];
