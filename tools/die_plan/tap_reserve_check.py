#!/usr/bin/env python3
"""tap_reserve_check.py -- no interior tap / reset / strap pin of a partition type may overlap that type's layer reservation.

Cause (KV hgi v8, 12-22/23): partition_ft_reserve.reservation() obstructs M7 in full-height columns (5.4 um every 10.8 um) for
the tracks the die owns, and gen_phys.io_tcl places the interior die-spine tap / reset pins on M7 (0.032 wide) at plan positions that
lie INSIDE those columns: 97 of 185 pins of kv3_hgi_v8, each a short with the obstruction at route.  Nothing compared pins with the
reservation (pin_audit checks position only).

  tap_reserve_check.py PLAN.json [--types A,B] [--json OUT]    (run from the plan's tree: OT_REPO_ROOT / OT_PLAN_ROOT as for gen)

For every type that declares die_ft_bands the check builds the same reservation the kit builds and tests every interior pin of
gen_phys (tap_pins, reset_out_pins, strap_pin_sites, reset_spine_pin_sites) whose layer the reservation covers.  Pin box = pin width x
pin height as io_tcl places it, grown by --clear-um (default 0: plain overlap).  Exit 0 only when no pin overlaps; a type whose
reservation or pins cannot be built is a FAILURE, not a skip.
"""
import argparse
import json
import sys

try:
    from . import schema, gen_phys as G, partition_ft_reserve as R
except ImportError:
    import schema, gen_phys as G, partition_ft_reserve as R


def pins_of(P, tn):
    """[(kind, name, layer, x, y, w, h)] every interior pin io_tcl places in the type frame"""
    top = P.layer_budget["partition_signal_max"]
    out = []
    for n, x, y in G.tap_pins(P, tn):
        out.append(("tap", n, top, x, y, G.LAYER_W.get(top, 0.04), G.tap_pin_height(P, tn, n)))
    for n, x, y in G.reset_out_pins(P, tn):
        out.append(("reset_out", n, top, x, y, G.LAYER_W.get(top, 0.04), 4 * G.PIN_LEN_UM))
    for n, ln, x, y in G.strap_pin_sites(P, tn):
        out.append(("strap", n, ln, x, y, G.LAYER_W.get(ln, 0.04), 4 * G.PIN_LEN_UM))
    for n, ln, x, y in G.reset_spine_pin_sites(P, tn):
        out.append(("reset_spine", n, ln, x, y, G.LAYER_W.get(ln, 0.04), 4 * G.PIN_LEN_UM))
    return out


def violations(P, tn, clear_um=0.0):
    """-> (n_pins, [dict]) pins of type tn overlapping its own layer reservation; (0, []) when it declares none"""
    res = R.reservation(P, tn)
    if res is None:
        return 0, []
    rects = [(z["layer"], z["rect"]) for z in res["rectangles_um"]]
    bad = []
    pins = pins_of(P, tn)
    for kind, name, ln, x, y, w, h in pins:
        for L, q in rects:
            if L != ln:
                continue
            if q[0] < x + w / 2 + clear_um and x - w / 2 - clear_um < q[2] and q[1] < y + h / 2 + clear_um and y - h / 2 - clear_um < q[3]:
                bad.append(dict(type=tn, kind=kind, pin=name, layer=ln, xy=[x, y], size=[w, h], reservation=list(q)))
                break
    return len(pins), bad


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--types")
    ap.add_argument("--clear-um", type=float, default=0.0)
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    P = schema.Plan(schema.load(a.plan))
    types = a.types.split(",") if a.types else sorted(P.types)
    rep, fail = {}, 0
    for tn in types:
        if tn not in P.types:
            print(f"FAIL {tn}: not a type of the plan")
            fail += 1
            continue
        try:
            n, bad = violations(P, tn, a.clear_um)
        except Exception as e:                       # a type that cannot be checked is not clean
            print(f"FAIL {tn}: cannot check ({type(e).__name__}: {str(e)[:160]})")
            rep[tn] = dict(error=str(e))
            fail += 1
            continue
        rep[tn] = dict(pins=n, overlaps=len(bad), rows=bad)
        if bad:
            fail += 1
            print(f"FAIL {tn}: {len(bad)} of {n} pins overlap the {bad[0]['layer']} reservation, first {bad[0]['pin']} at {bad[0]['xy']} in {bad[0]['reservation']}")
    print(f"RESULT {'FAIL' if fail else 'PASS'}: {fail} type(s) of {len(types)}")
    if a.json:
        json.dump(dict(plan=a.plan, clear_um=a.clear_um, types=rep), open(a.json, "w"), indent=1)
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
