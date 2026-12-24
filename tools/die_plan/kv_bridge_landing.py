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
                         [--margin-ps 100] [--depth1 4] [--candidates CAND.json] [--strap-check NETLIST SDC]...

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
import os
import re
import sys

PROTO = "kv3_bb_"


class BridgeError(ValueError):
    def __init__(self, errors):
        self.errors = list(errors)
        super().__init__("%d error(s): %s" % (len(self.errors), "; ".join(self.errors[:6])))


def _cab():
    """count_align_bind (same directory in the repo); the tool needs its identity, frame shift and verify"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import count_align_bind
    return count_align_bind


def ends(b, c):
    """(from, to) partition/region names of a bind port (count_align_bind._ends)"""
    return (c["src_part"], c["dst_part"]) if "parts" in b else (c["src"], c["dst"])


def fsh(b, s, d):
    """count-frame shift of the crossing s -> d (0 for a bind without a frame): identity K + 1 + dn + fsh + freg = sched_lat"""
    return _cab()._fsh(b, s, d) if b.get("frame") else 0


def window_margins(K, n_to, n_from, depth, d_lo, d_hi, T, wander, fall=False):
    """(margin_lo_ps, margin_hi_ps) of L = (K + n_to - n_from) T + d (+ T/2 for a falling-edge ring writer) over
    d in [d_lo - wander, d_hi + wander]; wander is required (no default)"""
    base = (K + n_to - n_from) * T + (0.5 * T if fall else 0.0)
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
    """(missing, extra, n_statements): strap_ca_* port bits declared in a netlist vs those named by its set_false_path
    statements.  Netlist: input/output/inout [wire|logic|reg] [hi:lo] name; comments stripped.  SDC: comments stripped, a
    bit name strap_x[i] or a whole name strap_x (= every declared bit of that port)."""
    nl = re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", "", netlist_text, flags=re.S))
    width = {}
    for m in re.finditer(r"(?:input|output|inout)\s+(?:wire\s+|logic\s+|reg\s+)*(?:\[(\d+):(\d+)\]\s*)?(strap_ca_\w+)\s*[,;)]", nl):
        width[m.group(3)] = 1 if m.group(1) is None else abs(int(m.group(1)) - int(m.group(2))) + 1
    ports = {f"{n}[{i}]" for n, w in width.items() for i in range(w)}
    sd = "\n".join(l for l in sdc_text.replace("\\\n", " ").split("\n") if not l.lstrip().startswith("#"))
    fps = [x for x in re.split(r"(?m)^(?=set_)", sd) if x.startswith("set_false_path")]
    txt = " ".join(fps)
    fp = set(re.findall(r"(strap_ca_\w+\[\d+\])", txt))
    for n in re.findall(r"(strap_ca_\w+)(?![\w\[])", txt):
        fp |= {f"{n}[{i}]" for i in range(width.get(n, 0))}
    return sorted(ports - fp), sorted(fp - ports), len(fps)


def _legs(plan, counted, b, cyc, pieces_of, br, ncand_bb, margin_ps, depth1, fall):
    """rows + margins for ONE bridge at origin count ncand_bb -> (rows{pid:row}, table, min_margin, k_changes, errors).
    K = sched_lat - 1 - (N_to - N_from) - fsh - freg (count_align_bind.verify identity); N of the bridge is ncand_bb."""
    T, rows, table, errs, minm, kch = float(b["period_ps"]), {}, [], [], 1e18, 0
    for (_, src, dst, orig, leg1, leg2) in pieces_of:
        fz = counted["ports"][orig]
        if "freg" not in fz:
            errs.append(f"{orig}: counted row has no freg (no default assumed)")
            continue
        fr = int(fz["freg"])
        legs = []
        for pid, freg, depth in ((leg1, 0, depth1), (leg2, fr, int(fz["depth"]))):
            c = b["ports"].get(pid)
            if c is None:
                errs.append(f"{pid}: not in the bind (no d interval)")
                continue
            for k in ("d_lo_ps", "d_hi_ps", "wander_ps"):
                if k not in c:
                    errs.append(f"{pid}: bind port has no {k} (no default assumed)")
            s_, d_ = ends(b, c)
            legs.append((pid, c, s_, d_, freg, depth))
        if len(legs) != 2 or errs:
            continue
        m = {}
        for pid, c, s_, d_, freg, depth in legs:
            nf = ncand_bb if s_ == br else n_of(b, s_)
            nt = ncand_bb if d_ == br else n_of(b, d_)
            sl = int(cyc[pid])
            K = sl - 1 - (nt - nf) - fsh(b, s_, d_) - freg
            rows[pid] = dict(K=K, depth=depth, sched_lat=sl, tree=False, freg=freg)
            if sl < 1:
                errs.append(f"{pid}: sched_lat {sl} < 1")
            lo, hi = window_margins(K, nt, nf, depth, c["d_lo_ps"], c["d_hi_ps"], T, c["wander_ps"], pid in fall)
            m[pid] = (round(lo, 1), round(hi, 1))
            minm = min(minm, lo, hi)
        kch += int(rows[leg2]["K"] != int(fz["K"]))
        table.append(dict(bridge=br, src=src, dst=dst, orig=orig, leg1=leg1, leg2=leg2, n_bb=ncand_bb,
                          n_src=n_of(b, src), n_dst=n_of(b, dst), K2_counted=int(fz["K"]), K2=rows[leg2]["K"],
                          K1=rows[leg1]["K"], sched_lat1=rows[leg1]["sched_lat"], sched_lat2=rows[leg2]["sched_lat"],
                          margins_leg2=m[leg2], margins_leg1=m[leg1]))
    return rows, table, minm, kch, errs


def choose_origin(plan, counted, b, br, pieces_of, cands, margin_ps=100.0, depth1=4, fall=frozenset()):
    """best origin count among `cands` (ints) for bridge `br`: all crossings of both directions must have both margins >=
    margin_ps; best = fewest destination K changes (then the smaller N_bb).  NOTE: with the plan-priced sched_lat the window margin L = (sched_lat - 1) T + d does not depend on N_bb at all, so legality is set by the plan price and the bind's d intervals; the origin only moves K.
    -> (n_bb, rows, table, errors); no legal candidate -> (None, {}, [], errors)"""
    cyc = plan["clock"]["landing_network"]["count_aligned_cycles"]
    best, why = None, []
    for n in sorted(set(cands)):
        rows, table, minm, kch, errs = _legs(plan, counted, b, cyc, pieces_of, br, n, margin_ps, depth1, fall)
        if errs:
            why.append(f"N_bb {n}: " + "; ".join(errs[:2]))
            continue
        if minm < margin_ps:
            why.append(f"N_bb {n}: min margin {minm:.1f} ps < {margin_ps}")
            continue
        key = (kch, n)       # the window does not depend on N_bb (L = (sched_lat - 1) T + d for a priced leg): only the tie value K does
        if best is None or key < best[0]:
            best = (key, n, rows, table)
    if best is None:
        return None, {}, [], [f"{br}: no legal origin among N_bb {sorted(set(cands))}: " + " | ".join(why[:4])]
    return best[1], best[2], best[3], []


def build(plan, counted, b, margin_ps=100.0, depth1=4, candidates=None, fall=frozenset()):
    """-> (patch, errors).  counted = counted sidecar count_aligned; b = bind of the bridged plan (own count frame)."""
    errs = []
    cyc = plan["clock"]["landing_network"]["count_aligned_cycles"]
    by_br = collections.OrderedDict()
    for pc in bridge_pieces(plan):
        by_br.setdefault(pc[0], []).append(pc)
    ports_new, regions, starts, table = {}, {}, {}, []
    for br, pcs in by_br.items():
        bad_piece = False
        for (_, src, dst, orig, l1, l2) in pcs:
            if orig not in counted["ports"]:
                errs.append(f"{orig}: no counted row")
                bad_piece = True
            for l in (l1, l2):
                if l not in cyc:
                    errs.append(f"{l}: no plan count_aligned_cycles")
                    bad_piece = True
        if bad_piece:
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
        n, rows, tab, e = choose_origin(plan, counted, b, br, pcs, cands, margin_ps, depth1, fall)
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
    errs += verify(plan, counted, patch, b, margin_ps, fall)
    ch = ring_lite_changes(plan, counted["ports"], ports_new) if not errs else []
    if ch:
        errs.append(f"ring-lite grouping changes in {len(ch)} type(s): {ch[:6]}; choose another start origin")
    return patch, errs


def verify(plan, counted, patch, b, margin_ps=100.0, fall=frozenset(), samples=2000):
    """independent re-check of a patch: plan prices kept, depth kept, then count_align_bind.verify (identity incl. frame shift
    and freg, loop sums, sampled ring window with start-up metastability, write-fall ports) on the bind with the patch applied"""
    errs = []
    cyc = plan["clock"]["landing_network"]["count_aligned_cycles"]
    for t in patch["pieces"]:
        fz = counted["ports"].get(t["orig"])
        for pid in (t["leg2"], t["leg1"]):
            r = patch["ports"][pid]
            if cyc.get(pid) != r["sched_lat"]:
                errs.append(f"{pid}: sched_lat {r['sched_lat']} != plan count_aligned_cycles {cyc.get(pid)}")
        if fz is not None and patch["ports"][t["leg2"]]["depth"] != int(fz["depth"]):
            errs.append(f"{t['leg2']}: ring depth changed {fz['depth']} -> {patch['ports'][t['leg2']]['depth']}")
    if not patch["ports"]:
        return errs
    pb = copy.deepcopy(b)
    for pid, r in patch["ports"].items():
        if pid not in pb["ports"]:
            errs.append(f"{pid}: not in the bind")
            continue
        pb["ports"][pid].update(K=r["K"], depth=r["depth"], sched_lat=r["sched_lat"], freg=r["freg"])
    if errs:
        return errs
    v = _cab().verify(pb, samples=samples, need_ps=margin_ps, fall_ports=fall)
    errs += [f"count_align_bind.verify: {e}" for e in v["identity_and_loop_errors"]]
    if v["sim_window_violations"] or v["sim_below_need"]:
        errs.append(f"count_align_bind.verify: window violations {v['sim_window_violations']}, min margin lo/hi "
                    f"{v['sim_min_margin_low_ps']}/{v['sim_min_margin_high_ps']} ps (need {margin_ps}) worst {v['sim_worst_ports']}")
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


START_OUT = "cland_tstart_out"


def _type_has_pin(plan, ptype, pin):
    lc = ((plan["partition_types"].get(ptype) or {}).get("clock") or {}).get("landing_contract") or {}
    return any(q.get("name") == pin for q in (lc.get("pins") or []))


def start_topology(plan, ca):
    """Start-tree rows of the bridge origins; routed types never gain a pin.  -> (rows, report), BridgeError on any problem.

    Each bridge is its own count origin (parts row) and hangs in the start tree off the region R of the source partition of
    the lowest-id `_br` port.  If the origin partition of R already carries the launch pin cland_tstart_out on its
    type, the edge is the real -> real edge (launch_part = that origin).  Otherwise (a routed type without that pin: pc / phy
    families) the bridge becomes a child of the SAME start-tree parent as R, a virtual start stage ('st:' region): a stage ->
    real edge, which needs only the capture pin cland_tstart_in on the bridge type (a new type), no pin on any routed type.
    rows = dict(parts, regions, start_ports); report[bridge] = dict(mode, parent, launch_part, source_partition, source_region).
    Edge fall / pad are placeholders (rise, 0): the real values come from count_align_plan on the kit's tap arrivals."""
    ptype = {p["name"]: p["type"] for p in plan["partitions"]}
    first, errs, rows, rep = {}, [], dict(parts={}, regions={}, start_ports={}), {}
    bridge_pieces(plan)            # every `_br` port must pair into a bridge (BridgeError otherwise)
    isbr = lambda n: ptype.get(n, "").startswith(PROTO)
    for p in sorted(plan["ports"], key=lambda q: q["id"]):
        if not p["id"].endswith("_br"):
            continue
        # the bridge's neighbour = the non-bridge end of the lowest-id `_br` port (the rule of DIE-KV's gen_bridge_trial.py v5)
        br, src = (p["dst"]["part"], p["src"]["part"]) if isbr(p["dst"]["part"]) else (p["src"]["part"], p["dst"]["part"])
        first.setdefault(br, (src, p["id"]))
    for br in sorted(first):
        src = first[br][0]
        part = ca["parts"].get(src)
        if part is None:
            errs.append(f"{br}: source partition {src} has no bind role")
            continue
        R = part["region"]
        reg = ca["regions"].get(R)
        if reg is None:
            errs.append(f"{br}: region {R} of {src} is not in count_aligned.regions")
            continue
        if br in ca["parts"] or br in ca["regions"]:
            errs.append(f"{br}: already has a bind role / region")
            continue
        org = reg.get("origin_part")
        if org in ptype and _type_has_pin(plan, ptype[org], START_OUT):
            mode, parent, launch = "real", R, org
        else:
            par = reg.get("parent")
            if not (isinstance(par, str) and par.startswith("st:") and par in ca["regions"]):
                errs.append(f"{br}: origin {org} of {R} has no {START_OUT} and {R} has no virtual start-stage parent ({par!r})")
                continue
            mode, parent, launch = "stage", par, None
        tp = f"start:{parent}->{br}"
        if tp in ca["start_ports"]:
            errs.append(f"{br}: start port {tp} already exists")
            continue
        rows["parts"][br] = dict(region=br, role="origin", src=None, stages=0)
        rows["regions"][br] = dict(parent=parent, tree_port=tp, edge_fall=False, pad=0, origin_part=br)
        rows["start_ports"][tp] = dict(src=parent, dst=br, launch_part=launch, capture_part=(None if launch else br),
                                       src_part=(launch if launch else parent), dst_part=br)
        rep[br] = dict(mode=mode, parent=parent, launch_part=launch, source_partition=src, source_region=R)
    if errs:
        raise BridgeError(errs)
    return rows, rep


