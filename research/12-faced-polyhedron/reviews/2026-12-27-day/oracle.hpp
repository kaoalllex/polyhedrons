// Has a face map planes?  Oriented matroid (signs of all determinants of four planes) with a symmetry, solved by CaDiCaL; the rules are those of code/omsat.py (form for repeated edges).
// A map is given by the cyclic lists of neighbours of its faces, n is the plane at infinity.  Definitions are shared by all maps, the conditions of a map hang on one literal, so neighbouring maps are cheap.
#pragma once
#include <algorithm>
#include <array>
#include <cadical.hpp>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <functional>
#include <iostream>
#include <map>
#include <random>
#include <sstream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std; typedef uint64_t u64;
static int n; static array<int, 24> g;      // faces, symmetry
struct M { vector<vector<int8_t>> L; int m[20][20]; };
static bool has(const M &A, int a, int b, int c) { const auto &l = A.L[a]; const int k = l.size(); for (int i = 0; i < k; i++) { const int j = i + 1 == k ? 0 : i + 1; if ((l[i] == b && l[j] == c) || (l[i] == c && l[j] == b)) return true; } return false; }
static bool flip(M &A, int a, int i) { auto &la = A.L[a]; const int k = la.size(); const int b = la[i], c = la[(i + k - 1) % k], d = la[(i + 1) % k]; if (c == d || k <= 3) return false; auto &lb = A.L[b]; const int q = lb.size(); if (q <= 3) return false; if (has(A, a, c, d) || has(A, b, c, d)) return false;
  int j = -1; for (int z = 0; z < q; z++) if (lb[z] == a && lb[(z + q - 1) % q] == d && lb[(z + 1) % q] == c) { j = z; break; } if (j < 0) return false;
  auto put = [&](int c, int d) { auto &l = A.L[c]; const int k = l.size(); for (int z = 0; z < k; z++) { const int y = (z + 1) % k; if ((l[z] == a && l[y] == b) || (l[z] == b && l[y] == a)) { l.insert(l.begin() + z + 1, d); return true; } } return false; };
  if (!put(c, d) || !put(d, c)) return false; la.erase(la.begin() + i); lb.erase(lb.begin() + j); A.m[a][b]--; A.m[b][a]--; A.m[c][d]++; A.m[d][c]++; return true; }
