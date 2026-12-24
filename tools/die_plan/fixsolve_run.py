"""FIXSOLVE slice driver: solve one slice, re-run the REAL derive() over capture + pads, list every counted value derive misses.

Generated-output tooling only (QC-START 12-24).  check_slice() is the launch path: tools/die_plan/fixsolve_run.py <SLICE>
with --capture/--counted/--qft (the captured depths, counted_slices.json from mkcounted.py, qc_fabric_transport.py).
bt={}  : the plan follows the built BT_LAT (no btab define, no pin row): BT_LAT is not compared.
"""
import argparse, importlib.util, json, sys, traceback

import fixsolve as F
import fixsolve_view as V


def check_slice(Q, cap, allc, S, bt=None):
    Q.SLICES = [S]
    counted = {"heads": {int(c): v for c, v in allc["heads"].items()}, "regions": {int(r): v for r, v in allc["regions"].items()}}
    sol = F.Solver(Q, V, cap, None)
    sol.bt = bt
    sub = f"dvs_{S}.u_core.u_sub"
    r = sol.solve_slice(S, counted)
    pads, hi = r["pads"], r["hi"]
    params, rec = Q.derive(V.CapView(cap, pads=pads, hi_targets=hi, bt_targets=bt))
    mism = []
    for c, e in counted["heads"].items():
        for p, v in e.items():
            g = params.get(f"{sub}.u_xh{c}", {}).get(p, 0)
            if g != v:
                mism.append(dict(part=f"u_xh{c}", param=p, counted=v, derive=g))
    for rg, e in counted["regions"].items():
        for p, v in e.items():
            g = params.get(f"{sub}.u_r{rg}", {}).get(p)
            if p == "BT_LAT" and bt == {}:
                continue                        # plan follows the built value: no pin row, derive writes nothing
            if p == "NB_PAD" and g is not None and g < v:
                continue                        # built later than die: outside nb_oc move (listed in moves)
            if g != v:
                mism.append(dict(part=f"u_r{rg}", param=p, counted=v, derive=g))
    return dict(ok=not mism and not r["unsolved"], mismatch=mism, unsolved=r["unsolved"], moves=r["moves"], k=r["k"],
                pads={f"{a}|{b}": v for (a, b), v in pads.items()}, hi=hi)


def _load_q(path):
    spec = importlib.util.spec_from_file_location("qcft", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("slice")
    ap.add_argument("--capture", required=True)
    ap.add_argument("--counted", required=True)
    ap.add_argument("--qft", required=True, help="qc_fabric_transport.py (unpatched)")
    ap.add_argument("--out")
    ap.add_argument("--bt-as-planned", action="store_true")
    a = ap.parse_args(argv)
    Q = _load_q(a.qft)
    cap = json.load(open(a.capture))
    allc = json.load(open(a.counted))[a.slice]
    try:
        res = check_slice(Q, cap, allc, a.slice, None if a.bt_as_planned else {})
    except Exception as e:
        res = dict(ok=False, error=f"{type(e).__name__}: {e}", tb=traceback.format_exc()[-600:])
    res["slice"] = a.slice
    json.dump(res, open(a.out or f"slice_{a.slice}.json", "w"), indent=1, default=str)
    print(a.slice, res.get("ok"), res.get("error"), len(res.get("mismatch", [])), len(res.get("unsolved", [])))
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
