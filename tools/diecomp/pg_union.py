#!/usr/bin/env python3
"""Whole-die PG connectivity by construction (union-find over shapes).  Connectivity only: no IR / EM.

Die straps come from the die kit's psm/pdn.tcl (--pdn-tcl: per-region M8/M9 stripes, authoritative) or from the plan's
die.pg.grid + die.pg.domains.  Block shapes come from each type's abstract LEF: PG pin RECTs per net / layer and the
M8 / M9 OBS (which cut the die straps, as pdngen does).  Contacts: same net, adjacent layers with area overlap (a via),
or same layer touching / overlapping (abutment).  Different-net same-layer overlap = short (reported).
Rects of one block pin are NOT assumed joined inside the block: that is what the die cannot see.

  pg_union.py --plan P.json [--pdn-tcl pdn.tcl] --lef MODULE=path.lef ... | --lef-dir DIR  --out report.json
"""
import argparse, bisect, collections, glob, json, math, os, re, sys

EPS = 1e-4
VIA_MIN = 0.03          # um, smallest overlap side accepted as a via landing
OBS_SPACE = 0.04        # um, strap cut margin around block OBS
MAIN_STRAPS = 50
LONG = 4.32               # a pin shape longer than the M8 strap pitch must cross a same-net strap unless cut / absent
TOP = ("M7", "M8", "M9")   # PG pin layers the die M8/M9 grid can land on; lower-layer rects are block internal


def lef_read(path):
    """-> dict(w, h, pins[(net, layer, rect, pin)], obs{layer: [rect]}) for the first MACRO."""
    out = dict(w=0.0, h=0.0, pins=[], obs=collections.defaultdict(list), module=None)
    pin = use = layer = None
    inobs = False
    with open(path) as f:
        for line in f:
            t = line.split()
            if not t:
                continue
            k = t[0]
            if k == "MACRO":
                if out["module"]:
                    break
                out["module"] = t[1]
            elif k == "SIZE":
                out["w"], out["h"] = float(t[1]), float(t[3])
            elif k == "PIN":
                pin, use = t[1], None
            elif k == "USE":
                use = t[1]
            elif k == "OBS":
                inobs, pin = True, None
            elif k == "LAYER":
                layer = t[1]
            elif k == "END" and len(t) > 1 and t[1] == pin:
                pin = use = None
            elif k in ("RECT", "POLYGON"):
                v = [float(x) for x in t[1:] if x != ";" and re.match(r"^-?[\d.]+$", x)]
                if k == "RECT":
                    v = v[-4:]
                r = (min(v[0::2]), min(v[1::2]), max(v[0::2]), max(v[1::2]))
                if inobs:
                    if layer in ("M7", "M8", "M9"):
                        out["obs"][layer].append(r)
                elif use in ("POWER", "GROUND") and pin:
                    out["pins"].append((pin, layer, r, pin))
    return out


def place(r, ox, oy, w, h, orient):
    x0, y0, x1, y1 = r
    if orient in ("R180", "MY"):
        x0, x1 = w - x1, w - x0
    if orient in ("R180", "MX"):
        y0, y1 = h - y1, h - y0
    if orient not in ("R0", "R180", "MX", "MY"):
        raise ValueError("orient " + orient)
    return (x0 + ox, y0 + oy, x1 + ox, y1 + oy)


def stripes(area, layer, width, pitch, offset, spacing, first, nets):
    """pdngen stripe form: first-net centre at lo+offset, second at +width+spacing, repeat every pitch."""
    x0, y0, x1, y1 = area
    horiz = layer == "M8"
    lo, hi = (y0, y1) if horiz else (x0, x1)
    power, ground = nets
    order = (power, ground) if first == "POWER" else (ground, power)
    k = 0
    while True:
        base = lo + offset + k * pitch
        if base - width / 2 >= hi - EPS:
            break
        for i, net in enumerate(order):
            c = base + i * (width + spacing)
            a, b = c - width / 2, c + width / 2
            if a >= lo - EPS and b <= hi + EPS:
                yield net, layer, ((x0, a, x1, b) if horiz else (a, y0, b, y1))
        k += 1


