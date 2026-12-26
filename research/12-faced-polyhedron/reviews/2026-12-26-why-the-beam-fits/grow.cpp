// A known solid with B faces and a half-turn, and four new sheets: two near the plane NEAR and their images.  Every cell outside the thin layers keeps its colour, the layers are searched completely.
// grow BASES SEED SECONDS OUT NEAR AROUND [NOISE]
// BASES: "B plane ... | half-turn | group of every plane | planes with the solid on the negative side | solid cells" (beam_frame.py bases).  Frame of the README, planes 0..: a c 0' 0 2 2' b d p p' x.
// -DFREE: no half-turn, only the two new sheets near NEAR (8 to 10 and 11 to 13 faces).
// New sheet: NEAR + d * (direction from NEAR to AROUND, every coordinate times exp(NOISE * normal)), d from .001 to .3.  The rule from 8 to 12 faces has its new sheets there.
#include "../2026-12-24-balanced-planes/grp.hpp"
#include <chrono>
#include <cmath>
#include <fstream>
#include <iostream>
#include <random>
#include <sstream>
#include <unordered_set>
typedef array<double, 4> V; 
#ifdef FREE
static const int IM = 1;      // -DFREE: no half-turn, two new sheets near one plane
#else
static const int IM = 2;
#endif
static const int N = PLANES, B = N - 2 * IM;
static double det4(const V &a, const V &b, const V &c, const V &d) { auto s = [&](int i, int j) { return a[i] * b[j] - a[j] * b[i]; }; auto t = [&](int i, int j) { return c[i] * d[j] - c[j] * d[i]; }; return s(0, 1) * t(2, 3) - s(0, 2) * t(1, 3) + s(0, 3) * t(1, 2) + s(1, 2) * t(0, 3) - s(1, 3) * t(0, 2) + s(2, 3) * t(0, 1); }
struct Base { vector<V> P; array<int, N> g; vector<int> grp; int side; vector<char> in; };
int main(int argc, char **a) {
  vector<Base> BS; { ifstream f(a[1]); string l; while (getline(f, l)) { Base b; stringstream s(l); string t; int n; s >> n; while (s >> t && t != "|") { V v; sscanf(t.c_str(), "%lf,%lf,%lf,%lf", &v[0], &v[1], &v[2], &v[3]); b.P.push_back(v); } if (n != B) return 1; for (int i = 0; i < B; i++) s >> b.g[i]; s >> t; b.grp.resize(B); for (int &x : b.grp) s >> x; s >> t >> b.side >> t; b.in.assign(1 << B, 0); int c; while (s >> c) b.in[c] = 1; BS.push_back(b); } }
  mt19937_64 R(atol(a[2])); double sec = atof(a[3]); FILE *out = fopen(a[4], "a"); int F = atoi(a[5]), O = atoi(a[6]); double noise = argc > 7 ? atof(a[7]) : 1; uniform_real_distribution<double> U; auto t0 = chrono::steady_clock::now(); auto now = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
  normal_distribution<double> G;
  auto T = [](const V &u) { return V{u[1], u[0], u[3], u[2]}; }; static Search<N> X; long types = 0, hits = 0, sols = 0; unordered_set<size_t> seen; vector<long> per(BS.size()), hp(BS.size());
  while (now() < sec) { int k = R() % BS.size(); const Base &b = BS[k]; vector<V> P = b.P; vector<int> grp = b.grp; array<int, N> g = b.g; 
    for (int j = 0; j < 2; j++) { const V &f = b.P[F], &o = b.P[O]; V w; int e = max_element(f.begin(), f.end(), [](double x, double y) { return fabs(x) < fabs(y); }) - f.begin(); double d = exp(log(1e-3) + U(R) * log(300.)); for (int i = 0; i < 4; i++) w[i] = i == e ? f[e] : f[i] + (o[i] / o[e] * f[e] - f[i]) * d * exp(noise * G(R));
      int q = P.size(); P.push_back(w); grp.push_back(b.grp[F]); if (IM == 2) { P.push_back(T(w)); g[q] = q + 1; g[q + 1] = q; grp.push_back(b.grp[b.g[F]]); } }
    OM A; A.n = N; memset(A.chi, 0, sizeof A.chi); bool ok = true; string key(1, char(k)); for (int i = 0; ok && i < N; i++) for (int j = i + 1; j < N; j++) for (int l = j + 1; l < N; l++) for (int q = l + 1; q < N; q++) { double d = det4(P[i], P[j], P[l], P[q]); if (fabs(d) < 1e-14) ok = false; key += d > 0 ? '+' : '-'; A.set(i, j, l, q, d > 0 ? 1 : -1); } if (!ok || !seen.insert(hash<string>()(key)).second) continue;
    types++; per[k]++; X.gens.clear(); if (IM == 2) X.gens = {g}; X.halt = X.cut = false; X.nodes = 0; X.limit = 0; X.geometry(A); X.mem.clear(); if (IM == 2) X.classes(); X.lineorbits(); X.force0.clear(); X.force1.clear();
    // orientation of the sheets of a group: the sign of the largest coordinate of its first plane
    vector<int> flip(N); for (int i = 0; i < N; i++) { int f = 0; while (grp[f] != grp[i]) f++; const V &v = P[f]; int e = max_element(v.begin(), v.end(), [](double x, double y) { return fabs(x) < fabs(y); }) - v.begin(); flip[i] = (P[i][e] > 0) != (v[e] > 0); }
    int grown = 0; for (int i = B; i < N; i++) grown |= 1 << grp[i];
    for (int c = 0; c < X.NC; c++) { int m = X.mask[c]; int lo = 0, hi = 0; for (int i = 0; i < N; i++) ((m >> i & 1) ^ flip[i] ? hi : lo) |= 1 << grp[i]; if (lo & hi & grown) continue; (b.in[m & ((1 << B) - 1)] ? X.force1 : X.force0).push_back(c); }
    int got = 0; for (int o = 0; o < 4; o++) { int sg = b.side; for (int j = 0; j < 2; j++) if (o >> j & 1) sg |= ((1 << IM) - 1) << (B + IM * j); if (X.idx[sg] >= 0) continue; X.one(sg, [&](const Search<N>::St &st) { auto r = X.test(A, st.I); if (!(r.discs && r.corners && r.bounded)) return; sols++; if (got++) return; fprintf(out, "%d", N); for (auto &v : P) fprintf(out, " %.17g,%.17g,%.17g,%.17g", v[0], v[1], v[2], v[3]); fprintf(out, " | base %d genus %d |", k, r.genus2 / 2); for (int c = 0; c < X.NC; c++) if (st.I.has(c)) fprintf(out, " %d", X.mask[c]); fprintf(out, " | %d\n", sg); fflush(out); }); }
    hits += got > 0; hp[k] += got > 0; }
  printf("N %d near %d around %d seed %s: %ld types, %ld with a solid (%ld solids), %.4f s each |", N, F, O, a[2], types, hits, sols, now() / max(types, 1L)); for (size_t i = 0; i < BS.size(); i++) printf(" %ld/%ld", hp[i], per[i]); puts(""); }
