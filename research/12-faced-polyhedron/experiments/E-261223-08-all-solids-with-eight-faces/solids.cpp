// All solids with n pairwise adjacent faces whose planes form a given simple arrangement; one formula per arrangement (README.md says why every solid gives a solution).
// usage: solids FILE FIRST LAST   (FILE: one line of signs per arrangement, from arrangements.cpp)   prints one line per solid and a summary; SHOW=1 with the cells
// Variables: colour of every cell (solid or empty), side of the plane at infinity at every corner of the arrangement, side of the solid at every face plane, corners of the solid.
#include "cadical.hpp"
#include "arrangements.hpp"
#include <chrono>
static bool allowed(int m) {
  auto connected = [](int s) { if (!s) return true; int seen = s & -s; for (;;) { int next = seen; for (int i = 0; i < 8; i++) if (seen >> i & 1) for (int k = 0; k < 3; k++) if (s >> (i ^ 1 << k) & 1) next |= 1 << (i ^ 1 << k); if (next == seen) return seen == s; seen = next; } };
  if (!connected(m) || !connected(255 ^ m)) return false;
  for (int k = 0; k < 3; k++) {
    int u = 1 << (k + 1) % 3, w = 1 << (k + 2) % 3, z = 1 << k; int q[4] = {0, u, w, u | w}; bool act[4];
    for (int i = 0; i < 4; i++) act[i] = (m >> q[i] & 1) != (m >> (q[i] | z) & 1);
    if (act[0] == act[3] && act[1] == act[2] && act[0] != act[1]) return false;
    for (int s = 0; s < 2; s++) { bool c[4]; for (int i = 0; i < 4; i++) c[i] = m >> (q[i] | (s ? z : 0)) & 1; if (c[0] == c[3] && c[1] == c[2] && c[0] != c[1]) return false; }
  }
  return true;
}
static vector<array<int, 2>> localclauses() {
  vector<char> bad(256); for (int m = 0; m < 256; m++) bad[m] = !allowed(m);
  vector<array<int, 2>> imp, out;
  for (int mask = 1; mask < 256; mask++) for (int v = mask;; v = (v - 1) & mask) { bool all = true; for (int m = 0; m < 256 && all; m++) if ((m & mask) == v && !bad[m]) all = false; if (all) imp.push_back({mask, v}); if (!v) break; }
  vector<char> left = bad;
  for (;;) { int best = 0; array<int, 2> b{}; for (auto &p : imp) { int c = 0; for (int m = 0; m < 256; m++) if (left[m] && (m & p[0]) == p[1]) c++; if (c > best || (c == best && c && __builtin_popcount(p[0]) < __builtin_popcount(b[0]))) { best = c; b = p; } }
    if (!best) return out; out.push_back(b); for (int m = 0; m < 256; m++) if ((m & b[0]) == b[1]) left[m] = 0; }
}
static vector<array<int, 2>> realclauses() {             // pictures without a corner of the solid: some plane carries nothing
  vector<char> bad(256), fre(256); for (int m = 0; m < 256; m++) { fre[m] = !allowed(m); bool all = true; for (int k = 0; k < 3; k++) { bool act = false; for (int o = 0; o < 8; o++) if ((m >> o & 1) != (m >> (o ^ 1 << k) & 1)) act = true; if (!act) all = false; } bad[m] = !fre[m] && !all; }
  vector<array<int, 2>> imp, out;
  for (int mask = 1; mask < 256; mask++) for (int v = mask;; v = (v - 1) & mask) { bool all = true; for (int m = 0; m < 256 && all; m++) if ((m & mask) == v && !bad[m] && !fre[m]) all = false; if (all) imp.push_back({mask, v}); if (!v) break; }
  vector<char> left = bad;
  for (;;) { int best = 0; array<int, 2> b{}; for (auto &p : imp) { int c = 0; for (int m = 0; m < 256; m++) if (left[m] && (m & p[0]) == p[1]) c++; if (c > best || (c == best && c && __builtin_popcount(p[0]) < __builtin_popcount(b[0]))) { best = c; b = p; } }
    if (!best) return out; out.push_back(b); for (int m = 0; m < 256; m++) if ((m & b[0]) == b[1]) left[m] = 0; }
}
struct Solution { vector<char> solid; vector<array<int, 3>> corners; };
struct Stats { long rounds = 0, conflicts = 0; };
template <class F> static long solve(const OM &M, const Cells &C, long most, F found, Stats &st) {
  static const auto local = localclauses(); int n = M.n, m = C.count, next = m; CaDiCaL::Solver s; s.set("quiet", 1);
  auto add = [&](const vector<int> &c) { for (int x : c) s.add(x); s.add(0); };
  struct V { int p[3]; int cell[8]; }; vector<V> vs;
  for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) {
    V v; v.p[0] = a; v.p[1] = b; v.p[2] = c; int q = 0; for (int d = 0; d < n; d++) if (d != a && d != b && d != c && M.chi[a][b][c][d] > 0) q |= 1 << d;
    for (int o = 0; o < 8; o++) v.cell[o] = C.at(q | (o & 1) << a | (o >> 1 & 1) << b | (o >> 2) << c); vs.push_back(v);
    for (auto &k : local) { vector<int> cl; for (int o = 0; o < 8; o++) if (k[0] >> o & 1) cl.push_back(k[1] >> o & 1 ? -(v.cell[o] + 1) : v.cell[o] + 1); add(cl); }
  }
  for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) {
    set<array<int, 4>> seen; vector<int> some;
    for (auto &v : vs) { int ia = -1, ib = -1; for (int i = 0; i < 3; i++) { if (v.p[i] == a) ia = i; if (v.p[i] == b) ib = i; } if (ia < 0 || ib < 0) continue; int ic = 3 - ia - ib;
      for (int z = 0; z < 2; z++) { array<int, 4> f; for (int q = 0; q < 4; q++) f[q] = v.cell[(q & 1) << ia | (q >> 1) << ib | z << ic]; sort(f.begin(), f.end()); if (!seen.insert(f).second) continue;
        int r = ++next; some.push_back(r); for (int y = 0; y < 16; y++) if (__builtin_popcount(y) % 2 == 0) { vector<int> k = {-r}; for (int q = 0; q < 4; q++) k.push_back(y >> q & 1 ? -(f[q] + 1) : f[q] + 1); add(k); } } }
    add(some);
  }
  // corners: real[t] implies a corner of the solid at t.  Every two planes have two corners on their line, so one outside any third plane; the corners of one face visit all other planes, so every split of them is crossed
  { static const auto notreal = realclauses(); vector<int> real; map<array<int, 3>, int> id; for (auto &v : vs) { id[{v.p[0], v.p[1], v.p[2]}] = real.size(); int r = ++next; real.push_back(r); for (auto &k : notreal) { vector<int> cl = {-r}; for (int o = 0; o < 8; o++) if (k[0] >> o & 1) cl.push_back(k[1] >> o & 1 ? -(v.cell[o] + 1) : v.cell[o] + 1); add(cl); } }
    auto at = [&](int a, int b, int c) { array<int, 3> t = {a, b, c}; sort(t.begin(), t.end()); return real[id[t]]; };
    for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = 0; c < n; c++) if (c != a && c != b) { vector<int> k; for (int d = 0; d < n; d++) if (d != a && d != b && d != c) k.push_back(at(a, b, d)); add(k); }
    for (int p = 0; p < n; p++) { vector<int> o; for (int e = 0; e < n; e++) if (e != p) o.push_back(e); for (int y = 1; y < 1 << (n - 2); y++) { vector<int> k; for (size_t i = 0; i < o.size(); i++) for (size_t j = i + 1; j < o.size(); j++) if ((y >> i & 1) != (y >> j & 1)) k.push_back(at(p, o[i], o[j])); add(k); } } }
  // the plane at infinity misses the solid: h[t] its side at the corner t, up[p] the side of the solid at the plane p, turn[i] = the listed sign vector of the solid cell i is the one seen from the finite part
  { vector<int> h, up, turn; map<array<int, 3>, int> id; for (auto &v : vs) { id[{v.p[0], v.p[1], v.p[2]}] = h.size(); h.push_back(++next); } for (int p = 0; p < n; p++) up.push_back(++next); for (int i = 0; i < m; i++) turn.push_back(++next);
    add({h[0]});
    for (size_t t = 0; t < vs.size(); t++) { auto &v = vs[t]; int q = 0; for (int d = 0; d < n; d++) if (d != v.p[0] && d != v.p[1] && d != v.p[2] && M.chi[v.p[0]][v.p[1]][v.p[2]][d] > 0) q |= 1 << d;
      for (int o = 0; o < 8; o++) { int z = q | (o & 1) << v.p[0] | (o >> 1 & 1) << v.p[1] | (o >> 2) << v.p[2], i = v.cell[o], a = C.rep[i] == z ? 1 : -1; add({-(i + 1), -turn[i], a * h[t]}); add({-(i + 1), turn[i], -a * h[t]}); } }
    for (int i = 0; i < m; i++) for (int p = 0; p < n; p++) { int j = C.at(C.rep[i] ^ 1 << p); if (j < 0) continue; int a = C.rep[i] >> p & 1 ? 1 : -1;      // solid cell i on the wrong side of p: the neighbour is solid too
      add({-(i + 1), j + 1, -turn[i], a * up[p]}); add({-(i + 1), j + 1, turn[i], -a * up[p]}); }
    for (int x = 0; x < n; x++) for (int y = x + 1; y < n; y++) { vector<int> r; for (int c = 0; c < n; c++) if (c != x && c != y) r.push_back(c);
      auto side = [&](int c) { array<int, 3> t = {x, y, c}; int inv = (x > c) + (y > c); sort(t.begin(), t.end()); return (inv & 1 ? -1 : 1) * h[id[t]]; };
      for (size_t a = 0; a < r.size(); a++) for (size_t b = a + 1; b < r.size(); b++) for (size_t c = b + 1; c < r.size(); c++) {      // three-term relation on the line of x and y
        int A = M.chi[x][y][r[a]][r[b]], B = -M.chi[x][y][r[a]][r[c]], D = M.chi[x][y][r[b]][r[c]]; int l1 = A * side(r[c]), l2 = B * side(r[b]), l3 = D * side(r[a]); add({l1, l2, l3}); add({-l1, -l2, -l3}); } }
  }
  // regions of every plane: pairs of cells
  struct R { int i, j; vector<int> nb; int var = 0; }; vector<vector<R>> reg(n); vector<vector<int>> idx(n, vector<int>(m, -1));
  for (int p = 0; p < n; p++) { for (int i = 0; i < m; i++) { int j = C.at(C.rep[i] ^ 1 << p); if (j > i) { idx[p][i] = idx[p][j] = reg[p].size(); reg[p].push_back({i, j, {}, 0}); } }
    for (auto &r : reg[p]) for (int e = 0; e < n; e++) if (e != p) { int x = C.at(C.rep[r.i] ^ 1 << e), y = C.at(C.rep[r.j] ^ 1 << e); if (x >= 0 && y >= 0 && idx[p][x] >= 0 && idx[p][x] == idx[p][y]) r.nb.push_back(idx[p][x]); } }
  auto active = [&](R &r) { if (!r.var) { int x = r.var = ++next, a = r.i + 1, b = r.j + 1; add({-x, a, b}); add({-x, -a, -b}); add({x, -a, b}); add({x, a, -b}); } return r.var; };
  long count = 0;
  for (;;) {
    int res = s.solve(); st.rounds++; if (res != 10) break;
    vector<char> sol(m); for (int i = 0; i < m; i++) sol[i] = s.val(i + 1) > 0;
    vector<vector<int>> cuts;
    for (int p = 0; p < n; p++) {
      auto &g = reg[p]; int k = g.size(); vector<int> comp(k, -1); vector<vector<int>> parts; vector<char> act(k); for (int i = 0; i < k; i++) act[i] = sol[g[i].i] != sol[g[i].j];
      for (int i = 0; i < k; i++) if (comp[i] < 0) { parts.push_back({i}); comp[i] = parts.size() - 1; for (size_t h = 0; h < parts.back().size(); h++) for (int j : g[parts.back()[h]].nb) if (comp[j] < 0 && act[j] == act[i]) { comp[j] = comp[i]; parts.back().push_back(j); } }
      for (int c = 0; c < 2; c++) { int big = -1; for (size_t x = 0; x < parts.size(); x++) if (act[parts[x][0]] == c && (big < 0 || parts[x].size() > parts[big].size())) big = x;
        for (size_t x = 0; x < parts.size(); x++) if (act[parts[x][0]] == c && (int)x != big) { set<int> around; for (int i : parts[x]) for (int j : g[i].nb) if (comp[j] != (int)x) around.insert(j);
          int z = c ? 1 : -1; vector<int> k = {-z * active(g[parts[x][0]]), -z * active(g[parts[big][0]])}; for (int j : around) k.push_back(z * active(g[j])); cuts.push_back(k); } }
      if (parts.size() == 2) {                      // one face region and one rest: the face must be the disc, chi = regions - inner edges + inner corners = 1
        int Fa = 0, E = 0, W = 0; for (int i = 0; i < k; i++) if (act[i]) { Fa++; for (int j : g[i].nb) E += act[j]; } E /= 2;
        for (auto &v : vs) { int ip = -1; for (int i = 0; i < 3; i++) if (v.p[i] == p) ip = i; if (ip < 0) continue; int u = 1 << (ip + 1) % 3, w = 1 << (ip + 2) % 3; bool all = true; for (int q : {0, u, w, u | w}) if (!act[idx[p][v.cell[q]]]) all = false; W += all; }
        if (Fa - E + W != 1) { vector<int> c; for (int i = 0; i < k; i++) if (act[i]) c.push_back(-active(g[i])); cuts.push_back(c); }
      }
    }
    if (cuts.empty()) {
      Solution S; S.solid = sol; for (auto &v : vs) { int c = 0; for (int o = 0; o < 8; o++) c += sol[v.cell[o]]; if (c & 1) S.corners.push_back({v.p[0], v.p[1], v.p[2]}); }
      count++; found(S); if (count == most) break; vector<int> b; for (int i = 0; i < m; i++) b.push_back(sol[i] ? -(i + 1) : i + 1); cuts.push_back(b);
    }
    for (auto &c : cuts) add(c);
  }
  st.conflicts += s.get_statistic_value("conflicts"); return count;
}
static u64 mapkey(int n, const vector<array<int, 3>> &T) {
  vector<vector<int>> A(n, vector<int>(n)); for (auto &t : T) for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) if (i != j) A[t[i]][t[j]]++;
  vector<u64> c(n, 1); for (int r = 0; r < 4; r++) { vector<u64> d(n); for (int i = 0; i < n; i++) { u64 h = 0; for (int j = 0; j < n; j++) if (j != i) h += mix(c[j] * 31 + A[i][j]); for (auto &t : T) for (int k = 0; k < 3; k++) if (t[k] == i) h += mix(c[t[(k + 1) % 3]] + c[t[(k + 2) % 3]] + mix(c[t[(k + 1) % 3]] ^ c[t[(k + 2) % 3]]) + 5); d[i] = mix(c[i] + 3 * h); } c = d; }
  u64 h = 0; for (auto &t : T) h += mix(c[t[0]] + c[t[1]] + c[t[2]] + mix(c[t[0]]) * mix(c[t[1]]) * mix(c[t[2]])); return h;
}
// can this side of the surface be finite, that is, is there one more (pseudo)plane that misses all its cells?
static bool finite(const OM &M, const Cells &C, const vector<char> &solid) {
  int n = M.n, m = C.count, ALL = (1 << n) - 1; vector<int> lift(m, -1), todo; int start = -1; for (int i = 0; i < m; i++) if (solid[i]) { start = i; break; } if (start < 0) return false;
  lift[start] = C.rep[start]; todo.push_back(start);
  while (!todo.empty()) { int i = todo.back(); todo.pop_back(); for (int e = 0; e < n; e++) { int j = C.at(C.rep[i] ^ 1 << e); if (j < 0 || !solid[j]) continue; int q = lift[i] ^ 1 << e; if (lift[j] < 0) { lift[j] = q; todo.push_back(j); } else if (lift[j] != q) return false; } }
  for (int i = 0; i < m; i++) if (solid[i] && lift[i] < 0) return false;
  (void)ALL; Extender E(M); vector<pair<int, int>> given;
  for (size_t t = 0; t < E.tri.size(); t++) { auto [a, b, c] = E.tri[t]; int q = 0; for (int d = 0; d < n; d++) if (d != a && d != b && d != c && M.chi[a][b][c][d] > 0) q |= 1 << d; int want = 0;
    for (int o = 0; o < 8; o++) { int z = q | (o & 1) << a | (o >> 1 & 1) << b | (o >> 2) << c, i = C.at(z); if (solid[i]) { int s = lift[i] == z ? 1 : -1; if (want && want != s) return false; want = s; } }
    if (want) given.push_back({(int)t, want}); }
  return E.possible(given);
}
int main(int argc, char **argv) {
  FILE *f = fopen(argv[1], "r"); static char line[4096]; long first = argc > 2 ? atol(argv[2]) : 0, last = argc > 3 ? atol(argv[3]) : 1L << 60, most = getenv("MOST") ? atol(getenv("MOST")) : 0, k = 0, with = 0, total = 0, fin = 0, done = 0; Stats st; auto t0 = chrono::steady_clock::now(); map<u64, array<long, 3>> maps;
  while (fgets(line, sizeof line, f)) { long me = k++; if (me < first || me >= last) continue; int len = strcspn(line, "\n"), n = 4; while (n * (n - 1) * (n - 2) * (n - 3) / 24 < len) n++;
    OM M; M.n = n; memset(M.chi, 0, sizeof M.chi); int i = 0; for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) for (int d = c + 1; d < n; d++) M.set(a, b, c, d, line[i++] == '+' ? 1 : -1);
    Cells C; C.make(M); done++;
    long r = solve(M, C, most, [&](const Solution &S) { bool ok = finite(M, C, S.solid); u64 key = mapkey(n, S.corners); auto &z = maps[key]; z[0]++; z[1] += ok; z[2] = S.corners.size(); fin += ok;
      printf("arrangement %ld corners %zu map %016llx infinity %s", me, S.corners.size(), (unsigned long long)key, ok ? "confirmed" : "NOT CONFIRMED"); if (getenv("SHOW")) { printf(" cells "); for (int i = 0; i < C.count; i++) if (S.solid[i]) printf("%d,", C.rep[i]); printf(" signs %.*s", len, line); } printf("\n"); }, st);
    total += r; with += r > 0; if (getenv("EACH")) { static long c0 = 0; static auto t1 = t0; auto t2 = chrono::steady_clock::now(); printf("%ld: %ld conflicts, %.1f ms\n", me, st.conflicts - c0, 1000 * chrono::duration<double>(t2 - t1).count()); c0 = st.conflicts; t1 = t2; fflush(stdout); } }
  double t = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
  printf("%ld arrangements: %ld with a solid, %ld solids, infinity confirmed for %ld | %.1f rounds, %.1f conflicts, %.2f ms for one arrangement\n", done, with, total, fin, double(st.rounds) / done, double(st.conflicts) / done, 1000 * t / done);
  for (auto &[key, z] : maps) printf("  map %016llx: %ld corners, %ld solids\n", (unsigned long long)key, z[2], z[0]);
}
