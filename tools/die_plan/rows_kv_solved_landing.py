"""Rebuild KV origin/FSTART literal copies from the current ring and its solved D chain."""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import schema, reset_tree as rt, clock_landings as cl, origin_raw, hub_repack as hr
from landing_raw_branches import RawBranches
from placement_obstacles import placement_boxes


def derive(plan, path, side, types, *, keep_origin=False):
    previous_policy = hr.OBSTACLE_AWARE
    try:
        hr.OBSTACLE_AWARE = True
        return _derive(plan, path, side, types, keep_origin=keep_origin)
    finally:
        hr.OBSTACLE_AWARE = previous_policy


def _derive(plan, path, side, types, *, keep_origin):
    P = schema.Plan(plan, path)
    summary = {}
    for tn, t in P.types.items():
        if tn not in types:
            continue
        # Plan may clone a type to separate coincident clock pins. Use its
        # geometry for the solve and write the row into the serialized plan.
        ck = plan["partition_types"][tn]["clock"]
        branches = ck["landing_raw_branches"]
        if any(
            any(c != "origin" and not c.startswith("fstart:") for c in br["consumers"])
            for br in branches
        ):
            raise ValueError(f"{tn}: unsupported consumer class")
        root = rt.for_type(P, tn)
        sv = "\n".join(rt.rtl_lines(root))
        nodes = RawBranches.driver_index(sv)
        sites = {r["q"]: r["xy"] for r in rt.start_relays(root)}
        info = side["collector"]["types"][tn]
        taps = cl.ring_taps(plan, tn)
        candidates = {}
        for bus in info["mask"]["inputs"]:
            site = origin_raw.band_reset_site(t, bus, taps, info["bus_geometry"])
            if not site:
                continue
            tap = "rst_n_t" + str(site[0])
            name = tap
            if tap not in nodes:
                gated = re.search(
                    r"ot_dp_rgate\s+\w+\s*\([^;]*?\.d\((\w+)\)[^;]*?\.q\("
                    + tap
                    + r"\)",
                    sv,
                )
                if not gated:
                    continue
                name = "cland_reset_" + bus
                nodes[name] = [(name, dict(d=gated[1], clk="clk", q=name))]
                nodes.modules[name] = ["ot_dp_rrelay"]
            candidates[name] = bus
        endpoints = {br["stages"][-1]["original"] for br in branches}
        if len(endpoints) != 1:
            raise ValueError((tn, endpoints))
        preferred = next(iter(endpoints))
        actual, _ = origin_raw.pick_origin_raw(
            [(q, None) for q in candidates],
            plan_raw=ck.get("landing_origin_raw"), legacy_first=True,
        )
        if keep_origin and actual != preferred:
            raise ValueError(f"{tn}: bound origin {actual} differs from branch terminal {preferred}")
        signature = RawBranches.literal_signature(actual, nodes)
        sphere = hr.Raster(*t["outline_um"], list(placement_boxes(t).values()))
        dist = lambda a, b: sum(abs(x - y) for x, y in zip(a, b))

        def walk(q, n):
            chain = []
            for i in range(n + 1):
                if q not in nodes:
                    return None
                chain.append(q)
                q = RawBranches.driver(None, q, nodes)[1]["d"]
            return chain[::-1]

        feasible = []
        for terminal in candidates:
            if (keep_origin or preferred.startswith("cland_reset_")) and terminal != preferred:
                continue
            if terminal != actual and (signature is None or RawBranches.literal_signature(terminal, nodes) != signature):
                continue
            worst = 0
            for br in branches:
                chain = walk(terminal, len(br["stages"]))
                if not chain or chain[0] not in sites:
                    break
                worst = max(worst, dist(sites[chain[0]], br["stages"][0]["xy_um"]))
            else:
                feasible.append((worst, terminal))
        if not feasible:
            raise ValueError((tn, "no terminal", preferred, len(candidates)))
        shortest, target = min(feasible)
        if not keep_origin:
            ck["landing_origin_raw"] = target
        records = []
        maxhop = 0
        unresolved = []
        for br in branches:
            stages = br["stages"]
            chain = walk(target, len(stages))
            xy = [sites[chain[0]], *[s["xy_um"] for s in stages]]
            hop = max(dist(a, b) for a, b in zip(xy, xy[1:]))
            if hop > 405:
                # Retain final copy and consumer, move only intermediate copies, preserving phase.
                r = hr.route_station(sphere, xy[0], xy[-1], len(stages) - 1, 390)
                if r and len(r["regs"]) == len(stages) - 1:
                    for s, p in zip(stages[:-1], r["regs"]):
                        s["xy_um"] = list(p)
                    xy = [xy[0], *[s["xy_um"] for s in stages]]
                    hop = max(dist(a, b) for a, b in zip(xy, xy[1:]))
                if hop > 405:
                    for n in range(len(stages) + 1, root["depth"] + 2):
                        longer = walk(target, n)
                        if not longer or longer[0] not in sites:
                            continue
                        base_xy = sites[longer[0]]
                        route = hr.route_station(sphere, base_xy, xy[-1], n - 1, 385)
                        if not route or len(route["regs"]) != n - 1:
                            continue
                        coords = [base_xy, *route["regs"], xy[-1]]
                        trial = max(dist(a, b) for a, b in zip(coords, coords[1:]))
                        if trial > 405:
                            continue
                        stages[:] = [
                            {"original": q, "xy_um": list(pt)}
                            for q, pt in zip(longer[1:], coords[1:], strict=True)
                        ]
                        chain = longer
                        hop = trial
                        break
                if hop > 405:
                    unresolved.append((br["name"], round(hop, 3)))
            br["base"] = chain[0]
            for st, q in zip(stages, chain[1:], strict=True):
                st["original"] = q
            maxhop = max(hop, maxhop)
            records.append(len(stages))
        summary[tn] = dict(
            target=target,
            branches=len(records),
            stages=sum(records),
            maxhop=round(maxhop, 3),
            unresolved=unresolved,
        )
        print(tn, summary[tn], flush=True)
    if set(summary) != set(types) or any(r["unresolved"] for r in summary.values()):
        raise ValueError(f"missing types or unresolved literal branch reach: {summary}")
    return summary


