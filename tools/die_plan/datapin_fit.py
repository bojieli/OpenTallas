#!/usr/bin/env python3
"""Data-pin fit of a die plan against the REAL views, no netlist needed.

For every plan port between two placed partitions (Plan.port_pins: bit, layer, track coordinate along the face):
  A  pin missing        the view has no pin `bus[bit]` (or `bus` for a 1-bit port) on that side
  P  position           the view pin's rectangle (die frame, orientation applied) does not contain the plan coordinate along the face
  L  layer              the view pin is not on the plan layer of that bit
  S  size               the LEF SIZE of the view is not the plan outline of the partition type (whole type refused: every pin is
                        then in another frame)
  F  face            the pin is at the right place along the face but does not reach the face line of its partition
  N  no plan pin     a port bit has no plan pin (port width vs Plan.port_pins): counted, not skipped
  T  touch              both partitions ABUT on this face (face lines within 1 nm, overlapping along the face) and the src pin and
                        dst pin shapes of the bit do not overlap on the same layer: an OPEN in the die (a gap = routed net: not checked)
usage: datapin_fit.py PLAN.json VIEWDIR OUT.json [--types a,b] [--tol-nm N]
       VIEWDIR/<type>/<anything>.lef (one macro) or VIEWDIR/<type>.lef.
A, P and L are checked for EVERY port bit (abutting or not: a routed port's pin layer/position is what the die router uses); T only where the faces abut.
A type with 0 checked bits is NOT-CHECKED and fails; a --types name that is not a placed type of the plan is an error.
Exit 0 only when no A/P/L/F/T/N/S finding exists and every type had bits checked."""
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
        unknown = sorted(only - set(need))
        if unknown:
            raise SystemExit(f"datapin_fit: --types names not a placed type of the plan: {unknown[:8]}{' ...' if len(unknown) > 8 else ''}")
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
    byport = {t: collections.Counter() for t in need}   # type -> port id -> P count
    faced = {t: {} for t in need}   # type -> face -> [P count, max distance um of the plan coordinate to the nearest view pin shape]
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
        faceline = []
        for side, e, t in zip(("src", "dst"), ends, types):
            f = f_src if side == "src" else OPP[f_src]
            p = plan.parts[e["part"]]
            org = tuple(round(x * 1000) for x in p["origin_um"])
            sh.append((t, f, e, org, p.get("orient", "R0")))
            faceline.append(round({"E": plan.rect(e["part"])[2], "W": plan.rect(e["part"])[0], "N": plan.rect(e["part"])[3],
                                   "S": plan.rect(e["part"])[1]}[f] * 1000))
        for b in range(w):
            if b not in pins:
                for t in set(types) & set(res):
                    res[t]["N"] += 1
                    if len(ex[t]["N"]) < examples:
                        ex[t]["N"].append(f"{pid} bit {b} has no plan pin (port width {w})")
                continue
            ly, c = pins[b]
            got = []
            for (t, f, e, org, ori), fl in zip(sh, faceline):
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
                    dist = min((r[1] - cn if cn < r[1] else cn - r[3] if cn > r[3] else 0) if alongx else
                               (r[2] - cn if cn < r[2] else cn - r[4] if cn > r[4] else 0) for r in s) / 1000.0
                    fd = faced[t].setdefault(f, [0, 0.0])
                    fd[0] += 1
                    fd[1] = max(fd[1], dist)
                    byport[t][pid] += 1
                    if len(ex[t]["P"]) < examples:
                        r = s[0]
                        ex[t]["P"].append(f"{pid} {nm} plan {c} um {f}, view {(r[1] + r[3]) / 2000 if alongx else (r[2] + r[4]) / 2000} um")
                    got.append(None)
                    continue
                onlayer = [r for r in near if r[0] == ly]
                if not onlayer:
                    res[t]["L"] += 1
                    if len(ex[t]["L"]) < examples:
                        ex[t]["L"].append(f"{pid} {nm} plan {ly}, view {sorted({r[0] for r in near})}")
                    got.append(None)
                    continue
                # F: the face coordinate: the pin must reach the face line of its partition (it is an abutment / routing pin)
                reach = [r for r in onlayer if (r[2] - tol_nm <= fl <= r[4] + tol_nm if alongx else r[1] - tol_nm <= fl <= r[3] + tol_nm)]
                if not reach:
                    res[t]["F"] += 1
                    if len(ex[t]["F"]) < examples:
                        r = onlayer[0]
                        ex[t]["F"].append(f"{pid} {nm} face {f} line {fl / 1000} um, pin spans {(r[2] / 1000, r[4] / 1000) if alongx else (r[1] / 1000, r[3] / 1000)}")
                    got.append(None)
                    continue
                got.append(reach)
            if ab and got[0] is not None and got[1] is not None:
                for t in types:
                    if t in res:
                        res[t]["abut_bits"] += 1
                if not any(overlap(x, y) for x in got[0] for y in got[1]):
                    for t in set(types) & set(res):
                        res[t]["T"] += 1
                        if len(ex[t]["T"]) < examples:
                            ex[t]["T"].append(f"{pid} {pin_name(ends[0]['bus'], w, b)}({ends[0]['part']}) / {pin_name(ends[1]['bus'], w, b)}({ends[1]['part']})")
            elif not ab:
                for t in types:
                    if t in res:
                        res[t]["routed_bits"] += 1
    out = {}
    for t in need:
        out[t] = dict(view=vstat[t], counts=dict(res[t]), p_by_face={f: dict(pins=v[0], max_um=round(v[1], 3)) for f, v in faced[t].items()},
                      p_by_port=dict(byport[t]),
                      examples={k: v for k, v in ex[t].items()})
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
    print("type bits abut_bits routed_bits A P L F T N size")
    for t, r in sorted(out.items()):
        c = r["counts"]
        nc = not c.get("bits") and not r["view"].get("S")      # a type with 0 checked bits is NOT checked, never a pass
        n = sum(c.get(k, 0) for k in "APLFTN") + (1 if r["view"].get("S") else 0) + (1 if nc else 0)
        bad += n
        print(t, c.get("bits", 0), c.get("abut_bits", 0), c.get("routed_bits", 0), *(c.get(k, 0) for k in "APLFTN"), r["view"].get("S") or ("NOT-CHECKED(0 bits)" if nc else "ok"),
              " ".join(f"P:{f}={v['pins']}(max {v['max_um']}um)" for f, v in sorted(r["p_by_face"].items())))
    print("DATAPIN_FIT types with findings", sum(1 for r in out.values() if any(r["counts"].get(k) for k in "APLFTN") or r["view"].get("S") or not r["counts"].get("bits")), "of", len(out), "findings", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