def straps_from_tcl(path):
    areas, nets, out, cur = {}, {}, [], None
    txt = open(path).read()
    for m in re.finditer(r"dbRegion_create \$b (\S+?)\]\s*\n\s*odb::dbBox_create \$region (.*)", txt):
        v = [float(x) for x in re.findall(r"round\((-?[\d.]+)\*", m.group(2))]
        areas.setdefault(m.group(1), []).append(tuple(v))
    for m in re.finditer(r"set_voltage_domain -name (\S+) .*-power (\S+) -ground (\S+)", txt):
        nets[m.group(1)] = (m.group(2), m.group(3))
    for m in re.finditer(r"^add_pdn_stripe -grid (\S+) -layer (\S+) -width (\S+) -pitch (\S+) -offset (\S+) "
                         r"-spacing (\S+) -starts_with (\S+)", txt, re.M):
        g, layer = m.group(1), m.group(2)
        w, p, o, s = (float(m.group(i)) for i in (3, 4, 5, 6))
        for area in areas[g]:
            for net, lay, r in stripes(area, layer, w, p, o, s, m.group(7), nets[g]):
                out.append((net, lay, r, g))
    return out


def straps_from_plan(plan):
    """plan form: die.pg.grid over the die minus domain rects, each domain its own grid; spacing = pitch/2 - width."""
    die = plan["die"]
    w, h = die["outline_um"]
    pg = die["pg"]
    out = []
    holes = [d["rect_um"] for d in pg.get("domains", [])]
    for g in pg["grid"]:
        for net, lay, r in stripes((0, 0, w, h), g["layer"], g["width_um"], g["pitch_um"], g["offset_um"],
                                   g["pitch_um"] / 2 - g["width_um"], "POWER", tuple(g["nets"])):
            pieces = [r]
            for hx0, hy0, hx1, hy1 in holes:
                new = []
                for x0, y0, x1, y1 in pieces:
                    if x1 <= hx0 or x0 >= hx1 or y1 <= hy0 or y0 >= hy1:
                        new.append((x0, y0, x1, y1))
                    elif lay == "M8":
                        if x0 < hx0: new.append((x0, y0, hx0, y1))
                        if x1 > hx1: new.append((hx1, y0, x1, y1))
                    else:
                        if y0 < hy0: new.append((x0, y0, x1, hy0))
                        if y1 > hy1: new.append((x0, hy1, x1, y1))
                pieces = new
            out += [(net, lay, p, "core") for p in pieces]
    for d in pg.get("domains", []):
        for g in d["grid"]:
            for net, lay, r in stripes(tuple(d["rect_um"]), g["layer"], g["width_um"], g["pitch_um"], g["offset_um"],
                                       g["pitch_um"] / 2 - g["width_um"], "POWER", tuple(g["nets"])):
                out.append((net, lay, r, d["name"]))
    return out


