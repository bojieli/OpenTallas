#!/usr/bin/env python3
"""LATCHECK-1 11-12: AS-BUILT lane latency == latency table, on every plan lane of a bind (structural, no kit run).

The token schedule is static (no handshake): a lane that delivers on a different cycle than the latency table pairs the
wrong beat at the consumer.  The bind prices each lane in the table, but the KIT later inserts source-side stations
(kit_istations.py --apply: u_ist_<bus>_<j> before u_bout_<bus>) that a bind without kit_source_station_pricing has
ALREADY counted in the receiver pad (u_lpad_<bus> ot_dp_dly D).  The bind-only RTL (and the token sim run on it) cannot
see this: the lane is long by the kit's source count (QC cb lanes +2, HBM N4U_NE +9; COORD 11-12 15:29 ruling).

Per plan lane (spine lanes skipped), the delivered stage count is read from the BOUND RTL instances plus what the kit
WILL insert, predicted from the plan's internal_stations exactly as kit_istations.py does it:
  source  : u_bout_<o> (1; a registered hard pin = the macro register, 1) + u_bout_<o>_pad<j> + u_ist_<o>_<j> already
            in the bound RTL (native stations) + one core pin-face chain u_ist_<o>__<cores>_<g>_<j> (bound or kit)
            + the bound out-bus station chain u_lob_<o>__<leaf>__<port>_<bit>_<k> (asbuilt.land_intra_stations "bus:<o>"
            nets, bind_intra_stations.py: every bit of the bus carries the same depth)
            + KIT bus chain: depth(bus:<o>) - (pads + bound u_ist), never below 0
  ft      : u_ft_<ob>_<k> + u_fx_<ob>_<k> (cross-tap hop flops) in every feedthrough partition of the lane
  landing : the bound clock-landing cycles of the lane (sum over its crossings; a count-aligned ring is priced at its
            table K, never at its flop count)
  receiver: u_bin_<i> (1; registered hard pin 1) + u_bin_<i>_pad<j> + u_lpad_<i> D + bound u_ist_<i>_<j> + core chain
            + KIT bus chain: 0 when a packed u_lpad_<i> exists (kit_istations packed_input_delay absorbs the IN stations
            into the D registers), else depth(bus:<i>) - (pads + bound u_ist)
FAIL unless delivered == the plan latency table cycles (latency.lanes[lane].cycles).  An end whose partition module is
not in the bind RTL (dissolved / no generated module) is UNOBSERVED (listed, not a failure: nothing to count).

Wired into `bind.py bind` (every lane, one pass, LANE_ASBUILT errors; a strict bind fails on any).  Standalone, read-only
on an existing bind output dir:
  lane_asbuilt_latency.py BIND_DIR PLAN.json [--asbuilt MANIFEST] [--pricing as-bound|on] [--tsv OUT.tsv] [--json OUT]
--pricing on predicts the same bind with asbuilt kit_source_station_pricing true (receiver pad D - kit source depth,
native_istations.annotate_kit's rule) so an OFF bind shows what the switch would change.  Each FAIL carries a cause class (DOUBLE_PAD: kit source stations
also in the receiver pad; STALE_TABLE: latency row 'fixed' != the lane's fixed_cycles; UNPRICED_KIT_STATIONS: the excess
is kit-inserted stations the lane's fixed_cycles never priced; OTHER).
Exit 0 PASS, 4 FAIL, 5 no failure but some lane UNOBSERVED, 1 no bound top (EMIT stopped)."""
import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import latency_policy as LP  # noqa: E402
import core_latency as CL  # noqa: E402  (declared hard-core cycles, CORE-LAT-1)
import latency_tol as LT  # noqa: E402  (per-lane receiver tolerance: tol N / "any")

INST_RX = re.compile(r"^[ \t]*(\w+)[ \t]*(#\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\))?\s*(u_(?:bout|bin|lpad|ist|lob|ft|fx|rs)_\w+)\s*\(",
                     re.M)
D_RX = re.compile(r"\.D\(\s*(\d+)\s*\)")
HDR_RX = re.compile(r"partition type (\S+?)\.\s")
OUT_RING_RX = re.compile(r"^\s*ot_dp_st #\(\.W\(\d+\)\) u_bout_(\w+) \([^;]*?\.d\(r8b_(strap_r8pad_out_\w+)\)", re.M)
MOD_RX = re.compile(r"^\s*module\s+(\w+)", re.M)
TOP_INST_RX = re.compile(r"^[ 	]*(\w+)\s*(?:#\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)\s*)?(\w+)\s*\(", re.M)
LANE_TIE_RX = re.compile(r"\.(strap_r8pad_(?:lane|out)_\w+)\(\s*(\d+\s*'\s*[bBhHdD]\s*[0-9a-fA-F_]+)\s*\)")


