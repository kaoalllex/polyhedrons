// how many different arrangements (no names, no mirror images, no choice of infinity or of the symmetry) are among given planes: "q(12 numbers) | k" lines of types-with-a-solid.txt
#include "../2026-12-24-balanced-planes/arr21.hpp"
#include <memory>
#include <cmath>
#include <cstdio>
#include <map>
#include <string>
typedef array<double, 4> V; static const int N = 12;
static double det4(const V &a, const V &b, const V &c, const V &d) { auto d3 = [&](int i, int j, int k) { return b[i] * (c[j] * d[k] - c[k] * d[j]) - b[j] * (c[i] * d[k] - c[k] * d[i]) + b[k] * (c[i] * d[j] - c[j] * d[i]); }; return a[0] * d3(1, 2, 3) - a[1] * d3(0, 2, 3) + a[2] * d3(0, 1, 3) - a[3] * d3(0, 1, 2); }
int main() { double q[12]; int k; map<u64, map<int, int>> T; auto ce = make_unique<Cells>(); const int sg[4][4] = {{1, 1, 1, 1}, {-1, -1, 1, 1}, {1, -1, -1, 1}, {-1, 1, -1, 1}};
  while (true) { for (double &x : q) if (scanf("%lf", &x) != 1) goto end; if (scanf(" | %d", &k) != 1) goto end; V P[N]; for (int o = 0; o < 3; o++) for (int j = 0; j < 4; j++) for (int c = 0; c < 4; c++) P[4 * o + j][c] = sg[j][c] * q[4 * o + c]; OM A; A.n = N; memset(A.chi, 0, sizeof A.chi); for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) for (int c = b + 1; c < N; c++) for (int d = c + 1; d < N; d++) A.set(a, b, c, d, det4(P[a], P[b], P[c], P[d]) > 0 ? 1 : -1); ce->make(A); T[fingerprint(*ce)][k]++; }
end: map<string, int> S; for (auto &[h, m] : T) { string s; for (auto [k, c] : m) s += to_string(c) + " lines with " + to_string(k) + " solids; "; S[s]++; } printf("%zu arrangements\n", T.size()); for (auto &[s, c] : S) printf("%d x %s\n", c, s.c_str()); }
