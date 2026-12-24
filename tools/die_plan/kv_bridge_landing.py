#!/usr/bin/env python3
"""kv_bridge_landing.py -- count-aligned landing rows for KV bridge partitions (one start origin per bridge).

A bridge partition (type kv3_bb_*) sits between SRC and DST on one original crossing; the plan has two ports for it:
leg 1 (SRC -> bridge) and leg 2 (bridge -> DST).  The plan prices each leg (clock.landing_network.count_aligned_cycles =
sched_lat per port); the generator keeps those prices (no latency table change) and derives the per-instance strap tie
values from the count-align identity (count_align_bind.verify):

    K = sched_lat - 1 - (N_to - N_from) - freg          leg 1: from SRC to bridge, leg 2: from bridge to DST

K is a strap tie value in strap form (count_align_bind.strap_ties: type pins/straps depend on depth only), so a changed K on
the destination row changes tie values, not types.  The bridge is ONE count origin: its start parent / PAD set N_bb, and the
origin is chosen so that every crossing of BOTH directions has its window (L = (K + N_to - N_from) T + d within
[0.5 T + margin, (depth - 0.5) T - margin] over the d interval) legal.  Hard errors (all collected, nothing forced):
no legal origin, depth change, a missing d interval or start edge, a count-frame disagreement with the counted identity,
a changed existing counted row, a ring-lite grouping change in any type (ring_lite_groups), sched_lat < 1.

    kv_bridge_landing.py PLAN COUNTED_SIDECAR BIND_JSON --out PATCH.json [--sidecar-out SIDE.json]
                         [--margin-ps 100] [--depth1 4] [--candidates CAND.json] [--allow-frame-mismatch]

BIND_JSON: count_align_bind document of the bridged plan (period_ps, regions{part:{n_nominal,tree_port}}, optional
parts, ports{pid:{d_lo_ps,d_hi_ps,wander_ps}}, start_ports).  CAND.json {bridge: [n_bb, ...]} lists alternative origins
(N of the bridge region for other start parents / PAD); default is the bind's own N_bb.
PATCH.json: ports, regions, start_ports, count_aligned_cycles, pieces[table].  --sidecar-out writes the counted sidecar with
the patch merged into count_aligned (existing rows byte-same).
"""
import argparse
import collections
import copy
import json
import re
import sys

PROTO = "kv3_bb_"


class BridgeError(ValueError):
    def __init__(self, errors):
        self.errors = list(errors)
        super().__init__("%d error(s): %s" % (len(self.errors), "; ".join(self.errors[:6])))


def window_margins(K, n_to, n_from, depth, d_lo, d_hi, T, wander=0.0):
    """(margin_lo_ps, margin_hi_ps) of L = (K + n_to - n_from) T + d over d in [d_lo - wander, d_hi + wander]"""
    base = (K + n_to - n_from) * T
    return base + d_lo - wander - 0.5 * T, (depth - 0.5) * T - (base + d_hi + wander)


def n_of(b, part):
    """nominal count N of `part` in a count_align_bind document (partition frame if it has parts)"""
    if b.get("parts") and part in b["parts"]:
        return int(b["parts"][part]["n_nominal"])
    r = b["regions"].get(part)
    if r is None:
        raise KeyError(part)
    return int(r["n_nominal"])


def bridge_pieces(plan):
    """[(bridge, src, dst, orig_id, leg1_id, leg2_id)]: leg 1 = the port into the bridge, leg 2 = the port out of it; the
    original crossing id is the port id without `_br` (the counted K belongs to it)."""
    ptype = {p["name"]: p["type"] for p in plan["partitions"]}
    isbr = lambda n: ptype.get(n, "").startswith(PROTO)
    ports = {p["id"]: p for p in plan["ports"]}
    out, errs = [], []
    for pid, p in sorted(ports.items()):
        if not pid.endswith("_br"):
            continue
        base = ports.get(pid[:-3])
        if base is None:
            errs.append(f"{pid}: no base port {pid[:-3]}")
            continue
        if isbr(p["dst"]["part"]) and isbr(base["src"]["part"]) and p["dst"]["part"] == base["src"]["part"]:
            leg1, leg2 = p, base
        elif isbr(base["dst"]["part"]) and isbr(p["src"]["part"]) and base["dst"]["part"] == p["src"]["part"]:
            leg1, leg2 = base, p
        else:
            errs.append(f"{pid}: legs do not meet in one bridge partition")
            continue
        out.append((leg1["dst"]["part"], leg1["src"]["part"], leg2["dst"]["part"], pid[:-3], leg1["id"], leg2["id"]))
    if errs:
        raise BridgeError(errs)
    return out


