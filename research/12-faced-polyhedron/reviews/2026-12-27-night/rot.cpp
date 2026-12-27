// Descent led by the number of missing pair orbits on real planes with a rotation of order Q (the half-turn walk of walk.cpp outside the limits and for other orders).
// rot SEED SECONDS LIM BMAX T IDLE OUT      -DPLANES=N -DORDER=Q;  planes Qk .. Qk + Q - 1 are one orbit, a kept plane is the last one;  hits go to OUT as "n planes | cells"
// env as for walk.cpp;  LOW: cells inside at most so many planes are empty (default as in walk.cpp)
#include "search.hpp"
#include <chrono>
#include <random>
#include <fstream>
#include <sstream>
#include <string>
#ifndef ORDER
#define ORDER 3
#endif
static const int N = PLANES, O = ORDER, K = N / O, ODD = N % O; static_assert(ODD <= 1); static Search<N> X; typedef array<double, 4> V; static constexpr u64 ORB = (1ULL << O) - 1;
static V turn(const V &p, int k = 1) { static const double w = 2 * acos(-1.) / O; const double c = O == 2 ? (k & 1 ? -1 : 1) : cos(w * k), s = O == 2 ? 0 : sin(w * k); return {c * p[0] - s * p[1], s * p[0] + c * p[1], p[2], p[3]}; }
static double det4(const V &a, const V &b, const V &c, const V &d) { auto d3 = [&](int i, int j, int k) { return b[i] * (c[j] * d[k] - c[k] * d[j]) - b[j] * (c[i] * d[k] - c[k] * d[i]) + b[k] * (c[i] * d[j] - c[j] * d[i]); }; return a[0] * d3(1, 2, 3) - a[1] * d3(0, 2, 3) + a[2] * d3(0, 1, 3) - a[3] * d3(0, 1, 2); }
static vector<char> sol; static string cells; static bool proven;      // the last result of score, as a hint for the next search; its solid cells if no pair is missing; was the search complete
// least number of missing pair orbits if it is <= top; top + 1: more than top; -1: undecided
static int score(const OM &E, long lim, int top) { proven = true; static array<int, N> g; for (int i = 0; i < N; i++) g[i] = i >= K * O ? i : i / O * O + (i + 1) % O;
  X.gens = {g}; X.geometry(E); if (X.idx[0] >= 0) return top + 1; X.mem.clear(); X.classes(); X.lineorbits(); X.force0.clear(); X.force1.clear(); int best = top + 1;
  static const int LOW = getenv("LOW") ? atoi(getenv("LOW")) : N & 1 ? (N - 3) / 2 : N / 2 - 1; for (int c = 0; c < X.NC; c++) if (__builtin_popcount(X.mask[c]) <= LOW) X.force0.push_back(c);      // a cell inside so few planes is empty in every known solid
  // The kept face is a disc that the half-turn maps to itself, so it contains the point of its plane on the axis: of the two lifts of this wall exactly one has a solid cell on the inner side of the plane.
  // The cells on the axis are the sets of planes that the half-turn keeps.
  vector<array<int, 2>> centre; if (ODD) { const int f = 1 << (N - 1); for (int k = 0; k < 1 << K; k++) { int q = 0; for (int i = 0; i < K; i++) if (k >> i & 1) q |= ORB << (O * i); if (X.idx[q] >= 0 && X.idx[q | f] >= 0 && __builtin_popcount(q | f) > LOW) centre.push_back({X.idx[q | f], X.idx[q]}); } if (centre.empty()) return top + 1; } else centre.push_back({-1, -1});
  const auto root = X.force0; for (int b = top; b >= 0; b = best - 1) { X.setbudget(b); bool ok = false, cut = false;
    for (auto [in, out] : centre) { X.force0 = root; X.force1.clear(); if (in >= 0) X.force1.push_back(in), X.force0.push_back(out); X.limit = lim; X.nodes = 0; X.cut = X.halt = false;
      X.one(0, [&](const Search<N>::St &st) { auto r = X.test(E, st.I); if (!r.discs || !r.corners || !r.bounded) return; ok = true; best = min<int>(best, st.miss); sol.assign(1 << N, 0); for (int c = 0; c < X.NC; c++) sol[X.mask[c]] = st.I.has(c) ? 2 : 1; X.hint = sol;
        if (!best) { cells.clear(); for (int c = 0; c < X.NC; c++) if (st.I.has(c)) cells += " " + to_string(X.mask[c]); } X.halt = true; });
      if (ok) break; cut |= X.cut; }
    if (ok) continue; if (cut) { proven = false; return best > top ? -1 : best; } break; }
  return best; }
