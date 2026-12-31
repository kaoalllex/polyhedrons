// The complete search of E-261226-05 for the growth: the same rules and the same answers.  Only what the growth needs: one half-turn (or no symmetry), all positive sides solid.
//   geometry: the planes come as sign masks of the triples (Signs); a corner gives its 8 cells, a line is sorted by popcounts, and the second half of every circle is the opposite of the first;
//   an option of a line is one bit, a region of a plane kills one bit on each line that bounds it (Side), so no tables of masks are needed;
//   cells of one orbit share one set UP;  the root of the search is propagated once for all choices of the centre;  the budget may fall during a search, so one search finds the best solid.
// All solids on ONE given simple arrangement of N planes, every genus.  README.md explains why the rules lose nothing.
// Sides: every face has the solid on its positive side.  A cell is written as the set of planes that have it on their solid side; the solid is then an up-set.
// Cells, corners, regions: both lifts, numbers 2i and 2i + 1 are opposite.  Region k of plane p: the wall between two cells.
// Option 2 s + e of the line of p and q: segment s and the quarter that differs from the three others, e = 1: the quarter inside both planes is solid (convex edge), e = 0: the quarter outside both is empty (reflex edge);
// so the face of p is on side e of q and the face of q on side e of p.
#pragma once
#include "arr21.hpp"
#include <type_traits>
#include <cstdlib>
template <int K> struct Bag { static constexpr int W = (K + 63) / 64; u64 w[W]; bool has(int i) const { return w[i >> 6] >> (i & 63) & 1; } void set(int i) { w[i >> 6] |= 1ULL << (i & 63); } void clr(int i) { w[i >> 6] &= ~(1ULL << (i & 63)); }
  bool any() const { u64 x = 0; for (int j = 0; j < W; j++) x |= w[j]; return x; } int first() const { for (int j = 0; j < W; j++) if (w[j]) return 64 * j + __builtin_ctzll(w[j]); return -1; } int count() const { int k = 0; for (int j = 0; j < W; j++) k += __builtin_popcountll(w[j]); return k; } };
constexpr int choose(int n, int k) { return k == 0 ? 1 : choose(n - 1, k - 1) * n / k; }
// T[t]: the planes d with chi(a, b, c, d) > 0 for the t-th triple a < b < c
template <int N> struct Signs { static constexpr int NT = choose(N, 3); uint32_t T[NT]; uint8_t inf[NT];      // inf: 1 if the corner 2 t lies on the good side of the plane at infinity, 0 if the corner 2 t + 1 does, 2 if it lies at infinity
  static const array<array<array<int16_t, N>, N>, N> &no() { static const auto t = [] { array<array<array<int16_t, N>, N>, N> r{}; int k = 0; for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) for (int c = b + 1; c < N; c++, k++) r[a][b][c] = r[a][c][b] = r[b][a][c] = r[b][c][a] = r[c][a][b] = r[c][b][a] = k; return r; }(); return t; }
  void from(const OM &A) { int k = 0; for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) for (int c = b + 1; c < N; c++, k++) { T[k] = 0; for (int d = 0; d < N; d++) T[k] |= uint32_t(A.chi[a][b][c][d] > 0) << d; } }
  void to(OM &A) const { A.n = N; memset(A.chi, 0, sizeof A.chi); int k = 0; for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) for (int c = b + 1; c < N; c++, k++) for (int d = c + 1; d < N; d++) A.set(a, b, c, d, T[k] >> d & 1 ? 1 : -1); } };
