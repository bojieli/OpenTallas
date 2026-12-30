#!/usr/bin/env python3
"""pdngen PDN-0006 over-count fix for detailed hard-core views (KV-UNR-PC 12-30).

pdngen's InstanceGrid::checkSetup adds up, per supply pin box, the overlap area of EVERY master obstruction on EVERY layer
above the pin, and calls the pin "blocked" when the sum reaches the pin area.  Overlapping rects and two layers over the
same spot are counted twice, so a long M5 pin under a detailed M6 + M7 view errors with most of it open.

For a view that trips this (and only then): inside the supply pin boxes the first layer above keeps its obstructions as a
disjoint union in the master, and the obstructions of the higher layers move to BLOCK obstructions created on every
instance by pdn_obs_moved.tcl (sourced first by pdn.tcl).  Obstructed area per layer is unchanged, so pdngen straps,
vias, pg_core_links and the router see the same keepouts.  A view with a pin that is really covered (true union = pin) is left untouched, so pdngen still refuses it.

  pdn_obs_overcount.py KIT_DIR        write macros_pdn/ flow copies + pdn_obs_moved.tcl/.json, repoint config.mk, pdn.tcl
"""
import collections
import glob
import hashlib
import json
import os
import re
import sys

S = 10000  # units per um
LAYERS = ["M1", "M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9"]


def area(r):
    return (r[2] - r[0]) * (r[3] - r[1])


def clip(r, p):
    c = (max(r[0], p[0]), max(r[1], p[1]), min(r[2], p[2]), min(r[3], p[3]))
    return c if c[0] < c[2] and c[1] < c[3] else None


def minus(r, p):
    c = clip(r, p)
    if not c:
        return [r]
    out = [(r[0], r[1], r[2], c[1]), (r[0], c[3], r[2], r[3]), (r[0], c[1], c[0], c[3]), (c[2], c[1], r[2], c[3])]
    return [x for x in out if x[0] < x[2] and x[1] < x[3]]


def union(rs):
    """-> disjoint rects covering exactly the union of rs (x slabs, equal y spans merged)."""
    xs = sorted({x for r in rs for x in (r[0], r[2])})
    out, live = [], {}
    for x0, x1 in zip(xs, xs[1:]):
        spans = []
        for y0, y1 in sorted((r[1], r[3]) for r in rs if r[0] <= x0 and r[2] >= x1):
            if spans and y0 <= spans[-1][1]:
                spans[-1][1] = max(spans[-1][1], y1)
            else:
                spans.append([y0, y1])
        now = {(a, b) for a, b in spans}
        for k in [k for k in live if k not in now]:
            out.append((live.pop(k), k[0], x0, k[1]))
        for k in now:
            live.setdefault(k, x0)
    if xs:
        out += [(x, k[0], xs[-1], k[1]) for k, x in live.items()]
    return out


class Unhandled(Exception):
    """a view this tool cannot rewrite faithfully: it is left alone and pdngen judges it"""


def read(text):
    """-> (supply pin rects on their top layer, that layer, line range of OBS body, [(line index, layer, rect)])"""
    lines = text.split("\n")
    pins = collections.defaultdict(list)
    i, pin, supply, layer, obs, inobs, start, end = 0, None, False, None, [], False, None, None
    for i, ln in enumerate(lines):
        t = ln.split()
        if not t:
            continue
        if t[0] == "PIN":
            pin, supply, layer = t[1], False, None
        elif pin and t[0] == "USE" and t[1] in ("POWER", "GROUND"):
            supply = True
        elif pin and t[:2] == ["END", pin]:
            pin = None
        elif t == ["OBS"]:
            inobs, layer, start = True, None, i
        elif inobs and t == ["END"]:
            inobs, end = False, i
        elif t[0] == "LAYER":
            layer = t[1]
            if inobs and t[2:] not in ([";"], []) and layer in LAYERS[5:]:
                raise Unhandled("layer rule on an obstruction: " + ln.strip())
        elif t[0] == "ORIGIN" and [float(t[1]), float(t[2])] != [0.0, 0.0]:
            raise Unhandled("non-zero ORIGIN")
        elif t[0] in ("RECT", "POLYGON") and (inobs or (pin and supply)):
            if t[0] == "POLYGON" or len([x for x in t[1:] if x != ";"]) != 4:
                if inobs and layer in LAYERS[5:]:
                    raise Unhandled("obstruction shape: " + ln.strip())
                continue
            r = tuple(int(round(float(x) * S)) for x in t[1:5])
            if inobs:
                obs.append((i, layer, r))
            else:
                pins[layer].append(r)
    if not pins:
        return [], None, None, []
    top = max(pins, key=LAYERS.index)
    return pins[top], top, (start, end), obs