static int findedge(const M &A, int a, int b, int c, int d) { const auto &l = A.L[a]; const int k = l.size(); for (int i = 0; i < k; i++) if (l[i] == b && l[(i + k - 1) % k] == c && l[(i + 1) % k] == d) return i; return -1; }
static bool orbit(M &A, int a, int i) { const auto &l = A.L[a]; const int k = l.size(); int e[4] = {a, l[i], l[(i + k - 1) % k], l[(i + 1) % k]}; const int s[4] = {e[0], e[1], e[2], e[3]}; if (!flip(A, a, i)) return false; for (int t = 0; t < 6; t++) { for (int &x : e) x = g[x]; if ((e[0] == s[0] && e[1] == s[1] && e[2] == s[2] && e[3] == s[3]) || (e[0] == s[1] && e[1] == s[0] && e[2] == s[3] && e[3] == s[2])) return true; const int j = findedge(A, e[0], e[1], e[2], e[3]); if (j < 0 || !flip(A, e[0], j)) return false; } return false; }
static int missing(const M &A) { bool seen[20][20]; memset(seen, 0, sizeof seen); int r = 0; for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (!A.m[a][b] && !seen[a][b]) { r++; int x = a, y = b; do { seen[x][y] = seen[y][x] = 1; x = g[x]; y = g[y]; } while (!(x == a && y == b) && !(x == b && y == a)); } return r; }
static u64 key(const M &A) { u64 h = 1469598103934665603ULL; for (auto &l : A.L) { const int k = l.size(); int best = 0; for (int s = 1; s < k; s++) for (int t = 0; t < k; t++) { const int x = l[(s + t) % k], y = l[(best + t) % k]; if (x != y) { if (x < y) best = s; break; } } for (int t = 0; t < k; t++) h = (h ^ (l[(best + t) % k] + 1)) * 1099511628211ULL; h = (h ^ 77) * 1099511628211ULL; } return h ^ h >> 29; }
static int edges(const M &A) { int e = 0; for (auto &l : A.L) e += l.size(); return e / 2; }
static bool readmap(istream &f, M &A) { string w; while (f >> w && w[0] == '#') getline(f, w); if (!f) return false; n = stoi(w); for (int i = 0; i < n; i++) f >> g[i]; memset(A.m, 0, sizeof A.m); A.L.assign(n, {}); for (int a = 0; a < n; a++) { int k; f >> k; for (int i = 0, x; i < k; i++) f >> x, A.L[a].push_back(x), A.m[a][x]++; } return bool(f); }
static void writemap(FILE *f, const M &A) { fprintf(f, "%d\n", n); for (int z = 0; z < n; z++) fprintf(f, "%d ", g[z]); fprintf(f, "\n"); for (auto &l : A.L) { fprintf(f, "%zu", l.size()); for (int x : l) fprintf(f, " %d", x); fprintf(f, "\n"); } }
struct Om { int INF, nv = 1; CaDiCaL::Solver *s = nullptr; int qv[17][17][17][17]; vector<array<int, 4>> quad; vector<int> qlit; int norb = 0; vector<int> basis; vector<array<int, 6>> gp; long added = 0; unordered_map<u64, int> xr; unordered_map<string, int> an; vector<int> sel; int maps = 0; bool symbreak = true;
  static int par(int a, int b, int c, int d) { return (a > b) ^ (a > c) ^ (a > d) ^ (b > c) ^ (b > d) ^ (c > d); }
  // orbits of quadruples: chi(g S) = chi(S).  A quadruple that would be forced to zero (a pair, the fixed plane and infinity with a half-turn) becomes free: infinity is moved a little
  void init() { INF = n; const int N = n + 1; for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) for (int c = b + 1; c < N; c++) for (int d = c + 1; d < N; d++) qv[a][b][c][d] = quad.size(), quad.push_back({a, b, c, d}); qlit.assign(quad.size(), 0); auto G = [&](int x) { return x == n ? n : g[x]; };
    for (size_t i = 0; i < quad.size(); i++) if (!qlit[i]) { vector<pair<int, int>> orb; int cur = i, sg = 1; bool zero = false; do { orb.push_back({cur, sg}); auto q = quad[cur]; int e[4] = {G(q[0]), G(q[1]), G(q[2]), G(q[3])}; if (par(e[0], e[1], e[2], e[3])) sg = -sg; sort(e, e + 4); cur = qv[e[0]][e[1]][e[2]][e[3]]; } while (cur != (int)i); if (sg < 0) zero = true; if (zero) { for (auto &o : orb) if (!qlit[o.first]) qlit[o.first] = ++norb; } else { ++norb; for (auto &o : orb) qlit[o.first] = o.second * norb; } }
    unordered_set<u64> seen; for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) { int r[17], k = 0; for (int x = 0; x < N; x++) if (x != a && x != b) r[k++] = x; for (int c = 0; c < k; c++) for (int d = c + 1; d < k; d++) for (int e = d + 1; e < k; e++) for (int f = e + 1; f < k; f++) { array<int, 6> t = {nb0(a, b, r[c], r[d]), nb0(a, b, r[e], r[f]), nb0(a, b, r[c], r[e]), -nb0(a, b, r[d], r[f]), nb0(a, b, r[c], r[f]), nb0(a, b, r[d], r[e])};      // the three products of signs, the second with a minus: not all equal
              // normal form
              array<array<int, 3>, 3> p; for (int j = 0; j < 3; j++) { int x = t[2 * j], y = t[2 * j + 1]; int s = (x < 0) ^ (y < 0); x = abs(x); y = abs(y); if (x > y) swap(x, y); p[j] = {x, y, s}; } sort(p.begin(), p.end()); if (p[0][2]) for (auto &q : p) q[2] ^= 1; u64 h = 7; for (auto &q : p) for (int z : q) h = (h ^ z) * 1099511628211ULL, h ^= h >> 31; if (!seen.insert(h).second) continue; gp.push_back({p[0][0], p[0][2] ? -p[0][1] : p[0][1], p[1][0], p[1][2] ? -p[1][1] : p[1][1], p[2][0], p[2][2] ? -p[2][1] : p[2][1]}); } }
    // reorientation of whole orbits of planes: signs of some quadruples with infinity can be chosen
    vector<int> oid(n, -1); int k = 0; for (int i = 0; i < n; i++) if (oid[i] < 0) { int x = i; do oid[x] = k, x = g[x]; while (x != i); k++; } vector<u64> piv(64, 0); for (int a = 0; a < n && (int)basis.size() < k; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) { if ((int)basis.size() >= k) break; u64 v = 0; for (int x : {a, b, c}) v ^= 1ULL << oid[x]; while (v) { const int h = 63 - __builtin_clzll(v); if (piv[h]) v ^= piv[h]; else { piv[h] = v; basis.push_back(qlit[qv[a][b][c][n]]); break; } } } }
  int nb0(int a, int b, int c, int d) { const int p = par(a, b, c, d); int e[4] = {a, b, c, d}; sort(e, e + 4); const int l = qlit[qv[e[0]][e[1]][e[2]][e[3]]]; return p ? -l : l; }      // literal of the orbit: true if the determinant is negative
  // variables: 1 is true, 2 .. norb + 1 the signs
  int nb(int a, int b, int c, int d) { const int l = nb0(a, b, c, d); return l > 0 ? l + 1 : l - 1; }
  void cl(initializer_list<int> c) { for (int x : c) if (x == 1) return; for (int x : c) if (x != -1) s->add(x); s->add(0); added++; }
  void reset() { delete s; s = new CaDiCaL::Solver; s->set("quiet", 1); if (getenv("CONF")) s->configure(getenv("CONF")); xr.clear(); an.clear(); nv = norb + 1; maps = 0; act = 0; s->add(1); s->add(0); for (int i = 1; i <= nv; i++) s->freeze(i); for (auto &t : gp) { int L[6]; for (int i = 0; i < 6; i++) L[i] = t[i] > 0 ? t[i] + 1 : t[i] - 1; for (int target = 0; target < 2; target++) for (int b = 0; b < 8; b++) { for (int j = 0; j < 3; j++) { const int bp = b >> j & 1, bq = bp ^ target; s->add(bp ? -L[2 * j] : L[2 * j]); s->add(bq ? -L[2 * j + 1] : L[2 * j + 1]); } s->add(0); } }
    if (symbreak) { for (int b : basis) s->add(-(b > 0 ? b + 1 : b - 1)), s->add(0); s->add(-nb(0, 1, 2, 3)); s->add(0); } }
  int fresh() { return ++nv; }
  int x2(int a, int b) { if (a == b) return -1; if (a == -b) return 1; if (a == 1) return -b; if (a == -1) return b; if (b == 1) return -a; if (b == -1) return a; int sg = 1; if (a < 0) a = -a, sg = -sg; if (b < 0) b = -b, sg = -sg; if (a > b) swap(a, b); const u64 k = (u64)a << 32 | b; auto it = xr.find(k); if (it != xr.end()) return sg * it->second; const int z = fresh(); xr[k] = z; cl({-z, a, b}); cl({-z, -a, -b}); cl({z, -a, b}); cl({z, a, -b}); return sg * z; }
  int xo(vector<int> v) { int sg = 1; vector<int> w; for (int x : v) { if (x == 1) sg = -sg; else if (x != -1) { if (x < 0) sg = -sg, x = -x; w.push_back(x); } } sort(w.begin(), w.end()); vector<int> u; for (size_t i = 0; i < w.size(); i++) { if (i + 1 < w.size() && w[i] == w[i + 1]) i++; else u.push_back(w[i]); } int r = -1; for (int x : u) r = x2(r, x); return sg > 0 ? r : -r; }
  int an_(vector<int> v) { sort(v.begin(), v.end()); v.erase(unique(v.begin(), v.end()), v.end()); vector<int> u; for (int x : v) { if (x == -1) return -1; if (x != 1) u.push_back(x); } for (int x : u) if (binary_search(u.begin(), u.end(), -x)) return -1; if (u.empty()) return 1; if (u.size() == 1) return u[0]; string k((const char *)u.data(), u.size() * sizeof(int)); auto it = an.find(k); if (it != an.end()) return it->second; const int z = fresh(); an[k] = z; for (int x : u) cl({-z, x}); s->add(z); for (int x : u) s->add(-x); s->add(0); added++; return z; }
  int or_(vector<int> v) { for (int &x : v) x = -x; return -an_(v); }
  // geometry
  int sd(int a, int b, int c, int d) { return x2(nb(a, b, c, d), nb(a, b, c, INF)); }
  int lt(int X, int Y, int Z, int W) { return xo({nb(X, Y, Z, W), nb(X, Y, Z, INF), nb(X, Y, W, INF)}); }
  vector<array<int, 2>> seg[20][20]; const M *A; int act = 0;
  int segment(int X, int W, int a, int c, int V) { if (V == a || V == c) return -1; return x2(sd(X, W, a, V), sd(X, W, c, V)); }
  int E(int X, int W, int V) { vector<int> v; for (auto &q : seg[X][W]) v.push_back(segment(X, W, q[0], q[1], V)); return or_(v); }
  int other(int a, int b, int c) { for (auto &q : seg[a][b]) { if (q[0] == c) return q[1]; if (q[1] == c) return q[0]; } fprintf(stderr, "no corner %d %d %d\n", a, b, c); exit(1); }
  int ray(int X, int Y, int Z, int away) { auto far = [&](int W) { return away < 0 ? -lt(X, Y, Z, W) : x2(lt(X, Y, Z, W), lt(X, Y, Z, away)); }; vector<int> t, bd; for (int W = 0; W < n; W++) { if (W == X || W == Y || W == Z) continue; for (auto &q : seg[X][W]) if (q[0] != Y && q[1] != Y) t.push_back(an_({far(W), segment(X, W, q[0], q[1], Y)})); }
    for (auto &q : seg[X][Y]) { if (q[0] == Z || q[1] == Z) continue; const int Cp = other(X, q[0], Y), Dp = other(X, q[1], Y); const int cross = x2(sd(X, q[0], Cp, Y), sd(X, q[1], Dp, Y)); t.push_back(an_({far(q[0]), far(q[1]), cross})); bd.push_back(segment(X, Y, q[0], q[1], Z)); } bd.push_back(xo(t)); return or_(bd); }
  int in(int X, int Y, int Z) { return or_({E(X, Z, Y), ray(X, Y, Z, -1)}); }
  int reflex(int X, int Y, int Z) { return ray(X, Y, Z, other(X, Y, Z)); }
  int rturn(int X, int a, int b) { return x2(lt(X, a, other(X, a, b), b), sd(X, b, other(X, b, a), a)); }
  void rule(vector<int> c) { for (int x : c) if (x == 1) return; s->add(-act); for (int x : c) if (x != -1) s->add(x); s->add(0); added++; }
  // conditions of the map B under a new literal
  void load(const M &B) { A = &B; if (act) { s->add(-act); s->add(0); } act = fresh(); s->freeze(act); maps++; for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) seg[a][b].clear(); bool tri[20][20][20]; memset(tri, 0, sizeof tri); for (int a = 0; a < n; a++) { const auto &l = B.L[a]; const int k = l.size(); for (int i = 0; i < k; i++) { seg[a][l[i]].push_back({l[(i + k - 1) % k], l[(i + 1) % k]}); const int b = l[i], c = l[(i + 1) % k]; tri[a][b][c] = tri[a][c][b] = true; } }
    for (int X = 0; X < n; X++) for (int Y = X + 1; Y < n; Y++) for (size_t i = 0; i < seg[X][Y].size(); i++) for (size_t j = i + 1; j < seg[X][Y].size(); j++) { auto p = seg[X][Y][i], q = seg[X][Y][j]; for (int V : q) rule({-segment(X, Y, p[0], p[1], V)}); for (int V : p) rule({-segment(X, Y, q[0], q[1], V)}); }
    for (int X = 0; X < n; X++) for (int Y = X + 1; Y < n; Y++) for (int Z = Y + 1; Z < n; Z++) { const int r[3][3] = {{X, Y, Z}, {Y, Z, X}, {Z, X, Y}}; if (tri[X][Y][Z]) { int f[3]; for (int i = 0; i < 3; i++) f[i] = reflex(r[i][0], r[i][1], r[i][2]); for (int i = 0; i < 3; i++) for (int j = i + 1; j < 3; j++) rule({-f[i], -f[j]}); for (int i = 0; i < 3; i++) { const int h = reflex(r[i][0], r[i][2], r[i][1]); rule({-f[i], h}); rule({f[i], -h}); } } else { int f[3]; for (int i = 0; i < 3; i++) { f[i] = in(r[i][0], r[i][1], r[i][2]); const int h = in(r[i][0], r[i][2], r[i][1]); rule({-f[i], h}); rule({f[i], -h}); } rule({-f[0], -f[1], -f[2]}); } }
    for (int X = 0; X < n; X++) { const auto &l = B.L[X]; const int k = l.size(); int first = 0; for (int i = 0; i < k; i++) { const int a = l[i], b = l[(i + 1) % k]; const int w = x2(rturn(X, a, b), reflex(X, a, b)); if (!i) first = w; else rule({-first, w}), rule({first, -w}); } } }
  void hint(const vector<int8_t> &chi) { for (int i = 1; i <= norb; i++) s->phase(chi[i] ? i + 1 : -(i + 1)); }
  int solve(int conflicts) { s->assume(act); if (conflicts > 0) s->limit("conflicts", conflicts); return s->solve(); }
  vector<int8_t> model() { vector<int8_t> r(norb + 1); for (int i = 1; i <= norb; i++) r[i] = s->val(i + 1) > 0; return r; }
};
