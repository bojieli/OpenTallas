#!/usr/bin/env python3
"""strap_tie: tie a block's buried strap_* inputs from the DIE side, per instance, without touching the block.

The strap pins of the routed QC blocks sit inside the macro (M4 / M5 / M7), and their values differ per instance, so
neither a die signal route nor a tie inside the block can set them.  Each strap is programmed like a metal strap: a
die-level M5 / M6 path from the pin to the nearest reachable block M7 VDD (1) or VSS (0) stripe, ending in VIA67
(VIA45 first for an M4 pin).  The path is accepted only where the block view has no M5 / M6 metal within the spacing
rule: the view's OBS on those layers is the block's own routed metal.  ASSUMPTION: a gate input tied straight
to the supply (no tie cell).

  strap_tie.py plan  --kit KIT --views DIR --values strap_values.json --out ties.json
  STRAP_TIES=ties.json STRAP_IN=die.odb STRAP_OUT=die_tied.odb openroad -python -exit strap_tie.py
  STRAP_CHECK=die_tied.odb openroad -python -exit strap_tie.py     die check: every strap_* pin is on VDD / VSS, else FAIL
plan --extra FILE merges hand-checked ties for pins the search cannot reach (qc_strap_extra_ties.json: refused when the
instance is not placed where the tie was computed).
Coordinates are nm (database units of the die)."""
import argparse
import collections
import json
import multiprocessing
import os
import re
import sys
from pathlib import Path

M5_PITCH, M6_TRACK, M6_PITCH = 48, 32, 64
HALF6, HALF5 = 16, 12                  # half wire widths
END = 27                               # via metal half length along the wire (VIA67 on M6, VIA56 on M5)
M4_REACH = 3000                        # how far an M4 pin may be extended on M4
NARROW, WIDE = 40, 75                  # clearance to narrow (end-of-line) and to wide (>32 nm) metal
STRAP = re.compile(r"^strap_.*")


def nm(v):
    return int(round(float(v) * 1000))


def parse_lef(path):
    """size, {strap pin: (layer, rect)}, {net: [stripe rects]}, {layer: [metal rects]} of M5 / M6"""
    size, pins, stripes, metal = None, {}, {"VDD": [], "VSS": []}, {"M4": [], "M5": [], "M6": []}
    pin = layer = None
    obs = False
    with open(path) as f:
        for line in f:
            w = line.split()
            if not w:
                continue
            k = w[0]
            if k == "RECT" or k == "POLYGON":
                c = [x for x in w[1:] if x not in (";", "MASK")]
                if k == "POLYGON":
                    if layer in metal:
                        xs, ys = [nm(v) for v in c[0::2]], [nm(v) for v in c[1::2]]
                        metal[layer].append((min(xs), min(ys), max(xs), max(ys)))
                    continue
                r = tuple(nm(v) for v in c[-4:])
                if layer in metal:
                    metal[layer].append(r)
                if pin is not None and not obs:
                    if pin in stripes and layer == "M7":
                        stripes[pin].append(r)
                    elif STRAP.match(pin) and pin not in pins:
                        pins[pin] = (layer, r)
            elif k == "LAYER":
                layer = w[1]
            elif k == "PIN":
                pin = w[1]
            elif k == "OBS":
                obs, pin = True, None
            elif k == "SIZE":
                size = (nm(w[1]), nm(w[3]))
            elif k == "END" and len(w) > 1 and w[1] == pin:
                pin = None
    return size, pins, stripes, metal


def clear(rects, wire):
    """no rect closer to wire (x0, y0, x1, y1) than the spacing its width asks for"""
    x0, y0, x1, y1 = wire
    for a, b, c, d in rects:
        s = WIDE if min(c - a, d - b) > 32 else NARROW
        if a - s < x1 and c + s > x0 and b - s < y1 and d + s > y0:
            return False
    return True


def window(arr, x0, y0, x1, y1):
    import numpy as np
    if not len(arr):
        return []
    m = (arr[:, 0] < x1) & (arr[:, 2] > x0) & (arr[:, 1] < y1) & (arr[:, 3] > y0)
    return arr[m].tolist()


