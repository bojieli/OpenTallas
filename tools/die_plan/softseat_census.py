#!/usr/bin/env python3
"""softseat_census.py PLAN BOUND_RTL_DIR [--types RE] [--out JSON]  (KV-LANDREACH 11-29, C-PV-SOFTSEAT class + siblings census)

Every first register of a staged leg in the bound RTL -- the out register u_bout_<B> and the first plan station u_ist_<B>_0 of every
bus -- whose .d is driven by a PLAN CELL output (bind net w_<inst>_<pin>) is a soft-cell launch.  The leg is SEATED when the plan
type's relay_sites hold u_<inst>.<pin>* or u_<inst>.* seats (the same rule cutroute_stage --cell-launch uses), else UNSEATED: no
launch point, so no station count can be priced (C-PV-SOFTSEAT).  Unlike cutroute_stage this walks ALL buses, not only cut routes
(the 11-29 22-leg list was the cut-route subset; FABLE-RC-KV-0647 found pv_v1n u_vport_E.fault -> u_ist_o_vport_E_N_f_0 at -1288
outside it).  Read-only.

REACH (with --rt): a soft cell is ONE placement, so its legs fan out from one point.  Each leg's destination seat is the first
station seat (internal_stations conn bus:B regs_um[0]) for u_ist_<B>_0, else the bus target (check._bus_targets) for u_bout_<B>;
the cell's best single site is the L1 median of its destination seats; a leg whose seat lies more than --hop um (405, the CBC hop)
from that median cannot be reached in one cycle by ANY placement of the cell: REACH-FAIL (needs a seat + priced stations, or a
split of the cell's outputs).  Seated legs are measured from their seat instead of the median."""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cutroute_stage as CR  # noqa: E402

FIRST = re.compile(r"ot_dp_st\s*#\(\s*\.W\((\d+)\)\s*\)\s*(u_bout_(\w+?)|u_ist_(\w+?)_0)\s*\((.*?)\);", re.S)


def seat_of(T, tgt, reg, bus):
    """destination seat of a first register: the first station seat of the bus's internal_stations row (u_ist_<bus>_0; also
    for u_bout_<bus> when the plan already carries a row the bind has not emitted yet: plan-ahead), else the out bus target"""
    for r in T.get("internal_stations") or []:
        if r.get("conn") == f"bus:{bus}" and r.get("regs_um"):
            return list(r["regs_um"][0])
    if reg.startswith("u_ist_"):
        return None
    if tgt and bus in tgt:
        return list(tgt[bus][1])
    return None


