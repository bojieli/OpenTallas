#!/usr/bin/env python3
"""Copy the existing raw reset chain near each west receiver, preserving its depth."""
from pathlib import Path
import json
import os
import re
import sys

SCRATCH = Path("/srv/opentallas-scratch2/claude")
SOURCE = SCRATCH / "kv-int-r4/c2/gate_lockup_1130"
sys.path.insert(0, str(SCRATCH / "rt/9cd17f1bc9fc/tools/die_plan"))
from clock_landings import plan_origin_xy
import kv_start_corridor_event as corridor
import reset_reach as reach

TYPES = ("kv3_pv_v2e", "kv3_pv_v3ne", "kv3_pv_v4e", "kv3_pv_v6e")
HOP_LIMIT_UM = 405.0
MARGIN_UM = 4.32
MIN_CHANNEL_UM = 10.8
RX_RAW = re.compile(r"ot_dp_landing_relay u_cland_rstart_rx\s*\(\.clk\(clk\),\s*\.rst_raw_n\((\w+)\)")

def raw_chain(type_name):
    directory = Path(os.environ.get("KV_PV_RX_RTL_ROOT", SOURCE / "bind/rtl"))
    rtl = next(path for path in (directory / f"{type_name}_part.sv", directory / f"{type_name}.sv") if path.is_file())
    text = rtl.read_text()
    match = RX_RAW.search(text)
    if match is None:
        raise ValueError(f"{type_name}: no bound same-clock relay receiver")
    raw = match[1]
    if f"assign cland_start_raw = {raw};" not in text:
        raise ValueError(f"{type_name}: FSTART does not share the receiver reset")
    table = reach.relay_table(text, directory, type_name)
    names = [raw]
    while table[names[-1]]["d"] in table:
        names.append(table[names[-1]]["d"])
    if len(names) < 2:
        raise ValueError(f"{type_name}: no timed upstream raw relay")
    for child, parent in zip(names, names[1:]):
        if table[child]["depth"] != table[parent]["depth"] + 1:
            raise ValueError(f"{type_name}: reset chain is not a plain same-depth copy at {child}")
    return names, table

def branch_for(t, chain, table, target, name, role, used):
    width, height = t["outline_um"]
    obstacles = corridor.corridor_obstacles(t, MARGIN_UM, MIN_CHANNEL_UM)
    site = corridor._core_free_point(target, obstacles, width, height, MARGIN_UM)
    if site is None:
        raise ValueError(f"{role}: target has no legal free point")
    bands = [band["rect_um"] for band in t["clock"]["landing_contract"]["bands"].values()]
    occupied = [rect for rect in bands if not (rect[0] <= site[0] <= rect[2] and rect[1] <= site[1] <= rect[3])]
    occupied.extend([x - 0.144, y - 0.27, x + 0.144, y + 0.27] for x, y in used)
    for count, base in enumerate(chain[1:], 1):
        original_site = table[base]["xy"]
        start = corridor._legal_start(original_site, obstacles, width, height, MARGIN_UM)
        if start is None:
            continue
        try:
            route = corridor._route(start, site, obstacles, width, height)
        except ValueError:
            continue
        sites, _ = corridor.sited(start, site, route, count, obstacles, occupied, width, height)
        if sites is None or any(tuple(xy) in used for xy in sites):
            continue
        points = [original_site, *sites, target]
        worst = max(reach.hop_um(left, right) for left, right in zip(points, points[1:]))
        if worst > HOP_LIMIT_UM:
            continue
        used.update(tuple(xy) for xy in sites)
        stages = [{"original": net, "xy_um": xy} for net, xy in zip(reversed(chain[:count]), sites, strict=True)]
        return {"name": name, "base": base, "stages": stages, "consumers": [role]}, worst
    raise ValueError(f"{role}: no equivalent-depth route to {target} within {HOP_LIMIT_UM:g} um")

def localize(plan, type_name):
    t = plan["partition_types"][type_name]
    clock = t["clock"]
    if not t.get("landing_relay_start_copy"):
        raise ValueError(f"{type_name}: receiver no longer owns the START copy")
    branches = clock["landing_raw_branches"]
    if reach.origin_branch(branches):
        raise ValueError(f"{type_name}: origin already has a branch")
    chain, relays = raw_chain(type_name)
    target = plan_origin_xy(t)
    direct = reach.hop_um(relays[chain[0]]["xy"], target)
    if direct <= HOP_LIMIT_UM:
        raise ValueError(f"{type_name}: receiver is already in reach")
    used = {tuple(stage["xy_um"]) for branch in branches for stage in branch["stages"]}
    origin, origin_hop = branch_for(t, chain, relays, target, "o", "origin", used)
    covered = {consumer for branch in branches for consumer in branch["consumers"]}
    copied_site = origin["stages"][-1]["xy_um"]
    new_branches = [origin]
    hops = [origin_hop]
    for bus, pin in sorted(reach.fstart_pins(t).items()):
        role = f"fstart:{bus}"
        if role in covered or reach.hop_um(copied_site, pin) <= HOP_LIMIT_UM:
            continue
        branch, hop = branch_for(t, chain, relays, pin, f"fs_{bus}", role, used)
        new_branches.append(branch)
        hops.append(hop)
    all_names = [branch["name"] for branch in branches + new_branches]
    if len(set(all_names)) != len(all_names):
        raise ValueError(f"{type_name}: duplicate branch name")
    branches.extend(new_branches)
    return {"receiver_before_um": round(direct, 2), "receiver_after_max_hop_um": round(origin_hop, 2),
            "receiver_copy_stages": len(origin["stages"]), "fstart_branches_added": len(new_branches) - 1,
            "longest_new_hop_um": round(max(hops), 2), "added_cycles": 0}

def main():
    inp, out, report = map(Path, sys.argv[1:])
    plan = json.loads(inp.read_text())
    results = {name: localize(plan, name) for name in TYPES}
    out.write_text(json.dumps(plan, indent=1) + "\n")
    report.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
