#!/usr/bin/env python3
"""Data-pin fit of a die plan against the REAL views, no netlist needed.

For every plan port between two placed partitions (Plan.port_pins: bit, layer, track coordinate along the face):
  A  pin missing        the view has no pin `bus[bit]` (or `bus` for a 1-bit port) on that side
  P  position           the view pin's rectangle (die frame, orientation applied) does not contain the plan coordinate along the face
  L  layer              the view pin is not on the plan layer of that bit
  S  size               the LEF SIZE of the view is not the plan outline of the partition type (whole type refused: every pin is
                        then in another frame)
  T  touch              both partitions ABUT on this face (face lines within 1 nm, overlapping along the face) and the src pin and
                        dst pin shapes of the bit do not overlap on the same layer: an OPEN in the die (a gap = routed net: not checked)
usage: datapin_fit.py PLAN.json VIEWDIR OUT.json [--types a,b] [--tol-nm N]
       VIEWDIR/<type>/<anything>.lef (one macro) or VIEWDIR/<type>.lef.
Exit 0 only when no A/P/L/S/T finding exists."""
import argparse
import collections
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import abut_netlist as AN  # noqa: E402
import schema as SC  # noqa: E402

OPP = {"E": "W", "W": "E", "N": "S", "S": "N"}


def view_path(vd, t):
    for p in (f"{vd}/{t}/{t}.lef", f"{vd}/{t}.lef", *sorted(glob.glob(f"{vd}/{t}/*.lef"))):
        if os.path.exists(p):
            return p
    return None


def load_view(path):
    mac = AN.lef_macros(open(path).read())
    if len(mac) != 1:
        raise ValueError(f"{path}: {len(mac)} macros")
    return next(iter(mac.values()))


def pin_name(bus, w, b):
    return f"{bus}[{b}]" if w > 1 else bus


def shapes_die(view, pin, origin_nm, orient):
    p = view["pins"].get(pin)
    if p is None:
        return None
    return [AN.place_rect(r, view["size"], origin_nm, orient) for r in p["shapes"]]


def overlap(a, b):
    return a[0] == b[0] and a[1] <= b[3] and b[1] <= a[3] and a[2] <= b[4] and b[2] <= a[4]


def abuts(plan, pr, tol_nm):
    a, b = pr["src"]["part"], pr["dst"]["part"]
    ra = [round(v * 1000) for v in plan.rect(a)]
    rb = [round(v * 1000) for v in plan.rect(b)]
    f = pr["face"] if pr["src"]["part"] == plan.face_part(pr["id"]) else OPP[pr["face"]]   # face of the src side
    if f == "E":
        return abs(ra[2] - rb[0]) <= tol_nm and ra[1] < rb[3] and rb[1] < ra[3], f
    if f == "W":
        return abs(ra[0] - rb[2]) <= tol_nm and ra[1] < rb[3] and rb[1] < ra[3], f
    if f == "N":
        return abs(ra[3] - rb[1]) <= tol_nm and ra[0] < rb[2] and rb[0] < ra[2], f
    return abs(ra[1] - rb[3]) <= tol_nm and ra[0] < rb[2] and rb[0] < ra[2], f


