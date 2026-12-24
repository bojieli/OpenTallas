#!/usr/bin/env python3
"""ADD_STATION.py (W5SIDE 12-24): copy of DIE-S81/streets/make_rows.py (sha256 e9026f6e8ab29723..) with a FORCED selection: --port ids (the port that ARRIVES in a crossed slot) and --pos-um (distance of the single register from the street entry face).  Original doc follows.
STREET ROWS (pilot): die-level pass-through stations in the streets (die.channels) of an S81 die plan.

Mechanism (precedent: the PHY-BRIDGE, fix_phy_seam.py "its gap is now filled by the abutting bridge -> no channel"):
for every lane crossing whose street hop (last station before the crossed partition -> over the street and the pins -> S0
of the crossed partition's slot) is over the reach, the street (a die.channels entry) gets, in the band of the crossing
port's window, a NEW non-hard partition  st__<U>__<D>__<n>  of type  street_stn__<hash>  (hard:false, contents/buses [],
one ft slot per bridged port: stations = extra stations, regs_um, bit_sites_um).  It spans the full street width, so it
abuts U and D.  The crossing port  a: U->D  becomes  a_sr: U->st  +  a: st->D  (same window/layers/order/width; the
original id stays on the downstream half) and the lane's port chain gets both.  The channel is split around the band
(sub-channels keep their remaining ports); nothing else in the plan changes.

  make_rows.py PLAN_IN PLAN_OUT [--tsv street124.tsv | --scan] [--only LANE[:HOP],...] [--report rep.json]
               [--tools DIR] [--reach-margin 5] [--pad 8.64] [--verify]
--scan : find every street hop > reach with the checker's own lane_geometry/lane_pin_hops (reproduces the TSV list).
--tsv  : columns lane hop_idx up_part street_um part slot hop_um reach_um (header optional); rows are cross-checked against
         the scan (hop_um within 1 um) and used as the selection.
--only : restrict the selection (LANE = all its street hops, LANE:HOP one hop).
--verify: rebuild Plan from the output and print the street hops of every touched lane (in-process, no G0).
Environment: OT_REPO_ROOT must point at the tree (check.py needs it); run with python3 -I.  Deterministic: no clock,
no random, sorted iteration.  Rows that cannot be built (no channel, band collides, reach unreachable) are listed in
the report under "unbuilt" with the reason; the plan keeps them unchanged."""
import argparse, copy, hashlib, json, math, os, sys
from collections import defaultdict

OPP = {"E": "W", "W": "E", "N": "S", "S": "N"}
CELL = [1.404, 0.27]
EPS = 1e-6
TPE = None   # (timed_pin_ends module, sdc_for_type, routed set) when --timed-pin-ends
POS = {}     # port id -> distance (um) of the single station from the street entry face (--pos-um)


def fnum(v):
    return round(float(v), 3)


def face_line(r, f):
    return {"E": r[2], "W": r[0], "N": r[3], "S": r[1]}[f]


def snap_dn(v, g):
    return math.floor(v / g + 1e-9) * g


def snap_up(v, g):
    return math.ceil(v / g - 1e-9) * g


def load_tools(tools):
    sys.path.insert(0, tools)
    import schema as S, check as C
    return S, C


def scan(P, C, lanes=None):
    """[(lid, hop_idx, crossing_no, x, hop_um, reach)] for every street hop over the reach (check_street_hops logic)."""
    out = []
    for lid in (lanes if lanes is not None else sorted(P.lanes)):
        pts, regs, xs = C.lane_geometry(P, lid)
        reach = min(float(P.lanes[lid].get("reach_um", P.reach)), P.reach)
        hops = C.lane_pin_hops(P, lid, regs)
        idx = 0
        for n, x in enumerate(xs):
            if idx < len(hops) and hops[idx] > reach + C.EPS:
                out.append((lid, idx, n, x, hops[idx], reach, regs))
            idx += x["stations"]
    return out


