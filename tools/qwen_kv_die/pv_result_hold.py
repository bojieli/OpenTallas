#!/usr/bin/env python3
"""pv_result_hold.py (KV-HUB-HGI 12-25; law of KV-HG): how long a PV column's result word must stay before the next V job of its pair.

A column holds its result word until the V result trunk has collected it.  Every cycle added to the lanes between the trunk nodes 0 and 45
(landed - as-built, input a of nodes 3, 6 .. 45) holds the last column's word that much longer; the next job overwrites it without a fault
when it comes sooner.  Simulated by KV-HG on the t5 lanes: pair 0 fails at 225 and passes at 230, pair 1 fails at 205 and passes at 210.

  hold(pair) = max over trunks T of 42 (start of the last column behind the head column) + 45 (as-built path) + A(T) + 23 | 31 + 2
"""
import json
import re
import sys

NODES = tuple(range(3, 46, 3))
FIXED = {0: 42 + 45 + 23 + 2, 1: 42 + 45 + 31 + 2}      # trunk 0 / 1: insertion slot of the last column 23 / 31; the 2 is rounded up
MARGIN = 8
MIN_NODES = 7                                           # nodes per trunk half on lanes of the die, in every bound table so far


def added(bg):
    """{(pair, trunk, half, node): cycles added to the lane into the node (slowest bit)}"""
    seen = {}
    for g in bg["landing"]:
        m = re.fullmatch(r"pvw_([01])__u_T([01])Q([01])_(\d+)_r0", g["sink"])
        if not m or int(m[4]) not in NODES:
            continue
        p, t, q, n = (int(x) for x in m.groups())
        for x in g["members"]:
            if x["sink_port"] == "a" and x["source"] == f"pvw_{p}__u_T{t}Q{q}_{n - 3}_r0.b":
                d = int(x["landed_stages"]) - int(x["asbuilt_stages"])
                k = (p, t, q, n)
                seen[k] = max(d, seen.get(k, d))
    return seen


def hold(bg):
    """{pair: cycles}.  A node whose lane stays inside one type is not in the table and keeps its as-built depth; fewer than MIN_NODES
    in a half means renamed nodes, not short lanes, and stops."""
    s, out = added(bg), {}
    for p in (0, 1):
        for t in (0, 1):
            for q in (0, 1):
                got = sorted(k[3] for k in s if k[:3] == (p, t, q))
                if len(got) < MIN_NODES:
                    raise ValueError(f"PV_RESULT_HOLD: V result trunk {t} half {q} of pair {p}: {len(got)} nodes in the table {got}, at least {MIN_NODES} expected")
        out[p] = max(FIXED[t] + sum(s.get((p, t, q, n), 0) for n in NODES) for t in (0, 1) for q in (0, 1))
    return out


def check(bg, closest):
    """refuse a frame whose closest two attention services are nearer than the longest hold + MARGIN"""
    h = hold(bg)
    need = max(h.values()) + MARGIN
    if closest < need:
        raise ValueError(f"PV_RESULT_HOLD: two V jobs {closest} cycles apart, the result words need {need} (pair 0 {h[0]}, pair 1 {h[1]}, margin {MARGIN})")
    return dict(hold={str(p): v for p, v in h.items()}, margin=MARGIN, closest_jobs=closest)


if __name__ == "__main__":
    print(json.dumps(hold(json.load(open(sys.argv[1])))))
