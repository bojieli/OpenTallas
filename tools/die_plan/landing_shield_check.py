#!/usr/bin/env python3
"""landing_shield_check: every clock / START wire named in the landing shield rule runs across its gap between two grounded wires.

usage: landing_shield_check.py RULE.json SHAPES.json            judge exported shapes
       SHIELD_RULE=RULE.json SHIELD_DB=die.odb SHIELD_OUT=SHAPES.json openroad -no_init -python -exit landing_shield_check.py
                                                                export the shapes from a routed die, then judge them
RULE (opentallas.die_route_rule.*): rule.{width_nm, centre_to_centre_signal_to_shield_nm, shield_net}, nets[] with net, main_layer,
gap_um [lo, hi], lo < hi (block edge to block edge along the wire) and optionally drops_out_when (listed, not judged).
SHAPES: {"dbu_per_um": 1000, "nets": {net: [[layer, x0, y0, x1, y1], ...]}, "near": {net: [[owner net, layer, x0, y0, x1, y1], ...]}},
near = all other metal on the wire's main layer inside the shield distance plus one width.

FAIL, never a warning: a named net is missing; the wire leaves main_layer or has an opening inside the gap, or its
pieces there do not touch each other on main_layer; its width differs; a shield
is missing or has an opening on either side; any other metal between wire and shield.  A rule without nets, or with a gap that is not lo < hi, is an error.
exit: 0 all pass, 1 at least one FAIL, 2 unusable input.  Geometry only: the shield's tie to the supply is the power grid check's matter."""
import json
import os
import sys


def cover(spans, lo, hi):
    """openings [(a, b)] of the union of spans inside [lo, hi]"""
    out, at = [], lo
    for a, b in sorted(spans):
        if a > at:
            out.append((at, min(a, hi)))
        at = max(at, b)
        if at >= hi:
            break
    if at < hi:
        out.append((at, hi))
    return [(a, b) for a, b in out if b > a]


def joined(seg):
    """groups of wire pieces that touch each other on the main layer: a change of track through another layer starts a new group"""
    groups = []
    for s in seg:
        hit = [g for g in groups if any(s[0] <= t[2] and t[0] <= s[2] and s[1] <= t[3] and t[1] <= s[3] for t in g)]
        groups = [g for g in groups if g not in hit] + [[s] + [t for g in hit for t in g]]
    return groups


def judge_net(n, rule, shapes, near, dbu):
    """[text] of the faults of one wire"""
    if not shapes:
        return ["net missing or without metal"]
    ly, v = n["main_layer"], int(n["main_layer"][1:]) % 2 == 1                   # odd layers run vertically
    lo, hi = (round(z * dbu) for z in n["gap_um"])
    w, cc = (round(rule[k] * dbu / 1000) for k in ("width_nm", "centre_to_centre_signal_to_shield_nm"))
    norm = lambda s: (s[0], s[1], s[2], s[3]) if v else (s[1], s[0], s[3], s[2])  # noqa: E731  (across lo, along lo, across hi, along hi)
    seg = [norm(s[1:]) for s in shapes if s[0] == ly]
    seg = [s for s in seg if s[3] > lo and s[1] < hi and s[3] - s[1] > s[2] - s[0]]
    bad = [f"no {ly} wire over {(b - a) / dbu:.3f} um of the gap" for a, b in cover([(s[1], s[3]) for s in seg], lo, hi)[:1]]
    if not bad and not any(not cover([(s[1], s[3]) for s in g], lo, hi) for g in joined(seg)):
        bad.append(f"the {ly} pieces do not touch: the wire changes track or is broken inside the gap")
    oth = [(o, norm(s)) for o, la, *s in near if la == ly]
    for x0, y0, x1, y1 in seg:
        a, b = max(y0, lo), min(y1, hi)
        c = (x0 + x1) / 2
        if abs((x1 - x0) - w) > 1:
            bad.append(f"width {(x1 - x0) / dbu * 1000:.0f} nm")
        for side in (-1, 1):
            sh = [s for o, s in oth if o == rule["shield_net"] and abs((s[0] + s[2]) / 2 - (c + side * cc)) <= 1 and abs(s[2] - s[0] - w) <= 1]
            g = cover([(s[1], s[3]) for s in sh], a, b)
            if g:
                bad.append(f"no shield {'below' if side < 0 else 'above'} over {sum(q - p for p, q in g) / dbu:.3f} um")
            e0, e1 = sorted((c + side * w / 2, c + side * (cc - w / 2)))
            for o, s in oth:
                if s[2] > e0 + 1 and s[0] < e1 - 1 and s[3] > a and s[1] < b and s not in sh:
                    pad = o == rule["shield_net"] and max(s[0] - (c - cc), (c + cc) - s[2]) >= 0 and s[3] - s[1] <= 0.4 * dbu \
                        and min(abs(s[0] - c), abs(s[2] - c)) - w / 2 >= w - 1            # tie pad of the shield itself, one width clear of the wire
                    if not pad:
                        bad.append(f"metal of {o} between wire and shield")
                        break
    return sorted(set(bad))