def forced(P, C, ports, report):
    out = []
    for q in ports:
        lid = next((l for l, ln in P.lanes.items() if q in ln["ports"]), None)
        if lid is None:
            report["unbuilt"].append(dict(lane=None, hop=None, port=q, why="port is in no lane")); continue
        pts, regs, xs = C.lane_geometry(P, lid); hops = C.lane_pin_hops(P, lid, regs)
        reach = min(float(P.lanes[lid].get("reach_um", P.reach)), P.reach)
        n = next((k for k, cr in enumerate(P.lane_crossings(lid)) if cr[2] == q), None)
        if n is None:
            report["unbuilt"].append(dict(lane=lid, hop=None, port=q, why="port does not ARRIVE in a crossed slot (it is the lane's last port): make_rows geometry has no crossing for it")); continue
        idx = sum(x["stations"] for x in xs[:n])
        out.append((lid, idx, n, xs[n], hops[idx], reach, regs))
    return out


def read_tsv(path):
    rows = []
    for ln in open(path):
        f = ln.rstrip("\n").split("\t")
        if len(f) < 8 or not f[1].strip().isdigit():
            continue
        rows.append(dict(lane=f[0], hop=int(f[1]), up=f[2], street=float(f[3]), part=f[4], slot=f[5], hop_um=float(f[6])))
    return rows


def estimate_pieces(Su, pa, mid_pts, pb, Sd):
    """Manhattan pieces exactly as lane_pin_hops chains them: Su->pa->S0 ; S_j->S_j+1 ; S_k-1->pb->Sd."""
    d = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1])
    pcs = [d(Su, pa) + d(pa, mid_pts[0])]
    for p, q in zip(mid_pts, mid_pts[1:]):
        pcs.append(d(p, q))
    pcs.append(d(mid_pts[-1], pb) + (d(pb, Sd) if Sd is not None else 0.0))
    return pcs