def sv_id(s):
    """gen_rtl.sv_id (kept local so the CLI runs from a lone copy)"""
    return re.sub(r"[^A-Za-z0-9_]", "_", s)


def inst_id(s):
    """bind.sv_id: the bound top's partition INSTANCE name (collapses "_+", strips, "n" before a digit), e.g. split piece
    s_7N_C__strip_S -> instance s_7N_C_strip_S (FLOW-STRIPBODY-R2 11-22)"""
    s = re.sub(r"_+", "_", sv_id(s)).strip("_")
    return s if s and not s[0].isdigit() else "n" + s


def lane_pad_ties(top_text):
    """Read the actual static lane-count literals from the emitted die top."""
    if "strap_r8pad_lane_" not in top_text and "strap_r8pad_out_" not in top_text:
        return {}
    from straps import literal_bits

    ties = {}
    for m in TOP_INST_RX.finditer(top_text):
        end = top_text.find(");", m.end())
        if end < 0:
            continue
        for name, literal in LANE_TIE_RX.findall(top_text[m.end():end]):
            try:
                bits = literal_bits(literal)
            except ValueError:
                continue
            ties[m[2], name] = (len(bits), sum(bit << i for i, bit in enumerate(bits)))
    return ties


class ModuleIndex:
    """the lane-stage instances of one bound partition module: name -> (master, D)"""

    def __init__(self, text, count_ties=None):
        self.inst = {}
        self.counted = {}
        self.count_ties = count_ties or {}
        for m in INST_RX.finditer(text):
            d = D_RX.search(m.group(2) or "")
            self.inst[m.group(3)] = (m.group(1), int(d.group(1)) if d else None)
        if any(master == "ot_dp_dly_cnt" and name.startswith("u_lpad_")
               for name, (master, _) in self.inst.items()):
            from r8_strap_lec import banks_of

            self.counted = {b["inst"]: b for b in banks_of(text) if b["inst"].startswith("u_lpad_")}
        self._chains = None
        self.out_rings = {}                          # PAD-RING 12-25: out bus -> (strap site, fixed stages) of its sender bank
        for m in OUT_RING_RX.finditer(text) if "strap_r8pad_out_" in text else ():
            n, site = m.group(1), m.group(2)
            fixed = [int(d) for x in "ft" for d in re.findall(rf"^\s*ot_dp_dly #\(\.W\(\d+\), \.D\((\d+)\)\) u_r8b_{site}_{x} \(", text, re.M)]
            fixed += [4 + int(d) for d in re.findall(rf"^\s*ot_dp_dly_ram_cnt #\(\.W\(\d+\)\) u_r8b_{site}_x0 \([^;]*\.strap_cnt\(7'd(\d+)\)", text, re.M)]
            ring = re.findall(rf"^\s*(ot_dp_dly_ram_cnt|ot_dp_dly_cnt) [^;]*\.strap_cnt\({site}\)", text, re.M)
            self.out_rings[n] = (site, sum(fixed) + (4 if "ot_dp_dly_ram_cnt" in ring else 0) if ring else None)

    def out_ring(self, n, part):
        """stages of the sender's lane-pad bank before u_bout_<n>, from the RTL and the tie in the die top (0 = no bank)"""
        if n not in self.out_rings:
            return 0
        site, fixed = self.out_rings[n]
        tie = self.count_ties.get((sv_id(part), site)) or self.count_ties.get((inst_id(part), site))
        if fixed is None or not tie:
            raise ValueError(f"{part}.{n}: sender bank {site} without its delay cell or its parent tie")
        return fixed + tie[1]

    def has(self, name):
        return name in self.inst

    def pads(self, side, n):
        rx = re.compile(rf"u_b{side}_{re.escape(n)}_pad(\d+)")
        return sorted(int(m.group(1)) for k in self.inst for m in [rx.fullmatch(k)] if m)

    def ist(self, n):
        rx = re.compile(rf"u_ist_{re.escape(n)}_(\d+)")
        return sorted(int(m.group(1)) for k in self.inst for m in [rx.fullmatch(k)] if m)

    def lob_depth(self, n):
        """depth of the bound out-bus station chains u_lob_<n>__<leaf>__<port>_<bit>_<k> (one depth per bus)"""
        rx = re.compile(rf"u_lob_{re.escape(n)}__(\w+)_(\d+)")
        by = defaultdict(set)
        for k in self.inst:
            m = rx.fullmatch(k)
            if m:
                by[m.group(1)].add(int(m.group(2)))
        return max((len(v) for v in by.values()), default=0)

    def core_chain_depth(self, n):
        """deepest per-core pin-face chain u_ist_<n>__<tag>_<j> (every chain of one bus has one depth)"""
        rx = re.compile(rf"u_ist_{re.escape(n)}__(\w+)_(\d+)")
        by = defaultdict(set)
        for k in self.inst:
            m = rx.fullmatch(k)
            if m:
                by[m.group(1)].add(int(m.group(2)))
        return max((len(v) for v in by.values()), default=0)

    def counted_lpad(self, n):
        return self.inst.get(f"u_lpad_{n}", (None, None))[0] == "ot_dp_dly_cnt"

    def lpad(self, n, part=None):
        inst = f"u_lpad_{n}"
        v = self.inst.get(inst)
        if not self.counted_lpad(n):
            return None if v is None else int(v[1] or 0)
        bank = self.counted.get(inst)
        if not bank:
            raise ValueError(f"{part}.{inst}: invalid counted receiver bank")
        tie = self.count_ties.get((sv_id(part), bank["site"])) if part else None
        if not tie or tie[0] != bank.get("CW", 4) or tie[1] > bank["DMAX"]:
            raise ValueError(f"{part}.{inst}: missing or invalid parent tie {bank['site']}")
        return tie[1]

    def ft(self, o):
        rx = re.compile(rf"u_f[tx]_{re.escape(o)}_(\d+)")
        return sum(1 for k in self.inst if rx.fullmatch(k))