def derive_starts(base, raw, path, types):
    """Retain or reselect each previously registered START and local-reset source."""
    import reset_anchor
    import landing_solved_row as solved

    before_plan = schema.Plan(base, path)
    after_plan = schema.Plan(raw, path)
    report = {}
    for tn in types:
        old_clock = before_plan.types[tn].get("clock", {})
        clock = raw["partition_types"][tn].get("clock", {})
        refs = []
        for section in ("landing_reader_start", "landing_writer_start"):
            old_branches = old_clock.get(section, {}).get("branches", {})
            for bus, branch in clock.get(section, {}).get("branches", {}).items():
                old_stages = old_branches.get(bus, {}).get("stages", [])
                for index, (old_stage, stage) in enumerate(
                    zip(old_stages, branch.get("stages", []))
                ):
                    refs.append((section, bus, index, old_stage, stage, "raw_reset"))
        old_local = {r["name"]: r for r in old_clock.get("landing_local_resets", [])}
        for reset in clock.get("landing_local_resets", []):
            refs.append(
                (
                    "landing_local_resets",
                    reset["name"],
                    0,
                    old_local.get(reset["name"], {}),
                    reset,
                    "raw",
                )
            )
        refs = [r for r in refs if r[3].get(r[5], "").startswith("rst_rl_")]
        if not refs:
            continue
        old = rt.for_type(before_plan, tn)
        new = rt.for_type(after_plan, tn)
        old_nodes = solved._index(old)
        new_nodes = solved._index(new)
        excluded = reset_anchor.ported(new)
        report[tn] = []
        for section, bus, index, previous, current, key in refs:
            old_q, q, xy = previous[key], current[key], current["xy_um"]
            node = new_nodes.get(q)
            hop = (
                sum(abs(a - b) for a, b in zip(node["xy"], xy, strict=True))
                if node
                else float("inf")
            )
            if (
                q in excluded
                or hop > 405
                or solved.signature(old, old_nodes, old_q, rt.relay_cell)
                != solved.signature(new, new_nodes, q, rt.relay_cell)
            ):
                hop, q = solved.derive_start(
                    old, new, xy, old_q, excluded, rt.relay_cell, 405
                )
            current[key] = q
            report[tn].append([section, bus, index, old_q, q, round(hop, 3)])
    return report


def derive_selected(raw, plan_path, side, type_pattern, base=None, *, keep_origin=False):
    """Apply the same row after all geometry and tap changes, before the plan is sealed."""
    selected = [t for t in raw["partition_types"] if re.fullmatch(type_pattern, t)]
    if not selected:
        raise ValueError(f"no partition types match {type_pattern!r}")
    starts = derive_starts(base, raw, plan_path, selected) if base is not None else None
    branches = derive(raw, plan_path, side, selected, keep_origin=keep_origin)
    return branches if starts is None else {"starts": starts, "branches": branches}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("report", type=Path)
    parser.add_argument("--sidecar", required=True, type=Path)
    parser.add_argument("--types", required=True, help="full-match expression")
    parser.add_argument(
        "--base", type=Path, help="prior plan supplying the registered START equations"
    )
    parser.add_argument("--keep-origin", action="store_true",
                        help="keep the solved ring origin and reconstruct only its literal branch corridors")
    args = parser.parse_args()
    raw = json.loads(args.plan.read_bytes())
    side = json.loads(args.sidecar.read_bytes())
    if args.out.resolve() == args.plan.resolve():
        parser.error("use a distinct output plan")
    result = derive_selected(
        raw, args.sidecar.parent / "die_plan.json", side, args.types,
        base=json.loads(args.base.read_bytes()) if args.base else None, keep_origin=args.keep_origin,
    )
    args.report.write_text(json.dumps(result, indent=1) + "\n")
    args.out.write_text(json.dumps(raw, indent=1) + "\n")


if __name__ == "__main__":
    main()
