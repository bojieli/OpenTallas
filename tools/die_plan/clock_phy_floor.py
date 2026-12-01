#!/usr/bin/env python3
"""Stale PHY power-domain floor vs die clock sites (DIE-INTEG S81CLK 12-01, opt-in tool: no default flow change).

die_trial.SiteMap forbids die clock cells inside every die.pg.domains rect that carries a PHY net.  A hardened type may
build its PHY supply region much smaller than that rect (phy_pg_macros + phy_pg_clip_um: the PHY macro box + landing
margin); the core-supply strip between the rect's floor and the block's PHY region is then no die clock site, and the
type's clock taps there have no legal driver site within the repeater reach (S81 c085: 68 lk_* tap edges 408..622 um
over the 405 um guard).  The plan key partition_types.<T>.phy_pg_floor_um (HEAD-99, HEAD-DIECLOCK-PHYFLOOR) raises the
region floor; this tool derives it and proves the block kit does not change.

  clock_phy_floor.py row   PLAN OPS.json [--plan-out P] [--types RE]
      per type with phy_pg_macros: floor = the block's PHY region floor, lowered to the type's own PHY clock keep-out
      (clock.keepouts_um) if that starts lower, on the row grid (rounded down).  A die_trial without soft_macro_boxes
      (SiteMap does not forbid SRAMs) caps it instead at the lowest core-supply macro, so that no macro is opened.  A
      row is written only where it raises the domain floor, and only if gen_phys.phy_pg_domains(T) is identical before
      and after (block PG region, macros, blockage unchanged).  Hard cores stay forbidden by SiteMap itself.
  clock_phy_floor.py reach PLAN CTREE.tcl [--reach 405] [--json OUT] [--part RE]
      static precheck, minutes instead of a die clock build: every tap pin of a ctree.tcl (any build of the same
      taps, failed ones included) needs a legal die clock site within --reach (Manhattan).  Exit 1 if one has none.
      Necessary, not sufficient: the tree builder still has to place its drivers there.
"""
import argparse
import json
import math
import os
import re
import sys
from pathlib import Path

# OT_DIE_PLAN_TOOLS: judge with the die_plan tools of a plan's own published tree (SiteMap / block PG of that tree)
sys.path.insert(0, os.environ.get("OT_DIE_PLAN_TOOLS") or str(Path(__file__).resolve().parent))
import schema
import die_trial
import gen_phys

ROW_UM = 0.27


def _box(c):
    (x, y), (w, h) = c["origin_um"], c["outline_um"]
    if c.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
        w, h = h, w
    return x, y, x + w, y + h


def core_supply_macros(t):
    """[(inst, box)] placed blocks of a type that are neither PHY members nor hard cores."""
    listed = set(t.get("phy_pg_macros") or [])
    hard = t.get("hard_cores", []) or []
    out = []
    for c in gen_phys.pg_placed_blocks(t):
        if "origin_um" not in c or "outline_um" not in c or any(c is h for h in hard):
            continue
        ids = {c.get("inst"), gen_phys.content_physical_identity(c)[0]}
        if not ids & listed:
            out.append((gen_phys.content_physical_identity(c)[0], _box(c)))
    return out


def domain_floors(P, tn):
    """type-frame lower edge of every die PHY domain rect over each instance of tn: [(inst, domain, y0)]."""
    out = []
    for n, p in sorted(P.parts.items()):
        if p["type"] != tn:
            continue
        a = P.rect(n)
        for d in P.die.get("pg", {}).get("domains", []) or []:
            b = d["rect_um"]
            r = [max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])]
            if r[0] < r[2] - 1e-6 and r[1] < r[3] - 1e-6:
                u, v = P.to_type(n, r[:2]), P.to_type(n, r[2:])
                out.append((n, d["name"], round(min(u[1], v[1]), 4)))
    return out


def sitemap_forbids_macros():
    return hasattr(die_trial, "soft_macro_boxes")


def derive_floor(P, tn):
    """(floor_um | None, record)."""
    t = P.types[tn]
    doms = domain_floors(P, tn)
    if not doms or not t.get("phy_pg_macros"):
        return None, dict(skip="no die PHY domain or no phy_pg_macros")
    lo = min(y for _, _, y in doms)
    regions = gen_phys.phy_pg_domains(P, tn)
    region_floor = min(r[3][1] for r in regions)
    # only macros inside the strip that is today forbidden (reach above the domain floor, start below the PHY region)
    macros = [(i, b) for i, b in core_supply_macros(t) if b[3] > lo + 1e-6 and b[1] < region_floor - 1e-6]
    guarded = sitemap_forbids_macros()
    keep = [r[1] for r in (t.get("clock") or {}).get("keepouts_um", []) or [] if r[1] > lo]
    y = min([region_floor] + keep + ([] if guarded else [b[1] for _, b in macros]))
    floor = round(math.floor(round(y / ROW_UM, 6)) * ROW_UM, 4)
    rec = dict(domain_floor_um=sorted({d[2] for d in doms}), block_region_floor_um=region_floor, floor_um=floor,
               sitemap_forbids_macros=guarded,
               core_macros={i: list(b) for i, b in macros})
    if floor <= lo + 1e-6:
        rec["skip"] = "floor not above the die domain floor"
        return None, rec
    return floor, rec