def kit_depth(typ, bus):
    """kit_istations.py chain depths of bus:<bus> on a plan type -> (bus chain depth, core pin-face chain depth).
    Bus chain = the deepest non-core entry (bus_entries merges per-core rows; bit_route / exact rows of one conn extend
    one chain to the deepest); core chains (entries with 'core') all carry one depth (core_pin_stations)."""
    rows = [e for e in (typ or {}).get("internal_stations", []) if e.get("conn") == "bus:" + bus]
    return (max((len(e.get("regs_um", [])) for e in rows if not e.get("core")), default=0) + CL.out_cycles(typ, bus),
            max((len(e.get("regs_um", [])) for e in rows if e.get("core")), default=0))


def side_stages(ix, typ, bus, side, reg_hard, lpad_override=None):
    """-> (stages, detail dict, problems) of one lane end ('out' = source, 'in' = receiver)"""
    n = sv_id(bus)
    io = "out" if side == "out" else "in"
    det, prob = {}, []
    face = 1 if (reg_hard or ix.has(f"u_b{io}_{n}")) else 0
    if not face:
        prob.append(f"no u_b{io}_{n} face register")
    pads = ix.pads(io, n)
    ist = ix.ist(n)
    if ist and ist != list(range(len(ist))):
        prob.append(f"u_ist_{n}_* not a contiguous chain {ist[:6]}")
    lp = lpad_override
    if lp is None and side == "in":
        lp = ix.lpad(n)
    lp = lp or 0
    bound_core = ix.core_chain_depth(n)
    kdep, kcore = (0, 0) if reg_hard else kit_depth(typ, bus)
    kit_core = 0 if bound_core else kcore
    have = len(pads) + len(ist)
    if side == "in" and (lp or ix.counted_lpad(n)):
        kit_bus = 0                                  # packed receiver delay absorbs the IN stations (packed_input_delay)
    else:
        kit_bus = max(0, kdep - have)
        if kdep and have > kdep:
            prob.append(f"bound {have} pad/station stages > {kdep} planned (kit_istations refuses)")
    det.update(face=face, pads=len(pads), bound_ist=len(ist), core_chain=bound_core or kit_core, lpad=lp,
               kit_ist=kit_bus + kit_core)
    lob = ix.lob_depth(n) if side == "out" else 0
    if lob:
        det.update(bound_lob=lob)                    # N4.1: bound out-bus stations (land_intra_stations bus nets)
    return face + len(pads) + len(ist) + (bound_core or kit_core) + lp + kit_bus + lob, det, prob


LEP_RIP_SEL = "OT_S81SL_LEP_RIP"
LEP_RXQ_BUSES = ("lepk_o", "ctrl_o", "ca_o", "cb_o", "ql_o", "tp_o")   # = lep_rip.RXQ_OUT_BUSES (test_lep_rip compares)


def lep_ri_cycles(typ, bus):
    """LEP-RIP-LATCHECK (COORD 11-24, FABLE): RIP relay stages of ot_s81sl_slice_lep on the ring-out ri, selected by the
    type's plan verilog_defines (OT_S81SL_LEP_RIP1 / RIP3 / OT_S81SL_LEP_RIP=<n>).  They are soft registers the bound RTL
    does not show (the bind reads the lep file as a library), so a type that selects RIP n has n cycles on every path to
    its lep ring-out bus (lepk_o*).  -> RIP, or None when the bus is not a lep ring-out of a RIP-selecting type.
    OT_S81SL_LEP_RXQ1 (12-25) adds one cycle in front of every receive-side output (ring-out, mu_rt, ca / cb, ql, tp_o);
    OT_S81SL_LEP_TXP<n> adds n in front of the link lanes (coll_o*)."""
    defs = (typ or {}).get("verilog_defines") or []
    rip = bus.startswith("lepk_o") and any(str(d).startswith(LEP_RIP_SEL) for d in defs)
    rxq = any("OT_S81SL_LEP_RXQ" in str(d) for d in defs) and bus.startswith(LEP_RXQ_BUSES)
    txp = any("OT_S81SL_LEP_TXP" in str(d) for d in defs) and bus.startswith("coll_o")     # = lep_rip.TXP_OUT_BUSES
    if not rip and not rxq and not txp:
        return None
    sys.path.insert(0, str(HERE.parent / "s81_dv"))
    from layer_prog import lep_rip  # noqa: E402  (the per-type table; the RTL selectors are its source)
    if not lep_rip.RTL.is_file():
        raise FileNotFoundError(f"LEP RIP: {lep_rip.RTL} missing (set OT_REPO_ROOT to the bound tree)")
    return lep_rip.lep_out_cycles(defs, bus)


