"""Waits for the slice router and bench cases.  rb_wait_cases.py SUMS.tsv  (slice, leaf 0..4 sums) -> one case a line."""
import sys, itertools
def occ(o, q, b): return {o + a + i for a in ([0] if q else []) + ([20] if b else []) for i in range(4)}
def free(sums, w, q, b):
    u = set(); n = 0
    for k in range(5): p = occ(sums[k] + w[k] + 4 * k, q, b); u |= p; n += len(p)
    return len(u) == n
def solve(sums, q, b):
    """smallest largest wait, then smallest sum"""
    for m in range(128):
        best = None
        def rec(k, u, w):
            nonlocal best
            if best and sum(w) >= sum(best): return
            if k == 5: best = list(w); return
            for x in range(m + 1):
                p = occ(sums[k] + x + 4 * k, q, b)
                if not (p & u): rec(k + 1, u | p, w + [x])
        rec(0, set(), [])
        if best is not None: return best
def cases(table):
    for s, sums in table:
        lo = min(sums); off = [x - lo for x in sums]
        for q, b in ((1, 0), (1, 1)):
            w = solve(sums, q, b); yield 'good', s, q, b, off, w
            if not free(sums, [0] * 5, q, b): yield 'red_zero', s, q, b, off, [0] * 5
            r = [(k, e) for k in range(5) for e in (-1, 1) if w[k] + e >= 0 and not free(sums, [x + e * (i == k) for i, x in enumerate(w)], q, b)]
            if r: k, e = r[0]; yield 'red_by1', s, q, b, off, [x + e * (i == k) for i, x in enumerate(w)]
            for i, j in itertools.combinations(range(5), 2):
                if w[i] != w[j]:
                    z = list(w); z[i], z[j] = w[j], w[i]
                    if not free(sums, z, q, b): yield 'red_swap', s, q, b, off, z; break
if __name__ == '__main__':
    T = [(f[0], [int(x) for x in f[1:6]]) for f in (l.split() for l in open(sys.argv[1]) if not l.startswith('#')) if f]
    for kind, s, q, b, off, w in cases(T): print(kind, s, q, b, *off, *w)
