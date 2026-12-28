#!/usr/bin/env python3
"""LANDING-DEST-1 (DIE-KV 12-27): per-destination copies of a landing delay chain (same depth, 0 added cycles).

A lane pad u_lpad_<bus> ends in one register rank.  Where plan stations (FIRM) that read it directly lie farther apart
than one reach, no site of that rank meets the reach.  rows(): plan relay_branch rows ("direct": true) giving each far
destination cluster its own copy of the chain (relay_branch.apply).  census(): per type the worst hop bound that remains.

usage: lane_pad_dest.py PLAN.json RTL_DIR [--write OUT.json] [TYPE ...]
"""
import collections
import json
import os
import re
import sys

import relay_branch as RB

REACH, RADIUS = 405.0, 350.0


def merged(T):
    by = collections.OrderedDict()
    for e in T.get("internal_stations", []):
        if e.get("conn", "").startswith("bus:") and e.get("regs_um"):
            by.setdefault(e["conn"][4:], []).append(e)
    out = {}
    for c, es in by.items():
        n = max(len(e["regs_um"]) for e in es)
        deep = [e for e in es if len(e["regs_um"]) == n]
        w = sum(int(e.get("bits", 1) or 1) for e in deep)
        out[c] = dict(regs=[[sum(e["regs_um"][j][k] * int(e.get("bits", 1) or 1) for e in deep) / w for k in (0, 1)]
                            for j in range(n)], to=deep[0].get("to_um"))
    return out