def lep_ro_cycles(typ, bus):
    """LEP-ROS-LATCHECK (COORD 11-24, LATDEF-C8): ROS input face stages of ot_s81sl_slice_lep on the lep inputs ro / t_host /
    t_kd / mu_c, fed from the type IN buses lepk_i* / lepf_i* / unit_i* (lep_rip.ROS_IN_BUSES), selected by verilog_defines
    (OT_S81SL_LEP_ROS2 / ROS3 / OT_S81SL_LEP_ROS=<n>).  Soft registers the bound RTL does not show, as RIP.  -> ROS, or None."""
    defs = (typ or {}).get("verilog_defines") or []
    if not any(str(d).startswith("OT_S81SL_LEP_ROS") for d in defs):
        return None
    sys.path.insert(0, str(HERE.parent / "s81_dv"))
    from layer_prog import lep_rip  # noqa: E402
    if not bus.startswith(lep_rip.ROS_IN_BUSES):
        return None
    if not lep_rip.RTL.is_file():
        raise FileNotFoundError(f"LEP ROS: {lep_rip.RTL} missing (set OT_REPO_ROOT to the bound tree)")
    return lep_rip.lep_ro_ros(defs)


def plan_hops(plan):
    """lane id -> [(ft partition, out bus)] from the plan's port chain"""
    ports = {x["id"]: x for x in plan.get("ports", [])}
    out = {}
    for ln in plan.get("lanes", []):
        hp = [ports[q] for q in ln.get("ports", []) if q in ports]
        out[ln["id"]] = [(x["dst"]["part"], y["src"]["bus"]) for x, y in zip(hp, hp[1:])]
    return out


def kit_source_pricing(typ, bus, lane_fixed, native_src):
    """the receiver pad cut native_istations.annotate_kit applies with kit_source_station_pricing on (0 = none)"""
    if native_src:
        return 0
    n = kit_depth(typ, bus)[0]
    return n if n and lane_fixed >= n else 0


def source_cut(ms, typ, bus_out, lane_fixed):
    """the kit source stations a kit_source_station_pricing bind cut from this lane's receiver pad: the lane's source
    bus chain depth unless the source stations are native (u_ist_<o>_* already in the bound source module)"""
    return kit_source_pricing(typ, bus_out, lane_fixed, bool(ms is not None and ms.ist(sv_id(bus_out))))


def source_cuts(plan, rows, module_of, ptype_of, types, sel=True):
    """VERIFY-PRICING-1 11-12: {(source partition, bus_out): (cut, lane)} for a bind made with asbuilt
    kit_source_station_pricing = sel (true, or a type list; split variants follow split_of).  The same station source
    and rule as check(), so bind verify credits exactly the stations this check counts as kit-inserted at the source."""
    if not sel:
        return {}
    only = None if sel is True else set(sel)
    fixed = {x["id"]: int(x.get("fixed_cycles", 0) or 0) for x in plan.get("lanes", [])}
    out = {}
    for r in rows:
        lane = r.get("lane")
        if not lane:
            continue
        st = ptype_of(r["src"])
        typ = types.get(st)
        if only is not None and st not in only and (typ or {}).get("split_of") not in only:
            continue
        ms = module_of(r["src"])
        if ms is None:
            continue
        md = module_of(r["dst"])
        if md is not None and md.has(f"u_rs_{sv_id(r['bus_in'])}"):
            continue                                 # reset spine (ot_dp_rsync): no lane latency
        n = source_cut(ms, typ, r["bus_out"], fixed.get(lane, 0))
        if n:
            out[(r["src"], r["bus_out"])] = (n, lane)
    return out


