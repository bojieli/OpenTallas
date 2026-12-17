#!/usr/bin/env python3
"""adv_stn_src_hop.py -- ADV-STN-SRC-HOP (KV-PV-REBUILD, COORD 12-17 GO; ADVISORY by default, never a gate unless OT_ADV_STN_SRC_HOP_GATE=1).

A hop from a SEATED source register to the first plan station that is longer than the reach (cbc_rules.REACH_GATE_UM, 405 um), and a
leg longer than the reach with no (or too few) stations.  Two real misses it exists for (KV, 12-16):

CASE 1  kv3_pv_v6e (TT -962 ps).  IST row conn=bus:o_astk_E__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_p_2: launch "bus i_astk_E...",
        from_um (1687.5, 0) on the S face, stations regs_um 1501,170 / 1126,189 / 751,171 / 375,171.  Every plan hop is <= 405 um from
        from_um (first hop 357 um), so every existing check passed.  The bound RTL shares the first station between THREE sources:
          ot_dp_st #(.W(768)) u_ist_<conn>_0 (.d({i_astk_E_..._q[127:0], i_astk_E_..._q[255:128], i_vport_E_N_vo_d2_q[127:0],
                      i_vport_E_N_vo_d2_q[255:128], i_vport_W_N_vo_d2_q[158:31], i_vport_W_N_vo_d2_q[286:159]}), ...)
        and the astk_E source register u_bin_i_astk_E_... is seated by rs_place_all at about (485, 1451) (relay_sites, N-left): the real
        first hop is 2,297 um (5.7x the reach).  vport_E sits at (702, 116) -> 853 um, vport_W at (1492, 78) -> 101 um.
        WHY THE EXISTING CHECKS MISSED IT (verified, see the PR): adv_bitscycle / adv_path_seat / adv_seatgap / leg405_perbit.internal_census
        measure from the row's from_um (the bus pin), not from the seated source register (leg405_perbit only overrides it with a
        PLACED geom.tsv, OT_ADV_LEG405_GEOM); adv_hop_gap judges register ends and the u_ist stations carry no relay_sites seat (their
        seat is regs_um of the row, kit istations.tcl), and its u_bin lookup reads '<inst>/q[0]' while the plan keys are '<inst>.q[i]'.
        This check takes the d expression of each FIRST station u_ist_<bus>_0 from the bound RTL, splits it per SOURCE register through
        adv_hop_gap's per-bit concat resolver, seats every source (relay_sites '<inst>.q[i]' bit centroid; a measured seat from
        OT_ADV_STN_SRC_HOP_SEATS / seats= overrides it) and measures seat -> regs_um[0] (no regs: -> to_um).  Per source:
          FLAG      hop > reach (stations needed = ceil(hop / reach) - 1, estimated ps over at adv_hop_gap.PS_PER_UM)
          OK        hop <= reach
          UNSEATED  no seat for the source register: UNKNOWN, never clean
        A bound RTL is needed for this part (strict bind out beside the plan / under the tree, as ADV-HOP-GAP); without it a
        'not checked' line names the gap.  Plan-only part below always runs.

CASE 2  kv3_pv_v5n (TT -1,582 ps), class C1: lane L2776, receiver leg i_vport_E_N_vo_d3_p (12 bits) -> face:o_vport_E_N_vo_d3 (652 bits),
        note "routed 1149 um round the hard cores, 0 register stage(s) credited"; no station row exists for the other 640 bits.
        Plan-only, from the cutroute_stage note ('routed N um', 'street widened the path to N um') of each internal_stations row:
          ZERO-STATION    the row has 0 stations (regs_um empty) and routed > reach
          UNDER-STAGED    routed / (stations + 1) > reach
          UNSTAGED-BITS   an out bus has a station row naming it ('-> face:<bus>') with routed > reach and the rows cover fewer
                          bits than the bus is wide: the uncovered bits have NO station row, counted as zero stations (never clean)

    findings(raw, plan_path, tree=None, bind_out=None, **kw) -> ["WARN ADV-STN-SRC-HOP ..."]   (FAIL lines with OT_ADV_STN_SRC_HOP_GATE=1)
    rows(raw, plan_path, tree=None, bind_out=None, **kw) -> (rows, stats)
        row = dict(type, kind, status, conn, src, bits, hop_um, plan_hop_um, stations, over_ps, ...); kinds SRC-HOP / LEG / UNSTAGED-BITS.
    kw: seats = {type: {register instance: (x, y)}} (measured, overrides relay_sites), types = set of type names, max_lines.
    env: OT_ADV_STN_SRC_HOP_SEATS = JSON file of the same seats; OT_ADV_STN_SRC_HOP_GATE=1 turns FLAG lines into FAIL lines.
"""
import glob
import json
import math
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import adv_hop_gap as H  # noqa: E402

