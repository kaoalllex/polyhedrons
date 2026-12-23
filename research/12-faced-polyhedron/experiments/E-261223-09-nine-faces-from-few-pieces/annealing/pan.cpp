// Annealing over planes and a few convex pieces: the solid is the union of M pieces, each cut out by a few of its own face planes, always on their positive side.
// usage: pan N M SECONDS SEED [STEPS THI TLO]     prints every solid found: planes, pieces      env: BIG largest piece (5), ONE=1 stop at the first
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <vector>
using namespace std;
typedef uint32_t U; typedef uint64_t W;
static int n, m, big = 5, NT, NL; static double wb = 1, wo = 1, w3 = 0, wl = 1, pt = 0.3;
static int tid[16][16][16], lid[16][16], tri[560][3], ln[120][2];
static uint8_t sup[8], ok8[256], corner8[256], edge8[256];               // sup[r]: octants that contain the bits r; edge8: bit 2 a + s = an edge along axis a on the side s
static bool allowed(int p) {
  auto connected = [](int s) { if (!s) return true; int seen = s & -s; for (;;) { int next = seen; for (int i = 0; i < 8; i++) if (seen >> i & 1) for (int k = 0; k < 3; k++) if (s >> (i ^ 1 << k) & 1) next |= 1 << (i ^ 1 << k); if (next == seen) return seen == s; seen = next; } };
  if (!connected(p) || !connected(255 ^ p)) return false;
  for (int k = 0; k < 3; k++) { int u = 1 << (k + 1) % 3, w = 1 << (k + 2) % 3, z = 1 << k; int q[4] = {0, u, w, u | w}; bool act[4]; for (int i = 0; i < 4; i++) act[i] = (p >> q[i] & 1) != (p >> (q[i] | z) & 1); if (act[0] == act[3] && act[1] == act[2] && act[0] != act[1]) return false;
    for (int s = 0; s < 2; s++) { bool c[4]; for (int i = 0; i < 4; i++) c[i] = p >> (q[i] | (s ? z : 0)) & 1; if (c[0] == c[3] && c[1] == c[2] && c[0] != c[1]) return false; } }
  return true;
}
static void tables() {
  for (int r = 0; r < 8; r++) { sup[r] = 0; for (int o = 0; o < 8; o++) if ((o & r) == r) sup[r] |= 1 << o; }
  for (int p = 0; p < 256; p++) { ok8[p] = allowed(p); edge8[p] = 0; bool all = ok8[p]; for (int a = 0; a < 3; a++) { int e = 0; for (int s = 0; s < 2; s++) { int c = 0; for (int o = 0; o < 8; o++) if ((o >> a & 1) == s && (p >> o & 1)) c++; if (c & 1) { edge8[p] |= 1 << (2 * a + s); e++; } } if (e != 1) all = false; } corner8[p] = all; }
  for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) { lid[i][j] = lid[j][i] = NL; ln[NL][0] = i; ln[NL++][1] = j; for (int k = j + 1; k < n; k++) { tri[NT][0] = i; tri[NT][1] = j; tri[NT][2] = k; tid[i][j][k] = tid[i][k][j] = tid[j][i][k] = tid[j][k][i] = tid[k][i][j] = tid[k][j][i] = NT++; } }
}
struct State {
  double h[16][4]; U T[64]; W lo[256], hi[256]; double P[560][4]; U pos[560]; double dir[120][3]; U inf[120];             // P: corner points with positive last coordinate; pos: planes above which they lie; inf: planes whose normal goes along dir
  uint8_t pat[560];
  void copy(const State &o) { memcpy(h, o.h, sizeof(h[0]) * n); memcpy(T, o.T, sizeof(U) * m); memcpy(P, o.P, sizeof(P[0]) * NT); memcpy(pos, o.pos, sizeof(U) * NT); memcpy(dir, o.dir, sizeof(dir[0]) * NL); memcpy(inf, o.inf, sizeof(U) * NL); }
  void point(int t) {
    const double *a = h[tri[t][0]], *b = h[tri[t][1]], *c = h[tri[t][2]]; double x = b[1] * c[2] - b[2] * c[1], y = b[2] * c[0] - b[0] * c[2], z = b[0] * c[1] - b[1] * c[0], w = a[0] * x + a[1] * y + a[2] * z; double *p = P[t];
    double u[3] = {c[0] * a[1] - c[1] * a[0], c[0] * a[2] - c[2] * a[0], c[1] * a[2] - c[2] * a[1]}, v[3] = {a[0] * b[1] - a[1] * b[0], a[0] * b[2] - a[2] * b[0], a[1] * b[2] - a[2] * b[1]};
    // solution of a x = -a3, b x = -b3, c x = -c3 by Cramer: x = -(a3 (b x c) + b3 (c x a) + c3 (a x b)) / w
    double ca[3] = {-u[2], u[1], -u[0]}, ab[3] = {v[2], -v[1], v[0]}; ca[0] = c[1] * a[2] - c[2] * a[1]; ca[1] = c[2] * a[0] - c[0] * a[2]; ca[2] = c[0] * a[1] - c[1] * a[0]; ab[0] = a[1] * b[2] - a[2] * b[1]; ab[1] = a[2] * b[0] - a[0] * b[2]; ab[2] = a[0] * b[1] - a[1] * b[0];
    double s = w > 0 ? 1 : -1; p[0] = -s * (a[3] * x + b[3] * ca[0] + c[3] * ab[0]); p[1] = -s * (a[3] * y + b[3] * ca[1] + c[3] * ab[1]); p[2] = -s * (a[3] * z + b[3] * ca[2] + c[3] * ab[2]); p[3] = s * w;
  }
  bool above(int i, int t) const { const double *p = P[t], *a = h[i]; return a[0] * p[0] + a[1] * p[1] + a[2] * p[2] + a[3] * p[3] > 0; }
  void line(int l) { const double *a = h[ln[l][0]], *b = h[ln[l][1]]; double *d = dir[l]; d[0] = a[1] * b[2] - a[2] * b[1]; d[1] = a[2] * b[0] - a[0] * b[2]; d[2] = a[0] * b[1] - a[1] * b[0]; }
  void all() { for (int p = 0; p < n; p++) moved(p, p == 0); }
  void moved(int p, bool every = false) {
    if (every) { for (int t = 0; t < NT; t++) { point(t); pos[t] = 0; for (int i = 0; i < n; i++) if (i != tri[t][0] && i != tri[t][1] && i != tri[t][2] && above(i, t)) pos[t] |= 1u << i; } for (int l = 0; l < NL; l++) { line(l); inf[l] = 0; for (int i = 0; i < n; i++) if (i != ln[l][0] && i != ln[l][1] && h[i][0] * dir[l][0] + h[i][1] * dir[l][1] + h[i][2] * dir[l][2] > 0) inf[l] |= 1u << i; } return; }
    for (int t = 0; t < NT; t++) if (tri[t][0] == p || tri[t][1] == p || tri[t][2] == p) { point(t); U q = 0; for (int i = 0; i < n; i++) if (i != tri[t][0] && i != tri[t][1] && i != tri[t][2] && above(i, t)) q |= 1u << i; pos[t] = q; } else pos[t] = above(p, t) ? pos[t] | 1u << p : pos[t] & ~(1u << p);
    for (int l = 0; l < NL; l++) if (ln[l][0] == p || ln[l][1] == p) { line(l); U q = 0; for (int i = 0; i < n; i++) if (i != ln[l][0] && i != ln[l][1] && h[i][0] * dir[l][0] + h[i][1] * dir[l][1] + h[i][2] * dir[l][2] > 0) q |= 1u << i; inf[l] = q; } else inf[l] = h[p][0] * dir[l][0] + h[p][1] * dir[l][1] + h[p][2] * dir[l][2] > 0 ? inf[l] | 1u << p : inf[l] & ~(1u << p);
  }
  void pieces() {                                        // lo, hi: the pieces that have a plane among the given ones (two bytes of a set of planes)
    W has[16] = {0}; for (int k = 0; k < m; k++) for (U t = T[k]; t; t &= t - 1) has[__builtin_ctz(t)] |= W(1) << k;
    lo[0] = hi[0] = 0; for (int i = 0; i < 8; i++) for (int x = 0; x < 1 << i; x++) { lo[x | 1 << i] = lo[x] | has[i]; if (i + 8 < n || x == 0) hi[x | 1 << i] = hi[x] | (i + 8 < 16 ? has[i + 8] : 0); } }
  W hit(U q) const { return lo[q & 255] | hi[q >> 8 & 255]; }
  int missing, loops, bad, open;
  double energy(double most = 1e9) {                     // stops early when the energy is surely above most
    bad = open = missing = loops = 0; U full = (1u << n) - 1;
    const W every = m == 64 ? ~W(0) : (W(1) << m) - 1;
    for (int l = 0; l < NL; l++) { U e = 1u << ln[l][0] | 1u << ln[l][1]; if (hit(full & ~inf[l] & ~e) != every) open++; if (hit(inf[l] & ~e) != every) open++; }
    if (wo * open > most) return 1e9;
    static uint8_t adj[120]; memset(adj, 0, NL); int V = 0; static int cs[560];
    for (int t = 0; t < NT; t++) { int a = tri[t][0], b = tri[t][1], c = tri[t][2]; U e = 1u << a | 1u << b | 1u << c; W v = every & ~hit(full & ~pos[t] & ~e), A = hit(1u << a), B = hit(1u << b), D = hit(1u << c); int p = 0;
      if (v) { W na = v & ~A, nb = v & ~B; if (na & ~B & ~D) p |= 255; else { if (nb & ~D) p |= 0xaa; if (na & ~D) p |= 0xcc; if (na & ~B) p |= 0xf0; if (v & ~D) p |= 0x88; if (nb) p |= 0xa0; if (na) p |= 0xc0; p |= 0x80; } }
      pat[t] = p; if (!ok8[p]) bad++; else if (corner8[p]) { cs[V++] = t; adj[lid[b][c]] = adj[lid[a][c]] = adj[lid[a][b]] = 1; } }
    for (int l = 0; l < NL; l++) missing += !adj[l];
    if (missing + wb * bad + wo * open > most) return 1e9;
    if (bad || open) {                                  // pieces of the boundary of every face: corners joined along every interval of a line with an odd number of solid quarters
      static int up[560][3]; static uint8_t use[560]; for (int t = 0; t < NT; t++) { up[t][0] = up[t][1] = up[t][2] = t; use[t] = 0; }
      auto slot = [&](int t, int pl) { return tri[t][0] == pl ? 0 : tri[t][1] == pl ? 1 : 2; };
      auto root = [&](int t, int pl) { for (;;) { int &u = up[t][slot(t, pl)]; if (u == t) return t; int w = up[u][slot(u, pl)]; u = w; t = w; } };
      static double fac[560]; for (int t = 0; t < NT; t++) fac[t] = 1 / P[t][3];
      for (int l = 0; l < NL; l++) { int i = ln[l][0], j = ln[l][1]; pair<double, int> o[16]; int c = 0; const double *d = dir[l]; for (int k = 0; k < n; k++) if (k != i && k != j) { int t = tid[i][j][k]; const double *p = P[t]; o[c++] = {(d[0] * p[0] + d[1] * p[1] + d[2] * p[2]) * fac[t], t}; } sort(o, o + c);
        for (int x = 0; x + 1 < c; x++) { int t = o[x].second, u = o[x + 1].second, k = tri[t][0] + tri[t][1] + tri[t][2] - i - j; int s = inf[l] >> k & 1; if (!(edge8[pat[t]] >> (2 * slot(t, k) + s) & 1)) continue;      // the interval after t lies on the side s of the third plane
          for (int pl : {i, j}) { use[t] |= 1 << slot(t, pl); use[u] |= 1 << slot(u, pl); int a = root(t, pl), b = root(u, pl); if (a != b) up[a][slot(a, pl)] = b; } } }
      int faces[16] = {0}; for (int t = 0; t < NT; t++) for (int c = 0; c < 3; c++) if ((use[t] >> c & 1) && up[t][c] == t) faces[tri[t][c]]++;
      for (int i = 0; i < n; i++) loops += faces[i] ? faces[i] - 1 : 2; double x = missing + wb * bad + wo * open + wl * loops; return x > most ? 1e9 : x; }
    // boundary cycles of every plane: link the corners along every line
    static int link[560][3]; static int cnt[120]; static pair<double, int> on[120][16]; memset(cnt, 0, sizeof(int) * NL);
    for (int x = 0; x < V; x++) { int t = cs[x]; for (int ax = 0; ax < 3; ax++) { int l = lid[tri[t][(ax + 1) % 3]][tri[t][(ax + 2) % 3]]; const double *d = dir[l], *p = P[t]; on[l][cnt[l]++] = {(d[0] * p[0] + d[1] * p[1] + d[2] * p[2]) / p[3], t * 3 + ax}; } }
    for (int l = 0; l < NL; l++) { sort(on[l], on[l] + cnt[l]); for (int i = 0; i + 1 < cnt[l]; i += 2) { int x = on[l][i].second, y = on[l][i + 1].second; link[x / 3][x % 3] = y / 3; link[y / 3][y % 3] = x / 3; } }
    static uint8_t seen[560]; memset(seen, 0, NT); int faces[16] = {0};
    for (int x = 0; x < V; x++) for (int c0 = 0; c0 < 3; c0++) if (!(seen[cs[x]] >> c0 & 1)) {        // walk around the plane number c0 of this corner
      int pl = tri[cs[x]][c0], t = cs[x], ax = (c0 + 1) % 3; faces[pl]++;
      for (;;) { int c = tri[t][0] == pl ? 0 : tri[t][1] == pl ? 1 : 2; if (seen[t] >> c & 1) break; seen[t] |= 1 << c; if (ax == c) ax = (c + 1) % 3; int u = link[t][ax]; int along = tri[t][3 - c - ax];                          // the edge along axis ax lies on the planes pl and "along"
        int cu = tri[u][0] == pl ? 0 : tri[u][1] == pl ? 1 : 2, au = tri[u][0] == along ? 0 : tri[u][1] == along ? 1 : 2; t = u; ax = au; (void)cu; } }
    for (int i = 0; i < n; i++) loops += faces[i] ? faces[i] - 1 : 2;
    double x = missing + wl * loops; return x > most ? 1e9 : x;
  }
};
int main(int argc, char **argv) {
  n = atoi(argv[1]); m = atoi(argv[2]); double limit = atof(argv[3]); unsigned seed = atoi(argv[4]); long steps = argc > 5 ? atol(argv[5]) : 200000; double hi = argc > 6 ? atof(argv[6]) : 1.0, lo = argc > 7 ? atof(argv[7]) : 0.25; if (getenv("BIG")) big = min(atoi(getenv("BIG")), n - 1); if (getenv("W")) sscanf(getenv("W"), "%lf,%lf,%lf,%lf,%lf", &wb, &wo, &w3, &wl, &pt);
  tables(); mt19937_64 g(seed); normal_distribution<double> N; uniform_real_distribution<double> R; auto start = chrono::steady_clock::now(); auto sec = [&] { return chrono::duration<double>(chrono::steady_clock::now() - start).count(); };
  auto unit = [&](double *a) { double s = sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2]); for (int i = 0; i < 4; i++) a[i] /= s; }; long found = 0, runs = 0, evals = 0; double bestall = 1e9; static State S, Q; vector<int> hist(200);
  if (getenv("START")) {                                // energy of given solids: one line = n planes, then the pieces as letters
    FILE *f = fopen(getenv("START"), "r"); static char w[4096]; bool any = true; while (any) { any = false; for (int i = 0; i < n; i++) if (fscanf(f, " %lf,%lf,%lf,%lf", &S.h[i][0], &S.h[i][1], &S.h[i][2], &S.h[i][3]) == 4) { unit(S.h[i]); any = true; } if (!any) break; int c; if (fscanf(f, " %d", &c) != 1) break; m = c; for (int k = 0; k < m; k++) { if (fscanf(f, " %4000s", w) != 1) return 1; S.T[k] = 0; for (char *q = w; *q; q++) S.T[k] |= 1u << (*q - 'a'); }
      S.moved(0, true); S.pieces(); double e = S.energy(); printf("energy %.1f: missing %d loops %d bad %d open %d\n", e, S.missing, S.loops, S.bad, S.open); }
    return 0; }
  while (sec() < limit) {
    runs++; for (int i = 0; i < n; i++) { for (double &x : S.h[i]) x = N(g); S.h[i][3] *= 0.6; unit(S.h[i]); }
    for (int k = 0; k < m; k++) { S.T[k] = 0; while (__builtin_popcount(S.T[k]) < 4) S.T[k] |= 1u << g() % n; } S.moved(0, true); S.pieces(); Q.copy(S); memcpy(Q.lo, S.lo, sizeof S.lo); memcpy(Q.hi, S.hi, sizeof S.hi); double e = S.energy(), best = e;
    for (long st = 0; st < steps; st++) {
      double temp = hi * pow(lo / hi, double(st) / steps); double r = R(g); memcpy(Q.T, S.T, sizeof(U) * m);
      if (r < 1 - pt) { int p = g() % n; double a = pow(10, -3 + 3.2 * R(g)); if (R(g) < 0.03) { for (double &x : Q.h[p]) x = N(g); Q.h[p][3] *= 0.6; } else for (double &x : Q.h[p]) x += a * N(g); unit(Q.h[p]); Q.moved(p); }
      else { int k = g() % m; U &t = Q.T[k]; double z = R(g); if (z < 0.6) { int a, b; do a = g() % n; while (!(t >> a & 1)); do b = g() % n; while (t >> b & 1); t ^= 1u << a | 1u << b; } else if (z < 0.9) { t ^= 1u << g() % n; int c = __builtin_popcount(t); if (c < 4 || c > big) continue; } else { t = 0; while (__builtin_popcount(t) < 4) t |= 1u << g() % n; } }
      bool piece = r >= 1 - pt; if (piece) Q.pieces();
      double f = Q.energy(e - temp * log(1 - R(g)) + 1e-9); evals++; if (f < 1e8) { S.copy(Q); if (piece) { memcpy(S.lo, Q.lo, sizeof S.lo); memcpy(S.hi, Q.hi, sizeof S.hi); } e = f; best = min(best, e); } else if (!piece) Q.copy(S); else { memcpy(Q.lo, S.lo, sizeof S.lo); memcpy(Q.hi, S.hi, sizeof S.hi); }
      if (e == 0) break;
    }
    hist[min(199, int(best))]++; bestall = min(bestall, best);
    if (e == 0) { found++; printf("solid %.1f s run %ld planes", sec(), runs); for (int i = 0; i < n; i++) printf(" %.12g,%.12g,%.12g,%.12g", S.h[i][0], S.h[i][1], S.h[i][2], S.h[i][3]); printf(" pieces"); for (int k = 0; k < m; k++) { putchar(' '); for (int i = 0; i < n; i++) if (S.T[k] >> i & 1) putchar('a' + i); } printf("\n"); fflush(stdout); if (getenv("ONE")) break; }
  }
  fprintf(stderr, "n = %d, %d pieces: %ld solids, %ld runs, %.1f s, %.1f us per step; best energies", n, m, found, runs, sec(), 1e6 * sec() / evals); for (int i = 0; i < 12; i++) fprintf(stderr, " %d:%d", i, hist[i]); fprintf(stderr, "\n");
}