def source_core_cuts(plan, rows, module_of, ptype_of, types, sel=True):
    """QC-VERIFY-KITCORE: {(source partition, bus_out): (n, lane)} per-core pin-face chains (internal_stations entries
    with 'core') that the SOURCE kit inserts and the bound source module does not hold.  check() counts them in the
    source end (side_stages kit_core); source_cuts() holds only the bus chain."""
    if not sel:
        return {}
    only = None if sel is True else set(sel)
    out = {}
    for r in rows:
        lane = r.get("lane")
        if not lane or "src" in set(r.get("macro_pin_reg_ends") or ()):
            continue
        st = ptype_of(r["src"])
        typ = types.get(st)
        if only is not None and st not in only and (typ or {}).get("split_of") not in only:
            continue
        ms, md = module_of(r["src"]), module_of(r["dst"])
        if ms is None or ms.core_chain_depth(sv_id(r["bus_out"])):
            continue
        if md is not None and md.has(f"u_rs_{sv_id(r['bus_in'])}"):
            continue                                 # reset spine: no lane latency
        n = kit_depth(typ, r["bus_out"])[1]
        if n:
            out[(r["src"], r["bus_out"])] = (n, lane)
    return out


def check(plan, rows, module_of, ptype_of, types, landing_of, *, spine=(), pricing=None):
    """rows: bind_latency buses (lane, src, dst, bus_out, bus_in, macro_pin_reg_ends?); module_of(part) -> ModuleIndex
    or None; ptype_of(part) -> plan type name; types: type name -> plan type; landing_of(lane) -> bound landing cycles.
    pricing: None = count the receiver pad as bound; "on" = predict kit_source_station_pricing true on a bind made
    without it (pad D - kit source depth); "off" = predict it false on a bind made with it (pad = table - boundary - ft
    - landing - native source stations, as lane_pad() without the kit term).  -> (records, errors)"""
    table = plan.get("latency", {}).get("lanes", {})
    fixed = {x["id"]: int(x.get("fixed_cycles", 0) or 0) for x in plan.get("lanes", [])}
    hops = plan_hops(plan)
    tols = LT.lane_tols(plan)                        # LATENCY-TOL: {lane: N | 'any'} (empty = equality everywhere)
    recs, errs = [], []
    for r in rows:
        lane = r.get("lane")
        if not lane or lane in spine:
            continue
        s, d = r["src"], r["dst"]
        ms, md = module_of(s), module_of(d)
        if md is not None and md.has(f"u_rs_{sv_id(r['bus_in'])}"):
            continue                                 # reset spine (ot_dp_rsync): no lane latency
        reg = set(r.get("macro_pin_reg_ends") or ())
        st, dt = ptype_of(s), ptype_of(d)
        rec = dict(lane=lane, src=s, src_type=st, bus_out=r["bus_out"], dst=d, dst_type=dt, bus_in=r["bus_in"],
                   table=int(table.get(lane, {}).get("cycles", r.get("plan_cycles", 2))),
                   bind_plan_cycles=r.get("plan_cycles"))
        tol = tols.get(lane)
        if tol is not None:
            rec["tol"] = tol
        if (ms is None or md is None) and tol == "any":
            rec.update(verdict="ELASTIC", why="tol any")
            recs.append(rec)
            continue
        if ms is None or md is None:
            rec.update(verdict="UNOBSERVED", why="no bound module for " + ", ".join(
                p for p, m in ((s, ms), (d, md)) if m is None))
            recs.append(rec)
            continue
        probs = []
        sn, sdet, p1 = side_stages(ms, types.get(st), r["bus_out"], "out", "src" in reg)
        rip = lep_ri_cycles(types.get(st), r["bus_out"])
        if rip is not None:
            declared = CL.out_cycles(types.get(st), r["bus_out"])
            sdet.update(lep_rip=rip, lep_rip_declared=declared)
            sn += rip - declared                     # the RTL's RIP stages, whatever the plan declared
            if rip != declared:
                p1.append(f"lep RIP {rip} on {r['bus_out']} but soft_latency declares {declared}")
        try:
            ring = ms.out_ring(sv_id(r["bus_out"]), s)
        except ValueError as exc:
            p1.append(str(exc))
            ring = 0
        if ring:
            sn += ring
            sdet["ring"] = ring
        ft = 0
        for part, ob in hops.get(lane, []):
            mf = module_of(part)
            if mf is None:
                probs.append(f"ft partition {part}: no bound module")
                continue
            ft += mf.ft(sv_id(ob))
        land = int(landing_of(lane) or 0)
        cut = source_cut(ms, types.get(st), r["bus_out"], fixed.get(lane, 0))
        try:
            lp = md.lpad(sv_id(r["bus_in"]), d)
        except ValueError as exc:
            probs.append(str(exc))
            lp = 0
        override = lp
        if pricing == "on" and cut and lp is not None:
            override = max(0, lp - cut)
        elif pricing == "off" and cut:
            override = max(0, rec["table"] - 2 - ft - land - sdet["bound_ist"])
        if pricing:
            rec["pricing_cut"] = cut
        dn, ddet, p2 = side_stages(md, types.get(dt), r["bus_in"], "in", "dst" in reg, override)
        ros = lep_ro_cycles(types.get(dt), r["bus_in"])
        if ros is not None:
            declared_in = CL.soft_in_cycles(types.get(dt), r["bus_in"])
            ddet.update(lep_ros=ros, lep_ros_declared=declared_in)
            dn += ros                                # the RTL's ROS stages (side_stages counts no receiver soft cycles)
            if ros != declared_in:
                p2.append(f"lep ROS {ros} on {r['bus_in']} but soft_latency.in declares {declared_in}")
        probs += [f"src {x}" for x in p1] + [f"dst {x}" for x in p2]
        tot = sn + ft + land + dn
        rec.update(source=sdet, receiver=ddet, ft=ft, landing=land, delivered=tot, delta=tot - rec["table"],
                   verdict=(LT.verdict(tot - rec["table"], tol) if not probs else "ELASTIC" if tol == "any" else "FAIL"))
        if probs:
            rec["problems"] = probs
        if rec["verdict"] == "FAIL":
            # cause class (report only; the gate is delivered == table):
            #  DOUBLE_PAD   kit source stations also counted in the receiver pad (kit_source_station_pricing off)
            #  STALE_TABLE  latency-table row 'fixed' != the lane's fixed_cycles (table not regenerated)
            cls = []
            if cut and sdet["kit_ist"] and ddet["lpad"] and rec["delta"] == min(cut, ddet["lpad"]):
                cls.append("DOUBLE_PAD")
            trow = table.get(lane)
            if trow is not None and int(trow.get("fixed", 0) or 0) != fixed.get(lane, 0):
                cls.append("STALE_TABLE")
            if sdet.get("lep_rip") is not None and sdet["lep_rip"] != sdet["lep_rip_declared"]:
                cls.append("LEP_RIP_UNDECLARED")         # kit/plan RIP stages the table and soft_latency never priced
            if ddet.get("lep_ros") is not None and ddet["lep_ros"] != ddet["lep_ros_declared"]:
                cls.append("LEP_ROS_UNDECLARED")         # ROS input stages the table and soft_latency.in never priced
            if not cls and 0 < rec["delta"] <= sdet["kit_ist"] + ddet["kit_ist"]:
                cls.append("UNPRICED_KIT_STATIONS")      # kit stations the table (lane fixed_cycles) never priced
            rec["class"] = cls or ["OTHER"]
            errs.append(f"LANE_ASBUILT {lane}: delivered {tot} != latency table {rec['table']} ({rec['delta']:+d}; "
                        f"src {s}.{r['bus_out']} face {sdet['face']} pads {sdet['pads']} ist {sdet['bound_ist']} "
                        f"core {sdet['core_chain']} kit {sdet['kit_ist']} + ft {ft} + landing {land} + dst {d}.{r['bus_in']} "
                        f"face {ddet['face']} pads {ddet['pads']} ist {ddet['bound_ist']} core {ddet['core_chain']} "
                        f"lpad D{ddet['lpad']} kit {ddet['kit_ist']})" + (f" [{'; '.join(probs)}]" if probs else ""))
        recs.append(rec)
    return recs, errs


