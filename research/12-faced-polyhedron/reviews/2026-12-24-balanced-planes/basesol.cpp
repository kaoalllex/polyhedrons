// all solids (half-turn, core, threshold rule) on given planes in core coordinates; one line for every solid: planes | infinity | cells | planes with the solid on the negative side.  usage: THR=1 basesol FILE > OUT
#include "cgeo.hpp"
#include <fstream>
#include <sstream>
static Search<N> X;
int main(int, char **a) { setup(X); ifstream f(a[1]); string line; while (getline(f, line)) { stringstream ss(line); int n0; if (!(ss >> n0) || n0 != N) continue; vector<V> P; string t; while ((int)P.size() < n0 && ss >> t) { V v; if (sscanf(t.c_str(), "%lf,%lf,%lf,%lf", &v[0], &v[1], &v[2], &v[3]) != 4) break; P.push_back(v); } OM A; if (!make(P, A)) continue; X.budget = 0; X.halt = false; coreall(X, A, true, [&](const Search<N>::St &s) { auto r = X.test(A, s.I); if (!(r.discs && r.corners && r.bounded)) return; printf("%s | 1,1,1,1 |", text(P).c_str()); for (int c = 0; c < X.NC; c++) if (s.I.has(c)) printf(" %d", X.mask[c]); printf(" | %d\n", X.sigma); }); } }
