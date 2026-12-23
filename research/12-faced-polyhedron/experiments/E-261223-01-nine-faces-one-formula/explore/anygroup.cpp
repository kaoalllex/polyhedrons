// Exploratory (no certificate): onesat.cpp with any rotation group and three additions that make it 3 to 6 times faster.  Not covered by SOUNDNESS.md.
// usage and environment as onesat.cpp, and: GROUP=file (all rotations as permutations of the planes, from groups.py; no symmetry breaking then), OUTWARD=1 (the outward sides of all planes are "above"),
//   FIX=file (lines a b c d sign: known determinants), CELLS=file (lines mask state: known cells), CFG, SEED (CaDiCaL), NOUP=1, NOLINKS=1, NOTWO=1 (without one of the additions).
// Additions: (up) near a face the solid lies on one side of its plane, the same everywhere, so a solid octant stays solid when it moves to the inner side of a plane; (two) every two faces have two corners on their
//   line, so the pair has a corner outside any third plane; (links) the corners of one face form cycles that visit all other planes, so every split of these planes is crossed.
//
#include "cadical.hpp"
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
typedef uint32_t Mask;

static const int TRUE = 1;                       // variable 1 is the constant "true"
static int n, INF;
static Mask ALL;
static vector<vector<int>> G;                    // the rotations as permutations of 0..n
static CaDiCaL::Solver solver;
static vector<vector<int>> clauses;              // everything that was given to the solver, in order
static vector<char> kinds;                       // b base, g symmetry breaking, p adjacency, c lazy, x blocks a solution
static vector<string> names = {"", "true"};

static int fresh(const string &name) { names.push_back(name); return names.size() - 1; }
static void add(char kind, vector<int> c) {
  vector<int> o;
  for (int x : c) { if (x == TRUE) return; if (x != -TRUE) o.push_back(x); }
  for (int x : o) solver.add(x);
  solver.add(0); clauses.push_back(o); kinds.push_back(kind);
}
static string str(initializer_list<long> v) { string s; for (long x : v) s += " " + to_string(x); return s; }

// ---- signs of determinants
static map<array<int, 4>, int> chivar, fixedsign;
static vector<int> chilist;
static int sortsign(array<int, 4> &t) { int s = 1; for (int i = 0; i < 4; i++) for (int j = 0; j + 1 < 4 - i; j++) if (t[j] > t[j + 1]) { swap(t[j], t[j + 1]); s = -s; } return s; }
// literal for "det(h_a, h_b, h_c, h_d) > 0", 0 if the rotation forces the determinant to vanish.  A rotation keeps every determinant.
static int chi(int a, int b, int c, int d) {
  array<int, 4> best = {99, 0, 0, 0}; int sign = 0; bool zero = false;
  for (auto &g : G) {
    array<int, 4> t = {g[a], g[b], g[c], g[d]}; int s = sortsign(t);
    if (t < best) { best = t; sign = s; zero = false; } else if (t == best && s != sign) zero = true;
  }
  if (zero) return 0;
  int &x = chivar[best];
  if (!x) {
    for (auto &g : G) { array<int, 4> t = {g[best[0]], g[best[1]], g[best[2]], g[best[3]]}; int s = sortsign(t); auto it = fixedsign.find(t); if (it != fixedsign.end()) x = s * it->second > 0 ? TRUE : -TRUE; }
    if (!x) { x = fresh("chi" + str({best[0], best[1], best[2], best[3]})); chilist.push_back(x); }
  }
  return sign * x;
}
static map<pair<int, int>, int> samevar;
static int same(int x, int y) {                  // literal for "x and y have the same sign"; 0 if one of them is a forced zero
  if (!x || !y) return 0;
  if (abs(x) == TRUE) return x > 0 ? y : -y;
  if (abs(y) == TRUE) return y > 0 ? x : -x;
  int s = (x > 0) == (y > 0) ? 1 : -1; x = abs(x); y = abs(y);
  if (x == y) return s * TRUE;
  if (x > y) swap(x, y);
  int &z = samevar[{x, y}];
  if (!z) { z = fresh("same" + str({x, y})); add('b', {-z, -x, y}); add('b', {-z, x, -y}); add('b', {z, x, y}); add('b', {z, -x, -y}); }
  return s * z;
}
static int side(int a, int b, int c, int e) { return same(chi(a, b, c, e), chi(a, b, c, INF)); }   // plane e is positive at the point of a, b, c