def summary(recs):
    c = Counter(r["verdict"] for r in recs)
    return dict(lanes=len(recs), passed=c.get("PASS", 0), failed=c.get("FAIL", 0), unobserved=c.get("UNOBSERVED", 0),
                **({"lane_elastic": c["ELASTIC"]} if c.get("ELASTIC") else {}), **({"tol_pass": c["TOL-PASS"]} if c.get("TOL-PASS") else {}),
                delta=dict(sorted(Counter(r["delta"] for r in recs if r["verdict"] == "FAIL").items())),
                classes=dict(Counter("+".join(r["class"]) for r in recs if r["verdict"] == "FAIL")),
                verdict="FAIL" if c.get("FAIL") else "INCOMPLETE" if c.get("UNOBSERVED") else "PASS")


# ---- in-bind hook (bind.py cmd_bind) ---------------------------------------------------------------------------------
def bind_check(B, out, lat):
    """run on the RTL this bind just emitted (out/rtl) -> (records, errors)"""
    rtl = Path(out) / "rtl"
    idx = {}
    ties = lane_pad_ties(next(rtl.glob("*_bound_top.sv")).read_text()) if getattr(B, "lane_count_pads", None) or getattr(B, "strap_out", None) else {}

    def module_of(p):
        if p not in B.parts:
            return None
        mod = B.types.get(B.parts[p].get("type"), {}).get("module")
        if mod not in idx:
            f = rtl / f"{mod}.sv"
            idx[mod] = ModuleIndex(f.read_text(), ties) if mod and f.is_file() else None
        return idx[mod]
    spine = {L["lane"] for L in B.links if L.get("spine") and L.get("lane")}
    land = defaultdict(int)
    for L in B.links:
        if L.get("lane"):
            land[L["lane"]] = max(land[L["lane"]], int(L.get("clock_landing_cycles", 0)))
    return check(B.plan, lat, module_of, lambda p: B.parts.get(p, {}).get("type"), B.types, land.get, spine=spine)


