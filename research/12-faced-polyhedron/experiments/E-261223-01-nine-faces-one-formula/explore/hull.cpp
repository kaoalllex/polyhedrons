// Solids with n pairwise adjacent faces, no symmetry assumed, the plane at infinity chosen next to a facet of the convex hull of the solid (exploratory).
// usage: hull TYPE N SECONDS [OUT]     TYPE: A, B (some face plane supports the solid) or 0..6 (no face plane does; pattern of three extreme vertices)
// environment: MAX, LEX = number of variables in the symmetry breaking, NOPAIRS=1, DEPTH + PATHSEED (random part of the search tree), FIX=file, SHOW=1, QUIET=1, CFG, SEED, NOOVER=1, NOGAUGE=1, FLIP=1
// Not covered by SOUNDNESS.md; FLIP together with the "over" clauses has no argument yet: leave FLIP off.
#include "cadical.hpp"
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <random>
#include <set>
#include <string>
#include <vector>
using namespace std;
typedef uint32_t Mask;
static const int TRUE = 1;
static int n, INF; static Mask ALL;
static CaDiCaL::Solver solver;
static vector<vector<int>> clauses; static vector<char> kinds; static vector<string> names = {"", "true"};
static int fresh(const string &name) { names.push_back(name); return names.size() - 1; }
static void add(char kind, vector<int> c) { vector<int> o; for (int x : c) { if (x == TRUE) return; if (x != -TRUE) o.push_back(x); } for (int x : o) solver.add(x); solver.add(0); clauses.push_back(o); kinds.push_back(kind); }
static string str(initializer_list<long> v) { string s; for (long x : v) s += " " + to_string(x); return s; }

