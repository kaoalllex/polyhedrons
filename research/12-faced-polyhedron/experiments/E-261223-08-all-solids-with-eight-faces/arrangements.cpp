// count the classes for n = 5..MAX by one-element extension; write the classes of the last n: one line of signs (sorted 4-sets, lexicographic)
#include "arrangements.hpp"
#include <chrono>
int main(int argc, char **argv) {
  int top = atoi(argv[1]); vector<OM> cur(1); cur[0].n = 4; memset(cur[0].chi, 0, sizeof cur[0].chi); cur[0].set(0, 1, 2, 3, 1); auto t0 = chrono::steady_clock::now();
  for (int n = 5; n <= top; n++) {
    unordered_set<u64> seen; vector<OM> next; long all = 0, cells = 0, few = 1L << 60, most = 0;
    for (auto &M : cur) { Extender E(M); long k = E.run([&](const vector<int8_t> &v) { OM N; E.extend(M, v, N); Cells C; C.make(N); cells = max<long>(cells, C.count); if (seen.insert(fingerprint(C)).second) next.push_back(N); }); all += k; few = min(few, k); most = max(most, k); }
    printf("n = %d: %zu classes from %ld extensions (%ld to %ld for one class), %ld cells, %.1f s\n", n, next.size(), all, few, most, cells, chrono::duration<double>(chrono::steady_clock::now() - t0).count()); fflush(stdout); cur.swap(next);
  }
  FILE *f = fopen(argv[2], "w"); for (auto &M : cur) { for (int a = 0; a < M.n; a++) for (int b = a + 1; b < M.n; b++) for (int c = b + 1; c < M.n; c++) for (int d = c + 1; d < M.n; d++) fputc(M.chi[a][b][c][d] > 0 ? '+' : '-', f); fputc('\n', f); } fclose(f);
}