# ---- standalone CLI on a bind output dir ----------------------------------------------------------------------------
def load_bind_dir(bd, plan, plan_path=None, *, probe_top=False):
    from bind_sink_sidecar import reject_placement_probe
    reject_placement_probe(bd)
    bd = Path(bd)
    rtl = bd / "rtl"
    mod_file, type_mod = {}, {}
    for f in rtl.glob("*.sv"):
        with open(f, errors="replace") as fh:
            head = fh.read(4096)
        h = HDR_RX.search(head)
        m = MOD_RX.search(head)
        if h and m:
            mod_file[m.group(1)] = f
            type_mod[h.group(1)] = m.group(1)
    top_dir = bd / "probe_top" if probe_top else rtl
    top = next(top_dir.glob("*_bound_top.sv"), None)
    part_mod = {}
    if top is not None:
        txt = top.read_text(errors="replace")
        ties = lane_pad_ties(txt)
        for m in TOP_INST_RX.finditer(txt):
            if m.group(1) in mod_file:
                part_mod[m.group(2)] = m.group(1)
    mod_type = {v: k for k, v in type_mod.items()}
    parts = plan["partitions"]
    parts = {p["name"]: p for p in parts} if isinstance(parts, list) else parts
    idx = {}

    if top is None:
        # an EMIT stop leaves no bound top: partition -> module is then unknown (split / canon types), refuse
        raise SystemExit(f"lane_asbuilt_latency: {top_dir} has no *_bound_top.sv (the requested top was not emitted); "
                         "nothing to check")

    def module_of(p):
        mod = part_mod.get(sv_id(p)) or part_mod.get(inst_id(p))
        if mod is None:
            return None
        if mod not in idx:
            idx[mod] = ModuleIndex(mod_file[mod].read_text(errors="replace"), ties)
        return idx[mod]

    def ptype_of(p):
        mod = part_mod.get(sv_id(p)) or part_mod.get(inst_id(p))
        return mod_type.get(mod) or parts.get(p, {}).get("type")
    rep = json.loads((bd / "bind_report.json").read_text()) if (bd / "bind_report.json").is_file() else {}
    types = dict(plan["partition_types"])
    for sp in rep.get("type_splits") or []:          # bind-made split types inherit their base type's stations
        if isinstance(sp, dict) and sp.get("type") and sp.get("split_of") in types:
            types.setdefault(sp["type"], types[sp["split_of"]])
    for tn in list(mod_type.values()):
        if tn not in types:
            base = re.sub(r"_v\d+$", "", tn)
            if base in types:
                types[tn] = types[base]
    cl = next((p for p in (bd / "bind_clock_landings.json", bd.parent / "bind_clock_landings.json") if p.is_file()), None)
    land = defaultdict(int)
    if cl is not None:
        d = json.loads(cl.read_text())
        # QC-REGION-1 COUNT FRAME: the landing cycles must be in the plan's frame (clock.spine.feed); legacy = no-op
        import count_frame as CF
        try:
            CF.check_same(d.get("count_frame"), CF.load(plan, plan_path), f"{cl}")
        except CF.FrameError as ex:
            raise SystemExit(f"lane_asbuilt_latency: {ex}")
        if isinstance(d.get("lane_added_cycles"), dict):
            land.update({k: int(v) for k, v in d["lane_added_cycles"].items()})
        else:
            for q in d.get("ports", []):
                land[q["lane"]] += int(q.get("added_cycles", 0))
    rows = json.loads((bd / "bind_latency.json").read_text())["buses"]
    return rows, module_of, ptype_of, types, land.get, part_mod


def internal_pipe_digest(rec):
    """sha256[:16] of the canonical bind_core_input_pipe.json record ({"<leaf>.<port>[bit]": D})"""
    import hashlib
    return hashlib.sha256(json.dumps(rec, sort_keys=True, separators=(",", ":")).encode()).hexdigest()[:16]