CHECK = "ADV-STN-SRC-HOP"
REACH_UM = 405.0
MAX_LINES = 20
GATE_ENV = "OT_ADV_STN_SRC_HOP_GATE"
SEATS_ENV = "OT_ADV_STN_SRC_HOP_SEATS"
_IST = re.compile(r"^u_ist_(.+)_(\d+)$")
_ROUTED = re.compile(r"routed\s+(\d+(?:\.\d+)?)\s*um")
_WIDENED = re.compile(r"widened the path to\s+(\d+(?:\.\d+)?)\s*um")
_FACE = re.compile(r"->\s*face:([A-Za-z_][\w]*)")


def gate_on():
    return os.environ.get(GATE_ENV, "") == "1"


def _reach():
    try:
        import cbc_rules as C
        return float(getattr(C, "REACH_GATE_UM", REACH_UM))
    except Exception:  # noqa: BLE001
        return REACH_UM


def _src_label(inst):
    m = re.match(r"u_b(?:in|out)_(.+)$", inst)
    return m.group(1) if m else inst


def _seat_of(inst, rs, over):
    """-> ((x, y) or None, how, nbits): a measured seat (seats=), else the centroid of the plan's '<inst>.q[i]' relay_sites seats"""
    p = H._xy((over or {}).get(inst))
    if p:
        return p, "measured", 0
    pts = []
    for k, v in (rs or {}).items():
        if (k.startswith(inst + ".q[") or k.startswith(inst + "/q")) and H._xy(v):
            pts.append(H._xy(v))
    if not pts:
        return None, "none", 0
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)), "relay_sites", len(pts)


def _stage_drivers(insts):
    """net -> [(inst, port, lo, hi)] of the nets the ot_dp_* stages drive (q / eq): the sources a station's d resolves to"""
    drv = {}
    for name, (mod, _path, conns) in insts.items():
        if H.SKIP_MOD.match(mod) or not H.STAGE_MOD.match(mod):
            continue
        for p in ("q", "eq"):
            e = conns.get(p)
            if e:
                for nm, lo, hi in H._idents(e):
                    drv.setdefault(nm, []).append((name, p, lo, hi))
    return drv


def ist_rows(t):
    """{'bus:<name>': row} of the type's internal_stations rows"""
    return {str(e.get("conn")): e for e in t.get("internal_stations") or [] if isinstance(e, dict) and e.get("conn")}