def near(rects, pins):
    """[[obstructions overlapping pin k]] by (layer, rect)"""
    hit = [[] for _ in pins]
    for _, layer, r in rects:
        for k, p in enumerate(pins):
            if clip(r, p):
                hit[k].append((layer, clip(r, p)))
    return hit


def split(text):
    """-> None when pdngen would accept the view, else (new text, moved [(layer, rect)], report)"""
    try:
        pins, top, span, obs = read(text)
    except Unhandled as e:
        print("PDN_OBS_OVERCOUNT view left alone: %s" % e)
        return None
    if not top:
        return None
    above = [o for o in obs if o[1] in LAYERS and LAYERS.index(o[1]) > LAYERS.index(top)]
    hit = near(above, pins)
    bad = [k for k, p in enumerate(pins) if sum(area(r) for _, r in hit[k]) >= area(p)]
    if not bad:
        return None
    for k, p in enumerate(pins):
        if sum(area(r) for r in union([r for _, r in hit[k]])) >= area(p):
            return None          # really covered: not an over-count, leave the view for pdngen to judge
    first = LAYERS[LAYERS.index(top) + 1]
    replace, moved = {}, []
    for i, layer, r in above:
        parts = [r]
        for p in pins:
            parts = [y for x in parts for y in minus(x, p)]
        if parts != [r]:
            replace[i] = (layer, parts)
    add = collections.defaultdict(list)
    for k in range(len(pins)):
        by = collections.defaultdict(list)
        for layer, r in hit[k]:
            by[layer].append(r)
        for layer, rs in by.items():
            if layer == first:
                add[layer] += union(rs)
            else:
                moved += [(layer, r) for r in union(rs)]

    def fmt(r):
        return "      RECT %s ;" % " ".join("%.4f" % (v / S) for v in r)

    lines = text.split("\n")
    out = []
    for i, ln in enumerate(lines):
        if i == span[1]:
            for layer in sorted(add):
                out.append(f"    LAYER {layer} ;")
                out += [fmt(r) for r in add[layer]]
        if i in replace:
            out += [fmt(r) for r in replace[i][1]]
        else:
            out.append(ln)
    new = "\n".join(out)
    check(text, new, moved, top)
    return new, moved, {"pins": len(pins), "pins_over": len(bad), "moved": len(moved), "kept_layer": first}


def check(old, new, moved, top):
    """obstructed area per layer is unchanged (master + block), and pdngen's sum is below every pin's area"""
    pins, _, _, a = read(old)
    _, _, _, b = read(new)
    up = lambda o: o[1] in LAYERS and LAYERS.index(o[1]) > LAYERS.index(top)
    a, b = [o for o in a if up(o)], [o for o in b if up(o)]

    def outside(obs):
        c = collections.Counter()
        for _, layer, r in obs:
            parts = [r]
            for p in pins:
                parts = [y for x in parts for y in minus(x, p)]
            c.update((layer, x) for x in parts)
        return c

    if outside(a) != outside(b):
        raise SystemExit("coverage changed outside the supply pins")
    ha, hb, hm = near(a, pins), near(b, pins), near([(0, l, r) for l, r in moved], pins)
    for k, p in enumerate(pins):
        for layer in {l for l, _ in ha[k] + hb[k] + hm[k]}:
            ra = [r for l, r in ha[k] if l == layer]
            rb = [r for l, r in hb[k] + hm[k] if l == layer]
            ua, ub, uab = (sum(map(area, union(x))) for x in (ra, rb, ra + rb))
            if not ua == ub == uab:
                raise SystemExit(f"coverage changed on {layer} in pin {k}: {ua} {ub} {uab}")
        if sum(area(r) for _, r in hb[k]) >= area(p):
            raise SystemExit("a pin is still counted as covered")


