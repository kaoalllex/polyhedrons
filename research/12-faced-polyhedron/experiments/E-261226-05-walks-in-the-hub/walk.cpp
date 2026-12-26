// Descent led by the number of missing pair orbits, inside the exact limits at a hub: reviews/2026-12-26-hub/hubwalk.cpp for even and odd numbers of planes, with an upper limit for the genus and searches of two depths.
// walk SEED SECONDS LIM BMAX T IDLE OUT "bases of the copies"      -DPLANES=N;  every hit goes to OUT as "- side | points | copies | cells", read by exact.py
// env GMAX: at most so many holes;  LIM2, DEEPV, Q: a share Q of the searches gets LIM2 nodes while at most DEEPV pair orbits are missing.  A base may occur twice (three sheets).
#include "search.hpp"
#include <chrono>
#include <random>
#include <sstream>
#include <string>
static const int N = PLANES, K = N / 2; static Search<N> X; typedef array<double, 4> V; typedef array<V, 3> Pl;      // Pl: entries of order 1, e and t; 1 >> e >> t >> e * e
static V turn(const V &p) { return {-p[0], -p[1], p[2], p[3]}; }
static double det4(const V &a, const V &b, const V &c, const V &d) { auto d3 = [&](int i, int j, int k) { return b[i] * (c[j] * d[k] - c[k] * d[j]) - b[j] * (c[i] * d[k] - c[k] * d[i]) + b[k] * (c[i] * d[j] - c[j] * d[i]); }; return a[0] * d3(1, 2, 3) - a[1] * d3(0, 2, 3) + a[2] * d3(0, 1, 3) - a[3] * d3(0, 1, 2); }
static vector<char> sol; static string cells;      // the last result of score, as a hint for the next search; its solid cells if no pair is missing
// least number of missing pair orbits if it is <= top; top + 1: more than top; -1: undecided
static int score(const OM &E, long lim, int top) { static array<int, N> g; for (int i = 0; i < N; i++) g[i] = (N & 1) && i == N - 1 ? i : i ^ 1;
  X.gens = {g}; X.geometry(E); if (X.idx[0] >= 0) return top + 1; X.mem.clear(); X.classes(); X.lineorbits(); X.force0.clear(); X.force1.clear(); int best = top + 1;
  static const int LOW = N & 1 ? (N - 3) / 2 : N / 2 - 1; for (int c = 0; c < X.NC; c++) if (__builtin_popcount(X.mask[c]) <= LOW) X.force0.push_back(c);      // a cell inside so few planes is empty in every known solid
  for (int b = top; b >= 0; b = best - 1) { X.setbudget(b); X.limit = lim; X.nodes = 0; X.cut = X.halt = false; bool ok = false;
    X.one(0, [&](const Search<N>::St &st) { auto r = X.test(E, st.I); if (!r.discs || !r.corners || !r.bounded) return; ok = true; best = min<int>(best, st.miss); sol.assign(1 << N, 0); for (int c = 0; c < X.NC; c++) sol[X.mask[c]] = st.I.has(c) ? 2 : 1; X.hint = sol;
      if (!best) { cells.clear(); for (int c = 0; c < X.NC; c++) if (st.I.has(c)) cells += " " + to_string(X.mask[c]); } X.halt = true; });
    if (ok) continue; if (X.cut) return best > top ? -1 : best; break; }
  return best; }
static double lead(const array<Pl, N> &P, const int8_t *q, int lev) { auto d = [&](int a, int b, int c, int e) { return det4(P[q[0]][a], P[q[1]][b], P[q[2]][c], P[q[3]][e]); };
  if (lev == 0) return d(0, 0, 0, 0); if (lev < 3) return d(lev, 0, 0, 0) + d(0, lev, 0, 0) + d(0, 0, lev, 0) + d(0, 0, 0, lev); return d(1, 1, 0, 0) + d(1, 0, 1, 0) + d(1, 0, 0, 1) + d(0, 1, 1, 0) + d(0, 1, 0, 1) + d(0, 0, 1, 1); }