def internal_pipe_check(plan, bind_dir):
    """S81-COLGEN-3 11-17 (COORD: lane latency is a blocking gate).  The S81 compiler / token sim do not read
    bind_core_input_pipe.json (only bind.py / bind_verify.py and the QC s25 event do), so relay_depth stages (internal cycles
    on a frame wire, invisible to the boundary lane count above) would silently break the static schedule.  When the plan carries
    any partition_types[*].relay_depth row, the declared record must be acknowledged: plan latency.internal_pipe_ack.digest ==
    internal_pipe_digest(record), written by the S81 event only after the token sim / compiler ran WITH those cycles.
    OWNER r703/r704 (no stops; bind and LATCHECK are post-change warnings): the finding is a WARNING naming S81-DIE-R3, who owns
    the token-sim / compiler step and the ack in its next S81 event; it never fails a bind or LATCHECK.
    No relay_depth row = no check (byte-identical behaviour).  Returns (warnings, info)."""
    has = any(t.get("relay_depth") for t in (plan.get("partition_types") or {}).values())
    if not has:
        return [], {}
    f = Path(bind_dir) / "bind_core_input_pipe.json"
    rec = json.loads(f.read_text()) if f.is_file() else {}
    dig = internal_pipe_digest(rec)
    ack = ((plan.get("latency") or {}).get("internal_pipe_ack") or {}).get("digest")
    info = dict(sink_bits=len(rec), cycles=sum(int(v) for v in rec.values()), digest=dig, ack=ack)
    if ack == dig:
        return [], info
    return [f"LANE_ASBUILT WARN INTERNAL_PIPE_UNACKED (owner S81-DIE-R3, next S81 event): {len(rec)} declared internal-pipe sink bits (+{info['cycles']} cycles summed over "
            f"bits) in bind_core_input_pipe.json, digest {dig}, plan latency.internal_pipe_ack = {ack}: the token sim / compiler must "
            "run with these cycles and the event record the digest"], info


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bind_dir")
    ap.add_argument("plan")
    ap.add_argument("--asbuilt", help="the bind's asbuilt manifest (reads kit_source_station_pricing for the report)")
    ap.add_argument("--pricing", choices=("as-bound", "on", "off"), default="as-bound",
                    help="as-bound, or predict the bind with kit_source_station_pricing on / off (needs --asbuilt)")
    ap.add_argument("--probe-top", action="store_true", help="audit a scoped bind using its probe_top, with other lanes reported as unobserved")
    ap.add_argument("--tsv")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    plan = json.loads(Path(a.plan).read_text())
    rows, module_of, ptype_of, types, landing_of, part_mod = load_bind_dir(a.bind_dir, plan, a.plan, probe_top=a.probe_top)
    ab = json.loads(Path(a.asbuilt).read_text()) if a.asbuilt else {}
    bound_sel = ab.get("kit_source_station_pricing")
    mode = None
    if a.pricing != "as-bound":
        if not a.asbuilt:
            raise SystemExit("lane_asbuilt_latency: --pricing on/off needs --asbuilt (the bind's switch state)")
        if bool(bound_sel) == (a.pricing == "on"):
            print(f"lane_asbuilt_latency: the bind already has kit_source_station_pricing {bool(bound_sel)}; = as bound")
        else:
            mode = a.pricing
    recs, errs = check(plan, rows, module_of, ptype_of, types, landing_of, pricing=mode)
    tol_errs = LT.validate(plan)                     # fail closed: bad tol / unmatched rule are errors in every mode
    errs = tol_errs + errs
    ip_warn, ip_info = internal_pipe_check(plan, a.bind_dir)
    for w in ip_warn:
        print(w)
    sm = summary(recs)
    if ip_info:
        sm["internal_pipe"] = ip_info
    sm.update(bind_dir=str(a.bind_dir), plan=str(a.plan), pricing=a.pricing, bound_pricing=bound_sel if a.asbuilt else "unknown",
              modules_indexed=len(set(part_mod.values())), scope="probe" if a.probe_top else "die")
    if a.json:
        Path(a.json).write_text(json.dumps(dict(summary=sm, lanes=recs), indent=1) + "\n")
    if a.tsv:
        with open(a.tsv, "w") as f:
            f.write("lane\tsrc_type\tbus_out\tdst_type\tbus_in\ttable\tdelivered\tdelta\tsrc_kit_ist\tdst_lpad\tdst_kit_ist\tft\tlanding\tverdict\tclass\n")
            for r in recs:
                s, d = r.get("source", {}), r.get("receiver", {})
                f.write("\t".join(str(x) for x in (r["lane"], r["src_type"], r["bus_out"], r["dst_type"], r["bus_in"], r["table"],
                                                   r.get("delivered", ""), r.get("delta", ""), s.get("kit_ist", ""),
                                                   d.get("lpad", ""), d.get("kit_ist", ""), r.get("ft", ""), r.get("landing", ""),
                                                   r["verdict"], "+".join(r.get("class", [])))) + "\n")
    for e in errs:
        print(e)
    print("LANE_ASBUILT", json.dumps(sm))
    if sm.get("lane_elastic") or sm.get("tol_pass"):
        print(f"LANE_ELASTIC {sm.get('lane_elastic', 0)} TOL_PASS {sm.get('tol_pass', 0)}")
    sm_mode = "strict" if LP.strict() else "advisory"
    print(f"LANE_ASBUILT_MODE {sm_mode}" + ("" if LP.strict() else f": {len(errs)} off-table lane(s) and {sm['unobserved']} unobserved lane(s) reported, never failures (OT_LATENCY_STRICT=1 restores rc 4/5)"))
    if tol_errs:
        return 4
    if not LP.strict():
        return 0
    return 4 if errs else 5 if sm["unobserved"] else 0


if __name__ == "__main__":
    sys.exit(main())
