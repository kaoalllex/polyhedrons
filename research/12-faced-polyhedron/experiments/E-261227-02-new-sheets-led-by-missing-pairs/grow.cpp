// New sheets on a known solid: N = NA + NEW planes, the new ones infinitely close to planes of the solid.  A walk over their positions, led by the least number of missing pairs (as walk.cpp of E-261226-05).
// Cells that do not lie between the sheets of one bundle (an old plane and its new sheets) keep their state; the walk moves the new sheets, and the old planes as long as their type stays.
// grow SEED SECONDS LIM BMAX T IDLE OUT "I I .." SOLIDS      -DPLANES=N -DNEW=.. -DHALF=0 or 1
//   the list names the old plane of every new sheet; HALF=1: the solid has a half-turn that exchanges its planes 2k and 2k + 1 and keeps an odd last one, new sheets come in pairs s, s' and the list has one number for each pair
//   SOLIDS: lines "n a,b,c,d ... cells c c c": planes with the solid on their positive side, the half-turn is (a, b, c, d) -> (-a, -b, c, d); cells: sets of planes with the cell on their positive side
// OUT: "N missing line | planes, a new one as its old one | differences of the new sheets | cells | list";  env SAVE: also the best states with at most so many missing orbits;  LIM2, DEEPV, Q: a share Q of the searches gets
// LIM2 nodes while at most DEEPV orbits are missing;  GMAX: at most so many holes
#include "search.hpp"
#include <chrono>
#include <cmath>
#include <fstream>
#include <random>
#include <sstream>
#include <string>
typedef array<double, 4> V;
static const int N = PLANES, NA = N - NEW, STEP = HALF ? 2 : 1, OLD = HALF ? NA / 2 * 2 : NA, KEPT = OLD < NA ? OLD : -1;      // KEPT: the plane that the half-turn keeps
static Search<N> X; static vector<int8_t> state; static vector<char> sol; static bool proven;      // state: of a set of planes, 1 solid, 0 empty, -1 free;  sol, proven: the last result of score, as a hint for the next search, and was the search complete
static V turn(const V &p) { return {-p[0], -p[1], p[2], p[3]}; }
static double det4(const V &a, const V &b, const V &c, const V &d) { auto d3 = [&](int i, int j, int k) { return b[i] * (c[j] * d[k] - c[k] * d[j]) - b[j] * (c[i] * d[k] - c[k] * d[i]) + b[k] * (c[i] * d[j] - c[j] * d[i]); }; return a[0] * d3(1, 2, 3) - a[1] * d3(0, 2, 3) + a[2] * d3(0, 1, 3) - a[3] * d3(0, 1, 2); }
// least number of missing pair orbits if it is <= top; top + 1: more than top; -1: undecided
static int score(const OM &E, long lim, int top) {
  proven = true; X.gens.clear(); if (HALF) { array<int, N> g; for (int i = 0; i < N; i++) g[i] = i < OLD ? i ^ 1 : i < NA ? i : NA + ((i - NA) ^ 1); X.gens = {g}; }
  X.geometry(E); if (X.idx[0] >= 0) return top + 1; X.mem.clear(); if (HALF) X.classes(); X.lineorbits(); X.force0.clear(); vector<int> solid; for (int c = 0; c < X.NC; c++) { const int z = state[X.mask[c]]; if (z == 1) solid.push_back(c); else if (z == 0) X.force0.push_back(c); }
  // the kept face contains the point of its plane on the axis: of the two lifts of the wall there exactly one has a solid cell on the inner side (E-261226-05, amendment 1)
  vector<array<int, 2>> centre; if (KEPT >= 0) { const int f = 1 << KEPT; for (int k = 0; k < 1 << (N / 2); k++) { int q = 0; for (int i = 0; i < N / 2; i++) if (k >> i & 1) q |= 3 << (2 * i < OLD ? 2 * i : 2 * i + 1); if (X.idx[q] >= 0 && X.idx[q | f] >= 0 && state[q | f] && state[q] != 1) centre.push_back({X.idx[q | f], X.idx[q]}); } if (centre.empty()) return top + 1; } else centre.push_back({-1, -1});
  int best = top + 1; const auto root = X.force0; for (int b = top; b >= 0; b = best - 1) { X.setbudget(b); bool ok = false, cut = false;
    for (auto [in, out] : centre) { X.force0 = root; X.force1 = solid; if (in >= 0) X.force1.push_back(in), X.force0.push_back(out); X.limit = lim; X.nodes = 0; X.cut = X.halt = false;
      X.one(0, [&](const Search<N>::St &st) { auto r = X.test(E, st.I); if (!r.discs || !r.corners || !r.bounded) return; ok = true; best = min<int>(best, st.miss); sol.assign(1 << N, 0); for (int c = 0; c < X.NC; c++) sol[X.mask[c]] = st.I.has(c) ? 2 : 1; X.hint = sol; X.halt = true; });
      if (ok) break; cut |= X.cut; }
    if (ok) continue; if (cut) { proven = false; return best > top ? -1 : best; } break; }
  return best; }
