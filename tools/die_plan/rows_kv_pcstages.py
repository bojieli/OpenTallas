#!/usr/bin/env python3
"""rows_kv_pcstages.py PLAN_IN PLAN_OUT REPORT --bind-rtl DIR --lef-root DIR [--reach 395] [--only o_a,o_b]   (KV-AREA-PCSTG 12-08)

Declared register stages for the long face buses of every kv3_pc* type, with the existing mechanism internal_stations
conn "bus:<name>" (kit_istations.py builds ot_dp_st ranks u_ist_<bus>_<j> before u_bout_<bus> / after u_bin_<bus>; the bind
prices them through asbuilt.kit_source_station_pricing).
  source of a core-driven out bus : the LEF pins of the core instance the bound RTL connects to u_bout_<bus>.d
  source of a soft-logic out bus  : the launch point measured on the placed databases (SOFT below, type frame)
  consumer of a landed in bus     : the capture point measured on the placed databases (SOFT_IN)
  face point                      : the plan port window on the seam
ranks = ceil(Manhattan / reach) - 1, ONE count per bus family on every PC type (the PC ring and the four PHY command buses
keep one latency).  Buses that already carry a station row are left as they are.  Each new rank adds 1 to the plan lane's
fixed_cycles and to its latency row; no pin, window, outline or bus width changes."""
import argparse
import copy
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

REACH = 405.0
OFF_MACRO = 20.0
WALL = 182.0          # KV-PC face spread: the channel wall on the u_kvpc2 west face
# measured launch / capture points (type frame, um) of the worst leg per bus: 3_place of the example
# kv3_pc_v1__cl7f648944__r8d9b5d53e (layout v1; unmeasured on the cl layouts); 4_cts of kv3_pc_v3
EXAMPLE = r"^kv3_pc_v1__cl7f648944__r8d9b5d53e$"
SOFT = {"v1": {"o_slg_Q_N_krsp": (595, 816), "o_slg_Q_N_rsp": (557, 689), "o_slg_Q_N_o_dn": (1052, 763),
               "o_slg_Q_N_o_ctl": (637, 946), "o_slg_Q_N_af__fault": (967, 677), "o_hsl_Q_N_fo": (966, 694),
               "o_hsl_Q_N_ao": (1110, 961), "o_hsl_Q_N_co": (1115, 959), "o_hsl_Q_N_sdo": (1117, 959),
               "o_hsl_Q_N_sfo": (1122, 961), "o_hsl_Q_N_sko": (1122, 958), "o_hsl_Q_N_soo": (1122, 963),
               "o_hsl_Q_N_fault_o": (1116, 966), "o_hsl_Q_N_bgo": (658, 367), "o_idpc_Q_N_y": (1013, 666),
               "o_fch_pc_Q_N_q": (80, 820)},
        # v3: only its measured soft outputs that have no station row yet
        "v3": {}}
SOFT_IN = {"v1": {"i_kvpc_Q_N_o_prev": (479, 998), "i_kvpc_Q_N_o_next": (513, 634), "i_slg_Q_N_o_dn": (983, 931),
                  "i_slg_Q_N_o_ctl": (913, 736), "i_ectl_Q_N_rq": (972, 796)},
           "v3": {}}
# --reset-lanes (default OFF): v3's lane-delivered host resets (bin -> reset gates, 1.37 mm).  OFF because the head PC of each
# chain forwards hbm_rst_n, so extra ranks eat the boot_go vs hbm_rst_n skew allowance of T_HBM_GO.
RESET_IN = {"v3": {"i_host_hbm_rst_n": (658, 388), "i_host_host_rst_n": (608, 642)}}


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def layout(tn):
    return "v3" if tn.startswith("kv3_pc_v3") else "v1"


def inv(raw, part, pt):
    w, h = raw["partition_types"][part["type"]]["outline_um"]
    x, y = pt[0] - part["origin_um"][0], pt[1] - part["origin_um"][1]
    return {"R0": (x, y), "MX": (x, h - y), "MY": (w - x, y), "R180": (w - x, h - y)}[part.get("orient", "R0")]


def face_point(raw, part, port):
    """type-frame centre of the port window on the seam of `part` (window = die coordinate along the face)"""
    w, h = raw["partition_types"][part["type"]]["outline_um"]
    x0, y0 = part["origin_um"]
    mid = sum(port["window_um"]) / 2
    if port["face"] in "NS":                     # window is die x; the seam is the y edge of `part` shared with the peer
        y = port["_seam"]
        return inv(raw, part, (mid, y))
    return inv(raw, part, (port["_seam"], mid))