// ---- cells
static Mask image(Mask q, const vector<int> &g) { Mask z = 0; for (int i = 0; i < n; i++) if (q >> i & 1) z |= Mask(1) << g[i]; return z; }
static map<Mask, int> cellvar;
static int cell(Mask q) { Mask best = q; for (auto &g : G) best = min(best, image(q, g)); int &x = cellvar[best]; if (!x) x = fresh("cell" + str({long(best)})); return x; }

// ---- points: of three planes, or at infinity on the line of two planes
struct Place { Mask on; vector<pair<int, Mask>> at; };   // on: planes through the place; at: (literal, sides of the other planes), exactly one is true
static vector<pair<int, Mask>> sides(const string &name, const vector<int> &lit) {   // lit[e]: side of plane e, 0 for a plane through the place
  vector<int> v; for (int x : lit) if (x && abs(x) != TRUE) v.push_back(abs(x));
  sort(v.begin(), v.end()); v.erase(unique(v.begin(), v.end()), v.end());
  vector<pair<int, Mask>> r; vector<int> one;
  for (int y = 0; y < 1 << v.size(); y++) {
    Mask q = 0;
    for (int e = 0; e < n; e++) if (lit[e]) { bool up = abs(lit[e]) == TRUE ? lit[e] > 0 : bool(y >> (lower_bound(v.begin(), v.end(), abs(lit[e])) - v.begin()) & 1) == (lit[e] > 0); if (up) q |= Mask(1) << e; }
    int x = TRUE;
    if (!v.empty()) { x = fresh(name + str({long(q)})); vector<int> back = {x}; for (size_t i = 0; i < v.size(); i++) { int l = y >> i & 1 ? v[i] : -v[i]; add('b', {-x, l}); back.push_back(-l); } add('b', back); }
    r.push_back({x, q}); one.push_back(x);
  }
  add('b', one); return r;
}
struct Vertex : Place { int p[3]; int loc[8]; int real; };         // loc[o]: the cell in octant o at this point is solid (bit k of o: above p[k])
static vector<Vertex> V; static map<array<int, 3>, int> vertexid;
static vector<Place> atinf; static vector<array<int, 2>> infline;

// Local pictures at a point of three planes: 8 bits, solid octants.  Allowed: nothing, everything, or a surface that is one disc in which
// no plane carries two opposite quadrants only.  The clauses are prime implicates that together exclude exactly the other pictures.
static bool allowed(int m) {
  auto connected = [](int s) { if (!s) return true; int seen = s & -s; for (;;) { int next = seen; for (int i = 0; i < 8; i++) if (seen >> i & 1) for (int k = 0; k < 3; k++) if (s >> (i ^ 1 << k) & 1) next |= 1 << (i ^ 1 << k); if (next == seen) return seen == s; seen = next; } };
  if (!connected(m) || !connected(255 ^ m)) return false;
  for (int k = 0; k < 3; k++) {
    int u = 1 << (k + 1) % 3, w = 1 << (k + 2) % 3, z = 1 << k; int q[4] = {0, u, w, u | w}; bool act[4];
    for (int i = 0; i < 4; i++) act[i] = (m >> q[i] & 1) != (m >> (q[i] | z) & 1);
    if (act[0] == act[3] && act[1] == act[2] && act[0] != act[1]) return false;           // plane p[k] with two opposite quadrants
    for (int s = 0; s < 2; s++) { bool c[4]; for (int i = 0; i < 4; i++) c[i] = m >> (q[i] | (s ? z : 0)) & 1; if (c[0] == c[3] && c[1] == c[2] && c[0] != c[1]) return false; }   // four faces at an edge
  }
  return true;
}
static vector<array<int, 2>> cover(const vector<char> &bad, const vector<char> &free) {   // (mask, value): the octants of the mask must not have exactly this value; excludes all bad pictures and none that is neither bad nor free
  vector<array<int, 2>> imp, out;
  for (int mask = 1; mask < 256; mask++) for (int v = mask;; v = (v - 1) & mask) { bool all = true; for (int m = 0; m < 256 && all; m++) if ((m & mask) == v && !bad[m] && !free[m]) all = false; if (all) imp.push_back({mask, v}); if (!v) break; }
  vector<char> left = bad;
  for (;;) { int best = 0; array<int, 2> b{}; for (auto &p : imp) { int c = 0; for (int m = 0; m < 256; m++) if (left[m] && (m & p[0]) == p[1]) c++; if (c > best || (c == best && c && __builtin_popcount(p[0]) < __builtin_popcount(b[0]))) { best = c; b = p; } }
    if (!best) return out; out.push_back(b); for (int m = 0; m < 256; m++) if ((m & b[0]) == b[1]) left[m] = 0; }
}
static vector<array<int, 2>> localclauses() { vector<char> bad(256); for (int m = 0; m < 256; m++) bad[m] = !allowed(m); return cover(bad, vector<char>(256, 0)); }
static vector<array<int, 2>> realclauses() {             // pictures without a corner of the solid: some plane carries nothing
  vector<char> bad(256), free(256); for (int m = 0; m < 256; m++) { free[m] = !allowed(m); bool all = true; for (int k = 0; k < 3; k++) { bool act = false; for (int o = 0; o < 8; o++) if ((m >> o & 1) != (m >> (o ^ 1 << k) & 1)) act = true; if (!act) all = false; } bad[m] = !free[m] && !all; }
  return cover(bad, free);
}