def judge(rule, shapes):
    out, r = [], rule["rule"]
    if not rule.get("nets"):
        raise ValueError("the rule names no net")
    names = [n["net"] for n in rule["nets"]]
    if len(set(names)) != len(names):
        raise ValueError("the rule names a net twice")
    for n in rule["nets"]:
        g = n["gap_um"]
        if len(g) != 2 or not g[0] < g[1]:
            raise ValueError(f"net {n['net']}: gap_um {g} is not [lo, hi] with lo < hi")
        if n.get("drops_out_when"):
            out.append(f"LIST LANDING-SHIELD {n['net']}: not judged, drops out when {n['drops_out_when']}")
            continue
        b = judge_net(n, r, shapes["nets"].get(n["net"]), shapes["near"].get(n["net"], []), shapes["dbu_per_um"])
        out += [f"FAIL LANDING-SHIELD {n['net']} ({n['seam']}): {x}" for x in b]
    return out


def export(rule, db, dst):
    import odb                                                                 # noqa: PLC0415  (openroad only)
    d = odb.dbDatabase.create()
    odb.read_db(d, db)
    b = d.getChip().getBlock()
    dbu, nets, near = b.getDbUnitsPerMicron(), {}, {}

    def metal(net):
        for sw in net.getSWires():
            for s in sw.getWires():
                if s.isVia():
                    for x in s.getViaBoxes():
                        if x.getTechLayer() and x.getTechLayer().getRoutingLevel():
                            yield [x.getTechLayer().getName(), x.xMin(), x.yMin(), x.xMax(), x.yMax()]
                else:
                    yield [s.getTechLayer().getName(), s.xMin(), s.yMin(), s.xMax(), s.yMax()]
        if net.getWire():
            it, pa, ps = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
            it.begin(net.getWire())
            while it.getNextPath(pa):
                while it.getNextShape(ps):
                    sh = ps.shape
                    if not sh.isVia():
                        yield [sh.getTechLayer().getName(), sh.xMin(), sh.yMin(), sh.xMax(), sh.yMax()]
                        continue
                    v = sh.getTechVia() or sh.getVia()
                    bb = v.getBBox()
                    ox, oy = sh.xMin() - bb.xMin(), sh.yMin() - bb.yMin()
                    for x in v.getBoxes():
                        if x.getTechLayer() and x.getTechLayer().getRoutingLevel():
                            yield [x.getTechLayer().getName(), x.xMin() + ox, x.yMin() + oy, x.xMax() + ox, x.yMax() + oy]
    want = {n["net"]: n for n in rule["nets"]}
    reach = round((rule["rule"]["centre_to_centre_signal_to_shield_nm"] + rule["rule"]["width_nm"]) * dbu / 1000)
    boxes = {}
    for nm, n in want.items():
        net = b.findNet(nm)
        nets[nm] = list(metal(net)) if net else []
        near[nm] = []
        for s in nets[nm]:
            if s[0] == n["main_layer"]:
                boxes.setdefault(s[0], []).append((s[1] - reach, s[2] - reach, s[3] + reach, s[4] + reach, nm))
    for net in b.getNets():
        for ly, *s in metal(net):
            for x0, y0, x1, y1, nm in boxes.get(ly, ()):
                if net.getName() != nm and s[0] < x1 and s[2] > x0 and s[1] < y1 and s[3] > y0:
                    near[nm].append([net.getName(), ly, *s])
    o = {"db": db, "dbu_per_um": dbu, "nets": nets, "near": near}
    with open(dst, "w") as f:
        json.dump(o, f)
    return o


def main(argv):
    if os.environ.get("SHIELD_DB"):
        rule = json.load(open(os.environ["SHIELD_RULE"]))
        shapes = export(rule, os.environ["SHIELD_DB"], os.environ["SHIELD_OUT"])
    elif len(argv) == 2:
        rule, shapes = (json.load(open(p)) for p in argv)
    else:
        print(__doc__)
        return 2
    try:
        x = judge(rule, shapes)
    except (KeyError, ValueError) as e:
        print(f"FAIL LANDING-SHIELD input: {type(e).__name__} {e}")
        return 2
    print("\n".join(x))
    f = {z.split()[2] for z in x if z.startswith("FAIL")}
    k = sum(z.startswith("LIST") for z in x)
    print(f"LANDING-SHIELD {'FAIL' if f else 'PASS'} wires={len(rule['nets'])} judged={len(rule['nets']) - k} failed={len(f)}")
    return 1 if f else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
