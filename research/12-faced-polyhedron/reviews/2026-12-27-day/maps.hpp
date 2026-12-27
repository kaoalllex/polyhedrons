// Maps of faces: for every face the cyclic list of its neighbours; g is the symmetry.  The same tools as in oracle.hpp, without the solver, in a namespace of their own
#pragma once
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <functional>
#include <iostream>
#include <map>
#include <random>
#include <sstream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
namespace omw { typedef uint64_t u64;

static int n; static array<int, 24> g;      // faces, symmetry
struct M { vector<vector<int8_t>> L; int m[20][20]; };
static bool has(const M &A, int a, int b, int c) { const auto &l = A.L[a]; const int k = l.size(); for (int i = 0; i < k; i++) { const int j = i + 1 == k ? 0 : i + 1; if ((l[i] == b && l[j] == c) || (l[i] == c && l[j] == b)) return true; } return false; }
static bool flip(M &A, int a, int i) { auto &la = A.L[a]; const int k = la.size(); const int b = la[i], c = la[(i + k - 1) % k], d = la[(i + 1) % k]; if (c == d || k <= 3) return false; auto &lb = A.L[b]; const int q = lb.size(); if (q <= 3) return false; if (has(A, a, c, d) || has(A, b, c, d)) return false;
  int j = -1; for (int z = 0; z < q; z++) if (lb[z] == a && lb[(z + q - 1) % q] == d && lb[(z + 1) % q] == c) { j = z; break; } if (j < 0) return false;
  auto put = [&](int c, int d) { auto &l = A.L[c]; const int k = l.size(); for (int z = 0; z < k; z++) { const int y = (z + 1) % k; if ((l[z] == a && l[y] == b) || (l[z] == b && l[y] == a)) { l.insert(l.begin() + z + 1, d); return true; } } return false; };
  if (!put(c, d) || !put(d, c)) return false; la.erase(la.begin() + i); lb.erase(lb.begin() + j); A.m[a][b]--; A.m[b][a]--; A.m[c][d]++; A.m[d][c]++; return true; }
static int findedge(const M &A, int a, int b, int c, int d) { const auto &l = A.L[a]; const int k = l.size(); for (int i = 0; i < k; i++) if (l[i] == b && l[(i + k - 1) % k] == c && l[(i + 1) % k] == d) return i; return -1; }
static bool orbit(M &A, int a, int i) { const auto &l = A.L[a]; const int k = l.size(); int e[4] = {a, l[i], l[(i + k - 1) % k], l[(i + 1) % k]}; const int s[4] = {e[0], e[1], e[2], e[3]}; if (!flip(A, a, i)) return false; for (int t = 0; t < 6; t++) { for (int &x : e) x = g[x]; if ((e[0] == s[0] && e[1] == s[1] && e[2] == s[2] && e[3] == s[3]) || (e[0] == s[1] && e[1] == s[0] && e[2] == s[3] && e[3] == s[2])) return true; const int j = findedge(A, e[0], e[1], e[2], e[3]); if (j < 0 || !flip(A, e[0], j)) return false; } return false; }
static int missing(const M &A) { bool seen[20][20]; memset(seen, 0, sizeof seen); int r = 0; for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (!A.m[a][b] && !seen[a][b]) { r++; int x = a, y = b; do { seen[x][y] = seen[y][x] = 1; x = g[x]; y = g[y]; } while (!(x == a && y == b) && !(x == b && y == a)); } return r; }
static u64 key(const M &A) { u64 h = 1469598103934665603ULL; for (auto &l : A.L) { const int k = l.size(); int best = 0; for (int s = 1; s < k; s++) for (int t = 0; t < k; t++) { const int x = l[(s + t) % k], y = l[(best + t) % k]; if (x != y) { if (x < y) best = s; break; } } for (int t = 0; t < k; t++) h = (h ^ (l[(best + t) % k] + 1)) * 1099511628211ULL; h = (h ^ 77) * 1099511628211ULL; } return h ^ h >> 29; }
static int edges(const M &A) { int e = 0; for (auto &l : A.L) e += l.size(); return e / 2; }
static bool readmap(istream &f, M &A) { string w; while (f >> w && w[0] == '#') getline(f, w); if (!f) return false; n = stoi(w); for (int i = 0; i < n; i++) f >> g[i]; memset(A.m, 0, sizeof A.m); A.L.assign(n, {}); for (int a = 0; a < n; a++) { int k; f >> k; for (int i = 0, x; i < k; i++) f >> x, A.L[a].push_back(x), A.m[a][x]++; } return bool(f); }
static void writemap(FILE *f, const M &A) { fprintf(f, "%d\n", n); for (int z = 0; z < n; z++) fprintf(f, "%d ", g[z]); fprintf(f, "\n"); for (auto &l : A.L) { fprintf(f, "%zu", l.size()); for (int x : l) fprintf(f, " %d", x); fprintf(f, "\n"); } }
#include "code.hpp"
}