// ---- regions of a plane: (p, q), q = sides of the other planes.  Variables on demand, one for every orbit
static map<pair<int, Mask>, int> existsvar, activevar, efvar, ifvar, ufvar;
static void canonical(int &p, Mask &q) { int bp = p; Mask bq = q; for (auto &g : G) { int y = g[p]; Mask z = image(q, g); if (y < bp || (y == bp && z < bq)) { bp = y; bq = z; } } p = bp; q = bq; }
static int regionexists(int p, Mask q) {                 // some point of three planes is a corner of the region
  int &x = existsvar[{p, q}]; if (x) return x; x = fresh("exists" + str({p, long(q)})); vector<int> k = {-x};
  for (auto &v : V) if (v.on >> p & 1) for (auto &t : v.at) if (!((t.second ^ q) & ~v.on)) { k.push_back(t.first); add('c', {-t.first, x}); }
  add('c', k); return x;
}
static int active(int p, Mask q) {                       // exactly one of the two cells at the region is solid
  int &x = activevar[{p, q}]; if (x) return x; x = fresh("active" + str({p, long(q)})); int a = cell(q), b = cell(q | Mask(1) << p);
  add('c', {-x, a, b}); add('c', {-x, -a, -b}); add('c', {x, -a, b}); add('c', {x, a, -b}); return x;
}
static int face(int p, Mask q) { canonical(p, q); int &x = efvar[{p, q}]; if (x) return x; int e = regionexists(p, q), a = active(p, q); x = fresh("face" + str({p, long(q)})); add('c', {-x, e}); add('c', {-x, a}); add('c', {x, -e, -a}); return x; }
static int hole(int p, Mask q) { canonical(p, q); int &x = ifvar[{p, q}]; if (x) return x; int e = regionexists(p, q), a = active(p, q); x = fresh("hole" + str({p, long(q)})); add('c', {-x, e}); add('c', {-x, -a}); add('c', {x, -e, a}); return x; }
static int unbounded(int p, Mask q) {                    // implies: the region reaches a point at infinity
  canonical(p, q); int &x = ufvar[{p, q}]; if (x) return x; x = fresh("unbounded" + str({p, long(q)})); vector<int> k = {-x};
  for (auto &u : atinf) if (u.on >> p & 1) for (auto &t : u.at) for (int s = 0; s < 2; s++) if ((((s ? ~t.second : t.second) ^ q) & ALL & ~u.on) == 0) k.push_back(t.first);
  add('c', k); return x;
}

