// The object under test in part 3 of shared_check.cpp: signs and cells of one list entry, read and made exactly as in solids9.cpp (E-261223-10) and second.cpp.
#include "arrangements.hpp"
int shared_cells(unsigned __int128 key, unsigned long long *out) {                // bit q of out: the side pattern q is a cell
  char s[127]; for (int j = 0; j < 126; j++) s[j] = key >> (125 - j) & 1 ? '+' : '-'; s[126] = 0;
  OM A; A.n = 9; memset(A.chi, 0, sizeof A.chi); const char *p = s; for (int a = 0; a < 9; a++) for (int b = a + 1; b < 9; b++) for (int c = b + 1; c < 9; c++) for (int d = c + 1; d < 9; d++) A.set(a, b, c, d, *p++ == '+' ? 1 : -1);
  static thread_local Cells C; C.make(A); int cells = 0; for (int i = 0; i < 8; i++) out[i] = 0; for (int q = 0; q < 512; q++) if (C.at(q) >= 0) out[q >> 6] |= 1ull << (q & 63), cells++;
  return cells;
}