def run(plan_path, vd, only=None, tol_nm=1, examples=6):
    plan = SC.Plan(SC.load(plan_path), plan_path)
    views, vstat = {}, {}
    need = sorted({plan.parts[p]["type"] for pr in plan.ports.values() for p in (pr["src"]["part"], pr["dst"]["part"])
                   if p != SC.DIE_PART and p in plan.parts})
    if only:
        need = [t for t in need if t in only]
    for t in need:
        path = view_path(vd, t)
        if path is None:
            vstat[t] = dict(view=None, S="no view")
            continue
        v = load_view(path)
        want = tuple(round(x * 1000) for x in plan.types[t]["outline_um"])
        vstat[t] = dict(view=path, size_nm=list(v["size"]), plan_nm=list(want), S=None if tuple(v["size"]) == want else "size")
        views[t] = v
    res = {t: collections.Counter() for t in need}
    ex = {t: collections.defaultdict(list) for t in need}
    for pid, pr in sorted(plan.ports.items()):
        ends = [pr["src"], pr["dst"]]
        if any(e["part"] == SC.DIE_PART or e["part"] not in plan.parts for e in ends):
            continue
        types = [plan.parts[e["part"]]["type"] for e in ends]
        if not any(t in views and not vstat[t]["S"] for t in types):
            continue
        w = SC.port_pins_count(pr)
        pins = {b: (ly, c) for b, ly, c in plan.port_pins(pid)}
        ab, f_src = abuts(plan, pr, tol_nm)
        sh = []
        for side, e, t in zip(("src", "dst"), ends, types):
            f = f_src if side == "src" else OPP[f_src]
            p = plan.parts[e["part"]]
            org = tuple(round(x * 1000) for x in p["origin_um"])
            sh.append((t, f, e, org, p.get("orient", "R0")))
        for b in range(w):
            if b not in pins:
                continue
            ly, c = pins[b]
            got = []
            for t, f, e, org, ori in sh:
                if t not in views or vstat[t]["S"]:
                    got.append(None)
                    continue
                key = (t, "pins")
                nm = pin_name(e["bus"], w, b)
                s = shapes_die(views[t], nm, org, ori)
                if s is None:
                    res[t]["A"] += 1
                    if len(ex[t]["A"]) < examples:
                        ex[t]["A"].append(f"{pid} {nm}")
                    got.append(None)
                    continue
                res[t]["bits"] += 1
                cn = c * 1000
                alongx = f in "NS"
                near = [r for r in s if (r[1] - tol_nm <= cn <= r[3] + tol_nm if alongx else r[2] - tol_nm <= cn <= r[4] + tol_nm)]
                if not near:
                    res[t]["P"] += 1
                    if len(ex[t]["P"]) < examples:
                        r = s[0]
                        ex[t]["P"].append(f"{pid} {nm} plan {c} um {f}, view {(r[1] + r[3]) / 2000 if alongx else (r[2] + r[4]) / 2000} um")
                elif not any(r[0] == ly for r in near):
                    res[t]["L"] += 1
                    if len(ex[t]["L"]) < examples:
                        ex[t]["L"].append(f"{pid} {nm} plan {ly}, view {sorted({r[0] for r in near})}")
                got.append([r for r in near if r[0] == ly] or None)
            if ab and got[0] is not None and got[1] is not None:
                for t in types:
                    res[t]["abut_bits"] += 1
                if not any(overlap(x, y) for x in got[0] for y in got[1]):
                    for t in set(types):
                        res[t]["T"] += 1
                        if len(ex[t]["T"]) < examples:
                            ex[t]["T"].append(f"{pid} {pin_name(ends[0]['bus'], w, b)}({ends[0]['part']}) / {pin_name(ends[1]['bus'], w, b)}({ends[1]['part']})")
            elif not ab:
                for t in types:
                    res[t]["routed_bits"] += 1
    out = {}
    for t in need:
        out[t] = dict(view=vstat[t], counts=dict(res[t]), examples={k: v for k, v in ex[t].items()})
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("views")
    ap.add_argument("out")
    ap.add_argument("--types")
    ap.add_argument("--tol-nm", type=int, default=1)
    a = ap.parse_args(argv)
    out = run(a.plan, a.views, set(a.types.split(",")) if a.types else None, a.tol_nm)
    json.dump(out, open(a.out, "w"), indent=1)
    bad = 0
    print("type bits abut_bits routed_bits A P L T size")
    for t, r in sorted(out.items()):
        c = r["counts"]
        n = sum(c.get(k, 0) for k in "APLT") + (1 if r["view"].get("S") else 0)
        bad += n
        print(t, c.get("bits", 0), c.get("abut_bits", 0), c.get("routed_bits", 0), *(c.get(k, 0) for k in "APLT"), r["view"].get("S") or "ok")
    print("DATAPIN_FIT findings", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
