// sat N [STEP] [TWO=1] [LOOPS=1]: for every STEP-th class of N planes the projective solutions with CaDiCaL (lazy connectivity)
#include "solve.hpp"
#include "cadical.hpp"
#include <chrono>
static vector<vector<int>> primes;          // clauses over octants 1..8
int main(int argc, char **argv) {
  init(); tables(); int n = atoi(argv[1]), step = argc > 2 ? atoi(argv[2]) : 1; bool loops = getenv("LOOPS"), all = !getenv("FIRST"); const char *cfg = getenv("CFG");
  for (int i = 0; i < 6561; i++) if (dead[i]) { bool minimal = true; vector<int> c; for (int o = 0; o < 8; o++) if (int d = i / pow3[o] % 3) { if (dead[i - d * pow3[o]]) minimal = false; c.push_back(d == 2 ? -(o + 1) : o + 1); } if (minimal) primes.push_back(c); }
  auto P = classes(n); auto t0 = chrono::steady_clock::now(); auto sec = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
  long conflicts = 0, sols = 0, used = 0, with = 0, rounds = 0, mx = 0, lazy = 0, loopc = 0; map<long, long> hist;
  for (size_t i = 0; i < P.size(); i += step) {
    Arr A; A.build(decode(n, P[i])); CaDiCaL::Solver s; if (cfg) s.configure(cfg); s.set("quiet", 1); if (getenv("PLAIN")) { s.configure("plain"); } int nv = A.C; used++;
    auto cell = [&](int c) { return c + 1; }; vector<int> edge(A.G); vector<array<int, 29>> act(n);
    for (int t = 0; t < A.V; t++) for (auto &c : primes) { for (int x : c) s.add(x > 0 ? cell(A.cell[t][x - 1]) : -cell(A.cell[t][-x - 1])); s.add(0); }
    for (int g = 0; g < A.G; g++) { edge[g] = ++nv; for (int m = 0; m < 16; m++) if (!(__builtin_popcount(m) & 1)) { s.add(-edge[g]); for (int y = 0; y < 4; y++) s.add(m >> y & 1 ? -cell(A.seg[g][y]) : cell(A.seg[g][y])); s.add(0); } }
    for (int l = 0; l < A.L; l++) { for (int g = 0; g < A.G; g++) if (A.segline[g] == l) s.add(edge[g]); s.add(0); }
    for (int p = 0; p < n; p++) for (int r = 0; r < A.R; r++) { int a = act[p][r] = ++nv, x = cell(A.rc[p][r][0]), y = cell(A.rc[p][r][1]); for (auto c : {array<int, 3>{-a, x, y}, {-a, -x, -y}, {a, -x, y}, {a, x, -y}}) { for (int z : c) s.add(z); s.add(0); } }
    if (!loops) { s.add(-cell(0)); s.add(0); }
    long here = 0; long before = 0;
    while (s.solve() == 10) {
      rounds++; bool ok = true; vector<int> block;
      for (int p = 0; p < n; p++) { uint32_t a = 0; for (int r = 0; r < A.R; r++) if (s.val(act[p][r]) > 0) a |= 1u << r; 
        for (int side = 0; side < 2; side++) { uint32_t pool = side ? A.full & ~a : a, rest = pool; vector<uint32_t> comp; while (rest) { uint32_t c = Solver::flood(A.adj[p], rest & -rest, pool); comp.push_back(c); rest &= ~c; } if (comp.size() < 2) continue; ok = false; sort(comp.begin(), comp.end(), [](uint32_t x, uint32_t y) { return __builtin_popcount(x) > __builtin_popcount(y); });
          for (size_t k = 1; k < comp.size(); k++) { uint32_t nb = 0; for (uint32_t z = comp[k]; z; z &= z - 1) nb |= A.adj[p][__builtin_ctz(z)]; nb &= ~comp[k]; int u = __builtin_ctz(comp[k]), v = __builtin_ctz(comp[0]); int sg = side ? -1 : 1; block.push_back(-sg * act[p][u]); block.push_back(-sg * act[p][v]); for (uint32_t z = nb; z; z &= z - 1) block.push_back(sg * act[p][__builtin_ctz(z)]); block.push_back(0); lazy++; } } }
      if (ok && loops) {      // a one-sided loop of cells inside the set is forbidden: shortest paths between a sign vector and its opposite
        int allbits = (1 << n) - 1; vector<int> id(1 << n, -1); for (int c = 0; c < A.C; c++) if (s.val(cell(c)) > 0) id[A.sign[c]] = id[allbits ^ A.sign[c]] = c; int added = 0;
        for (int c = 0; c < A.C && added < 20; c++) if (s.val(cell(c)) > 0) { int from = A.sign[c], to = allbits ^ from; vector<int> prev(1 << n, -1), q = {from}; prev[from] = from; for (size_t h = 0; h < q.size() && prev[to] < 0; h++) for (int e = 0; e < n; e++) { int z = q[h] ^ 1 << e; if (id[z] >= 0 && prev[z] < 0) { prev[z] = q[h]; q.push_back(z); } } if (prev[to] >= 0) { ok = false; added++; loopc++; for (int z = prev[to]; ; z = prev[z]) { block.push_back(-cell(id[z])); if (z == from) break; } block.push_back(0); } }
      }
      if (ok) { here++; for (int c = 0; c < A.C; c++) block.push_back(s.val(cell(c)) > 0 ? -cell(c) : cell(c)); block.push_back(0); if (!all) break; }
      for (int x : block) s.add(x);
    }
    long c = s.get_statistic_value("conflicts"); (void)before; conflicts += c; mx = max(mx, c); sols += here; with += here > 0; hist[here]++;
    if (n < 8) printf("class %zu: %ld solutions, %ld conflicts\n", i, here, c);
  }
  printf("n = %d: %ld classes, %ld solutions in %ld classes, %.1f conflicts per class (at most %ld), %.1f rounds, %.1f lazy, %.1f loops, %.2f ms per class\n", n, used, sols, with, double(conflicts) / used, mx, double(rounds) / used, double(lazy) / used, double(loopc) / used, 1e3 * sec() / used);
  for (auto &h : hist) printf(" %ld:%ld", h.first, h.second); printf("\n");
}
