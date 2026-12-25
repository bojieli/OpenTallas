#!/usr/bin/env python3
"""check_spine_clock.py PLAN [--reach 405] [--report R.json] [--add-bays PLAN_OUT]   (KV-AREA 12-08)

Every die-top stage flop of reset.spine_relays must have somewhere to get its clock: (a) it stands in a reserved die clock bay of
the block under it, (b) that block has clock taps (it belongs to the die clock domain clock.source), and (c) another clock bay of
a block, free of spine flops, lies within --reach for the leaf clock buffer.  Exit 1 and list the flops otherwise; exit 2 when the
plan declares no stage flop (nothing was checked).  STATIC: it does not show that a die clock tree builder connects them, nor skew."""
import argparse
import collections
import json
import sys
from pathlib import Path


def to_die(types, part, xy):
    w, h = types[part["type"]]["outline_um"]
    x, y = xy
    o = part.get("orient", "R0")
    if o in ("MY", "R180"):
        x = w - x
    if o in ("MX", "R180"):
        y = h - y
    return (part["origin_um"][0] + x, part["origin_um"][1] + y)


def bays(plan):
    """[(x0, y0, x1, y1, part name)] of every die_clock_tree bay in die coordinates"""
    types = plan["partition_types"]
    out = []
    for p in plan["partitions"]:
        for r in (types[p["type"]].get("clock") or {}).get("reserved_sites_um") or []:
            if r.get("kind") != "die_clock_tree":
                continue
            a, b = to_die(types, p, r["rect_um"][:2]), to_die(types, p, r["rect_um"][2:])
            out.append((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]), p["name"]))
    return out