def ring_lite_groups(plan, ports):
    """{type: sorted groups of buses}: buses of one type whose (source partition, K, depth) agree on EVERY instance of the type
    (the clock_landings._ring_lite grouping key; reader/writer start depth are not changed by this generator).  ports =
    {port id: {K, depth}}.  A K change that splits or joins a group changes the type's lite/monitor assignment."""
    ptype = {p["name"]: p["type"] for p in plan["partitions"]}
    inst = collections.defaultdict(list)
    for n, t in ptype.items():
        inst[t].append(n)
    pmap = {p["id"]: p for p in plan["ports"]}
    sig = collections.defaultdict(lambda: collections.defaultdict(dict))
    for pid, c in ports.items():
        p = pmap.get(pid)
        if p is None:
            continue
        q = p["dst"]["part"]
        sig[ptype[q]][p["dst"]["bus"]][q] = (p["src"]["part"], int(c["K"]), int(c["depth"]))
    out = {}
    for t, buses in sig.items():
        g = collections.defaultdict(list)
        for bus, d in buses.items():
            g[tuple(d.get(q) for q in sorted(inst[t]))].append(bus)
        out[t] = sorted(sorted(v) for v in g.values())
    return out


def ring_lite_changes(plan, counted_ports, new_ports):
    """types whose ring-lite grouping differs between the counted rows and counted + patch"""
    merged = dict(counted_ports)
    merged.update(new_ports)
    a, b = ring_lite_groups(plan, counted_ports), ring_lite_groups(plan, merged)
    return sorted(t for t in set(a) | set(b) if not t.startswith(PROTO) and a.get(t) != b.get(t))


def strap_false_path_check(netlist_text, sdc_text):
    """(missing, extra, n_statements): strap_ca_* port bits declared in a netlist vs those in its set_false_path statements"""
    ports = set()
    for m in re.finditer(r"(?:input|output|inout)\s*(?:wire\s*)?(?:\[(\d+):(\d+)\]\s*)?(strap_ca_\w+)\s*[,;)]", netlist_text):
        w = 1 if m.group(1) is None else abs(int(m.group(1)) - int(m.group(2))) + 1
        ports |= {f"{m.group(3)}[{i}]" for i in range(w)}
    fps = [x for x in re.split(r"(?m)^(?=set_)", sdc_text) if x.startswith("set_false_path")]
    fp = set(re.findall(r"(strap_ca_\w+\[\d+\])", "".join(fps)))
    return sorted(ports - fp), sorted(fp - ports), len(fps)


def _legs(plan, counted, b, cyc, pieces_of, br, ncand_bb, margin_ps, depth1, frame_shift):
    """rows + margins for ONE bridge at origin count ncand_bb -> (rows{pid:row}, table, min_margin, k_changes, errors)"""
    T, rows, table, errs, minm, kch = float(b["period_ps"]), {}, [], [], 1e18, 0
    for (_, src, dst, orig, leg1, leg2) in pieces_of:
        fz = counted["ports"][orig]
        n_src, n_dst, fr = n_of(b, src), n_of(b, dst), int(fz.get("freg", 0))
        s1, s2 = int(cyc[leg1]), int(cyc[leg2])
        k1 = s1 - 1 - (ncand_bb - n_src)
        k2 = s2 - 1 - (n_dst - ncand_bb) - fr - frame_shift
        rows[leg2] = dict(K=k2, depth=int(fz["depth"]), sched_lat=s2, tree=False, freg=fr)
        rows[leg1] = dict(K=k1, depth=int(depth1), sched_lat=s1, tree=False, freg=0)
        kch += int(k2 != int(fz["K"]))
        m = []
        for pid, ns, nd in ((leg2, ncand_bb, n_dst), (leg1, n_src, ncand_bb)):
            c, r = b["ports"].get(pid), rows[pid]
            if c is None:
                errs.append(f"{pid}: not in the bind (no d interval)")
                m.append((None, None))
                continue
            if r["sched_lat"] < 1:
                errs.append(f"{pid}: sched_lat {r['sched_lat']} < 1")
            lo, hi = window_margins(r["K"], nd, ns, r["depth"], c["d_lo_ps"], c["d_hi_ps"], T, c.get("wander_ps", 0.0))
            m.append((round(lo, 1), round(hi, 1)))
            minm = min(minm, lo, hi)
        table.append(dict(bridge=br, src=src, dst=dst, orig=orig, leg1=leg1, leg2=leg2, n_bb=ncand_bb, n_src=n_src,
                          n_dst=n_dst, K2_counted=int(fz["K"]), K2=rows[leg2]["K"], K1=rows[leg1]["K"],
                          sched_lat1=s1, sched_lat2=s2, margins_leg2=m[0], margins_leg1=m[1]))
    return rows, table, minm, kch, errs


