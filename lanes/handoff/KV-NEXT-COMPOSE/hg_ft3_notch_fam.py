"""KV HG family: widen the west FT3 landing / EX0 notch in every type with the same geometry.

Same move as the probed representative (EX0 +8.64 um in x, core tap with it, added taps cleared
out of the widened EX0 halo).  Pins, buses, ft slots, stations, latency and outline are unchanged.
"""
import json
from pathlib import Path
import sys

sys.path.insert(0, "/srv/opentallas-scratch2/claude/rt/11f6dea6835c/tools/die_plan")
from s81_hi_corridor import added_tap_errors, clear_added_taps  # noqa: E402  stock bind tap rule

EX0 = "astk__u_strip_u_strip_g_ep_p__g_ex_0__u_ex"
DX = 8.64
TYPES = [
    "kv3_hg_v1__r889141819", "kv3_hg_v1__r88f4bfb40", "kv3_hg_v1__r8dffc461a", "kv3_hg_v1p2",
    "kv3_hg_v1p3__r81da466fe", "kv3_hg_v1p3__r838481cd7", "kv3_hg_v1p3__r8c662a835",
    "kv3_hg_v1p4", "kv3_hg_v1p5", "kv3_hg_v1p6", "kv3_hg_v3",
]

source, output, report = map(Path, sys.argv[1:])
plan = json.loads(source.read_text())
out = {}
for name in TYPES:
    tile = plan["partition_types"][name]
    macros = {entry["inst"]: entry for entry in tile["hard_cores"]}
    ex0 = macros[EX0]
    assert tile["outline_um"] == [1278.72, 1520.64], name
    assert ex0["origin_um"] == [73.44, 604.8] and ex0["outline_um"] == [190.08, 112.32], name
    assert macros["cl_ft3_i"]["origin_um"][0] == 8.64 and macros["cl_ft3_i"]["outline_um"] == [43.632, 217.728], name
    assert next(row for row in tile["ft_slots"] if row["name"] == "ft3")["width"] == 1056, name
    x, y = 73.44 + DX, 604.8
    xmax, ymax = x + ex0["outline_um"][0], y + ex0["outline_um"][1]
    for other, macro in macros.items():
        if other == EX0:
            continue
        mx, my = macro["origin_um"]
        width, height = macro["outline_um"]
        assert min(xmax, mx + width) <= max(x, mx) + 1e-8 or min(ymax, my + height) <= max(y, my) + 1e-8, (name, other)
    ex0["origin_um"] = [x, y]
    core_tap = next(tap for tap in tile["clock"]["taps"] if tap["name"] == EX0 + ".ck")
    assert core_tap["xy"] == [168.504, 660.96], name
    core_tap["xy"] = [177.144, 660.96]
    halo = xmax + 8.64
    moved = {core_tap["name"]: [[168.504, 660.96], core_tap["xy"]]}
    for tap in tile["clock"]["added_taps"]:
        tx, ty = tap["xy"]
        if not (xmax - DX <= tx < halo and y - 8.64 < ty < ymax + 8.64):
            continue
        # a tap at the old halo edge moves with the macro; one already further out only clears the new edge
        new = [round(tx + DX, 3), ty] if tx < 275.0 else [281.552, ty]
        assert new[0] >= halo, (name, tap["name"], new)
        moved[tap["name"]] = [tap["xy"], new]
        tap["xy"] = new
    # stock reseat of whatever the bind's tap rule still refuses after the move (spacing to grid / other added taps)
    reseated = clear_added_taps(tile, budgets=plan.get("budgets"))
    for tap_name, ox, oy, nx, ny in reseated:
        moved[tap_name] = [moved.get(tap_name, [[ox, oy]])[0], [nx, ny]]
    assert not added_tap_errors(tile, plan.get("budgets")), name
    assert max(abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in moved.values()) <= 20.0, (name, moved)
    seats = [tuple(tap["xy"]) for tap in tile["clock"]["added_taps"]]
    assert len(seats) == len(set(seats)), name
    out[name] = {"moved_um": moved, "west_notch_um": [21.168, 29.808], "added_cycles": 0, "outline_delta_um": [0, 0], "stock_reseated": reseated}
output.write_text(json.dumps(plan, separators=(",", ":")) + "\n")
report.write_text(json.dumps(out, indent=2) + "\n")