int main(int argc, char **argv) {
  string group = argv[1]; n = INF = atoi(argv[2]); double limit = atof(argv[3]); string out = argc > 4 ? argv[4] : ""; ALL = (Mask(1) << n) - 1;
  long wanted = getenv("MAX") ? atol(getenv("MAX")) : 1; auto start = chrono::steady_clock::now();
  auto seconds = [&] { return chrono::duration<double>(chrono::steady_clock::now() - start).count(); };
  solver.set("quiet", 1); if (getenv("CFG")) solver.configure(getenv("CFG")); if (getenv("SEED")) solver.set("seed", atoi(getenv("SEED"))); solver.add(TRUE); solver.add(0); clauses.push_back({TRUE}); kinds.push_back('b');
  int order = group == "C3" ? 3 : group == "C2" ? 2 : 1;
  if (order == 3 && n % 3) { fprintf(stderr, "C3 needs free orbits\n"); return 1; }
  for (int k = 0; k < order; k++) { vector<int> g(n + 1); for (int i = 0; i <= n; i++) g[i] = i < n / order * order ? i / order * order + (i + k) % order : i; G.push_back(g); }
  if (getenv("GROUP")) { G.clear(); FILE *f = fopen(getenv("GROUP"), "r"); vector<int> g; int x; while (fscanf(f, "%d", &x) == 1) { g.push_back(x); if ((int)g.size() == n) { g.push_back(n); G.push_back(g); g.clear(); } } fclose(f); }
  if (getenv("FIX")) { FILE *f = fopen(getenv("FIX"), "r"); int a, b, c, d, s; while (fscanf(f, "%d %d %d %d %d", &a, &b, &c, &d, &s) == 5) fixedsign[{a, b, c, d}] = s; fclose(f); }
  auto first = [&](int a, int b) { for (auto &g : G) { int y = min(g[a], g[b]), z = max(g[a], g[b]); if (y < a || (y == a && z < b)) return false; } return true; };

  // 1. three-term Grassmann-Pluecker relations
  for (int x = 0; x <= n; x++) for (int y = x + 1; y <= n; y++) {
    vector<int> r; for (int z = 0; z <= n; z++) if (z != x && z != y) r.push_back(z);
    for (size_t i = 0; i < r.size(); i++) for (size_t j = i + 1; j < r.size(); j++) for (size_t k = j + 1; k < r.size(); k++) for (size_t l = k + 1; l < r.size(); l++) {
      int a = r[i], b = r[j], c = r[k], d = r[l]; vector<int> up, down;
      for (int t : {same(chi(x, y, a, b), chi(x, y, c, d)), -same(chi(x, y, a, c), chi(x, y, b, d)), same(chi(x, y, a, d), chi(x, y, b, c))}) if (t) { up.push_back(t); down.push_back(-t); }
      if (!up.empty()) { add('b', up); add('b', down); }
    }
  }
  // 2. points of three planes
  vector<array<int, 2>> local = localclauses(), notreal = realclauses();
  bool UP = !getenv("NOUP"), LINKS = !getenv("NOLINKS"), TWO = !getenv("NOTWO"); vector<int> up(n, 0);
  for (int p = 0; p < n; p++) { int f = p; for (auto &g : G) f = min(f, g[p]); up[p] = f < p ? up[f] : getenv("OUTWARD") ? TRUE : fresh("up" + str({p})); }
  for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) {
    int finite = chi(a, b, c, INF); if (!finite) continue;
    Vertex v; v.p[0] = a; v.p[1] = b; v.p[2] = c; v.on = Mask(1) << a | Mask(1) << b | Mask(1) << c;
    array<int, 3> best = {a, b, c}; const vector<int> *to = nullptr;
    for (auto &g : G) { array<int, 3> t = {g[a], g[b], g[c]}; sort(t.begin(), t.end()); if (t < best) { best = t; to = &g; } }
    auto octant = [&](int o) { Mask w = 0; for (int k = 0; k < 3; k++) if (o >> k & 1) w |= Mask(1) << v.p[k]; return w; };
    if (to) {                                             // image of an earlier point: the same variables
      const Vertex &u = V[vertexid.at(best)]; const vector<int> *back = nullptr;
      for (auto &g : G) { bool inverse = true; for (int i = 0; i < n; i++) if (g[(*to)[i]] != i) inverse = false; if (inverse) back = &g; }
      for (auto &t : u.at) v.at.push_back({t.first, image(t.second, *back)});
      for (int o = 0; o < 8; o++) { Mask w = image(octant(o), *to); int k = 0; for (int i = 0; i < 3; i++) if (w >> u.p[i] & 1) k |= 1 << i; v.loc[o] = u.loc[k]; } v.real = u.real;
    } else {
      vector<int> lit(n, 0);
      for (int e = 0; e < n; e++) if (!(v.on >> e & 1)) { lit[e] = side(a, b, c, e); if (!lit[e]) { fprintf(stderr, "forced: four planes %d %d %d %d through a point\n", a, b, c, e); return 1; } }
      v.at = sides("at" + str({a, b, c}), lit);
      for (int o = 0; o < 8; o++) { v.loc[o] = fresh("octant" + str({a, b, c, o})); for (auto &t : v.at) { int z = cell(t.second | octant(o)); add('b', {-t.first, -v.loc[o], z}); add('b', {-t.first, v.loc[o], -z}); } }
      for (auto &q : local) { vector<int> k; for (int o = 0; o < 8; o++) if (q[0] >> o & 1) k.push_back(q[1] >> o & 1 ? -v.loc[o] : v.loc[o]); add('b', k); }
      if (UP) for (int k = 0; k < 3; k++) for (int o = 0; o < 8; o++) if (!(o >> k & 1)) { int u = up[v.p[k]]; add('b', {-u, -v.loc[o | 1 << k], v.loc[o]}); add('b', {u, -v.loc[o], v.loc[o | 1 << k]}); }
      v.real = fresh("corner" + str({a, b, c})); for (auto &q : notreal) { vector<int> k = {-v.real}; for (int o = 0; o < 8; o++) if (q[0] >> o & 1) k.push_back(q[1] >> o & 1 ? -v.loc[o] : v.loc[o]); add('b', k); }
    }
    vertexid[{a, b, c}] = V.size(); V.push_back(v);
  }
  // 3. points at infinity on the line of two planes: all cells there are empty (both directions)
  for (int p = 0; p < n; p++) for (int a = p + 1; a < n; a++) {
    Place u; u.on = Mask(1) << p | Mask(1) << a; Mask parallel = 0; vector<int> lit(n, 0);
    for (int e = 0; e < n; e++) if (e != p && e != a) { lit[e] = chi(p, a, INF, e); if (!lit[e]) parallel |= Mask(1) << e; }
    u.on |= parallel; u.at = sides("infinity" + str({p, a}), lit);
    if (first(p, a)) for (auto &t : u.at) for (int s = 0; s < 2; s++) { Mask q = (s ? ~t.second : t.second) & ALL & ~u.on; for (Mask z = u.on;; z = (z - 1) & u.on) { add('b', {-t.first, -cell(q | z)}); if (!z) break; } }
    atinf.push_back(u); infline.push_back({p, a});
  }
  // 4. symmetry breaking (SOUNDNESS.md, section 4)
  if (!getenv("NOGAUGE") && !getenv("GROUP")) {
    if (order == 3) {
      for (int k = 0; k < n; k += 3) add('g', {chi(k, k + 1, k + 2, INF)});
      for (int k = 0; k < n; k += 3) for (int l = k + 3; l < n; l += 3) add('g', {-side(k, k + 1, k + 2, l)});
      for (int l = 3; l < n; l += 3) { int x = chi(0, 1, l, INF), y = chi(0, 1, l + 1, INF), z = chi(0, 1, l + 2, INF); add('g', {-y, x}); add('g', {-z, y}); }
    } else if (order == 2) {
      int m = n / 2;
      for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) { add('g', {-side(2 * i, 2 * i + 1, 2 * j + 1, 2 * j)}); add('g', {side(2 * j, 2 * j + 1, 2 * i + 1, 2 * i)}); }
      for (int j = 1; j < m; j++) add('g', {chi(0, 1, 2 * j, INF)});
      if (n & 1) { auto above = [&](int i) { return side(2 * i, 2 * i + 1, i ? 0 : 2, n - 1); }; for (int i = m / 2; i < m; i++) add('g', {above(i)}); for (int i = 0; i + 1 < m / 2; i++) add('g', {-above(i), above(i + 1)}); }
    } else {
      for (int e = 3; e < n; e++) add('g', {side(0, 1, 2, e)});
      add('g', {side(1, 2, 3, 0)}); add('g', {side(0, 2, 3, 1)}); add('g', {side(0, 1, 3, 2)}); add('g', {chi(0, 1, 2, INF)});
    }
  }
  // 5. every two planes have an edge: at some point of their line, on one of the two sides, an odd number of the four cells is solid
  int oa = -1, ob = -1; if (getenv("OMIT")) { sscanf(getenv("OMIT"), "%d,%d", &oa, &ob); if (!first(oa, ob)) { fprintf(stderr, "OMIT: give the first pair of its orbit\n"); return 1; } }
  if (!getenv("NOPAIRS")) for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (first(a, b) && !(a == oa && b == ob)) {
    vector<int> k;
    for (auto &v : V) if ((v.on >> a & 1) && (v.on >> b & 1)) {
      int ia = 0, ib = 0, ic = 0; for (int i = 0; i < 3; i++) (v.p[i] == a ? ia : v.p[i] == b ? ib : ic) = i;
      for (int s = 0; s < 2; s++) {
        int r = fresh("edge" + str({a, b, v.p[ic], s})), z[4]; for (int q = 0; q < 4; q++) z[q] = v.loc[(q & 1 ? 1 << ia : 0) | (q & 2 ? 1 << ib : 0) | (s ? 1 << ic : 0)];
        for (int y = 0; y < 16; y++) if (__builtin_popcount(y) % 2 == 0) { vector<int> w = {-r}; for (int q = 0; q < 4; q++) w.push_back(y >> q & 1 ? -z[q] : z[q]); add('p', w); }
        k.push_back(r);
      }
    }
    add('p', k);
  }
  fprintf(stderr, "%s n = %d: %zu signs, %zu variables, %zu clauses, %.1f s\n", group.c_str(), n, chilist.size(), names.size() - 1, clauses.size(), seconds());
  printf("signs"); for (int x : chilist) { string s = names[x].substr(4); for (char &c : s) if (c == ' ') c = ','; printf(" %s", s.c_str()); } printf("\n");

  if (getenv("CELLS")) { FILE *f = fopen(getenv("CELLS"), "r"); unsigned q; int y; while (fscanf(f, "%u %d", &q, &y) == 2) add('b', {y ? cell(q) : -cell(q)}); fclose(f); }
  if (!getenv("NOPAIRS") && oa < 0) {
    auto corner = [&](int a, int b, int c) { array<int, 3> t = {a, b, c}; sort(t.begin(), t.end()); auto it = vertexid.find(t); return it == vertexid.end() ? 0 : V[it->second].real; };
    if (TWO) for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (first(a, b)) for (int c = 0; c < n; c++) if (c != a && c != b) { vector<int> k; for (int d = 0; d < n; d++) if (d != a && d != b && d != c && corner(a, b, d)) k.push_back(corner(a, b, d)); add('p', k); }
    if (LINKS) for (int p = 0; p < n; p++) { bool rep = true; for (auto &g : G) if (g[p] < p) rep = false; if (!rep) continue; vector<int> o; for (int e = 0; e < n; e++) if (e != p) o.push_back(e);
      for (int y = 1; y < 1 << (n - 2); y++) { vector<int> k; for (size_t i = 0; i < o.size(); i++) for (size_t j = i + 1; j < o.size(); j++) if ((y >> i & 1) != (y >> j & 1) && corner(p, o[i], o[j])) k.push_back(corner(p, o[i], o[j])); add('p', k); } }
  }
  // 6. solve; while some plane carries more or less than one disc, add clauses that forbid this for every type of arrangement
  struct Limit : CaDiCaL::Terminator { double end; chrono::steady_clock::time_point t0; bool terminate() override { return chrono::duration<double>(chrono::steady_clock::now() - t0).count() > end; } } stop;
  stop.end = limit; stop.t0 = start; solver.connect_terminator(&stop);
  long solutions = 0, rounds = 0, lazy = 0; int res;
  for (;;) {
    res = solver.solve(); rounds++; if (res != 10) break;
    auto val = [&](int l) { return abs(l) == TRUE ? l > 0 : l > 0 ? solver.val(l) > 0 : solver.val(-l) < 0; };
    auto solid = [&](Mask q) { Mask best = q; for (auto &g : G) best = min(best, image(q, g)); auto it = cellvar.find(best); return it != cellvar.end() && val(it->second); };
    struct Part { bool active; int p; vector<Mask> in, around; Mask other; }; vector<Part> wrong;
    for (int p = 0; p < n; p++) {
      bool rep = true; for (auto &g : G) if (g[p] < p) rep = false; if (!rep) continue;
      map<Mask, int> id; vector<Mask> f;                 // the regions of plane p
      for (auto &v : V) if (v.on >> p & 1) for (auto &t : v.at) if (val(t.first)) { Mask o = v.on & ~(Mask(1) << p); for (Mask z = o;; z = (z - 1) & o) { Mask q = t.second | z; if (id.insert({q, (int)f.size()}).second) f.push_back(q); if (!z) break; } }
      int m = f.size(); vector<char> far(m, 0), act(m); for (int i = 0; i < m; i++) act[i] = solid(f[i]) != solid(f[i] | Mask(1) << p);
      for (auto &u : atinf) if (u.on >> p & 1) for (auto &t : u.at) if (val(t.first)) for (int s = 0; s < 2; s++) { Mask o = u.on & ~(Mask(1) << p), b = (s ? ~t.second : t.second) & ALL & ~u.on; for (Mask z = o;; z = (z - 1) & o) { auto it = id.find(b | z); if (it != id.end()) far[it->second] = 1; if (!z) break; } }
      vector<int> comp(m, -1), todo; vector<vector<int>> parts(1);   // part 0: everything without face that is connected to infinity
      auto grow = [&](int c) { while (!todo.empty()) { int u = todo.back(); todo.pop_back(); for (int e = 0; e < n; e++) if (e != p) { auto it = id.find(f[u] ^ Mask(1) << e); if (it != id.end() && comp[it->second] < 0 && act[it->second] == act[u]) { comp[it->second] = c; parts[c].push_back(it->second); todo.push_back(it->second); } } } };
      for (int i = 0; i < m; i++) if (far[i]) { comp[i] = 0; parts[0].push_back(i); todo.push_back(i); } grow(0);
      for (int i = 0; i < m; i++) if (comp[i] < 0) { comp[i] = parts.size(); parts.push_back({i}); todo.push_back(i); grow(comp[i]); }
      int big = -1; for (int k = 1; k < (int)parts.size(); k++) if (act[parts[k][0]] && (big < 0 || parts[k].size() > parts[big].size())) big = k;
      for (int k = 1; k < (int)parts.size(); k++) if (k != big) {
        Part w; w.p = p; w.active = act[parts[k][0]]; w.other = big < 0 ? 0 : f[parts[big][0]]; set<Mask> in, nb; for (int i : parts[k]) { w.in.push_back(f[i]); in.insert(f[i]); }
        for (Mask q : in) for (int e = 0; e < n; e++) if (e != p && !in.count(q ^ Mask(1) << e)) nb.insert(q ^ Mask(1) << e); w.around.assign(nb.begin(), nb.end()); wrong.push_back(w);
      }
    }
    if (wrong.empty()) {
      solutions++; printf("solution %ld ", solutions); vector<int> block; for (int x : chilist) { putchar(val(x) ? '+' : '-'); block.push_back(val(x) ? -x : x); }
      set<Mask> cells; for (auto &v : V) for (auto &t : v.at) if (val(t.first)) for (Mask z = v.on;; z = (z - 1) & v.on) { if (solid(t.second | z)) cells.insert(t.second | z); if (!z) break; }
      printf(" cells"); for (Mask q : cells) printf(" %u", q); printf("\n"); fflush(stdout);
      if (solutions == wanted) break;
      add('x', block); continue;
    }
    for (auto &w : wrong) for (size_t i = 0; i < w.in.size() && i < 3; i++) {
      vector<int> k;
      if (w.active) { k = {-face(w.p, w.in[i]), -face(w.p, w.other)}; for (Mask q : w.around) k.push_back(face(w.p, q)); }
      else { k = {-hole(w.p, w.in[i])}; for (Mask q : w.around) k.push_back(hole(w.p, q)); for (Mask q : w.in) k.push_back(unbounded(w.p, q)); }
      add('c', k); lazy++;
    }
  }
  fprintf(stderr, "%s n = %d: %s, %ld solutions, %ld rounds, %ld lazy clauses, %lld conflicts, %.1f s\n", group.c_str(), n, res == 20 ? "complete" : res == 10 ? "stopped at the wanted number" : "UNKNOWN (time)", solutions, rounds, lazy, (long long)solver.get_statistic_value("conflicts"), seconds());
  if (!out.empty()) {
    FILE *f = fopen((out + ".cnf").c_str(), "w"); fprintf(f, "p cnf %zu %zu\n", names.size() - 1, clauses.size()); for (auto &c : clauses) { for (int x : c) fprintf(f, "%d ", x); fprintf(f, "0\n"); } fclose(f);
    f = fopen((out + ".names").c_str(), "w"); for (size_t i = 1; i < names.size(); i++) fprintf(f, "%zu %s\n", i, names[i].c_str()); fprintf(f, "kinds "); fwrite(kinds.data(), 1, kinds.size(), f); fprintf(f, "\n"); fclose(f);
  }
}