def seam(raw, parts, port):
    """die coordinate of the seam between source and destination, perpendicular to the face"""
    sp = parts[port["src"]["part"]]
    w, h = raw["partition_types"][sp["type"]]["outline_um"]
    x0, y0 = sp["origin_um"]
    return {"N": y0 + h, "S": y0, "E": x0 + w, "W": x0}[port["face"]]


def lef_pins(path, bus):
    """centres of the pins <bus>[i] of a LEF macro and its size"""
    pts, size, cur = [], None, None
    pat = re.compile(re.escape(bus) + r"\[\d+\]$")
    for line in Path(path).read_text().split("\n"):
        s = line.split()
        if not s:
            continue
        if s[0] == "SIZE":
            size = (float(s[1]), float(s[3]))
        elif s[0] == "PIN":
            cur = s[1] if pat.fullmatch(s[1]) else None
        elif s[0] == "RECT" and cur:
            r = [float(v) for v in s[-5:-1]] if s[-1] == ";" else [float(v) for v in s[1:5]]
            pts.append(((r[0] + r[2]) / 2, (r[1] + r[3]) / 2))
            cur = None
    return pts, size


def core_point(core, size, pt):
    w, h = size
    x, y = pt
    o = core.get("orient", "R0")
    X, Y = {"R0": (x, y), "MX": (x, h - y), "MY": (w - x, y), "R180": (w - x, h - y)}[o]
    return (core["origin_um"][0] + X, core["origin_um"][1] + Y)


def core_source(t, rtl_text, bus, lef_root):
    """-> type-frame centroid of the core pins driving u_bout_<bus>.d, or None when the driver is not a hard core"""
    m = re.search(r"u_bout_" + re.escape(bus) + r" \(\.clk\(clk\), \.rst_n\([^)]*\), \.d\(w_(kvpc\d(?:_f)?)_(\w+?)(?:\[|\))", rtl_text)
    if not m:
        return None
    inst, wire = m.group(1), m.group(2)
    core = next((c for c in t["hard_cores"] if c["inst"] == inst), None)
    if core is None:
        return None
    path = Path(lef_root) / core["lef"].split("qwen_kvsys/", 1)[-1]
    for name in (wire, wire.replace("pc_", "pc__", 1)):
        pts, size = lef_pins(path, name)
        if pts:
            c = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
            return core_point(core, size, c)
    raise ValueError(f"{path}: no pins for {inst}.{wire} (bus {bus})")


def blocks(t):
    out = []
    for c in t.get("hard_cores") or []:
        o, s = c["origin_um"], c.get("outline_um") or c.get("size_um")
        out.append((o[0] - OFF_MACRO, o[1] - OFF_MACRO, o[0] + s[0] + OFF_MACRO, o[1] + s[1] + OFF_MACRO))
        if c["inst"] == "kvpc2":
            out.append((o[0] - WALL, o[1], o[0], o[1] + s[1]))
    return out


def free(p, boxes, outline):
    return 5 <= p[0] <= outline[0] - 5 and 5 <= p[1] <= outline[1] - 5 and \
        not any(a < p[0] < c and b < p[1] < d for a, b, c, d in boxes)


def paths_of(a, b):
    """the two L paths a -> b"""
    return [[a, (b[0], a[1]), b], [a, (a[0], b[1]), b]]


def sites(path, n, boxes, outline):
    """n legal points spread at equal arc length along the path"""
    seg = [man(p, q) for p, q in zip(path, path[1:])]
    total, out = sum(seg), []
    for k in range(1, n + 1):
        want, acc = total * k / (n + 1), 0.0
        pt = path[-1]
        for (p, q), L in zip(zip(path, path[1:]), seg):
            if acc + L >= want:
                f = 0 if L == 0 else (want - acc) / L
                pt = (p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1]))
                break
            acc += L
        if not free(pt, boxes, outline):
            cand = [(pt[0] + dx, pt[1] + dy) for dx in range(-300, 301, 10) for dy in range(-300, 301, 10)]
            ok = [c for c in cand if free(c, boxes, outline)]
            pt = min(ok, key=lambda c: man(c, pt))
        out.append((round(pt[0], 3), round(pt[1], 3)))
    return out


def plen(path):
    return sum(man(p, q) for p, q in zip(path, path[1:]))


