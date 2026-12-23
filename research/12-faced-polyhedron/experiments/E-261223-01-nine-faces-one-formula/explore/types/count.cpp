#include "om.hpp"
#include <chrono>
int main(int argc, char **argv) {
  init(); auto t0 = chrono::steady_clock::now(); auto sec = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
  for (int n = 5; n <= 8; n++) printf("n = %d: %zu classes, %.1f s\n", n, classes(n).size(), sec());
  auto P = classes(8); long total = 0, accepted = 0; double mass = 0; int step = argc > 1 ? atoi(argv[1]) : 100;     // sample of parents
  t0 = chrono::steady_clock::now(); int used = 0;
  for (size_t i = 0; i < P.size(); i += step) { OM M = decode(8, P[i]); uint64_t f[9]; invariant(M, f); int aut; canonical(M, f, &aut); used++; Extender(M).run([&](const s8 *q) { total++; mass += 1.0 / aut; OM N = extend(M, q); uint64_t g[9]; invariant(N, g); bool ok = true; for (int e = 0; e < 8; e++) if (g[e] < g[8]) ok = false; accepted += ok; }); }
  printf("parents %d of %zu: %ld extensions, %ld accepted, mass/9 %.1f, scaled to all parents: extensions %.4g, accepted %.4g, mass/9 %.6g; %.1f s\n", used, P.size(), total, accepted, mass / 9, double(total) * P.size() / used, double(accepted) * P.size() / used, mass / 9 * P.size() / used, sec());
}