def check(plan, reach=405.0, tol=0.6):
    flops = [(s, i, x, y) for s, d in ((plan.get("reset") or {}).get("spine_relays") or {}).items() for i, _, x, y in d["flops"]]
    types = plan["partition_types"]
    parts = {p["name"]: p for p in plan["partitions"]}
    grid = collections.defaultdict(list)
    for k, b in enumerate(bays(plan)):
        grid[int(b[0] // reach), int(b[1] // reach)].append((k, b))

    def near(x, y):
        cx, cy = int(x // reach), int(y // reach)
        return [e for i in (-1, 0, 1) for j in (-1, 0, 1) for e in grid.get((cx + i, cy + j), [])]
    inbay, used = {}, set()
    for s, i, x, y in flops:
        for k, b in near(x, y):
            if b[0] - tol <= x <= b[2] + tol and b[1] - tol <= y <= b[3] + tol:
                inbay[s, i] = b
                used.add(k)
                break
    clocked = {tn: bool((t.get("clock") or {}).get("added_taps") or (t.get("clock") or {}).get("taps") or (t.get("clock") or {}).get("core_taps"))
               for tn, t in types.items()}
    has_source = bool((plan.get("clock") or {}).get("source"))
    bad = []
    for s, i, x, y in flops:
        why = []
        b = inbay.get((s, i))
        if not b:
            why.append("not in a reserved die clock bay")
        elif not clocked.get(parts[b[4]]["type"]):
            why.append("block %s has no clock taps" % parts[b[4]]["type"])
        if not has_source:
            why.append("plan declares no clock.source")
        if not any(k not in used and abs((c[0] + c[2]) / 2 - x) + abs((c[1] + c[3]) / 2 - y) <= reach for k, c in near(x, y)):
            why.append("no free clock bay within %g um" % reach)
        if why:
            bad.append(dict(signal=s, flop=i, xy_um=[x, y], why=why))
    return dict(flops=len(flops), bad=bad, reasons=dict(collections.Counter(w for r in bad for w in r["why"])))


def add_bays(plan, reach=405.0):
    """the row: add one leaf clock bay (same size as the reserved bays) beside every cluster of flops that has none free within
    reach, inside the block under the flop and off its hard cores.  -> (plan, {type: bays added}, flops still without one)"""
    types = plan["partition_types"]
    parts = plan["partitions"]
    added, stuck = collections.Counter(), []
    for _ in range(len(plan.get("reset", {}).get("spine_relays", {})) * 2000):
        todo = [b for b in check(plan, reach)["bad"] if any(w.startswith("no free clock bay") for w in b["why"]) and b["flop"] not in stuck]
        if not todo:
            break
        done = []
        for bad in todo:
            x, y = bad["xy_um"]
            if any(abs(x - u) + abs(y - v) <= reach - 60 for u, v in done):
                continue
            for p in parts:
                w, h = types[p["type"]]["outline_um"]
                if p["origin_um"][0] <= x <= p["origin_um"][0] + w and p["origin_um"][1] <= y <= p["origin_um"][1] + h:
                    break
            else:
                stuck.append(bad["flop"])
                continue
            t = types[p["type"]]
            lx, ly = x - p["origin_um"][0], y - p["origin_um"][1]
            o = p.get("orient", "R0")
            lx, ly = (w - lx if o in ("MY", "R180") else lx), (h - ly if o in ("MX", "R180") else ly)
            boxes = [(c["origin_um"][0] - 2, c["origin_um"][1] - 2, c["origin_um"][0] + c["outline_um"][0] + 2, c["origin_um"][1] + c["outline_um"][1] + 2)
                     for c in (t.get("hard_cores") or []) + (t.get("contents") or []) if c.get("origin_um") and c.get("outline_um")]
            site = None
            for r in range(12, int(reach) - 60, 6):
                for cx, cy in ((lx + r, ly), (lx - r, ly), (lx, ly + r), (lx, ly - r)):
                    if 2 <= cx <= w - 5 and 2 <= cy <= h - 3 and not any(a < cx + 2.7 and cx < c and b < cy + 1.08 and cy < d for a, b, c, d in boxes):
                        site = (round(cx / 0.054) * 0.054, round(cy / 0.27) * 0.27)
                        break
                if site:
                    break
            if not site:
                stuck.append(bad["flop"])
                continue
            rect = [round(site[0], 3), round(site[1], 3), round(site[0] + 2.7, 3), round(site[1] + 1.08, 3)]
            t.setdefault("clock", {}).setdefault("reserved_sites_um", []).append(dict(
                kind="die_clock_tree", ref="KV-SPINE-CLOCK", rect_um=rect, route_layers="M1-M2", stack_layers="M3-M7", stack_um=[rect]))
            added[p["type"]] += 1
            done.append((x, y))
        if not done:
            break
    return plan, dict(added), stuck


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("plan"), ap.add_argument("--reach", type=float, default=405.0), ap.add_argument("--report")
    ap.add_argument("--add-bays", metavar="PLAN_OUT", help="row: write PLAN_OUT with leaf clock bays added, then check it")
    a = ap.parse_args(argv)
    plan = json.loads(Path(a.plan).read_text())
    if a.add_bays:
        if Path(a.add_bays).resolve() == Path(a.plan).resolve():
            raise SystemExit("PLAN_OUT must differ from PLAN")
        plan, added, _ = add_bays(plan, a.reach)
        Path(a.add_bays).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
        print("SPINE-CLOCK added bays", sum(added.values()), "in", len(added), "types", added)
    r = check(plan, a.reach)
    if a.report:
        Path(a.report).write_text(json.dumps(r, indent=1) + "\n")
    verdict = "NOTHING-TO-CHECK" if not r["flops"] else "FAIL" if r["bad"] else "PASS"
    print("SPINE-CLOCK", verdict, "stage flops", r["flops"], "without a clock site", len(r["bad"]), r["reasons"])
    for x in r["bad"][:10]:
        print("  ", x["signal"], x["flop"], x["xy_um"], "; ".join(x["why"]))
    return {"PASS": 0, "FAIL": 1}.get(verdict, 2)


if __name__ == "__main__":
    sys.exit(main())