TCL = """# KV-UNR-PC pdn_obs_overcount.py: obstructions moved out of core masters, recreated on every instance before pdngen
proc ot_obs_moved {master rects} {
  set blk [ord::get_db_block]; set tech [ord::get_db_tech]; set u [$blk getDbUnitsPerMicron]; set n 0
  foreach i [$blk getInsts] {
    if {[[$i getMaster] getName] ne $master} continue
    set tr [$i getTransform]
    foreach {layer x0 y0 x1 y1} $rects {
      odb::Point a [expr {round($x0*$u)}] [expr {round($y0*$u)}]; odb::Point b [expr {round($x1*$u)}] [expr {round($y1*$u)}]
      $tr apply a; $tr apply b
      odb::dbObstruction_create $blk [$tech findLayer $layer] [expr {min([a x],[b x])}] [expr {min([a y],[b y])}] [expr {max([a x],[b x])}] [expr {max([a y],[b y])}]
      a -delete; b -delete; incr n
    }
  }
  puts "OT_OBS_MOVED $master: $n block obstructions"
}
"""


def main(kit):
    """the kit's macros/*.lef stay byte-identical (their sha names the core database for merged DRC and core_build_match);
    a view that trips the check gets a flow copy in macros_pdn/ that config.mk ADDITIONAL_LEFS names instead"""
    pdn, cfg = os.path.join(kit, "pdn.tcl"), os.path.join(kit, "config.mk")
    body, report = TCL, {}
    mk = open(cfg).read()
    for f in sorted(glob.glob(os.path.join(kit, "macros", "*.lef"))):
        name = os.path.basename(f)
        word = r"/work/macros/%s(?![\w.+-])" % re.escape(name)
        if not re.search(word, mk):
            continue
        text = open(f).read()
        got = split(text)
        if not got:
            continue
        new, moved, rep = got
        master = re.search(r"^MACRO\s+(\S+)", text, re.M).group(1)
        rep.update(view=hashlib.sha256(text.encode()).hexdigest(), flow_copy=hashlib.sha256(new.encode()).hexdigest())
        os.makedirs(os.path.join(kit, "macros_pdn"), exist_ok=True)
        with open(os.path.join(kit, "macros_pdn", name), "w") as out:
            out.write(new)
        mk = re.sub(word, "/work/macros_pdn/" + name, mk)
        body += "ot_obs_moved %s {\n%s\n}\n" % (master, "\n".join(
            "%s %s" % (l, " ".join("%.4f" % (v / S) for v in r)) for l, r in moved))
        report[master] = rep
    if not report:
        return
    with open(os.path.join(kit, "pdn_obs_moved.tcl"), "w") as out:
        out.write(body)
    t = open(pdn).read()
    if "pdn_obs_moved.tcl" not in t:
        with open(pdn, "w") as out:
            out.write("source /work/pdn_obs_moved.tcl\n" + t)
    with open(cfg, "w") as out:
        out.write(mk)
    with open(os.path.join(kit, "pdn_obs_moved.json"), "w") as out:
        out.write(json.dumps(report, indent=1))
    print("PDN_OBS_OVERCOUNT " + json.dumps(report))


if __name__ == "__main__":
    main(sys.argv[1])