def median(v):
    v = sorted(v)
    return v[len(v) // 2] if len(v) % 2 else 0.5 * (v[len(v) // 2 - 1] + v[len(v) // 2])


def reach(res, plan, targets, hop=405.0):
    """annotate each leg with dest seat, distance from the cell's site (seat or L1 median of its destinations), REACH-FAIL flag"""
    for tn, legs in res.items():
        T = plan["partition_types"][tn]
        tgt = targets(tn) if targets else {}
        for l in legs:
            l["dest"] = seat_of(T, tgt, l["reg"], l["bus"])
        by = {}
        for l in legs:
            by.setdefault(l["cell"].split(".")[0], []).append(l)
        for inst, ls in by.items():
            pts = [l["dest"] for l in ls if l["dest"]]
            site = [median([p[0] for p in pts]), median([p[1] for p in pts])] if pts else None
            for l in ls:
                at = l["seat"] if l["seated"] else site
                l["cell_site"] = at and [round(at[0], 1), round(at[1], 1)]
                l["dist_um"] = round(abs(at[0] - l["dest"][0]) + abs(at[1] - l["dest"][1]), 1) if (at and l["dest"]) else None
                l["reach_fail"] = l["dist_um"] is not None and l["dist_um"] > hop
    return res


def census(plan, rtl_dir, types=".*"):
    rx = re.compile(types)
    used = {r["type"] for r in plan["partitions"]}
    out = {}
    for tn in sorted(t for t in plan["partition_types"] if t in used and rx.search(t)):
        T = plan["partition_types"][tn]
        f = next((p for p in (Path(rtl_dir) / f"{tn}_part.sv", Path(rtl_dir) / f"{tn}.sv") if p.is_file()), None)
        if f is None:
            continue
        txt = f.read_text()
        drv = CR.drivers(txt)
        rs = T.get("relay_sites") or {}
        legs = []
        for m in FIRST.finditer(txt):
            reg, bus = m.group(2), m.group(3) or m.group(4)
            dm = re.search(r"\.d\((.*?)\)\s*,\s*\.ea", m.group(5), re.S)
            if not dm:
                continue
            for net in sorted(set(re.findall(r"[A-Za-z_]\w*", dm.group(1)))):
                if net not in drv:
                    continue
                inst, pin = drv[net]
                xy, how = CR.cell_site(rs, inst, pin)
                legs.append(dict(reg=reg, bus=bus, bits=int(m.group(1)), cell=f"{inst}.{pin}", seated=xy is not None, seat=xy, how=how))
        if legs:
            out[tn] = legs
    return out


def findings(plan, rtl_dir, hop=405.0, types=".*", max_list=8):
    """PRE ADVISORY lines (C-SOFTCELL-FANOUT-REACH 11-29, report only: 'WARN ADV-SOFTREACH ...', never a FAIL): one line per type
    with REACH-FAIL soft-cell legs (all of them counted, the worst max_list named) and one summary line"""
    import copy
    import schema as S   # noqa: E402  (tools/die_plan on sys.path: plan_gate_pre / this dir)
    import check as C    # noqa: E402
    res = census(plan, rtl_dir, types)
    cache = {}

    def targets(tn):
        if "P" not in cache:
            cache["P"] = S.Plan(copy.deepcopy(plan))
        return C._bus_targets(cache["P"], tn)
    reach(res, plan, targets, hop)
    out, n, nt = [], 0, 0
    for tn, legs in sorted(res.items()):
        bad = sorted((l for l in legs if l.get("reach_fail")), key=lambda l: -l["dist_um"])
        if not bad:
            continue
        n += len(bad); nt += 1
        out.append(f"WARN ADV-SOFTREACH {tn}: {len(bad)} REACH-FAIL soft-cell leg(s) (> {hop:.0f} um from the cell's best single site, "
                   f"{sum(1 for l in bad if not l['seated'])} unseated): "
                   + ", ".join(f"{l['cell']} -> {l['reg']} {l['dist_um']:.0f}um" for l in bad[:max_list])
                   + (f" (+{len(bad) - max_list})" if len(bad) > max_list else ""))
    out.append(f"LIST ADV-SOFTREACH-SUMMARY {n} REACH-FAIL soft-cell leg(s) in {nt} type(s) of {len(res)} with soft-cell launches "
               f"(report only; softseat_census.py; C-SOFTCELL-FANOUT-REACH)")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("plan"); ap.add_argument("rtl_dir")
    ap.add_argument("--types", default=".*"); ap.add_argument("--out")
    ap.add_argument("--rt", help="tools rt (schema/check) for REACH: bus targets of u_bout legs")
    ap.add_argument("--hop", type=float, default=405.0)
    a = ap.parse_args(argv)
    plan = json.loads(Path(a.plan).read_text())
    res = census(plan, a.rtl_dir, a.types)
    targets = None
    if a.rt:
        sys.path.insert(0, str(Path(a.rt) / "tools" / "die_plan"))
        import copy
        import schema as S   # noqa: E402
        import check as C    # noqa: E402
        P = S.Plan(copy.deepcopy(plan))
        targets = lambda tn: C._bus_targets(P, tn)   # noqa: E731
    reach(res, plan, targets, a.hop)
    uns = {tn: [l for l in legs if not l["seated"]] for tn, legs in res.items()}
    uns = {k: v for k, v in uns.items() if v}
    fails = {tn: [l for l in legs if l.get("reach_fail")] for tn, legs in res.items()}
    fails = {k: sorted(v, key=lambda l: -l["dist_um"]) for k, v in fails.items() if v}
    rep = dict(types_with_cell_launch=len(res), cell_legs=sum(map(len, res.values())),
               unseated_types=len(uns), unseated_legs=sum(map(len, uns.values())),
               reach_fail_types=len(fails), reach_fail_legs=sum(map(len, fails.values())), hop_um=a.hop,
               reach_fail=fails, unseated=uns, all=res)
    if a.out:
        Path(a.out).write_text(json.dumps(rep, indent=1))
    print(f"softseat_census: {rep['types_with_cell_launch']} types with soft-cell launches, {rep['cell_legs']} legs, "
          f"UNSEATED {rep['unseated_legs']} legs in {rep['unseated_types']} types")
    print(f"REACH-FAIL (> {a.hop:.0f} um from the cell's best single site): {rep['reach_fail_legs']} legs in {rep['reach_fail_types']} types")
    for tn, legs in sorted(fails.items()):
        print(f"  {tn}: " + ", ".join(f"{l['cell']} -> {l['reg']} {l['dist_um']:.0f}um{'' if l['seated'] else ' (unseated)'}" for l in legs[:8])
              + (f" (+{len(legs) - 8})" if len(legs) > 8 else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
