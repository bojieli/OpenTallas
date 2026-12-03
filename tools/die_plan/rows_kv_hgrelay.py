#!/usr/bin/env python3
"""KV-HGRELAY 12-03: opt-in plan row for the hg ep<->owner / owner.fault long paths (setup -245..-377 ps at 3_place).

Usage (row_gate script row, after the K3 RNSPLIT/SQSPLIT ep leaves):  rows_kv_hgrelay.py PLAN_IN PLAN_OUT REPORT [PARTS]
PARTS = comma list (default all).  ownq,si0 change no lane price (scoped gate); fault reprices 4 lanes (--types all).

Parts (each opt-in by this row only; no plan row = byte-identical kits):
  ownq   keep_duplicate_modules += the er owner modules on every kv3_hg_v* type.  The die binds one strap word to both
         ep.sq and owner.owner_id, so synthesis folded owner.owner_q[2:0] into the ep's sq / eo strap flops 0.9-1.6 mm
         away (ep.sq_q / eo_q -> owner.response_data, fault, aso).  Kept, owner_q is its own flop beside the owner.
         0 cycles, function unchanged (eq/).  Needs the K3 ep leaves (every ep sq copy (* keep *)); refused without them,
         because an unkept ep strap flop would fold into the kept owner_q instead (the same long path reversed).
  fault  kv3_hg_v3: one FIRM native station on out bus o_astk_...owner_fault (core -> face 1.35 mm, -337 ps).  +1 DECLARED
         cycle on the four last-owner fault lanes to the hubs (sticky error status only: no data, no token-path cycle).
  si0    kv3_hg_v3: seat the existing ep.si[0] (start) flop in the street under the ectl column macros
         (start -> si[0] -> ectl q3.si[0], -245 ps: one flop feeding four macros over 1.1 mm).  0 cycles.
"""
import copy
import json
import sys
from pathlib import Path

OWNERS = ["qkd_astk_er_owner_st", "qkd_astk_er_owner_st_head"]
EP_RTL = "rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv"
HG = "kv3_hg_v3"
BUS = "o_astk_Q__u_strip_g_er_chain_u_er_g_owner_N__u_owner_fault"
STATION = [30.0, 925.0]          # x < 51.84 street beside u_head0_e4; core->face legs 734 / 616 um (was 1350 um)
CORE_AT, FACE_AT = [173.4, 334.5], [2.6, 1520.64]
SI0 = "u_astk_u_strip_u_strip_g_ep_p_u_ep.si[0]"
SI0_AT = [780.0, 1250.0]         # street between u_head1_e6 (top 1218.24) and ectl_q2 (bottom 1321.92)
PARTS = ("ownq", "fault", "si0")


def hg_types(plan):
    return sorted(t for t in plan["partition_types"] if t.startswith("kv3_hg_v"))


def fault_lanes(plan):
    """ids of the lanes fed by BUS of an instance of HG"""
    parts = plan["partitions"]
    items = parts.items() if isinstance(parts, dict) else ((p["name"], p) for p in parts)
    insts = {n for n, p in items if p.get("type") == HG}
    ports = {p["id"] for p in plan["ports"] if p["src"].get("bus") == BUS and p["src"].get("part") in insts}
    ids = []
    for lane in plan["lanes"]:
        hit = ports & set(lane["ports"])
        if hit:
            if set(lane["ports"]) - ports:
                raise ValueError(f"lane {lane['id']}: mixes the stationed bus of {HG} with other ports")
            ids.append(lane["id"])
    if not ids:
        raise ValueError(f"no lane leaves bus {BUS} of {HG}")
    return ids


def apply(plan, parts=PARTS):
    plan = copy.deepcopy(plan)
    rep = {"row": "KV-HGRELAY", "parts": list(parts)}
    if "ownq" in parts:
        types = hg_types(plan)
        if not types:
            raise ValueError("no kv3_hg_v* type")
        for t in types:
            d = plan["partition_types"][t]
            d["keep_duplicate_modules"] = sorted(set(d.get("keep_duplicate_modules") or []) | set(OWNERS))
        rep["ownq_types"] = types
    if "si0" in parts:
        sites = plan["partition_types"][HG].setdefault("relay_sites", {})
        if sites.get(SI0, SI0_AT) != SI0_AT:
            raise ValueError(f"{SI0} already seated at {sites[SI0]}")
        sites[SI0] = list(SI0_AT)
        rep["si0"] = {SI0: SI0_AT}
    if "fault" in parts:
        rows = plan["partition_types"][HG].setdefault("internal_stations", [])
        if any(r.get("conn") == "bus:" + BUS for r in rows):
            raise ValueError(f"{HG}: bus {BUS} already stationed")
        rows.append({"bits": 1, "capture": "face bus " + BUS, "conn": "bus:" + BUS, "from_um": CORE_AT,
                     "launch": "core u_owner.fault", "regs_um": [STATION], "to_um": FACE_AT,
                     "note": "KV-HGRELAY 12-03: owner.fault -> face 1.35 mm (-337 ps at 3_place), one station, +1 lane cycle"})
        ids = fault_lanes(plan)
        for lane in plan["lanes"]:
            if lane["id"] in ids:
                lane["fixed_cycles"] = int(lane.get("fixed_cycles") or 0) + 1
                lane["note"] = lane.get("note", "") + " | KV-HGRELAY +1 owner fault station"
        for i in ids:
            lat = plan["latency"]["lanes"][i]
            for k in ("fixed", "natural", "cycles"):
                lat[k] += 1
        rep["fault"] = {"type": HG, "bus": BUS, "station_um": STATION, "lanes_plus_1": ids}
    return plan, rep


def main(argv):
    if len(argv) not in (3, 4):
        print(__doc__, file=sys.stderr)
        return 2
    src, dst, report = argv[:3]
    parts = tuple(argv[3].split(",")) if len(argv) == 4 else PARTS
    if not parts or set(parts) - set(PARTS):
        raise SystemExit(f"KV-HGRELAY: unknown parts {argv[3]}; one of {PARTS}")
    if "sq_q0" not in Path(EP_RTL).read_text():
        raise SystemExit(f"KV-HGRELAY: {EP_RTL} lacks the K3 SQSPLIT keep copies; stack this row on K3")
    plan, rep = apply(json.loads(Path(src).read_text()), parts)
    Path(dst).write_text(json.dumps(plan, indent=1) + "\n")
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