struct St { double p[K][3], w[K][4]; int side; };      // points y z offset; copies: difference to the base; side: planes turned over
int main(int, char **a) { mt19937_64 R(atol(a[1])); const double sec = atof(a[2]), T = atof(a[5]); const long lim = atol(a[3]); const int bmax = atoi(a[4]), IDLE = atoi(a[6]); FILE *out = fopen(a[7], "a"); vector<int> base; { stringstream s(a[8]); int x; while (s >> x) base.push_back(x); } const int M = K - base.size();
  auto env = [](const char *n, double d) { return getenv(n) ? atof(getenv(n)) : d; }; const long LIM2 = env("LIM2", lim); const int DEEPV = env("DEEPV", -1); const double Q = env("Q", 0); if (int g = env("GMAX", 0)) X.gmin = 1 - g;
  normal_distribution<double> G; uniform_real_distribution<double> U; auto t0 = chrono::steady_clock::now(); auto now = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }; auto wild = [&] { return (R() & 1 ? 1 : -1) * exp(1.2 * G(R)); };
  vector<char> dbl(M); for (int b : base) dbl[b] = 1;
  auto build = [&](const St &s) { array<Pl, N> P; for (auto &p : P) for (auto &v : p) v = {0, 0, 0, 0}; for (int i = 0; i < M; i++) { P[2 * i][0] = {1, s.p[i][0], -1, s.p[i][1]}; P[2 * i][dbl[i] ? 1 : 2] = {s.p[i][2], 0, s.p[i][2], 0}; }
    for (size_t j = 0; j < base.size(); j++) { auto &q = P[2 * (M + j)]; q[0] = P[2 * base[j]][0]; q[1] = P[2 * base[j]][1]; for (int c = 0; c < 4; c++) q[1][c] += s.w[j][c]; } for (int i = 0; i < K; i++) for (int l = 0; l < 3; l++) P[2 * i + 1][l] = turn(P[2 * i][l]); if (N & 1) P[N - 1][0] = {0, 0, 0, 1}; return P; };
  auto draw = [&] { St s; double cy = wild(), cz = wild(); for (int i = 0; i < M; i++) s.p[i][0] = wild() + cy, s.p[i][1] = wild() + cz, s.p[i][2] = wild(); for (auto &w : s.w) for (double &x : w) x = wild(); s.side = R() & ((1 << (K + (N & 1))) - 1); return s; };
  // the order of every determinant is the same for all parameters: found once with random ones
  struct Four { int8_t q[4]; int lev; }; vector<Four> F; for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) for (int k = j + 1; k < N; k++) for (int l = k + 1; l < N; l++) F.push_back({{int8_t(i), int8_t(j), int8_t(k), int8_t(l)}, 9});
  for (int it = 0; it < 12; it++) { St g; for (auto &p : g.p) for (double &x : p) x = G(R); for (auto &w : g.w) for (double &x : w) x = G(R); auto P = build(g); for (auto &q : F) for (int l = 0; l < 4; l++) if (fabs(lead(P, q.q, l)) > 1e-7) { q.lev = min(q.lev, l); break; } } int none = 0; for (auto &q : F) none += q.lev == 9; if (none) { printf("%d determinants undefined\n", none); return 1; }
  auto om = [&](const St &s, OM &A) { auto P = build(s); A.n = N; memset(A.chi, 0, sizeof A.chi); u64 h = 5; for (auto &q : F) { bool plus = lead(P, q.q, q.lev) > 0; for (int c = 0; c < 4; c++) if (s.side >> (q.q[c] / 2) & 1) plus = !plus; A.set(q.q[0], q.q[1], q.q[2], q.q[3], plus ? 1 : -1); h = mix(h * 2 + plus + 0x9e3779b97f4a7c15ULL); } return h; };
  auto step = [&](St &s) { double u = U(R), z = exp(log(.003) + U(R) * log(1000.)); if (u < .08) { s.side ^= 1 << R() % (K + (N & 1)); return; } double &x = u < .65 || base.empty() ? s.p[R() % M][R() % 7 == 0 ? 2 : R() % 2] : s.w[R() % base.size()][R() % 4];
    if (R() % 12 == 0) x = -x; else { double w = x + z * G(R) * (fabs(x) + .1); if (fabs(w) < 1e3) x = w; } };      // the limit does not change under scales: without a bound the numbers drift until signs are lost
  long walks = 0, evals = 0, open = 0, hits = 0, deep = 0; map<int, int> begin, low; unordered_map<u64, int> memo; unordered_map<u64, pair<int, long>> more; double first = -1;      // more: type -> (missing orbits, nodes) of a search without a result
  while (now() < sec) { if (memo.size() + more.size() > 4000000) memo.clear(), more.clear(); St s = draw(); OM E; om(s, E); X.hint.clear(); int v = score(E, lim, bmax); evals++; if (v < 0 || v > bmax) continue; walks++; begin[v]++; vector<char> cur = sol; int best = v, idle = 0;
    while (idle < IDLE && now() < sec && v > 0) { idle++; St r = s; step(r); if (R() % 3 == 0) step(r); const int top = min(bmax, int(v - T * log(1 - U(R)))); const u64 h = om(r, E); int e; bool fresh = false;
      if (auto it = memo.find(h); it != memo.end()) { e = it->second; if (e > top) continue; }
      else { const bool d = v <= DEEPV && U(R) < Q; const long nodes = d ? LIM2 : lim; auto m = more.find(h); if (m != more.end() && m->second.first >= top && m->second.second >= nodes) continue; X.hint = cur; e = score(E, nodes, top); evals++; deep += d; if (e < 0) { open++; more[h] = {top, nodes}; continue; } if (e > top) { more[h] = {top, 1L << 60}; continue; } memo[h] = e; fresh = true; }
      if (fresh) cur = sol; s = r; v = e; if (v < best) best = v, idle = 0; }
    low[best]++; if (v) continue; hits++; if (first < 0) first = now(); om(s, E); X.hint = cur; if (score(E, 0, 0)) { printf("a hit was lost\n"); return 1; }
    fprintf(out, "- %d |", s.side); for (int i = 0; i < M; i++) fprintf(out, " %.17g,%.17g,%.17g", s.p[i][0], s.p[i][1], s.p[i][2]); fprintf(out, " |"); for (size_t j = 0; j < base.size(); j++) fprintf(out, " %.17g,%.17g,%.17g,%.17g", s.w[j][0], s.w[j][1], s.w[j][2], s.w[j][3]); fprintf(out, " |%s\n", cells.c_str()); fflush(out); }
  printf("N %d copies '%s' seed %s: %.0f s, %ld walks, %ld scores, %ld undecided, %ld deep; %ld solids, first %.1f s; lowest:", N, a[8], a[1], now(), walks, evals, open, deep, hits, first); for (auto [b, c] : low) printf(" %d:%d", b, c); printf("; start:"); for (auto [b, c] : begin) printf(" %d:%d", b, c); puts(""); }
