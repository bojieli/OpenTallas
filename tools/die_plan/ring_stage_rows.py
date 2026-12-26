#!/usr/bin/env python3
"""ring_stage_rows.py PLAN.json [--require TYPE,... | --require-all] : the register stage between the ring stop and the control plane
(ot_s81sl_xrt1 / xrt3, instance u_xr) of a slice type is one set of eight relay_depth rows, all with the same D:

    {"inst": "<..>u_xr", "port": "ci_b",   "side": "source", "D": 1}      control beat, with its direction bits
    {"inst": "<..>u_xr", "port": "ci_dir", "side": "source", "D": 1}
    {"inst": "<..>u_xr", "port": P,        "side": "sink",   "D": 1}      P = dl_ev dl_e dl_wv dl_w dl_vv dl_vb

A beat whose valid, data or direction misses the stage is a wrong beat, not a late one (tools/s81_slice/ring_stage_bench.sh), so a type with
some of the rows is refused.  Refused: a missing port, D other than --depth (default 1), a port on the other side, listed twice, bits that
do not cover the port (the binder ignores bits on a source row: relay_depth_map), rows on two different u_xr instances, and a type that
does not hold a control plane core.  Exit 0 = every type with rows, and every required type, is complete; 1 = findings; 2 = usage."""
import argparse
import json
import re
import sys

WIDTH = {"ci_b": 1076, "ci_dir": 3, "dl_ev": 1, "dl_e": 1075, "dl_wv": 1, "dl_w": 1075, "dl_vv": 1, "dl_vb": 275}
SIDE = {p: "source" if p.startswith("ci_") else "sink" for p in WIDTH}
XR = re.compile(r"(^|[._])u_xr$")


def xr_cores(t):
    return [c.get("inst") for c in t.get("hard_cores") or [] if str(c.get("module", "")).startswith("ot_s81sl_xrt")]


def stage_depth(t, name="type"):
    """cycles the ring stage adds between router and control plane of one plan type: 0 without rows, the common D of a complete set.
    A partial or uneven set has no single depth: ValueError.  For the slice calendar, which must be made for exactly this depth."""
    rows = [r for r in t.get("relay_depth") or [] if r.get("port") in WIDTH]
    if not rows:
        return 0
    d = rows[0].get("D")
    if type(d) is not int or d < 1:
        raise ValueError(f"{name}: ring stage depth {d!r} is not a count of registers")
    bad = check_type(name, t, depth=d)
    if bad:
        raise ValueError("ring stage rows incomplete: " + "; ".join(bad))
    return d


def check_type(name, t, depth=1, required=False):
    rows = [r for r in t.get("relay_depth") or [] if r.get("port") in WIDTH]
    out = []
    if not rows:
        return [f"{name}: no ring stage rows (required)"] if required else []
    if not xr_cores(t):
        out.append(f"{name}: ring stage rows on a type without an ot_s81sl_xrt core")
    insts = sorted({re.sub(r"[^A-Za-z0-9_]", "_", str(r.get("inst"))) for r in rows})
    if len(insts) > 1:
        out.append(f"{name}: rows on {len(insts)} instances {insts}")
    for i in insts:
        if not XR.search(i):
            out.append(f"{name}: {i} is not a u_xr instance")
    for p, w in WIDTH.items():
        mine = [r for r in rows if r["port"] == p]
        if not mine:
            out.append(f"{name}: {p} has no row")
            continue
        for r in mine:
            if r.get("side", "source") != SIDE[p]:
                out.append(f"{name}: {p} is on side {r.get('side', 'source')}, not {SIDE[p]}")
            if r.get("D") != depth:
                out.append(f"{name}: {p} has D {r.get('D')}, not {depth}")
        runs = [tuple(r["bits"]) if r.get("bits") else (0, w - 1) for r in mine]
        cover = [b for lo, hi in runs for b in range(lo, hi + 1)]
        if len(cover) != len(set(cover)):
            out.append(f"{name}: {p} bits listed twice")
        miss = sorted(set(range(w)) - set(cover))
        if miss:
            out.append(f"{name}: {p} misses {len(miss)} of {w} bits, first {miss[0]}")
        if SIDE[p] == "source" and len(mine) > 1:
            out.append(f"{name}: {p} source port listed {len(mine)} times (the binder refuses this)")
    return out


def check_plan(plan, depth=1, require=(), require_all=False):
    types = plan.get("partition_types") or {}
    out = [f"{t}: required type is not in the plan" for t in require if t not in types]
    done = []
    for n, t in types.items():
        out += check_type(n, t, depth, n in require or (require_all and bool(xr_cores(t))))
        if any(r.get("port") in WIDTH for r in t.get("relay_depth") or []):
            done.append(n)
    return out, done


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--depth", type=int, default=1)
    ap.add_argument("--require", default="")
    ap.add_argument("--require-all", action="store_true", help="every type that holds an ot_s81sl_xrt core")
    a = ap.parse_args(argv)
    with open(a.plan) as f:
        plan = json.load(f)
    bad, done = check_plan(plan, a.depth, [x for x in a.require.split(",") if x], a.require_all)
    for b in bad:
        print("RING_STAGE_ROWS " + b)
    print(f"RING_STAGE_ROWS {'FAIL' if bad else 'PASS'}: {len(done)} types with rows, {len(bad)} findings")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
