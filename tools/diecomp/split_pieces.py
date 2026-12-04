"""Passes for a type split (first customer: LEP0N-EAST-SPLIT-1).  Input = the STOCK type_split.py output (plan +
sidecar), which leaves the two pieces' landing rows RAW_RECOMPOSE_REQUIRED.

  legalise     local reset taps of the pieces: inside the outline, off blockages, distinct from every clock tap
  scoped       compose the landing network on the whole split plan (existing generator), then keep ONLY the two pieces'
               rows; every other type of plan and sidecar stays byte-identical (checked)

    python3 split_pieces.py --plan plan_c.json --sidecar side.json --pieces R,H --tools DIR --out DIR"""
import argparse
import contextlib
import copy
import io
import json
import os
import sys
from pathlib import Path


class SplitPassError(ValueError):
    pass


def canon(v):
    return json.dumps(v, sort_keys=True)


def legalise_taps(plan, pieces, S, RT, plan_path):
    """move a piece's reset.local_taps_um entries that collide with a clock tap / another entry / a blockage to the
    nearest free site on the 2.16-um grid.  -> [dict(type, from, to)]"""
    moved = []
    P = S.Plan(copy.deepcopy(plan), plan_path)
    for tn in pieces:
        t = plan["partition_types"][tn]
        extra = t.get("reset", {}).get("local_taps_um", [])
        if not extra:
            continue
        w, h = t["outline_um"]
        clear = RT.CLEAR_UM
        boxes = RT.blockages(P.types[tn])
        taken = [(a, b) for _, a, b in RT._taps(P, tn)]

        def free(x, y):
            return (clear <= x <= w - clear and clear <= y <= h - clear
                    and RT._free((x, y), boxes, (clear, clear, w - clear, h - clear))
                    and not any(abs(x - a) < 1e-6 and abs(y - b) < 1e-6 for a, b in taken))
        for j, (x, y) in enumerate(extra):
            if not free(x, y):
                new = None
                for k in range(1, 400):
                    d = round(k * 2.16, 6)
                    for dx, dy in ((0, d), (d, 0), (0, -d), (-d, 0), (d, d), (-d, d), (d, -d), (-d, -d)):
                        if free(round(x + dx, 6), round(y + dy, 6)):
                            new = [round(x + dx, 6), round(y + dy, 6)]
                            break
                    if new:
                        break
                if not new:
                    raise SplitPassError(f"{tn}: no legal reset tap site near {[x, y]}")
                moved.append(dict(type=tn, **{"from": [x, y], "to": new}))
                extra[j] = new
                x, y = new
            taken.append((x, y))
    return moved


def legalise_macros(t, tn, gap=4.32, step=2.16, edge=4.32, tap_clear=8.64):
    """remove hard-core overlaps inside a piece: large macros first, each moved the least distance (multiples of
    `step`, which keeps its track phase) to a site `gap` away from every placed core, `edge` inside the outline and
    clear of the clock tap points.  -> [dict(inst, from, to, um)]"""
    w, h = t["outline_um"]
    taps = [tp["xy"] for tp in t.get("clock", {}).get("taps", []) if "xy" in tp]
    placed, moved = [], []

    def free(x, y, mw, mh):
        if x < edge or y < edge or x + mw > w - edge or y + mh > h - edge:
            return False
        if any(x < c + gap and a < x + mw + gap and y < d + gap and b < y + mh + gap for a, b, c, d in placed):
            return False
        return not any(x - tap_clear < px < x + mw + tap_clear and y - tap_clear < py < y + mh + tap_clear
                       for px, py in taps)
    cores = sorted(t.get("hard_cores", []), key=lambda c: (-c["outline_um"][0] * c["outline_um"][1],
                                                           c["origin_um"][1], c["origin_um"][0], c["inst"]))
    reach = int(max(w, h) / step) + 1
    offsets = sorted(((i, j) for i in range(-int(w / step) - 1, int(w / step) + 2) for j in range(-reach, reach + 1)),
                     key=lambda ij: (abs(ij[0]) + abs(ij[1]), abs(ij[1]), ij))
    for c in cores:
        (x, y), (mw, mh) = c["origin_um"], c["outline_um"]
        for i, j in offsets:
            nx, ny = round(x + i * step, 6), round(y + j * step, 6)
            if free(nx, ny, mw, mh):
                break
        else:
            raise SplitPassError(f"{tn}: no legal site for {c['inst']} ({mw} x {mh}) in {w} x {h}")
        if (nx, ny) != (x, y):
            moved.append({"type": tn, "inst": c["inst"], "from": [x, y], "to": [nx, ny], "um": round(abs(nx - x) + abs(ny - y), 3)})
            c["origin_um"] = [nx, ny]
        placed.append((nx, ny, nx + mw, ny + mh))
    return moved