def src_rows(tn, t, files, over, reach, stats):
    """CASE 1 rows of one type from its bound RTL files"""
    out = []
    rs = t.get("relay_sites") if isinstance(t.get("relay_sites"), dict) else {}
    ists = ist_rows(t)
    for fp in files:
        try:
            with open(fp, errors="replace") as f:
                text = f.read()
        except OSError:
            continue
        insts, assigns = H.parse_wrapper(text)
        drv = _stage_drivers(insts)
        sources = H.SegResolver(assigns, H.decl_widths(text), drv, H.SKIP_NET).sources
        for name, (mod, _path, conns) in insts.items():
            m = _IST.match(name)
            if not m or not H.STAGE_MOD.match(mod) or int(m.group(2)) != 0:
                continue                      # the FIRST station only: later hops start at a planned station
            row = ists.get("bus:" + m.group(1))
            if row is None or "d" not in conns:
                continue
            stats["stations"] += 1
            regs = [tuple(r[:2]) for r in row.get("regs_um") or [] if H._xy(r)]
            tgt = regs[0] if regs else H._xy(row.get("to_um"))
            frm = H._xy(row.get("from_um"))
            plan_hop = H._man(frm, tgt) if frm and tgt else None
            srcs = sources(conns["d"])
            if not srcs:
                out.append(dict(type=tn, kind="SRC-HOP", status="UNSEATED", conn=row["conn"], src="(non-stage source)", bits=0, seat=None,
                                seat_how="none", hop_um=None, plan_hop_um=plan_hop, stations=0, over_ps=0, station=tgt))
                continue
            for sn, _sp, _lo, hi in sorted(srcs, key=lambda s: s[0]):
                seat, how, _n = _seat_of(sn, rs, over)
                base = dict(type=tn, kind="SRC-HOP", conn=row["conn"], src=_src_label(sn), bits=hi + 1, seat=seat, seat_how=how,
                            plan_hop_um=plan_hop, station=tgt)
                if not seat or not tgt:
                    out.append(dict(base, status="UNSEATED", hop_um=None, stations=0, over_ps=0))
                    continue
                d = H._man(seat, tgt)
                over_reach = d > reach
                out.append(dict(base, status="FLAG" if over_reach else "OK", hop_um=round(d, 1),
                                stations=max(0, math.ceil(d / reach) - 1) if over_reach else 0,
                                over_ps=int(round((d - reach) * H.PS_PER_UM)) if over_reach else 0))
    return out


def _routed_um(note):
    n = str(note or "")
    w = _WIDENED.search(n)
    if w:
        return float(w.group(1))
    r = _ROUTED.search(n)
    return float(r.group(1)) if r else None


def leg_rows(tn, t, reach):
    """CASE 2 rows of one type, plan only (cutroute_stage notes)"""
    out = []
    buses = {b.get("name"): b for b in t.get("buses") or [] if isinstance(b, dict)}
    cover = {}                                   # target out bus -> [bits covered, worst routed um, [conns]]
    for e in t.get("internal_stations") or []:
        if not isinstance(e, dict):
            continue
        routed = _routed_um(e.get("note"))
        if routed is None:
            continue
        k = len([r for r in e.get("regs_um") or [] if H._xy(r)])
        conn = str(e.get("conn"))
        bits = e.get("bits")
        if bits is None:
            bits = (buses.get(conn[4:]) or {}).get("width") or 0
        hop = routed / (k + 1)
        if routed > reach and (k == 0 or hop > reach):
            out.append(dict(type=tn, kind="LEG", status="FLAG", conn=conn, src="ZERO-STATION" if k == 0 else "UNDER-STAGED", bits=bits,
                            hop_um=round(hop, 1), routed_um=routed, stations_have=k, plan_hop_um=None,
                            stations=max(0, math.ceil(routed / reach) - 1 - k),
                            over_ps=int(round((hop - reach) * H.PS_PER_UM)), seat=None, seat_how="note"))
        m = _FACE.search(str(e.get("note")))
        if m:
            c = cover.setdefault(m.group(1), [0, 0.0, []])
            c[0] += int(bits or 0)
            c[1] = max(c[1], routed)
            c[2].append(conn)
    for bus, (covered, routed, conns) in sorted(cover.items()):
        b = buses.get(bus)
        width = int((b or {}).get("width") or 0)
        if b and routed > reach and covered < width:
            out.append(dict(type=tn, kind="UNSTAGED-BITS", status="FLAG", conn="bus:" + bus, src=bus, bits=width - covered,
                            width=width, covered=covered, routed_um=routed, via=conns, hop_um=round(routed, 1), plan_hop_um=None,
                            stations=max(0, math.ceil(routed / reach) - 1), over_ps=int(round((routed - reach) * H.PS_PER_UM)),
                            seat=None, seat_how="note"))
    return out