def choose_origin(plan, counted, b, br, pieces_of, cands, margin_ps=100.0, depth1=4, frame_shift=0):
    """best origin count among `cands` (ints) for bridge `br`: all crossings of both directions must have both margins >=
    margin_ps; best = most crossings keeping the counted destination K, then the largest minimum margin.
    -> (n_bb, rows, table, errors); no legal candidate -> (None, {}, [], errors)"""
    cyc = plan["clock"]["landing_network"]["count_aligned_cycles"]
    best, why = None, []
    for n in sorted(set(cands)):
        rows, table, minm, kch, errs = _legs(plan, counted, b, cyc, pieces_of, br, n, margin_ps, depth1, frame_shift)
        if errs:
            why.append(f"N_bb {n}: " + "; ".join(errs[:2]))
            continue
        if minm < margin_ps:
            why.append(f"N_bb {n}: min margin {minm:.1f} ps < {margin_ps}")
            continue
        key = (kch, -minm)
        if best is None or key < best[0]:
            best = (key, n, rows, table)
    if best is None:
        return None, {}, [], [f"{br}: no legal origin among N_bb {sorted(set(cands))}: " + " | ".join(why[:4])]
    return best[1], best[2], best[3], []


def build(plan, counted, b, margin_ps=100.0, depth1=4, allow_frame_mismatch=False, candidates=None):
    """-> (patch, errors).  counted = counted sidecar count_aligned; b = bind of the bridged plan (own count frame)."""
    errs = []
    cyc = plan["clock"]["landing_network"]["count_aligned_cycles"]
    by_br = collections.OrderedDict()
    for pc in bridge_pieces(plan):
        by_br.setdefault(pc[0], []).append(pc)
    ports_new, regions, starts, table = {}, {}, {}, []
    for br, pcs in by_br.items():
        for (_, src, dst, orig, l1, l2) in pcs:
            if orig not in counted["ports"]:
                errs.append(f"{orig}: no counted row")
            for l in (l1, l2):
                if l not in cyc:
                    errs.append(f"{l}: no plan count_aligned_cycles")
        if any(e.startswith(tuple(p[3] for p in pcs)) or e.startswith(tuple(p[4] for p in pcs)) or e.startswith(tuple(p[5] for p in pcs)) for e in errs):
            continue
        reg = (b.get("parts") or {}).get(br, {}).get("region", br)
        rr = (b.get("regions") or {}).get(reg)
        if rr is None or rr.get("tree_port") is None:
            errs.append(f"{br}: bridge region has no start-tree edge")
            continue
        regions[reg] = copy.deepcopy(rr)
        sp = (b.get("start_ports") or {}).get(rr["tree_port"])
        if sp is not None:
            starts[rr["tree_port"]] = copy.deepcopy(sp)
        elif rr["tree_port"] not in b["ports"]:
            errs.append(f"{br}: start edge {rr['tree_port']} is neither a start port nor a crossing")
        try:
            own = n_of(b, br)
            for (_, src, dst, orig, _, _) in pcs:
                n_of(b, src), n_of(b, dst)
        except KeyError as e:
            errs.append(f"{br}: partition {e} has no count origin in the bind")
            continue
        cands = list((candidates or {}).get(br, [])) or [own]
        n, rows, tab, e = choose_origin(plan, counted, b, br, pcs, cands, margin_ps, depth1)
        errs += e
        if n is None:
            continue
        if n != own:
            errs.append(f"{br}: legal origin needs N_bb {n} but the bind has {own}: pick the start parent/PAD giving {n}, rebind, rerun")
            continue
        ports_new.update(rows)
        table += tab
    patch = dict(ports=ports_new, regions=regions, start_ports=starts,
                 count_aligned_cycles={p: r["sched_lat"] for p, r in ports_new.items()}, pieces=table)
    errs += verify(plan, counted, patch, b, margin_ps)
    ch = ring_lite_changes(plan, counted["ports"], ports_new) if not errs else []
    if ch:
        errs.append(f"ring-lite grouping changes in {len(ch)} type(s): {ch[:6]}; choose another start origin")
    return patch, errs


