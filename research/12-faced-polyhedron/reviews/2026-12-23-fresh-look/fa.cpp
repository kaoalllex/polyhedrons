// Annealing inside the core tetrahedron.  Planes 0..3 are a, b, c, d (coordinates of R^4), then sheets U (a,b +, c,d -: solid on the side of the edge cd), D (opposite) and crossing planes X (- + - +).
// The solid lies on the + side of each of its faces, so the set of solid cells is closed upwards (more + signs); moves keep it so.  Solid cells have at most one of a, b, c, d negative.
// usage: fa GROUP U D X SECONDS SEED STEPS T0 T1 PMOVE OUT   GROUP 1 | C2 (a<->c, b<->d) | D2 | K (a<->b, c<->d)   U, D: number of sheets in all; X crossing planes (with C2: each fixed by the turn)
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <string>
#include <vector>
#include <unordered_set>
using namespace std;
typedef array<double,4> V4; typedef uint32_t M;
static int n, ng; static vector<array<int,4>> G; static vector<vector<int>> pg;      // group elements as permutations of the coordinates, and of the planes
struct Orb { int first, size, type; };                                                // type 0 U, 1 D, 2 X
static vector<Orb> orb; static vector<int> orep, oel;                                 // plane -> orbit, element that makes it from the first plane
static const int SG[3][4] = {{1,1,-1,-1},{-1,-1,1,1},{-1,1,-1,1}};
static vector<V4> H, H2; static vector<vector<M>> mg;                                 // planes; mask permutation of the group
static mt19937_64 rng; static uniform_real_distribution<double> U01; static normal_distribution<double> N01;
struct Facet { M lo; }; struct Seg { uint16_t p, q; int rp0, rp1, rq0, rq1; M m; }; struct Vert { uint16_t p, q, r; M m; };
struct Geo { vector<M> out; vector<M> cells; vector<M> facet[17]; vector<Seg> seg; vector<Vert> ver; };
static Geo A, B; static vector<uint32_t> ex, ex2; static uint32_t stamp = 0; static vector<uint8_t> st, st2; static vector<int16_t> rid[17];
static inline bool fr(M m) { return __builtin_popcount(m & 15) >= 3; }
static void expand(vector<V4> &P) { for (auto &o : orb) for (int k = 1; k < o.size; k++) { int g = oel[o.first + k]; for (int c = 0; c < 4; c++) P[o.first + k][G[g][c]] = P[o.first][c]; } }
// cells, facets, segments and corners that touch a cell of the frame
static bool build(const vector<V4> &P, Geo &g, vector<uint32_t> &e, uint32_t s) {
  g.out.clear(); static vector<uint32_t> os; if (os.empty()) os.assign(size_t(1) << n, 0); g.cells.clear(); g.seg.clear(); g.ver.clear(); for (int p = 0; p < n; p++) g.facet[p].clear();
  for (int p = 0; p < n; p++) for (int q = p + 1; q < n; q++) { const V4 &a = P[p], &b = P[q]; double w[6] = {a[0]*b[1]-a[1]*b[0], a[0]*b[2]-a[2]*b[0], a[0]*b[3]-a[3]*b[0], a[1]*b[2]-a[2]*b[1], a[1]*b[3]-a[3]*b[1], a[2]*b[3]-a[3]*b[2]};
    for (int r = q + 1; r < n; r++) { const V4 &c = P[r]; double v[4] = {w[3]*c[3]-w[4]*c[2]+w[5]*c[1], -(w[1]*c[3]-w[2]*c[2]+w[5]*c[0]), w[0]*c[3]-w[2]*c[1]+w[4]*c[0], -(w[0]*c[2]-w[1]*c[1]+w[3]*c[0])};
      M m = 0, z = 1u<<p|1u<<q|1u<<r; double lim = 1e-11 * (fabs(v[0])+fabs(v[1])+fabs(v[2])+fabs(v[3]));
      for (int t = 0; t < n; t++) if (!(z >> t & 1)) { double x = P[t][0]*v[0]+P[t][1]*v[1]+P[t][2]*v[2]+P[t][3]*v[3]; if (fabs(x) <= lim) return false; if (x > 0) m |= 1u << t; }
      M full = (1u << n) - 1; bool hp = v[0] + v[1] + v[2] + v[3] > 0;
      for (int lift = 0; lift < 2; lift++) { M b0 = lift ? full & ~m & ~z : m; if (!fr(b0 | z)) continue; g.ver.push_back({(uint16_t)p, (uint16_t)q, (uint16_t)r, b0});
        for (int o = 0; o < 8; o++) { M c = b0 | (o & 1 ? 1u<<p : 0) | (o & 2 ? 1u<<q : 0) | (o & 4 ? 1u<<r : 0); if (e[c] != s) { e[c] = s; if (fr(c)) g.cells.push_back(c); } if (hp == bool(lift) && fr(c) && os[c] != s) { os[c] = s; g.out.push_back(c); } } } } }
  for (M c : g.cells) for (int p = 0; p < n; p++) { M d = c ^ 1u << p; if (e[d] != s) continue; if (c >> p & 1) { rid[p][d] = g.facet[p].size(); g.facet[p].push_back(d); } }
  // segments: every corner has two on each of its three lines; a segment is known by its lowest mask
  static uint32_t tk[16384], ts[16384], ss = 0; ss++;
  for (auto &v : g.ver) { int t[3] = {v.p, v.q, v.r}; for (int k = 0; k < 3; k++) { int p = t[(k + 1) % 3], q = t[(k + 2) % 3], r = t[k]; if (p > q) swap(p, q); for (int o = 0; o < 2; o++) { M m = v.m | (o ? 1u << r : 0); if (!fr(m | 1u<<p | 1u<<q)) continue; uint32_t key = m << 8 | p << 4 | q, hh = key * 2654435761u >> 18; while (ts[hh] == ss && tk[hh] != key) hh = (hh + 1) & 16383; if (ts[hh] == ss) continue; ts[hh] = ss; tk[hh] = key;
        // the four quarters exist; the regions of plane p are m and m|q, those of plane q are m and m|p
        auto id = [&](int x, M y) { return e[y] == s && fr(y | 1u << x) && e[y | 1u << x] == s ? rid[x][y] : -1; };
        g.seg.push_back({(uint16_t)p, (uint16_t)q, id(p, m), id(p, m | 1u<<q), id(q, m), id(q, m | 1u<<p), m}); } } }
  return true; }
