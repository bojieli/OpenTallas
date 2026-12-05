"""Place a half pair and its col3_c on legal X phases with an exact seam gap, in nm."""
import math


def place_pair(half_x, centre_x, half_width, centre_width, gap, orientation,
               half_phases, centre_phases, site_pitch):
    """Return the nearest half origin and its matching centre, respecting both site phases."""
    if orientation not in ("R0", "MY") or gap < 0:
        raise ValueError("expected an R0 or MY wing and a nonnegative gap")
    offset = half_width + gap if orientation == "R0" else -(centre_width + gap)
    ha, hp = half_phases
    ca, cp = centre_phases
    period = math.lcm(hp, cp, site_pitch)
    choices = [x for x in range(half_x - period, half_x + period + 1, site_pitch)
               if x % hp in ha and (x + offset) % cp in ca
               and (x + offset - centre_x) % site_pitch == 0]
    if not choices:
        raise ValueError(f"no common pin and site phase for {orientation} gap {gap} nm")
    x = min(choices, key=lambda v: (abs(v - half_x), v))
    return x, x + offset


def apply(partition, gap_nm, root, tracks):
    """Move col3_c, both halves and their named core clock taps. Preserve the macro lattice origins."""
    import macro_grid_snap as grid

    def x_nm(core):
        return round(1000 * (core["origin_um"][0] + core.get("track_offset_um", [0, 0])[0]))

    def phases(core):
        spec = grid.lef_master(root / core["lef"], core["module"])
        if spec is None:
            raise ValueError(f"missing macro geometry for {core['inst']}")
        return grid.axis_phases(spec, core["orient"], tracks, "x")

    cores = partition["hard_cores"]
    centres = [c for c in cores if c["module"] == "ot_v41_bf_col3_c"]
    if not centres:
        raise ValueError("no col3_c in selected type")
    changes = []
    for centre in centres:
        stem = centre["inst"].rsplit(".", 1)[0]
        halves = [h for h in cores if h["module"] == "ot_v41_bf16_half"
                  and h["inst"].rsplit(".", 1)[0] == stem]
        if len(halves) != 2:
            raise ValueError(f"{stem}: expected two halves")
        first, second = halves
        if (x_nm(first), first["lef"], first["orient"]) != (x_nm(second), second["lef"], second["orient"]):
            raise ValueError(f"{stem}: inconsistent half placements or views")
        if first["orient"] != centre["orient"]:
            raise ValueError(f"{stem}: inconsistent wing orientation")
        x, cx = place_pair(x_nm(first), x_nm(centre), round(1000 * first["outline_um"][0]),
                           round(1000 * centre["outline_um"][0]), gap_nm, centre["orient"],
                           phases(first), phases(centre), round(1000 * grid.SITE_UM))
        for core, dest in [(first, x), (second, x), (centre, cx)]:
            dx = (dest - x_nm(core)) / 1000
            offset = core.setdefault("track_offset_um", [0, 0])
            offset[0] = round(offset[0] + dx, 6)
            for tap in partition["clock"]["taps"]:
                if tap["name"].startswith(core["inst"] + "."):
                    tap["xy"][0] = round(tap["xy"][0] + dx, 6)
            changes.append({"instance": core["inst"], "x_nm": dest, "dx_um": dx})
    return changes


def main():
    import argparse
    import json
    from pathlib import Path
    import macro_grid_snap as grid

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--type", required=True)
    ap.add_argument("--root", type=Path, required=True, help="tree containing the plan's macro LEFs")
    ap.add_argument("--tracks", type=Path, required=True, help="representative kit make_tracks.tcl")
    ap.add_argument("--gap-nm", type=int, required=True)
    args = ap.parse_args()
    with args.plan.open() as stream:
        plan = json.load(stream)
    if plan["die"]["period_ps"] != 833:
        raise ValueError("the column plan requires 833 ps")
    changes = apply(plan["partition_types"][args.type], args.gap_nm, args.root,
                    grid.tracks_for(args.tracks.read_text()))
    with args.out.open("x") as stream:
        json.dump(plan, stream, separators=(",", ":"))
    print(json.dumps(changes, indent=1))


if __name__ == "__main__":
    main()
