// Random walk through balanced planes around a core with the half-turn (TWO: two half-turns): every cell has at least LB planes on its inner side; exact search with the threshold rule on every new type.
// usage: balw SEED SECONDS SPREAD OUT [LB [LOWMAX]]     LOWMAX: at most this many cells on the lowest level LB
#ifdef TWO
#include "cgeo2.hpp"
#else
#include "cgeo.hpp"
#endif
static Search<N> X; static const int K1 = (N - 4) / 2;
// is x (inner side b + d > a + c) positive on the edge where only the coordinates i, j are not zero, at height j / i = ... (value of coordinate i for coordinate j = 1)
static bool hasx(const vector<V> &P, int i, int j, double h) { if (!(N & 1)) return false; double v = P[N - 1][i] * (h * 1.0000001) + P[N - 1][j]; return v < 0; }
int main(int argc, char **a) { setup(X); mt19937_64 R(atol(a[1])); double lim = atof(a[2]), sp = atof(a[3]); FILE *out = fopen(a[4], "a"); int LB = argc > 5 ? atoi(a[5]) : (N & 1) ? (N - 5) / 2 : N / 2 - 2; int LOW = argc > 6 ? atoi(a[6]) : 1 << 30; normal_distribution<double> G; uniform_real_distribution<double> U; auto t0 = chrono::steady_clock::now(); auto now = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
#ifndef TWO
  ONLY = 0; if (N & 1) ONLY = 1 << K;      // all sheets p = (+ + - -) are of type D (the other choice is another point of the same space), x has the solid on the side b + d > a + c
#endif
  const int sg = (N & 1) ? 1 << (N - 1) : 0; static Cells C; int low = 0;
  auto energy = [&](const OM &A) { C.make(A); long e = 0; low = 0; for (int q : C.rep) { int k = __builtin_popcount(q ^ sg); k = min(k, N - k); if (k < LB) e += LB - k; else if (k == LB) low++; } return e + (low > LOW ? (low - LOW) * .5 : 0.); };
  auto fix = [](array<double, 4> &r) { double m = (r[0] + r[1] + r[2] + r[3]) / 4; for (double &x : r) x -= m; };
  // on the four middle edges of the core at most DIP sheets fewer than at the ends (0: no rule)
  int DIP = getenv("DIP") ? atoi(getenv("DIP")) : 0;
  auto dips = [&](const Log &q) { if (!DIP) return 0; auto P = planes(q); int bad = 0; static const int E[4][2] = {{1, 3}, {1, 2}, {0, 3}, {0, 2}}; for (auto &e : E) { int i = e[0], j = e[1]; pair<double, int> s[N]; int m = 0, c = 0; for (int p = 4; p < N; p++) { double x = P[p][i], y = P[p][j]; int sg = (N & 1) && p == N - 1 ? -1 : 1; if (x * y < 0) { s[m++] = {-y / x, x * sg > 0 ? 1 : -1}; c += y * sg > 0; } else c += x * sg > 0; } sort(s, s + m); int b = c; if (N & 1) { } int top = c; for (int k = 0; k < m; k++) top += s[k].second; int need = min(b, top) - DIP, run = c; (void)need; for (int k = 0; k < m; k++) { run += s[k].second; int lim = K1 + (hasx(P, i, j, k < m ? s[k].first : 0) ? 1 : 0) - DIP; if (run < lim) bad += lim - run; } } return bad; };
  Log l; long steps = 0, runs = 0, reached = 0, types = 0, hits = 0; double e = 1e9, search = 0, worst = 0; unordered_set<u64> seen; map<int, array<long, 2>> bylow; map<int, int> genus; int idle = 1 << 30, inside = 0; double T = 1;
  while (now() < lim) { if (idle > 4000 || inside > 600) { runs++; idle = inside = 0; T = 3; OM A; do { for (auto &r : l) { for (double &x : r) x = sp * G(R); fix(r); } } while (!make(planes(l), A)); e = energy(A) + 2 * dips(l); }
    steps++; idle++; T = max(.25, T * .999); Log q = l; int j = R() % K; double u = U(R); if (u < .05) for (double &x : q[j]) x = sp * G(R); else { double w = exp(log(.02) + U(R) * log(80.)); if (u < .5) q[j][R() % 4] += w * G(R); else for (double &x : q[j]) x += w * G(R); } fix(q[j]); double pr = 0; for (double x : q[j]) pr = max(pr, fabs(x)); if (pr > 8) continue;
    OM A; if (!make(planes(q), A)) continue; double f = energy(A) + 2 * dips(q); if (f > e && U(R) > exp((e - f) / T)) continue; if (f == 0 && e > 0) reached++; l = q; e = f; if (e > 0) continue; idle = 0; inside++;
    u64 h = 0; for (int x = 0; x < N; x++) for (int b = x + 1; b < N; b++) for (int c = b + 1; c < N; c++) for (int d = c + 1; d < N; d++) h = mix(h * 2 + (A.chi[x][b][c][d] > 0) + 0x9e3779b97f4a7c15ULL); if (!seen.insert(h).second) continue; types++; int lw = low; double t = now(); int got = 0; X.budget = 0; string cells;
#ifdef TWO
    { X.halt = false; X.geometry(A); X.mem.clear(); X.classes(); X.lineorbits(); X.setbudget(0); X.force0.clear(); X.force1.clear(); int u = 0, d = 0; for (int o = 0; o < K; o++) { int f = 4 + 4 * o; d |= 1 << f | 1 << (f + 2); u |= 1 << (f + 1) | 1 << (f + 3); } if (X.idx[(1 << N) - 1] < 0) { for (int c = 0; c < X.NC; c++) { int m = X.mask[c], core = m & 15, cnt = __builtin_popcount(m & (u | d)), s = m & (u | d), ke = (N - 4) / 2; if (__builtin_popcount(core) <= 2) X.force0.push_back(c); else { if (s == u) { if (core == 15) X.force1.push_back(c); if (core == 14 || core == 13) X.force0.push_back(c); } if (s == d) { if (core == 15) X.force1.push_back(c); if (core == 11 || core == 7) X.force0.push_back(c); } if (core == 15) { if (cnt >= ke) X.force1.push_back(c); if (cnt <= ke - 3) X.force0.push_back(c); } else if (cnt <= ke - 2) X.force0.push_back(c); } }
        X.one(0, [&](const Search<N>::St &s) { auto r = X.test(A, s.I); if (r.discs && r.corners && r.bounded) { genus[r.genus2 / 2]++; if (!got++) for (int c = 0; c < X.NC; c++) if (s.I.has(c)) cells += " " + to_string(X.mask[c]); } }); } }
#else
    coreall(X, A, true, [&](const Search<N>::St &s) { auto r = X.test(A, s.I); if (r.discs && r.corners && r.bounded) { genus[r.genus2 / 2]++; if (!got++) for (int c = 0; c < X.NC; c++) if (s.I.has(c)) cells += " " + to_string(X.mask[c]); } });
#endif
    t = now() - t; search += t; worst = max(worst, t); bylow[lw][0]++; if (got) { hits++; bylow[lw][1]++; fprintf(out, "%s | 1,1,1,1 |%s\n", text(planes(l)).c_str(), cells.c_str()); fflush(out); if (hits <= 3) { printf("  solid with %d faces after %.1f s\n", N, now()); fflush(stdout); } } }
  printf("%d planes, balanced (lowest level %d), seed %s: %.0f s, %ld steps, %ld runs, %ld reached balance, %ld types, %ld with a solid, search %.4f s each, slowest %.2f s; types / solids by cells on the lowest level:", N, LB, a[1], now(), steps, runs, reached, types, hits, search / max(types, 1L), worst); int z = 0; for (auto [k, v] : bylow) if (z++ < 14 || v[1]) printf(" %d:%ld/%ld", k, v[0], v[1]); printf("; genus"); for (auto [g, c] : genus) printf(" %d:%d", g, c); puts(""); }
