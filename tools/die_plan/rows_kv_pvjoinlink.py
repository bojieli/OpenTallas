#!/usr/bin/env python3
"""rows_kv_pvjoinlink.py PLAN_IN PLAN_OUT REPORT [--types T,..] [--plan-dir DIR] [--repo DIR] [--reach 405]
(KV-PV 12-08; owner KV-AREA-PVTILE)

Pair -> join register stages for the side-by-side PV form.  Types: --types, else every kv3_pv* type that stands in the side-by-side
form (a half-group's pairs in two x columns).  For each: the join's per-port relay_depth SINK rows on the piped ports are dropped and the type
joins clock.core_link_pipe, whose module entry puts the SAME depth D on every timed input of ot_qwen_tp8_pv_join_t (ts0..ts3, sf,
join_go), so the join's inputs stay aligned.  bind declares the cycles (bind_core_input_pipe.json); the kit's lp_even.tcl places
the stages.

Static self-check (fails the row): the ranks of every pair -> join leg (ts<k> from pair p<k> of the join's group, sf from the pairs'
fault outputs) are seated as lp_even.tcl seats them (equal fractions of the straight line, pushed to the edge of a macro's 9 um
keepout); no seat may stay inside a keepout and no rank hop may exceed --reach.  Worst case over the corners of both pin groups.
join_go is not driven by a pair: its hop is NOT checked."""
import argparse
import json
import os
import re
import sys
from pathlib import Path

JOIN = "ot_qwen_tp8_pv_join_t"
HALO = 9.0
PORTS = ("ts0", "ts1", "ts2", "ts3", "sf", "join_go")


def side_by_side(t):
    """the side-by-side PV form: the four pairs of some half-group stand in two x columns (stacked form: one)"""
    groups = {}
    for h in t.get("hard_cores") or []:
        m = re.fullmatch(r"pvg(\d+)_p[0-3]", h.get("inst", ""))
        if m:
            groups.setdefault(m.group(1), []).append((h["origin_um"][0], h["outline_um"][0]))
    return any(max(x for x, _ in v) - min(x for x, _ in v) > min(w for _, w in v) for v in groups.values())


def chosen_types(plan, types=None):
    if types:
        return list(types)
    return [n for n, t in plan["partition_types"].items() if n.startswith("kv3_pv") and side_by_side(t)
            and any(JOIN in h.get("module", "") for h in t.get("hard_cores") or [])]


def depth(plan):
    mod = ((plan["clock"].get("core_link_pipe") or {}).get("modules") or {}).get(JOIN) or {}
    if set(mod) < set(PORTS) or len(set(mod.values())) != 1:
        raise ValueError(f"clock.core_link_pipe.modules.{JOIN} must give one depth to {PORTS}: {mod}")
    return next(iter(mod.values()))


def join_row(r, joins):
    """a per-port relay_depth sink row on a piped port of a join (its inst is spelled with one underscore: pv_u_g0_j)"""
    norm = {re.sub(r"_+", "_", j) for j in joins}
    return r.get("side") == "sink" and re.sub(r"_+", "_", r.get("inst", "")) in norm and r.get("port") in PORTS


def apply(plan, types):
    c = plan["clock"]["core_link_pipe"]
    d = depth(plan)
    rep = {}
    for tn in types:
        t = plan["partition_types"][tn]
        joins = [h["inst"] for h in t.get("hard_cores") or [] if JOIN in h.get("module", "")]
        if not joins:
            raise ValueError(f"{tn}: no {JOIN} core")
        rows = t.get("relay_depth") or []
        drop = [r for r in rows if join_row(r, joins)]
        if rows:
            t["relay_depth"] = [r for r in rows if not join_row(r, joins)]
        had = tn not in set(c.get("except") or []) if c.get("all") else tn in set(c.get("types") or [])
        if c.get("all"):
            c["except"] = [x for x in c.get("except") or [] if x != tn]
        elif tn not in c["types"]:
            c["types"].append(tn)
        removed = sum(int(r["D"]) * (r["bits"][1] - r["bits"][0] + 1 if r.get("bits") else 1) for r in drop)
        rep[tn] = dict(D=d, joins=len(joins), was_piped=had, relay_rows_removed=len(drop), relay_flops_removed=removed)
    return plan, rep


def seat(p, boxes):
    """lp_even.tcl lp_put: one pass over the macro keepouts, each moves the point to its nearest edge"""
    x, y = p
    for a, b, c, d in boxes:
        a, b, c, d = a - HALO, b - HALO, c + HALO, d + HALO
        if a < x < c and b < y < d:
            _d, x, y = min((x - a, a, y), (c - x, c, y), (y - b, x, b), (d - y, x, d), key=lambda v: v[0])
    return x, y


def inside(p, boxes):
    return any(a - HALO < p[0] < c + HALO and b - HALO < p[1] < d + HALO for a, b, c, d in boxes)


def leg(a, b, d, boxes):
    """-> (max rank hop, seats pushed, seats left inside a keepout) of a D-stage chain from pin a to pin b"""
    pts, pushed, left = [a], 0, 0
    for j in range(1, d + 1):
        q = (a[0] + (b[0] - a[0]) * j / (d + 1), a[1] + (b[1] - a[1]) * j / (d + 1))
        s = seat(q, boxes)
        pushed += s != q
        left += inside(s, boxes)
        pts.append(s)
    pts.append(b)
    return max(abs(u[0] - v[0]) + abs(u[1] - v[1]) for u, v in zip(pts, pts[1:])), pushed, left


