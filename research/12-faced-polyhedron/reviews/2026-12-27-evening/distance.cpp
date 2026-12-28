// Least number of sign orbits in which a state (planes with a half-turn, inner side positive) differs from a type with a full solid, over all names of the planes and the mirror image.
// distance BASES STATES..     BASES "n a,b,c,d .. cells ..";  STATES as grow.cpp saves them.   -DN=11 or 15
// A line: file (from 2), missing orbits, family, distance, nearest type, distance with any sides of the planes (only up to 2 missing orbits), cells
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
int main(int n, char **a) {
  for (int p = 0; p < N; p++) for (int q = p + 1; q < N; q++) for (int r = q + 1; r < N; r++) for (int s = r + 1; s < N; s++) { array<int, 4> x = {p, q, r, s}, y = {im(p), im(q), im(r), im(s)}; sort(y.begin(), y.end()); if (x <= y) orb.push_back(x); }
  vector<array<int, N>> G; { vector<int> P(K); for (int i = 0; i < K; i++) P[i] = i; do for (int m = 0; m < 1 << (K - 1); m++) { array<int, N> g; for (int i = 0; i < K; i++) { const int t = m >> i & 1; g[2 * i] = 2 * P[i] + t; g[2 * i + 1] = 2 * P[i] + 1 - t; } if (N & 1) g[N - 1] = N - 1; G.push_back(g); } while (next_permutation(P.begin(), P.end())); }
  set<B> known; vector<vector<B>> T; { ifstream f(a[1]); string l; while (getline(f, l)) { stringstream s(l); int k; s >> k; if (k != N) continue; vector<V> H(N); string w; for (auto &h : H) { s >> w; for (char &c : w) if (c == ',') c = ' '; stringstream z(w); for (double &x : h) z >> x; } make(H); array<int, N> e; for (int i = 0; i < N; i++) e[i] = i; if (known.count(bits(e, 1, 0))) continue; T.push_back({}); for (auto &g : G) for (int m : {1, -1}) { const B b = bits(g, m, 0); T.back().push_back(b); known.insert(b); } } }
  printf("# %zu sign orbits, %zu names, %zu full types\n", orb.size(), 2 * G.size(), T.size());
  printf("# distances of the types:"); for (size_t i = 0; i < T.size(); i++) { int d = 999; for (size_t j = 0; j < T.size(); j++) if (j != i) for (auto &b : T[j]) d = min(d, diff(T[i][0], b)); printf(" %d", d); } puts("");
  for (int f = 2; f < n; f++) { ifstream z(a[f]); string l; while (getline(z, l)) { if (l.empty() || l.back() != '.') continue; stringstream s(l); int v, side, na, k; long fam; s >> v >> fam >> side >> na; vector<V> H(N); for (int i = 0; i < N; i++) for (double &x : H[i]) { s >> x; if (side >> (i / 2) & 1) x = -x; } s >> k; make(H); array<int, N> e; for (int i = 0; i < N; i++) e[i] = i; const B me = bits(e, 1, 0); int d = 999, t = -1; for (size_t j = 0; j < T.size(); j++) for (auto &b : T[j]) if (int x = diff(me, b); x < d) d = x, t = j;
      int any = d; for (int fl = 1; fl < 1 << (K + (N & 1)); fl++) { const B u = bits(e, 1, fl); for (size_t j = 0; j < T.size(); j++) for (auto &b : T[j]) any = min(any, diff(u, b)); if (v > 2) break; }
      printf("%d %d %ld %d %d %d %d\n", f, v, fam, d, t, any, k); } } }
