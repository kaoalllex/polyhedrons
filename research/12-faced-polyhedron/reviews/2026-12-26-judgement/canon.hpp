// Exact normal form of a simple arrangement of planes (uniform oriented matroid of rank 4) up to names, sides and mirror image: the least string of signs over all
// n (n - 1) (n - 2) 2 ways to name the planes along the line of two of them.  With turn (a permutation of the planes) the form also says which planes are exchanged.
#pragma once
#include "../2026-12-24-balanced-planes/arr21.hpp"
#include <string>
static string canon(const OM &A, const vector<int> &turn = {}) {
  const int n = A.n; string best, tail; vector<int> o(n); vector<array<int, 4>> Q;
  for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) for (int c = b + 1; c < n; c++) for (int d = c + 1; d < n; d++) Q.push_back({a, b, c, d});
  string w(Q.size(), 0);
  for (int x = 0; x < n; x++) for (int y = 0; y < n; y++) if (x != y) {
    auto &L = A.chi[x][y]; int r = 0; while (r == x || r == y) r++;
    vector<int> z; for (int i = 0; i < n; i++) if (i != x && i != y && i != r) z.push_back(i);
    sort(z.begin(), z.end(), [&](int i, int j) { return L[i][j] * L[r][i] * L[r][j] > 0; }); z.insert(z.begin(), r); const int m = z.size();      // cyclic order along the line x, y
    for (int s = 0; s < m; s++) for (int dir : {1, -1}) {
      o[0] = x, o[1] = y; for (int i = 0; i < m; i++) o[2 + i] = z[((s + dir * i) % m + m) % m];
      auto g = [&](int a, int b, int c, int d) { return int(A.chi[o[a]][o[b]][o[c]][o[d]]); };
      // sides e and mirror image u, with e[2] = 1, that turn 0 1 2 z, 0 1 3 4, 0 2 3 4 and 1 2 3 4 into +
      int e[MAXN], b1 = g(0, 1, 3, 4), b2 = g(0, 2, 3, 4), b3 = g(1, 2, 3, 4); e[2] = 1; e[1] = b1 * b2; e[0] = b1 * b3;
      int u = b1 * e[0] * e[1] * g(0, 1, 2, 3) * g(0, 1, 2, 4); for (int k = 3; k < n; k++) e[k] = g(0, 1, 2, k) * u * e[0] * e[1];
      bool less = best.empty(), more = false;
      for (size_t i = 0; i < Q.size() && !more; i++) { auto &q = Q[i]; char c = u * g(q[0], q[1], q[2], q[3]) * e[q[0]] * e[q[1]] * e[q[2]] * e[q[3]] > 0 ? '1' : '0'; w[i] = c; if (!less) { if (c > best[i]) more = true; if (c < best[i]) less = true; } }
      if (more) continue;
      string t; if (!turn.empty()) { vector<int> at(n); for (int i = 0; i < n; i++) at[o[i]] = i; for (int i = 0; i < n; i++) t += char('a' + at[turn[o[i]]]); }
      if (less) best = w, tail = t; else if (t < tail) tail = t; } }
  return best + tail; }