struct St { V p[K + 1]; };      // one plane of every orbit; the kept plane last
// what is known about a type of planes: a solid with ub missing orbits was found, none has fewer than lb; a search for at most top orbits with so many nodes ended without an answer
struct Known { int8_t ub = 99, lb = 0, top = -1; long nodes = 0; };
int main(int, char **a) { mt19937_64 R(atol(a[1])); const double sec = atof(a[2]), T = atof(a[5]); const long lim = atol(a[3]); const int bmax = atoi(a[4]), IDLE = atoi(a[6]); FILE *out = fopen(a[7], "a");
  auto env = [](const char *n, double d) { return getenv(n) ? atof(getenv(n)) : d; }; const long LIM2 = env("LIM2", lim); const int DEEPV = env("DEEPV", -1); const double Q = env("Q", 0); if (int g = env("GMAX", 0)) X.gmin = 1 - g;
  normal_distribution<double> G; uniform_real_distribution<double> U; auto t0 = chrono::steady_clock::now(); auto now = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }; auto wild = [&](double w) { return (R() & 1 ? 1 : -1) * exp(w * G(R)); };
  auto norm = [](V &h) { double m = 0; for (double x : h) m += x * x; m = 1 / sqrt(m); for (double &x : h) x *= m; };
  // the scales of (a, b) and of (c, d) do not matter for a type, so the kept plane is (0, 0, 0, +-1)
  auto draw = [&] { St s; const double cy = U(R) < .5 ? 0 : wild(1), cz = U(R) < .5 ? 0 : wild(1); for (int i = 0; i < K; i++) { const double t = 2 * acos(-1.) * U(R), r = wild(.5); s.p[i] = {r * cos(t), r * sin(t), G(R) + cy, G(R) + cz}; norm(s.p[i]); } s.p[K] = {0, 0, 0, R() & 1 ? 1. : -1.}; return s; };
  struct Four { int8_t q[4]; }; vector<Four> F; for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) for (int k = j + 1; k < N; k++) for (int l = k + 1; l < N; l++) F.push_back({{int8_t(i), int8_t(j), int8_t(k), int8_t(l)}});
  // false: four planes nearly through one point
  auto om = [&](const St &s, OM &A, u64 &h) { array<V, N> P; for (int i = 0; i < K; i++) for (int k = 0; k < O; k++) P[O * i + k] = turn(s.p[i], k); if (ODD) P[N - 1] = s.p[K]; A.n = N; memset(A.chi, 0, sizeof A.chi); h = 5; for (auto &q : F) { const double d = det4(P[q.q[0]], P[q.q[1]], P[q.q[2]], P[q.q[3]]); if (fabs(d) < 1e-13) return false; A.set(q.q[0], q.q[1], q.q[2], q.q[3], d > 0 ? 1 : -1); h = mix(h * 2 + (d > 0) + 0x9e3779b97f4a7c15ULL); } return true; };
  auto step = [&](St &s) { if (U(R) < .05) { const int i = R() % (K + ODD); for (double &x : s.p[i]) x = -x; return; } const double z = exp(log(1e-4) + U(R) * log(1e4)); V &h = s.p[R() % K]; if (R() % 3) h[R() % 4] += z * G(R); else for (double &x : h) x += z * G(R); norm(h); };
  // GIVEN: planes from a file (orbits in order, the kept plane last), every choice of sides: the least number of missing pair orbits
  if (getenv("GIVEN")) { ifstream f(getenv("GIVEN")); string line; while (getline(f, line)) { stringstream ss(line); int n; if (!(ss >> n) || n != N) continue; St s; for (int i = 0; i < N; i++) { string w; ss >> w; V v; sscanf(w.c_str(), "%lf,%lf,%lf,%lf", &v[0], &v[1], &v[2], &v[3]); norm(v); if (i >= K * O) s.p[K] = v; else if (i % O == 0) s.p[i / O] = v; } map<int, int> m; for (int k = 0; k < 1 << (K + ODD); k++) { St t = s; for (int i = 0; i < K + ODD; i++) if (k >> i & 1) for (double &x : t.p[i]) x = -x; OM E; u64 h; if (!om(t, E, h)) { m[-2]++; continue; } X.hint.clear(); m[score(E, lim, bmax)]++; } printf("given:"); for (auto [e, c] : m) printf(" %d:%d", e, c); puts(""); } return 0; }
  const int SAVE = env("SAVE", -1); FILE *save = SAVE >= 0 ? fopen((string(a[7]) + ".near").c_str(), "a") : nullptr;      // the best state of every walk that ends with at most SAVE missing orbits
  long walks = 0, evals = 0, open = 0, hits = 0, deep = 0, gain = 0; map<int, int> begin, low; unordered_map<u64, Known> known; double first = -1;
  while (now() < sec) { if (known.size() > 4000000) known.clear(); St s = draw(); OM E; u64 h0; if (!om(s, E, h0)) continue; X.hint.clear(); int v = score(E, lim, bmax); evals++; if (v < 0 || v > bmax) continue; walks++; begin[v]++; vector<char> cur = sol; int best = v, idle = 0; u64 here = h0; auto signs = [&] { string t; for (auto &q : F) t += E.chi[q.q[0]][q.q[1]][q.q[2]][q.q[3]] > 0 ? '+' : '-'; return t; }; string top_ = signs(); vector<char> kept_ = cur; unordered_map<u64, vector<char>> own = {{h0, cur}}; { Known &k = known[h0]; k.ub = v; if (proven) k.lb = v; }
    auto look = [&](Known &k, long nodes, int top) { X.hint = cur; const int e = score(E, nodes, top); evals++; if (e >= 0 && e <= top) k.ub = min<int>(k.ub, e); if (proven) k.lb = max<int>(k.lb, e); else { k.top = min(top, k.ub - 1); k.nodes = nodes; } return e; };      // E: the planes of k
    while (idle < IDLE && now() < sec && v > 0) { idle++; St r = s; u64 h = here; bool fine = true; for (int t = 0; t < 40 && h == here; t++) { St q = r; step(q); fine = om(q, E, h); if (fine) r = q; else h = here; } if (h == here) continue; const int top = min(bmax, int(v - T * log(1 - U(R)))); Known &k = known[h]; if (k.lb > top) continue; const bool d = v <= DEEPV && U(R) < Q; const long nodes = d ? LIM2 : lim;
      if (k.ub <= top) if (auto o = own.find(h); o != own.end()) { cur = o->second; s = r; here = h; v = k.ub; continue; }      // back on a type of this walk
      if (k.ub > top && k.top == top && k.nodes >= nodes) continue; deep += d; const int e = look(k, k.ub <= top ? lim : nodes, k.ub <= top ? int(k.ub) : top); if (e < 0) { open++; if (k.ub > top) continue; } if (e > top || e < 0) continue;      // also for a type seen before: the walk needs a solid on it as the next hint
      cur = sol; s = r; here = h; v = e;
      // is there a better solid on the planes that the walk has just reached?
      while (v > 0 && v <= DEEPV && k.lb < v && !(k.top == v - 1 && k.nodes >= LIM2)) { deep++; const int b = look(k, LIM2, v - 1); if (b < 0 || b >= v) break; gain++; cur = sol; v = b; }
      own[h] = cur; if (v < best) best = v, idle = 0, top_ = signs(), kept_ = cur; }
    if (best <= SAVE) { fprintf(save, "%d %d order %d | | %s |", N, best, O, top_.c_str()); for (int c = 0; c < 1 << N; c++) if (kept_[c] == 2) fprintf(save, " %d", c); fprintf(save, "\n"); fflush(save); }
    low[best]++; if (v) continue; hits++; if (first < 0) first = now(); om(s, E, h0); X.hint = cur; if (score(E, 0, 0)) { printf("a hit was lost\n"); return 1; }
    fprintf(out, "%d", N); for (int i = 0; i < N; i++) { V v = i >= K * O ? s.p[K] : turn(s.p[i / O], i % O); fprintf(out, " %.17g,%.17g,%.17g,%.17g", v[0], v[1], v[2], v[3]); } fprintf(out, " |%s\n", cells.c_str()); fflush(out); }
  printf("N %d order %d seed %s: %.0f s, %ld walks, %ld scores, %ld undecided, %ld deep, %ld better solids on the same planes; %ld solids, first %.1f s; lowest:", N, O, a[1], now(), walks, evals, open, deep, gain, hits, first); for (auto [b, c] : low) printf(" %d:%d", b, c); printf("; start:"); for (auto [b, c] : begin) printf(" %d:%d", b, c); puts(""); }
