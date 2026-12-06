#!/usr/bin/env python3
"""Reallocate the v7 north margin to the measured east-column south and join streets."""
import argparse
import copy
import hashlib
import json
import re
from pathlib import Path

import hub_repack
import rows_kv_pvreseat
import street_rule


def targets(tile):
    pitch = 4.32
    rise = 12 * pitch
    pairs = [c for c in tile["hard_cores"] if c["module"] == "kv3_pv_pair"]
    moves = {}
    for join in (c for c in tile["hard_cores"] if "pv_join" in c["module"]):
        x, y = join["origin_um"]
        width, height = join["outline_um"]
        col = [c for c in pairs if c["origin_um"][0] < x + width
               and x < c["origin_um"][0] + c["outline_um"][0]]
        below = max(c["origin_um"][1] + c["outline_um"][1] for c in col if c["origin_um"][1] < y)
        above = min(c["origin_um"][1] for c in col if c["origin_um"][1] > y)
        delta = rise if x > tile["outline_um"][0] / 2 else 0
        if delta:
            for c in col:
                cx, cy = c["origin_um"]
                moves[c["inst"]] = [cx, round(cy + delta, 4)]
        moves[join["inst"]] = [x, round(round((below + above - height) / (2 * pitch)) * pitch + delta, 4)]
    return moves, {}


def east_corridor_targets(tile):
    """Widen only the south street and the street north of the east join."""
    by_name = {core["inst"]: core for core in tile["hard_cores"]}
    moves = {}
    for name, rise in (("pvg2_p3", 51.84), ("pvg2_p0", 17.28)):
        x, y = by_name[name]["origin_um"]
        moves[name] = [x, round(y + rise, 4)]
    return moves, {}


def route_response_station(model, tile):
    """Validate the obstacle-clear route for both existing 256-bit stations."""
    boxes = []
    for i in range(model.n):
        x, y = model.core_origin(i)
        width, height = model.dim[i]
        boxes.append((x, y, x + width, y + height))
    raster = hub_repack.Raster(model.W, model.H, boxes)
    conn = "bus:o_astk_W__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data_p"
    station, = [st for st in tile["internal_stations"] if st["conn"] == conn]
    regs = [[345.6, 324.0], [734.4, 324.0]]
    chain = [station["from_um"], *regs, station["to_um"]]
    worst, total = hub_repack.chain_metrics(raster, chain)
    if (len(station["regs_um"]) != len(regs) or worst > 405 or
            not hub_repack._hops_clear(raster, chain) or not all(raster.free(*p) for p in regs)):
        raise ValueError(f"the response-data corridor cannot keep both registers at 405 um (max {worst:g})")
    station["regs_um"] = regs
    print(f"response-data corridor max hop {worst:.3f} um, total {total:.3f} um", flush=True)


def keep_interface(base, candidate):
    """Hold physical clock, reset and collector seam pins fixed during free-space remapping."""
    candidate["reset_spine_pins"] = copy.deepcopy(base["reset_spine_pins"])
    for key in ("clock", "reset"):
        candidate[key]["tap_um"] = list(base[key]["tap_um"])
    old = base["clock"]["landing_contract"]
    new = candidate["clock"]["landing_contract"]
    for key in ("pins", "collector_root_xy", "collector_children"):
        new[key] = copy.deepcopy(old[key])


def collector_drop_list(base, candidate, output_path):
    """Declare regenerated reset-tree records while leaving all other drops protected."""
    import compose_drop_guard as guard

    typ = "kv3_pv_v7"
    key = "clock.landing_contract.collector_tree"
    prefix = f"partition_types.{typ}.{key}."
    tree = candidate["partition_types"][typ]["clock"]["landing_contract"]["collector_tree"]
    relays = {r["name"]: r for r in tree["relays"]}
    intended = []
    for path in guard.step_drops(base, candidate):
        if not path.startswith(prefix):
            raise ValueError(f"unexpected drop outside rebuilt collector: {path}")
        field = path[len(prefix):]
        match = re.fullmatch(r"relays\[name=(u_rrl_\d+)\](\.tap)?", field)
        if match:
            name, tap = match.groups()
            if name in relays and (tap != ".tap" or relays[name]["tap"] is not None):
                raise ValueError(f"inconsistent regenerated relay: {path}")
        else:
            table, _, index = field.partition(".")
            if table not in ("tap_depth", "tap_roles") or not index.isdigit() or index in tree[table]:
                raise ValueError(f"unrecognized collector drop: {path}")
        intended.append(f"DROP {guard.literal_pat(path)}  # v7 rebuilt collector tree")
    drop_list = Path(str(output_path) + ".drop_list")
    tmp = Path(str(drop_list) + ".tmp")
    tmp.write_text("".join(line + "\n" for line in sorted(intended)))
    tmp.replace(drop_list)
    return len(intended)


def sync_input_landings(clock):
    """Match two legacy nominal pin declarations to the existing io.tcl edge-clock sites."""
    names = {
        "fclk_in_i_astk_W__u_strip_g_er_chain_u_er_g_owner_N__u_owner_response_data": 271.968,
        "fclk_in_i_slg_W_N_rsp_d1": 1409.824,
    }
    edges = {edge["port"]: edge["tap_um"] for edge in clock["edge_clocks"]}
    updates = {}
    for pin in clock["landing_contract"]["pins"]:
        name = pin["name"]
        if name not in names:
            continue
        y = names[name]
        if (name in updates or pin["dir"] != "in" or pin["kind"] != "clock" or
                pin["xy_um"] not in ([3.104, y], [2.144, y]) or edges.get(name) != [2.144, y]):
            raise ValueError(f"unexpected input clock geometry for {name}")
        updates[name] = {"nominal_before": pin["xy_um"], "physical_um": edges[name]}
        pin["xy_um"] = list(edges[name])
    if updates.keys() != names.keys():
        raise ValueError("expected both ASTK and SLG input clocks")
    return updates


