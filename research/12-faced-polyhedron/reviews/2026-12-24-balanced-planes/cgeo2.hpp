// planes in core coordinates with two half-turns (a <-> c, b <-> d) and (a <-> b, c <-> d): 0..3 = a, b, c, d; orbits of four sheets
#pragma once
#include "grp.hpp"
#include <chrono>
#include <cmath>
#include <random>
#include <string>
typedef double D; typedef array<D, 4> V; static const int N = PLANES, K = (N - 4) / 4;
static D det4(const V &a, const V &b, const V &c, const V &d) { auto d3 = [&](int i, int j, int k) { return b[i] * (c[j] * d[k] - c[k] * d[j]) - b[j] * (c[i] * d[k] - c[k] * d[i]) + b[k] * (c[i] * d[j] - c[j] * d[i]); }; return a[0] * d3(1, 2, 3) - a[1] * d3(0, 2, 3) + a[2] * d3(0, 1, 3) - a[3] * d3(0, 1, 2); }
static bool make(vector<V> P, OM &A, double eps = 1e-13) { for (auto &v : P) { double m = 0; for (double x : v) m = max(m, fabs(x)); for (double &x : v) x /= m; } A.n = N; memset(A.chi, 0, sizeof A.chi); for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) for (int l = j + 1; l < N; l++) for (int q = l + 1; q < N; q++) { double d = det4(P[i], P[j], P[l], P[q]); if (fabs(d) < eps) return false; A.set(i, j, l, q, d > 0 ? 1 : -1); } return true; }
typedef array<array<double, 4>, K> Log;
static vector<V> planes(const Log &l) { vector<V> P = {{1, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}}; for (auto &r : l) { double x[4]; for (int i = 0; i < 4; i++) x[i] = exp(r[i]); P.push_back({x[0], x[1], -x[2], -x[3]}); P.push_back({-x[2], -x[3], x[0], x[1]}); P.push_back({x[1], x[0], -x[3], -x[2]}); P.push_back({-x[3], -x[2], x[1], x[0]}); } return P; }
static void setup(Search<N> &X) { array<int, N> g = {}, h = {}; g[0] = 2; g[1] = 3; g[2] = 0; g[3] = 1; h[0] = 1; h[1] = 0; h[2] = 3; h[3] = 2; for (int p = 4; p < N; p++) { int b = (p - 4) / 4 * 4 + 4, i = p - b; g[p] = b + (i ^ 1); h[p] = b + (i ^ 2); } X.gens = {g, h}; }
static string text(const vector<V> &P) { string o = to_string(P.size()); for (auto &v : P) { char b[200]; snprintf(b, sizeof b, " %.17g,%.17g,%.17g,%.17g", v[0], v[1], v[2], v[3]); o += b; } return o; }
static bool THR = getenv("THR") && atoi(getenv("THR"));
static int BITS = -1;
template <class F> static void coreall(Search<N> &X, const OM &A, bool wedge, F found) { X.geometry(A); X.mem.clear(); X.classes(); X.lineorbits(); X.setbudget(X.budget); const int full = (1 << N) - 1;
  for (int k = 0; k < 1 << K; k++) { if (X.halt) return; if (BITS >= 0 && k != BITS) continue; int sg = 0, u = 0, d = 0; for (int o = 0; o < K; o++) { int f = 4 + 4 * o, D = 1 << f | 1 << (f + 2), Up = 1 << (f + 1) | 1 << (f + 3); if (k >> o & 1) sg |= D | Up, swap(D, Up); d |= D; u |= Up; } if (X.idx[full & ~sg] >= 0) continue; X.force0.clear(); X.force1.clear();
    for (int c = 0; c < X.NC; c++) { int m = X.mask[c] ^ sg; if (__builtin_popcount(~m & 15) >= 2) X.force0.push_back(c); else if (wedge) { int s = m & (u | d), core = m & 15; if (s == u) { if (core == 15) X.force1.push_back(c); if (core == 14 || core == 13) X.force0.push_back(c); } if (s == d) { if (core == 15) X.force1.push_back(c); if (core == 11 || core == 7) X.force0.push_back(c); } } }
    if (THR) { const int ke = (N - 4) / 2; for (int c = 0; c < X.NC; c++) { int m = X.mask[c] ^ sg, core = m & 15, cnt = __builtin_popcount(m & (u | d)); if (core == 15) { if (cnt >= ke) X.force1.push_back(c); if (cnt <= ke - 3) X.force0.push_back(c); } else if (__builtin_popcount(core) == 3 && cnt <= ke - 2) X.force0.push_back(c); } }
    X.one(sg, found); } X.force0.clear(); X.force1.clear(); }
static bool coreany(Search<N> &X, const OM &A, bool wedge) { bool y = false; X.halt = false; coreall(X, A, wedge, [&](const Search<N>::St &s) { auto r = X.test(A, s.I); if (r.discs && r.corners && r.bounded) y = X.halt = true; }); X.halt = false; return y; }