def on_track(lo, hi, off, pitch):
    """die-grid track coordinates in [lo, hi], nearest to the middle first"""
    first = off + ((lo - off + pitch - 1) // pitch) * pitch
    mid = (lo + hi) / 2
    return sorted(range(first, hi + 1, pitch), key=lambda v: abs(v - mid))


class Frame:
    """block-local <-> die coordinates for R0 / MX / MY / R180 with the placed lower-left at (ox, oy)"""

    def __init__(self, orient, ox, oy, w, h):
        self.fx, self.fy = orient in ("MY", "R180"), orient in ("MX", "R180")
        if orient not in ("R0", "MX", "MY", "R180"):
            raise ValueError(f"orientation {orient}")
        self.ox, self.oy, self.w, self.h = ox, oy, w, h

    def die(self, r):
        x0, y0, x1, y1 = r
        if self.fx:
            x0, x1 = self.w - x1, self.w - x0
        if self.fy:
            y0, y1 = self.h - y1, self.h - y0
        return (x0 + self.ox, y0 + self.oy, x1 + self.ox, y1 + self.oy)

    def local(self, r):
        x0, y0, x1, y1 = (r[0] - self.ox, r[1] - self.oy, r[2] - self.ox, r[3] - self.oy)
        if self.fx:
            x0, x1 = self.w - x1, self.w - x0
        if self.fy:
            y0, y1 = self.h - y1, self.h - y0
        return (x0, y0, x1, y1)


# (half width, side clearance, wide-metal side clearance, half length, end clearance) per routed layer
RULE = {"M5": (HALF5, 24, 48, END, NARROW), "M6": (HALF6, 32, 72, END, NARROW)}
WINDOWS = ((12000, 6000), (30000, 12000))      # search window around the pin, widened for the ones that fail
RX, RY = WINDOWS[-1]


def blocked_grid(layer, rects, x0, y0, nx, ny):
    """nodes (M5 track x, M6 track y) where a piece of wire on `layer` would be closer to a rect than its rule"""
    import numpy as np
    g = np.zeros((ny, nx), dtype=bool)
    hw, side, wide, hl, end = RULE[layer]
    vert = layer == "M5"
    for a, b, c, d in rects:
        s = wide if min(c - a, d - b) > 2 * hw else side
        dx, dy = (hw + s, hl + end) if vert else (hl + end, hw + s)
        i0 = max(0, (a - dx - x0) // M5_PITCH + 1)
        i1 = min(nx, -((x0 - c - dx) // M5_PITCH))
        j0 = max(0, (b - dy - y0) // M6_PITCH + 1)
        j1 = min(ny, -((y0 - d - dy) // M6_PITCH))
        if i0 < i1 and j0 < j1:
            g[j0:j1, i0:i1] = True
    return g


def tie_one(fr, layer, pin, stripes, near, used, net, win=WINDOWS[0]):
    """shapes (die coordinates) that tie the pin (local rect) to a stripe of `net`, or None: a shortest path on an
    M5 (vertical) / M6 (horizontal) track grid from the pin to an M6 node inside such a stripe.
    near[layer] = die-frame block metal around the pin (own pin excluded); used = [(layer, rect, net)] ties placed here"""
    RX, RY = win
    px0, py0, px1, py1 = fr.die(pin)
    dx, dy = (px0 + px1) // 2, (py0 + py1) // 2
    x0 = dx - (RX // M5_PITCH) * M5_PITCH          # M5 columns through the pin (on track when the macro is)
    y0 = M6_TRACK + ((dy - RY - M6_TRACK) // M6_PITCH) * M6_PITCH
    nx, ny = 2 * RX // M5_PITCH + 1, 2 * RY // M6_PITCH + 1
    free = {}
    for lay in ("M5", "M6"):
        free[lay] = ~blocked_grid(lay, near[lay] + [r for ll, r, n in used if ll == lay and n != net], x0, y0, nx, ny)
    goal = bytearray(nx * ny)
    for s in (fr.die(s) for s in stripes):
        i0, i1 = max(0, -((x0 - s[0] - 27) // M5_PITCH)), min(nx - 1, (s[2] - 27 - x0) // M5_PITCH)
        j0, j1 = max(0, -((y0 - s[1] - END) // M6_PITCH)), min(ny - 1, (s[3] - END - y0) // M6_PITCH)
        for j in range(j0, j1 + 1):
            for i in range(i0, i1 + 1):
                goal[j * nx + i] = 1
    def tracks(lo, hi, o, p, n):
        return range(max(0, -((o - lo) // p)), min(n - 1, (hi - o) // p) + 1)
    f5, f6 = bytearray(free["M5"].tobytes()), bytearray(free["M6"].tobytes())
    N = nx * ny
    prev = {}
    start_head = {}
    q = collections.deque()

    def seed(node, head):
        if node not in prev:
            prev[node] = -1
            start_head[node] = head
            q.append(node)
    if layer == "M5":                   # anywhere along the pin itself (the pin is already there)
        for i in tracks(px0, px1, x0, M5_PITCH, nx):
            for j in tracks(py0 + END, py1 - END, y0, M6_PITCH, ny):
                seed(j * nx + i, [])
    elif layer == "M4":                 # VIA45 on the pin, an M5 leg to the nearest M6 tracks
        # with the block's M4 metal known, the pin may first be extended along M4 to reach more M5 columns
        ext = M4_REACH if near.get("M4") else 0
        for i in tracks(px0 + 23 - ext, px1 - 23 + ext, x0, M5_PITCH, nx):
            x = x0 + i * M5_PITCH
            head = []
            if x - 23 < px0 or x + 23 > px1:
                stub = (min(x - 23, px0), dy - 12, max(x + 23, px1), dy + 12)
                reach = (stub[0], stub[1], px0, stub[3]) if x < dx else (px1, stub[1], stub[2], stub[3])
                if not clear(near["M4"], reach) or not clear([r for ll, r, n in used if ll == "M4" and n != net], reach):
                    continue
                head = [["M4", *stub]]
            j = (dy - y0) // M6_PITCH
            for jj in (j, j + 1, j - 1, j + 2):
                y = y0 + jj * M6_PITCH
                leg = (x - HALF5, min(y, dy) - END, x + HALF5, max(y, dy) + END)
                if 0 <= jj < ny and clear(near["M5"], leg) and clear([r for ll, r, n in used if ll == "M5" and n != net], leg):
                    seed(jj * nx + i, head + [["VIA", "VIA45", x, dy], ["M5", *leg]])
    elif layer == "M7":                 # VIA67 down onto an M6 node under the pin
        for i in tracks(px0, px1, x0, M5_PITCH, nx):
            for j in tracks(py0 + END, py1 - END, y0, M6_PITCH, ny):
                if f6[j * nx + i]:
                    seed(N + j * nx + i, [["VIA", "VIA67", x0 + i * M5_PITCH, y0 + j * M6_PITCH]])
    end = None
    while q:
        node = q.popleft()
        on6, k = node >= N, node % N
        if on6 and goal[k]:
            end = node
            break
        j, i = divmod(k, nx)
        steps = []
        if on6:
            if i > 0 and f6[k - 1]:
                steps.append(node - 1)
            if i + 1 < nx and f6[k + 1]:
                steps.append(node + 1)
            if f5[k]:
                steps.append(k)
        else:
            if j > 0 and f5[k - nx]:
                steps.append(node - nx)
            if j + 1 < ny and f5[k + nx]:
                steps.append(node + nx)
            if f6[k]:
                steps.append(N + k)
        for s in steps:
            if s not in prev:
                prev[s] = node
                q.append(s)
    if end is None:
        return None
    path = [end]
    while prev[path[-1]] != -1:
        path.append(prev[path[-1]])
    path.reverse()

    def xy(node):
        j, i = divmod(node % N, nx)
        return x0 + i * M5_PITCH, y0 + j * M6_PITCH
    shapes = list(start_head[path[0]])
    run = path[0]
    for a, b in zip(path, path[1:] + [None]):
        if b is not None and (a >= N) == (b >= N):
            continue
        (ax, ay), (bx, by) = xy(run), xy(a)
        if a >= N:
            shapes.append(["M6", min(ax, bx) - END, ay - HALF6, max(ax, bx) + END, ay + HALF6])
        elif run != a:
            shapes.append(["M5", ax - HALF5, min(ay, by) - END, ax + HALF5, max(ay, by) + END])
        if b is not None:
            shapes.append(["VIA", "VIA56", bx, by])
            run = b
    shapes.append(["VIA", "VIA67", *xy(end)])
    return shapes


def not_own(rects, pin):
    """drop the metal of the pin's own net on its layer: the pin box itself and whatever touches it, transitively"""
    own = [pin]
    rest = [tuple(q) for q in rects if tuple(q) != pin]
    while own:
        a = own.pop()
        keep = []
        for q in rest:
            if q[0] <= a[2] and a[0] <= q[2] and q[1] <= a[3] and a[1] <= q[3]:
                own.append(q)
            else:
                keep.append(q)
        rest = keep
    return rest


def bit_of(values, pin):
    """Read a strap bit from a nonnegative JSON integer or a Verilog sized constant."""
    port, bit = re.fullmatch(r"(.*?)(?:\[(\d+)\])?", pin).groups()
    value = values.get(port)
    if type(value) is int and value >= 0:
        n = value
    elif isinstance(value, str):
        const = re.fullmatch(r"\s*(\d+)'([bhd])([0-9a-fA-F_]+)\s*", value)
        if const is None:
            return None
        try:
            n = int(const[3].replace("_", ""), {"b": 2, "h": 16, "d": 10}[const[2]])
        except ValueError:
            return None
    else:
        return None
    return (n >> int(bit or 0)) & 1


def plan_master(job):
    import numpy as np
    master, lef, insts, values = job
    size, pins, stripes, metal = parse_lef(lef)
    if not pins:
        return [], [], 0
    metal = {k: np.array(v, dtype=np.int64).reshape(-1, 4) for k, v in metal.items()}
    # obstacles around every pin, block frame, read once for all instances of the master
    local = {}
    for p, (layer, r) in pins.items():
        local[p] = {k: window(a, r[0] - RX - 400, r[1] - RY - 1000, r[2] + RX + 400, r[3] + RY + 1000)
                    for k, a in metal.items()}
        if layer in local[p]:
            local[p][layer] = not_own(local[p][layer], r)
    ties, failed = [], []
    for name, orient, ox, oy in insts:
        fr = Frame(orient, ox, oy, *size)
        val = values.get(name)
        used = []
        for p, (layer, r) in sorted(pins.items(), key=lambda q: q[1][1][1]):
            bit = None if val is None else bit_of(val, p)
            if bit is None:
                failed.append(dict(inst=name, master=master, pin=p, why="no value in the bound top"))
                continue
            net = "VDD" if bit else "VSS"
            near = {k: [fr.die(q) for q in v] for k, v in local[p].items()}
            sh = None
            for win in WINDOWS:
                sh = tie_one(fr, layer, r, stripes[net], near, used, net, win)
                if sh is not None:
                    break
            if sh is None:
                failed.append(dict(inst=name, master=master, pin=p, why=f"no free {layer} path to a {net} stripe"))
                continue
            used += [(s[0], tuple(s[1:]), net) for s in sh if s[0] in ("M4", "M5", "M6")]
            ties.append(dict(inst=name, pin=p, net=net, shapes=sh))
    return ties, failed, len(pins) * len(insts)


def merge_extra(ties, failed, extra, instances):
    """extra ties replace the failed entries of the same (inst, pin); instances {inst: (orient, x, y)} must match"""
    todo = {(f["inst"], f["pin"]) for f in failed}
    added = []
    for t in extra:
        key = (t["inst"], t["pin"])
        if key not in todo:
            continue
        if tuple(instances.get(t["inst"], ())) != tuple(t["placed"]):
            raise SystemExit(f"strap_tie: extra tie {key} was computed at {t['placed']}, die places {instances.get(t['inst'])}")
        added.append({k: t[k] for k in ("inst", "pin", "net", "shapes")})
        todo.discard(key)
    return ties + added, [f for f in failed if (f["inst"], f["pin"]) in todo]


def unconnected(pins):
    """pins: iterable of (inst, pin, net name or None) of every strap_* terminal -> those not on a supply"""
    return [(i, p, n) for i, p, n in pins if n not in ("VDD", "VSS")]


OBLIGATIONS = "qc_strap_extra_ties.json"     # beside this file: hand-checked ties a counted block depends on


def load_obligations():
    here = Path(globals().get("__file__") or sys.argv[0]).resolve().parent
    p = Path(os.environ.get("STRAP_OBLIGATIONS") or here / OBLIGATIONS)
    try:
        data = json.loads(p.read_text())
    except (OSError, ValueError) as exc:
        raise ValueError(f"strap obligations {p}: {exc}") from exc
    ties = data.get("ties") if isinstance(data, dict) else None
    if not isinstance(ties, list):
        raise ValueError(f"strap obligations {p}: expected a ties array")
    for index, tie in enumerate(ties):
        where = f"strap obligations {p}: ties[{index}]"
        if not isinstance(tie, dict):
            raise ValueError(f"{where} must be an object")
        for key in ("master", "inst", "pin"):
            if not isinstance(tie.get(key), str) or not tie[key]:
                raise ValueError(f"{where} needs a nonempty {key}")
        if tie.get("net") not in ("VDD", "VSS"):
            raise ValueError(f"{where} needs a VDD or VSS net")
        shapes = tie.get("shapes")
        if not isinstance(shapes, list):
            raise ValueError(f"{where} needs a shapes array")
        if any(not isinstance(shape, list) or not shape or (shape[0] == "VIA" and len(shape) != 4)
               for shape in shapes):
            raise ValueError(f"{where} has a malformed shape")
    return ties


def open_obligations(masters, pin_net, vias, obligations):
    """masters {inst: master}, pin_net {(inst, pin): net}, vias {net: {(x, y)}} of the supply special wires.  An
    obligation binds a die that places its master: the pin must be on the stated supply AND the tie's vias drawn."""
    present = set(masters.values())
    out = []
    for t in obligations:
        if not any(m == t["master"] or m.startswith(t["master"] + "__pf") for m in present):
            continue
        key = (t["inst"], t["pin"])
        want = {(s[2], s[3]) for s in t["shapes"] if s[0] == "VIA"}
        if pin_net.get(key) != t["net"]:
            out.append((*key, "not on " + t["net"]))
        elif not want <= vias.get(t["net"], set()):
            out.append((*key, "tie metal not drawn"))
    return out


def die_strap_state(block, obligations=None):
    """(number of strap terminals, those not on a supply, open obligations) of a die database block"""
    masters, rows = {}, []
    for i in block.getInsts():
        m = i.getMaster()
        if not m.isBlock():
            continue
        masters[i.getName()] = m.getName()
        rows += [(i.getName(), t.getMTerm().getName(), t.getNet().getName() if t.getNet() else None)
                 for t in i.getITerms() if STRAP.match(t.getMTerm().getName())]
    obligations = load_obligations() if obligations is None else obligations
    wanted = {(s[2], s[3]) for t in obligations for s in t["shapes"] if s[0] == "VIA"}
    vias = {}
    for name in ("VDD", "VSS"):
        net = block.findNet(name)
        found = vias[name] = set()
        for sw in (net.getSWires() if net is not None else ()):
            for box in sw.getWires():
                if box.isVia():
                    xy = box.getViaXY()
                    xy = (xy[0], xy[1]) if isinstance(xy, (list, tuple)) else (xy.getX(), xy.getY())
                    if xy in wanted:
                        found.add(xy)
    pin_net = {(i, p): n for i, p, n in rows}
    return len(rows), unconnected(rows), open_obligations(masters, pin_net, vias, obligations)


def report_die(block, obligations=None):
    n, bad, opened = die_strap_state(block, obligations)
    ok = n > 0 and not bad and not opened
    print("STRAP_CHECK", "PASS" if ok else "FAIL", "strap_pins", n, "unconnected", len(bad), bad[:6],
          "obligations_open", len(opened), opened[:6], flush=True)
    return ok


def check_die():
    obligations = load_obligations()
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ["STRAP_CHECK"])
    if not report_die(db.getChip().getBlock(), obligations):
        sys.stdout.flush()
        os._exit(1)


def kit_instances(kit):
    """{master: [(inst, orient, x, y)]} from grt/grt.tcl placements and grt/route.v instance lines"""
    kit = Path(kit)
    place = {m[0]: (m[3], nm(m[1]), nm(m[2])) for m in
             re.findall(r"(?m)^ot_place\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)", (kit / "grt" / "grt.tcl").read_text())}
    out = collections.defaultdict(list)
    for master, name in re.findall(r"(?m)^\s*([A-Za-z_]\w*)\s+([A-Za-z_]\w*)\s*\(", (kit / "grt" / "route.v").read_text()):
        if name in place:
            out[master].append((name, *place[name]))
    return out


def plan(a):
    values = {}
    for insts in json.loads(Path(a.values).read_text()).values():
        values.update(insts)
    lefs = {p.stem: p for p in Path(a.views).glob("*/*.lef")}
    inst = kit_instances(a.kit)
    jobs = [(m, str(lefs[m]), v, {n: values[n] for n, *_ in v if n in values}) for m, v in sorted(inst.items()) if m in lefs]
    with multiprocessing.Pool(a.jobs) as pool:
        res = pool.map(plan_master, jobs, chunksize=1)
    ties = [t for r in res for t in r[0]]
    failed = [t for r in res for t in r[1]]
    if a.extra:
        ties, failed = merge_extra(ties, failed, json.loads(Path(a.extra).read_text())["ties"],
                                   {n: tuple(p) for v in inst.values() for n, *p in v})
    stats = dict(masters=len(jobs), pins=sum(r[2] for r in res), tied=len(ties), failed=len(failed),
                 tied_to_vdd=sum(t["net"] == "VDD" for t in ties),
                 failed_by_why=dict(collections.Counter(f["why"] for f in failed)),
                 failed_masters=dict(collections.Counter(f["master"] for f in failed)))
    Path(a.out).write_text(json.dumps(dict(schema="opentallas.strap_tie.v1", stats=stats, ties=ties, failed=failed)))
    print("STRAP_TIE_PLAN", json.dumps({k: v for k, v in stats.items() if k != "failed_masters"}), flush=True)


def apply():
    import odb
    d = json.loads(Path(os.environ["STRAP_TIES"]).read_text())
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ["STRAP_IN"])
    block, tech = db.getChip().getBlock(), db.getTech()
    print("STRAP_TIE_APPLY", json.dumps(apply_ties(block, tech, d)), flush=True)
    odb.write_db(db, os.environ["STRAP_OUT"])


def die_pin_names(pin):
    """names a strap pin may carry on the die: a 1-bit port is x[0] in a routed view and x in the die netlist"""
    return (pin, pin[:-3]) if pin.endswith("[0]") else (pin,)


def apply_ties(block, tech, d):
    import odb
    if block.getDbUnitsPerMicron() != 1000:
        raise SystemExit("strap_tie: die database units are not nm")
    layers = {n: tech.findLayer(n) for n in ("M4", "M5", "M6")}
    vias = {n: tech.findVia(n) for n in ("VIA45", "VIA56", "VIA67")}
    nets, wires = {}, {}
    for n in ("VDD", "VSS"):
        nets[n] = block.findNet(n)
        wires[n] = odb.dbSWire_create(nets[n], "ROUTED")
    st = collections.Counter()
    for t in d["ties"]:
        inst = block.findInst(t["inst"])
        it = next((x for x in (inst.findITerm(n) for n in die_pin_names(t["pin"])) if x is not None), None) if inst is not None else None
        if it is None:
            st["pin_not_in_die"] += 1
            continue
        if it.getNet() is not None:
            st["already_connected"] += 1
            continue
        it.connect(nets[t["net"]])
        w = wires[t["net"]]
        for s in t["shapes"]:
            if s[0] == "VIA":
                odb.dbSBox_create(w, vias[s[1]], s[2], s[3], "STRIPE")
            else:
                odb.dbSBox_create(w, layers[s[0]], s[1], s[2], s[3], s[4], "STRIPE")
        st["tied"] += 1
    return dict(st)


def main(argv=None):
    if os.environ.get("STRAP_CHECK"):
        return check_die()
    if os.environ.get("STRAP_TIES"):
        return apply()
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("--kit", required=True)
    p.add_argument("--views", required=True)
    p.add_argument("--values", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--jobs", type=int, default=12)
    p.add_argument("--extra")
    plan(ap.parse_args(argv))


if __name__ in ("__main__", "builtins"):
    main()
