// All partitions of N planes into K bundles such that every choice of planes from different bundles gives the same sign (planes may be turned; infinity is a bundle of its own).
// usage: bundles N K < signs      a line of signs: a b c d sign, a < b < c < d <= N, N = infinity; output: one partition per line, then the number
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <map>
#include <vector>
using namespace std;
int n; static signed char X[26][26][26][26];
int main(int argc, char **argv) {
  n = atoi(argv[1]); int K = atoi(argv[2]); bool proj = false; int a, b, c, d, s; vector<int> t(4);
  while (scanf("%d %d %d %d %d", &a, &b, &c, &d, &s) == 5) { int v[4] = {a, b, c, d}, p[4] = {0, 1, 2, 3}; do { int inv = 0; for (int i = 0; i < 4; i++) for (int j = i + 1; j < 4; j++) inv += p[i] > p[j]; X[v[p[0]]][v[p[1]]][v[p[2]]][v[p[3]]] = inv & 1 ? -s : s; } while (next_permutation(p, p + 4)); }
  vector<vector<int>> B; vector<int> rel(n + 1, 1); long count = 0; map<vector<int>, long> sizes;
  auto fits = [&](int p, int b0, int r) {        // p joins bundle b0 with orientation r: all transversals through p agree with those through the first plane of the bundle, and exchanging other members does not matter
    vector<vector<int>> L; for (size_t i = 0; i < B.size(); i++) if ((int)i != b0) L.push_back(B[i]); if (!proj) L.push_back({n}); int m = L.size();
    for (int i = 0; i < m; i++) for (int j = i + 1; j < m; j++) for (int k = j + 1; k < m; k++) { int want = 0; if (b0 < (int)B.size() && !B[b0].empty()) want = X[B[b0][0]][L[i][0]][L[j][0]][L[k][0]] * r;
      for (int x : L[i]) for (int y : L[j]) for (int z : L[k]) { int v = X[p][x][y][z] * rel[x] * rel[y] * rel[z]; if (!want) want = v; if (v != want) return false; } }
    return true; };
  function<void(int)> go = [&](int p) {
    if (K - (int)B.size() > n - p) return;
    if (p == n) { count++; vector<int> z; for (auto &x : B) z.push_back(x.size()); sort(z.rbegin(), z.rend()); sizes[z]++; if (count <= 100000) { for (auto &x : B) { printf(" ("); for (size_t i = 0; i < x.size(); i++) printf("%s%d", i ? " " : "", x[i]); printf(")"); } printf("\n"); } return; }
    for (int b0 = 0; b0 < (int)B.size(); b0++) for (int r = 1; r >= -1; r -= 2) if (fits(p, b0, r)) { rel[p] = r; B[b0].push_back(p); go(p + 1); B[b0].pop_back(); rel[p] = 1; }
    if ((int)B.size() < K) { if (fits(p, B.size(), 1)) { B.push_back({p}); go(p + 1); B.pop_back(); } }
  };
  go(0); printf("K = %d%s: %ld partitions", K, proj ? " projective" : "", count); for (auto &z : sizes) { printf("  ["); for (int x : z.first) printf(" %d", x); printf(" ]: %ld", z.second); } printf("\n");
}
