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


def under(name, prefix):
    """literal hierarchical membership (never a regex: brackets in instance names are characters, not classes)"""
    return name == prefix or (name.startswith(prefix) and name[len(prefix)] in "./[")


def check_assignment(base_type, pieces, assign):
    """assign = {literal instance prefix: piece type}.  Every hard core of the unsplit type must match exactly one
    prefix, every prefix must match something, and each piece must hold exactly the cores assigned to it.
    pieces = {piece type: its type dict}.  -> {prefix: matched count}"""
    names = [c["inst"] for c in base_type.get("hard_cores", [])]
    count = {p: 0 for p in assign}
    want = {t: set() for t in pieces}
    for n in names:
        hit = [p for p in assign if under(n, p)]
        if len(hit) != 1:
            raise SplitPassError(f"hard core {n} matches {len(hit)} of the assigned prefixes")
        count[hit[0]] += 1
        want[assign[hit[0]]].add(n)
    empty = [p for p, c in count.items() if not c]
    if empty:
        raise SplitPassError(f"assigned prefix matches no hard core: {empty}")
    for tn, t in pieces.items():
        got = {c["inst"] for c in t.get("hard_cores", [])}
        if got != want[tn]:
            raise SplitPassError(f"{tn}: holds {len(got)} hard cores, assignment says {len(want[tn])} "
                                 f"(missing {sorted(want[tn] - got)[:3]}, foreign {sorted(got - want[tn])[:3]})")
    return count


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


def pins_of(plan, tn):
    return plan["partition_types"][tn]["clock"].get("landing_contract", {}).get("pins", [])


def keep_sites(plan, base_plan, pieces):
    """a pin the stock split already carries keeps its physical row (hand relay seats survive the recompose);
    only pins new in this compose take the composed site.  -> count restored"""
    n = 0
    for tn in pieces:
        old = {p["name"]: p for p in pins_of(base_plan, tn)}
        rows = pins_of(plan, tn)
        for k, p in enumerate(rows):
            if p["name"] in old and canon(old[p["name"]]) != canon(p):
                rows[k] = copy.deepcopy(old[p["name"]])
                n += 1
    return n


def seat_relays(plan, existing=()):
    """one origin driving several relay partitions: each further cland_relay__<part> edge gets its own out pin
    cland_rstart_out_<n> (existing form, clock_landings.py), seated on the face that abuts <part>, with <part>'s
    cland_rstart_in directly opposite.  Only abutting pairs are seated; others are left as composed."""
    parts = {p["name"]: p for p in plan["partitions"]}
    size = {n: plan["partition_types"][p["type"]]["outline_um"] for n, p in parts.items()}
    edges = [e for e in plan["clock"]["landing_network"]["edges"] if str(e["id"]).startswith("cland_relay__")]
    used, seated = {}, []
    for e in sorted(edges, key=lambda e: (e["id"] not in existing, e["id"])):   # existing relays keep their pin
        a, b = e["src"]["part"], e["dst"]["part"]
        used.setdefault(a, set())
        if e["src"]["bus"] not in used[a]:
            used[a].add(e["src"]["bus"])
            continue
        (ax, ay), (bx, by) = parts[a]["origin_um"], parts[b]["origin_um"]
        if abs(ay - by) > 1e-3 or parts[a].get("orient", "R0") != "R0" or parts[b].get("orient", "R0") != "R0":
            continue
        if abs(ax + size[a][0] - bx) < 1e-3:
            fa, fb = "E", "W"
        elif abs(bx + size[b][0] - ax) < 1e-3:
            fa, fb = "W", "E"
        else:
            continue
        name = f"cland_rstart_out_{len(used[a])}"
        ta, tb = parts[a]["type"], parts[b]["type"]
        src = next(p for p in pins_of(plan, ta) if p["name"] == "cland_rstart_out")
        dst = next(p for p in pins_of(plan, tb) if p["name"] == "cland_rstart_in")
        y = src["xy_um"][1]
        x = {"E": lambda t: round(plan["partition_types"][t]["outline_um"][0] - 2.656, 6), "W": lambda t: 2.656}
        pins_of(plan, ta).append(dict(copy.deepcopy(src), name=name, xy_um=[x[fa](ta), y]))
        dst["xy_um"] = [x[fb](tb), y]
        e["src"]["bus"] = name
        used[a].add(name)
        seated.append(dict(edge=e["id"], pin=name, y_um=y, faces=[fa, fb]))
    return seated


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
    restored = keep_sites(plan, base_plan, pieces)
    relays = seat_relays(plan, {e["id"] for e in old.values()})
    side.pop("recompose_required", None)
    others = [t for t in base_plan["partition_types"] if t not in pieces]
    if any(canon(base_plan["partition_types"][t]) != canon(plan["partition_types"][t]) for t in others) or any(
            canon(base_side["collector"]["types"].get(t)) != canon(side["collector"]["types"].get(t)) for t in others):
        raise SplitPassError("a type outside the pieces changed")
    rep = dict(pin_sites_kept=restored, relays_seated=relays, pieces=sorted(pieces), partitions=sorted(names), edges_before=len(old), edges_after=len(merged),
               edges_changed_touching=sum(canon(old.get(k)) != canon(new.get(k)) for k in set(old) | set(new)) - len(changed_far),
               edges_full_compose_would_change_elsewhere=len(changed_far), other_types_identical=len(others))
    return plan, side, rep


def run(plan_path, side_path, pieces, outdir, observer=None, monitor="region", floor=(), base=None, assign=None):
    import clock_landing_plan as LP
    import reset_tree as RT
    import schema as S
    base_plan = json.loads(Path(plan_path).read_text())
    base_side = json.loads(Path(side_path).read_text())
    matched = None
    if assign:
        base_type = json.loads(Path(base).read_text())["partition_types"][pieces[0]]
        matched = check_assignment(base_type, {tn: base_plan["partition_types"][tn] for tn in pieces}, assign)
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
    rep["hard_cores_by_prefix"] = matched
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
    ap.add_argument("--base", help="the unsplit plan (for --assign)")
    ap.add_argument("--assign", help="literal prefix=piece,...: checked against the base type's hard cores")
    ap.add_argument("--legalise-macros", default="", help="pieces whose hard cores are re-floored without overlap")
    a = ap.parse_args(argv)
    sys.path[:0] = [a.tools, str(Path(a.tools).parent)]
    try:
        rep = run(a.plan, a.sidecar, a.pieces.split(","), a.out, floor=[x for x in a.legalise_macros.split(",") if x], base=a.base,
                  assign=dict(x.split("=") for x in a.assign.split(",")) if a.assign else None)
        rep["macros_moved"].pop("rows")
        print(json.dumps(rep))
    except SplitPassError as exc:
        print("split_pieces FAIL:", exc)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