def build(P, C, raw, sel, reach_margin, pad, report):
    g = float(raw["die"]["grid_um"])
    prt = {p["name"]: p for p in raw["partitions"]}
    portd = {p["id"]: p for p in raw["ports"]}
    rects = {n: P.rect(n) for n in P.parts}
    chan_of = {}
    for ci, c in enumerate(raw["die"]["channels"]):
        for q in c.get("ports", []):
            chan_of[q] = ci
    # ---- 1. per-row facts
    work = defaultdict(list)       # channel index -> [row]
    for (lid, idx, n, x, hop, reach, regs) in sel:
        cr = P.lane_crossings(lid)[n]
        part, slot, a, b = cr
        pa = portd[a]; U = pa["src"]["part"]; D = pa["dst"]["part"]
        if "face" not in pa:      # W5SIDE: was a KeyError; ports with 'segments' / no face have no single street
            report["unbuilt"].append(dict(lane=lid, hop=idx, port=a, why="port has no 'face' (segmented / die-level port): no single street to hold a station")); continue
        f = pa["face"]
        row = dict(lane=lid, hop=idx, cross=n, part=part, slot=slot, a=a, U=U, D=D, f=f, hop_um=hop, reach=reach,
                   street_um=x["street_um"], width_bits=pa["width"])
        if a not in chan_of:
            report["unbuilt"].append(dict(row, why="port is abutted (no die.channels gap): there is no street to hold a station; widen = create a gap"))
            continue
        ch = raw["die"]["channels"][chan_of[a]]
        cx0, cy0, cx1, cy1 = P.channel_rect(ch)
        ur, dr = rects[U], rects[D]
        lu, ld = face_line(ur, f), face_line(dr, OPP[f])
        horiz = f in "EW"
        lo, hi = sorted(pa["window_um"])
        c0, c1 = (cx0, cx1) if horiz else (cy0, cy1)
        if abs(abs(lu - ld) - (c1 - c0)) > 1e-3 or min(lu, ld) < c0 - 1e-3 or max(lu, ld) > c1 + 1e-3:
            report["unbuilt"].append(dict(row, why=f"channel {ch.get('name')} is not the gap between {U} and {D}"))
            continue
        row.update(chan=chan_of[a], lo=lo, hi=hi, wlen=abs(lu - ld), lu=lu, ld=ld,
                   Su=regs[idx], Sd=regs[idx + 1] if idx + 1 < len(regs) else regs[-1],
                   pa=P.port_point(a), pb=P.port_point(b))
        work[chan_of[a]].append(row)
    lane_of = {}
    for l in raw["lanes"]:
        for i, q in enumerate(l["ports"]):
            lane_of[q] = (l["id"], i)
    gcache = {}
    raw_lane_ports = {l['id']: l['ports'] for l in raw['lanes']}
    relay_ports = {e["id"].split("__", 1)[1] for e in ((raw.get("clock") or {}).get("landing_network") or {}).get("edges", []) if e.get("relays")}
    landed = {e["id"][len("cland_clk__"):] for e in ((raw.get("clock") or {}).get("landing_network") or {}).get("edges", []) if e["id"].startswith("cland_clk__")}

    def fact_lane(q):
        return lane_of[q][0]

    def facts(q):
        lid, n = lane_of[q]
        if lid not in gcache:
            pts, regs, xs = C.lane_geometry(P, lid)
            gcache[lid] = (regs, xs, min(float(P.lanes[lid].get("reach_um", P.reach)), P.reach))
        regs, xs, reach = gcache[lid]
        idx = sum(x["stations"] for x in xs[:n])
        last = n == len(raw_lane_ports[lid]) - 1       # the lane ends at this port: no S0 of a crossed slot behind it
        return dict(lane=lid, Su=regs[idx], Sd=None if last else regs[idx + 1], pa=P.port_point(q), reach=reach)

    # ---- 2. per channel: bands (closure over every port window the band touches)
    new_parts, new_types, new_ports_before, drop_ports, lane_edit, chan_new = [], {}, {}, set(), {}, {}
    chan_replace = {}
    other_rects = sorted(rects.items())
    for ci in sorted(work):
        ch = raw["die"]["channels"][ci]
        cx0, cy0, cx1, cy1 = P.channel_rect(ch)
        rows = sorted(work[ci], key=lambda r: (r["lo"], r["a"]))
        horiz = rows[0]["f"] in "EW"
        a0, a1 = (cy0, cy1) if horiz else (cx0, cx1)
        wins = {q: tuple(sorted(portd[q]["window_um"])) for q in ch.get("ports", []) if (portd[q]["face"] in "EW") == horiz}
        report.setdefault("mixed_orientation_ports", []).extend(sorted(q for q in ch.get("ports", []) if (portd[q]["face"] in "EW") != horiz))
        need = {r["a"]: r for r in rows}
        # groups: seeds = needed ports; extend while another port window intersects the band
        used = set(); groups = []
        for r in rows:
            if r["a"] in used:
                continue
            members = {r["a"]}; changed = True
            while changed:
                changed = False
                blo = snap_dn(min(wins[q][0] for q in members) - pad, g); bhi = snap_up(max(wins[q][1] for q in members) + pad, g)
                for q, (l, h) in sorted(wins.items()):
                    if q not in members and l < bhi - EPS and h > blo + EPS:
                        members.add(q); changed = True
            groups.append(sorted(members, key=lambda q: (wins[q][0], q))); used |= members
        # merge groups whose bands overlap (closure above is per seed)
        merged = []
        for gp in groups:
            blo = snap_dn(min(wins[q][0] for q in gp) - pad, g); bhi = snap_up(max(wins[q][1] for q in gp) + pad, g)
            if merged and blo < merged[-1][1] - EPS:
                merged[-1][2] |= set(gp); merged[-1][1] = max(merged[-1][1], bhi)
            else:
                merged.append([blo, bhi, set(gp)])
        bands = []
        for blo, bhi, mem in merged:
            while True:
                blo = snap_dn(min(wins[q][0] for q in mem) - pad, g); bhi = snap_up(max(wins[q][1] for q in mem) + pad, g)
                add = {q for q, (l, h) in wins.items() if q not in mem and l < bhi - EPS and h > blo + EPS}
                if not add:
                    break
                mem |= add
            bands.append((max(blo, a0), min(bhi, a1), sorted(mem, key=lambda q: (wins[q][0], q))))
        # ---- 3. one partition per band
        pieces_lo = a0
        subs = []
        for bn, (blo, bhi, mem) in enumerate(bands):
            r0 = rows[0]; f = r0["f"]; wlen = r0["wlen"]
            U, D = r0["U"], r0["D"]
            if horiz:
                bx0 = min(r0["lu"], r0["ld"]); by0 = blo; W_, H_ = wlen, bhi - blo
            else:
                bx0 = blo; by0 = min(r0["lu"], r0["ld"]); W_, H_ = bhi - blo, wlen
            brect = (bx0, by0, bx0 + W_, by0 + H_)
            hit = [n for n, r in other_rects if min(brect[2], r[2]) - max(brect[0], r[0]) > EPS and min(brect[3], r[3]) - max(brect[1], r[1]) > EPS]
            if hit:
                for q in mem:
                    if q in need:
                        report["unbuilt"].append(dict(need[q], why=f"band rect {brect} overlaps partitions {hit}"))
                continue
            slots = []; touched = []; lpins = []; eclk = []; fail = []
            for sn, q in enumerate(mem):
                pq = portd[q]; r = need.get(q)
                lo, hi = wins[q]
                f = pq["face"]; in_face = OPP[f]; out_face = f      # per port: ports of one channel may flow in opposite directions
                fx = facts(q)                                        # Su, Sd, pa, hop, reach of the crossing this port opens
                if q in relay_ports:                                 # its landing edges already carry die-level relays (relay_group): not ours to re-chain
                    fail.append((q, r, fx))
                mid = (lo + hi) / 2.0
                tpe_src = tpe_dst = False
                if TPE:
                    _m, _sdc, _routed = TPE
                    for _r in _m.end_table(raw, [q], _sdc, _routed):
                        if not _r["ok"]:
                            report.setdefault("timed_end_refused", []).append(dict(port=q, side=_r["side"], type=_r["type"], why=_r["why"])); fail.append((q, r, fx))
                        elif _r["side"] == "src": tpe_src = True
                        else: tpe_dst = True
                    report.setdefault("timed_end_table", []).extend(_r for _r in _m.end_table(raw, [q], _sdc, _routed))
                kmin = max(1, math.ceil(wlen / (fx["reach"] - reach_margin)),
                           1 if r is None else math.ceil(r["hop_um"] / r["reach"]) - 1)
                chosen = None
                for k in range(kmin, 13):
                    ts = [POS[q]] if (k == 1 and q in POS) else [j * wlen / k for j in range(k)]
                    pts = []
                    for t in ts:
                        if horiz:
                            xx = bx0 + (t if in_face == "W" else wlen - t); yy = mid
                        else:
                            yy = by0 + (t if in_face == "S" else wlen - t); xx = mid
                        pts.append((xx, yy))
                    pb_ = (face_line(brect, f), mid) if horiz else (mid, face_line(brect, f))
                    if TPE and ((tpe_src and abs(fx["pa"][0] - pts[0][0]) + abs(fx["pa"][1] - pts[0][1]) > TPE[0].STUB_UM)
                                or (tpe_dst and abs(pts[-1][0] - pb_[0]) + abs(pts[-1][1] - pb_[1]) > TPE[0].STUB_UM)):
                        continue            # timed pin: the PLACED station must be <= STUB_UM from the pin (COORD 12-24), else this k does not count
                    pcs = estimate_pieces(fx["Su"], fx["pa"], pts, pb_, fx["Sd"])
                    if TPE:
                        _d = lambda p_, q_: abs(p_[0] - q_[0]) + abs(p_[1] - q_[1])
                        if tpe_src: pcs[0] = _d(fx["pa"], pts[0])          # routed source block: its own SDC covers register->pin
                        if tpe_dst: pcs[-1] = _d(pts[-1], pb_)             # routed destination block: pin->register is the block's input allowance
                    if os.environ.get("SR_DEBUG"):
                        print("DBG", q, k, [round(v) for v in pcs], file=sys.stderr)
                    if max(pcs) <= fx["reach"] - (reach_margin if r is not None else 0.0):
                        chosen = (k, pts, pcs); break
                if chosen is None:
                    fail.append((q, r, fx))
                    chosen = (kmin, [(bx0, mid)] * kmin, None)
                k, pts, pcs = chosen
                regs_rel = [[fnum(p[0] - bx0), fnum(p[1] - by0)] for p in pts]
                # bit sites of stations 1..k-1: bit i sits level with its own pin (the checker pairs S0 bit i with site i)
                pins = sorted(P.port_pins(q))
                assert [b for b, _, _ in pins] == list(range(len(pins))), q
                groups_ = []
                for j in range(1, k):
                    rows_ = defaultdict(int); gl = []
                    for b_, ln_, c_ in pins:
                        if horiz:
                            ry = round((c_ - by0) / CELL[1]); cnt = rows_[ry]; rows_[ry] += 1
                            gl.append([fnum(regs_rel[j][0] - CELL[0] + cnt * CELL[0]), fnum(ry * CELL[1])])
                        else:
                            ry = round((regs_rel[j][1] - 0.945) / CELL[1]); cnt = rows_[ry]; rows_[ry] += 1
                            gl.append([fnum(c_ - bx0), fnum(ry * CELL[1] + cnt * CELL[1])])
                    groups_.append(gl)
                off = by0 if horiz else bx0
                slot = dict(name=f"ft{sn}", in_face=in_face, out_face=out_face, width=pq["width"], stations=k,
                            in_window_um=[fnum(lo - off), fnum(hi - off)], out_window_um=[fnum(lo - off), fnum(hi - off)],
                            layers=list(pq["layers"]), order=pq["order"], regs_um=regs_rel,
                            note=f"STREET-ROW {q}: {pq['src']['part']} -> {pq['dst']['part']} street {wlen:g} um, {k} station(s)"
                                 + ("" if r is None else f", street hop {r['hop_um']:.0f} um") + (f" -> pieces {[round(v) for v in pcs]}" if pcs else ""),
                            bit_site_cell_um=list(CELL), bit_sites_um=groups_)
                slots.append(slot)
                if q in landed:        # forwarded clock / start of this port: chain  U -> station partition -> D  (pins on the station type)
                    if horiz:
                        xo = (W_ - 2.144) if out_face == "E" else 2.144
                        xi = (W_ - 2.144) if in_face == "E" else 2.144
                        pos = lambda xx, dy: [fnum(xx), fnum(mid - by0 + dy)]
                    else:
                        yo = (H_ - 2.144) if out_face == "N" else 2.144
                        yi = (H_ - 2.144) if in_face == "N" else 2.144
                        xo, xi = yo, yi
                        pos = lambda yy, dy: [fnum(mid - bx0 + dy), fnum(yy)]
                    dc = 8.64 if hi - lo < 8.64 * 4 else 4.32
                    lpins.append(dict(dir="out", epoch=False, kind="clock", layer="M7", name=f"fclk_out_ft{sn}_o", source_clock_port="clk", xy_um=pos(xo, 0.0)))
                    lpins.append(dict(dir="out", epoch=False, kind="ctl", layer="M7", name=f"cland_fstart_out_ft{sn}_o", xy_um=pos(xo, dc)))
                    lpins.append(dict(dir="in", epoch=False, kind="clock", layer="M7", name=f"fclk_in_ft{sn}_i", xy_um=pos(xi, 0.0)))
                    lpins.append(dict(dir="in", epoch=False, kind="ctl", layer="M7", name=f"cland_fstart_in_ft{sn}_i", xy_um=pos(xi, dc)))
                    eclk.append(dict(note="street station: forwarded clock of the upstream partition, re-forwarded by the station; actual source-export/window STA required",
                                     period_mult=1, port=f"fclk_in_ft{sn}_i", tap_um=pos(xi, 0.0)))
                touched.append((q, sn, k, r, pcs))
            if fail:
                for q in mem:
                    if q in need:
                        report["unbuilt"].append(dict(need[q], why="band not built: port(s) " + ", ".join(f"{f_[0]} (lane {f_[2]['lane']})" for f_ in fail) + " cannot get every piece under reach with stations in the street (first/last piece dominated by the in-partition distance to the pin): the neighbouring slot must change"))
                continue
            typ = dict(module="s81p_street_stn__X", outline_um=[fnum(W_), fnum(H_)], hard=False, contents=[], buses=[],
                       ft_slots=slots, clock=dict(tap_um=[fnum(W_ / 2), fnum(H_ / 2)], layer="M9"), reset=dict(sync_stages=2),
                       note=f"STREET-ROW: die-level pass-through stations in street {ch.get('name')} between {U} and {D}; no logic",
                       ft_track_frac=0.27)
            if lpins:
                typ["clock"]["landing_contract"] = dict(pins=lpins)
                typ["clock"]["edge_clocks"] = eclk
            h8 = hashlib.sha256(json.dumps(typ, sort_keys=True).encode()).hexdigest()[:8]
            tname = f"street_stn__{h8}"; typ["module"] = f"s81p_{tname}"
            pname = f"st__{U}__{D}__{ci}_{bn}"
            new_types[tname] = typ
            new_parts.append(dict(name=pname, orient="R0", origin_um=[fnum(bx0), fnum(by0)], type=tname))
            other_rects.append((pname, brect))
            for (q, sn, k, r, pcs) in touched:
                pq = portd[q]
                pu = copy.deepcopy(pq); pu["id"] = q + "_sr"; pu["dst"] = dict(part=pname, bus=f"ft{sn}_i")
                pd = copy.deepcopy(pq); pd["src"] = dict(part=pname, bus=f"ft{sn}_o")
                new_ports_before[q] = pu; drop_ports.add(q); chan_replace[q] = pd
                lane_edit[q] = [q + "_sr", q]
                report["built"].append(dict(lane_id=fact_lane(q), slot=sn, port=q, lane=None if r is None else r["lane"], hop=None if r is None else r["hop"],
                                            part=pname, type=tname, stations=k, street_um=wlen,
                                            collateral=r is None, pieces=None if pcs is None else [round(v, 1) for v in pcs]))
            subs.append((blo, bhi, set(mem), pname))
        # ---- 4. split the channel around the bands
        if not subs:
            continue
        cuts = []; cur = a0
        for blo, bhi, mem, pname in sorted(subs):
            if blo > cur + EPS:
                cuts.append((cur, blo))
            cur = bhi
        if cur < a1 - EPS:
            cuts.append((cur, a1))
        bridged = set().union(*[m for _, _, m, _ in subs])
        for sn_, (l, h) in enumerate(cuts):
            c2 = copy.deepcopy(ch)
            c2["name"] = f"{ch.get('name')}_s{sn_}"
            c2["rect_um"] = [fnum(v) for v in ((cx0, l, cx1, h) if horiz else (l, cy0, h, cy1))]
            c2["ports"] = sorted(q for q in ch.get("ports", []) if q not in bridged and wins[q][0] >= l - EPS and wins[q][1] <= h + EPS)
            c2["reason"] = str(ch.get("reason", "")) + " | STREET-ROW split around a station partition"
            chan_new.setdefault(ci, []).append(c2)
        lost = [q for q in ch.get("ports", []) if q not in bridged and not any(q in c2["ports"] for c2 in chan_new.get(ci, []))]
        if lost:
            raise SystemExit(f"channel {ch.get('name')}: ports {lost} fall on a band edge; widen --pad")
        chan_new.setdefault(ci, [])
        report["channels"].append(dict(channel=ch.get("name"), into=[c["name"] for c in chan_new[ci]], bands=[[fnum(b[0]), fnum(b[1])] for b in bands]))
    # ---- 5. apply
    if not new_parts:
        return
    raw["partition_types"].update(new_types)
    raw["partitions"].extend(new_parts)
    nports = []
    for p in raw["ports"]:
        if p["id"] in new_ports_before:
            nports.append(new_ports_before[p["id"]]); nports.append(chan_replace[p["id"]])
        else:
            nports.append(p)
    raw["ports"] = nports
    for l in raw["lanes"]:
        ps = []
        for q in l["ports"]:
            ps.extend(lane_edit.get(q, [q]))
        l["ports"] = ps
    # clock landing network (clock.landing_network.edges): the edge of a bridged port follows the DOWNSTREAM half (the one that
    # keeps the original id): its source becomes the station partition (assumption: the forwarded clock is launched from the
    # street row; the upstream half U->st carries no landing edge, like the abutted seams without one).
    net = (raw.get("clock") or {}).get("landing_network") or {}
    edges = net.get("edges") or []
    moved = {b["port"]: b for b in report["built"]}
    add = []
    for e in edges:
        for pre, fi, fo in (("cland_clk__", "fclk_in_", "fclk_out_"), ("cland_start__", "cland_fstart_in_", "cland_fstart_out_")):
            if e["id"].startswith(pre) and e["id"][len(pre):] in moved:
                b = moved[e["id"][len(pre):]]
                pq = portd[b["port"]]
                if e["src"]["part"] == pq["src"]["part"] and e["dst"]["part"] == pq["dst"]["part"]:
                    e1 = copy.deepcopy(e); e1["id"] = e["id"] + "_sr"
                    e1["dst"] = dict(part=b["part"], bus=f"{fi}ft{b['slot']}_i")
                    e["src"] = dict(part=b["part"], bus=f"{fo}ft{b['slot']}_o")
                    add.append(e1); report["landing_edges_chained"] += 1
    net["edges"] = [x for e in edges for x in ([e] + [a_ for a_ in add if a_["id"] == e["id"] + "_sr"])]
    cac = net.get("count_aligned_cycles")
    if isinstance(cac, dict):
        for q in sorted(moved):
            if q in cac:
                cac[q + "_sr"] = 0       # ASSUMPTION: the upstream half lands nothing (the ring stays in D); unknown to the binder
    chans = []
    for ci, c in enumerate(raw["die"]["channels"]):
        if ci in chan_new:
            chans.extend(chan_new[ci])
        else:
            chans.append(c)
    raw["die"]["channels"] = chans


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan_in"); ap.add_argument("plan_out")
    ap.add_argument("--tsv"); ap.add_argument("--scan", action="store_true"); ap.add_argument("--only")
    ap.add_argument("--timed-pin-ends", metavar="SDCDIR", help="routed block end = timed pin (off by default, on for S81): first/last station beside the pin; allowance from the record SDC (6_final.sdc under SDCDIR/<type>__ax_*/); a port with < 100 ps margin is refused by name"); ap.add_argument("--routed", help="routed_s81.txt (type names)")
    ap.add_argument("--port", help="comma list of port ids to give ONE register station (forced, any hop length)"); ap.add_argument("--pos-um", help="port=um,... station distance from the street entry face (default: at the entry face, t=0)")
    ap.add_argument("--report"); ap.add_argument("--verify", action="store_true")
    ap.add_argument("--tools", default="/srv/opentallas-scratch2/claude/rt/current/tools/die_plan")
    ap.add_argument("--reach-margin", type=float, default=5.0); ap.add_argument("--pad", type=float, default=8.64)
    a = ap.parse_args()
    S, C = load_tools(a.tools)
    raw = json.load(open(a.plan_in))
    P = S.Plan(raw, None)
    only = None
    if a.only:
        only = {}
        for t in a.only.split(","):
            l, _, h = t.partition(":"); only.setdefault(l, set()).add(int(h) if h else None)
    lanes = sorted(only) if only else None
    if a.tsv:
        lanes = sorted({r["lane"] for r in read_tsv(a.tsv)} & (set(only) if only else {r["lane"] for r in read_tsv(a.tsv)}))
    if a.timed_pin_ends:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import glob, timed_pin_ends as _tpe
        _routed = {l.split()[0] for l in open(a.routed)}; _cache = {}
        def _sdc(t):
            if t not in _cache:
                g = sorted(glob.glob(os.path.join(a.timed_pin_ends, t + "__ax_*", "6_final.sdc"))); _cache[t] = open(g[0]).read() if g else None
            return _cache[t]
        globals()["TPE"] = (_tpe, _sdc, _routed)
    report0 = dict(unbuilt=[])
    if a.port:
        for t in (a.pos_um or "").split(","):
            if t: k_, _, v_ = t.partition("="); POS[k_] = float(v_)
        found = forced(P, C, a.port.split(","), report0)
    else:
        found = scan(P, C, lanes)
    if a.tsv:
        want = {(r["lane"], r["hop"]): r for r in read_tsv(a.tsv)}
        have = {(f[0], f[1]): f for f in found}
        for k, r in sorted(want.items()):
            if k not in have or abs(have[k][4] - r["hop_um"]) > 1.0:
                print("TSV MISMATCH", k, r["hop_um"], have[k][4] if k in have else None, file=sys.stderr)
        found = [f for f in found if (f[0], f[1]) in want]
    if only and not a.port:
        found = [f for f in found if None in only.get(f[0], ()) or f[1] in only.get(f[0], ())]
    report = dict(landing_edges_chained=0, selected=len(found), built=[], unbuilt=[], channels=[], plan_in=a.plan_in, forced_unbuilt=report0["unbuilt"],
                  plan_in_sha12=hashlib.sha256(open(a.plan_in, "rb").read()).hexdigest()[:12])
    build(P, C, raw, found, a.reach_margin, a.pad, report)
    # latency table: every touched lane gets its new natural latency (Plan.lane_latency, what gen.py latency --inplace writes)
    touched_lanes = sorted({b2["lane_id"] for b2 in report["built"]})
    if touched_lanes:
        P2 = S.Plan(raw)
        tab = raw.setdefault("latency", {}).setdefault("lanes", {})
        for lid in touched_lanes:
            d = P2.lane_latency(lid)
            d["param"] = (tab.get(lid) or {}).get("param") or ("LAT_" + __import__("re").sub(r"[^A-Z0-9_]", "_", lid.upper()))
            report.setdefault("latency_changed", {})[lid] = [(tab.get(lid) or {}).get("cycles"), d["cycles"]]
            tab[lid] = d
    json.dump(raw, open(a.plan_out, "w"), indent=1)
    report["plan_out_sha12"] = hashlib.sha256(open(a.plan_out, "rb").read()).hexdigest()[:12]
    if a.report:
        json.dump(report, open(a.report, "w"), indent=1, default=str)
    print(f"selected {report['selected']} street hops; built {len(report['built'])} port(s) in {len(report['channels'])} channel(s); unbuilt {len(report['unbuilt'])}")
    for u in report["unbuilt"]:
        print("UNBUILT", u["lane"], u["hop"], u["why"])
    if a.verify:
        raw2 = json.load(open(a.plan_out)); P2 = S.Plan(raw2, None)
        for lid in sorted({b["lane"] for b in report["built"] if b["lane"]}):
            pts, regs, xs = C.lane_geometry(P2, lid); hops = C.lane_pin_hops(P2, lid, regs)
            reach = min(float(P2.lanes[lid].get("reach_um", P2.reach)), P2.reach)
            print("VERIFY", lid, "max hop", round(max(hops), 1), "street hops over reach:", len(scan(P2, C, [lid])), "hops", [round(h) for h in hops])


if __name__ == "__main__":
    main()
