#!/usr/bin/env python3
"""tap_reserve_check.py -- no interior pin of a partition type may overlap that type's layer reservation.

Cause (KV hgi v8, 12-22/23): partition_ft_reserve.reservation() obstructs M7 in full-height columns (5.4 um every 10.8 um) for
the tracks the die owns, and gen_phys.io_tcl places the interior die-spine tap / reset pins on M7 at plan positions that lie INSIDE
those columns: 98 of 186 pins of kv3_hgi_v8, each a short with the obstruction at route.  Nothing compared pins with the reservation.

  tap_reserve_check.py PLAN.json [--types A,B] [--clear-um 0] [--tools-root DIR] [--as-routed A,B] [--json OUT]

Run it with the tools of the TREE BEING CHECKED (the same gen_phys / partition_ft_reserve the kit will run): --tools-root DIR puts
DIR (a tools/die_plan folder) first on the import path; the run prints the gen_phys file and its sha256.  Older tools give other
numbers (117 / 115 instead of 125 / 119 on kv3_hgi_v7 / v6).

The pins are the place_pin lines of gen_phys.io_tcl(P, type, []) -- the text the kit writes, so nothing is re-derived here: every
interior kind (die spine tap, reset out, ID strap, bound reset spine, native infrastructure via-field, landing infrastructure pin,
declared digital package signal pad, explicit PHY pad clock; face-bus pins are on the outline and are the die's own).  Each pin box is
-pin_size at -location on its -layer, grown by --clear-um (default 0 = plain overlap), tested against the reservation rectangles of
the SAME layer.  NOT checked: hard-IP bump sites (gen_phys.bump_pin_sites, written at kit time from the kit RTL and the placed macros;
they sit on the macro's own pin shape); the result line says so.

A type without die_ft_bands has no reservation: it gets its own line (NO-RESERVATION), it is not counted clean.  An unknown --types
name, a type that cannot be built, or a plan with no type to check is a FAILURE.  --as-routed A,B: types whose database is already
routed with these pins (reported 'AS-ROUTED', not a failure; they must not move without a re-route).  Exit 0 only when no checked type
overlaps (or is as-routed) and nothing failed."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PIN_RE = re.compile(r"^\s*place_pin\s+-pin_name\s+\{?([^\s}]+)\}?\s+-layer\s+(M\d+)\s+-location\s+\{\s*([-\d.]+)\s+([-\d.]+)\s*\}\s+"
                    r"-pin_size\s+\{\s*([-\d.]+)\s+([-\d.]+)\s*\}(.*)$")
KINDS = (("die spine tap", "tap"), ("reset wavefront out", "reset_out"), ("ID strap", "strap"), ("bound reset spine", "reset_spine"),
         ("native infrastructure via-field", "infra_port"), ("real scalar landing infrastructure pin", "landing"),
         ("declared digital package signal pad", "signal_pad"), ("explicit PHY pad clock", "pad_clock"))
NOT_CHECKED = "hard-IP bump sites (kit time)"


def _mods():
    import schema, gen_phys, partition_ft_reserve
    return schema, gen_phys, partition_ft_reserve


def pins_of(P, tn):
    """[(kind, name, layer, x, y, w, h)] the interior pins gen_phys.io_tcl places in the type frame (face buses excluded)"""
    _, G, _ = _mods()
    out = []
    for ln in G.io_tcl(P, tn, []).splitlines():
        m = PIN_RE.match(ln)
        if not m:
            if ln.lstrip().startswith("place_pin"):
                raise ValueError(f"{tn}: unparsed place_pin line: {ln[:120]}")
            continue
        name, layer, x, y, w, h, rest = m.groups()
        kind = next((k for key, k in KINDS if key in rest), "other")
        out.append((kind, name, layer, float(x), float(y), float(w), float(h)))
    return out


def violations(P, tn, clear_um=0.0):
    """-> (n_pins, [dict], has_reservation): pins of type tn overlapping the reservation of their own layer"""
    _, _, R = _mods()
    res = R.reservation(P, tn)
    if res is None:
        return 0, [], False
    rects = [(z["layer"], z["rect"]) for z in res["rectangles_um"]]
    pins = pins_of(P, tn)
    bad = []
    for kind, name, ln, x, y, w, h in pins:
        for L, q in rects:
            if L != ln:
                continue
            if q[0] < x + w / 2 + clear_um and x - w / 2 - clear_um < q[2] and q[1] < y + h / 2 + clear_um and y - h / 2 - clear_um < q[3]:
                bad.append(dict(type=tn, kind=kind, pin=name, layer=ln, xy=[x, y], size=[w, h], reservation=list(q)))
                break
    return len(pins), bad, True


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--types")
    ap.add_argument("--clear-um", type=float, default=0.0)
    ap.add_argument("--tools-root", help="tools/die_plan folder of the tree being checked (default: this file's folder)")
    ap.add_argument("--as-routed", default="")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(a.tools_root).resolve() if a.tools_root else HERE))
    schema, G, _ = _mods()
    gp = Path(G.__file__).resolve()
    print(f"tools: {gp} sha256 {hashlib.sha256(gp.read_bytes()).hexdigest()[:12]}")
    P = schema.Plan(schema.load(a.plan))
    types = a.types.split(",") if a.types else sorted(P.types)
    as_routed = {t for t in a.as_routed.split(",") if t}
    rep, fail, clean, noresv, routed = {}, 0, 0, 0, 0
    for tn in types:
        if tn not in P.types:
            print(f"FAIL {tn}: not a type of the plan")
            rep[tn] = dict(error="unknown type")
            fail += 1
            continue
        try:
            n, bad, has = violations(P, tn, a.clear_um)
        except Exception as e:                       # a type that cannot be checked is not clean
            print(f"FAIL {tn}: cannot check ({type(e).__name__}: {str(e)[:160]})")
            rep[tn] = dict(error=str(e))
            fail += 1
            continue
        if not has:
            print(f"NO-RESERVATION {tn}: declares no die_ft_bands, nothing to overlap (not counted clean)")
            rep[tn] = dict(reservation=False)
            noresv += 1
            continue
        rep[tn] = dict(reservation=True, pins=n, overlaps=len(bad), rows=bad)
        if bad and tn in as_routed:
            print(f"AS-ROUTED {tn}: {len(bad)} of {n} pins overlap the {bad[0]['layer']} reservation (database routed with them; no change without a re-route)")
            rep[tn]["as_routed"] = True
            routed += 1
        elif bad:
            fail += 1
            print(f"FAIL {tn}: {len(bad)} of {n} pins overlap the {bad[0]['layer']} reservation, first {bad[0]['pin']} ({bad[0]['kind']}) at {bad[0]['xy']} in {bad[0]['reservation']}")
        else:
            clean += 1
    print(f"RESULT {'FAIL' if fail else 'PASS'}: {fail} failing, {clean} clean, {routed} as-routed, {noresv} without reservation, of {len(types)} types; "
          f"not checked: {NOT_CHECKED}")
    if a.json:
        json.dump(dict(plan=a.plan, clear_um=a.clear_um, tools=str(gp), types=rep), open(a.json, "w"), indent=1)
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