struct En { int miss, comp, hole, bad, inf; double e; };
static double W[5] = {1, 1.6, 1.6, 1, .5}; static vector<int> paircls; static int npair; static vector<int> facerep; static vector<vector<int>> pairid; static uint32_t slack = 0;
static En energy(const Geo &g, const vector<uint8_t> &s) {
  static int uf[17][400], cnt[17], uni[17], ine[17]; static uint8_t on[17][400]; static vector<uint8_t> have; have.assign(npair, 0);
  for (int p = 0; p < n; p++) { cnt[p] = uni[p] = ine[p] = 0; const auto &f = g.facet[p]; for (size_t i = 0; i < f.size(); i++) { on[p][i] = s[f[i] | 1u << p] & (s[f[i]] ^ 1); uf[p][i] = i; cnt[p] += on[p][i]; } }
  auto find = [&](int p, int x) { while (uf[p][x] != x) x = uf[p][x] = uf[p][uf[p][x]]; return x; };
  for (auto &t : g.seg) {
    bool p0 = t.rp0 >= 0 && on[t.p][t.rp0], p1 = t.rp1 >= 0 && on[t.p][t.rp1], q0 = t.rq0 >= 0 && on[t.q][t.rq0], q1 = t.rq1 >= 0 && on[t.q][t.rq1];
    if (p0 && p1) { ine[t.p]++; int x = find(t.p, t.rp0), y = find(t.p, t.rp1); if (x != y) { uf[t.p][x] = y; uni[t.p]++; } }
    if (q0 && q1) { ine[t.q]++; int x = find(t.q, t.rq0), y = find(t.q, t.rq1); if (x != y) { uf[t.q][x] = y; uni[t.q]++; } }
    if (p0 + p1 + q0 + q1 == 2 && p0 != p1) have[pairid[t.p][t.q]] = 1; }
  static int inv[17]; for (int p = 0; p < n; p++) inv[p] = 0; int bad = 0;
  for (auto &v : g.ver) { M P = 1u<<v.p, Q = 1u<<v.q, R = 1u<<v.r, m = v.m; int f0=s[m], f1=s[m|P], f2=s[m|Q], f4=s[m|R], f3=s[m|P|Q], f5=s[m|P|R], f6=s[m|Q|R], f7=s[m|P|Q|R];
    if (f3 && f5 && f6 && !f1 && !f2 && !f4) bad++;
    if (f1 && !f0 && !f2 && !f4 && f7 && !f6 && f3 && f5) inv[v.p]++;
    if (f2 && !f0 && !f1 && !f4 && f7 && !f5 && f3 && f6) inv[v.q]++;
    if (f4 && !f0 && !f1 && !f2 && f7 && !f3 && f5 && f6) inv[v.r]++; }
  En r = {0, 0, 0, bad, 0, 0}; for (M c : g.out) r.inf += s[c]; for (int i = 0; i < npair; i++) r.miss += !have[i];
  for (int p : facerep) { int c = cnt[p] - uni[p], chi = cnt[p] - ine[p] + inv[p]; r.comp += c ? c - 1 : 1; r.hole += c - chi; }
  r.e = W[0] * r.miss + W[1] * r.comp + W[2] * r.hole + W[3] * bad / ng + W[4] * r.inf / ng; return r; }
