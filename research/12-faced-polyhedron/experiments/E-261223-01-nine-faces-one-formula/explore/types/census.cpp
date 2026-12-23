#include "solve.hpp"
#include <chrono>
int main(int argc, char **argv) {           // census N: all solutions of all arrangements of N <= 8 planes
  init(); tables(); Solver::weights(); int n = atoi(argv[1]); auto P = classes(n); auto t0 = chrono::steady_clock::now(); auto sec = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
  printf("patterns %d, classes %zu\n", goodpatterns, P.size()); long nodes = 0, sol = 0, mx = 0; int with = 0;
  for (size_t i = 0; i < P.size(); i++) { Solver s; s.solve(decode(n, P[i])); if (!i) printf("%s\n", s.A.check().c_str()); nodes += s.nodes; mx = max(mx, s.nodes); sol += s.solutions; if (s.solutions) { with++; if (n < 8 || with <= 30) printf("class %zu: %ld solutions, %ld nodes\n", i, s.solutions, s.nodes); } }
  printf("n = %d: %ld solutions in %d classes; nodes %ld (%.1f per class, at most %ld), %.3f s, %.1f us per class, %.2f us per node\n", n, sol, with, nodes, double(nodes) / P.size(), mx, sec(), 1e6 * sec() / P.size(), 1e6 * sec() / nodes);
}
