// Step 1: a solid with n0 = PLANES - 2 planes and a half-turn (its type kept), plus one pair of sheets; exact search with at most B missing pair orbits.
// usage: nearN BASES SEED SECONDS OUT [ONE]    env: B (1), RULES (1: outside the old solid and outside both new sheets everything is empty), LIM nodes
#include "../2026-12-24-balanced-planes/cgeo.hpp"
#include <fstream>
#include <sstream>
static Search<N> X;
int main(int argc, char **a) {
  setup(X); const int n0 = N - 2, K0 = K - 1; auto env = [](const char *n, double d) { return getenv(n) ? atof(getenv(n)) : d; };
  int BUD = env("B", 1), RULES = env("RULES", 1); long LIM = env("LIM", 0); double WIDE = env("WIDE", 1.5), MOVE = env("MOVE", .3); bool BAL = env("BAL", 0);
  ifstream f(a[1]); string line; vector<vector<V>> B; vector<vector<char>> BC; vector<int> SIDE;
  while (getline(f, line)) { stringstream ss(line); int m; if (!(ss >> m) || m != n0) continue; vector<V> P; string t; while ((int)P.size() < n0 && ss >> t) { V v; if (sscanf(t.c_str(), "%lf,%lf,%lf,%lf", &v[0], &v[1], &v[2], &v[3]) != 4) break; P.push_back(v); }
    vector<string> part; stringstream w(line); string u; while (getline(w, u, '|')) part.push_back(u); if (part.size() < 4) continue; vector<char> s(1 << n0, 0); stringstream c(part[2]); int q; while (c >> q) s[q] = 1; B.push_back(P); BC.push_back(s); SIDE.push_back(atoi(part[3].c_str())); }
  mt19937_64 R(atol(a[2])); double lim = atof(a[3]); FILE *out = fopen(a[4], "a"); int one = argc > 5 ? atoi(a[5]) : -1; normal_distribution<double> G; uniform_real_distribution<double> U;
  auto t0 = chrono::steady_clock::now(); auto now = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
  auto basechi = [&](const Log &l) { auto P = planes(l); vector<int8_t> r; for (auto &v : P) { double m = 0; for (double x : v) m = max(m, fabs(x)); for (double &x : v) x /= m; } for (int i = 0; i < n0; i++) for (int j = i + 1; j < n0; j++) for (int k = j + 1; k < n0; k++) for (int q = k + 1; q < n0; q++) { double d = det4(P[i], P[j], P[k], P[q]); r.push_back(fabs(d) < 1e-12 ? 0 : d > 0 ? 1 : -1); } return r; };
  auto fix = [](array<double, 4> &r) { double m = (r[0] + r[1] + r[2] + r[3]) / 4; for (double &x : r) x -= m; };
  int nb = B.size(); vector<Log> cur(nb); vector<vector<int8_t>> ref(nb); for (int i = 0; i < nb; i++) { for (int j = 0; j < K0; j++) for (int c = 0; c < 4; c++) cur[i][j][c] = log(fabs(B[i][4 + 2 * j][c])); for (int j = 0; j < K0; j++) fix(cur[i][j]); cur[i][K0] = {0, 0, 0, 0}; ref[i] = basechi(cur[i]); }
  unordered_set<u64> seen; long types = 0, tried = 0, nears = 0, neartypes = 0, cuts = 0, unb = 0; double ts = 0; map<int, long> miss; map<int, array<long, 2>> per; vector<long> genus(60);
  while (now() < lim) { int b = one >= 0 ? one : R() % nb; Log &l = cur[b];
    if (U(R) < MOVE) for (int t = 0; t < 20; t++) { Log q = l; int j = R() % K0; double z = exp(log(.01) + U(R) * log(200.)); if (U(R) < .5) q[j][R() % 4] += z * G(R); else for (double &x : q[j]) x += z * G(R); fix(q[j]); double pr = 0; for (double x : q[j]) pr = max(pr, fabs(x)); if (pr > 8) continue; if (basechi(q) == ref[b]) l = q; }
    // the new sheet: near the range of the old ones
    double lo[4], hi[4]; for (int c = 0; c < 4; c++) { lo[c] = 1e9; hi[c] = -1e9; for (int j = 0; j < K0; j++) { lo[c] = min(lo[c], min(l[j][c], l[j][(c + 2) % 4])); hi[c] = max(hi[c], max(l[j][c], l[j][(c + 2) % 4])); } }
    Log q = l; for (int c = 0; c < 4; c++) q[K0][c] = lo[c] - WIDE + U(R) * (hi[c] - lo[c] + 2 * WIDE); fix(q[K0]); auto P = planes(q); OM A; if (!make(P, A)) continue; tried++;
    int sg = SIDE[b] | (R() & 1 ? 3 << (4 + 2 * K0) : 0);
    // sides: sigma bits are set for sheets with the solid on the negative side; in core coordinates type U = bit set for 4 + 2j
    if (BAL) { bool ok = true; for (int x = 0; x < N && ok; x++) for (int y = x + 1; y < N && ok; y++) for (int z = y + 1; z < N && ok; z++) { int p = 0; for (int d = 0; d < N; d++) if (A.chi[x][y][z][d] > 0) p |= 1 << d; int k = __builtin_popcount((p ^ sg) & ~(1 << x | 1 << y | 1 << z)); ok = k >= (N - 4) / 2 - BAL + 1 && k <= (N - 2) / 2 + BAL - 1; } if (!ok) { unb++; continue; } }
    u64 h = sg; for (int x = 0; x < N; x++) for (int y = x + 1; y < N; y++) for (int c = y + 1; c < N; c++) for (int d = c + 1; d < N; d++) h = mix(h * 2 + (A.chi[x][y][c][d] > 0) + 0x9e3779b97f4a7c15ULL); if (!seen.insert(h).second) continue; types++; per[b][0]++;
    ONLY = 0; for (int o = 0; o < K; o++) if (sg >> (4 + 2 * o) & 1) ONLY |= 1 << o;
    if (RULES) X.extra = [&](Search<N> &Y) { const int low = (1 << n0) - 1, snew = ((1 << N) - 1) & ~low; for (int c = 0; c < Y.NC; c++) { int m = Y.mask[c]; bool in = BC[b][m & low]; int z = m ^ sg; if (!in && !(z & snew)) Y.force0.push_back(c); if (RULES > 1 && in && (z & snew) == snew) Y.force1.push_back(c); } }; else X.extra = nullptr;
    X.budget = BUD; X.halt = X.cut = false; X.nodes = 0; X.limit = LIM; int got = 0; double t = now(); vector<string> res;
    coreall(X, A, true, [&](const Search<N>::St &st) { auto r = X.test(A, st.I); if (!(r.discs && r.corners && r.bounded)) return; got++; nears++; miss[X.L - r.pairs]++; if (r.genus2 >= 0 && r.genus2 / 2 < 60) genus[r.genus2 / 2]++;
      string c; for (int i = 0; i < X.NC; i++) if (st.I.has(i)) c += " " + to_string(X.mask[i]); string g; for (int i = 0; i < X.L; i++) if (st.gone >> i & 1) g += " " + to_string(X.pa[i]) + "-" + to_string(X.qa[i]); res.push_back(c + " | " + to_string(X.sigma) + " |" + g); });
    ts += now() - t; if (X.cut) cuts++; X.halt = false; if (got) { neartypes++; per[b][1]++; for (auto &c : res) fprintf(out, "%s | 1,1,1,1 |%s | base %d\n", text(P).c_str(), c.c_str(), b); fflush(out); } }
  printf("%d = %d + pair, seed %s: %.0f s, %ld places, %ld not balanced, %ld types, %ld searches cut, %.3f ms each; %ld types with a near-solid, %ld near-solids; missing pairs:", N, n0, a[2], now(), tried, unb, types, cuts, 1000 * ts / max(types, 1L), neartypes, nears); for (auto [m, c] : miss) printf(" %d:%ld", m, c); printf("; genus"); for (int g = 0; g < 60; g++) if (genus[g]) printf(" %d:%ld", g, genus[g]); printf("; by base"); int z = 0; for (auto [b, w] : per) if (z++ < 30) printf(" %d:%ld/%ld", b, w[1], w[0]); puts(""); }
