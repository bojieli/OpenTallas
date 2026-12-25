#!/usr/bin/env python3
"""qc_colls_fltstage_row.py (QC-R3-COLL 11-29; classes C-LEG405 / NEED-STATION on the QC type coll_s) -- row_gate script row.

  qc_colls_fltstage_row.py IN_PLAN OUT_PLAN REPORT [--type coll_s] [--stages N] [--limit 380] [--src X,Y ...]

Cause (77f2 place probe coll_s_1129143709, placed_scan): the 26 fault output flops u_bout_flt_o / u_bout_fltv_o sit at the N pin band
(~465,798) while the g_face_3 codec control flops that feed them sit at the SW SRAM stack (~236,171): 24 bits of zero-logic paths of 600-951 um in one
cycle (NEED-STATION, plan_row none).  The plan had no stage on the two buses (leaf u_pstn.flt_o / u_pstn.fltv_o).

Row (plan only, no hand seats): per bus (flt_o, fltv_o) an internal_stations entry conn 'bus:<bus>' with N FIRM stations (kit_istations
realises them before u_bout_<bus>: data + epoch) evenly spaced on the L1 leg from the farthest launch cluster to the bus window, x first,
macro-cleared with relay_site_clear; and the same N added to the fixed_cycles of the bus lane coll_s__fltk / coll_s__fltv.  The die's R8 group
pad (schema lane_pads) drops by N on those lanes, so lane cycles / LAT are unchanged when the pad was >= N (the report states per lane
before / after; it REFUSES when a lane's cycles would change).  Idempotent: an existing bus: entry of the type is replaced, fixed_cycles is
set to (old fixed - old stages of that entry) + N.
"""
import argparse
import json
import math
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
# a row_gate script row may run from a lane copy: fall back to the run's tools (OT_RT_DIE_PLAN) or rt/current
for _d in (os.environ.get("OT_RT_DIE_PLAN"), "/srv/opentallas-scratch2/claude/rt/current/tools/die_plan"):
    if _d and Path(_d, "schema.py").is_file():
        sys.path.append(_d)
        break

BUSES = {"flt_o": "coll_s__fltk", "fltv_o": "coll_s__fltv"}
SRC_DEFAULT = [(236.0, 171.0), (550.0, 555.0)]       # probe medians: g_face_3 / g_face_4 codec control flops