static void newplanes(double L) { H.assign(n, V4{0,0,0,0}); for (int k = 0; k < 4; k++) H[k][k] = 1; for (auto &o : orb) { for (int c = 0; c < 4; c++) H[o.first][c] = SG[o.type][c] * exp(L * (2 * U01(rng) - 1)); if (o.type == 2 && ng == 2) { H[o.first][2] = H[o.first][0]; H[o.first][3] = H[o.first][1]; } } expand(H); }
static bool event(vector<V4> &P, const Orb &o) {
  int p = o.first, c = rng() % 4; static vector<double> t; t.clear(); double x = P[p][c]; bool fixedx = o.type == 2 && ng == 2; int c2 = fixedx ? (c + 2) % 4 : -1;
  auto inorb = [&](int q) { return q >= o.first && q < o.first + o.size; };
  for (int q = 0; q <= n; q++) { if (q < n && inorb(q)) continue; if (q == n) break; const V4 &a = P[q]; for (int r = q + 1; r < n; r++) { if (inorb(r)) continue; const V4 &b = P[r]; double w[6] = {a[0]*b[1]-a[1]*b[0], a[0]*b[2]-a[2]*b[0], a[0]*b[3]-a[3]*b[0], a[1]*b[2]-a[2]*b[1], a[1]*b[3]-a[3]*b[1], a[2]*b[3]-a[3]*b[2]};
      for (int k = r + 1; k <= n; k++) { if (k < n && inorb(k)) continue; static const V4 one = {1,1,1,1}; const V4 &d = k < n ? P[k] : one; double v[4] = {w[3]*d[3]-w[4]*d[2]+w[5]*d[1], -(w[1]*d[3]-w[2]*d[2]+w[5]*d[0]), w[0]*d[3]-w[2]*d[1]+w[4]*d[0], -(w[0]*d[2]-w[1]*d[1]+w[3]*d[0])};
        double D1 = v[c] + (fixedx ? v[c2] : 0), D0 = P[p][0]*v[0]+P[p][1]*v[1]+P[p][2]*v[2]+P[p][3]*v[3] - x * D1; if (D1 == 0) continue; double y = -D0 / D1; if (y * x > 0) t.push_back(y / x); } } }
  bool up = rng() & 1; int k = 1; while (k < 6 && U01(rng) < .35) k++; sort(t.begin(), t.end()); size_t i = upper_bound(t.begin(), t.end(), 1.0) - t.begin(); double lo, hi;
  if (up) { if (i + k - 1 >= t.size()) return false; lo = t[i + k - 1]; hi = i + k < t.size() ? t[i + k] : lo * 3; } else { if (int(i) - k < 0) return false; hi = t[i - k]; lo = int(i) - k - 1 >= 0 ? t[i - k - 1] : hi / 3; }
  double f = lo * pow(hi / lo, .1 + .8 * U01(rng)); if (!(f > 1e-9 && f < 1e9)) return false; P[p][c] *= f; if (fixedx) P[p][c2] = P[p][c]; return true; }