// ---- signs of determinants, with a signed union-find for the equalities of the gauge
static map<array<int, 4>, int> quad; static vector<array<int, 4>> quads; static vector<int> parent, psign, constant, chivar;
static int sortsign(array<int, 4> &t) { int s = 1; for (int i = 0; i < 4; i++) for (int j = 0; j + 1 < 4 - i; j++) if (t[j] > t[j + 1]) { swap(t[j], t[j + 1]); s = -s; } return s; }
static pair<int, int> root(int q) { int s = 1; while (parent[q] != q) { s *= psign[q]; q = parent[q]; } return {q, s}; }
static pair<int, int> cls(int a, int b, int c, int d) { array<int, 4> t = {a, b, c, d}; int s = sortsign(t); auto r = root(quad.at(t)); return {r.first, r.second * s}; }
static bool clash = false;
static void equate(array<int, 4> x, array<int, 4> y, int s) { auto a = cls(x[0], x[1], x[2], x[3]), b = cls(y[0], y[1], y[2], y[3]); int z = a.second * b.second * s; if (a.first == b.first) { if (z < 0) clash = true; return; } if (a.first < b.first) swap(a, b); parent[a.first] = b.first; psign[a.first] = z; }
static void setsign(array<int, 4> x, int s) { auto a = cls(x[0], x[1], x[2], x[3]); if (constant[a.first] && constant[a.first] != s * a.second) clash = true; constant[a.first] = s * a.second; }
static int chi(int a, int b, int c, int d) { auto r = cls(a, b, c, d); if (constant[r.first]) return constant[r.first] * r.second * TRUE; int &x = chivar[r.first]; if (!x) x = fresh("chi" + str({quads[r.first][0], quads[r.first][1], quads[r.first][2], quads[r.first][3]})); return r.second * x; }
static map<pair<int, int>, int> samevar;
static int same(int x, int y) {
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

static vector<int> cellvar; static int cell(Mask q) { int &x = cellvar[q]; if (!x) x = fresh("cell" + str({long(q)})); return x; }
struct Place { Mask on; vector<pair<int, Mask>> at; };
static vector<pair<int, Mask>> sides(const string &name, const vector<int> &lit) {
  vector<int> v; for (int x : lit) if (x && abs(x) != TRUE) v.push_back(abs(x));
  sort(v.begin(), v.end()); v.erase(unique(v.begin(), v.end()), v.end()); vector<pair<int, Mask>> r; vector<int> one;
  for (int y = 0; y < 1 << v.size(); y++) {
    Mask q = 0; for (int e = 0; e < n; e++) if (lit[e]) { bool up = abs(lit[e]) == TRUE ? lit[e] > 0 : bool(y >> (lower_bound(v.begin(), v.end(), abs(lit[e])) - v.begin()) & 1) == (lit[e] > 0); if (up) q |= Mask(1) << e; }
    int x = TRUE; if (!v.empty()) { x = fresh(name + str({long(q)})); vector<int> back = {x}; for (size_t i = 0; i < v.size(); i++) { int l = y >> i & 1 ? v[i] : -v[i]; add('b', {-x, l}); back.push_back(-l); } add('b', back); }
    r.push_back({x, q}); one.push_back(x);
  }
  add('b', one); return r;
}
struct Vertex : Place { int p[3]; int loc[8]; int corner; int act[3]; };   // act[k]: plane p[k] carries a part of its face at this point
static vector<Vertex> V; static int vid[16][16][16]; static vector<Place> atinf;
static Vertex &vertex(int a, int b, int c) { return V[vid[a][b][c]]; }
static int octant(int a, int b, int c, int sa, int sb, int sc) { Vertex &v = vertex(a, b, c); int o = 0; for (int k = 0; k < 3; k++) if (v.p[k] == a ? sa : v.p[k] == b ? sb : sc) o |= 1 << k; return v.loc[o]; }

// local pictures; every plane has its outward side up
static bool allowed(int m) {
  auto connected = [](int s) { if (!s) return true; int seen = s & -s; for (;;) { int next = seen; for (int i = 0; i < 8; i++) if (seen >> i & 1) for (int k = 0; k < 3; k++) if (s >> (i ^ 1 << k) & 1) next |= 1 << (i ^ 1 << k); if (next == seen) return seen == s; seen = next; } };
  if (!connected(m) || !connected(255 ^ m)) return false;
  for (int o = 0; o < 8; o++) for (int k = 0; k < 3; k++) if (!(o >> k & 1) && (m >> (o | 1 << k) & 1) && !(m >> o & 1)) return false;   // outward is up
  for (int k = 0; k < 3; k++) {
    int u = 1 << (k + 1) % 3, w = 1 << (k + 2) % 3, z = 1 << k; int q[4] = {0, u, w, u | w}; bool act[4];
    for (int i = 0; i < 4; i++) act[i] = (m >> q[i] & 1) != (m >> (q[i] | z) & 1);
    if (act[0] == act[3] && act[1] == act[2] && act[0] != act[1]) return false;
    for (int s = 0; s < 2; s++) { bool c[4]; for (int i = 0; i < 4; i++) c[i] = m >> (q[i] | (s ? z : 0)) & 1; if (c[0] == c[3] && c[1] == c[2] && c[0] != c[1]) return false; }
  }
  return true;
}
static bool iscorner(int m) { for (int k = 0; k < 3; k++) { bool act = false; for (int o = 0; o < 8; o++) if ((m >> o & 1) != (m >> (o ^ 1 << k) & 1)) act = true; if (!act) return false; } return true; }
static vector<array<int, 2>> cover(const vector<char> &bad, const vector<char> &free) {
  vector<array<int, 2>> imp, out;
  for (int mask = 1; mask < 256; mask++) for (int v = mask;; v = (v - 1) & mask) { bool all = true; for (int m = 0; m < 256 && all; m++) if ((m & mask) == v && !bad[m] && !free[m]) all = false; if (all) imp.push_back({mask, v}); if (!v) break; }
  vector<char> left = bad;
  for (;;) { int best = 0; array<int, 2> b{}; for (auto &p : imp) { int c = 0; for (int m = 0; m < 256; m++) if (left[m] && (m & p[0]) == p[1]) c++; if (c > best || (c == best && c && __builtin_popcount(p[0]) < __builtin_popcount(b[0]))) { best = c; b = p; } }
    if (!best) return out; out.push_back(b); for (int m = 0; m < 256; m++) if ((m & b[0]) == b[1]) left[m] = 0; }
}

// regions of a plane
static map<pair<int, Mask>, int> existsvar, activevar, efvar, ifvar, ufvar;
static int regionexists(int p, Mask q) { int &x = existsvar[{p, q}]; if (x) return x; x = fresh("exists" + str({p, long(q)})); vector<int> k = {-x}; for (auto &v : V) if (v.on >> p & 1) for (auto &t : v.at) if (!((t.second ^ q) & ~v.on)) { k.push_back(t.first); add('c', {-t.first, x}); } add('c', k); return x; }
static int active(int p, Mask q) { int &x = activevar[{p, q}]; if (x) return x; x = fresh("active" + str({p, long(q)})); int a = cell(q), b = cell(q | Mask(1) << p); add('c', {-x, a, b}); add('c', {-x, -a, -b}); add('c', {x, -a, b}); add('c', {x, a, -b}); return x; }
static int face(int p, Mask q) { int &x = efvar[{p, q}]; if (x) return x; int e = regionexists(p, q), a = active(p, q); x = fresh("face" + str({p, long(q)})); add('c', {-x, e}); add('c', {-x, a}); add('c', {x, -e, -a}); return x; }
static int hole(int p, Mask q) { int &x = ifvar[{p, q}]; if (x) return x; int e = regionexists(p, q), a = active(p, q); x = fresh("hole" + str({p, long(q)})); add('c', {-x, e}); add('c', {-x, -a}); add('c', {x, -e, a}); return x; }
static int unbounded(int p, Mask q) { int &x = ufvar[{p, q}]; if (x) return x; x = fresh("unbounded" + str({p, long(q)})); vector<int> k = {-x}; for (auto &u : atinf) if (u.on >> p & 1) for (auto &t : u.at) for (int s = 0; s < 2; s++) if ((((s ? ~t.second : t.second) ^ q) & ALL & ~u.on) == 0) k.push_back(t.first); add('c', k); return x; }

int main(int argc, char **argv) {
  char type = argv[1][0]; n = INF = atoi(argv[2]); double limit = atof(argv[3]); string out = argc > 4 ? argv[4] : ""; ALL = (Mask(1) << n) - 1; cellvar.assign(1 << n, 0);
  long wanted = getenv("MAX") ? atol(getenv("MAX")) : 1; auto start = chrono::steady_clock::now(); auto seconds = [&] { return chrono::duration<double>(chrono::steady_clock::now() - start).count(); };
  solver.set("quiet", 1); if (getenv("CFG")) solver.configure(getenv("CFG")); if (getenv("SEED")) solver.set("seed", atoi(getenv("SEED"))); solver.add(TRUE); solver.add(0); clauses.push_back({TRUE}); kinds.push_back('b');
  for (int a = 0; a <= n; a++) for (int b = a + 1; b <= n; b++) for (int c = b + 1; c <= n; c++) for (int d = c + 1; d <= n; d++) { quad[{a, b, c, d}] = quads.size(); quads.push_back({a, b, c, d}); }
  parent.resize(quads.size()); psign.assign(quads.size(), 1); constant.assign(quads.size(), 0); chivar.assign(quads.size(), 0); for (size_t i = 0; i < quads.size(); i++) parent[i] = i;

  // 0. the gauge.  ends: (a, b, c) = all other planes meet the line of a, b on the side of c where the solid is; extreme: vertices with one solid octant, below its three planes
  vector<array<int, 3>> ends, extreme; bool plane0 = type == 'A' || type == 'B';
  auto vertexends = [&](array<int, 3> t) { extreme.push_back(t); for (int k = 0; k < 3; k++) ends.push_back({t[(k + 1) % 3], t[(k + 2) % 3], t[k]}); };
  if (plane0) for (int x = 1; x < n; x++) for (int y = x + 1; y < n; y++) for (int z = y + 1; z < n; z++) equate({x, y, z, INF}, {x, y, z, 0}, -1);
  if (type == 'A') { for (int x = 2; x < n; x++) for (int y = x + 1; y < n; y++) equate({0, x, y, INF}, {0, x, y, 1}, -1); for (int x = 3; x < n; x++) equate({0, 1, x, INF}, {0, 1, x, 2}, -1); extreme.push_back({0, 1, 2}); }
  if (type == 'B') { vertexends({0, 1, 2}); vertexends({0, 3, 4}); }
  static const int pat[7][3][3] = {{{0,1,2},{3,4,5},{6,7,8}}, {{0,1,2},{0,3,4},{5,6,7}}, {{0,1,2},{0,3,4},{1,5,6}}, {{0,1,2},{0,3,4},{1,3,5}}, {{0,1,2},{0,1,3},{4,5,6}}, {{0,1,2},{0,1,3},{2,4,5}}, {{0,1,2},{0,1,3},{2,3,4}}};
  if (!plane0) { int k = type - '0'; for (int i = 0; i < 3; i++) { array<int, 3> t = {pat[k][i][0], pat[k][i][1], pat[k][i][2]}; for (int x : t) if (x >= n) { fprintf(stderr, "too few planes\n"); return 1; } extreme.push_back(t); for (int j = 0; j < 3; j++) if (!(k >= 4 && i == 1 && t[j] == 3)) ends.push_back({t[(j + 1) % 3], t[(j + 2) % 3], t[j]}); } }
  for (auto &t : ends) for (int e = 0; e < n; e++) if (e != t[0] && e != t[1] && e != t[2]) equate({t[0], t[1], e, INF}, {t[0], t[1], e, t[2]}, -1);
  if (type >= '4' && type <= '6') equate({0, 1, 2, INF}, {0, 1, 2, 3}, -1);
  if (clash) { printf("%c n = %d: the gauge is contradictory\n", type, n); return 0; }
  // the renamings of the planes (and the reflection) that keep the gauge
  vector<pair<vector<int>, int>> group; {
    set<vector<int>> E, X; for (auto t : ends) { if (t[0] > t[1]) swap(t[0], t[1]); E.insert({t[0], t[1], t[2]}); } for (auto t : extreme) { sort(t.begin(), t.end()); X.insert({t[0], t[1], t[2]}); }
    vector<int> pi(n); for (int i = 0; i < n; i++) pi[i] = i;
    do { if (plane0 && pi[0] != 0) break; if (type == 'A' && (pi[1] != 1 || pi[2] != 2)) continue; bool ok = true;
      for (auto t : X) { vector<int> y = {pi[t[0]], pi[t[1]], pi[t[2]]}; sort(y.begin(), y.end()); if (!X.count(y)) { ok = false; break; } } if (!ok) continue;
      for (auto t : E) { vector<int> y = {min(pi[t[0]], pi[t[1]]), max(pi[t[0]], pi[t[1]]), pi[t[2]]}; if (!E.count(y)) { ok = false; break; } } if (!ok) continue;
      for (int m : {1, -1}) { vector<int> g = pi; g.push_back(n); group.push_back({g, m}); }
    } while (next_permutation(pi.begin(), pi.end()));
  }

  // 1. three-term Grassmann-Pluecker relations
  for (int x = 0; x <= n; x++) for (int y = x + 1; y <= n; y++) {
    vector<int> r; for (int z = 0; z <= n; z++) if (z != x && z != y) r.push_back(z);
    for (size_t i = 0; i < r.size(); i++) for (size_t j = i + 1; j < r.size(); j++) for (size_t k = j + 1; k < r.size(); k++) for (size_t l = k + 1; l < r.size(); l++) {
      int a = r[i], b = r[j], c = r[k], d = r[l], s = same(chi(x, y, a, b), chi(x, y, c, d)), t = -same(chi(x, y, a, c), chi(x, y, b, d)), u = same(chi(x, y, a, d), chi(x, y, b, c)); add('b', {s, t, u}); add('b', {-s, -t, -u});
    }
  }
  // 2. points of three planes
  vector<char> bad(256), nothing(256, 0), notcorner(256), corner(256); for (int m = 0; m < 256; m++) { bad[m] = !allowed(m); notcorner[m] = !bad[m] && !iscorner(m); corner[m] = !bad[m] && iscorner(m); }
  vector<array<int, 2>> isact[3], notact[3]; for (int k = 0; k < 3; k++) { vector<char> yes(256), no(256); for (int m = 0; m < 256; m++) if (!bad[m]) { bool act = false; for (int o = 0; o < 8; o++) if ((m >> o & 1) != (m >> (o ^ 1 << k) & 1)) act = true; (act ? yes : no)[m] = 1; } isact[k] = cover(yes, bad); notact[k] = cover(no, bad); }
  bool FLIP = getenv("FLIP");
  vector<array<int, 2>> local = cover(bad, nothing), not1 = cover(notcorner, bad), is1 = cover(corner, bad);
  for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) {
    Vertex v; v.p[0] = a; v.p[1] = b; v.p[2] = c; v.on = Mask(1) << a | Mask(1) << b | Mask(1) << c; vector<int> lit(n, 0);
    for (int e = 0; e < n; e++) if (!(v.on >> e & 1)) lit[e] = side(a, b, c, e);
    v.at = sides("at" + str({a, b, c}), lit);
    for (int o = 0; o < 8; o++) { Mask w = 0; for (int k = 0; k < 3; k++) if (o >> k & 1) w |= Mask(1) << v.p[k]; v.loc[o] = fresh("octant" + str({a, b, c, o})); for (auto &t : v.at) { int z = cell(t.second | w); add('b', {-t.first, -v.loc[o], z}); add('b', {-t.first, v.loc[o], -z}); } }
    v.corner = fresh("corner" + str({a, b, c}));
    auto put = [&](const vector<array<int, 2>> &l, int x) { for (auto &q : l) { vector<int> k; if (x) k.push_back(x); for (int o = 0; o < 8; o++) if (q[0] >> o & 1) k.push_back(q[1] >> o & 1 ? -v.loc[o] : v.loc[o]); add('b', k); } };
    put(local, 0); put(not1, -v.corner); put(is1, v.corner);
    if (FLIP) for (int k = 0; k < 3; k++) { v.act[k] = fresh("act" + str({a, b, c, k})); put(isact[k], v.act[k]); put(notact[k], -v.act[k]); }
    for (int p : {a, b, c}) for (int q : {a, b, c}) for (int r : {a, b, c}) if (p != q && q != r && p != r) vid[p][q][r] = V.size();
    V.push_back(v);
  }
  // 3. infinity
  for (int p = 0; p < n; p++) for (int a = p + 1; a < n; a++) {
    Place u; u.on = Mask(1) << p | Mask(1) << a; vector<int> lit(n, 0); for (int e = 0; e < n; e++) if (e != p && e != a) lit[e] = chi(p, a, INF, e);
    u.at = sides("infinity" + str({p, a}), lit);
    for (auto &t : u.at) for (int s = 0; s < 2; s++) { Mask q = (s ? ~t.second : t.second) & ALL & ~u.on; for (Mask z = u.on;; z = (z - 1) & u.on) { add('b', {-t.first, -cell(q | z)}); if (!z) break; } }
    atinf.push_back(u);
  }
  // 4. the extreme vertices, the supporting plane, the symmetry breaking
  for (auto &t : extreme) { Vertex &v = vertex(t[0], t[1], t[2]); for (int o = 0; o < 8; o++) add('g', {o ? -v.loc[o] : v.loc[o]}); }
  if (plane0) for (Mask q = 1; q <= ALL; q += 2) if (cellvar[q]) add('g', {-cellvar[q]});
  if (type == 'A') {   // the face in plane 0 is below plane 1; the edges on the line of 0 and 1 are below plane 2
    for (int x = 1; x < n; x++) for (int y = x + 1; y < n; y++) for (int o = 0; o < 8; o++) { Vertex &v = vertex(0, x, y); if (x == 1) { if (o >> 1 & 1) add('g', {-v.loc[o]}); } else add('g', {-side(0, x, y, 1), -v.loc[o]}); }
    for (int x = 3; x < n; x++) for (int o = 0; o < 8; o++) add('g', {-side(0, 1, x, 2), -vertex(0, 1, x).loc[o]});
  }
  auto over = [&](int p, Mask in) {   // the solid (in: the face in this plane) has a corner above plane p
    vector<int> k; for (auto &v : V) if (!(v.on >> p & 1) && (v.on & in) == in) { int x = fresh("over" + str({p, v.p[0], v.p[1], v.p[2]})); add('g', {-x, v.corner}); add('g', {-x, side(v.p[0], v.p[1], v.p[2], p)}); k.push_back(x); } add('g', k); };
  if (type == 'B' && !getenv("NOOVER")) for (int e = 1; e < n; e++) over(e, 1);
  if (!plane0 && !getenv("NOOVER")) for (int p = 0; p < n; p++) over(p, 0);
  size_t lexn = getenv("LEX") ? atoi(getenv("LEX")) : 12; if (lexn && !getenv("NOGAUGE")) {
    vector<array<int, 4>> order;   // the variables that are compared: greedily those that the group moves most
    vector<pair<vector<int>, int>> stab = group; vector<int> todo; for (size_t q = 0; q < quads.size(); q++) if (parent[q] == int(q) && !constant[q]) todo.push_back(q);
    auto image = [&](const pair<vector<int>, int> &g, int q) { auto &t = quads[q]; auto r = cls(g.first[t[0]], g.first[t[1]], g.first[t[2]], g.first[t[3]]); return make_pair(r.first, r.second * g.second); };
    while (order.size() < lexn && stab.size() > 1) { int best = -1; size_t most = 1; for (int q : todo) { set<pair<int, int>> o; for (auto &g : stab) o.insert(image(g, q)); if (o.size() > most) { most = o.size(); best = q; } } if (best < 0) break; order.push_back(quads[best]); vector<pair<vector<int>, int>> s2; for (auto &g : stab) if (image(g, best) == make_pair(best, 1)) s2.push_back(g); stab = s2; }
    if (getenv("SHOW")) { fprintf(stderr, "group %zu, compared:", group.size()); for (auto &t : order) fprintf(stderr, " %d%d%d%d", t[0], t[1], t[2], t[3]); fprintf(stderr, ", stabilizer %zu\n", stab.size()); }
    set<vector<pair<int, int>>> done; long count = 0;
    for (auto &g : group) { vector<pair<int, int>> w; for (auto &t : order) { int q = quad.at(t); auto r = image(g, q); int x = chi(t[0], t[1], t[2], t[3]), y = r.second * chi(quads[r.first][0], quads[r.first][1], quads[r.first][2], quads[r.first][3]); if (x == y) continue; w.push_back({x, y}); if (x == -y) break; }
      if (w.empty() || !done.insert(w).second) continue; int prefix = TRUE;   // x <= y in the order false < true, position by position
      for (size_t i = 0; i < w.size(); i++) { int x = w[i].first, y = w[i].second; add('g', {-prefix, -x, y}); if (x == -y || i + 1 == w.size()) break; int p = fresh("lex"); add('g', {-prefix, x, y, p}); add('g', {-prefix, -x, -y, p}); prefix = p; count++; } }
    if (getenv("SHOW")) fprintf(stderr, "%zu comparisons, %ld prefixes\n", done.size(), count);
  }
  // 4b. a simplex of the arrangement at which one of its four planes carries nothing can be turned inside out without changing the solid: such a simplex has the smaller sign
  if (FLIP) for (size_t q = 0; q < quads.size(); q++) { auto t = quads[q]; if (t[3] == INF || constant[root(q).first]) continue; int size = 0; for (size_t r = 0; r < quads.size(); r++) if (root(r).first == root(q).first) size++; if (size > 1) continue;
    vector<int> k = {-chi(t[0], t[1], t[2], t[3])};
    for (int e = 0; e < n; e++) if (e != t[0] && e != t[1] && e != t[2] && e != t[3]) { int x = fresh("equal" + str({t[0], t[1], t[2], t[3], e})); vector<int> p = {x}, m = {x}; for (int i = 0; i < 4; i++) { int l = side(t[(i + 1) % 4], t[(i + 2) % 4], t[(i + 3) % 4], e); p.push_back(l); m.push_back(-l); } add('g', p); add('g', m); k.push_back(-x); }
    for (int i = 0; i < 4; i++) { vector<int> w = k; for (int j = 0; j < 4; j++) if (j != i) { vector<int> f; for (int l = 0; l < 4; l++) if (l != j) f.push_back(t[l]); Vertex &v = vertex(f[0], f[1], f[2]); for (int l = 0; l < 3; l++) if (v.p[l] == t[i]) w.push_back(v.act[l]); } add('g', w); } }
  // 5. every two planes have an edge
  if (!getenv("NOPAIRS")) {
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) { vector<int> k; for (int c = 0; c < n; c++) if (c != a && c != b) { k.push_back(vertex(a, b, c).corner); vector<int> two; for (int d = 0; d < n; d++) if (d != a && d != b && d != c) two.push_back(vertex(a, b, d).corner); add('p', two); } }
    for (int p = 0; p < n; p++) { vector<int> o; for (int e = 0; e < n; e++) if (e != p) o.push_back(e); for (int y = 1; y < 1 << (n - 2); y++) { vector<int> k; for (size_t i = 0; i < o.size(); i++) for (size_t j = i + 1; j < o.size(); j++) if ((y >> i & 1) != (y >> j & 1)) k.push_back(vertex(p, o[i], o[j]).corner); add('p', k); } }
  }
  if (getenv("FIX")) { FILE *f = fopen(getenv("FIX"), "r"); int a, b, c, d, s; while (fscanf(f, "%d %d %d %d %d", &a, &b, &c, &d, &s) == 5) add('b', {s * chi(a, b, c, d)}); fclose(f); }
  vector<int> chilist; for (size_t q = 0; q < quads.size(); q++) if (chivar[q]) chilist.push_back(chivar[q]);
  fprintf(stderr, "%c n = %d: %zu signs, group %zu, %zu variables, %zu clauses, %.1f s\n", type, n, chilist.size(), group.size(), names.size() - 1, clauses.size(), seconds());

  int weight = 0; if (getenv("DEPTH")) {
    int depth = atoi(getenv("DEPTH")); mt19937_64 rng(atoi(getenv("PATHSEED"))); vector<int> path; bool dead = false;
    while (weight < depth && !dead) {
      for (int l : path) solver.assume(l); if (solver.propagate() == 20) { dead = true; break; } vector<int> imp; solver.implied(imp); set<int> is(imp.begin(), imp.end()); bool found = false;
      for (int x : chilist) { if (is.count(x) || is.count(-x) || find(path.begin(), path.end(), x) != path.end() || find(path.begin(), path.end(), -x) != path.end()) continue; path.push_back(rng() & 1 ? x : -x); weight++; found = true; break; }
      if (!found) break;
    }
    if (dead) { printf("LEAF depth %d dead 0 s\n", weight); return 0; }
    for (int l : path) { solver.add(l); solver.add(0); }
  }
  double leafstart = seconds();
  // 6. solve; while some plane carries more or less than one disc, add clauses that forbid this for every type of arrangement
  struct Limit : CaDiCaL::Terminator { double end; chrono::steady_clock::time_point t0; bool terminate() override { return chrono::duration<double>(chrono::steady_clock::now() - t0).count() > end; } } stop; stop.end = limit; stop.t0 = start; solver.connect_terminator(&stop);
  long solutions = 0, rounds = 0, lazy = 0; int res; double shown = 0;
  for (;;) {
    res = solver.solve(); rounds++; if (res != 10) break;
    if (getenv("SHOW") && seconds() > shown + 60) { shown = seconds(); fprintf(stderr, "  %.0f s, %ld rounds, %ld lazy, %lld conflicts\n", shown, rounds, lazy, (long long)solver.get_statistic_value("conflicts")); }
    auto val = [&](int l) { return abs(l) == TRUE ? l > 0 : l > 0 ? solver.val(l) > 0 : solver.val(-l) < 0; };
    vector<char> solid(1 << n, 0); for (Mask q = 0; q <= ALL; q++) solid[q] = cellvar[q] && val(cellvar[q]);
    struct Part { bool active; int p; vector<Mask> in, around; Mask other; }; vector<Part> wrong;
    for (int p = 0; p < n; p++) {
      map<Mask, int> id; vector<Mask> f;
      for (auto &v : V) if (v.on >> p & 1) for (auto &t : v.at) if (val(t.first)) { Mask o = v.on & ~(Mask(1) << p); for (Mask z = o;; z = (z - 1) & o) { Mask q = t.second | z; if (id.insert({q, (int)f.size()}).second) f.push_back(q); if (!z) break; } }
      int m = f.size(); vector<char> far(m, 0), act(m); for (int i = 0; i < m; i++) act[i] = solid[f[i]] != solid[f[i] | Mask(1) << p];
      for (auto &u : atinf) if (u.on >> p & 1) for (auto &t : u.at) if (val(t.first)) for (int s = 0; s < 2; s++) { Mask o = u.on & ~(Mask(1) << p), b = (s ? ~t.second : t.second) & ALL & ~u.on; for (Mask z = o;; z = (z - 1) & o) { auto it = id.find(b | z); if (it != id.end()) far[it->second] = 1; if (!z) break; } }
      vector<int> comp(m, -1), todo; vector<vector<int>> parts(1);
      auto grow = [&](int c) { while (!todo.empty()) { int u = todo.back(); todo.pop_back(); for (int e = 0; e < n; e++) if (e != p) { auto it = id.find(f[u] ^ Mask(1) << e); if (it != id.end() && comp[it->second] < 0 && act[it->second] == act[u]) { comp[it->second] = c; parts[c].push_back(it->second); todo.push_back(it->second); } } } };
      for (int i = 0; i < m; i++) if (far[i]) { comp[i] = 0; parts[0].push_back(i); todo.push_back(i); } grow(0);
      for (int i = 0; i < m; i++) if (comp[i] < 0) { comp[i] = parts.size(); parts.push_back({i}); todo.push_back(i); grow(comp[i]); }
      int big = -1; for (int k = 1; k < (int)parts.size(); k++) if (act[parts[k][0]] && (big < 0 || parts[k].size() > parts[big].size())) big = k;
      for (int k = 1; k < (int)parts.size(); k++) if (k != big) { Part w; w.p = p; w.active = act[parts[k][0]]; w.other = big < 0 ? 0 : f[parts[big][0]]; set<Mask> in, nb; for (int i : parts[k]) { w.in.push_back(f[i]); in.insert(f[i]); } for (Mask q : in) for (int e = 0; e < n; e++) if (e != p && !in.count(q ^ Mask(1) << e)) nb.insert(q ^ Mask(1) << e); w.around.assign(nb.begin(), nb.end()); wrong.push_back(w); }
    }
    if (wrong.empty()) {
      solutions++; if (!getenv("QUIET")) { printf("solution %ld chi", solutions); for (size_t q = 0; q < quads.size(); q++) putchar(val(chi(quads[q][0], quads[q][1], quads[q][2], quads[q][3])) ? '+' : '-');
        set<Mask> cells; for (auto &v : V) for (auto &t : v.at) if (val(t.first)) for (Mask z = v.on;; z = (z - 1) & v.on) { if (solid[t.second | z]) cells.insert(t.second | z); if (!z) break; } printf(" cells"); for (Mask q : cells) printf(" %u", q); printf("\n"); fflush(stdout); }
      if (solutions == wanted) break; vector<int> block; for (int x : chilist) block.push_back(val(x) ? -x : x); add('x', block); continue;
    }
    for (auto &w : wrong) for (size_t i = 0; i < w.in.size() && i < 3; i++) { vector<int> k; if (w.active) { k = {-face(w.p, w.in[i]), -face(w.p, w.other)}; for (Mask q : w.around) k.push_back(face(w.p, q)); } else { k = {-hole(w.p, w.in[i])}; for (Mask q : w.around) k.push_back(hole(w.p, q)); for (Mask q : w.in) k.push_back(unbounded(w.p, q)); } add('c', k); lazy++; }
  }
  if (getenv("DEPTH")) printf("LEAF depth %d %s %.2f s\n", weight, res == 20 ? "refuted" : res == 10 ? "SOLUTION" : "open", seconds() - leafstart);
  fprintf(stderr, "%c n = %d: %s, %ld solutions, %ld rounds, %ld lazy clauses, %lld conflicts, %.1f s\n", type, n, res == 20 ? "complete" : res == 10 ? "stopped at the wanted number" : "UNKNOWN (time)", solutions, rounds, lazy, (long long)solver.get_statistic_value("conflicts"), seconds());
  if (!out.empty()) { FILE *f = fopen((out + ".cnf").c_str(), "w"); fprintf(f, "p cnf %zu %zu\n", names.size() - 1, clauses.size()); for (auto &c : clauses) { for (int x : c) fprintf(f, "%d ", x); fprintf(f, "0\n"); } fclose(f); f = fopen((out + ".names").c_str(), "w"); for (size_t i = 1; i < names.size(); i++) fprintf(f, "%zu %s\n", i, names[i].c_str()); fprintf(f, "kinds "); fwrite(kinds.data(), 1, kinds.size(), f); fprintf(f, "\n"); fclose(f); }
}