def cut_straps(straps, obs):
    """remove the part of each die strap that a same-layer block OBS covers (+OBS_SPACE)."""
    bins = collections.defaultdict(list)
    B = 50.0
    for lay, r in obs:
        a, b = (r[1], r[3]) if lay == "M8" else (r[0], r[2])
        for k in range(int((a - OBS_SPACE) // B), int((b + OBS_SPACE) // B) + 1):
            bins[(lay, k)].append(r)
    out = []
    ncut = 0
    for net, lay, r, g in straps:
        ax = 1 if lay == "M8" else 0           # cross axis
        al = 1 - ax                            # along axis
        spans = []
        for k in range(int(r[ax] // B), int(r[ax + 2] // B) + 1):
            for o in bins.get((lay, k), ()):
                if o[ax] - OBS_SPACE < r[ax + 2] - EPS and o[ax + 2] + OBS_SPACE > r[ax] + EPS:
                    spans.append((o[al] - OBS_SPACE, o[al + 2] + OBS_SPACE))
        pos, end = r[al], r[al + 2]
        segs = []
        for a, b in sorted(spans):
            if b <= pos or a >= end:
                continue
            ncut += 1
            if a > pos + EPS:
                segs.append((pos, a))
            pos = max(pos, b)
        if end > pos + EPS:
            segs.append((pos, end))
        for a, b in segs:
            out.append((net, lay, (a, r[1], b, r[3]) if lay == "M8" else (r[0], a, r[2], b), g))
    return out, ncut


class UF:
    def __init__(self, n):
        self.p = list(range(n))

    def f(self, a):
        p = self.p
        while p[a] != a:
            p[a] = p[p[a]]
            a = p[a]
        return a

    def u(self, a, b):
        a, b = self.f(a), self.f(b)
        if a != b:
            self.p[b] = a


def grids_from_tcl(path, plan, lefs):
    """what the generated pdn.tcl says about macro contacts: -> (native {inst: nets of its one macro grid},
    explicit {(net, rect rounded)}).  pdngen connects a hard instance only to the nets of the domain its macro grid is
    in (PARTS_BY_REGION: the region holding the centre); explicit rects are pg_regions.PIN_VIAS_TCL contacts."""
    txt = open(path).read()
    areas, nets = {}, {}
    for m in re.finditer(r"dbRegion_create \$b (\S+?)\]\s*\n\s*odb::dbBox_create \$region (.*)", txt):
        areas[m.group(1)] = tuple(float(x) for x in re.findall(r"round\((-?[\d.]+)\*", m.group(2)))
    for m in re.finditer(r"set_voltage_domain -name (\S+) .*-power (\S+) -ground (\S+)", txt):
        nets[m.group(1)] = {m.group(2), m.group(3)}
    skip = re.search(r"^set ot_mixed \{(.*)\}", txt, re.M)
    skip = set(skip.group(1).split()) if skip else set()
    native = {}
    if "define_pdn_grid -name parts_$ot_n" in txt:
        for p in plan["partitions"]:
            lef = lefs.get(plan["partition_types"][p["type"]].get("module")) or lefs.get(p["type"])
            if lef is None:
                continue
            r = place((0, 0, lef["w"], lef["h"]), *p["origin_um"], lef["w"], lef["h"], p.get("orient", "R0"))
            cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
            native[p["name"]] = set()
            if p["name"] in skip:
                continue
            for n, a in areas.items():
                if a[0] <= cx < a[2] and a[1] <= cy < a[3]:
                    native[p["name"]] = nets.get(n, set())
    explicit = set()
    m = re.search(r"set ot_pg_pin_rects \{\n(.*?)\n\}", txt, re.S)
    if m:
        for line in m.group(1).split("\n"):
            v = line.strip().strip("{}").split()
            explicit.add((v[0],) + tuple(round(float(x), 2) for x in v[1:]))
    return native, explicit


def ties_from_tcl(path):
    """the explicit die ties of tools/diecomp/pdn.py: set ot_pg_ties {{net layer x0 y0 x1 y1} ...}
    -> [(net, layer, x0, y0, x1, y1)]."""
    m = re.search(r"set ot_pg_ties \{\n(.*?)\n\}", open(path).read(), re.S)
    out = []
    for line in (m.group(1).split("\n") if m else ()):
        v = line.strip().strip("{}").split()
        if v:
            out.append((v[0], v[1]) + tuple(float(x) for x in v[2:]))
    return out


def load_lefs(lef_dirs, lef_args):
    lefs = {}
    for d in lef_dirs:
        for f in sorted(glob.glob(d + "/*.lef")):
            lf = lef_read(f)
            if lf["module"]:
                lefs[lf["module"]] = dict(lf, path=f)
    for s in lef_args:
        k, f = s.split("=", 1)
        lefs[k] = dict(lef_read(f), path=f)
    return lefs


def run(plan, lefs, straps, abut=True, grids=None):
    native, explicit = grids if grids else ({}, set())
    types = {t: v for t, v in plan["partition_types"].items()}
    obs, pins, local, nolef = [], [], [], collections.Counter()
    for p in plan["partitions"]:
        t = p["type"]
        lef = lefs.get(types[t].get("module")) or lefs.get(t)
        if lef is None:
            nolef[t] += 1
            continue
        ox, oy = p["origin_um"]
        o = p.get("orient", "R0")
        for lay, rs in lef["obs"].items():
            if lay in ("M8", "M9"):
                obs += [(lay, place(r, ox, oy, lef["w"], lef["h"], o)) for r in rs]
        for net, lay, r, _ in lef["pins"]:
            if lay not in TOP:
                continue
            pins.append((net, lay, place(r, ox, oy, lef["w"], lef["h"], o), (p["name"], t)))
            local.append(r)
    stale = {}
    for t, v in types.items():
        lef, o = lefs.get(v.get("module")) or lefs.get(t), v.get("outline_um")
        if lef and o and (abs(lef["w"] - o[0]) > 0.01 or abs(lef["h"] - o[1]) > 0.01):
            stale[t] = dict(lef=[lef["w"], lef["h"]], plan=o)
    straps, ncut = cut_straps(straps, obs)
    S = len(straps)
    uf = UF(S + len(pins))
    # horizontal M8 segments per net, indexed by y
    m8 = collections.defaultdict(lambda: collections.defaultdict(list))
    for i, (net, lay, r, _) in enumerate(straps):
        if lay == "M8":
            m8[net][(r[1], r[3])].append((r[0], r[2], i))
    idx = {}
    for net, rows in m8.items():
        keys = sorted(rows)
        for k in keys:
            rows[k].sort()
        idx[net] = (keys, [k[0] for k in keys], [[s[0] for s in rows[k]] for k in keys], [rows[k] for k in keys],
                    max(k[1] - k[0] for k in keys))

    def m8_hits(net, r, ov):
        """strap ids of M8 net segments overlapping rect r by at least ov in both axes (ov<0: touching counts)."""
        if net not in idx:
            return
        keys, ys, xs, rows, wmax = idx[net]
        j = bisect.bisect_left(ys, r[1] - wmax - EPS)
        while j < len(keys) and ys[j] <= r[3] + EPS:
            y0, y1 = keys[j]
            if min(y1, r[3]) - max(y0, r[1]) >= ov:
                segs = rows[j]
                s = max(0, bisect.bisect_right(xs[j], r[0]) - 1)
                while s < len(segs) and segs[s][0] <= r[2] + EPS:
                    if min(segs[s][1], r[2]) - max(segs[s][0], r[0]) >= ov:
                        yield segs[s][2]
                    s += 1
            j += 1

    # collinear M8 segments of one row touching (across region boundaries)
    for net, rows in m8.items():
        for segs in rows.values():
            for a, b in zip(segs, segs[1:]):
                if abut and b[0] <= a[1] + EPS:
                    uf.u(a[2], b[2])
    # an explicit tie strap (group "tie") joins every same-net same-layer strap it overlaps
    ties = [i for i, s in enumerate(straps) if s[3] == "tie"]
    if ties:
        B = 50.0
        grid = collections.defaultdict(list)
        for i, (net, lay, r, g) in enumerate(straps):
            ax = 0 if lay == "M9" else 1          # bin on the narrow axis
            for k in range(int(r[ax] // B), int(r[ax + 2] // B) + 1):
                grid[(net, lay, k)].append(i)
        for i in ties:
            net, lay, r, _ = straps[i]
            ax = 0 if lay == "M9" else 1
            for k in range(int(r[ax] // B), int(r[ax + 2] // B) + 1):
                for j in grid[(net, lay, k)]:
                    q = straps[j][2]
                    if min(r[2], q[2]) - max(r[0], q[0]) > EPS and min(r[3], q[3]) - max(r[1], q[1]) > EPS:
                        uf.u(i, j)
    # M9 <-> M8 vias; M9 collinear touching
    col = collections.defaultdict(list)
    m9_alive = []
    for i, (net, lay, r, _) in enumerate(straps):
        if lay != "M9":
            continue
        col[(net, r[0], r[2])].append((r[1], r[3], i))
        m9_alive.append(i)
        for j in m8_hits(net, r, VIA_MIN):
            uf.u(i, j)
    for segs in col.values():
        segs.sort()
        for a, b in zip(segs, segs[1:]):
            if abut and b[0] <= a[1] + EPS:
                uf.u(a[2], b[2])
    # block pins
    touched = [False] * len(pins)
    m9x = collections.defaultdict(list)
    for i in m9_alive:
        net, _, r, _ = straps[i]
        m9x[net].append((r[0], r[2], r[1], r[3], i))
    for v in m9x.values():
        v.sort()
    for k, (net, lay, r, _) in enumerate(pins):
        me = S + k
        inst = pins[k][3][0]
        key = (net,) + tuple(round(v, 2) for v in r)
        allowed = inst not in native or net in native[inst] or key in explicit
        if lay in ("M7", "M8") and allowed:
            for j in m8_hits(net, r, VIA_MIN if lay == "M7" else -EPS):
                uf.u(j, me)
                touched[k] = True
        if lay == "M8":
            for x0, x1, y0, y1, i in m9x.get(net, ()):
                if min(x1, r[2]) - max(x0, r[0]) >= VIA_MIN and min(y1, r[3]) - max(y0, r[1]) >= VIA_MIN:
                    uf.u(i, me)
                    touched[k] = True
    via_ok = list(touched)       # a die via onto this pin rect (before abutment)
    # abutment of block pin shapes on one layer + different-net shorts
    shorts = []
    nshort = collections.Counter()
    bylay = collections.defaultdict(list)
    for k, (net, lay, r, inst) in enumerate(pins):
        bylay[lay].append((r[0], r[2], r[1], r[3], k))
    for lay, v in bylay.items():
        v.sort()
        active = []
        for x0, x1, y0, y1, k in v:
            active = [a for a in active if a[0] >= x0 - EPS]
            for ax1, ay0, ay1, j in active:
                if pins[j][3][0] == pins[k][3][0]:
                    continue
                dx, dy = min(ax1, x1) - x0, min(ay1, y1) - max(ay0, y0)
                if dx >= -EPS and dy >= -EPS and (dx > EPS or dy > EPS):
                    if pins[j][0] == pins[k][0]:
                        if abut:
                            uf.u(S + j, S + k)
                    else:
                        nshort[f"{pins[j][3][1]}|{pins[k][3][1]}|{lay}"] += 1
                        if len(shorts) >= 200:
                            continue
                        shorts.append(dict(layer=lay, a=pins[j][3][0], a_net=pins[j][0], b=pins[k][3][0],
                                           b_net=pins[k][0], xy=[round(x0, 3), round(max(ay0, y0), 3)]))
            active.append((x1, y0, y1, k))
    # components
    size = collections.defaultdict(collections.Counter)
    for i, (net, lay, r, _) in enumerate(straps):
        size[net][uf.f(i)] += 1
    for k, (net, *_ ) in enumerate(pins):
        size[net][uf.f(S + k)] += 1
    # a net may have several separately fed grids (one per PHY domain): every component holding >= MAIN_STRAPS die strap
    # segments counts as supplied (bump feeding itself is not checked here).
    ns = collections.defaultdict(collections.Counter)
    for i, (net, *_ ) in enumerate(straps):
        ns[net][uf.f(i)] += 1
    main = {net: {root for root, n in ns[net].items() if n >= min(MAIN_STRAPS, max(ns[net].values()))} for net in size}
    per = collections.defaultdict(lambda: dict(rects=0, no_strap=0, no_strap_long=0, off_main=0, insts=set(), bad_insts=set(),
                                               local=collections.Counter(), example=None))
    inst_net = collections.defaultdict(lambda: [0, 0])    # (inst, net) -> rects, on main
    for k, (net, lay, r, (inst, t)) in enumerate(pins):
        e = per[(t, net)]
        e["rects"] += 1
        e["insts"].add(inst)
        on = uf.f(S + k) in main[net]
        inst_net[(inst, t, net)][0] += 1
        inst_net[(inst, t, net)][1] += on
        if not touched[k]:
            e["no_strap"] += 1
            if max(r[2] - r[0], r[3] - r[1]) > LONG:
                e["no_strap_long"] += 1
        if not on:
            e["off_main"] += 1
            e["bad_insts"].add(inst)
            lr = (lay,) + tuple(round(v, 3) for v in local[k])
            e["local"][lr] += 1
            if e["example"] is None:
                e["example"] = dict(inst=inst, layer=lay, rect=[round(v, 3) for v in r], touches_strap=touched[k])
    # per instance and supply pin: M7 pin rects with a die via / total (the real-tool count); VSS (and any pin) is
    # split at the secondary power box of the type.
    box = {}
    for t, v in plan["partition_types"].items():
        lf = lefs.get(v.get("module")) or lefs.get(t)
        sec = [r for n, _, r, _ in (lf["pins"] if lf else []) if n not in ("VDD", "VSS")]
        if sec:
            box[t] = min(r[1] for r in sec)
    contacts = {}
    for k, (net, lay, r, (inst, t)) in enumerate(pins):
        grp = "all"
        if t in box:
            grp = "below_secondary" if local[k][3] <= box[t] + EPS else "secondary"
        c = contacts.setdefault(inst, {}).setdefault(f"{net} {grp} {lay}", [0, 0])
        c[0] += via_ok[k]
        c[1] += 1
    rows = []
    for (t, net), e in sorted(per.items()):
        rows.append(dict(type=t, net=net, instances=len(e["insts"]), pin_rects=e["rects"], rects_no_strap=e["no_strap"], long_rects_no_strap=e["no_strap_long"],
                         rects_off_main=e["off_main"], instances_with_off_main=len(e["bad_insts"]),
                         off_main_instances=sorted(e["bad_insts"])[:20], example=e["example"],
                         distinct_local_rects_off_main=len(e["local"]),
                         local_rects_off_main=[dict(layer=k[0], rect=list(k[1:]), instances=n) for k, n in sorted(e["local"].items())[:40]]))
    dead = [dict(inst=i, type=t, net=n) for (i, t, n), v in inst_net.items() if v[1] == 0]
    isl = {net: dict(components=len(c), supplied_grids=len(main[net]), shapes_on_supplied=sum(c[r] for r in main[net]),
                     other_shapes=sum(c.values()) - sum(c[r] for r in main[net]))
           for net, c in size.items()}
    strap_isl = collections.defaultdict(collections.Counter)
    for i, (net, lay, r, g) in enumerate(straps):
        if uf.f(i) not in main[net]:
            strap_isl[net][f"{g}/{lay}"] += 1
    comps = {net: dict(count=len(c), largest=sorted(c.values(), reverse=True)[:12],
                       with_pins=len({uf.f(S + k) for k, p in enumerate(pins) if p[0] == net})) for net, c in size.items()}
    pin_nets = collections.Counter(p[0] for p in pins)
    unused = sorted({x[0] for x in straps} - set(pin_nets))
    return dict(strap_roots=[uf.f(i) for i in range(S)], contacts=contacts, view_outline_differs_from_plan=stale, component_sizes=comps, strap_nets_no_block_pin=unused, short_counts=dict(nshort.most_common()),
                straps=S, strap_cuts_by_obs=ncut, pin_rects=len(pins), instances_without_lef=dict(nolef), nets=isl,
                strap_segments_off_main={k: dict(v.most_common(12)) for k, v in strap_isl.items()},
                instance_net_with_nothing_on_main=dead, shorts=shorts, types=rows)


def mirror_census(plan, lefs):
    """per type placed mirrored: do mirrored M7 PG pin x positions keep their net, or swap VDD/VSS?"""
    orients = collections.defaultdict(collections.Counter)
    for p in plan["partitions"]:
        orients[p["type"]][p.get("orient", "R0")] += 1
    out = []
    for t, c in sorted(orients.items()):
        lef = lefs.get(plan["partition_types"][t].get("module")) or lefs.get(t)
        if lef is None:
            continue
        xs = collections.defaultdict(set)
        for net, lay, r, _ in lef["pins"]:
            if lay == "M7":
                xs[round((r[0] + r[2]) / 2, 3)].add(net)
        same = swap = none = 0
        for x, nets in xs.items():
            m = xs.get(round(lef["w"] - x, 3))
            if m is None:
                none += 1
            elif m & nets:
                same += 1
            else:
                swap += 1
        obs8 = sum((r[2] - r[0]) * (r[3] - r[1]) for r in lef["obs"].get("M8", ()))
        out.append(dict(type=t, orients=dict(c), m7_x_positions=len(xs), x_mirror_same_net=same,
                        x_mirror_swaps_net=swap, x_mirror_no_partner=none,
                        m8_obs_area_frac=round(obs8 / (lef["w"] * lef["h"]), 4)))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--plan", required=True)
    ap.add_argument("--pdn-tcl")
    ap.add_argument("--lef", action="append", default=[], help="MODULE_or_TYPE=path (overrides --lef-dir)")
    ap.add_argument("--lef-dir", action="append", default=[])
    ap.add_argument("--no-abut", action="store_true", help="do not join touching shapes across blocks / regions")
    ap.add_argument("--macro-grids", action="store_true",
                    help="model the macro grid / explicit pin contacts of --pdn-tcl (what pdngen really connects)")
    ap.add_argument("--only", action="append", default=[], help="instances to place (default: all)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    plan = json.load(open(a.plan))
    lefs = load_lefs(a.lef_dir, a.lef)
    if a.only:
        plan["partitions"] = [p for p in plan["partitions"] if p["name"] in set(a.only)]
    straps = straps_from_tcl(a.pdn_tcl) if a.pdn_tcl else straps_from_plan(plan)
    if a.pdn_tcl:
        straps += [(q[0], q[1], q[2:], "tie") for q in ties_from_tcl(a.pdn_tcl)]
    grids = grids_from_tcl(a.pdn_tcl, plan, lefs) if a.macro_grids else None
    rep = run(plan, lefs, straps, abut=not a.no_abut, grids=grids)
    rep["mirror"] = mirror_census(plan, lefs)
    rep["inputs"] = dict(plan=a.plan, pdn_tcl=a.pdn_tcl, abut=not a.no_abut,
                         lefs={t: (lefs.get(v.get("module")) or lefs.get(t) or {}).get("path")
                               for t, v in plan["partition_types"].items()})
    rep.pop("strap_roots")
    json.dump(rep, open(a.out, "w"), indent=1)
    for i, c in sorted(rep["contacts"].items()):
        if a.only or a.macro_grids:
            print("INST", i, " ; ".join(f"{k}: {v[0]}/{v[1]}" for k, v in sorted(c.items())))
    print("straps", rep["straps"], "cuts", rep["strap_cuts_by_obs"], "pin rects", rep["pin_rects"],
          "no-lef", rep["instances_without_lef"])
    print("nets", rep["nets"])
    for r in rep["types"]:
        if r["rects_off_main"] or r["rects_no_strap"]:
            print("BAD", r["type"], r["net"], "rects", r["pin_rects"], "no_strap", r["rects_no_strap"], "(long", r["long_rects_no_strap"], ") off_main",
                  r["rects_off_main"], "inst", r["instances_with_off_main"], "/", r["instances"])
    print("instance-net with nothing on main:", [(d["inst"], d["net"]) for d in rep["instance_net_with_nothing_on_main"]][:24])
    print("VIEW OUTLINE DIFFERS FROM PLAN (stale view; its rows are not valid):", rep["view_outline_differs_from_plan"])
    print("different-net abutting block shapes:", sum(rep["short_counts"].values()), rep["short_counts"])
    print("die strap nets with no block pin:", rep["strap_nets_no_block_pin"])
    print("components", rep["component_sizes"])
    print("mirrored types (x mirror swaps VDD/VSS):", {m["type"]: [m["x_mirror_swaps_net"], m["m7_x_positions"]]
          for m in rep["mirror"] if {"MY", "R180"} & set(m["orients"])})
    print("blanket M8 OBS (>=0.9 of block):", [m["type"] for m in rep["mirror"] if m["m8_obs_area_frac"] >= 0.9])


if __name__ == "__main__":
    main()
