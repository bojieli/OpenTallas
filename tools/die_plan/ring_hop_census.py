#!/usr/bin/env python3
"""Static relay-hop census of a bound S81 partition type (plan geometry + bound wrapper), emulating relay_mid.tcl's grouping.

usage: ring_hop_census.py PLAN RTLDIR PINSBASE OUT.json [type-prefix ...]
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import adv_hop_gap as H  # noqa: E402

RE = re.compile(r"^(.*[._]u_y_(?!xd_(u_r[0-9]+_)?u_(bn[0-9]+_|e[0-9]+_u_[we]_|s[0-9]+_q))[A-Za-z0-9_]+)[.]")
REG = re.compile(r"^(dsfd_rly_(?!frame)|ot_s81_rly|ot_dp_dly|ot_dp_st\b)")
REACH = 405.0


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def cent(pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def census(tn, t, path, pins, graph=None):
    insts, assigns = H.parse_wrapper(open(path).read())
    text = open(path).read()
    hard, nested = H.match_cores(t, insts)
    rs = t.get("relay_sites") or {}
    seats = {}
    for k, v in rs.items():
        seats.setdefault(k.split(".", 1)[0].split("/", 1)[0], []).append(v)
    regs = {n for n, (m, p, c) in insts.items() if REG.match(m)}
    drv = {}
    for name, (mod, p, conns) in insts.items():
        if H.SKIP_MOD.match(mod):
            continue
        if name in regs and mod.startswith(("ot_dp_dly", "ot_dp_st")):
            for q in ("q", "eq"):
                e = conns.get(q)
                if e:
                    for nm, lo, hi in H._idents(e):
                        drv.setdefault(nm, []).append((name, q, lo, hi))
            continue
        flat = "w_" + (name[2:] if name.startswith("u_") else name) + "_"
        for q, e in conns.items():
            if re.fullmatch(r"[A-Za-z_]\w*", e) and e == flat + q:
                drv.setdefault(e, []).append((name, q, None, None))
    src = H.SegResolver(assigns, H.decl_widths(text), drv, H.SKIP_NET).sources
    preds, succ = {}, {}                     # node -> {(node, port, sinkport)}
    for name, (mod, p, conns) in insts.items():
        if H.SKIP_MOD.match(mod):
            continue
        flat = "w_" + (name[2:] if name.startswith("u_") else name) + "_"
        for q, e in conns.items():
            if H.SKIP_PORT.match(q) or e == flat + q or (mod.startswith(("ot_dp_dly", "ot_dp_st")) and q not in ("d", "ea")):
                continue
            for sn, sp, lo, hi in src(e):
                if sn == name:
                    continue
                preds.setdefault(name, set()).add((sn, sp, q))
                succ.setdefault(sn, set()).add((name, q, sp))

    def pos(n, port):
        if n in hard:
            c = hard[n]
            return H.core_pin_pos(c, pins.get(c.get("pins_file")), port)
        if n in seats:
            return cent(seats[n])
        return None

    def movable(n):
        return n in regs and n not in seats and RE.match("x." + n + ".") is not None

    out = {"trees": [], "fixed_legs": [], "unknown": []}
    if graph is not None:
        graph.update(preds=preds, succ=succ, pos=pos, movable=movable, hard=hard, seats=seats, insts=insts, regs=regs)
    # direct fixed-to-fixed register legs over reach (a pair with no movable register between)
    for n, ss in succ.items():
        for sink, q, sp in ss:
            a, b = pos(n, sp), pos(sink, q)
            if a and b and man(a, b) > REACH and (n in regs or sink in regs):
                out["fixed_legs"].append([n + "." + sp, sink + "." + q, round(man(a, b), 1)])
    # trees of movable groups: root = movable group none of whose preds is movable
    for g in sorted(n for n in insts if movable(n)):
        pr = preds.get(g, set())
        if any(movable(x[0]) for x in pr):
            continue
        sp_pts = [pos(x[0], x[1]) for x in pr]
        if not pr or any(p is None for p in sp_pts):
            out["unknown"].append([g, "source not fixed: " + ",".join(sorted({x[0] for x in pr}))[:200]])
            continue
        S = cent(sp_pts)
        leaves, nodes, fork, bad = [], [], False, None

        def walk(n, chain):
            nonlocal fork, bad
            if n in chain or len(chain) > 30:
                bad = "loop"
                return
            chain = chain + [n]
            nodes.append(n)
            kids = sorted({x[0] for x in succ.get(n, set()) if movable(x[0])})
            fx = [(x[0], x[1]) for x in succ.get(n, set()) if not movable(x[0])]
            pts = [(s, pt, pos(s, pt)) for s, pt in fx]
            known = [p for _, _, p in pts if p]
            for k in kids:
                if {x[0] for x in preds.get(k, set())} != {n}:
                    bad = "merge at " + k
            if len(kids) > 1 or (kids and fx):
                fork = True
            if known:
                leaves.append((chain, cent(known), sorted({s + "." + pt for s, pt, p in pts if p})))
            elif not kids:
                bad = "leaf without fixed sink: " + n
            for k in kids:
                walk(k, chain)

        walk(g, [])
        if bad or not leaves:
            out["unknown"].append([g, bad or "no fixed leaf"])
            continue
        span = max(man(S, L[1]) for L in leaves)
        row = {"root": g, "nodes": len(set(nodes)), "fork": fork, "src": [round(v, 1) for v in S],
               "leaves": [{"stages": len(c), "span": round(man(S, T), 1), "sinks": s} for c, T, s in leaves],
               "span": round(span, 1)}
        # tree seating as relay_mid would do it: longest-per-stage leaf first, each unseated node evenly between its
        # nearest seated ancestor and that leaf's sink
        seat, hops = {}, []
        for c, T, s in sorted(leaves, key=lambda L: -(man(S, L[1]) / (len(L[0]) + 1.0))):
            i = 0
            A = S
            while i < len(c) and c[i] in seat:
                A = seat[c[i]]
                i += 1
            rem = len(c) - i
            for j, n in enumerate(c[i:], 1):
                seat[n] = (A[0] + (T[0] - A[0]) * j / (rem + 1.0), A[1] + (T[1] - A[1]) * j / (rem + 1.0))
        for c, T, s in leaves:
            P = [S] + [seat[n] for n in c] + [T]
            hops.append(max(man(P[i], P[i + 1]) for i in range(len(P) - 1)))
        row["tree_hop"] = round(max(hops), 1)
        row["linear_need"] = max(len(L[0]) for L in leaves)
        out["trees"].append(row)
    return out


def main():
    plan, rtl, base, outp = sys.argv[1:5]
    pref = tuple(sys.argv[5:]) or ("col_h9_r0", "col_h10_r0")
    pt = json.load(open(plan))["partition_types"]
    pins = H.Pins(None, None, None)
    pins.bases = [os.path.join(base, "physical/die_plan/s81"), base]
    res = {}
    for tn in sorted(k for k in pt if k.startswith(pref)):
        f = os.path.join(rtl, tn + ".sv")
        if not os.path.isfile(f):
            res[tn] = {"missing": True}
            continue
        res[tn] = census(tn, pt[tn], f, pins)
    json.dump(res, open(outp, "w"), indent=1)
    n = {"types": len(res), "missing": 0, "forked_over": 0, "types_forked_over": 0, "linear_over": 0,
         "tree_over": 0, "types_tree_over": 0, "fixed_over": 0, "types_fixed_over": 0, "unknown": 0}
    for tn, r in res.items():
        if r.get("missing"):
            n["missing"] += 1
            continue
        fo = [x for x in r["trees"] if x["fork"] and x["span"] > REACH]
        to = [x for x in r["trees"] if x["tree_hop"] > REACH]
        lo = [x for x in r["trees"] if not x["fork"] and x["tree_hop"] > REACH]
        n["forked_over"] += len(fo)
        n["types_forked_over"] += bool(fo)
        n["linear_over"] += len(lo)
        n["tree_over"] += len(to)
        n["types_tree_over"] += bool(to)
        n["fixed_over"] += len(r["fixed_legs"])
        n["types_fixed_over"] += bool(r["fixed_legs"])
        n["unknown"] += len(r["unknown"])
    print(json.dumps(n))


if __name__ == "__main__":
    main()