static bool monotone(const Geo &g, const vector<uint32_t> &e, uint32_t s, const vector<uint8_t> &t) { for (M c : g.cells) if (t[c]) for (int p = 0; p < n; p++) if (!(c >> p & 1) && e[c | 1u << p] == s && !t[c | 1u << p]) return false; return true; }
// is there a plane at infinity that misses the solid: h . v > 0 for all corners v of solid cells (perceptron)
static bool bounded(V4 &h) { vector<V4> C; for (auto &v : A.ver) { bool any = false; for (int o = 0; o < 8; o++) any |= st[v.m | (o & 1 ? 1u<<v.p : 0) | (o & 2 ? 1u<<v.q : 0) | (o & 4 ? 1u<<v.r : 0)]; if (!any) continue;
    const V4 &a = H[v.p], &b = H[v.q], &c = H[v.r]; double w[6] = {a[0]*b[1]-a[1]*b[0], a[0]*b[2]-a[2]*b[0], a[0]*b[3]-a[3]*b[0], a[1]*b[2]-a[2]*b[1], a[1]*b[3]-a[3]*b[1], a[2]*b[3]-a[3]*b[2]};
    V4 x = {w[3]*c[3]-w[4]*c[2]+w[5]*c[1], -(w[1]*c[3]-w[2]*c[2]+w[5]*c[0]), w[0]*c[3]-w[2]*c[1]+w[4]*c[0], -(w[0]*c[2]-w[1]*c[1]+w[3]*c[0])}; double l = sqrt(x[0]*x[0]+x[1]*x[1]+x[2]*x[2]+x[3]*x[3]);
    int t = 0; while (t == v.p || t == v.q || t == v.r) t++; double y = H[t][0]*x[0]+H[t][1]*x[1]+H[t][2]*x[2]+H[t][3]*x[3]; if ((y > 0) != (v.m >> t & 1)) l = -l; for (double &z : x) z /= l; C.push_back(x); }
  h = {1,1,1,1}; for (int it = 0; it < 200000; it++) { int worst = -1; double w = 1e-9; for (size_t i = 0; i < C.size(); i++) { double y = h[0]*C[i][0]+h[1]*C[i][1]+h[2]*C[i][2]+h[3]*C[i][3]; if (y < w) { w = y; worst = i; } } if (worst < 0) return true; for (int c = 0; c < 4; c++) h[c] += C[worst][c]; } return false; }
