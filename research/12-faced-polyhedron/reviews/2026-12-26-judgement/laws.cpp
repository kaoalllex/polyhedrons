// Do solids obey the rules that the searches for 15 faces use as filters?  laws FILE   lines "genus vertices | n planes (pairs i, i^1; half-turn on h0, h1) | cells"
#include "../2026-12-25-blocks/blocks.hpp"
static const int N = PLANES;
int main(int, char **a) { ifstream f(a[1]); string line; map<string, int> H; int n = 0; while (getline(f, line)) { vector<string> part; stringstream w(line); string u; while (getline(w, u, '|')) part.push_back(u); vector<V> P; { stringstream s(part[1]); string t; s >> t; while (s >> t) { V v; sscanf(t.c_str(), "%lf,%lf,%lf,%lf", &v[0], &v[1], &v[2], &v[3]); P.push_back(v); } } OM A; if (!make(P, N, A)) continue; n++; static Search<N> X; X.geometry(A); vector<char> in(1 << N); { stringstream s(part[2]); int q; while (s >> q) in[q] = 1; }
    // inner sides
    int sg = 0; for (int p = 0; p < N; p++) { for (int c = 0; c < X.NC; c++) { int m = X.mask[c]; if (in[m] && X.idx[m ^ 1 << p] >= 0 && !in[m ^ 1 << p]) { if (!(m >> p & 1)) sg |= 1 << p; break; } } }
    map<int, int> lev; for (int m = 0; m < 1 << N; m++) if (in[m]) lev[__builtin_popcount(m ^ sg)]++; string s = "levels"; for (auto [l, c] : lev) s += " " + to_string(l);
    // balance: other planes with the corner on their inner side
    int off = 0; map<int, int> bal; for (int x = 0; x < N; x++) for (int y = x + 1; y < N; y++) for (int z = y + 1; z < N; z++) { int b = 0; for (int d = 0; d < N; d++) if (d != x && d != y && d != z) b += (A.chi[x][y][z][d] > 0) != (sg >> d & 1); int lo = (N - 4) / 2; b = min(b, N - 3 - b); bal[b]++; if (b < lo) off += lo - b; }
    s += "; steps off balance " + to_string(off);
    // core: two pairs a c, b d so that every other pair is (+ + - -) in their coordinates
    int cores = 0; for (int p = 0; p < N / 2; p++) for (int q = p + 1; q < N / 2; q++) for (int fl = 0; fl < 2; fl++) { auto S = [&](int i) { V v = P[i]; if (sg >> i & 1) for (double &x : v) x = -x; return v; }; V K[4] = {S(2 * p), S(2 * q + fl), S(2 * p + 1), S(2 * q + 1 - fl)}; double D0 = det4(K[0], K[1], K[2], K[3]); bool ok = true; for (int i = 0; i < N && ok; i += 2) if (i != 2 * p && i != 2 * q) { V v = S(i); bool s0 = det4(v, K[1], K[2], K[3]) * D0 > 0, s1 = det4(K[0], v, K[2], K[3]) * D0 > 0, s2 = det4(K[0], K[1], v, K[3]) * D0 > 0, s3 = det4(K[0], K[1], K[2], v) * D0 > 0; if (s0 != s1 || s2 != s3 || s0 == s2) ok = false; } cores += ok; }
    s += "; cores " + to_string(cores); Blk b = blocks(A, N, sg); s += "; blocks " + to_string(b.num) + ", pairs in no block " + to_string(b.open); H[s]++; }
  printf("%d solids\n", n); for (auto &[s, c] : H) printf("%4d: %s\n", c, s.c_str()); }
