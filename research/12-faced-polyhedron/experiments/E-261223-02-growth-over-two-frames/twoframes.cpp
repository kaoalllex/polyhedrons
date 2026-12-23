// All sign types of eight planes 0..3, 4..7 and infinity (8) in which both quadruples are frames (idea I-261223-06), general position, pseudo-planes included.
// usage: twoframes P1 P2 : places of infinity in the two orders (0..2).  One line per type up to reversal of the orders, exchange of the frames (P1 = P2) and reflection: "P1 P2 D1 D2 K2 36signs count".
// Normal form: planes named along the order; vectors with a positive relation with infinity; det(0,1,2,3) > 0.  D1: directions of 4..7 relative to the first frame, D2: of 0..3 relative to the second; K2: sign of det(4,5,6,7);
// 36 signs: det(i, j, k, l) for i < j of the first and k < l of the second frame.
#include "cadical.hpp"
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
static map<array<int, 4>, int> var; static int nv = 0; static CaDiCaL::Solver S;
static int chi(int a, int b, int c, int d) { array<int, 4> t = {a, b, c, d}; int s = 1; for (int i = 0; i < 4; i++) for (int j = 0; j < 3 - i; j++) if (t[j] > t[j + 1]) { swap(t[j], t[j + 1]); s = -s; } int &v = var[t]; if (!v) v = ++nv; return s * v; }
static void add(const vector<int> &c) { for (int x : c) S.add(x); S.add(0); }
static void equal(int x, int y) { add({x, -y}); add({-x, y}); }
static int frame(const int *w, int p, int kappa, const vector<int> &others, vector<int> &dir) {   // w: four planes along the order, kappa: literal of det(w)
  int L[5] = {w[0], w[1], w[2], w[3], 8}, pos[5]; for (int i = 0, k = 0; i < 5; i++) if (i != p) pos[k++] = i; pos[4] = p;
  auto without = [&](int m) { int r[4], k = 0; for (int i = 0; i < 5; i++) if (i != m) r[k++] = L[i]; return chi(r[0], r[1], r[2], r[3]); };
  for (int m = 0; m < 4; m++) equal(without(m), m & 1 ? -kappa : kappa);
  for (int e : others) { int d = ++nv; dir.push_back(d);
    for (int l = 0; l < 5; l++) for (int m = l + 1; m < 5; m++) { int r[3], k = 0; for (int i = 0; i < 5; i++) if (i != l && i != m) r[k++] = i;
      // det(e, r) = (x_l - x_m) c_l det(l, r); det(l, r) = +- det(without m), sign by the place of l among the four
      int q = 0; for (int i = 0; i < 3; i++) if (r[i] < l) q++; int s = (q & 1 ? -1 : 1) * (m & 1 ? -1 : 1) * (pos[l] > pos[m] ? 1 : -1), x = chi(e, L[r[0]], L[r[1]], L[r[2]]);
      // x = d * s * kappa
      add({-x, -d, s * kappa}); add({-x, d, -s * kappa}); add({x, -d, -s * kappa}); add({x, d, s * kappa}); } }
  return 0;
}
static int P[2]; struct T { int p[2]; int d[2][4]; int k2; int s[6][6]; };
static int pr(int i, int j) { static const int t[4][4] = {{-1, 0, 1, 2}, {0, -1, 3, 4}, {1, 3, -1, 5}, {2, 4, 5, -1}}; return t[i][j]; }
static T reverse(const T &a, int w) { T b = a; b.p[w] = 4 - a.p[w]; for (int i = 0; i < 4; i++) { b.d[w][i] = -a.d[w][i]; b.d[!w][3 - i] = a.d[!w][i]; }
  for (int i = 0; i < 4; i++) for (int j = i + 1; j < 4; j++) for (int q = 0; q < 6; q++) if (w == 0) b.s[pr(3 - j, 3 - i)][q] = -a.s[pr(i, j)][q]; else b.s[q][pr(3 - j, 3 - i)] = -a.s[q][pr(i, j)]; return b; }
