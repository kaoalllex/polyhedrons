// All solids with pairwise adjacent faces on given planes, with the search of E-261223-10.  Built and called by on_planes.py, which defines PLANES.
// usage: on_planes FILE    FILE: one line with the signs of all determinants of four planes.  Prints "sides S cells ..." for every solid.
#include "search.hpp"
int main(int, char **a) { static Search<PLANES> X; static char line[10000]; FILE *f = fopen(a[1], "r"); if (!f || !fgets(line, sizeof line, f)) return 1; OM A = read_om(PLANES, line);
  X.all(A, [&](const Search<PLANES>::St &s) { auto r = X.test(A, s.I); if (!r.discs || !r.corners || !r.bounded) return; printf("sides %d cells", X.sigma); for (int c = 0; c < X.NC; c++) if (s.I.has(c)) printf(" %d", X.mask[c]); puts(""); }); }