def graft(base_plan, base_side, full_plan, full_side, pieces):
    """-> (plan, sidecar, report): the stock split output with only the pieces' composed rows taken from the full
    compose.  Network edges are the full compose's only where an end touches a piece."""
    plan, side = copy.deepcopy(base_plan), copy.deepcopy(base_side)
    names = {p["name"] for p in plan["partitions"] if p["type"] in pieces}
    extra_types = set(full_plan["partition_types"]) - set(plan["partition_types"])
    if extra_types:
        raise SplitPassError(f"compose cloned types {sorted(extra_types)[:4]}: pieces are not uniform hardware")
    for tn in pieces:
        t, f = plan["partition_types"][tn], full_plan["partition_types"][tn]
        for key in ("buses", "count_straps"):
            if key in f:
                t[key] = copy.deepcopy(f[key])
        for key in ("landing_contract", "edge_clocks"):
            if key in f["clock"]:
                t["clock"][key] = copy.deepcopy(f["clock"][key])
        side["collector"]["types"][tn] = copy.deepcopy(full_side["collector"]["types"][tn])
        side["collector"].setdefault("tree_bus", {})[tn] = full_side["collector"].get("tree_bus", {}).get(tn)
    for pn in names:
        for key in ("parts", "base_type_by_part"):
            if pn in full_side["collector"].get(key, {}):
                side["collector"].setdefault(key, {})[pn] = copy.deepcopy(full_side["collector"][key][pn])
    old = {e["id"]: e for e in plan["clock"]["landing_network"]["edges"]}
    new = {e["id"]: e for e in full_plan["clock"]["landing_network"]["edges"]}
    touches = lambda e: e["src"]["part"] in names or e["dst"]["part"] in names  # noqa: E731
    changed_far = [k for k in set(old) | set(new)
                   if canon(old.get(k)) != canon(new.get(k)) and not touches(old.get(k) or new.get(k))]
    merged = [e for k, e in old.items() if not touches(e)] + [e for e in new.values() if touches(e)]
    plan["clock"]["landing_network"]["edges"] = merged
    side.pop("recompose_required", None)
    others = [t for t in base_plan["partition_types"] if t not in pieces]
    if any(canon(base_plan["partition_types"][t]) != canon(plan["partition_types"][t]) for t in others) or any(
            canon(base_side["collector"]["types"].get(t)) != canon(side["collector"]["types"].get(t)) for t in others):
        raise SplitPassError("a type outside the pieces changed")
    rep = dict(pieces=sorted(pieces), partitions=sorted(names), edges_before=len(old), edges_after=len(merged),
               edges_changed_touching=sum(canon(old.get(k)) != canon(new.get(k)) for k in set(old) | set(new)) - len(changed_far),
               edges_full_compose_would_change_elsewhere=len(changed_far), other_types_identical=len(others))
    return plan, side, rep


def run(plan_path, side_path, pieces, outdir, observer=None, monitor="region", floor=()):
    import clock_landing_plan as LP
    import reset_tree as RT
    import schema as S
    base_plan = json.loads(Path(plan_path).read_text())
    base_side = json.loads(Path(side_path).read_text())
    work = copy.deepcopy(base_plan)
    floored = [m for tn in floor for m in legalise_macros(work["partition_types"][tn], tn)]
    moved = legalise_taps(work, pieces, S, RT, plan_path)
    base_plan = copy.deepcopy(work)
    obs = dict(observer or base_plan["clock"]["landing_network"]["root_observer"])
    part = obs.pop("part")
    LP.clear_generated_landing_infra(work)
    with contextlib.redirect_stdout(io.StringIO()):
        full_plan, full_side = LP.compose(work, copy.deepcopy(base_side), plan_path=str(plan_path), observer_part=part,
                                          observer=obs, monitor=monitor)
    plan, side, rep = graft(base_plan, base_side, full_plan, full_side, pieces)
    rep["reset_taps_moved"] = moved
    rep["macros_moved"] = dict(count=len(floored), max_um=max((m["um"] for m in floored), default=0),
                               total_um=round(sum(m["um"] for m in floored), 1), rows=floored)
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "plan_split.json").write_text(json.dumps(plan, indent=1) + "\n")
    (out / "sidecar_split.json").write_text(json.dumps(side) + "\n")
    (out / "split_report.json").write_text(json.dumps(rep, indent=1) + "\n")
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--sidecar", required=True)
    ap.add_argument("--pieces", required=True)
    ap.add_argument("--tools", required=True, help="tools/die_plan matching the plan")
    ap.add_argument("--out", required=True)
    ap.add_argument("--legalise-macros", default="", help="pieces whose hard cores are re-floored without overlap")
    a = ap.parse_args(argv)
    sys.path[:0] = [a.tools, str(Path(a.tools).parent)]
    try:
        rep = run(a.plan, a.sidecar, a.pieces.split(","), a.out, floor=[x for x in a.legalise_macros.split(",") if x])
        rep["macros_moved"].pop("rows")
        print(json.dumps(rep))
    except SplitPassError as exc:
        print("split_pieces FAIL:", exc)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
