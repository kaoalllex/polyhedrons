// Simple arrangements of n <= 9 (pseudo)planes in projective 3-space = uniform oriented matroids of rank 4 up to renaming and reorientation.
// A chirotope is an array of signs for the 4-subsets in colex order; the subsets of the first m elements are a prefix.  A new plane is given by the signs for the triples.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
typedef signed char s8;
static int C2[12], C3[12], C4[12];
static int i3(int a, int b, int c) { return a + C2[b] + C3[c]; }                       // a < b < c
static int i4(int a, int b, int c, int d) { return a + C2[b] + C3[c] + C4[d]; }         // a < b < c < d
static short idx4[9][9][9][9]; static s8 sg4[9][9][9][9]; static short idx3[9][9][9]; static s8 sg3[9][9][9];
static array<s8, 4> sub4[126]; static array<s8, 3> sub3[84];
static void init() {
  for (int i = 0; i < 12; i++) { C2[i] = i * (i - 1) / 2; C3[i] = i * (i - 1) * (i - 2) / 6; C4[i] = i * (i - 1) * (i - 2) * (i - 3) / 24; }
  for (int a = 0; a < 9; a++) for (int b = a + 1; b < 9; b++) for (int c = b + 1; c < 9; c++) { sub3[i3(a, b, c)] = {s8(a), s8(b), s8(c)}; for (int d = c + 1; d < 9; d++) sub4[i4(a, b, c, d)] = {s8(a), s8(b), s8(c), s8(d)}; }
  for (int a = 0; a < 9; a++) for (int b = 0; b < 9; b++) for (int c = 0; c < 9; c++) {
    int t[3] = {a, b, c}, s = 1; if (a == b || b == c || a == c) s = 0; for (int i = 0; i < 3; i++) for (int j = 0; j + 1 < 3 - i; j++) if (t[j] > t[j + 1]) { swap(t[j], t[j + 1]); s = -s; } sg3[a][b][c] = s; idx3[a][b][c] = s ? i3(t[0], t[1], t[2]) : -1;
    for (int d = 0; d < 9; d++) { int u[4] = {a, b, c, d}, z = 1; if (a == b || b == c || a == c || a == d || b == d || c == d) z = 0; for (int i = 0; i < 4; i++) for (int j = 0; j + 1 < 4 - i; j++) if (u[j] > u[j + 1]) { swap(u[j], u[j + 1]); z = -z; } sg4[a][b][c][d] = z; idx4[a][b][c][d] = z ? i4(u[0], u[1], u[2], u[3]) : 0; } }
}
struct OM { int n; s8 x[126]; int operator()(int a, int b, int c, int d) const { return sg4[a][b][c][d] * x[idx4[a][b][c][d]]; } };

// all extensions of M by one element, up to the orientation of the new one: on every line of two planes the signs change exactly once
struct Extender {
  int m, points; vector<array<int, 2>> lines; vector<vector<array<uint16_t, 2>>> has; vector<array<array<int, 2>, 3>> on;    // on[t]: the three lines of point t and its place there
  Extender(const OM &M) {
    m = M.n; points = C3[m]; on.resize(points); vector<int> cnt(points, 0);
    for (int x = 0; x < m; x++) for (int y = x + 1; y < m; y++) {
      vector<int> r; for (int z = 0; z < m; z++) if (z != x && z != y) r.push_back(z); int k = r.size(), l = lines.size(); lines.push_back({x, y}); vector<array<uint16_t, 2>> h(k, {0, 0}); int count = 0;
      for (int p = 0; p < 1 << k; p++) {      // p: sign of the sorted triple (x, y, r[i]) with the new element at the end
        auto s = [&](int i) { return ((p >> i & 1) ? 1 : -1) * sg3[x][y][r[i]]; }; bool ok = true;
        for (int i = 0; i < k && ok; i++) for (int j = i + 1; j < k && ok; j++) for (int q = j + 1; q < k && ok; q++) { int u = M(x, y, r[i], r[j]) * s(q), v = -M(x, y, r[i], r[q]) * s(j), w = s(i) * M(x, y, r[j], r[q]); if (u == v && v == w) ok = false; }
        if (ok) { for (int i = 0; i < k; i++) h[i][p >> i & 1] |= 1 << count; count++; }
      }
      if (count != 2 * k) { fprintf(stderr, "line with %d patterns\n", count); exit(1); }
      has.push_back(h); for (int i = 0; i < k; i++) { int t = idx3[x][y][r[i]]; on[t][cnt[t]++] = {l, i}; }
    }
  }
  template <class F> void run(const F &f) {
    vector<vector<uint16_t>> alive(points + 1, vector<uint16_t>(lines.size())); for (auto &a : alive[0]) a = (1 << 2 * (m - 2)) - 1; s8 sigma[84];
    function<void(int)> go = [&](int t) { if (t == points) { f(sigma); return; }
      for (int v = 1; v >= (t ? 0 : 1); v--) { auto &a = alive[t], &b = alive[t + 1]; b = a; bool ok = true; for (auto &o : on[t]) if (!(b[o[0]] &= has[o[0]][o[1]][v])) { ok = false; break; } if (ok) { sigma[t] = v ? 1 : -1; go(t + 1); } } };
    go(0);
  }
};