def finish_row(base_path, output_path, report_path, asbuilt_path, *, physical_inputs=False):
    """Resolve forwarded clocks on the new tap grid and price the emitted row against its as-built contract."""
    import retap
    import rows_kv_solved_landing
    import stn_reprice

    typ = "kv3_pv_v7"
    base = json.loads(base_path.read_bytes())
    candidate = json.loads(output_path.read_bytes())
    manifest = json.loads(asbuilt_path.read_bytes())
    root = (asbuilt_path.parent / manifest["base"]).resolve()
    sidecar = (root / manifest["clock_landing_table"]).resolve()
    sidecar.relative_to(root)
    clock = candidate["partition_types"][typ]["clock"]
    bins = (root / clock["sink_bins_file"]).resolve()
    if bins.is_relative_to(root):
        clock["sink_bins_file"] = str(bins.relative_to(root))
    old_taps = retap._plan_taps(base, base_path)(typ)
    new_taps = retap._plan_taps(candidate, output_path)(typ)
    changes = retap.repoint_type(candidate["partition_types"][typ], old_taps, new_taps, reset=False)
    names = {name for name, _, _ in new_taps} | {"clk"}
    unresolved = {pin[key] for pin in clock["landing_contract"]["pins"]
                  for key in retap.FWD_KEYS if key in pin and pin[key] not in names}
    if unresolved:
        raise ValueError(f"unresolved forwarded clock sources {sorted(unresolved)}")
    branch_report = rows_kv_solved_landing.derive_selected(
        candidate, output_path, json.loads(sidecar.read_bytes()), typ, base=base
    )
    changed_lanes = stn_reprice.reprice_raw(candidate, base, manifest)
    unpriced = list(stn_reprice.unpriced_depth_growth(candidate, base))
    if unpriced:
        raise ValueError(f"unpriced station depth growth {unpriced}")
    old_pins = base["partition_types"][typ]["clock"]["landing_contract"]["pins"]
    if [(p["name"], p.get("xy_um")) for p in old_pins] != [
        (p["name"], p.get("xy_um")) for p in clock["landing_contract"]["pins"]
    ]:
        raise ValueError("a landing pin moved while assigning forwarded-clock sources")
    pin_updates = sync_input_landings(clock) if physical_inputs else {}
    payload = (json.dumps(candidate, indent=1) + "\n").encode()
    tmp = output_path.with_name(output_path.name + ".composed")
    tmp.write_bytes(payload)
    tmp.replace(output_path)
    event = json.loads(report_path.read_bytes())
    event["input_clock_declarations"] = pin_updates
    event["collector_drop_count"] = collector_drop_list(base, candidate, output_path)
    event["geometry_sha256"] = event["plan_output_sha256"]
    event["plan_output_sha256"] = hashlib.sha256(payload).hexdigest()
    event["forwarded_clock_assignment"] = changes
    event["literal_branch_solve"] = branch_report
    event["reprice_lanes"] = changed_lanes
    event["r8_table_hits"] = stn_reprice.law_hits(output_path, base_path, asbuilt=asbuilt_path, tree=root)
    report_path.write_text(json.dumps(event, indent=1) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan")
    ap.add_argument("output")
    ap.add_argument("report")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--east-corridor", action="store_true", help="keep the original station counts and both joins")
    ap.add_argument("--asbuilt", type=Path, help="complete the row against this native as-built manifest")
    ap.add_argument("--sync-input-landings", action="store_true", help="reconcile legacy declarations with the two physical clock inputs")
    ap.add_argument("--bins-dir", help="destination for the remapped sink bins, relative to the private candidate tree")
    args = ap.parse_args()
    if args.sync_input_landings and not args.asbuilt:
        ap.error("--sync-input-landings requires --asbuilt")
    if Path(args.plan).resolve() == Path(args.output).resolve():
        ap.error("choose a private output distinct from the base plan")
    row_args = [args.plan, args.output, args.report, "--repo", args.repo, "--jobs", "1", "--types", "kv3_pv_v7"]
    if args.bins_dir:
        row_args.extend(["--bins-dir", str(Path(args.repo).resolve() / args.bins_dir)])
    write_type = street_rule.CP.write_type
    free_remap = street_rule.free_remap

    def remap(base, candidate, *rest):
        free_remap(base, candidate, *rest)
        keep_interface(base, candidate)

    def write(model, tile, cfg, log):
        route_response_station(model, tile)
        return write_type(model, tile, cfg, log)

    if args.east_corridor:
        street_rule.CP.write_type = write
    street_rule.free_remap = remap
    try:
        rc = rows_kv_pvreseat.main(
            row_args,
            target_fn=east_corridor_targets if args.east_corridor else targets,
            reach=405.0 if args.east_corridor else None,
            added_registers=0 if args.east_corridor else 4,
        )
    finally:
        street_rule.free_remap = free_remap
        street_rule.CP.write_type = write_type
    if rc:
        return rc
    row, = json.loads(Path(args.report).read_text())["rows"]
    if not row["applied"]:
        raise SystemExit(f"kv3_pv_v7 geometry reverted: {row['reason']}")
    if args.asbuilt:
        finish_row(Path(args.plan), Path(args.output), Path(args.report), args.asbuilt,
                   physical_inputs=args.sync_input_landings)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
