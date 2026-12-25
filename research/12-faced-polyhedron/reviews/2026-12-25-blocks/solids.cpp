// All solids on given planes.  stdin: one problem per line, PLANES times "a,b,c,d", then optionally "|" and a permutation.  argv[1]: node limit (0: none)
#include "../2026-12-24-balanced-planes/grp.hpp"
#include <cmath>
#include <iostream>
#include <sstream>
#include <string>
typedef array<double, 4> V; static const int N = PLANES;
static double det4(const V &a, const V &b, const V &c, const V &d) { auto d3 = [&](int i, int j, int k) { return b[i] * (c[j] * d[k] - c[k] * d[j]) - b[j] * (c[i] * d[k] - c[k] * d[i]) + b[k] * (c[i] * d[j] - c[j] * d[i]); }; return a[0] * d3(1, 2, 3) - a[1] * d3(0, 2, 3) + a[2] * d3(0, 1, 3) - a[3] * d3(0, 1, 2); }
int main(int argc, char **a) { static Search<N> X; string line; long limit = argc > 1 ? atol(a[1]) : 0; while (getline(cin, line)) { stringstream s(line); string t; vector<V> P; array<int, N> g; int k = 0; bool bar = false; while (s >> t) { if (t == "|") { bar = true; continue; } if (bar) { if (k < N) g[k++] = stoi(t); continue; } V v; if (sscanf(t.c_str(), "%lf,%lf,%lf,%lf", &v[0], &v[1], &v[2], &v[3]) == 4) P.push_back(v); }
    if ((int)P.size() != N) { puts("END bad"); continue; } for (auto &v : P) { double m = 0; for (double x : v) m = max(m, fabs(x)); for (double &x : v) x /= m; } OM A; A.n = N; memset(A.chi, 0, sizeof A.chi); bool ok = true; for (int i = 0; ok && i < N; i++) for (int j = i + 1; j < N; j++) for (int l = j + 1; l < N; l++) for (int q = l + 1; q < N; q++) { double d = det4(P[i], P[j], P[l], P[q]); if (fabs(d) < 1e-13) ok = false; else A.set(i, j, l, q, d > 0 ? 1 : -1); } if (!ok) { puts("END degenerate"); fflush(stdout); continue; }
    X.gens.clear(); if (k == N) X.gens = {g}; X.limit = limit; X.nodes = 0; X.cut = X.halt = false;
    X.all(A, [&](const Search<N>::St &st) { auto r = X.test(A, st.I); if (!(r.discs && r.corners && r.bounded)) return; printf("S %d", r.genus2 / 2); for (int c = 0; c < X.NC; c++) if (st.I.has(c)) printf(" %d", X.mask[c]); puts(""); }); printf("END %s\n", X.cut ? "cut" : "complete"); fflush(stdout); } }
