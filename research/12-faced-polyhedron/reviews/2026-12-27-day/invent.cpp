// invent CNF NAMES N MAPS KEEP CONFLICTS SECONDS SEED OUT      take a face map with missing pairs, keep the outlines of KEEP orbits of faces, let the solver invent the rest (map and signs) so that every two faces touch
// MAPS: blocks "# missing m ..", n, the half-turn (2k <-> 2k+1), outlines.   env MAXM: only maps with at most so many missing orbits; WITHX=1: the kept face is always among the kept outlines; NOSYM=1: a formula without the half-turn, KEEP counts faces
#include <cadical.hpp>
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <map>
#include <random>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std; typedef array<int, 4> E4;
int main(int, char **a) { const int n = atoi(a[3]), keep = atoi(a[5]), lim = atoi(a[6]); const double sec = atof(a[7]); mt19937 R(atoi(a[8])); auto t0 = chrono::steady_clock::now(); auto now = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }; CaDiCaL::Solver S; S.set("quiet", 1); int vars; const char *err = S.read_dimacs(a[1], vars, 0); if (err) { puts(err); return 1; }
  const bool sym = !getenv("NOSYM"); auto g = [&](int x) { return sym && x < n / 2 * 2 ? x ^ 1 : x; }; auto mirror = [&](const E4 &e) { E4 m = {g(e[0]), g(e[1]), g(e[2]), g(e[3])}; return m[0] < m[1] ? m : E4{m[1], m[0], m[3], m[2]}; }; vector<pair<int, E4>> ed; map<E4, int> id; { ifstream f(a[2]); int z; E4 e; while (f >> z >> e[0] >> e[1] >> e[2] >> e[3]) ed.push_back({z, e}), id[e] = z, id[mirror(e)] = z; }
  const int maxm = getenv("MAXM") ? atoi(getenv("MAXM")) : 99, withx = getenv("WITHX") ? atoi(getenv("WITHX")) : 0; vector<pair<int, set<int>>> maps; { ifstream f(a[4]); string l; int m = 0; while (getline(f, l)) { if (l[0] == '#') { size_t p = l.find("missing "); m = p == string::npos ? 0 : atoi(l.c_str() + p + 8); continue; } if (l.empty()) continue; int k = stoi(l); getline(f, l); vector<vector<int>> L(k); for (auto &r : L) { getline(f, l); stringstream s(l); int c, x; s >> c; while (s >> x) r.push_back(x); } if (k != n || m > maxm) continue; set<int> E; bool ok = true; for (int x = 0; x < n; x++) for (int i = 0, c = L[x].size(); i < c; i++) if (x < L[x][i]) { auto it = id.find({x, L[x][i], L[x][(i + c - 1) % c], L[x][(i + 1) % c]}); if (it == id.end()) ok = false; else E.insert(it->second); } if (ok) maps.push_back({m, E}); } }
  const int orb = sym ? (n + 1) / 2 : n, two = sym ? 2 : 1; printf("%zu maps, %d orbits of faces\n", maps.size(), orb); long sat = 0, unsat = 0, open = 0, torn = 0; double tu = 0, tk = 0; set<vector<int>> found; map<vector<int>, int> tried; double first = -1;
  while (now() < sec) { const int m = R() % maps.size(); vector<int> o(orb); for (int i = 0; i < orb; i++) o[i] = i; shuffle(o.begin(), o.end(), R); if (withx) { auto it = find(o.begin(), o.end(), orb - 1); swap(*it, o[0]); } o.resize(keep); sort(o.begin(), o.end()); vector<int> key = o; key.push_back(m); if (tried[key]++) continue; vector<char> in(orb); for (int x : o) in[x] = 1; vector<int> ass; for (auto &[z, e] : ed) if (in[e[0] / two] || in[e[1] / two]) ass.push_back(maps[m].second.count(z) ? z : -z); const double b = now(); int r;
    while (true) { for (int z : ass) S.assume(z); S.limit("conflicts", lim); r = S.solve(); if (r != 10) break; map<array<int, 3>, E4> after; vector<vector<E4>> at(n); for (auto &[z, e0] : ed) if (S.val(z) > 0) for (const E4 &e : set<E4>{e0, mirror(e0)}) { auto [x, y, c, d] = e; after[{x, c, y}] = e; after[{y, d, x}] = e; at[x].push_back(e); at[y].push_back(e); }
      vector<vector<int>> cl, L(n); for (int x = 0; x < n; x++) { set<E4> left(at[x].begin(), at[x].end()); vector<vector<E4>> rings; while (!left.empty()) { E4 e = *left.begin(); const E4 s = e; vector<E4> ring; vector<int> list; do { left.erase(e); ring.push_back(e); const int y = e[0] == x ? e[1] : e[0], nx = e[0] == x ? e[3] : e[2]; list.push_back(y); e = after.at({x, y, nx}); } while (e != s); rings.push_back(ring); L[x] = list; }
        if (rings.size() > 1) { vector<int> all; for (auto &ring : rings) { set<int> nb; vector<int> c; for (auto &e : ring) nb.insert(e[0] == x ? e[1] : e[0]), c.push_back(-id.at(e)); if (g(x) == x) for (int y : set<int>(nb)) nb.insert(g(y)); all.insert(all.end(), c.begin(), c.end()); if ((int)nb.size() < n - 1) cl.push_back(c); } cl.push_back(all); } }
      if (cl.empty()) { sat++; if (first < 0) first = now(); vector<int> E; for (auto &[z, e] : ed) if (S.val(z) > 0) E.push_back(z); int c = 0; for (auto &l : L) c += l.size(); if (found.insert(E).second) { FILE *f = fopen(a[9], "a"); fprintf(f, "# missing 0 edges %d from %d keep", c / 2, maps[m].first); for (int x : o) fprintf(f, " %d", x); fprintf(f, "\n%d\n", n); for (int x = 0; x < n; x++) fprintf(f, "%d ", g(x)); fprintf(f, "\n"); for (auto &l : L) { fprintf(f, "%zu", l.size()); for (int y : l) fprintf(f, " %d", y); fprintf(f, "\n"); } fclose(f); printf("%.0f s: SAT %d edges, from a map with %d missing orbits\n", now(), c / 2, maps[m].first); fflush(stdout); } break; }
      torn++; for (auto &c : cl) { sort(c.begin(), c.end()); c.erase(unique(c.begin(), c.end()), c.end()); for (int l : c) S.add(l); S.add(0); } }
    const double d = now() - b; if (r == 20) unsat++, tu += d; else if (r != 10) open++, tk += d; }
  printf("keep %d of %d orbits: %.0f s, %ld SAT (%zu different, first %.0f s), %ld UNSAT (%.2f s each), %ld open (%.2f s each), %ld torn\n", keep, orb, now(), sat, found.size(), first, unsat, tu / max(1L, unsat), open, tk / max(1L, open), torn); }
