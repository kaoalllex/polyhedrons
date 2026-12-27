// onemap CNF NAMES N SECONDS SEED MODE OUT      the formula of onemap.py; maps in which a face has several rings are refused, until a map with one ring on every face is found (s SAT, written to OUT) or none is left (UNSAT)
// NAMES: lines "variable a b c d" for the edges; MODE: 0 default, 1 sat, 2 unsat
#include <cadical.hpp>
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std; typedef array<int, 4> E4;
struct Clock : CaDiCaL::Terminator { chrono::steady_clock::time_point end; bool terminate() override { return chrono::steady_clock::now() > end; } };
int main(int, char **a) { const int n = atoi(a[3]); const double sec = atof(a[4]); auto t0 = chrono::steady_clock::now(); auto now = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }; CaDiCaL::Solver S; const int mode = atoi(a[6]); if (mode == 1) S.configure("sat"); if (mode == 2) S.configure("unsat"); S.set("seed", atoi(a[5])); int vars; const char *err = S.read_dimacs(a[1], vars, 0); if (err) { puts(err); return 1; } Clock T; T.end = t0 + chrono::milliseconds(long(1000 * sec)); S.connect_terminator(&T);
  auto g = [&](int x) { return x < n / 2 * 2 ? x ^ 1 : x; }; auto mirror = [&](const E4 &e) { E4 m = {g(e[0]), g(e[1]), g(e[2]), g(e[3])}; return m[0] < m[1] ? m : E4{m[1], m[0], m[3], m[2]}; }; vector<pair<int, E4>> ed; map<E4, int> id; { ifstream f(a[2]); int z; E4 e; while (f >> z >> e[0] >> e[1] >> e[2] >> e[3]) ed.push_back({z, e}), id[e] = z, id[mirror(e)] = z; }
  long models = 0; int r; while ((r = S.solve()) == 10) { models++; map<array<int, 3>, E4> after; vector<vector<E4>> at(n); for (auto &[z, e0] : ed) if (S.val(z) > 0) for (const E4 &e : set<E4>{e0, mirror(e0)}) { auto [x, y, c, d] = e; after[{x, c, y}] = e; after[{y, d, x}] = e; at[x].push_back(e); at[y].push_back(e); }
    vector<vector<int>> cl, L(n); for (int x = 0; x < n; x++) { set<E4> left(at[x].begin(), at[x].end()); vector<vector<E4>> rings; while (!left.empty()) { E4 e = *left.begin(); const E4 s = e; vector<E4> ring; vector<int> list; do { left.erase(e); ring.push_back(e); const int y = e[0] == x ? e[1] : e[0], nx = e[0] == x ? e[3] : e[2]; list.push_back(y); e = after.at({x, y, nx}); } while (e != s); rings.push_back(ring); L[x] = list; }
      if (rings.size() > 1) { vector<int> all; for (auto &ring : rings) { set<int> nb; vector<int> c; for (auto &e : ring) nb.insert(e[0] == x ? e[1] : e[0]), c.push_back(-id.at(e)); if (g(x) == x) for (int y : set<int>(nb)) nb.insert(g(y)); all.insert(all.end(), c.begin(), c.end()); if ((int)nb.size() < n - 1) cl.push_back(c); } cl.push_back(all); } }
    if (cl.empty()) { int m = 0; for (auto &l : L) m += l.size(); printf("%s: SAT, %d edges, %ld models, %.0f s\n", a[1], m / 2, models, now()); FILE *o = fopen(a[7], "a"); fprintf(o, "# one formula %s\n%d\n", a[1], n); for (int x = 0; x < n; x++) fprintf(o, "%d ", g(x)); fprintf(o, "\n"); for (auto &l : L) { fprintf(o, "%zu", l.size()); for (int y : l) fprintf(o, " %d", y); fprintf(o, "\n"); } fclose(o); return 0; }
    for (auto &c : cl) { sort(c.begin(), c.end()); c.erase(unique(c.begin(), c.end()), c.end()); for (int l : c) S.add(l); S.add(0); } }
  printf("%s: %s after %ld models with torn faces, %lld conflicts, %.0f s\n", a[1], r == 20 ? "UNSAT" : "open", models, (long long)S.get_statistic_value("conflicts"), now()); }