def _load_seats(kw):
    over = kw.get("seats")
    if over is None and os.environ.get(SEATS_ENV):
        with open(os.environ[SEATS_ENV]) as f:
            over = json.load(f)
    return over or {}


def rows(raw, plan_path, tree=None, bind_out=None, **kw):
    reach = _reach()
    stats = dict(types=0, bound=0, stations=0, bind_out=None, reach=reach)
    B = H._find_bind_out(raw, plan_path, tree, bind_out)
    stats["bind_out"] = B
    over = _load_seats(kw)
    rtypes, rtl = {}, None
    if B:
        with open(os.path.join(B, "bind_report.json")) as f:
            rtypes = json.load(f).get("types") or {}
        rtl = os.path.join(B, "rtl")
    used = {p.get("type") for p in raw.get("partitions") or [] if isinstance(p, dict)}
    only = kw.get("types")
    out = []
    for tn, t in sorted((raw.get("partition_types") or {}).items()):
        if not isinstance(t, dict) or t.get("hard") is True or (used and tn not in used) or (only and tn not in only):
            continue
        stats["types"] += 1
        out.extend(leg_rows(tn, t, reach))
        if rtl:
            mod = (rtypes.get(tn) or {}).get("module") or t.get("module") or tn
            files = [os.path.join(rtl, mod + ".sv")] + sorted(glob.glob(os.path.join(rtl, glob.escape(mod) + "__pv*.sv")))
            files = [x for x in files if os.path.isfile(x)]
            if files:
                stats["bound"] += 1
                out.extend(src_rows(tn, t, files, over.get(tn) or {}, reach, stats))
    out.sort(key=lambda r: (r["status"] != "FLAG", -(r["hop_um"] or 0), r["type"]))
    return out, stats


def _pfx(status):
    return "FAIL" if gate_on() and status == "FLAG" else "WARN"


def _f(v):
    return "?" if v is None else f"{v:,.0f}"