def verify(plan, counted, patch, b, margin_ps=100.0):
    """independent re-check of a patch: identity with the bind's N, plan prices kept, depth kept, windows, counted rows untouched"""
    errs, T = [], float(b["period_ps"])
    cyc = plan["clock"]["landing_network"]["count_aligned_cycles"]
    for t in patch["pieces"]:
        fz = counted["ports"].get(t["orig"])
        for pid, nf, nt in ((t["leg2"], t["n_bb"], t["n_dst"]), (t["leg1"], t["n_src"], t["n_bb"])):
            r = patch["ports"][pid]
            fr = r.get("freg", 0)
            if r["K"] + 1 + nt - nf + fr != r["sched_lat"]:
                errs.append(f"{pid}: identity K+1+N_to-N_from+freg != sched_lat ({r['K']}+1+{nt}-{nf}+{fr} vs {r['sched_lat']})")
            if cyc.get(pid) != r["sched_lat"]:
                errs.append(f"{pid}: sched_lat {r['sched_lat']} != plan count_aligned_cycles {cyc.get(pid)}")
            c = b["ports"].get(pid)
            if c is None:
                continue
            lo, hi = window_margins(r["K"], nt, nf, r["depth"], c["d_lo_ps"], c["d_hi_ps"], T, c.get("wander_ps", 0.0))
            if lo < margin_ps or hi < margin_ps:
                errs.append(f"{pid}: window margin lo {lo:.1f} hi {hi:.1f} ps < {margin_ps}")
        if fz is not None and patch["ports"][t["leg2"]]["depth"] != int(fz["depth"]):
            errs.append(f"{t['leg2']}: ring depth changed {fz['depth']} -> {patch['ports'][t['leg2']]['depth']}")
    return errs


def merge(counted, patch):
    """counted count_aligned + patch; every counted row outside the patch stays byte-same (asserted)"""
    out = copy.deepcopy(counted)
    for pid, row in patch["ports"].items():
        out["ports"][pid] = row
    for sect in ("regions", "start_ports"):
        for k, v in patch[sect].items():
            if k in out[sect] and out[sect][k] != v:
                raise BridgeError([f"{sect[:-1]} {k} already exists with another row"])
            out[sect][k] = v
    allowed = {t["leg2"] for t in patch.get("pieces", [])}
    bad = sorted(p for p in patch["ports"] if p in counted["ports"] and p not in allowed)
    if bad:
        raise BridgeError([f"patch overwrites counted row(s) that are not a bridge destination leg: {bad[:5]}"])
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"), ap.add_argument("counted_sidecar"), ap.add_argument("bind_json")
    ap.add_argument("--out", required=True)
    ap.add_argument("--sidecar-out")
    ap.add_argument("--margin-ps", type=float, default=100.0)
    ap.add_argument("--depth1", type=int, default=4)
    ap.add_argument("--candidates")
    a = ap.parse_args(argv)
    plan, side, b = (json.load(open(x)) for x in (a.plan, a.counted_sidecar, a.bind_json))
    cand = json.load(open(a.candidates)) if a.candidates else None
    patch, errs = build(plan, side["count_aligned"], b, a.margin_ps, a.depth1, candidates=cand)
    json.dump(patch, open(a.out, "w"), indent=1, sort_keys=True)
    print("pieces", len(patch["pieces"]), "errors", len(errs))
    for e in errs[:50]:
        print("ERROR", e)
    if errs:
        return 1
    if a.sidecar_out:
        out = copy.deepcopy(side)
        out["count_aligned"] = merge(side["count_aligned"], patch)
        json.dump(out, open(a.sidecar_out, "w"), separators=(",", ":"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
