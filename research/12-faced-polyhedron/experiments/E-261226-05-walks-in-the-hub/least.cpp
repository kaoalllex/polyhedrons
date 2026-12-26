// The least genus of a solid with all pairs adjacent on given planes with the half-turn i <-> i ^ 1 (an odd last plane is kept): a complete search for every upper limit of the genus from the smallest possible one on.
// least FILE FROM TO [PART PARTS]      FILE: lines "n h0,h1,h2,h3 ..." (what follows the planes is ignored);  -DPLANES=N;  prints for every line the least genus in FROM .. TO, or "-"
#include "search.hpp"
#include <cmath>
#include <fstream>
#include <sstream>
#include <string>
typedef double Q; static const int N = PLANES; static Search<N> X;
int main(int c, char **a) { ifstream f(a[1]); string line; const int from = atoi(a[2]), to = atoi(a[3]), part = c > 4 ? atoi(a[4]) : 0, parts = c > 5 ? atoi(a[5]) : 1; map<int, int> sum; long no = 0; array<int, N> g; for (int i = 0; i < N; i++) g[i] = (N & 1) && i == N - 1 ? i : i ^ 1; X.gens = {g};
  while (getline(f, line)) { if (no++ % parts != part) continue; stringstream s(line); int n; s >> n; if (n != N) continue; vector<array<Q, 4>> P(N); for (auto &p : P) { string t; s >> t; stringstream u(t); string x; double m = 0; for (Q &v : p) { getline(u, x, ','); v = strtod(x.c_str(), nullptr); m = max(m, fabs(v)); } for (Q &v : p) v /= m; }
    OM A; A.n = N; memset(A.chi, 0, sizeof A.chi); bool ok = true; for (int i = 0; i < N; i++) for (int j = i + 1; j < N; j++) for (int k = j + 1; k < N; k++) for (int l = k + 1; l < N; l++) { auto &x = P[i], &y = P[j], &z = P[k], &w = P[l]; auto d3 = [&](int i, int j, int k) { return y[i] * (z[j] * w[k] - z[k] * w[j]) - y[j] * (z[i] * w[k] - z[k] * w[i]) + y[k] * (z[i] * w[j] - z[j] * w[i]); }; Q d = x[0] * d3(1, 2, 3) - x[1] * d3(0, 2, 3) + x[2] * d3(0, 1, 3) - x[3] * d3(0, 1, 2); if (fabs(d) < 1e-13) ok = false; A.set(i, j, k, l, d > 0 ? 1 : -1); }
    if (!ok) { printf("%ld: four planes nearly through a point\n", no); continue; }
    int best = 0; for (int G = from; G <= to && !best; G++) { X.halt = X.cut = false; X.limit = 0; X.gmin = 1 - G; X.setbudget(0); X.force0.clear(); X.force1.clear(); X.all(A, [&](const Search<N>::St &st) { auto r = X.test(A, st.I); if (r.discs && r.corners && r.bounded && r.pairs == N * (N - 1) / 2) { best = G; if (r.genus2 != 2 * G) printf("genus %d under the limit %d\n", r.genus2 / 2, G); X.halt = true; } }); }
    sum[best]++; if (parts == 1) printf("%ld: %s\n", no, best ? to_string(best).c_str() : "-"); }
  for (auto [g, k] : sum) printf("least genus %s: %d\n", g ? to_string(g).c_str() : "none in the range", k); }