def main_start(argv=None):
    ap = argparse.ArgumentParser(prog="kv_bridge_landing.py start", description=start_topology.__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"), ap.add_argument("sidecar_in"), ap.add_argument("sidecar_out")
    a = ap.parse_args(argv)
    plan, side = _load(a.plan), _load(a.sidecar_in)
    ca = side["count_aligned"]
    for k in ("parts", "regions", "start_ports"):          # a previous (trial) bridge topology is replaced, never merged
        for key in [x for x in ca[k] if x.startswith("bb_") or (k == "start_ports" and "->bb_" in x)]:
            del ca[k][key]
    rows, rep = start_topology(plan, ca)
    for k in rows:
        ca[k].update(rows[k])
    side["start_topology_meta"] = dict(tool="kv_bridge_landing.py start", report=rep, command=" ".join(sys.argv))
    json.dump(side, open(a.sidecar_out, "w"), separators=(",", ":"))
    print("bridges", len(rep), dict(collections.Counter(r["mode"] for r in rep.values())))
    return 0


def _load(path):
    with open(path) as f:
        return json.load(f)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"), ap.add_argument("counted_sidecar"), ap.add_argument("bind_json")
    ap.add_argument("--out", required=True)
    ap.add_argument("--sidecar-out")
    ap.add_argument("--margin-ps", type=float, default=100.0)
    ap.add_argument("--depth1", type=int, default=4)
    ap.add_argument("--candidates")
    ap.add_argument("--strap-check", nargs=2, action="append", metavar=("NETLIST", "SDC"), default=[],
                    help="counted 6_final.v and 6_final.sdc of a destination type (repeatable): every strap_ca port bit must be in set_false_path")
    a = ap.parse_args(argv)
    plan, side, b = (_load(x) for x in (a.plan, a.counted_sidecar, a.bind_json))
    cand = json.load(open(a.candidates)) if a.candidates else None
    fall = _cab().write_fall_ports(b, plan)
    patch, errs = build(plan, side["count_aligned"], b, a.margin_ps, a.depth1, candidates=cand, fall=fall)
    for nlf, sdf in a.strap_check:
        miss, extra, n = strap_false_path_check(open(nlf).read(), open(sdf).read())
        if miss or extra or n < 1:
            errs.append(f"strap/set_false_path {nlf}: missing {miss[:3]} extra {extra[:3]} statements {n}")
    print("pieces", len(patch["pieces"]), "errors", len(errs))
    for e in errs[:50]:
        print("ERROR", e)
    if errs:
        return 1
    json.dump(patch, open(a.out, "w"), indent=1, sort_keys=True)
    if a.sidecar_out:
        out = copy.deepcopy(side)
        out["count_aligned"] = merge(side["count_aligned"], patch)
        json.dump(out, open(a.sidecar_out, "w"), separators=(",", ":"))
    return 0


if __name__ == "__main__":
    sys.exit(main_start(sys.argv[2:]) if sys.argv[1:2] == ["start"] else main())
