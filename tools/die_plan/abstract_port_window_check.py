#!/usr/bin/env python3
"""Die-kit gate: pin band of every port end in the kit abstracts must lie inside the plan window_um (S81-DIEKIT 12-12).

port_geometry_precheck reads the plan only; the die kit places the view LEF unchanged, so a view whose pins sit in
another window than the plan (e.g. slice_station ft slots with in_window != out_window) abuts the neighbour at the
wrong y: touching pins of different bits (abut_netlist AbutMismatch), not a bit-order problem.

    abstract_port_window_check.py --kit KIT --plan PLAN.json [--abut-dir rt/tools/die_plan] [--tol-um 1] --out bad.json
"""
import argparse
import json
import re
import sys


def band_violations(ports, bands, tol_um=1.0):
    """ports: plan ports; bands {(part, bus): (lo_um, hi_um)} along the face (y for E/W, x for N/S).
    -> [(port id, side, part, bus, window, lo, hi, shift_um)] where the band leaves window +- tol (shift = window lo - band lo)."""
    bad = []
    for pr in ports:
        w = pr.get("window_um")
        if not w:
            continue
        for side in ("src", "dst"):
            part, bus = pr[side]["part"], pr[side]["bus"]
            b = bands.get((part, bus))
            if b is None:
                continue
            if b[0] < w[0] - tol_um or b[1] > w[1] + tol_um:
                bad.append((pr["id"], side, part, bus, list(w), b[0], b[1], round(w[0] - b[0], 3)))
    return bad


def inst_bands(AN, inst, macros):
    """{(instance, bus, axis): (lo_um, hi_um)} of the placed pin shapes of every bus; axis y (E/W faces) or x (N/S)."""
    bands = {}
    for n, (m, o, ori) in inst.items():
        mac = macros[m]
        for p, d in mac["pins"].items():
            mm = re.match(r"(.*)\[\d+\]$", p)
            bus = mm.group(1) if mm else p
            for r in d["shapes"]:
                R = AN.place_rect(r, mac["size"], o, ori)
                for ax, a, b in (("y", R[2], R[4]), ("x", R[1], R[3])):
                    lo, hi = bands.get((n, bus, ax), (1e18, -1e18))
                    bands[(n, bus, ax)] = (min(lo, a / 1000), max(hi, b / 1000))
    return bands


def port_violations(AN, inst, macros, ports, tol_um=1.0):
    """plan ports (list of dicts) against the placed abstracts; [] = every port end inside its window."""
    kb = inst_bands(AN, inst, macros)
    bad = []
    for axis, faces in (("y", "EW"), ("x", "NS")):
        bands = {(n, b): v for (n, b, ax), v in kb.items() if ax == axis}
        bad += band_violations([p for p in ports if (p.get("face") or "?") in faces], bands, tol_um)
    return bad


def kit_violations(kit, ports, abut_dir="tools/die_plan", tol_um=1.0):
    sys.path.insert(0, abut_dir)
    import abut_netlist as AN
    _, inst, macros = AN.kit_geometry(kit)
    return port_violations(AN, inst, macros, ports, tol_um)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--kit", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--abut-dir", default="tools/die_plan")
    ap.add_argument("--tol-um", type=float, default=1.0)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    plan = json.load(open(a.plan))
    bad = kit_violations(a.kit, plan["ports"], a.abut_dir, a.tol_um)
    json.dump(bad, open(a.out, "w"))
    print(f"port ends outside window: {len(bad)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