template <int N> struct Search {
  static constexpr int S = 1 << N, FULL = S - 1, NC = 2 * (choose(N - 1, 3) + choose(N - 1, 2) + N), CW = (NC + 63) / 64, NR = 2 * (choose(N - 1, 2) + 1), L = N * (N - 1) / 2, H = N - 2, NT = choose(N, 3), NK = 2 * NT;
  typedef unsigned __int128 u128; typedef unsigned _BitInt(256) u256; typedef unsigned _BitInt(512) u512; typedef Bag<NC> Set; typedef Bag<NR> Reg; typedef Bag<NK> Cor; typedef typename conditional<(4 * H <= 64), u64, u128>::type Opt; typedef typename conditional<(L <= 64), u64, typename conditional<(L <= 128), u128, typename conditional<(L <= 256), u256, u512>::type>::type>::type Lin; typedef typename conditional<(2 * H < 32), uint32_t, u64>::type Seg; typedef typename conditional<(NR <= 256), uint8_t, uint16_t>::type Rn;
  static_assert(N >= 7 && N <= 24);      // more than 16 planes: wider sets (2026-12-31)
  static int ctz(u64 x) { return __builtin_ctzll(x); }
  static int ctz(u128 x) { return u64(x) ? __builtin_ctzll(u64(x)) : 64 + __builtin_ctzll(u64(x >> 64)); }
  static int ctz(u256 x) { for (int i = 0; i < 4; i++) if (const u64 w = u64(x >> (64 * i))) return 64 * i + __builtin_ctzll(w); return 256; }
  static int pop(u256 x) { int k = 0; for (int i = 0; i < 4; i++) k += __builtin_popcountll(u64(x >> (64 * i))); return k; }
  static int ctz(u512 x) { for (int i = 0; i < 8; i++) if (const u64 w = u64(x >> (64 * i))) return 64 * i + __builtin_ctzll(w); return 512; }
  static int pop(u512 x) { int k = 0; for (int i = 0; i < 8; i++) k += __builtin_popcountll(u64(x >> (64 * i))); return k; }
  static int pop(u64 x) { return __builtin_popcountll(x); }
  static int pop(u128 x) { return __builtin_popcountll(u64(x)) + __builtin_popcountll(u64(x >> 64)); }
  static u64 swap2(u64 x) { constexpr u64 E = 0x5555555555555555ULL; return (x & E) << 1 | (x >> 1 & E); }
  static constexpr Lin ALL = L == 64 * int(sizeof(Lin) / 8) ? ~Lin(0) : (Lin(1) << L) - 1;

  // what does not depend on the planes: names of lines and triples
  int line[N][N], pa[L], qa[L], cplane[NK][3], cline[NK][3]; Seg window[2 * H];
  struct On { int16_t t; int8_t slot; bool neg; }; On on[L][N];      // plane a on the line l: the triple, the place of the line in cline, the sign of p, q, a against the sorted triple
  Search() { int l = 0; for (int p = 0; p < N; p++) for (int q = p + 1; q < N; q++, l++) line[p][q] = line[q][p] = l, pa[l] = p, qa[l] = q; const auto &no = Signs<N>::no();
    for (int p = 0; p < N; p++) for (int q = p + 1; q < N; q++) for (int r = q + 1; r < N; r++) for (int o = 0; o < 2; o++) { const int k = 2 * no[p][q][r] + o; cplane[k][0] = p; cplane[k][1] = q; cplane[k][2] = r; cline[k][0] = line[p][q]; cline[k][1] = line[p][r]; cline[k][2] = line[q][r]; }
    for (l = 0; l < L; l++) for (int a = 0; a < N; a++) { const int p = pa[l], q = qa[l]; if (a == p || a == q) on[l][a] = {-1, -1, false}; else on[l][a] = {no[p][q][a], int8_t(a > q ? 0 : a > p ? 1 : 2), a > p && a < q}; }
    for (int j = 0; j < 2 * H; j++) { window[j] = 0; for (int d = 0; d < H; d++) window[j] |= Seg(1) << (j - d + 2 * H) % (2 * H); } memset(idx, -1, sizeof idx); memset(mask, 0, sizeof mask); }

  int mask[NC]; int16_t idx[S], nb[NC][N], rid[NC][N]; uint32_t walls[NC], low[NC], high[NC];      // low, high: walls whose region has the cell on its lower (empty) or upper (solid) side
  struct Side { uint16_t line; uint8_t plane, bit; } side[N][NR][N]; uint8_t sides[N][NR]; Reg adj[N][NR];      // the lines around a region: the other plane, the option that needs this region;  adj: the regions behind them
  int16_t upper[N][NR], quarter[L][2 * H][4], circle[L][2 * H], star[NK][8], corners[NC][2 * H]; uint8_t ncorner[NC], cpos[NK][3]; Rn preg[L][4 * H], qreg[L][4 * H];
  static void fail(const char *s) { fprintf(stderr, "%s\n", s); exit(1); }
  void geometry(const Signs<N> &A) {
    for (int c = 0; c < NC; c++) idx[mask[c]] = -1;
    static u64 seen[S / 64]; memset(seen, 0, sizeof seen); int foot[NT];
    { int t = 0; for (int p = 0; p < N; p++) for (int q = p + 1; q < N; q++) for (int r = q + 1; r < N; r++, t++) { const int v = foot[t] = A.T[t], P = 1 << p, Q = 1 << q, R = 1 << r; for (int x : {v, FULL ^ P ^ Q ^ R ^ v}) for (int y : {0, P, Q, P | Q, R, R | P, R | Q, R | P | Q}) { const int z = x | y; seen[z >> 6] |= 1ULL << (z & 63); } } }
    int n = 0; for (int j = 0; j < S / 128; j++) for (u64 x = seen[j]; x; x &= x - 1) { if (n == NC) fail("cells"); const int q = 64 * j + ctz(x); mask[n] = q; idx[q] = n++; mask[n] = FULL ^ q; idx[FULL ^ q] = n++; } if (n != NC) fail("cells");
    for (int c = 0; c < NC; c += 2) { uint32_t w = 0; for (int p = 0; p < N; p++) { const int d = idx[mask[c] ^ 1 << p]; nb[c][p] = d; nb[c + 1][p] = d < 0 ? -1 : d ^ 1; w |= uint32_t(d >= 0) << p; } walls[c] = walls[c + 1] = w; low[c] = high[c + 1] = w & ~mask[c]; high[c] = low[c + 1] = w & mask[c]; ncorner[c] = ncorner[c + 1] = 0; }
    // the wall of c and d and the opposite wall; c runs over one lift, so for the last plane both cells of a pair may meet the same wall
    int nr[N] = {}; for (int c = 0; c < NC; c += 2) for (uint32_t w = low[c]; w; w &= w - 1) { const int p = __builtin_ctz(w), d = nb[c][p], k = nr[p]; if (p == N - 1 && d < c) continue; if (k == NR) fail("regions"); nr[p] += 2; rid[c][p] = rid[d][p] = k; rid[c ^ 1][p] = rid[d ^ 1][p] = k + 1; upper[p][k] = d; upper[p][k + 1] = c ^ 1; } for (int p = 0; p < N; p++) if (nr[p] != NR) fail("regions");
    for (int t = 0; t < NT; t++) { const int *z = cplane[2 * t], P = 1 << z[0], Q = 1 << z[1], R = 1 << z[2], y[8] = {P | Q | R, Q | R, P | R, R, P | Q, Q, P, 0}; for (int j = 0; j < 8; j++) { const int d = idx[foot[t] | y[j]]; star[2 * t][j] = d; star[2 * t + 1][7 - j] = d ^ 1; corners[d][ncorner[d]++] = 2 * t; corners[d ^ 1][ncorner[d ^ 1]++] = 2 * t + 1; } }
    memset(sides, 0, sizeof sides); memset(adj, 0, sizeof adj);
    for (int l = 0; l < L; l++) { const int p = pa[l], q = qa[l], P = 1 << p, Q = 1 << q, r0 = p ? 0 : q > 1 ? 1 : 2, rest = FULL ^ P ^ Q; auto row = [&](int a) { return int(on[l][a].neg ? ~A.T[on[l][a].t] : A.T[on[l][a].t]) & rest & ~(1 << a); };      // the planes on the positive side at the point of a
      // a stands behind b if the product of the signs (a, b), (a, r0), (b, r0) is negative
      const int v0 = row(r0), far = rest & ~(1 << r0); int order[H]; order[0] = r0; for (int w = far; w; w &= w - 1) { const int a = __builtin_ctz(w), m = row(a); order[1 + __builtin_popcount((m ^ ~v0 ^ (m >> r0 & 1 ? 0 : -1)) & far & ~(1 << a))] = a; }
      int v = v0 ^ 1 << r0; if (const int z = v ^ 1 << order[1]; idx[z] < 0 || idx[z | P] < 0 || idx[z | Q] < 0 || idx[z | P | Q] < 0) reverse(order + 1, order + H); v = v0;
      for (int s = 0; s < H; s++) { const int c0 = idx[v], c1 = idx[v | P], c2 = idx[v | Q], c3 = idx[v | P | Q], u = s + H; if ((c0 | c1 | c2 | c3) < 0) fail("segments");
        int16_t *z = quarter[l][s]; z[0] = c0; z[1] = c1; z[2] = c2; z[3] = c3; z = quarter[l][u]; z[0] = c3 ^ 1; z[1] = c2 ^ 1; z[2] = c1 ^ 1; z[3] = c0 ^ 1;
        const Rn a = rid[c0][p], b = rid[c2][p], c = rid[c0][q], d = rid[c1][q]; auto put = [&](int p, int k, int q, int bit, int next) { side[p][k][sides[p][k]++] = {uint16_t(l), uint8_t(q), uint8_t(bit)}; adj[p][k].set(next); };
        preg[l][2 * s] = a; preg[l][2 * s + 1] = b; qreg[l][2 * s] = c; qreg[l][2 * s + 1] = d; preg[l][2 * u] = b ^ 1; preg[l][2 * u + 1] = a ^ 1; qreg[l][2 * u] = d ^ 1; qreg[l][2 * u + 1] = c ^ 1;
        put(p, a, q, 2 * s, b); put(p, b, q, 2 * s + 1, a); put(q, c, p, 2 * s, d); put(q, d, p, 2 * s + 1, c); put(p, b ^ 1, q, 2 * u, a ^ 1); put(p, a ^ 1, q, 2 * u + 1, b ^ 1); put(q, d ^ 1, p, 2 * u, c ^ 1); put(q, c ^ 1, p, 2 * u + 1, d ^ 1);
        const int r = order[s]; const On o = on[l][r]; const int k = 2 * o.t + (foot[o.t] != (v & ~(1 << r))); circle[l][s] = k; circle[l][u] = k ^ 1; cpos[k][o.slot] = s; cpos[k ^ 1][o.slot] = u; v ^= 1 << r; } }
  }

  // the symmetry: all its elements but the identity, at most eleven (or the identity alone); the positive side goes to the positive side
  vector<array<int, N>> g; int16_t partner[11][NC]; Lin lorb[L]; int turned[11][3][256];      // the image of a set of planes, eight planes at a time
  int turn(size_t k, int m) const { return turned[k][0][m & 255] | turned[k][1][m >> 8 & 255] | turned[k][2][m >> 16 & 255]; }
  void symmetry(const vector<array<int, N>> &h) { if (g == h) return; g = h; for (size_t k = 0; k < g.size(); k++) for (int b = 0; b < 3; b++) for (int m = 0; m < 256; m++) { int r = 0; for (int p = 8 * b; p < N && p < 8 * b + 8; p++) if (m >> (p - 8 * b) & 1) r |= 1 << g[k][p]; turned[k][b][m] = r; } for (int l = 0; l < L; l++) { lorb[l] = Lin(1) << l; for (auto &e : g) lorb[l] |= Lin(1) << line[e[pa[l]]][e[qa[l]]]; } }
  bool uneven = false;      // rounding: a sign and its image differ
  void classes() { uneven = false; for (size_t k = 0; k < g.size(); k++) for (int c = 0; c < NC; c += 2) { const int d = idx[turn(k, mask[c])]; if (d < 0) { uneven = true; return; } partner[k][c] = d; partner[k][c + 1] = d ^ 1; } }

  // Euler characteristic: a wall, segment or corner lies inside the solid if and only if the lowest cell around it is solid, so 1 - genus = sum of wt over the solid cells.
  // With an edge for every pair of N faces the genus is at least 1 + (N (N - 1) / 6 - N) / 2.
  static constexpr int GOAL = -((N * (N - 1) - 6 * N + 11) / 12), VM = 250; int16_t wt[NC]; Set NEG[VM + 2], POS[VM + 2]; int maxneg = VM, maxpos = VM, allneg, allpos, gmin = -32000, goal = GOAL;      // NEG[v], POS[v]: weight of the orbit at most -v, at least v; empty above maxneg, maxpos
  Set UP[NC]; int16_t orb[NC]; int8_t npos[NC];      // UP[orb[c]]: the cells that are solid with c;  the cells that are empty with c are the opposites of UP[orb[c ^ 1]]
  void orient() {
    int start[N + 2] = {}, order[NC]; for (int c = 0; c < NC; c += 2) { const int k = __builtin_popcount(mask[c]); npos[c] = k; npos[c + 1] = N - k; start[N - k + 1]++; start[k + 1]++; } for (int i = 0; i <= N; i++) start[i + 1] += start[i]; for (int c = 0; c < NC; c++) order[start[N - npos[c]]++] = c;
    for (int i = 0; i < NC; i++) { const int c = order[i]; int b = c; for (size_t k = 0; k < g.size(); k++) b = min<int>(b, partner[k][c]); if (npos[b] != npos[c]) fail("turn"); orb[c] = b; }
    for (int i = 0; i < NC; i++) { const int c = order[i]; if (orb[c] != c) continue; Set u; memset(&u, 0, sizeof u); u.set(c); for (size_t k = 0; k < g.size(); k++) u.set(partner[k][c]); for (uint32_t w = low[c]; w; w &= w - 1) { const Set &d = UP[orb[nb[c][__builtin_ctz(w)]]]; for (int j = 0; j < CW; j++) u.w[j] |= d.w[j]; } UP[c] = u; }
  }
  void weights() {
    int w[NC]; for (int c = 0; c < NC; c++) w[c] = 1 - __builtin_popcount(low[c]); for (int l = 0; l < L; l++) for (int s = 0; s < 2 * H; s++) w[quarter[l][s][0]]++; for (int k = 0; k < NK; k++) w[star[k][7]]--;
    memset(NEG, 0, sizeof(Set) * (maxneg + 2)); memset(POS, 0, sizeof(Set) * (maxpos + 2)); maxneg = maxpos = allneg = allpos = 0;
    for (int c = 0; c < NC; c++) { int o[12] = {c}, n = 1, t = w[c]; for (size_t k = 0; k < g.size(); k++) { const int d = partner[k][c]; if (find(o, o + n, d) == o + n) o[n++] = d, t += w[d]; } if (abs(t) >= VM) fail("weight"); wt[c] = orb[c] == c ? t : 0; if (wt[c] < 0) allneg += t; else allpos += wt[c]; for (int v = 1; v <= -t; v++) NEG[v].set(c); for (int v = 1; v <= t; v++) POS[v].set(c); maxneg = max(maxneg, -t); maxpos = max(maxpos, t); }
  }

  struct St { Set I, O; Reg PF[N], FF[N]; Opt opt[L]; Cor pos; Lin done, gone; Seg cand[L]; int16_t sum, left, leftp; int8_t miss; };
  int budget = 0; void setbudget(int b) { budget = b; int big = 1; for (int l = 0; l < L; l++) big = max(big, pop(lorb[l])); int e = L - b * big, z = 3 * N - e; goal = z >= 0 ? z / 6 : -((-z + 5) / 6); static const int GLOW = getenv("GLOW") ? atoi(getenv("GLOW")) : -99999; if (goal > 1 - GLOW) goal = 1 - GLOW; }      // GLOW: at least so many holes      // sum of the weights of the solid cells, sum of the negative weights still open
  bool halt = false, cut = false; long nodes = 0, limit = 0; int qi[2 * NC], ni, qo[2 * NC], no; uint32_t planes; bool dead;
  void solid(St &s, int c) { u64 bad = 0; const Set &U = UP[orb[c]]; for (int j = 0; j < CW; j++) { u64 a = U.w[j] & ~s.I.w[j]; s.I.w[j] |= a; u64 b = swap2(a) & ~s.O.w[j]; s.O.w[j] |= b; for (; a; a &= a - 1) qi[ni++] = 64 * j + ctz(a); for (; b; b &= b - 1) qo[no++] = 64 * j + ctz(b); bad |= s.I.w[j] & s.O.w[j]; } if (bad) dead = true; }
  void empty(St &s, int c) { u64 bad = 0; const Set &U = UP[orb[c ^ 1]]; for (int j = 0; j < CW; j++) { u64 b = swap2(U.w[j]) & ~s.O.w[j]; s.O.w[j] |= b; for (; b; b &= b - 1) qo[no++] = 64 * j + ctz(b); bad |= s.I.w[j] & s.O.w[j]; } if (bad) dead = true; }
  void drop(St &s, int p, int k) { s.PF[p].clr(k); planes |= 1u << p; const Side *u = side[p][k]; for (int j = sides[p][k]; j--; u++) { Opt &o = s.opt[u->line]; o &= ~(Opt(1) << u->bit); if (!o && !(s.gone >> u->line & 1)) { s.gone |= lorb[u->line]; s.done |= lorb[u->line]; if (++s.miss > budget) dead = true; } } }
  // the part of in that is connected with region r, layer by layer
  Reg flood(int p, int r, const Reg &in) const { Reg rem = in, f; memset(&f, 0, sizeof f); f.set(r); rem.clr(r); for (u64 more = 1; more;) { Reg n; memset(&n, 0, sizeof n); for (int j = 0; j < Reg::W; j++) for (u64 b = f.w[j]; b; b &= b - 1) { const Reg &a = adj[p][64 * j + ctz(b)]; for (int i = 0; i < Reg::W; i++) n.w[i] |= a.w[i]; } more = 0; for (int j = 0; j < Reg::W; j++) more |= f.w[j] = n.w[j] & rem.w[j], rem.w[j] &= ~n.w[j]; } for (int j = 0; j < Reg::W; j++) rem.w[j] ^= in.w[j]; return rem; }
  // can a face inside x still have an edge with enough planes
  bool good(const St &s, int p, const Reg &x) const { uint32_t need = 0; for (int q = 0; q < N; q++) if (q != p) need |= uint32_t(!(s.gone >> line[p][q] & 1)) << q; for (int j = 0; j < Reg::W; j++) for (u64 b = x.w[j]; b && need; b &= b - 1) { const int k = 64 * j + ctz(b); const Side *u = side[p][k]; for (int i = sides[p][k]; i--; u++) need &= ~(uint32_t(s.opt[u->line] >> u->bit & 1) << u->plane); }
    Lin lost = 0; int k = s.miss; for (; need; need &= need - 1) { const int l = line[p][__builtin_ctz(need)]; if (!(lost >> l & 1)) { if (++k > budget) return false; lost |= lorb[l]; } } return true; }
  bool corner(St &s, int c0) {                                                 // corner c0 is on the good side of infinity
    int st[NK], n = 0; if (s.pos.has(c0)) return true; s.pos.set(c0); st[n++] = c0; constexpr Seg ROUND = Seg((1ULL << 2 * H) - 1);
    while (n) { const int c = st[--n], a = c ^ 1; if (s.pos.has(a)) return false; for (int j = 0; j < 8; j++) if (!s.O.has(star[a][j])) empty(s, star[a][j]); if (dead) return false;
      for (int j = 0; j < 3; j++) { const int l = cline[c][j]; const Seg old = s.cand[l], m = old & window[cpos[c][j]]; if (!m) return false; if (m == old) continue; s.cand[l] = m; for (int i = 0; i < 2 * H; i++) if (!(m & ~window[i] & ROUND)) { const int d = circle[l][i]; if (!s.pos.has(d)) s.pos.set(d), st[n++] = d; } } }
    return true; }
  // a region that is no wall of the solid: its two cells are equal
  bool strike(St &s, int p, int k) { drop(s, p, k); if (dead) return false; const int a = upper[p][k], b = nb[a][p]; if (s.I.has(a) && !s.I.has(b)) solid(s, b); if (s.O.has(b) && !s.O.has(a)) empty(s, a); return !dead; }
  bool prop(St &s) {
    for (;;) {
      while (ni || no) {
        if (dead) return false;
        if (ni) { const int c = qi[--ni]; s.sum += wt[c]; if (wt[c] < 0) s.left -= wt[c]; else s.leftp -= wt[c]; for (uint32_t w = low[c]; w; w &= w - 1) { const int p = __builtin_ctz(w), k = rid[c][p]; if (s.PF[p].has(k)) drop(s, p, k); }
          for (uint32_t w = high[c]; w; w &= w - 1) { const int p = __builtin_ctz(w), k = rid[c][p], d = nb[c][p]; if (!s.PF[p].has(k)) { if (!s.I.has(d)) solid(s, d); } else if (s.O.has(d)) s.FF[p].set(k); }
          for (int j = 0; j < ncorner[c]; j++) if (!s.pos.has(corners[c][j]) && !corner(s, corners[c][j])) return false; }
        else { const int c = qo[--no]; if (wt[c] < 0) s.left -= wt[c]; else s.leftp -= wt[c]; for (uint32_t w = high[c]; w; w &= w - 1) { const int p = __builtin_ctz(w), k = rid[c][p]; if (s.PF[p].has(k)) drop(s, p, k); }
          for (uint32_t w = low[c]; w; w &= w - 1) { const int p = __builtin_ctz(w), k = rid[c][p], d = nb[c][p]; if (!s.PF[p].has(k)) { if (!s.O.has(d)) empty(s, d); } else if (s.I.has(d)) s.FF[p].set(k); } }
      }
      if (dead) return false;
      { const int slack = goal - s.sum - s.left; if (slack < 0) return false; if (slack < max(maxneg, maxpos)) for (int j = 0; j < CW; j++) { const u64 kn = s.I.w[j] | s.O.w[j]; if (slack < maxneg) for (u64 a = NEG[slack + 1].w[j] & ~kn; a; a &= a - 1) { const int c = 64 * j + ctz(a); if (!s.I.has(c)) solid(s, c); } if (slack < maxpos) for (u64 a = POS[slack + 1].w[j] & ~kn; a; a &= a - 1) { const int c = 64 * j + ctz(a); if (!s.O.has(c)) empty(s, c); } if (dead) return false; } if (ni || no) continue; }
      if (gmin > -32000) { const int slack = s.sum + s.leftp - gmin; if (slack < 0) return false; if (slack < max(maxneg, maxpos)) for (int j = 0; j < CW; j++) { const u64 kn = s.I.w[j] | s.O.w[j]; if (slack < maxpos) for (u64 a = POS[slack + 1].w[j] & ~kn; a; a &= a - 1) { const int c = 64 * j + ctz(a); if (!s.I.has(c)) solid(s, c); } if (slack < maxneg) for (u64 a = NEG[slack + 1].w[j] & ~kn; a; a &= a - 1) { const int c = 64 * j + ctz(a); if (!s.O.has(c)) empty(s, c); } if (dead) return false; } if (ni || no) continue; }
      if (s.miss == budget) for (Lin w = ALL & ~s.done; w; w &= w - 1) if (const int l = ctz(w); !(s.opt[l] & (s.opt[l] - 1))) {      // the only possible edge of this pair
        const int o = ctz(s.opt[l]); const int16_t *q = quarter[l][o >> 1]; s.done |= Lin(1) << l; if (o & 1) { solid(s, q[3]); empty(s, q[2]); empty(s, q[1]); } else { empty(s, q[0]); solid(s, q[1]); solid(s, q[2]); } if (dead) return false; }
      if (ni || no) continue;
      if (!planes) return true;
      while (planes && !ni && !no) { const int p = __builtin_ctz(planes); planes &= planes - 1; Reg bad;
        if (s.FF[p].any()) { const Reg x = flood(p, s.FF[p].first(), s.PF[p]); u64 out = 0; for (int j = 0; j < Reg::W; j++) { out |= s.FF[p].w[j] & ~x.w[j]; bad.w[j] = s.PF[p].w[j] & ~x.w[j]; } if (out) return false; }
        else { bool some = false; memset(&bad, 0, sizeof bad); for (Reg rem = s.PF[p]; rem.any();) { const Reg x = flood(p, rem.first(), rem); const bool ok = good(s, p, x); some |= ok; for (int j = 0; j < Reg::W; j++) { if (!ok) bad.w[j] |= x.w[j]; rem.w[j] &= ~x.w[j]; } } if (!some) return false; }
        for (int j = 0; j < Reg::W; j++) for (u64 b = bad.w[j]; b; b &= b - 1) if (!strike(s, p, 64 * j + ctz(b))) return false;
        planes &= ~(1u << p); }
    }
  }
  // what to try first for a cell: 2 solid, 1 empty, 0 not known.  From a list of cells (the highest bit: solid; other cells: rest), or from a solid on the first planes
  vector<uint8_t> table = vector<uint8_t>(S, 0); vector<uint32_t> listed; int rest = 0, first = 0; const vector<char> *smaller = nullptr;
  void hint(const vector<uint32_t> &c, int r) { for (uint32_t m : listed) table[m & FULL] = 0; listed = c; for (uint32_t m : listed) table[m & FULL] = m >> 31 ? 2 : 1; rest = r; smaller = nullptr; }
  void hint(const vector<char> &b, int n) { smaller = &b; first = n; }
  int hintof(int m) const { if (smaller) return (*smaller)[m & ((1 << first) - 1)] ? 2 : 1; const int v = table[m]; return v ? v : rest; }
  // the cell that decides most in both cases
  struct Pick { int m = -1; bool first = false; long val = -1; }; void rate(Pick &b, const Set &kn, int c) const { const Set &u = UP[orb[c]], &d = UP[orb[c ^ 1]]; int x = 0, y = 0; for (int i = 0; i < CW; i++) { x += __builtin_popcountll((u.w[i] | swap2(u.w[i])) & ~kn.w[i]); y += __builtin_popcountll(swap2(d.w[i]) & ~kn.w[i]); } const long z = min(x, y) * 1000 + x + y; if (z > b.val) b = {c, x >= y, z}; }
  // after the cells in qi, qo were set: propagate, then branch
  template <class F> void go(St &s, F &found) {
    if (dead) return;
    { int sum = s.sum, left = s.left, lp = s.leftp; for (int i = 0; i < ni; i++) { const int w = wt[qi[i]]; sum += w; if (w < 0) left -= w; else lp -= w; } for (int i = 0; i < no; i++) { const int w = wt[qo[i]]; if (w < 0) left -= w; else lp -= w; } if (sum + left > goal || (gmin > -32000 && sum + lp < gmin)) return; }
    if (!prop(s)) return;
    Set kn; for (int j = 0; j < CW; j++) kn.w[j] = s.I.w[j] | s.O.w[j]; Pick b; for (int j = 0; j < CW; j++) for (u64 a = NEG[1].w[j] & ~kn.w[j]; a; a &= a - 1) rate(b, kn, 64 * j + ctz(a));      // cells with a negative weight first
    if (b.m < 0) { int best; for (;;) {      // the pair with the fewest options that has no edge yet
        int few = 1 << 20; best = -1; for (Lin w = ALL & ~s.done; w; w &= w - 1) if (const int l = ctz(w), k = pop(s.opt[l]); k < few) few = k, best = l; if (best < 0) break;
        const Reg &fp = s.FF[pa[best]], &fq = s.FF[qa[best]]; bool d = false; for (Opt o = s.opt[best]; o && !d; o &= o - 1) { const int i = ctz(o); d = fp.has(preg[best][i]) && fq.has(qreg[best][i]); } if (!d) break; s.done |= Lin(1) << best; }
      if (best >= 0) { Set rel; memset(&rel, 0, sizeof rel); for (Opt o = s.opt[best]; o; o &= o - 1) { const int i = ctz(o); const int16_t *q = quarter[best][i >> 1]; rel.set(q[i & 1 ? 3 : 0]); rel.set(q[1]); rel.set(q[2]); } for (int j = 0; j < CW; j++) for (u64 a = rel.w[j] & ~kn.w[j]; a; a &= a - 1) rate(b, kn, 64 * j + ctz(a)); if (b.m < 0) fail("no cell"); }
      else { for (int c = 0; c < NC; c++) if (!kn.has(c)) { b.m = c; break; } if (b.m < 0) { found(s); return; } } }
    if (const int v = hintof(mask[b.m])) b.first = v == 2; branch(s, b.m, b.first, found); branch(s, b.m, !b.first, found);
  }
  template <class F> void branch(const St &s0, int cell, bool sol, F &found) { if (halt || s0.miss > budget) return; nodes++; if (limit && nodes > limit) { cut = halt = true; return; } St s = s0; ni = no = 0; planes = 0; dead = false; if (sol) solid(s, cell); else empty(s, cell); go(s, found); }
  // the conditions of test that decide: bounded, every plane carries one open disc, every corner is allowed
  bool quick(const Set &I) const {
    for (int j = 0; j < CW; j++) if (I.w[j] & I.w[j] >> 1 & 0x5555555555555555ULL) return false;
    static const auto fine = [] { array<bool, 256> g{}; for (int f = 0; f < 256; f++) for (int t = 0; t < 8 && !g[f]; t++) { bool mono = true; int k = 0; for (int j = 0; j < 8; j++) { k |= (f >> (j ^ t) & 1) << j; for (int b = 1; b < 8; b *= 2) if (!(j & b) && (f >> (j ^ t) & 1) && !(f >> ((j | b) ^ t) & 1)) mono = false; } g[f] = mono && k != 0b11101000; } return g; }();
    bool in[NC]; for (int c = 0; c < NC; c += 2) in[c] = in[c + 1] = I.has(c) || I.has(c + 1); for (int k = 0; k < NK; k += 2) { int f = 0; for (int j = 0; j < 8; j++) f |= in[star[k][7 - j]] << j; if (!fine[f]) return false; }
    int8_t low2[N][NR]; Reg F[N]; int chi[N]; for (int p = 0; p < N; p++) { memset(&F[p], 0, sizeof F[p]); chi[p] = 0; for (int k = 0; k < NR; k++) { const int a = upper[p][k], b = nb[a][p]; low2[p][k] = in[a] == in[b] ? -1 : in[b]; if (low2[p][k] >= 0) F[p].set(k), chi[p]++; } if (!F[p].any()) return false; }
    for (int l = 0; l < L; l++) { const int p = pa[l], q = qa[l]; for (int s = 0; s < 2 * H; s++) { const int a = low2[p][preg[l][2 * s]], b = low2[p][preg[l][2 * s + 1]], c = low2[q][qreg[l][2 * s]], d = low2[q][qreg[l][2 * s + 1]]; chi[p] -= a >= 0 && a == b; chi[q] -= c >= 0 && c == d; } }
    for (int k = 0; k < NK; k++) for (int j = 0; j < 3; j++) { const int p = cplane[k][j], u = j == 0 ? 2 : 1, w = j == 2 ? 2 : 4; int e = -2; bool same = true; for (int m : {0, u, w, u | w}) { const int g = low2[p][rid[star[k][7 - m]][p]]; if (g < 0 || (e != -2 && g != e)) { same = false; break; } e = g; } chi[p] += same; }
    for (int p = 0; p < N; p++) { if (chi[p] != 2) return false; const Reg one = flood(p, F[p].first(), F[p]); if (2 * one.count() != F[p].count()) return false; }
    return true; }
  // up to 11 planes: is there a plane at infinity that misses the solid
  bool bounded(const OM &A, const Set &I) const { Extender E(A); vector<pair<int, int>> given; for (int k = 0; k < NK; k++) { bool any = false; for (int j = 0; j < 8; j++) any |= I.has(star[k][j]); if (!any) continue; const int a = cplane[k][0], b = cplane[k][1], c = cplane[k][2]; int d = 0; while (d == a || d == b || d == c) d++; const int up = mask[star[k][0]] >> d & 1; given.push_back({E.id.at({a, b, c}), A.chi[a][b][c][d] * (up ? 1 : -1)}); }
    map<int, int> sg; for (auto [t, v] : given) if (sg.count(t) && sg[t] != v) return false; else sg[t] = v; return E.possible(given); }
  // tables of the planes in geometry; then the root: what follows from the given cells
  void tables() { classes(); if (uneven) return; orient(); weights(); }
  bool opposite(int c) const { for (size_t k = 0; k < g.size(); k++) if (partner[k][c] == (c ^ 1)) return true; return false; }
  const uint8_t *inf = nullptr;      // given plane at infinity: the solid keeps away from it
  bool root(St &s, const vector<int> &out, const vector<int> &in) { memset(&s, 0, sizeof s); s.left = allneg; s.leftp = allpos; for (int p = 0; p < N; p++) for (int k = 0; k < NR; k++) s.PF[p].set(k); for (int l = 0; l < L; l++) s.opt[l] = 4 * H == 8 * int(sizeof(Opt)) ? ~Opt(0) : (Opt(1) << (4 * H) % (8 * int(sizeof(Opt)))) - 1, s.cand[l] = Seg((1ULL << 2 * H) - 1); ni = no = 0; planes = FULL; dead = false;
    for (int c = 0; c < NC; c++) if ((npos[c] <= 3 || opposite(c)) && !s.O.has(c)) empty(s, c); for (int c : out) if (!s.O.has(c)) empty(s, c); for (int c : in) if (!s.I.has(c)) solid(s, c); if (inf) for (int t = 0; t < NT; t++) { if (inf[t] == 2) { for (int k = 2 * t; k < 2 * t + 2; k++) for (int j = 0; j < 8; j++) if (!s.O.has(star[k][j])) empty(s, star[k][j]); } else if (!dead && !corner(s, 2 * t + !inf[t])) return false; if (dead) return false; } return !dead && prop(s); }
};
