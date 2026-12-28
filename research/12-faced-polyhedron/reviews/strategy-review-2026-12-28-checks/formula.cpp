// formula BASE N SECONDS SEED CODE..      the files of formula.py with the code on the axis as facts ("23151 crcrr", "." free): UNSAT, SAT or open after SECONDS, for each code
// Faces in several rings are refused while the solver runs: as soon as a ring closes on a face, it must hold all edges of the face and touch all other faces.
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
using namespace std; typedef array<int, 4> E4; typedef unsigned u32;
static int n; static int g(int x) { return x < n / 2 * 2 ? x ^ 1 : x; }
struct Clock : CaDiCaL::Terminator { chrono::steady_clock::time_point end; bool terminate() override { return chrono::steady_clock::now() > end; } };
struct Dart { int x, p, q, r; };      // on face x the edge on the line of q, from the corner with p to the corner with r
struct Rings : CaDiCaL::ExternalPropagator {
  vector<vector<Dart>> at; struct Cell { int r = -1, v = 0; }; vector<Cell> nx; vector<vector<int>> on; vector<int> trail; vector<size_t> lev; vector<vector<int>> out; size_t pos = 0; long refused = 0; vector<char> isin;
  Cell &c(int x, int p, int q) { return nx[(x * n + p) * n + q]; }
  void look(const Dart &d) { vector<int> ring; u32 nb = 0; int p = d.p, q = d.q; size_t len = 0; do { const Cell &e = c(d.x, p, q); if (e.r < 0) return; ring.push_back(e.v); nb |= 1u << q; const int r = e.r; p = q; q = r; if (++len > 400) return; } while (p != d.p || q != d.q);
    const bool kept = g(d.x) == d.x; u32 all = nb; if (kept) for (int y = 0; y < n; y++) if (nb >> y & 1) all |= 1u << g(y); sort(ring.begin(), ring.end()); ring.erase(unique(ring.begin(), ring.end()), ring.end());
    if (__builtin_popcount(all) < n - 1) { vector<int> cl; for (int v : ring) cl.push_back(-v); out.push_back(cl); return; }
    if (on[d.x].size() > len) for (int v : on[d.x]) if (!binary_search(ring.begin(), ring.end(), v)) { vector<int> cl; for (int w : ring) cl.push_back(-w); cl.push_back(-v); out.push_back(cl); return; } }
  void whole(int x, int v) { // a new edge on a face that has a closed ring already
    for (int w : on[x]) if (w != v) for (const Dart &d : at[w]) if (d.x == x) { look(d); return; } }
  void notify_assignment(const vector<int> &lits) override { for (int l : lits) { if (l <= 0 || l >= (int)at.size() || at[l].empty() || isin[l]) continue; isin[l] = 1; trail.push_back(l); for (const Dart &d : at[l]) { c(d.x, d.p, d.q) = {d.r, l}; on[d.x].push_back(l); } if (out.empty()) { const Dart *seen = nullptr; for (const Dart &d : at[l]) { if (seen && g(d.x) != d.x && d.x == g(seen->x)) continue; look(d); if (!out.empty()) break; whole(d.x, l); if (!out.empty()) break; if (!seen) seen = &d; } } } }
  void notify_new_decision_level() override { lev.push_back(trail.size()); }
  void notify_backtrack(size_t l) override { if (l >= lev.size()) return; const size_t k = lev[l]; lev.resize(l); while (trail.size() > k) { const int v = trail.back(); trail.pop_back(); isin[v] = 0; for (const Dart &d : at[v]) { c(d.x, d.p, d.q) = {}; auto &o = on[d.x]; o.erase(find(o.begin(), o.end(), v)); } } }
  bool cb_check_found_model(const vector<int> &) override { for (int x = 0; x < n && out.empty(); x++) if (!on[x].empty()) for (const Dart &d : at[on[x][0]]) if (d.x == x) { look(d); break; } return out.empty(); }
  bool cb_has_external_clause(bool &forget) override { forget = false; return !out.empty(); }
  int cb_add_external_clause_lit() override { auto &cl = out.back(); if (pos < cl.size()) return cl[pos++]; pos = 0; out.clear(); refused++; return 0; } };
int main(int ac, char **a) { const string base = a[1]; n = atoi(a[2]); const double sec = atof(a[3]); const int seed = atoi(a[4]); vector<int> cnf; int vars = 0; { FILE *f = fopen((base + ".cnf").c_str(), "r"); int nc; if (!f || fscanf(f, "p cnf %d %d", &vars, &nc) != 2) return 1; int l; while (fscanf(f, "%d", &l) == 1) cnf.push_back(l); fclose(f); }
  vector<pair<int, E4>> ed; { ifstream f(base + ".names"); int z; E4 e; while (f >> z >> e[0] >> e[1] >> e[2] >> e[3]) ed.push_back({z, e}); } map<pair<int, int>, int> end; map<int, int> typ; { ifstream f(base + ".code"); string w; int k, j, v; while (f >> w) if (w == "end") f >> k >> j >> v, end[{k, j}] = v; else f >> k >> v, typ[k] = v; }
  const int K = n / 2; for (int z = 5; z < ac; z++) { const string code = a[z]; auto t0 = chrono::steady_clock::now(); CaDiCaL::Solver S; S.set("quiet", 1); S.set("seed", seed); for (int l : cnf) S.add(l); bool none = false; for (int k = 1; k <= K; k++) { const char w = code[k - 1], t = code[K + k]; if (w != '.') { auto it = end.find({k, w - '0'}); if (it == end.end()) none = true; else S.clause(it->second); } if (t != '.') S.clause(t == 'c' ? typ[k] : -typ[k]); }
    Rings P; P.at.resize(vars + 1); P.nx.resize(n * n * n); P.on.resize(n); P.isin.assign(vars + 1, 0); S.connect_external_propagator(&P); for (auto &[v, e0] : ed) { E4 m = {g(e0[0]), g(e0[1]), g(e0[2]), g(e0[3])}; if (m[0] > m[1]) m = {m[1], m[0], m[3], m[2]}; for (const E4 &e : set<E4>{e0, m}) { P.at[v].push_back({e[0], e[2], e[1], e[3]}); P.at[v].push_back({e[1], e[3], e[0], e[2]}); } S.add_observed_var(v); }
    Clock T; T.end = t0 + chrono::milliseconds(long(1000 * sec)); S.connect_terminator(&T); const int r = none ? 20 : S.solve(); const double t = chrono::duration<double>(chrono::steady_clock::now() - t0).count(); printf("%s %s %.1f s, %lld conflicts, %ld rings refused", code.c_str(), r == 10 ? "SAT" : r == 20 ? "UNSAT" : "open", t, (long long)S.get_statistic_value("conflicts"), P.refused);
    if (r == 10) { string w, y; for (int k = 1; k <= K; k++) { for (int j = 1; j <= K; j++) if (end.count({k, j}) && S.val(end[{k, j}]) > 0) w += char('0' + j); y += S.val(typ[k]) > 0 ? 'c' : 'r'; } int m = 0; for (auto &[v, e] : ed) if (S.val(v) > 0) m += (E4{g(e[0]), g(e[1]), g(e[3]), g(e[2])} == E4{e[1], e[0], e[2], e[3]} || (g(e[0]) == e[1] && g(e[2]) == e[3])) ? 1 : 2; printf(", code %s %s, %d edges", w.c_str(), y.c_str(), m); }
    puts(""); fflush(stdout); S.disconnect_external_propagator(); S.disconnect_terminator(); } }