// simplices of the arrangement (sets of four planes that bound a cell which no other plane meets), and an invariant of every plane built from them
static void invariant(const OM &M, uint64_t *f) {
  int n = M.n, deg[9] = {}; static thread_local s8 mut[126][4]; int k = 0;
  for (int t = 0; t < C4[n]; t++) { auto &T = sub4[t]; int code = -1; bool ok = true; for (int e = 0; e < n && ok; e++) if (e != T[0] && e != T[1] && e != T[2] && e != T[3]) { int s0 = M(e, T[1], T[2], T[3]), s1 = M(T[0], e, T[2], T[3]), s2 = M(T[0], T[1], e, T[3]), s3 = M(T[0], T[1], T[2], e); int c = (s0 == s1) | (s0 == s2) << 1 | (s0 == s3) << 2; if (code < 0) code = c; else if (c != code) ok = false; } if (ok) { for (int i = 0; i < 4; i++) { mut[k][i] = T[i]; deg[T[i]]++; } k++; } }
  uint64_t g[9], h[9]; for (int e = 0; e < n; e++) g[e] = deg[e] + 1;
  auto mix = [](uint64_t x) { x ^= x >> 31; x *= 0x9E3779B97F4A7C15ull; x ^= x >> 29; x *= 0xBF58476D1CE4E5B9ull; x ^= x >> 32; return x; };
  for (int round = 0; round < 3; round++) { for (int e = 0; e < n; e++) h[e] = 0; for (int i = 0; i < k; i++) { uint64_t s = 0; for (int j = 0; j < 4; j++) s += mix(g[mut[i][j]]); for (int j = 0; j < 4; j++) h[mut[i][j]] += mix(s + 7 * round); } for (int e = 0; e < n; e++) g[e] = mix(g[e] * 3 + h[e]); }
  for (int e = 0; e < n; e++) f[e] = uint64_t(deg[e]) << 56 | g[e] >> 8;
}
typedef array<uint64_t, 2> Key;
static Key normal(const OM &M, const int *p) {           // M with the names p[0], p[1], ... in this order, signs of the planes made standard
  int n = M.n; auto c = [&](int a, int b, int c, int d) { return M(p[a], p[b], p[c], p[d]); }; int e[9], z = c(0, 1, 2, 3); e[4] = 1; e[0] = c(4, 1, 2, 3) * z; e[1] = c(0, 4, 2, 3) * z; e[2] = c(0, 1, 4, 3) * z; e[3] = c(0, 1, 2, 4) * z; int d = z * e[0] * e[1] * e[2] * e[3]; for (int i = 5; i < n; i++) e[i] = d * e[1] * e[2] * e[3] * c(i, 1, 2, 3);
  Key k = {0, 0}; for (int t = 0; t < C4[n]; t++) { auto &T = sub4[t]; if (d * e[T[0]] * e[T[1]] * e[T[2]] * e[T[3]] * c(T[0], T[1], T[2], T[3]) > 0) k[t >> 6] |= 1ull << (t & 63); } return k;
}
static Key canonical(const OM &M, const uint64_t *f, int *aut = nullptr, int *best = nullptr) {   // smallest normal form over the orders of the planes that sort the invariant; aut: number of orders that reach it
  int n = M.n, p[9]; for (int i = 0; i < n; i++) p[i] = i; stable_sort(p, p + n, [&](int a, int b) { return f[a] < f[b]; }); Key k = {~0ull, ~0ull}; int count = 0;
  function<void(int)> go = [&](int i) { if (i == n) { Key q = normal(M, p); if (q < k) { k = q; count = 0; if (best) copy(p, p + n, best); } if (q == k) count++; return; } int j = i; while (j < n && f[p[j]] == f[p[i]]) j++; int block[9]; copy(p + i, p + j, block); sort(block, block + (j - i)); do { copy(block, block + (j - i), p + i); go(j); } while (next_permutation(block, block + (j - i))); copy(block, block + (j - i), p + i); };
  go(0); if (aut) *aut = count; return k;
}
static OM decode(int n, const Key &k) { OM M; M.n = n; for (int t = 0; t < C4[n]; t++) M.x[t] = k[t >> 6] >> (t & 63) & 1 ? 1 : -1; return M; }
static OM extend(const OM &M, const s8 *sigma) { OM N; N.n = M.n + 1; memcpy(N.x, M.x, C4[M.n]); memcpy(N.x + C4[M.n], sigma, C3[M.n]); return N; }
static vector<Key> classes(int n) {                      // one representative of every class, n <= 8
  OM M; M.n = 5; vector<OM> now; { OM F; F.n = 4; F.x[0] = 1; set<Key> s; Extender(F).run([&](const s8 *q) { OM N = extend(F, q); int p[9] = {0, 1, 2, 3, 4}; s.insert(normal(N, p)); }); for (auto &k : s) now.push_back(decode(5, k)); }
  vector<Key> r; for (auto &N : now) { int p[9] = {0, 1, 2, 3, 4}; r.push_back(normal(N, p)); } sort(r.begin(), r.end()); r.erase(unique(r.begin(), r.end()), r.end());
  for (int m = 5; m < n; m++) { set<Key> s; for (auto &k : r) { OM P = decode(m, k); Extender(P).run([&](const s8 *q) { OM N = extend(P, q); uint64_t f[9]; invariant(N, f); s.insert(canonical(N, f)); }); } r.assign(s.begin(), s.end()); }
  return r;
}
