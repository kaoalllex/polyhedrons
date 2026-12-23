// Simple arrangements of n (pseudo)planes in projective 3-space = uniform oriented matroids of rank 4, up to names and orientation of the planes.
#pragma once
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <map>
#include <set>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
typedef uint64_t u64;
static const int MAXN = 10;

struct OM {                                     // chi[a][b][c][d] for all orders, +1 or -1 (0 with repeated names)
  int n; int8_t chi[MAXN][MAXN][MAXN][MAXN];
  void set(int a, int b, int c, int d, int s) {
    int p[4] = {0, 1, 2, 3}, v[4] = {a, b, c, d};
    do { int inv = 0; for (int i = 0; i < 4; i++) for (int j = i + 1; j < 4; j++) inv += p[i] > p[j]; chi[v[p[0]]][v[p[1]]][v[p[2]]][v[p[3]]] = inv & 1 ? -s : s; } while (next_permutation(p, p + 4));
  }
};

// all one-element extensions of M, the new plane has the last name.  On the line of two planes x, y the signs of the new plane at the other points change once: 2 (n - 2) patterns.
struct Extender {
  int m; vector<array<int, 3>> tri; map<array<int, 3>, int> id;
  struct Line { int x, y; vector<int> t; vector<int> par; vector<uint32_t> pat; };     // t: triples on the line, par: sign between the line's order and the sorted triple; pat: bit i = value + of triple t[i] in sorted order
  vector<Line> L; vector<vector<pair<int, int>>> on;                                   // triple -> (line, position)
  Extender(const OM &M) {
    m = M.n;
    for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) for (int c = b + 1; c < m; c++) { id[{a, b, c}] = tri.size(); tri.push_back({a, b, c}); }
    on.resize(tri.size());
    for (int x = 0; x < m; x++) for (int y = x + 1; y < m; y++) {
      Line l; l.x = x; l.y = y; vector<int> rest;
      for (int c = 0; c < m; c++) if (c != x && c != y) { rest.push_back(c); array<int, 3> t = {x, y, c}; int inv = (x > c) + (y > c); sort(t.begin(), t.end()); l.t.push_back(id[t]); l.par.push_back(inv & 1 ? -1 : 1); }
      ::set<uint32_t> P;
      for (size_t i = 0; i < rest.size(); i++) for (int f : {1, -1}) for (int u : {1, -1}) { uint32_t q = 0; for (size_t j = 0; j < rest.size(); j++) { int s = j == i ? u : f * M.chi[x][y][rest[j]][rest[i]]; if (s * l.par[j] > 0) q |= 1u << j; } P.insert(q); }
      l.pat.assign(P.begin(), P.end());
      for (size_t i = 0; i < l.t.size(); i++) on[l.t[i]].push_back({(int)L.size(), (int)i});
      L.push_back(l);
    }
  }
  vector<pair<int, int>> pre; bool stop = false;                                       // given signs; stop at the first extension
  vector<int8_t> val; vector<uint32_t> cand; vector<array<vector<uint32_t>, 2>> comp;   // comp[line][value][position]: patterns with this value
  template <class F> long run(F found) {
    val.assign(tri.size(), 0); cand.clear(); comp.clear();
    for (auto &l : L) { cand.push_back((1u << l.pat.size()) - 1); array<vector<uint32_t>, 2> c; for (int v = 0; v < 2; v++) { c[v].assign(l.t.size(), 0); for (size_t i = 0; i < l.t.size(); i++) for (size_t p = 0; p < l.pat.size(); p++) if ((l.pat[p] >> i & 1) == (uint32_t)v) c[v][i] |= 1u << p; } comp.push_back(c); }
    long count = 0; vector<int> trail; vector<pair<int, uint32_t>> old;
    function<bool(int, int)> assign = [&](int t, int v) {
      vector<pair<int, int>> q = {{t, v}};
      while (!q.empty()) {
        auto [t, v] = q.back(); q.pop_back(); if (val[t]) { if (val[t] != v) return false; continue; }
        val[t] = v; trail.push_back(t);
        for (auto [l, i] : on[t]) {
          uint32_t c = cand[l] & comp[l][v > 0][i]; if (c == cand[l]) continue; if (!c) return false;
          old.push_back({l, cand[l]}); cand[l] = c;
          for (size_t j = 0; j < L[l].t.size(); j++) if (!val[L[l].t[j]]) { if (!(c & comp[l][0][j])) q.push_back({L[l].t[j], 1}); else if (!(c & comp[l][1][j])) q.push_back({L[l].t[j], -1}); }
        }
      }
      return true;
    };
    function<void()> go = [&] {
      if (stop && count) return;
      int best = -1, few = 99; for (size_t l = 0; l < L.size(); l++) { int k = __builtin_popcount(cand[l]); if (k > 1 && k < few) { few = k; best = l; } }
      int t = -1; if (best >= 0) { for (int x : L[best].t) if (!val[x]) { t = x; break; } }
      if (t < 0) { for (size_t x = 0; x < tri.size(); x++) if (!val[x]) { t = x; break; } }
      if (t < 0) { count++; found(val); return; }
      for (int v : {1, -1}) { size_t a = trail.size(), b = old.size(); if (assign(t, v)) go(); while (old.size() > b) { cand[old.back().first] = old.back().second; old.pop_back(); } while (trail.size() > a) { val[trail.back()] = 0; trail.pop_back(); } }
    };
    if (!stop) { if (assign(0, 1)) go(); return count; }                      // the new plane may be turned over
    bool ok = true; for (auto [t, v] : pre) if (!assign(t, v)) { ok = false; break; } if (ok) go();
    return count;
  }
  bool possible(const vector<pair<int, int>> &given) { bool yes = false; pre = given; stop = true; run([&](const vector<int8_t> &) { yes = true; }); pre.clear(); stop = false; return yes; }
  void extend(const OM &M, const vector<int8_t> &v, OM &N) const { N = M; N.n = m + 1; for (size_t t = 0; t < tri.size(); t++) N.set(tri[t][0], tri[t][1], tri[t][2], m, v[t]); }
};

