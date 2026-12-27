// The fast tables of search.hpp against the old ones on random planes.  tables SEED      -DPLANES=N
#include "search.hpp"
#include <chrono>
#include <random>
typedef array<double, 4> V;
static double det4(const V &a, const V &b, const V &c, const V &d) { auto d3 = [&](int i, int j, int k) { return b[i] * (c[j] * d[k] - c[k] * d[j]) - b[j] * (c[i] * d[k] - c[k] * d[i]) + b[k] * (c[i] * d[j] - c[j] * d[i]); }; return a[0] * d3(1, 2, 3) - a[1] * d3(0, 2, 3) + a[2] * d3(0, 1, 3) - a[3] * d3(0, 1, 2); }
static bool make(const vector<V> &P, int n, OM &A) { A.n = n; memset(A.chi, 0, sizeof A.chi); for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) for (int l = j + 1; l < n; l++) for (int q = l + 1; q < n; q++) { double d = det4(P[i], P[j], P[l], P[q]); if (fabs(d) < 1e-13) return false; A.set(i, j, l, q, d > 0 ? 1 : -1); } return true; }
static Search<PLANES> X, Y;
int main(int, char **a) { mt19937_64 R(atol(a[1])); normal_distribution<double> G; const int N = PLANES; long bad = 0, n = 0; double t1 = 0, t2 = 0; auto now = [] { return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count(); };
  while (n < 100) { vector<V> P(N); for (auto &v : P) for (double &x : v) x = G(R); OM A; if (!make(P, N, A)) continue; n++; double t = now(); X.geometry_slow(A); t1 += now() - t; t = now(); Y.geometry(A); t2 += now() - t;
#define SAME(f) if (memcmp(&X.f, &Y.f, sizeof X.f)) { bad++; printf("%s differs\n", #f); }
    SAME(mask) SAME(idx) SAME(line) SAME(pa) SAME(qa) SAME(nb) SAME(rid) SAME(adj) SAME(uses) SAME(preg) SAME(qreg) SAME(quarter) SAME(ucount) SAME(STAR) SAME(nr) SAME(cplane) SAME(cornersof) SAME(cline) SAME(cpos) SAME(circle) SAME(star) SAME(window)
    for (int p = 0; p < N; p++) for (int k = 0; k < X.NR; k++) for (int j = 0; j < X.ucount[p][k]; j++) if (X.ulist[p][k][j].line != Y.ulist[p][k][j].line || X.ulist[p][k][j].mask != Y.ulist[p][k][j].mask) bad++; if (bad) return 1; }
  printf("N %d: %ld random arrangements, all tables equal; old %.0f, new %.0f microseconds\n", N, n, 1e6 * t1 / n, 1e6 * t2 / n); }