def make_row(raw, type_re=None):
    P = schema.Plan(raw)
    ops, recs = [], {}
    for tn in sorted({p["type"] for p in P.parts.values()}):
        if type_re and not re.search(type_re, tn):
            continue
        if P.types[tn].get("phy_pg_floor_um") is not None:
            recs[tn] = dict(skip="plan already sets phy_pg_floor_um")
            continue
        floor, rec = derive_floor(P, tn)
        recs[tn] = rec
        if floor is None:
            continue
        before = json.dumps(gen_phys.phy_pg_domains(P, tn))
        P.types[tn]["phy_pg_floor_um"] = floor
        after = json.dumps(gen_phys.phy_pg_domains(P, tn))
        del P.types[tn]["phy_pg_floor_um"]
        if before != after:
            raise ValueError(f"type {tn}: phy_pg_floor_um {floor} changes the block PHY region {before} -> {after}")
        rec["block_region_unchanged"] = True
        path = "/partition_types/" + tn.replace("~", "~0").replace("/", "~1") + "/phy_pg_floor_um"
        ops.append(dict(op="add", path=path, value=floor))
    return ops, recs


def within_reach(site, q, reach, step=1.08):
    """(distance, point) of a legal site within reach of q (Manhattan), else (None, None).  nearest() first; the
    exhaustive diamond walk only when nearest() fails or answers too far."""
    try:
        p = site.nearest(q)
        d = abs(p[0] - q[0]) + abs(p[1] - q[1])
        if d <= reach:
            return round(d, 3), p
    except ValueError:
        pass
    n = int(reach / step)
    for k in range(n + 1):
        r = k * step
        for i in range(-k, k + 1):
            dx = i * step
            for dy in {r - abs(dx), abs(dx) - r}:
                p = (q[0] + dx, q[1] + dy)
                if 0 <= p[0] <= site.W and 0 <= p[1] <= site.H and site.legal(p):
                    return round(r, 3), p
    return None, None


PIN = re.compile(r"place_pin -pin_name (t_\S+) -layer \S+ -location \{(\S+) (\S+)\}")


def check_reach(site, taps, reach):
    bad, worst = [], 0.0
    for name, q in taps:
        if site.legal(q):
            continue
        d, _ = within_reach(site, q, reach)
        if d is None:
            bad.append(dict(tap=name, xy=list(q), forbidden_by=site.why(q)))
        else:
            worst = max(worst, d)
    return dict(schema="ot_clock_tap_reach_precheck/1", reach_um=reach, taps=len(taps), over_count=len(bad),
                worst_legal_um=worst, verdict="FAIL" if bad or not taps else "PASS", over=bad)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("row")
    r.add_argument("plan"); r.add_argument("ops"); r.add_argument("--plan-out"); r.add_argument("--types")
    c = sub.add_parser("reach")
    c.add_argument("plan"); c.add_argument("ctree"); c.add_argument("--reach", type=float, default=405.0)
    c.add_argument("--json"); c.add_argument("--part")
    a = ap.parse_args(argv)
    raw = json.load(open(a.plan))
    if a.cmd == "row":
        ops, recs = make_row(raw, a.types)
        json.dump(dict(schema="plan_ops.v1", lane="DIE-INTEG-S81CLK", types=sorted(o["path"].split("/")[2] for o in ops),
                       ops=ops, derivation=recs), open(a.ops, "x"), indent=1)
        if a.plan_out:
            for o in ops:
                raw["partition_types"][o["path"].split("/")[2]]["phy_pg_floor_um"] = o["value"]
            json.dump(raw, open(a.plan_out, "x"), indent=1)
        print(f"ROW {len(ops)} ops")
        return 0
    taps = [(m[1], (float(m[2]), float(m[3]))) for m in PIN.finditer(Path(a.ctree).read_text())
            if not a.part or re.search(a.part, m[1])]
    die_trial.CLOCK_BODY_SITES = True       # cell bodies, as the physical (actual-reach) tree build judges sites
    rep = check_reach(die_trial.clock_site(schema.Plan(raw)), taps, a.reach)
    if a.json:
        json.dump(rep, open(a.json, "x"), indent=1)
    print(f"TAP-REACH {rep['verdict']} taps={rep['taps']} over={rep['over_count']} worst_legal={rep['worst_legal_um']}")
    return 0 if rep["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