def findings(raw, plan_path, tree=None, bind_out=None, **kw):
    """WARN (FAIL with the gate env) ADV-STN-SRC-HOP lines + a summary line; never raises"""
    try:
        t0 = time.time()
        if not isinstance(raw, dict) or not raw.get("partition_types"):
            return [f"WARN {CHECK} not checked: plan has no partition_types"]
        rr, st = rows(raw, plan_path, tree, bind_out, **kw)
        reach = st["reach"]
        cap = int(kw.get("max_lines") or MAX_LINES)
        out = []
        if not st["bind_out"]:
            out.append(f"WARN {CHECK} source-seat hops not checked: no strict bind out (bind_report.json + rtl/) beside the plan or under the tree "
                       f"(the leg rows below are plan-only)")
        by_row = {}
        for r in rr:
            if r["kind"] == "SRC-HOP":
                by_row.setdefault((r["type"], r["conn"]), []).append(r)
        lines = []
        unseated = {}                                  # type -> [conn] whose every judged source has no seat (aggregated: one line per type)
        for (tn, conn), rs_ in sorted(by_row.items()):
            if not any(r["status"] in ("FLAG", "UNSEATED") for r in rs_):
                continue
            if not any(r["status"] == "FLAG" for r in rs_):
                unseated.setdefault(tn, []).append(conn)
                continue
            parts = []
            for r in sorted(rs_, key=lambda r: -(r["hop_um"] or 0)):
                if r["status"] == "UNSEATED":
                    parts.append(f"{r['src']} [{r['bits']} b] UNSEATED (no seat for the source register: UNKNOWN, not clean)")
                else:
                    parts.append(f"{r['src']} [{r['bits']} b] seat ({r['seat'][0]:.0f},{r['seat'][1]:.0f}) {r['seat_how']} -> first station "
                                 f"{_f(r['hop_um'])} um {r['status']}" + (f" ({r['hop_um'] / reach:.1f}x reach, +{r['stations']} station(s), "
                                                                         f"~{r['over_ps']} ps over)" if r["status"] == "FLAG" else ""))
            lines.append(("FLAG", f"{_pfx('FLAG')} {CHECK} {tn}: {conn} first station {rs_[0]['station']}: plan hop from_um "
                                 f"{_f(rs_[0]['plan_hop_um'])} um hides it; per source: " + "; ".join(parts)
                                 + f"; fix: station <= {reach:g} um from every source seat (re-seat the source or a station per source)"))
        for tn, conns in sorted(unseated.items()):
            lines.append(("UNSEATED", f"WARN {CHECK} {tn}: UNSEATED {len(conns)} first station(s) whose source register has no seat in relay_sites "
                                      f"(and no measured seat): hop UNKNOWN, not clean: " + ", ".join(c[4:] for c in conns[:5])
                                      + (f" ... +{len(conns) - 5}" if len(conns) > 5 else "")
                                      + f"; seat the register or pass its measured seat ({SEATS_ENV})"))
        for r in rr:
            if r["kind"] == "LEG":
                lines.append(("FLAG", f"{_pfx('FLAG')} {CHECK} {r['type']}: {r['src']} {r['conn']} routed {_f(r['routed_um'])} um with "
                                      f"{r['stations_have']} station(s) = {_f(r['hop_um'])} um/hop > reach {reach:g}; fix: +{r['stations']} station(s)"))
            elif r["kind"] == "UNSTAGED-BITS":
                lines.append(("FLAG", f"{_pfx('FLAG')} {CHECK} {r['type']}: UNSTAGED-BITS {r['src']}: {r['bits']} of {r['width']} bits have no station row "
                                      f"(counted as zero stations) while its staged leg(s) {','.join(r['via'])} are routed {_f(r['routed_um'])} um > reach "
                                      f"{reach:g}; fix: station rows (+{r['stations']}) for the other bits or prove their legs <= {reach:g} um"))
        out += [ln for _s, ln in lines[:cap]]
        nflag = sum(1 for r in rr if r["status"] == "FLAG")
        nuns = sum(1 for r in rr if r["status"] == "UNSEATED")
        nok = sum(1 for r in rr if r["status"] == "OK")
        out.append(f"WARN {CHECK} summary: {nflag} FLAG, {nuns} UNSEATED, {nok} OK source/leg row(s) over {st['bound']}/{st['types']} bound types, "
                   f"{st['stations']} first station(s) judged (bind out {st['bind_out']}) in {time.time() - t0:.1f} s"
                   f"{' (first ' + str(cap) + ' listed)' if len(lines) > cap else ''}"
                   f"{'; GATE ON (' + GATE_ENV + '=1)' if gate_on() else '; advisory'}")
        return out
    except Exception as e:  # noqa: BLE001
        return [f"WARN {CHECK} not checked: {type(e).__name__}: {str(e)[:200]}"]


def main(argv=None):
    """CLI: PLAN [--bind-out=DIR] [--tree=DIR]; exit 0 always (advisory) unless the gate env is on and a FAIL line exists (-> 1)"""
    a = [x for x in (argv if argv is not None else sys.argv[1:]) if not x.startswith("--")]
    opts = dict(x[2:].split("=", 1) for x in (argv if argv is not None else sys.argv[1:]) if x.startswith("--") and "=" in x)
    if not a:
        print("usage: adv_stn_src_hop.py PLAN [--tree=DIR] [--bind-out=DIR]", file=sys.stderr)
        return 2
    with open(a[0]) as f:
        raw = json.load(f)
    lines = findings(raw, a[0], opts.get("tree"), opts.get("bind-out"))
    for ln in lines:
        print(ln)
    return 1 if gate_on() and any(ln.startswith("FAIL ") for ln in lines) else 0


if __name__ == "__main__":
    sys.exit(main())