// the cells of the arrangement: opposite sign vectors are one cell; index of the sign vector q (bit i: above plane i)
struct Cells {
  int n, count; int16_t of[1 << MAXN]; vector<int> rep;
  static int norm(int q, int n) { return q >> (n - 1) & 1 ? q ^ ((1 << n) - 1) : q; }
  void make(const OM &M) {
    n = M.n; memset(of, -1, sizeof(int16_t) << n); rep.clear();
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) {
      int q = 0; for (int d = 0; d < n; d++) if (d != a && d != b && d != c && M.chi[a][b][c][d] > 0) q |= 1 << d;
      for (int o = 0; o < 8; o++) { int z = norm(q | (o & 1) << a | (o >> 1 & 1) << b | (o >> 2) << c, n); if (of[z] < 0) { of[z] = rep.size(); rep.push_back(z); } }
    }
    count = rep.size();
  }
  int at(int q) const { return of[norm(q, n)]; }
};

static inline u64 mix(u64 x) { x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL; x ^= x >> 27; x *= 0x94d049bb133111ebULL; return x ^ x >> 31; }
// fingerprint that does not depend on names and orientations: colours of cells and planes, refined through the facets
static u64 fingerprint(const Cells &C, int rounds = 4) {
  int n = C.n, m = C.count; static thread_local vector<array<int16_t, MAXN>> nb; nb.resize(m); vector<u64> c(m), d(m), p(n);
  for (int i = 0; i < m; i++) { int k = 0; for (int e = 0; e < n; e++) { nb[i][e] = C.at(C.rep[i] ^ 1 << e); k += nb[i][e] >= 0; } c[i] = mix(k + 77); }
  for (int r = 0; r < rounds; r++) {
    fill(p.begin(), p.end(), 0);
    for (int i = 0; i < m; i++) for (int e = 0; e < n; e++) if (int j = nb[i][e]; j > i) p[e] += mix(c[i] + c[j] + mix(c[i] ^ c[j]) * 3 + 11);
    for (int i = 0; i < m; i++) { u64 h = 0; for (int e = 0; e < n; e++) if (int j = nb[i][e]; j >= 0) h += mix(c[j] * 5 + mix(p[e]) + 13); d[i] = mix(c[i] * 7 + h); }
    c.swap(d);
  }
  u64 h = 0; for (int i = 0; i < m; i++) h += mix(c[i]); for (int e = 0; e < n; e++) h += mix(p[e] ^ 0x1234567); return mix(h + n);
}