static T exchange(const T &a) { T b = a; swap(b.p[0], b.p[1]); for (int i = 0; i < 4; i++) swap(b.d[0][i], b.d[1][i]); for (int i = 0; i < 6; i++) for (int j = 0; j < 6; j++) b.s[i][j] = a.s[j][i] * a.k2; return b; }
static string text(const T &a) { string s = to_string(a.p[0]) + " " + to_string(a.p[1]) + " "; auto c = [](int x) { return x > 0 ? '+' : '-'; }; for (int w = 0; w < 2; w++) { for (int i = 0; i < 4; i++) s += c(a.d[w][i]); s += ' '; } s += c(a.k2); s += ' '; for (int i = 0; i < 6; i++) for (int j = 0; j < 6; j++) s += c(a.s[i][j]); return s; }
int main(int argc, char **argv) {
  P[0] = atoi(argv[1]); P[1] = atoi(argv[2]); S.set("quiet", 1);
  for (int a = 0; a < 9; a++) for (int b = a + 1; b < 9; b++) for (int c = b + 1; c < 9; c++) for (int d = c + 1; d < 9; d++) chi(a, b, c, d);
  for (int x = 0; x < 9; x++) for (int y = x + 1; y < 9; y++) { vector<int> r; for (int z = 0; z < 9; z++) if (z != x && z != y) r.push_back(z);
    for (int i = 0; i < 7; i++) for (int j = i + 1; j < 7; j++) for (int k = j + 1; k < 7; k++) for (int l = k + 1; l < 7; l++) {
      int a = r[i], b = r[j], c = r[k], d = r[l], v[6] = {chi(x, y, a, b), chi(x, y, c, d), chi(x, y, a, c), chi(x, y, b, d), chi(x, y, a, d), chi(x, y, b, c)};
      for (int m = 0; m < 64; m++) { int e[6]; for (int q = 0; q < 6; q++) e[q] = m >> q & 1 ? 1 : -1; int u = e[0] * e[1], w = -e[2] * e[3], z = e[4] * e[5]; if (u == w && w == z) { vector<int> cl; for (int q = 0; q < 6; q++) cl.push_back(-e[q] * v[q]); add(cl); } } } }
  int w1[4] = {0, 1, 2, 3}, w2[4] = {4, 5, 6, 7}; vector<int> d1, d2; int k1 = chi(0, 1, 2, 3), k2 = chi(4, 5, 6, 7); add({k1}); frame(w1, P[0], k1, {4, 5, 6, 7}, d1); frame(w2, P[1], k2, {0, 1, 2, 3}, d2);
  for (int w = 0; w < 2; w++) if (argc > 3 + w) for (int i = 0; i < 4; i++) if (argv[3 + w][i] != '?') add({argv[3 + w][i] == '+' ? (w ? d2 : d1)[i] : -(w ? d2 : d1)[i]});
  map<string, int> cls; long all = 0;
  while (S.solve() == 10) { all++; T t; t.p[0] = P[0]; t.p[1] = P[1]; vector<int> block; auto v = [&](int x) { int s = S.val(abs(x)) > 0 ? 1 : -1; if (x < 0) s = -s; block.push_back(-s * x); return s; };
    for (int i = 0; i < 4; i++) { t.d[0][i] = v(d1[i]); t.d[1][i] = v(d2[i]); } t.k2 = v(k2); for (int i = 0; i < 4; i++) for (int j = i + 1; j < 4; j++) for (int k = 0; k < 4; k++) for (int l = k + 1; l < 4; l++) t.s[pr(i, j)][pr(k, l)] = v(chi(i, j, 4 + k, 4 + l));
    string best; for (int e = 0; e < 2; e++) for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) { T u = t; if (a) u = reverse(u, 0); if (b) u = reverse(u, 1); if (e) u = exchange(u); if (u.p[0] > 2 || u.p[1] > 2 || u.p[0] > u.p[1]) continue; string s = text(u); if (best.empty() || s < best) best = s; }
    cls[best]++; add(block); }
  for (auto &c : cls) printf("%s %d\n", c.first.c_str(), c.second); fprintf(stderr, "places %d %d: %ld sign types, %zu classes\n", P[0], P[1], all, cls.size());
}