def l1(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def leg_sites(a, b, k):
    """k even-hop points on the L1 leg a -> b, x first"""
    dx, tot = abs(b[0] - a[0]), l1(a, b)
    out = []
    for i in range(1, k + 1):
        d = tot * i / (k + 1)
        if d <= dx:
            out.append((a[0] + math.copysign(d, b[0] - a[0]), a[1]))
        else:
            out.append((b[0], a[1] + math.copysign(d - dx, b[1] - a[1])))
    return out


def lane_cycles(raw, lid):
    import schema
    P = schema.Plan(raw)
    return P.lane_latency(lid)["cycles"]


def apply(raw, tn="coll_s", stages=None, limit=380.0, srcs=None, check_lat=True):
    from relay_site_clear import clear_sites
    t = raw["partition_types"][tn]
    w, h = (float(v) for v in t["outline_um"])
    srcs = srcs or SRC_DEFAULT
    rects = [(c["origin_um"][0], c["origin_um"][1], c["origin_um"][0] + c["outline_um"][0], c["origin_um"][1] + c["outline_um"][1])
             for c in t.get("hard_cores") or []]
    lanes = {x["id"]: x for x in raw["lanes"]}
    rep = {"type": tn, "buses": {}, "lanes": {}}
    before = {lid: lane_cycles(raw, lid) for lid in BUSES.values()} if check_lat else {}
    ist = t.setdefault("internal_stations", [])
    for bus, lid in BUSES.items():
        b = [x for x in t["buses"] if x["name"] == bus]
        assert len(b) == 1, bus
        b = b[0]
        win = (b["window_um"][0] + b["window_um"][1]) / 2.0
        end = (round(win, 3), round(h, 3))                # N face
        far = max(srcs, key=lambda s: l1(s, end))
        leg = l1(far, end)
        k = stages if stages is not None else max(1, math.ceil(leg / limit) - 1)
        sites = leg_sites(far, end, k)
        # slide the first station along the leg so the worst hop from ANY launch cluster is minimal (face_4 sits nearer the bus)
        step = 4.0 if k else 0.0
        best = sites[0]
        pts = leg_sites(far, end, 400)
        nxt = sites[1] if k > 1 else end
        cand = [q for q in pts if l1(q, nxt) <= limit]
        if cand:
            best = min(cand, key=lambda q: (max(l1(s, q) for s in srcs), l1(q, sites[0])))
            sites[0] = best
        sites, moved = clear_sites(sites, srcs, [end], rects, (0.0, 0.0, w, h))
        sites = [[round(x, 3), round(y, 3)] for x, y in sites]
        old = [e for e in ist if e.get("conn") == "bus:" + bus]
        old_n = sum(len(e["regs_um"]) for e in old)
        ist[:] = [e for e in ist if e.get("conn") != "bus:" + bus]
        ist.append({"conn": "bus:" + bus, "from_um": [round(far[0], 3), round(far[1], 3)], "to_um": list(end), "regs_um": sites,
                    "bits": int(b["width"]), "launch": "codec control flops", "capture": "face flop u_bout_" + bus,
                    "note": f"QC-R3-COLL NEED-STATION: {leg:.0f} um L1 fault leg in one cycle (77f2 probe), {k} FIRM station(s) "
                            f"(data + epoch); counted in the lane fixed_cycles, R8 pad drops by {k} (LAT unchanged)"})
        ln = lanes[lid]
        ln["fixed_cycles"] = int(ln.get("fixed_cycles", 0)) - old_n + k
        row = (raw.get("latency") or {}).get("lanes", {}).get(lid)
        if row is not None:      # keep the derived latency table in step (bind_rowcheck FIXEDCYC: fixed == lane fixed_cycles)
            dlt = k - old_n
            row["fixed"] = int(row.get("fixed", 0)) + dlt
            row["natural"] = int(row.get("natural", row["cycles"])) + dlt
            row["pad"] = int(row.get("pad", 0)) - dlt
            if row["pad"] < 0:
                raise SystemExit(f"REFUSED {lid}: R8 pad {row['pad'] + dlt} cannot absorb {dlt} stage(s)")
        hops = [l1(a, c) for a, c in zip([far] + sites, sites + [end])]
        hops_other = [max(l1(s, sites[0]) for s in srcs if s != far)] if len(srcs) > 1 else []
        rep["buses"][bus] = {"leg_um": leg, "stations": k, "sites": sites, "moved_off_macro": moved, "hops_um": [round(x) for x in hops],
                             "other_launch_to_first_um": [round(x) for x in hops_other], "replaced_stages": old_n}
    if check_lat:
        for lid in BUSES.values():
            after = lane_cycles(raw, lid)
            rep["lanes"][lid] = {"cycles_before": before[lid], "cycles_after": after}
            if after != before[lid]:
                raise SystemExit(f"REFUSED {lid}: lane cycles {before[lid]} -> {after} (R8 pad cannot absorb the stages)")
    return rep


def main():
    ap = argparse.ArgumentParser()
    for a in ("inp", "out", "report"):
        ap.add_argument(a)
    ap.add_argument("--type", default="coll_s")
    ap.add_argument("--stages", type=int)
    ap.add_argument("--limit", type=float, default=380.0)
    ap.add_argument("--src", action="append", help="X,Y launch cluster (default: probe medians face_3, face_4)")
    ap.add_argument("--no-lat-check", action="store_true")
    A = ap.parse_args()
    raw = json.loads(Path(A.inp).read_bytes())
    srcs = [tuple(float(v) for v in s.split(",")) for s in A.src] if A.src else None
    rep = apply(raw, A.type, A.stages, A.limit, srcs, not A.no_lat_check)
    Path(A.out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(A.report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep)[:1500])


if __name__ == "__main__":
    main()
