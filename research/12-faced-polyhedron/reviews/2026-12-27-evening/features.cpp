// What one can see on a state without knowing the answer.  features STATES..   -DN=11 or 15;  STATES as grow.cpp saves them
// A line: file, missing orbits, family, cells, edges, missing pairs with X, inside a pair, between pairs, pairs with 2 edges, with 3 or more, longest face, shortest face, length of X, convex corners, edges inside pairs
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std; typedef array<double, 4> V; typedef uint64_t u64;
constexpr int K = N / 2; typedef array<u64, (N == 11 ? 3 : 12)> B;
static int id[N][N][N][N], rep, cnt; static vector<array<int, 4>> orb;
static double det4(const V &a, const V &b, const V &c, const V &d) { auto m = [&](int i, int j, int k) { return b[i] * (c[j] * d[k] - c[k] * d[j]) - b[j] * (c[i] * d[k] - c[k] * d[i]) + b[k] * (c[i] * d[j] - c[j] * d[i]); }; return a[0] * m(1, 2, 3) - a[1] * m(0, 2, 3) + a[2] * m(0, 1, 3) - a[3] * m(0, 1, 2); }
typedef array<array<array<array<int8_t, N>, N>, N>, N> Chi; static Chi chi;
static void make(const vector<V> &H) { for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) for (int c = b + 1; c < N; c++) for (int d = c + 1; d < N; d++) { int s = det4(H[a], H[b], H[c], H[d]) > 0 ? 1 : -1; int q[4] = {a, b, c, d}, p[4] = {0, 1, 2, 3}; do { int z = 1; for (int i = 0; i < 4; i++) for (int j = i + 1; j < 4; j++) if (p[i] > p[j]) z = -z; chi[q[p[0]]][q[p[1]]][q[p[2]]][q[p[3]]] = z * s; } while (next_permutation(p, p + 4)); } }
static int im(int a) { return (N & 1) && a == N - 1 ? a : a ^ 1; }
static B bits(const array<int, N> &g, int mirror, int flip) { B r{}; for (size_t i = 0; i < orb.size(); i++) { auto &o = orb[i]; int s = chi[g[o[0]]][g[o[1]]][g[o[2]]][g[o[3]]] * mirror; for (int x : o) if (flip >> (x / 2) & 1) s = -s; if (s > 0) r[i >> 6] |= 1ULL << (i & 63); } return r; }
static int diff(const B &a, const B &b) { int k = 0; for (size_t i = 0; i < a.size(); i++) k += __builtin_popcountll(a[i] ^ b[i]); return k; }

int main(int n, char **a) { static bool in[1 << N]; const int F = (1 << N) - 1;
  for (int f = 1; f < n; f++) { ifstream z(a[f]); string l; while (getline(z, l)) { if (l.empty() || l.back() != '.') continue; stringstream s(l); int v, side, na, k; long fam; s >> v >> fam >> side >> na; vector<V> H(N); for (int i = 0; i < N; i++) for (double &x : H[i]) { s >> x; if (side >> (i / 2) & 1) x = -x; } s >> k; vector<int> c(k); for (int &x : c) s >> x, in[x] = in[F ^ x] = true; make(H);
      int M[N][N] = {}, len[N] = {}, cor = 0, conv = 0; for (int p = 0; p < N; p++) for (int q = p + 1; q < N; q++) for (int r = q + 1; r < N; r++) { int b = 0; for (int d = 0; d < N; d++) if (d != p && d != q && d != r && chi[p][q][r][d] > 0) b |= 1 << d; int o = 0; for (int j = 0; j < 8; j++) o |= in[b | (j & 1) << p | (j >> 1 & 1) << q | (j >> 2 & 1) << r] << j; if (!o || o == 255) continue; bool dep[3] = {}; for (int j = 0; j < 8; j++) for (int i = 0; i < 3; i++) dep[i] |= (o >> j & 1) != (o >> (j ^ 1 << i) & 1); if (!(dep[0] && dep[1] && dep[2])) continue; cor++; const int pc = __builtin_popcount(o); conv += pc == 1; M[p][q]++; M[p][r]++; M[q][r]++; len[p]++; len[q]++; len[r]++; }
      int mx = 0, mi = 0, mo = 0, e3 = 0, e2 = 0; for (int p = 0; p < N; p++) for (int q = p + 1; q < N; q++) { if (!M[p][q]) (q == N - 1 && (N & 1) ? mx : (p ^ 1) == q ? mi : mo)++; e2 += M[p][q] == 4; e3 += M[p][q] >= 6; } int inn = 0; for (int i = 0; i + 1 < N; i += 2) inn += M[i][i + 1] / 2;
      printf("%d %d %ld %d %d %d %d %d %d %d %d %d %d %d %d\n", f, v, fam, k, cor * 3 / 2, mx, mi, mo, e2, e3, *max_element(len, len + N), *min_element(len, len + N), len[N - 1], conv, inn); for (int x : c) in[x] = in[F ^ x] = false; } } }