int main(int argc, char **av) {
  string gr = av[1]; int u = atoi(av[2]), d = atoi(av[3]), x = atoi(av[4]); double sec = atof(av[5]); long seed = atol(av[6]); long steps = atol(av[7]); double T0 = atof(av[8]), T1 = atof(av[9]), pm = atof(av[10]); FILE *out = fopen(av[11], "a"); rng.seed(seed);
  if (getenv("WT")) sscanf(getenv("WT"), "%lf,%lf,%lf,%lf,%lf", W, W+1, W+2, W+3, W+4); double EV = getenv("EV") ? atof(getenv("EV")) : .9; double L = getenv("SPREAD") ? atof(getenv("SPREAD")) : 2; long maxhits = getenv("HITS") ? atol(getenv("HITS")) : 1000000000;
  G = {{0,1,2,3}}; if (gr == "C2" || gr == "D2") G.push_back({2,3,0,1}); if (gr == "D2") { G.push_back({3,2,1,0}); G.push_back({1,0,3,2}); } if (gr == "K") G.push_back({1,0,3,2}); ng = G.size();
  n = 4; auto add = [&](int size, int type, vector<int> el) { orb.push_back({n, size, type}); for (int e : el) { orep.push_back(orb.size() - 1); oel.push_back(e); n++; } }; orep.assign(4, -1); oel.assign(4, 0);
  if (gr == "1") { for (int i = 0; i < u; i++) add(1, 0, {0}); for (int i = 0; i < d; i++) add(1, 1, {0}); } else if (gr == "C2") for (int i = 0; i < u; i++) add(2, 0, {0, 1}); else if (gr == "K") { for (int i = 0; i < u / 2; i++) add(2, 0, {0, 1}); for (int i = 0; i < d / 2; i++) add(2, 1, {0, 1}); } else for (int i = 0; i < u / 2; i++) add(4, 0, {0, 1, 2, 3});
  for (int i = 0; i < x; i++) add(1, 2, {0});
  pg.assign(ng, vector<int>(n)); for (int g = 0; g < ng; g++) { for (int k = 0; k < 4; k++) pg[g][k] = G[g][k]; for (auto &o : orb) for (int k = 0; k < o.size; k++) { int e = -1; if (o.size == 1) e = 0; else for (int j = 0; j < ng; j++) { bool ok = true; for (int c = 0; c < 4; c++) ok &= G[j][c] == G[g][G[oel[o.first + k]][c]]; if (ok) e = j; } for (int j = 0; j < o.size; j++) if (o.size == 1 || oel[o.first + j] == e) pg[g][o.first + k] = o.first + j; } }
  mg.assign(ng, vector<M>(size_t(1) << n)); for (int g = 0; g < ng; g++) for (M m = 0; m < (1u << n); m++) { M z = 0; for (int p = 0; p < n; p++) if (m >> p & 1) z |= 1u << pg[g][p]; mg[g][m] = z; }
  pairid.assign(n, vector<int>(n, -1)); npair = 0; for (int p = 0; p < n; p++) for (int q = p + 1; q < n; q++) if (pairid[p][q] < 0) { for (int g = 0; g < ng; g++) pairid[pg[g][p]][pg[g][q]] = pairid[pg[g][q]][pg[g][p]] = npair; npair++; }
  for (int p = 0; p < n; p++) { bool rep = true; for (int g = 0; g < ng; g++) rep &= pg[g][p] >= p; if (rep) facerep.push_back(p); }
  size_t Z = size_t(1) << n; ex.assign(Z, 0); ex2.assign(Z, 0); st.assign(Z, 0); st2.assign(Z, 0); for (int p = 0; p < n; p++) rid[p].assign(Z, -1);
  auto t0 = chrono::steady_clock::now(); auto el = [&] { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); }; long tot = 0, runs = 0, hits = 0, unb = 0, acc[2] = {0,0}, tr[2] = {0,0}; double best = 1e9; long hist[12] = {0};
  uint32_t cur = 0; int nearm = getenv("NEAR") ? atoi(getenv("NEAR")) : -1; unordered_set<uint64_t> known; long nears = 0; double eb = getenv("BONUS") ? atof(getenv("BONUS")) : 0; (void)eb;
  auto print = [&](FILE *f) { fprintf(f, "%d", n); for (auto &q : H) fprintf(f, " %.17g,%.17g,%.17g,%.17g", q[0], q[1], q[2], q[3]); fprintf(f, " | 1,1,1,1 |"); for (M z : A.cells) if (st[z]) fprintf(f, " %u", z); fprintf(f, "\n"); fflush(f); };
  auto look = [&](const En &E) { if (E.comp || E.hole || E.bad || E.inf || E.miss > nearm) return; uint64_t hs = 0; for (M z : A.cells) { uint64_t y = uint64_t(z) * 2 + st[z] + 1; y ^= y >> 30; y *= 0xbf58476d1ce4e5b9ULL; y ^= y >> 27; y *= 0x94d049bb133111ebULL; hs += y ^ y >> 31; } if (known.insert(hs).second) { nears++; print(out); } };
  while (el() < sec && hits < maxhits) { runs++; do newplanes(L); while (!build(H, A, ex, cur = ++stamp)); 
    double w[17], th = 0; for (int p = 0; p < n; p++) { w[p] = U01(rng); th += w[p] / 2; } for (M c : A.cells) { double y = 0; for (int p = 0; p < n; p++) if (c >> p & 1) { double z = 0; for (int g = 0; g < ng; g++) z += w[pg[g][p]]; y += z / ng; } st[c] = y > th * 1.15; }
    En E = energy(A, st); double rb = E.e;
    for (long s = 0; s < steps; s++) { tot++; double T = T0 * pow(T1 / T0, double(s) / steps);
      if (U01(rng) < pm) { tr[1]++; H2 = H; auto &o = orb[rng() % orb.size()]; double sg = exp(log(1e-3) + U01(rng) * log(2e3)); if (U01(rng) < EV) { if (!event(H2, o)) continue; } else if (o.type == 2 && ng == 2) { double y = exp(sg * N01(rng)); H2[o.first][0] *= y; H2[o.first][2] *= y; } else if (U01(rng) < .5) { H2[o.first][rng() % 4] *= exp(sg * N01(rng)); } else for (int c = 0; c < 4; c++) H2[o.first][c] *= exp(sg * N01(rng)); expand(H2); double mx = 0; for (int c = 0; c < 4; c++) mx = max(mx, fabs(log(fabs(H2[o.first][c])))); if (mx > 40) continue;
        uint32_t ns = ++stamp; if (!build(H2, B, ex2, ns)) { build(H, A, ex, cur = ++stamp); continue; }
        // states: old cells keep theirs, new ones follow from their neighbours, else by chance
        static vector<M> open; open.clear(); for (M c : B.cells) if (ex[c] == cur) st2[c] = st[c]; else { st2[c] = 2; open.push_back(c); }
        bool ok = true; while (!open.empty() && ok) { bool moved = false; for (size_t i = 0; i < open.size() && ok; ) { M c = open[i]; bool lo = false, hi = false; for (int p = 0; p < n; p++) { M z = c ^ 1u << p; if (ex2[z] != ns) continue; if (c >> p & 1) lo |= fr(z) && st2[z] == 1; else hi |= st2[z] == 0; } if (lo && hi) ok = false; if (lo || hi) { st2[c] = lo; open[i] = open.back(); open.pop_back(); moved = true; } else i++; }
          if (!moved && ok && !open.empty()) { size_t i = rng() % open.size(); M c = open[i]; uint8_t v = rng() & 1; for (int g = 0; g < ng; g++) st2[mg[g][c]] = v; open.erase(remove_if(open.begin(), open.end(), [&](M z) { return st2[z] != 2; }), open.end()); } }
        if (ok) ok = monotone(B, ex2, ns, st2);
        if (ok) { En F = energy(B, st2); if (F.e <= E.e || U01(rng) < exp((E.e - F.e) / T)) { acc[1]++; swap(A, B); swap(ex, ex2); swap(st, st2); H = H2; E = F; cur = ns; if (E.miss <= nearm) look(E); } else ok = false; }
        if (!ok) { /* region numbers in rid belong to the refused planes: only segments of A are used, they keep their own numbers */ } }
      else { tr[0]++; M c = 0; uint8_t v = 0; bool ok = false; for (int z = 0; z < 60 && !ok; z++) { c = A.cells[rng() % A.cells.size()]; v = st[c]; ok = true; for (int p = 0; p < n && ok; p++) { M z = c ^ 1u << p; if (ex[z] != cur) continue; if (v && !(c >> p & 1)) continue; if (!v && (c >> p & 1)) continue; if (v) ok = !(fr(z) && st[z]); else ok = st[z]; } if (ng > 1 && !ok && U01(rng) < .2) break; }
        if (!ok && ng == 1) continue; for (int g = 0; g < ng; g++) st[mg[g][c]] = v ^ 1; if (ng > 1) { ok = true; for (int g = 0; g < ng && ok; g++) { M y = mg[g][c]; for (int p = 0; p < n && ok; p++) { M z = y ^ 1u << p; if (ex[z] != cur) continue; int a = st[y], b = fr(z) ? st[z] : 0; if (y >> p & 1) ok = a >= b; else ok = b >= a; } } if (!ok) { for (int g = 0; g < ng; g++) st[mg[g][c]] = v; continue; } }
        En F = energy(A, st); if (F.e <= E.e || U01(rng) < exp((E.e - F.e) / T)) { acc[0]++; E = F; if (E.miss <= nearm) look(E); } else for (int g = 0; g < ng; g++) st[mg[g][c]] = v; }
      rb = min(rb, E.e); if (E.e < 1e-9 && nearm >= 0) { hits++; if (getenv("GOON")) continue; break; } if (E.e < 1e-9) { V4 h = {1,1,1,1}; bool bd = true; if (bd) { hits++; fprintf(out, "%d", n); for (auto &q : H) fprintf(out, " %.17g,%.17g,%.17g,%.17g", q[0], q[1], q[2], q[3]); fprintf(out, " | %.17g,%.17g,%.17g,%.17g |", h[0], h[1], h[2], h[3]); for (M z : A.cells) if (st[z]) fprintf(out, " %u", z); fprintf(out, "\n"); fflush(out); } else unb++; break; }
      if ((s & 1023) == 0 && el() > sec) break; }
    best = min(best, rb); hist[min(11, int(rb))]++; }
  printf("%s %d+%d+%d n %d seed %ld: %.0f s, runs %ld, steps %.3g (%.0f/s), hits %ld, near-solids %ld, best %.2f, accepted flips %.3f planes %.3f, runs by lowest energy 0..11:", gr.c_str(), u, d, x, n, seed, el(), runs, double(tot), tot / el(), hits, nears, best, double(acc[0]) / max(1L, tr[0]), double(acc[1]) / max(1L, tr[1])); for (long h : hist) printf(" %ld", h); printf("\n"); }