struct St { array<V, NA> p; array<V, NEW> w; int side; };      // old planes; new sheets as differences; side: new planes turned over
struct Old { St s; vector<char> in; };
struct Known { int8_t ub = 99, lb = 0, top = -1; long nodes = 0; };      // of a type of planes: a solid with ub missing orbits is known, none has fewer than lb; a search for at most top with so many nodes had no answer
int main(int, char **a) {
  mt19937_64 R(atol(a[1])); const double sec = atof(a[2]), T = atof(a[5]); const long lim = atol(a[3]); const int bmax = atoi(a[4]), IDLE = atoi(a[6]); FILE *out = fopen(a[7], "a"); int at[NEW]; { stringstream s(a[8]); for (int i = 0; i < NEW; i += STEP) { if (!(s >> at[i])) return 1; if (HALF) at[i + 1] = at[i] ^ 1; } }
  auto env = [](const char *n, double d) { return getenv(n) ? atof(getenv(n)) : d; }; const long LIM2 = env("LIM2", lim); const int DEEPV = env("DEEPV", -1), SAVE = env("SAVE", 0); const double Q = env("Q", 0); if (int g = env("GMAX", 0)) X.gmin = 1 - g; FILE *save = SAVE ? fopen((string(a[7]) + ".near").c_str(), "a") : nullptr;
  normal_distribution<double> G; uniform_real_distribution<double> U; auto t0 = chrono::steady_clock::now(); auto now = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
  auto norm = [](V &h) { double m = 0; for (double x : h) m += x * x; m = 1 / sqrt(m); for (double &x : h) x *= m; };
  vector<Old> olds; { ifstream f(a[9]); string line; while (getline(f, line)) { stringstream ss(line); int n; if (!(ss >> n) || n != NA) continue; Old o; o.s.side = 0; for (V &v : o.s.p) { string t; ss >> t; if (sscanf(t.c_str(), "%lf,%lf,%lf,%lf", &v[0], &v[1], &v[2], &v[3]) != 4) return 1; norm(v); } for (int i = 0; HALF && i < OLD; i += 2) { const V u = turn(o.s.p[i]); for (int c = 0; c < 4; c++) if (fabs(u[c] - o.s.p[i + 1][c]) > 1e-7) { puts("no pair"); return 1; } o.s.p[i + 1] = u; }
      string w; ss >> w; o.in.assign(1 << NA, 0); int c; while (ss >> c) o.in[c] = 1; olds.push_back(o); } } if (olds.empty()) { puts("no solids"); return 1; }
  // a determinant with sheets of one bundle is a power of the small distance times a number: the lowest power that is not zero for all planes, found once with random ones
  struct Four { int8_t q[4]; int8_t lev; bool old; }; vector<Four> F; for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) for (int k = j + 1; k < N; k++) for (int l = k + 1; l < N; l++) F.push_back({{int8_t(i), int8_t(j), int8_t(k), int8_t(l)}, 9, l < NA});
  auto lead = [&](const array<array<V, 2>, N> &P, const int8_t *q, int lev) { double x = 0; for (int t = 0; t < 16; t++) if (__builtin_popcount(t) == lev) x += det4(P[q[0]][t & 1], P[q[1]][t >> 1 & 1], P[q[2]][t >> 2 & 1], P[q[3]][t >> 3 & 1]); return x; };
  auto build = [&](const St &s) { array<array<V, 2>, N> P; for (int i = 0; i < N; i++) P[i] = {s.p[i < NA ? i : at[i - NA]], i < NA ? V{0, 0, 0, 0} : s.w[i - NA]}; return P; };
  auto pairs = [&](St &s) { if (HALF) { for (int i = 0; i < OLD; i += 2) s.p[i + 1] = turn(s.p[i]); if (KEPT >= 0) s.p[KEPT][0] = s.p[KEPT][1] = 0; for (int i = 0; i < NEW; i += 2) s.w[i + 1] = turn(s.w[i]); } };
  for (int it = 0; it < 12; it++) { St g; for (V &v : g.p) for (double &x : v) x = G(R); for (V &v : g.w) for (double &x : v) x = G(R); pairs(g); auto P = build(g); for (auto &q : F) for (int l = 0; l < 4; l++) if (fabs(lead(P, q.q, l)) > 1e-7) { q.lev = min<int>(q.lev, l); break; } } for (auto &q : F) if (q.lev == 9) { puts("a determinant is always zero"); return 1; }
  // signs of the planes s; fine: no determinant is nearly zero; old: a name of the type of the old planes
  bool fine; u64 old_type; auto om = [&](const St &s, OM &A) { auto P = build(s); A.n = N; memset(A.chi, 0, sizeof A.chi); u64 h = 5; old_type = 7; fine = true; for (auto &q : F) { const double d = lead(P, q.q, q.lev); fine &= fabs(d) > 1e-12; bool plus = d > 0; if (q.old) old_type = mix(old_type * 2 + plus + 0x9e3779b97f4a7c15ULL); for (int c = 0; c < 4; c++) if (s.side >> q.q[c] & 1) plus = !plus; A.set(q.q[0], q.q[1], q.q[2], q.q[3], plus ? 1 : -1); h = mix(h * 2 + plus + 0x9e3779b97f4a7c15ULL); } return h; };
  vector<vector<int>> bundle; for (int i = 0; i < NA; i++) { vector<int> b = {i}; for (int j = 0; j < NEW; j++) if (at[j] == i) b.push_back(NA + j); if (b.size() > 1) bundle.push_back(b); }
  auto fill = [&](const Old &o, int side) { state.assign(1 << N, -1); for (int m = 0; m < 1 << N; m++) { const int r = m ^ side; bool main = true; for (auto &b : bundle) for (int x : b) main &= (r >> x & 1) == (r >> b[0] & 1); if (main) state[m] = o.in[m & ((1 << NA) - 1)]; } };
  auto step = [&](St &s) { const double u = U(R), z = exp(log(.003) + U(R) * log(1000.)); const int j = R() % (NEW / STEP) * STEP; if (u < .05) { s.side ^= (HALF ? 3 : 1) << (NA + j); return; }
    if (u < .15) { const int i = R() % (OLD / STEP + (KEPT >= 0)) * STEP; V &h = s.p[i]; if (R() & 1) h[R() % 4] += .1 * z * G(R); else for (double &x : h) x += .1 * z * G(R); if (i == KEPT) h[0] = h[1] = 0; norm(h); pairs(s); return; }
    V &w = s.w[j]; double m = 0; for (double x : w) m += fabs(x) / 4; if (u < .25) { const double f = exp(z * G(R)); for (double &x : w) x *= f; } else if (u < .65) w[R() % 4] += z * m * G(R); else for (double &x : w) x += z * m * G(R); m = 0; for (double x : w) m = max(m, fabs(x)); if (m > 1e3 || m < 1e-3) for (double &x : w) x /= m; pairs(s); };
  long walks = 0, evals = 0, open = 0, hits = 0; map<int, int> low; double first = -1; auto E = make_unique<OM>();
  while (now() < sec) {
    const long which = (walks++ + atol(a[1])) % olds.size(); const Old &old = olds[which]; St s = old.s; for (V &w : s.w) for (double &x : w) x = G(R); for (int j = 0; j < NEW; j += STEP) if (R() & 1) s.side ^= (HALF ? 3 : 1) << (NA + j); pairs(s);
    const u64 h0 = om(s, *E), mine = old_type; if (!fine) { low[98]++; continue; } int side = s.side; fill(old, side); unordered_map<u64, Known> known; X.hint.clear(); int v = score(*E, lim, bmax); evals++; if (v < 0 || v > bmax) { low[99]++; continue; }
    vector<char> cur = sol, at_best = sol; St top_s = s; int best = v, idle = 0; unordered_map<u64, vector<char>> own = {{h0, cur}}; { Known &k = known[h0]; k.ub = v; if (proven) k.lb = v; }
    auto look = [&](Known &k, long nodes, int top) { X.hint = cur; const int e = score(*E, nodes, top); evals++; if (e >= 0 && e <= top) k.ub = min<int>(k.ub, e); if (proven) k.lb = max<int>(k.lb, e); else { k.top = min(top, k.ub - 1); k.nodes = nodes; } return e; };
    while (idle < IDLE && now() < sec && v > 0) { idle++; St r = s; step(r); if (R() % 3 == 0) step(r); const int top = min(bmax, int(v - T * log(1 - U(R)))); const u64 h = om(r, *E); if (!fine || old_type != mine) continue; if (r.side != side) fill(old, side = r.side);
      Known &k = known[h]; if (k.lb > top) continue; const long nodes = v <= DEEPV && U(R) < Q ? LIM2 : lim; if (k.ub <= top) if (auto o = own.find(h); o != own.end()) { cur = o->second; s = r; v = k.ub; continue; } if (k.ub > top && k.top == top && k.nodes >= nodes) continue;
      const int e = look(k, k.ub <= top ? lim : nodes, k.ub <= top ? int(k.ub) : top); if (e < 0) open++; if (e < 0 || e > top) continue; cur = sol; s = r; v = e;
      while (v > 0 && v <= DEEPV && k.lb < v && !(k.top == v - 1 && k.nodes >= LIM2)) { const int b = look(k, LIM2, v - 1); if (b < 0 || b >= v) break; cur = sol; v = b; }      // is there a better solid on the planes just reached?
      own[h] = cur; if (v < best) best = v, idle = 0, top_s = s, at_best = cur; }
    low[best]++; auto put = [&](FILE *f) { fprintf(f, "%d %d %ld |", N, best, which); auto P = build(top_s); for (int l = 0; l < 2; l++) { for (int i = l ? NA : 0; i < N; i++) { const double t = top_s.side >> i & 1 ? -1 : 1; fprintf(f, " %.17g,%.17g,%.17g,%.17g", t * P[i][l][0], t * P[i][l][1], t * P[i][l][2], t * P[i][l][3]); } fprintf(f, " |"); } for (int m = 0; m < 1 << N; m++) if (at_best[m] == 2) fprintf(f, " %d", m); fprintf(f, " | %s\n", a[8]); fflush(f); };
    if (!best) { hits++; if (first < 0) first = now(); put(out); } else if (best <= SAVE) put(save); }
  printf("N %d sheets at %s seed %s: %.0f s, %ld walks, %ld scores, %ld undecided; %ld solids, first %.1f s; lowest:", N, a[8], a[1], now(), walks, evals, open, hits, first); for (auto [b, c] : low) printf(" %d:%d", b, c); puts(""); }