def md(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def site(inst, M):
    m = re.fullmatch(r"u_ist_(o_\w+?)_0", inst)
    if m and m[1] in M:
        return M[m[1]]["regs"][0]
    m = re.fullmatch(r"u_bout_(o_\w+)", inst)
    if m and m[1] in M:
        return M[m[1]]["to"]
    return None


def pads(N):
    """(lane, stmt index, wires, D or None) of every landing delay chain (and its copies)"""
    for k, s in enumerate(N.st):
        if s["kind"] != "assign" and s["inst"].startswith("u_lpad_"):
            q = s["ports"].get("q", "")
            d = re.search(r"\.D\((\d+)\)", s["par"])
            ws = [x.strip() for x in q.strip("{}").split(",")]
            yield s["inst"][len("u_lpad_"):], k, ws, int(d[1]) if d else None


def readers(N, k, ws):
    return sorted({N.st[c]["inst"] for w in ws for c in N.consumers(w) if c != k and N.st[c]["kind"] != "assign"})


def cluster(pts):
    """{inst: xy} -> [[inst]]: union while every member stays within RADIUS of one point (Manhattan)"""
    cl = [[n] for n in sorted(pts)]
    while len(cl) > 1:
        best = None
        for i in range(len(cl)):
            for j in range(i + 1, len(cl)):
                u = [pts[n] for n in cl[i] + cl[j]]
                if RB._box_ok(u, RADIUS):
                    a = [x + y for x, y in u]
                    b = [x - y for x, y in u]
                    size = max(max(a) - min(a), max(b) - min(b))
                    if best is None or size < best[0]:
                        best = (size, i, j)
        if best is None:
            break
        _, i, j = best
        cl[i] += cl.pop(j)
    return cl


def bitsinks(N, k, ws, M):
    """{(wire, bit): [sink sites]} of the FIRM readers of a chain or bank: each bit is its own flops, so a bound is per bit"""
    got = collections.defaultdict(list)
    for w in ws:
        for c in N.consumers(w):
            s = N.st[c]
            if c == k or s["kind"] == "assign":
                continue
            p = site(s["inst"], M)
            if not p:
                continue
            for e in s["ports"].values():
                for m in re.finditer(rf"\b{re.escape(w)}\b(?:\[(\d+)(?::(\d+))?\])?", e):
                    hi = int(m[1]) if m[1] else (N.width(w) or 1) - 1
                    lo = int(m[2]) if m[2] else (int(m[1]) if m[1] else 0)
                    for bit in range(lo, hi + 1):
                        got[w, bit].append(p)
    return got


def spread(got):
    memo = {}
    for pp in got.values():
        key = tuple(sorted({tuple(p) for p in pp}))
        if key not in memo:
            memo[key] = max(md(a, b) for a in key for b in key) / 2
    return max(memo.values(), default=0.0)


def rows(T, text):
    N, M = RB.Netlist(text), merged(T)
    out, unfixed = [], []
    for lane, k, ws, D in pads(N):
        pts = {r: site(r, M) for r in readers(N, k, ws)}
        pts = {r: p for r, p in pts.items() if p}
        if not pts:
            continue
        src = M[lane]["regs"][-1] if lane in M else None
        if src is not None:
            far = {r: p for r, p in pts.items() if md(src, p) > REACH}
            groups = cluster(far) if far else []
        elif spread(bitsinks(N, k, ws, M)) <= REACH:
            continue
        else:
            cl = cluster(pts)
            keep = max(cl, key=lambda c: (len(c), c))
            groups = [c for c in cl if c is not keep] if len(cl) > 1 else []
        if not groups:
            continue
        if D is None:
            unfixed.append((lane, "counted pad (no fixed D)"))
            continue
        out.append(dict(inst=f"lpad_{lane}", direct=True,
                        copies=[dict(name=f"lpad_{lane}__dst{i}", sinks=[x[2:] for x in sorted(g)], D=0)
                                for i, g in enumerate(sorted(groups, key=sorted))],
                        note="DIE-KV 12-27 LANDING-DEST-1: one chain copy per far destination cluster, same D"))
    return out, unfixed


def census(T, text):
    """worst remaining bound per direct FIRM reader: seated chain = distance from its last station; unseated chain =
    half the spread of its readers (a lower bound).  Also lanes with no chain whose stations are too far apart."""
    N, M = RB.Netlist(text), merged(T)
    worst, over, copies, seen = 0.0, [], 0, set()
    for lane, k, ws, D in pads(N):
        seen.add(lane)
        copies += "_dst" in lane
        pts = [(r, site(r, M)) for r in readers(N, k, ws)]
        pts = [(r, p) for r, p in pts if p]
        if not pts:
            continue
        if lane in M:
            h = max(md(M[lane]["regs"][-1], p) for _, p in pts)
        else:
            h = spread(bitsinks(N, k, ws, M))
        worst = max(worst, h)
        if h > REACH:
            over.append((round(h), lane))
    # lanes with no chain: the one boundary flop of each bit feeds the stations itself
    for k, s in enumerate(N.st):
        if s["kind"] == "assign" or not s["inst"].startswith("u_bin_i_"):
            continue
        lane = s["inst"][len("u_bin_"):]
        if lane in seen:
            continue
        q = s["ports"].get("q", "")
        if not q:
            continue
        h = spread(bitsinks(N, k, [q], M))
        if h > REACH:
            over.append((round(h), lane + " (no lane pad)"))
    return worst, sorted(over, reverse=True), copies


def main(argv):
    out = None
    if "--write" in argv:
        i = argv.index("--write")
        out = argv[i + 1]
        del argv[i:i + 2]
    plan, rtl = argv[0], argv[1]
    P = json.load(open(plan))["partition_types"]
    res = {}
    for t in argv[2:] or sorted(x for x in P if x.startswith("kv3_pv")):
        f = next((p for p in (f"{rtl}/{t}.sv", f"{rtl}/{t}_part.sv") if os.path.exists(p)), None)
        if not f:
            print(t, "NO-RTL")
            continue
        text = open(f).read()
        r, unfixed = rows(P[t], text)
        before = census(P[t], text)
        post, rep = RB.apply(text, r)
        after = census(P[t], post)
        res[t] = r
        print(t, f"copies={len(rep)} over_before={len(before[1])} max_before={before[0]:.0f} "
                 f"over_after={len(after[1])} max_after={after[0]:.0f}", after[1][:3], unfixed[:3])
    if out:
        json.dump(res, open(out, "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
