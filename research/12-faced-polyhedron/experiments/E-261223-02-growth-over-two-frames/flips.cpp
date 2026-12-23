// Harmless flips: where a simplex of the arrangement has a plane that carries nothing of the solid at its corners, this plane is moved across the opposite point; the solid stays the same.  The plane at infinity may move too
// (across a point at which nothing is solid; NOINFINITY=1: it may not).  Guided search for an arrangement in which two quadruples of planes without a common plane are frames.  Signs only: the new arrangement need not be realizable.
// usage: flips LIMIT < solid       n, number of signs, lines "a b c d s" (a < b < c < d <= n, n = infinity), number of cells, cells (masks of the planes on whose positive side they lie)
// output: a line of text, then the signs of the arrangement found
#include <algorithm>
#include <array>
#include <bitset>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <queue>
#include <set>
#include <unordered_map>
#include <vector>
using namespace std;
typedef bitset<1820> Bits; static int n, INF, id[17][17][17][17]; static vector<array<int, 4>> quads;
struct State { Bits x; vector<uint32_t> cells; int depth; };
static int chi(const Bits &x, int a, int b, int c, int d) { int t[4] = {a, b, c, d}, s = 1; for (int i = 0; i < 4; i++) for (int j = 0; j < 3 - i; j++) if (t[j] > t[j + 1]) { swap(t[j], t[j + 1]); s = -s; } return x[id[t[0]][t[1]][t[2]][t[3]]] ? s : -s; }
static int side(const Bits &x, int a, int b, int c, int e) { return chi(x, a, b, c, e) * chi(x, a, b, c, INF); }
static vector<int> frames(const Bits &x) { vector<int> r; for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) for (int d = c + 1; d < n; d++) { int w[5] = {a, b, c, d, INF}, first = -1; bool ok = true;
      for (int e = 0; e < n && ok; e++) if (e != a && e != b && e != c && e != d) { int v = 0; for (int i = 0; i < 5; i++) for (int j = i + 1; j < 5; j++) for (int k = j + 1; k < 5; k++) v = 2 * v + (chi(x, e, w[i], w[j], w[k]) > 0); v = min(v, 1023 ^ v); if (first < 0) first = v; ok = v == first; } if (ok) r.push_back(1 << a | 1 << b | 1 << c | 1 << d); } return r; }
static int cost(const Bits &x) { static vector<pair<int, int>> r; r.clear(); for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) for (int d = c + 1; d < n; d++) { int w[5] = {a, b, c, d, INF}; int v[17], m = 0;
      for (int e = 0; e < n; e++) if (e != a && e != b && e != c && e != d) { int y = 0; for (int i = 0; i < 5; i++) for (int j = i + 1; j < 5; j++) for (int k = j + 1; k < 5; k++) y = 2 * y + (chi(x, e, w[i], w[j], w[k]) > 0); v[m++] = min(y, 1023 ^ y); }
      int best = 0; for (int i = 0; i < m; i++) { int z = 0; for (int j = 0; j < m; j++) z += v[i] == v[j]; best = max(best, z); } r.push_back({m - best, 1 << a | 1 << b | 1 << c | 1 << d}); }
  sort(r.begin(), r.end()); int best = 99; for (size_t i = 0; i < r.size() && r[i].first < best; i++) for (size_t j = i + 1; j < r.size() && r[i].first + r[j].first < best; j++) if (!(r[i].second & r[j].second)) best = r[i].first + r[j].first; return best; }
