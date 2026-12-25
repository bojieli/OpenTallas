#!/usr/bin/env python3
"""Channel widening by outline growth on a PRIVATE COPY of a generated kit, for a place + GRT probe only (never sign-off).

cong_stretch_kit.py KIT --cut X --add UM --macros review/macros.tsv
Macros with x origin beyond X move east by UM, the outline (DIE_AREA / CORE_AREA, full-width PDN obstructions) grows by
UM.  Die pins, netlist, clock plan and station seats are not touched, so every pin keeps its abutment position; refused
if the grown (east) face carries pins.  Nothing narrows: cong_monotone.check on the macro rects.
The live change is a plan row (cong_widen_plan.py + the plan owner); this transform only measures what it would buy."""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import monotone  # noqa: E402  (PHYSLOOP/CORE: the one add-only rule)

PLACE = re.compile(r"(place_macro -macro_name \{(.*?)\} -location \{)([\d.]+) ([\d.]+)(\})")


def area(cfg, key):
    m = re.search(r"^export %s = ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)\s*$" % key, cfg, re.M)
    return m, [float(v) for v in m.groups()]


def stretch(kit, cut, add, macros):
    cfg_p, mp_p = os.path.join(kit, "config.mk"), os.path.join(kit, "macro_place.tcl")
    cfg, mp = open(cfg_p).read(), open(mp_p).read()
    _, die = area(cfg, "DIE_AREA")
    W, H = die[2], die[3]
    for line in open(os.path.join(kit, "io.tcl")):
        m = re.search(r"-location \{([\d.]+) ([\d.]+)\}", line)
        if m and float(m.group(1)) > W - 1.0:
            raise SystemExit("REFUSED NEEDS-PLAN-ROW: the east face carries pins")
    size = {}                                    # instance -> [w, h] from the kit's review/macros.tsv
    for line in open(macros).read().splitlines()[1:]:
        f = line.split("\t")
        size[f[0].replace("\\", "")] = [float(f[4]) - float(f[2]), float(f[5]) - float(f[3])]
    old, new = {}, {}

    def one(m):
        name, x, y = m.group(2), float(m.group(3)), float(m.group(4))
        nx = round(x + add, 4) if x > cut else x
        sz = size[name.replace("\\", "")]
        old[name] = {"origin": [x, y], "size": sz}
        new[name] = {"origin": [nx, y], "size": sz}
        return "%s%.4f %s%s" % (m.group(1), nx, m.group(4), m.group(5))

    mp2 = PLACE.sub(one, mp)
    def plan_of(w, rects):
        return {"die": [0.0, 0.0, w, H], "macros": [{"name": n, "bbox": [r["origin"][0], r["origin"][1], r["origin"][0] + r["size"][0],
                                                                        r["origin"][1] + r["size"][1]]} for n, r in rects.items()]}

    viol = monotone.check(plan_of(W, old), plan_of(W + add, new))
    if viol or add <= 0:
        raise SystemExit("REFUSED TAKES-SPACE %s" % viol[:8])
    for key in ("DIE_AREA", "CORE_AREA"):
        m, v = area(cfg, key)
        cfg = cfg[:m.start()] + "export %s = %s %s %.4f %s" % (key, m.group(1), m.group(2), v[2] + add, m.group(4)) + cfg[m.end():]
    open(cfg_p, "w").write(cfg)
    open(mp_p, "w").write(mp2)
    pdn_p = os.path.join(kit, "pdn.tcl")
    pdn, n = re.subn(r"round\(%.4f\*\$dbu\)" % W, "round(%.4f*$dbu)" % (W + add), open(pdn_p).read())
    open(pdn_p, "w").write(pdn)
    moved = sum(1 for k in old if old[k]["origin"] != new[k]["origin"])
    return {"cut_um": cut, "add_um": add, "outline_um": [[W, H], [round(W + add, 4), H]], "macros_moved": moved,
            "macros": len(old), "pdn_edges_grown": n, "monotone_violations": viol}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kit")
    ap.add_argument("--cut", type=float, required=True)
    ap.add_argument("--add", type=float, required=True)
    ap.add_argument("--macros", required=True)
    a = ap.parse_args()
    print(json.dumps(stretch(a.kit, a.cut, a.add, a.macros)))


if __name__ == "__main__":
    main()