def best_chain(a, b, n, boxes, outline):
    """(max hop, sites, path) of the better of the two L paths with n ranks"""
    out = []
    for path in paths_of(a, b):
        regs = sites(path, n, boxes, outline)
        hops = [man(p, q) for p, q in zip([a] + regs, regs + [b])]
        moved = sum(not free(pt, boxes, outline) for pt in regs)
        out.append((max(hops) + 10000 * moved, max(hops), regs, path))
    best = min(out, key=lambda o: o[0])
    return best[1], best[2], best[3]


def apply(raw, rtl_of, lef_root, reach=395.0, only=None, reset_lanes=False, select=EXAMPLE):
    types = raw["partition_types"]
    parts = {p["name"]: p for p in raw["partitions"]}
    pc = sorted(t for t in types if t.startswith("kv3_pc") and re.search(select, t))
    if not pc:
        raise ValueError(f"no kv3_pc type matches {select!r}")
    if any("KV-PCSTG" in (e.get("note") or "") for t in pc for e in types[t].get("internal_stations") or []):
        raise ValueError("KV-PCSTG stations already present: row applied twice")
    have = {t: {e["conn"] for e in types[t].get("internal_stations") or []} for t in pc}
    legs = {}                                  # (type, bus) -> (length, path, source point, face point, dir)
    for port in raw["ports"]:
        for end, dr in (("src", "out"), ("dst", "in")):
            part = parts.get(port[end].get("part"))
            if not part or part["type"] not in pc or "window_um" not in port:
                continue
            tn, bus = part["type"], port[end]["bus"]
            t = types[tn]
            if not bus.startswith(("o_" if dr == "out" else "i_")) or (only and bus not in only):
                continue
            if dr == "out":
                inner = core_source(t, rtl_of(tn), bus, lef_root) or SOFT[layout(tn)].get(bus)
            else:
                inner = SOFT_IN[layout(tn)].get(bus) or (RESET_IN.get(layout(tn), {}).get(bus) if reset_lanes else None)
            if inner is None:
                continue
            q = dict(port, _seam=seam(raw, parts, port))
            face = face_point(raw, part, q)
            d = man(inner, face)
            if (tn, bus) not in legs or d > legs[tn, bus][0]:
                legs[tn, bus] = (d, tuple(inner), face, dr)
    fam = lambda bus: re.sub(r"_d\d$", "", bus) if "pc__po" in bus else bus
    ends, count = {}, defaultdict(int)
    rows, skipped, added = [], [], {}
    for (tn, bus), (d, inner, face, dr) in sorted(legs.items()):
        t = types[tn]
        a, b = (inner, face) if dr == "out" else (face, inner)
        ends[tn, bus] = (a, b)
        if d <= REACH:
            continue
        if "bus:" + bus in have[tn]:
            skipped.append(dict(type=tn, bus=bus, dir=dr, um=round(d), why="has a station row already (left as is)"))
            continue
        n = max(1, math.ceil(d / reach) - 1)
        for k in range(n, n + 3):
            if best_chain(a, b, k, blocks(t), t["outline_um"])[0] <= REACH:
                n = k
                break
        count[fam(bus)] = max(count[fam(bus)], n)
    for (tn, bus), (a, b) in sorted(ends.items()):
        n = count.get(fam(bus), 0)
        d, inner, face, dr = legs[tn, bus]
        if not n or "bus:" + bus in have[tn]:
            continue
        t = types[tn]
        width = next((x["width"] for x in t["buses"] if x["name"] == bus), None)
        if width is None:
            raise ValueError(f"{tn}: unknown bus {bus}")
        hop, regs, path = best_chain(a, b, n, blocks(t), t["outline_um"])
        entry = dict(conn="bus:" + bus, bits=width, regs_um=[list(r) for r in regs],
                     from_um=[round(v, 3) for v in a], to_um=[round(v, 3) for v in b],
                     launch=("source " if dr == "out" else "face bus ") + bus,
                     capture=("face bus " + bus) if dr == "out" else "consumer",
                     note=f"KV-PCSTG: {round(d)} um leg, {n} station(s), max hop {hop:.0f} um")
        t.setdefault("internal_stations", []).append(entry)
        added[tn, bus] = n
        rows.append(dict(type=tn, bus=bus, dir=dr, bits=width, before_um=round(d), ranks=n, max_hop_um=round(hop, 1),
                         flops=n * (width + 1), instances=0))
    ninst = defaultdict(int)
    for p in raw["partitions"]:
        ninst[p["type"]] += 1
    for r in rows:
        r["instances"] = ninst[r["type"]]
    # price the cycles on the plan lanes
    per_port = {}
    for port in raw["ports"]:
        s, d = parts.get(port["src"].get("part")), parts.get(port["dst"].get("part"))
        per_port[port["id"]] = (added.get((s["type"], port["src"]["bus"]), 0) if s else 0) + \
            (added.get((d["type"], port["dst"]["bus"]), 0) if d else 0)
    lat = (raw.get("latency") or {}).get("lanes") or {}
    lane_rows = []
    for lane in raw["lanes"]:
        vals = {per_port.get(p, 0) for p in lane.get("ports", [])}
        if vals <= {0}:
            continue
        k = max(vals)
        lane["fixed_cycles"] = int(lane.get("fixed_cycles", 0)) + k
        row = lat.get(lane["id"])
        if row:
            for key in ("cycles", "fixed", "natural"):
                if key in row:
                    row[key] += k
        lane_rows.append(dict(lane=lane["id"], added=k, ports_unequal=len(vals) > 1))
    # PC read return: ranks on the command buses pc__po* delay the HBM command, so the data comes back that much later and the
    # PC read-landing consumer waits that much longer (kv_static_programme.plan_pc_landing_extra, added to the plan's value)
    po = max((n for (tn, bus), n in added.items() if "pc__po" in bus), default=0)
    extra = None
    if po:
        lt = raw.setdefault("latency", {})
        old = int(lt.get("pc_landing_extra", 0))
        lt["pc_landing_extra"] = old + po
        extra = [old, old + po]
    rep = dict(row="KV-PC-STAGES", pc_landing_extra=extra, selected=select, reach_um=reach, types=len(pc), types_changed=len({r["type"] for r in rows}),
               ranks_per_family=dict(sorted(count.items())), stations=rows, skipped=skipped, lanes=lane_rows,
               flops_per_die=sum(r["flops"] * r["instances"] for r in rows), pins_moved=0, outlines_changed=0,
               over_reach_before={d: sum(v[0] > REACH and v[3] == d for v in legs.values()) for d in ("out", "in")},
               over_reach_after={d: sum(r["max_hop_um"] > REACH and r["dir"] == d for r in rows) for d in ("out", "in")})
    return raw, rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan_in"), ap.add_argument("plan_out"), ap.add_argument("report")
    ap.add_argument("--bind-rtl", required=True), ap.add_argument("--lef-root", required=True)
    ap.add_argument("--reach", type=float, default=395.0), ap.add_argument("--only")
    ap.add_argument("--reset-lanes", action="store_true")
    ap.add_argument("--types", default=EXAMPLE, help="regex of the kv3_pc types to change (default: the example only)")
    a = ap.parse_args(argv)
    if Path(a.plan_out).resolve() == Path(a.plan_in).resolve():
        raise SystemExit("PLAN_OUT must differ from PLAN_IN")
    cache = {}

    def rtl_of(tn):
        if tn not in cache:
            f = Path(a.bind_rtl) / f"{tn}.sv"
            if not f.exists():
                f = Path(a.bind_rtl) / f"{tn}_part.sv"
            cache[tn] = f.read_text()
        return cache[tn]
    base = json.loads(Path(a.plan_in).read_text())
    raw, rep = apply(copy.deepcopy(base), rtl_of, a.lef_root, a.reach,
                     set(a.only.split(",")) if a.only else None, a.reset_lanes, a.types)
    # latency table: re-derived the way the other KV rows do it (rigid_refloor.relatency: gen.latency_table delta,
    # R8 group pads included), replacing the per-lane increments apply() made
    sys.path.insert(0, str(Path.cwd() / "tools" / "die_plan"))
    import rigid_refloor as RR
    import schema as SC
    mine = {k: dict(v) for k, v in raw["latency"]["lanes"].items()}
    raw["latency"]["lanes"] = copy.deepcopy(base["latency"]["lanes"])
    cyc = RR.relatency(raw, SC.Plan(copy.deepcopy(base)))
    rep["relatency"] = dict(lanes_changed=len(cyc), cycles=cyc,
                            differ_from_increment=sorted(k for k, v in raw["latency"]["lanes"].items()
                                                         if v.get("cycles") != mine.get(k, {}).get("cycles")))
    Path(a.plan_out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print("KV_PCSTAGES", json.dumps({k: v for k, v in rep.items() if k not in ("stations", "skipped", "lanes", "relatency")}),
          "stations", len(rep["stations"]), "skipped", len(rep["skipped"]), "lanes", len(rep["lanes"]))


if __name__ == "__main__":
    main()