def corners(pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return sorted({(x, y) for x in (min(xs), max(xs)) for y in (min(ys), max(ys))})


def check_type(t, pins, boxes, d, reach):
    """pins(inst) -> {bus: [(x, y)]} in the type frame; boxes = macro boxes of the type"""
    cores = {h["inst"] for h in t.get("hard_cores") or []}
    worst, pushed, left, legs, widths = 0.0, 0, 0, 0, {}
    for h in t.get("hard_cores") or []:
        if JOIN not in h.get("module", ""):
            continue
        j = h["inst"]
        g = re.search(r"_g(\d+)_j$", j).group(1)
        jp = pins(j)
        widths[j] = sum(len(jp.get(p, [])) for p in PORTS)
        for k in range(4):
            pair = f"pvg{g}_p{k}"
            if pair not in cores:
                raise ValueError(f"join {j}: no pair {pair}")
            pp = pins(pair)
            for port, buses in ((f"ts{k}", r"s\d+__ts"), ("sf", r"s\d+__fault")):
                src = [q for b, v in pp.items() if re.fullmatch(buses, b) for q in v]
                dst = jp.get(port) or []
                if not src or not dst:
                    raise ValueError(f"{j}.{port} <- {pair}: no pins ({len(dst)} sink, {len(src)} source)")
                for a in corners(src):
                    for b in corners(dst):
                        hop, p, bad = leg(a, b, d, boxes)
                        worst, pushed, left, legs = max(worst, hop), pushed + p, left + bad, legs + 1
    return dict(max_rank_hop_um=round(worst, 1), corner_legs=legs, seats_pushed_off_keepout=pushed, seats_in_keepout=left,
                flops_added=d * sum(widths.values()), chains=len(PORTS) * len(widths),
                ok=left == 0 and worst <= reach)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in"), ap.add_argument("plan_out"), ap.add_argument("report")
    ap.add_argument("--types")
    ap.add_argument("--plan-dir", help="directory of the files referenced beside the plan (pins files); default: PLAN_IN's")
    ap.add_argument("--repo", default=os.environ.get("OT_REPO_ROOT", "."))
    ap.add_argument("--tools", help="die_plan tools directory (default: this file's directory)")
    ap.add_argument("--reach", type=float, default=405.0)
    a = ap.parse_args(argv)
    if Path(a.plan_in).resolve() == Path(a.plan_out).resolve():
        raise SystemExit("PLAN_OUT must differ from PLAN_IN")
    sys.path.insert(0, str(Path(a.tools or Path(__file__).resolve().parent)))
    sys.path.insert(1, str(Path(__file__).resolve().parent))
    here = Path(a.plan_dir or Path(a.plan_in).resolve().parent).resolve()
    plan = json.loads(Path(a.plan_in).read_text())
    types = chosen_types(plan, a.types.split(",") if a.types else None)
    if not types:
        raise SystemExit("PVJOINLINK: no side-by-side pv type and no --types")
    miss = sorted({h["pins_file"] for n in types for h in plan["partition_types"][n].get("hard_cores") or []
                   if h.get("pins_file") and re.search(rf"{JOIN}|kv3_pv_pair", h.get("module", ""))
                   and not (here / h["pins_file"]).is_file()})
    if miss:
        raise SystemExit(f"PVJOINLINK: pins file(s) missing under {here} (give --plan-dir): {miss}")
    import route_supply as RS
    import rows_kv_pvside as PV
    RS.REF_DIRS[:] = [str(here)]
    die_dir, repo = here.parent, Path(a.repo).resolve()
    plan, rep = apply(plan, types)
    d = depth(plan)
    cache = {}
    for tn in types:
        t = plan["partition_types"][tn]
        H = {h["inst"]: h for h in t["hard_cores"]}

        def pins(inst, H=H):
            h = H[inst]
            key = (h.get("pins_file"), tuple(h["origin_um"]), h.get("orient"))
            if key not in cache:
                by = {}
                for bus, x, y in RS.core_pins(h, die_dir, repo):
                    by.setdefault(bus, []).append((x, y))
                if not by:
                    raise SystemExit(f"PVJOINLINK: {tn} {inst}: no pins read from {h.get('pins_file')}")
                cache[key] = by
            return cache[key]
        rep[tn].update(check_type(t, pins, PV.physical_boxes(t), d, a.reach))
        rep[tn]["flops_net"] = (0 if rep[tn]["was_piped"] else rep[tn]["flops_added"]) - rep[tn]["relay_flops_removed"]
        print("PVJOINLINK", tn, json.dumps(rep[tn]), flush=True)
    bad = [n for n in types if not rep[n]["ok"]]
    Path(a.report).write_text(json.dumps(dict(row="KV-PV-JOINLINK", reach_um=a.reach, join_go_hop="not checked", types=rep, failed=bad),
                                         indent=1) + "\n")
    if bad:
        raise SystemExit(f"PVJOINLINK self-check failed ({len(bad)} types): {bad}")
    Path(a.plan_out).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    print("PVJOINLINK", len(types), "types, D", d, "flops net", sum(rep[n]["flops_net"] for n in types),
          "max rank hop um", max(rep[n]["max_rank_hop_um"] for n in types))
    return 0


if __name__ == "__main__":
    sys.exit(main())
