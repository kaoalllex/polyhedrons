// Step 2: near-solids with PLANES - 1 planes; all places of the plane x that the half-turn keeps (one free number); exact search for a solid.
// usage: fixxN NEAR SECONDS OUT     env: FREE=1: all cells free; default: the solid is the near-solid without pieces that x cuts off
#include "../2026-12-24-balanced-planes/cgeo.hpp"
#include <fstream>
#include <sstream>
static Search<N> X;
int main(int argc, char **a) {
  setup(X); const int n0 = N - 1; bool FREE = getenv("FREE") && atoi(getenv("FREE")); long LIM = getenv("LIM") ? atol(getenv("LIM")) : 0; ifstream f(a[1]); double lim = atof(a[2]); FILE *out = fopen(a[3], "a"); string line;
  auto t0 = chrono::steady_clock::now(); auto now = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
  long lines = 0, places = 0, hits = 0, sols = 0, good = 0, cuts = 0; map<int, long> genus; map<string, long> bybase; double first = -1; unordered_set<u64> types; map<string, array<long,2>> bymiss;
  while (getline(f, line) && now() < lim) { stringstream ss(line); int m; if (!(ss >> m) || m != n0) continue; vector<V> P; string t; while ((int)P.size() < n0 && ss >> t) { V v; if (sscanf(t.c_str(), "%lf,%lf,%lf,%lf", &v[0], &v[1], &v[2], &v[3]) != 4) break; P.push_back(v); }
    vector<string> part; stringstream w(line); string u; while (getline(w, u, '|')) part.push_back(u); vector<char> near(1 << n0, 0); { stringstream c(part[2]); int q; while (c >> q) near[q] = 1; } int side = atoi(part[3].c_str()); lines++;
    vector<double> ev; for (int i = 0; i < n0; i++) for (int j = i + 1; j < n0; j++) for (int k = j + 1; k < n0; k++) { const V &p = P[i], &q = P[j], &r = P[k]; auto d3 = [&](int x, int y, int z) { return p[x] * (q[y] * r[z] - q[z] * r[y]) - p[y] * (q[x] * r[z] - q[z] * r[x]) + p[z] * (q[x] * r[y] - q[y] * r[x]); }; double ya = d3(1, 2, 3), yb = -d3(0, 2, 3), yc = d3(0, 1, 3), yd = -d3(0, 1, 2); double A1 = ya + yc, B1 = yb + yd; if (A1 * B1 > 0) ev.push_back(log(B1 / A1)); }
    sort(ev.begin(), ev.end()); vector<double> s; s.push_back(ev.front() - 1); for (size_t i = 0; i + 1 < ev.size(); i++) if (ev[i + 1] - ev[i] > 1e-9) s.push_back((ev[i] + ev[i + 1]) / 2); s.push_back(ev.back() + 1);
    int got = 0; for (double z : s) { V x = {exp(z / 2), -exp(-z / 2), exp(z / 2), -exp(-z / 2)}; auto Q = P; Q.push_back(x); OM A; if (!make(Q, A)) continue; places++;
      ONLY = 0; for (int o = 0; o < K; o++) if (side >> (4 + 2 * o) & 1) ONLY |= 1 << o; int base = ONLY;
      for (int y = 0; y < 2; y++) { ONLY = base | y << K; int xb = 1 << (N - 1), xs = y ? xb : 0;
        if (!FREE) X.extra = [&](Search<N> &Y) { for (int c = 0; c < Y.NC; c++) { int m = Y.mask[c]; bool in = near[m & (xb - 1)]; if (!in) Y.force0.push_back(c); else if ((m ^ xs) & xb) Y.force1.push_back(c); } }; else X.extra = nullptr;
        X.budget = 0; X.halt = X.cut = false; X.nodes = 0; X.limit = LIM; int g0 = 0; string cells; coreall(X, A, true, [&](const Search<N>::St &st) { auto r = X.test(A, st.I); if (!(r.discs && r.corners && r.bounded)) return; genus[r.genus2 / 2]++; if (!g0++) { cells.clear(); for (int c = 0; c < X.NC; c++) if (st.I.has(c)) cells += " " + to_string(X.mask[c]); } });
        if (X.cut) cuts++; X.halt = false; if (g0) { got++; hits++; sols += g0; if (first < 0) first = now(); fprintf(out, "%s | 1,1,1,1 |%s | %d\n", text(Q).c_str(), cells.c_str(), X.sigma); fflush(out); u64 h = X.sigma; for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) for (int k = j + 1; k < N; k++) for (int q = k + 1; q < N; q++) h = mix(h * 2 + (A.chi[i][j][k][q] > 0) + 0x9e3779b97f4a7c15ULL); types.insert(h); } } }
    if (got) good++; bybase[part.back()] += got > 0; string g = part.size() > 4 ? part[4] : ""; auto &bm = bymiss[g]; bm[0]++; bm[1] += got > 0; }
  printf("%d = near-solid + x: %ld near-solids, %.1f s, %ld places of x, %ld cut; %ld near-solids repaired, %ld places with a solid (%zu types), %ld solids, first after %.2f s; genus", N, lines, now(), places, cuts, good, hits, types.size(), sols, first); for (auto [g, c] : genus) printf(" %d:%ld", g, c); printf("; repaired by"); for (auto &[b, c] : bybase) if (c) printf(" [%s: %ld]", b.c_str(), c); puts(""); puts("  missing pairs of the near-solids: number, repaired"); int z = 0; for (auto &[g, c] : bymiss) if (c[1] || z++ < 12) printf("   %-20s %ld %ld\n", g.c_str(), c[0], c[1]); }
