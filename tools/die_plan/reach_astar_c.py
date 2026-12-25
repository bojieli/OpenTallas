"""CLK-TOOL-REACH-SPEED: the reach_detour grid A* in C (same heap order, same float arithmetic as the Python loops).
solve(...) -> list of (i, j) cells start..goal, None (no path), or raises ReachAstarUnavailable (no C compiler / disabled:
the caller falls back to the Python loop).  OT_REACH_NO_C=1 disables.  The shared object is compiled once per source hash
into OT_REACH_CC_DIR (default <tmp>/ot_reach_astar_<uid>) and renamed atomically."""
import ctypes
import hashlib
import os
import subprocess
import tempfile

SRC = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef struct { double f, g; int32_t c; int32_t d; } E;
static int lt(const E *a, const E *b) {
    if (a->f != b->f) return a->f < b->f;
    if (a->g != b->g) return a->g < b->g;
    if (a->c != b->c) return a->c < b->c;
    return a->d < b->d;
}
static E *H; static int64_t hn, hcap;
static int push(E e) {
    if (hn == hcap) { hcap *= 2; E *t = realloc(H, hcap * sizeof(E)); if (!t) return -1; H = t; }
    int64_t i = hn++;
    while (i > 0) { int64_t p = (i - 1) >> 1; if (!lt(&e, &H[p])) break; H[i] = H[p]; i = p; }
    H[i] = e; return 0;
}
static E pop(void) {
    E top = H[0], last = H[--hn];
    int64_t i = 0;
    for (;;) {
        int64_t l = 2 * i + 1; if (l >= hn) break;
        int64_t r = l + 1, m = (r < hn && lt(&H[r], &H[l])) ? r : l;
        if (!lt(&H[m], &last)) break;
        H[i] = H[m]; i = m;
    }
    if (hn > 0) H[i] = last;
    return top;
}
/* nxt[dc]: nx*ny bytes (or uint16), dir codes 0..3 = (-1,0) (0,-1) (0,1) (1,0).  out: cell indices goal..start.
   returns path length, 0 = no path, -1 = max_expand exceeded, -2 = out of memory */
int64_t astar(int32_t nx, int32_t ny, const uint16_t *n0, const uint16_t *n1, const uint16_t *n2, const uint16_t *n3,
              int32_t sc, int32_t gc, double step, double turn, int64_t max_expand, int32_t *out, int64_t outcap) {
    const uint16_t *nxt[4] = {n0, n1, n2, n3};
    const int32_t dstep[4] = {-ny, -1, 1, ny};
    int64_t ns = (int64_t)nx * ny * 5;
    double *best = malloc(ns * sizeof(double));
    int32_t *prev = malloc(ns * sizeof(int32_t));
    hcap = 1 << 16; hn = 0; H = malloc(hcap * sizeof(E));
    if (!best || !prev || !H) { free(best); free(prev); free(H); return -2; }
    for (int64_t i = 0; i < ns; i++) best[i] = 1e30;
    int32_t gi = gc / ny, gj = gc % ny;
    best[(int64_t)sc * 5 + 4] = 0.0;
    { E e = { (double)(abs(sc / ny - gi) + abs(sc % ny - gj)) * step, 0.0, sc, -1 }; push(e); }
    int64_t n = 0, res = 0;
    while (hn > 0) {
        E e = pop();
        int32_t c = e.c, d = e.d; double c0 = e.g;
        if (c == gc) {
            int64_t len = 0; int64_t st = (int64_t)c * 5 + (d < 0 ? 4 : d);
            for (;;) {
                if (len >= outcap) { res = -2; goto done; }
                out[len++] = (int32_t)(st / 5);
                if (st / 5 == sc && st % 5 == 4) break;
                st = prev[st];
            }
            res = len; goto done;
        }
        if (c0 > best[(int64_t)c * 5 + (d < 0 ? 4 : d)]) continue;
        n++;
        if (n > max_expand) { res = -1; goto done; }
        for (int dc = 0; dc < 4; dc++) {
            int k = nxt[dc][c];
            if (!k) continue;
            int32_t q = c + dstep[dc] * k;
            double c1 = c0 + (double)k * step;
            c1 = c1 + ((d >= 0 && d != dc) ? turn : 0.0);
            int64_t key = (int64_t)q * 5 + dc;
            if (c1 < best[key]) {
                best[key] = c1;
                prev[key] = (int32_t)((int64_t)c * 5 + (d < 0 ? 4 : d));
                E ne = { c1 + (double)(abs(q / ny - gi) + abs(q % ny - gj)) * step, c1, q, dc };
                if (push(ne) < 0) { res = -2; goto done; }
            }
        }
    }
done:
    free(best); free(prev); free(H);
    return res;
}
"""


class ReachAstarUnavailable(RuntimeError):
    pass


_LIB = None


def _lib():
    global _LIB
    if _LIB is not None:
        return _LIB
    if os.environ.get("OT_REACH_NO_C") == "1":
        raise ReachAstarUnavailable("OT_REACH_NO_C=1")
    h = hashlib.sha256(SRC.encode()).hexdigest()[:16]
    d = os.environ.get("OT_REACH_CC_DIR") or os.path.join(tempfile.gettempdir(), f"ot_reach_astar_{os.getuid()}")
    so = os.path.join(d, f"astar_{h}.so")
    if not os.path.exists(so):
        try:
            os.makedirs(d, exist_ok=True)
            tmp = os.path.join(d, f"astar_{h}.{os.getpid()}.c")
            with open(tmp, "w") as fh:
                fh.write(SRC)
            out = tmp[:-2] + ".so"
            subprocess.run(["gcc", "-O2", "-ffp-contract=off", "-fPIC", "-shared", "-o", out, tmp], check=True,
                           capture_output=True, timeout=120)
            os.replace(out, so)
            os.unlink(tmp)
        except (OSError, subprocess.SubprocessError) as e:
            raise ReachAstarUnavailable(str(e))
    try:
        lib = ctypes.CDLL(so)
    except OSError as e:
        raise ReachAstarUnavailable(str(e))
    lib.astar.restype = ctypes.c_int64
    lib.astar.argtypes = [ctypes.c_int32, ctypes.c_int32] + [ctypes.c_void_p] * 4 + [
        ctypes.c_int32, ctypes.c_int32, ctypes.c_double, ctypes.c_double, ctypes.c_int64, ctypes.c_void_p, ctypes.c_int64]
    _LIB = lib
    return lib


def solve(nx, ny, tabs, s, g, step, turn, max_expand):
    """tabs: four numpy uint16 (nx, ny) C-contiguous arrays (distance to the first legal cell per direction, 0 = none);
    -> [(i, j)] start..goal | None"""
    import numpy as np
    lib = _lib()
    tabs = [np.ascontiguousarray(t, dtype=np.uint16) for t in tabs]
    cap = nx * ny + 8
    out = np.empty(cap, dtype=np.int32)
    r = lib.astar(nx, ny, *[t.ctypes.data for t in tabs], s[0] * ny + s[1], g[0] * ny + g[1], float(step), float(turn),
                  int(max_expand), out.ctypes.data, cap)
    if r == -2:
        raise ReachAstarUnavailable("out of memory")
    if r <= 0:
        return None
    return [divmod(int(c), ny) for c in out[:r][::-1]]
