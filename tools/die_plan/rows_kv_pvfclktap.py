#!/usr/bin/env python3
"""rows_kv_pvfclktap.py PLAN_IN PLAN_OUT REPORT [--types RE] [--plan-dir DIR] [--tree DIR] [--limit 300]   (KV-AREA-PVTILE 12-08)

A forwarded-clock output takes the tap nearest its own pin; where no tap stands within --limit this row APPENDS one (tap_reach_fix's
append form: added_taps behind the existing ones, reset consumers frozen, legal site off cores / keepouts / pins).  A type whose
reset tree the new tap would change is left as it was.  Every pin still over the limit is listed with the reason; rc 1 then.
Run before the normalize that re-points the outputs (rebinding types only: it adds block pins)."""
import argparse
import json
import os
import re
import sys
from pathlib import Path


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def far_pins(pins, taps, limit):
    """[(pin name, xy, distance)] of the output pins with no tap within limit; taps = [(name, x, y)]"""
    out = []
    for q in pins:
        d = min(man((x, y), q["xy_um"]) for n, x, y in taps if n != "clk")
        if d > limit + 1e-6:
            out.append((q["name"], list(q["xy_um"]), round(d, 1)))
    return out


def solve(raw, plan_path, tn, limit, RF, TF, rounds=4):
    import copy
    import gen_phys
    import landing_remap as LM
    import schema as S
    t = raw["partition_types"][tn]
    pins = LM.export_pins(t)

    def state():
        P = RF.plan_obj(raw, plan_path)
        RF._reset_caches(P)
        return P, list(gen_phys.die_normal_clock_pins(P, tn))
    P0, taps = state()
    far = far_pins(pins, taps, limit)
    rec = dict(type=tn, outputs=len(pins), over_before=len(far), added=[], changes=[], over=far, status="within limit" if not far else "unchanged")
    if not far:
        return rec
    ck = t["clock"]
    if ck.get("tap_mode") != "density":
        rec["status"] = f"tap_mode {ck.get('tap_mode')!r} not handled"
        return rec
    saved = copy.deepcopy(t)
    sig0 = TF._reset_sig(P0, tn)
    ck.setdefault("added_taps", [])
    export_base = len(S.tap_grid(P0, tn)) - len(ck["added_taps"])
    base = TF.append_base(ck, export_base, True)
    RF._freeze_reset_consumers(P0, tn, t, rec)
    orig_n = len(ck["added_taps"])
    for _ in range(rounds):
        PQ, taps = state()
        far = far_pins(pins, taps, limit)
        if not far:
            break
        grid = [(n, x, y) for n, x, y in taps]
        sinks = [(xy[0], xy[1], 1.0) for _n, xy, _d in far]
        A = dict(grid=grid, sinks=sinks, dist=[d for _n, _xy, d in far])
        new = TF.new_sites(PQ, tn, A, limit, RF)
        if not new:
            break
        TF._append_taps(ck, "density", new, PQ, tn, base)
        err = TF._drop_illegal(raw, plan_path, tn, ck, "density", orig_n, RF, rec, base, export_base)
        if err:
            rec["export_error"] = err
            break
    try:
        PA, taps = state()
        sig1 = TF._reset_sig(PA, tn)
    except Exception as e:  # noqa: BLE001
        raw["partition_types"][tn] = saved
        rec["status"] = "reverted: export fails %s: %s" % (type(e).__name__, str(e)[:160])
        return rec
    if sig0 is not None and sig1 != sig0:
        raw["partition_types"][tn] = saved
        rec["status"] = "reverted: the new taps move the type's reset relays"
        return rec
    rec["added"] = [list(r["xy"]) for r in ck["added_taps"][orig_n:]]
    rec["over"] = far_pins(pins, taps, limit)
    rec["status"] = "added" if rec["added"] else "no legal site within the limit"
    if not rec["added"]:
        raw["partition_types"][tn] = saved
    return rec


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in"), ap.add_argument("plan_out"), ap.add_argument("report")
    ap.add_argument("--types", default=r"^kv3_pv")
    ap.add_argument("--plan-dir", help="directory of the files referenced beside the plan; default: PLAN_IN's")
    ap.add_argument("--tree", default=os.environ.get("OT_REPO_ROOT", "."))
    ap.add_argument("--tools", help="die_plan tools directory (default: this file's directory)")
    ap.add_argument("--limit", type=float, default=300.0)
    a = ap.parse_args(argv)
    if Path(a.plan_in).resolve() == Path(a.plan_out).resolve():
        raise SystemExit("PLAN_OUT must differ from PLAN_IN")
    sys.path.insert(0, str(Path(a.tools or Path(__file__).resolve().parent)))
    sys.path.insert(1, str(Path(__file__).resolve().parent))
    tree = Path(a.tree).resolve()
    here = Path(a.plan_dir or Path(a.plan_in).resolve().parent).resolve()
    if not here.is_dir() or not any((here / n).is_file() for n in ("core_conns.json", "core_conns.json.gz")):
        raise SystemExit(f"PVFCLKTAP: core_conns.json[.gz] missing under {here} (give --plan-dir)")
    plan_path = here / Path(a.plan_in).name          # only its directory resolves references
    raw = json.loads(Path(a.plan_in).read_text())
    os.environ["OT_REPO_ROOT"] = str(tree)
    os.chdir(tree)
    import tap_reach_fix as TF
    import landing_remap as LM
    RF = TF._setup(str(tree))
    rx = re.compile(a.types)
    rep = {}
    for tn in sorted(raw["partition_types"]):
        if rx.search(tn) and LM.export_pins(raw["partition_types"][tn]):
            rep[tn] = solve(raw, plan_path, tn, a.limit, RF, TF)
            if rep[tn]["over_before"]:
                print("PVFCLKTAP", tn, json.dumps({k: v for k, v in rep[tn].items() if k in ("status", "over_before", "added")}),
                      "left", len(rep[tn]["over"]), flush=True)
    left = {n: r["over"] for n, r in rep.items() if r["over"]}
    out, rp = Path(a.plan_out).resolve(), Path(a.report).resolve()
    out.write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    rp.write_text(json.dumps(dict(row="KV-PV-FCLKTAP", limit_um=a.limit, types=rep, left=left), indent=1) + "\n")
    print("PVFCLKTAP types", len(rep), "outputs over before", sum(r["over_before"] for r in rep.values()), "taps added",
          sum(len(r["added"]) for r in rep.values()), "outputs left", sum(len(v) for v in left.values()), flush=True)
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
