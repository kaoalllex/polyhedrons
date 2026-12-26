// One more plane x across the axis, at every height, for a near-solid with a half-turn: is there a solid that differs from it only near x?
// addx FILE DEPTH LIMIT OUT [FIRST STEP]    FILE: states of the annealer with PLANES - 1 planes in pairs i, i ^ 1 and their solid cells; every STEP-th line from FIRST on
// DEPTH: cells up to so many walls away from x are free, 0 = only those that touch x, -1 = all cells (complete, only for few planes); LIMIT: nodes for one place, 0 = none.  OUT: "genus vertices | planes | cells"
#include "../2026-12-25-blocks/blocks.hpp"
static const int N = PLANES; static Search<N> X;
int main(int n, char **a) {
  static_assert(N & 1); array<int, N> g; for (int i = 0; i < N; i++) g[i] = i == N - 1 ? i : i ^ 1; X.gens = {g}; const int depth = atoi(a[2]), low = (1 << (N - 1)) - 1;
  auto t0 = chrono::steady_clock::now(); FILE *out = fopen(a[4], "a"); ifstream f(a[1]); string line; int first = n > 6 ? atoi(a[5]) : 0, step = n > 6 ? atoi(a[6]) : 1, k = -1;
  long states = 0, repaired = 0, places = 0, cut = 0, hits = 0; map<array<int, 2>, int> all;
  while (getline(f, line)) { if (++k % step != first) continue; istringstream s(line); string w; s >> w; if (atoi(w.c_str()) != N - 1) { fprintf(stderr, "line %d: %s planes\n", k, w.c_str()); return 1; }
    vector<V> P; for (int i = 0; i < N - 1; i++) { s >> w; V v; sscanf(w.c_str(), "%lf,%lf,%lf,%lf", &v[0], &v[1], &v[2], &v[3]); double m = 0; for (double x : v) m += x * x; for (double &x : v) x /= sqrt(m); if (i & 1) v = {-P[i - 1][0], -P[i - 1][1], P[i - 1][2], P[i - 1][3]}; P.push_back(v); }      // exactly symmetric
    vector<char> solid(1 << (N - 1)), real(1 << (N - 1)), far(1 << (N - 1)); s >> w; for (int q; s >> q;) solid[q] = 1;
    vector<double> z; for (int i = 0; i < N - 1; i++) for (int j = 0; j < i; j++) { for (int l = 0; l < j; l++) {      // corners: their heights as angles (a height is a point of a projective line), and the cells around them
        auto d = [&](int p, int q, int r) { return P[i][p] * (P[j][q] * P[l][r] - P[j][r] * P[l][q]) - P[i][q] * (P[j][p] * P[l][r] - P[j][r] * P[l][p]) + P[i][r] * (P[j][p] * P[l][q] - P[j][q] * P[l][p]); };
        double c[4] = {-d(1, 2, 3), d(0, 2, 3), -d(0, 1, 3), d(0, 1, 2)}, t = atan2(c[2], c[3]); if (t < 0) t += M_PI; z.push_back(t); int m = 0; for (int p = 0; p < N - 1; p++) if (p != i && p != j && p != l && (P[p][0] * c[0] + P[p][1] * c[1] + P[p][2] * c[2] + P[p][3] * c[3] > 0) == (c[3] > 0)) m |= 1 << p;
        for (int o = 0; o < 8; o++) real[m | (o & 1) << i | (o >> 1 & 1) << j | (o >> 2) << l] = 1; }
      double e[3] = {P[i][1] * P[j][2] - P[i][2] * P[j][1], P[i][2] * P[j][0] - P[i][0] * P[j][2], P[i][0] * P[j][1] - P[i][1] * P[j][0]}; for (int u : {1, -1}) { int m = 0; for (int p = 0; p < N - 1; p++) if (p != i && p != j && u * (P[p][0] * e[0] + P[p][1] * e[1] + P[p][2] * e[2]) > 0) m |= 1 << p; for (int o = 0; o < 4; o++) far[m | (o & 1) << i | (o >> 1) << j] = 1; } }      // cells that reach infinity
    int side = 0; vector<int> both = {1 << (N - 1)}; for (int p = 0; p < N - 1; p++) { int in = 0; for (int q = 0; q <= low; q++) if (solid[q] && real[q ^ 1 << p] && !solid[q ^ 1 << p]) in |= q >> p & 1 ? 1 : 2; if (in == 2) side |= 1 << p; else if (in != 1 && !(p & 1)) both.push_back(3 << p); }      // the solid side of every face; x, and a face with pieces that look both ways: both sides are tried
    states++; sort(z.begin(), z.end()); int found = 0; z.push_back(z[0] + M_PI);
    for (size_t i = 0; i + 1 < z.size(); i++) { if (z[i + 1] - z[i] < 1e-9) continue; double t = (z[i] + z[i + 1]) / 2; auto Q = P; Q.push_back({0, 0, cos(t), -sin(t)}); OM A; if (!make(Q, N, A)) continue; places++; map<array<int, 2>, string> got;
      X.geometry(A); X.mem.clear(); X.classes(); X.lineorbits(); X.setbudget(0); vector<int> dist(X.NC, 99), todo; for (int c = 0; c < X.NC; c++) if (X.nb[c][N - 1] >= 0) dist[c] = 0, todo.push_back(c); for (size_t h = 0; h < todo.size(); h++) for (int p = 0; p < N; p++) if (int d = X.nb[todo[h]][p]; d >= 0 && dist[d] == 99) dist[d] = dist[todo[h]] + 1, todo.push_back(d);
      for (int up = 0; up < 1 << both.size(); up++) { int sg = side; for (size_t b = 0; b < both.size(); b++) if (up >> b & 1) sg |= both[b]; if (X.idx[(1 << N) - 1 & ~sg] >= 0) continue; X.force0.clear(); X.force1.clear(); X.limit = atol(a[3]); X.nodes = 0; X.cut = X.halt = false;
        if (depth >= 0) for (int c = 0; c < X.NC; c++) { int q = X.mask[c] & low; if (!real[q] || far[q]) X.force0.push_back(c); else if (dist[c] > depth) (solid[q] ? X.force1 : X.force0).push_back(c); }
        X.one(sg, [&](const Search<N>::St &st) { auto r = X.test(A, st.I); if (!(r.discs && r.corners && r.bounded)) return; string c; for (int q = 0; q < X.NC; q++) if (st.I.has(q)) c += " " + to_string(X.mask[q]); got[{r.genus2 / 2, r.vertices}] = c; }); cut += X.cut; }
      found += !got.empty(); hits += !got.empty(); for (auto &[q, c] : got) all[q]++, fprintf(out, "%d %d | %s |%s\n", q[0], q[1], text(Q).c_str(), c.c_str()), fflush(out); }
    repaired += found > 0; }
  printf("%d planes: %.1f s, %ld states, %ld with a place for x; %ld places, %ld cut at the limit, %ld with a solid; genus/vertices", N, chrono::duration<double>(chrono::steady_clock::now() - t0).count(), states, repaired, places, cut, hits); for (auto &[q, c] : all) printf("  %d/%d:%d", q[0], q[1], c); puts(""); }