static bool two(const vector<int> &f, int &p, int &q) { for (int a : f) for (int b : f) if (!(a & b)) { p = a; q = b; return true; } return false; }
int main(int argc, char **argv) {
  size_t limit = atol(argv[1]); int m; if (scanf("%d %d", &n, &m) != 2) return 1; INF = n; for (int a = 0; a <= n; a++) for (int b = a + 1; b <= n; b++) for (int c = b + 1; c <= n; c++) for (int d = c + 1; d <= n; d++) { id[a][b][c][d] = quads.size(); quads.push_back({a, b, c, d}); }
  State s; s.depth = 0; for (int i = 0; i < m; i++) { int a, b, c, d, v; if (scanf("%d %d %d %d %d", &a, &b, &c, &d, &v) != 5) return 1; s.x[id[a][b][c][d]] = v > 0; } int k; if (scanf("%d", &k) != 1) return 1; for (int i = 0; i < k; i++) { uint32_t v; if (scanf("%u", &v) != 1) return 1; s.cells.push_back(v); } sort(s.cells.begin(), s.cells.end());
  auto later = [](const pair<int, State> &a, const pair<int, State> &b) { return a.first > b.first; }; priority_queue<pair<int, State>, vector<pair<int, State>>, decltype(later)> todo(later); int low = cost(s.x), start = low; todo.push({low * 100, s}); bool infinity = !getenv("NOINFINITY"); unordered_map<Bits, int> seen; seen[s.x] = 0; size_t done = 0; int p, q, degree0 = -1;
  while (!todo.empty()) {
    State u = todo.top().second; todo.pop(); done++; auto f = frames(u.x); if (two(f, p, q)) { printf("two frames after %d flips, start %d, %zu states seen, frames %zu, masks %d %d, first arrangement has %d harmless flips\n", u.depth, start, seen.size(), f.size(), p, q, degree0); for (size_t i = 0; i < quads.size(); i++) putchar(u.x[i] ? '+' : '-'); printf("\n"); return 0; }
    if (seen.size() > limit) continue; int degree = 0; auto solid = [&](uint32_t c) { return binary_search(u.cells.begin(), u.cells.end(), c); };
    for (auto &t : quads) { if (t[3] == INF) { if (!infinity) continue; int first = 0; bool ok = true; for (int e = 0; e < n && ok; e++) if (e != t[0] && e != t[1] && e != t[2]) { int l[4], y = 0; for (int i = 0; i < 4; i++) { int v[4] = {t[0], t[1], t[2], t[3]}; v[i] = e; l[i] = chi(u.x, v[0], v[1], v[2], v[3]); } for (int i = 1; i < 4; i++) y = 2 * y + (l[i] == l[0]); if (!first) first = y + 1; ok = first == y + 1; }
        if (!ok) continue; uint32_t m = 0; for (int e = 0; e < n; e++) if (e != t[0] && e != t[1] && e != t[2] && side(u.x, t[0], t[1], t[2], e) > 0) m |= 1u << e; for (int o = 0; o < 8 && ok; o++) ok = !solid(m | (o & 1) << t[0] | (o >> 1 & 1) << t[1] | (o >> 2 & 1) << t[2]); if (!ok) continue;
        degree++; State w = u; int l = id[t[0]][t[1]][t[2]][t[3]]; w.x[l] = !w.x[l]; if (seen.count(w.x)) continue; w.depth = u.depth + 1; seen[w.x] = w.depth; int z = cost(w.x); low = min(low, z); todo.push({z * 100 + w.depth, w}); continue; }
      uint32_t common = 0, own = 0, bits = 0; bool simplex = true; for (int i = 0; i < 4; i++) bits |= 1u << t[i];
      for (int e = 0; e < n && simplex; e++) if (!(bits >> e & 1)) { int v = 0; for (int i = 0; i < 4; i++) v += side(u.x, t[(i + 1) % 4], t[(i + 2) % 4], t[(i + 3) % 4], e); if (v == 4) common |= 1u << e; else if (v != -4) simplex = false; }
      if (!simplex) continue; for (int i = 0; i < 4; i++) if (side(u.x, t[(i + 1) % 4], t[(i + 2) % 4], t[(i + 3) % 4], t[i]) > 0) own |= 1u << t[i];
      int quiet = -1; for (int i = 0; i < 4 && quiet < 0; i++) { bool ok = true; for (uint32_t z = bits ^ 1u << t[i];; z = (z - 1) & (bits ^ 1u << t[i])) { uint32_t c = common | z, o = own & ~(1u << t[i]); if (z != (bits & ~(1u << t[i]) & ~o)) if (solid(c) != solid(c | 1u << t[i])) ok = false; if (!z) break; } if (ok) quiet = t[i]; }
      if (quiet < 0) continue; degree++; State w; w.x = u.x; int l = id[t[0]][t[1]][t[2]][t[3]]; w.x[l] = !w.x[l]; if (seen.count(w.x)) continue; w.depth = u.depth + 1; seen[w.x] = w.depth;
      uint32_t old = common | own, fresh = common | (bits & ~own); bool state = solid(fresh ^ 1u << quiet); w.cells = u.cells; auto it = lower_bound(w.cells.begin(), w.cells.end(), old); if (it != w.cells.end() && *it == old) w.cells.erase(it); if (state) w.cells.insert(lower_bound(w.cells.begin(), w.cells.end(), fresh), fresh); int z = cost(w.x); low = min(low, z); todo.push({z * 100 + w.depth, w}); }
    if (degree0 < 0) degree0 = degree;
  }
  printf("no two frames, planes that do not fit %d, best %d, %zu states%s, first arrangement has %d harmless flips\n", start, low, seen.size(), seen.size() > limit ? " (limit)" : " (all)", degree0);
}
