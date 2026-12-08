#!/usr/bin/env python3
"""True die-level connectivity from pin geometry, checked against a logical netlist (DIE-INTEG NETLIST 12-01).

Pins of two placed block abstracts that touch on one layer are one wire on silicon (METHODOLOGY 12.1d: partitions
abut, feedthroughs are pushed down into the blocks).  This module
  * reads the kit abstracts (LEF pin shapes) and the placements,
  * finds the touching pin groups between instances,
  * reads a flat die top (route netlist, die_top.v or the bound top) to bit-level connectivity,
  * censuses touching pairs against it.

    abut_netlist.py census --kit KIT --netlist TOP.sv [--guide route.guide] --out census.json
    abut_netlist.py check  --kit KIT [--bound-top BOUND_TOP.sv] --out check.json     (exit 1 on a mismatch)

die_trial's `abut` route netlist form calls check() on every kit it writes: a touching pin pair that is not one net
(of the route netlist, and of the bound die top when given) is a hard error listing the pairs.
"""
import argparse
import collections
import json
import os
import re
import sys
from pathlib import Path

ORIENTS = ("R0", "MX", "MY", "R180")


# ------------------------------------------------------------------------------------------------ geometry
def lef_macros(text):
    """{macro: dict(size=(w, h) nm, pins={name: dict(dir, shapes=[(layer, x0, y0, x1, y1) nm])})}; signal and clock pins."""
    out = {}
    macro = pin = layer = None
    use = direction = None
    shapes = []
    for line in text.splitlines():
        t = line.split()
        if not t:
            continue
        k = t[0]
        if k == "MACRO":
            macro = out.setdefault(t[1], dict(size=None, pins={}))
            pin = None
        elif macro is None:
            continue
        elif k == "ORIGIN" and (float(t[1]) or float(t[2])):
            raise ValueError("LEF macro with a non-zero ORIGIN")
        elif k == "SIZE":
            macro["size"] = (round(float(t[1]) * 1000), round(float(t[3]) * 1000))
        elif k == "PIN":
            pin, use, direction, shapes, layer = t[1], "SIGNAL", "INOUT", [], None
        elif k == "OBS":
            pin = None
        elif pin is None:
            continue
        elif k == "USE":
            use = t[1]
        elif k == "DIRECTION":
            direction = t[1]
        elif k == "LAYER":
            layer = t[1]
        elif k == "RECT":
            x0, y0, x1, y1 = (round(float(v) * 1000) for v in [x for x in t[1:] if x not in (";", "MASK")][-4:])
            shapes.append((layer, min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)))
        elif k in ("POLYGON", "VIA"):
            raise ValueError(f"LEF pin {pin}: {k} shapes are not supported")
        elif k == "END" and len(t) > 1 and t[1] == pin:
            if use not in ("POWER", "GROUND"):
                macro["pins"][pin] = dict(dir=direction, shapes=shapes)
            pin = None
    return out


def place_rect(r, size, origin, orient):
    """macro-frame rect -> die frame (placement origin = lower left of the oriented bbox)."""
    layer, x0, y0, x1, y1 = r
    w, h = size
    if orient not in ORIENTS:
        raise ValueError(f"orient {orient} not supported")
    if orient in ("MY", "R180"):
        x0, x1 = w - x1, w - x0
    if orient in ("MX", "R180"):
        y0, y1 = h - y1, h - y0
    ox, oy = origin
    return (layer, ox + x0, oy + y0, ox + x1, oy + y1)


def die_shapes(instances, macros):
    """instances {name: (master, (ox, oy) nm, orient)} -> yields (layer, x0, y0, x1, y1, inst, pin)."""
    for n, (m, origin, orient) in instances.items():
        mac = macros[m]
        for pn, p in mac["pins"].items():
            for r in p["shapes"]:
                yield (*place_rect(r, mac["size"], origin, orient), n, pn)


def touching_pairs(shapes, bin_nm=2000):
    """set of ((inst, pin), (inst, pin)) pairs of DIFFERENT instances whose shapes touch or overlap on one layer."""
    bins = collections.defaultdict(list)
    pairs = set()
    for s in shapes:
        layer, x0, y0, x1, y1, inst, pin = s
        seen = set()
        for bx in range(x0 // bin_nm, x1 // bin_nm + 1):
            for by in range(y0 // bin_nm, y1 // bin_nm + 1):
                cell = bins[(layer, bx, by)]
                for q in cell:
                    if q[5] != inst and q[1] <= x1 and x0 <= q[3] and q[2] <= y1 and y0 <= q[4]:
                        a, b = (inst, pin), (q[5], q[6])
                        pairs.add((a, b) if a < b else (b, a))
                cell.append(s)
    return pairs


class Union:
    def __init__(self):
        self.p = {}

    def find(self, a):
        p = self.p
        r = a
        while p.get(r, r) != r:
            r = p[r]
        while p.get(a, a) != r:
            p[a], a = r, p[a]
        return r

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.p[max(a, b, key=repr)] = min(a, b, key=repr)


# ------------------------------------------------------------------------------------------------ netlists
_TOK = re.compile(r"\\\S+|[A-Za-z_$][A-Za-z0-9_$]*|\d*'[sS]?[bdhoBDHO][0-9a-fA-FxXzZ_?]+|\d+|\S")


class Top:
    """one flat structural module: declarations, `assign`s and named-connection instances.
    pins[(inst, port)] = list of bit keys, LSB first (None = unconnected, ('const', v) = constant)."""

    def __init__(self, text, module=None):
        text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
        text = re.sub(r"//[^\n]*", "", text)
        text = re.sub(r"\(\*.*?\*\)", " ", text, flags=re.S) if "(*" in text else text
        text = re.sub(r"(?m)^\s*`[^\n]*", "", text)
        mods = re.findall(r"\bmodule\s+(\w+)(.*?)\bendmodule\b", text, flags=re.S)
        if module:
            mods = [m for m in mods if m[0] == module]
        if not mods:
            raise ValueError("no module")
        self.name, body = max(mods, key=lambda m: len(m[1]))
        self.width, self.base, self.ports = {}, {}, {}
        self.inst, self.pins = {}, {}
        self.uf = Union()
        stmts = body.split(";")
        header = stmts[0]
        for m in re.finditer(r"\b(input|output|inout)\b\s*(?:wire|logic|reg)?\s*(?:\[\s*(\d+)\s*:\s*(\d+)\s*\])?\s*([\w$]+)",
                             header):
            self._decl(m.group(4), m.group(2), m.group(3), m.group(1))
        pending = []
        for s in stmts[1:]:
            s = s.strip()
            if not s:
                continue
            head = s.split(None, 1)[0]
            if head in ("input", "output", "inout", "wire", "logic", "tri", "reg"):
                m = re.match(r"(input|output|inout|wire|logic|tri|reg)\s*(?:wire|logic|reg)?\s*(?:signed\s*)?"
                             r"(?:\[\s*(\d+)\s*:\s*(\d+)\s*\])?\s*(.*)$", s, re.S)
                kind, hi, lo, rest = m.groups()
                eq = rest.split("=", 1)
                if len(eq) == 2 and "," not in eq[0]:
                    self._decl(eq[0].strip(), hi, lo, None)
                    pending.append((eq[0].strip(), eq[1]))
                else:
                    for n in rest.split(","):
                        self._decl(n.strip(), hi, lo, kind if kind in ("input", "output", "inout") else None)
            elif head == "assign":
                lhs, rhs = s[6:].split("=", 1)
                pending.append((lhs, rhs))
            else:
                self._instance(s)
        for lhs, rhs in pending:
            a, b = self.expr(lhs), self.expr(rhs)
            for x, y in zip(a, b):
                if x is not None and y is not None:
                    self.uf.union(x, y)

    def _decl(self, name, hi, lo, direction):
        if not name:
            return
        if hi is None:
            if name not in self.width:
                self.width[name], self.base[name] = 1, 0
        else:
            hi, lo = int(hi), int(lo)
            self.width[name], self.base[name] = abs(hi - lo) + 1, min(hi, lo)
        if direction:
            self.ports[name] = direction

    def _instance(self, s):
        m = re.match(r"([\w$]+)\s*", s)
        master, i = m.group(1), m.end()
        if i < len(s) and s[i] == "#":
            i = s.index("(", i)
            i = _close(s, i) + 1
        m = re.compile(r"\s*(\\\S+|[\w$]+)\s*\(").match(s, i)
        if not m:
            raise ValueError("unparsed statement: " + s[:120])
        name = m.group(1)
        body = s[m.end(): _close(s, m.end() - 1)]
        self.inst[name] = master
        i = 0
        pat = re.compile(r"\s*,?\s*\.\s*([\w$]+)\s*\(")
        while True:
            m = pat.match(body, i)
            if not m:
                break
            j = _close(body, m.end() - 1)
            self.pins[(name, m.group(1))] = self.expr(body[m.end(): j])
            i = j + 1
        if body[i:].strip(" ,\n\t"):
            raise ValueError(f"{name}: unparsed connections near {body[i:i + 80]!r}")

    def expr(self, text):
        toks = _TOK.findall(text)
        if not toks:
            return []
        bits, pos = self._expr(toks, 0)
        if pos != len(toks):
            raise ValueError("unsupported expression " + text[:120])
        return bits

    def _expr(self, t, i):
        tok = t[i]
        if tok == "{":
            # replication {n{...}} or concatenation (MSB first)
            if t[i + 1].isdigit() and t[i + 2] == "{":
                n = int(t[i + 1])
                inner, j = self._expr(t, i + 2)
                if t[j] != "}":
                    raise ValueError("bad replication")
                return inner * n, j + 1
            parts = []
            i += 1
            while True:
                b, i = self._expr(t, i)
                parts.append(b)
                if t[i] == ",":
                    i += 1
                    continue
                if t[i] != "}":
                    raise ValueError("bad concatenation")
                break
            return [x for p in reversed(parts) for x in p], i + 1
        if "'" in tok:
            w, v = tok.split("'", 1)
            v = v.lstrip("sS")
            base = dict(b=2, d=10, h=16, o=8)[v[0].lower()]
            digits = v[1:].replace("_", "")
            val = int(digits, base) if not set(digits.lower()) & set("xz?") else 0
            w = int(w) if w else 32
            return [("const", (val >> k) & 1) for k in range(w)], i + 1
        if tok.isdigit():
            return [("const", (int(tok) >> k) & 1) for k in range(32)], i + 1
        name = tok
        i += 1
        if i < len(t) and t[i] == "[":
            a = int(t[i + 1])
            i += 2
            if t[i] == ":":
                b = int(t[i + 1])
                i += 2
                sel = list(range(min(a, b), max(a, b) + 1))
            else:
                sel = [a]
            if t[i] != "]":
                raise ValueError("unsupported select on " + name)
            i += 1
        else:
            if name not in self.width:          # implicit scalar net
                self.width[name], self.base[name] = 1, 0
            sel = range(self.base[name], self.base[name] + self.width[name])
        return [(name, k) for k in sel], i

    def bit(self, inst, pin):
        """canonical net of LEF pin `bus[k]` / `scalar` of an instance; None = unconnected."""
        m = re.match(r"(.*)\[(\d+)\]$", pin)
        port, k = (m.group(1), int(m.group(2))) if m else (pin, 0)
        bits = self.pins.get((inst, port))
        if bits is None or k >= len(bits) or bits[k] is None:
            return None
        b = bits[k]
        return self.uf.find(b) if b[0] != "const" else b


def _close(s, i):
    d = 0
    for j in range(i, len(s)):
        if s[j] == "(":
            d += 1
        elif s[j] == ")":
            d -= 1
            if not d:
                return j
    raise ValueError("unbalanced parentheses: " + s[i:i + 80])


# ------------------------------------------------------------------------------------------------ route netlist gate
# route-only access anchors whose pin is the same port as a differently named port of the bound cell
BOUND_PIN_ALIAS = {("ot_landing_monitor_fwd_route", "clk_i"): "clk"}
# route-only access anchors of an imported START provider: the bound top may keep the START tree outside it (pst_* die
# top inputs); such an anchor has no bound instance and is not compared
BOUND_OPTIONAL_MACRO = "ot_landing_start_route"
CLEAR_NM = 64          # anchor pin to block pin spacing kept when an anchor is moved


def clear_anchor_origins(anchors, macros, blocks, span=(200, 12), site=(54, 270)):
    """route-only access anchors whose pins touch (or come within CLEAR_NM of) a block pin or an earlier anchor's pin
    on the same layer are moved by whole sites / rows to the nearest clear spot.  anchors {name: (master, origin nm)},
    blocks {name: (master, origin nm, orient)}.  -> {name: new origin nm} for the moved ones; ValueError if none."""
    B = 4000
    cells = collections.defaultdict(list)

    def keys(r):
        for bx in range((r[1] - CLEAR_NM) // B, (r[3] + CLEAR_NM) // B + 1):
            for by in range((r[2] - CLEAR_NM) // B, (r[4] + CLEAR_NM) // B + 1):
                yield r[0], bx, by

    def add(r):
        for k in keys(r):
            cells[k].append(r)

    def shapes(master, origin):
        mac = macros[master]
        return [place_rect(s, mac["size"], origin, "R0") for p in mac["pins"].values() for s in p["shapes"]]

    def clear(rs):
        return not any(q[1] <= r[3] + CLEAR_NM and r[1] - CLEAR_NM <= q[3] and q[2] <= r[4] + CLEAR_NM
                       and r[2] - CLEAR_NM <= q[4] for r in rs for k in keys(r) for q in cells.get(k, ()))
    for s in die_shapes(blocks, macros):
        add(s[:5])
    steps = sorted(((abs(i * site[0]) + abs(j * site[1]), i, j) for i in range(-span[0], span[0] + 1)
                    for j in range(-span[1], span[1] + 1)))
    moved = {}
    for name, (master, origin) in sorted(anchors.items()):
        for _, i, j in steps:
            o = (origin[0] + i * site[0], origin[1] + j * site[1])
            rs = shapes(master, o)
            if clear(rs):
                break
        else:
            raise ValueError(f"no clear spot for route anchor {name} near {origin}")
        if o != origin:
            moved[name] = o
        for r in rs:
            add(r)
    return moved
class AbutMismatch(ValueError):
    def __init__(self, message, report):
        super().__init__(message)
        self.report = report


def _loc(p):
    return f"{p[0]}.{p[1]}"


def _nets(top, inst, macros):
    nets = collections.defaultdict(list)
    for n, (m, *_) in inst.items():
        for pin in macros[m]["pins"]:
            b = top.bit(n, pin)
            if b is not None and b[0] != "const":
                nets[b].append((n, pin))
    return nets


def wire_demand(nets, abut, inst, macros):
    """die wire the router must build: half perimeter (um) of the pin groups of each net that touching does not join."""
    wired, um = 0, 0.0
    for ps in nets.values():
        groups = {}
        for p in ps:
            groups.setdefault(abut.find(p), p)
        if len(groups) < 2:
            continue
        xs, ys = [], []
        for n, pin in groups.values():
            m, origin, orient = inst[n]
            mac = macros[m]
            r = place_rect(mac["pins"][pin]["shapes"][0], mac["size"], origin, orient)
            xs.append((r[1] + r[3]) / 2)
            ys.append((r[2] + r[4]) / 2)
        wired += 1
        um += (max(xs) - min(xs) + max(ys) - min(ys)) / 1000.0
    return dict(nets=len(nets), nets_needing_die_wire=wired, hpwl_um=round(um, 1))


def check(inst, macros, route, bound=None, pairs=None, examples=50):
    """the route netlist against the pin geometry (and the bound die top).  Hard mismatches:
      touching_not_one_route_net : two touching pins that are two route nets, or one connected and one not (silicon
                                   joins them: a short / an unlisted connection);
      route_pair_not_one_bound_net : a route net holds pins the bound netlist keeps apart (e.g. a block's S_i and S_o)
                                     or connects only in part (a net it leaves open on every pin is counted, not fatal);
      touching_not_one_bound_net : two touching pins the bound netlist keeps apart (short or bit permutation).
    Reported, not fatal: bound nets between instances that the route netlist does not carry (die clock / infra that
    another kit step builds).  -> report dict; verdict PASS / FAIL."""
    if pairs is None:
        pairs = touching_pairs(die_shapes(inst, macros))
    optional = {n for n, (m, *_) in inst.items()
                if bound is not None and m.startswith(BOUND_OPTIONAL_MACRO) and n not in bound.inst}

    def bbit(p):
        alias = BOUND_PIN_ALIAS.get((inst[p[0]][0], p[1]))
        return bound.bit(p[0], alias or p[1])
    abut = Union()
    bad = collections.defaultdict(list)
    joined = unconnected = 0
    for a, b in sorted(pairs):
        abut.union(a, b)
        x, y = route.bit(*a), route.bit(*b)
        if x != y:
            bad["touching_not_one_route_net"].append([_loc(a), _loc(b), repr(x), repr(y)])
        elif x is None:
            unconnected += 1
        else:
            joined += 1
        if bound is not None and a[0] not in optional and b[0] not in optional:
            u, v = bbit(a), bbit(b)
            if u != v:
                bad["touching_not_one_bound_net"].append([_loc(a), _loc(b), repr(u), repr(v)])
    for (n, port), bits in sorted(route.pins.items()):
        if n not in inst:
            continue
        pins = macros[inst[n][0]]["pins"]
        for k, b in enumerate(bits):
            if b is not None and f"{port}[{k}]" not in pins and not (k == 0 and port in pins):
                bad["route_pin_not_in_abstract"].append([f"{n}.{port}[{k}]", inst[n][0], repr(b), ""])
    nets = _nets(route, inst, macros)
    rep = dict(instances=len(inst), touching_pairs=len(pairs), pairs_joined=joined, pairs_both_unconnected=unconnected,
               wire_demand=wire_demand(nets, abut, inst, macros))
    if bound is not None:
        miss = sorted(set(inst) - set(bound.inst) - optional)
        rep["route_anchors_not_in_bound"] = len(optional)
        if miss:
            bad["instance_not_in_bound"] = [[n] for n in miss]
        unused = 0
        for ps in nets.values():
            ps = [p for p in ps if p[0] not in optional]
            if not ps:
                continue
            seen = [bbit(p) for p in ps]
            if all(u is None for u in seen):     # pins of a plan port the bound RTL leaves open on every end (spare bits)
                unused += len(ps) > 1
                continue
            for p, u in zip(ps[1:], seen[1:]):
                if u != seen[0] or u is None:
                    bad["route_pair_not_one_bound_net"].append([_loc(ps[0]), _loc(p), repr(seen[0]), repr(u)])
        rep["route_nets_unused_in_bound"] = unused
        absent = collections.Counter()
        for ps in _nets(bound, {n: v for n, v in inst.items() if n not in optional}, macros).values():
            if len({p[0] for p in ps}) < 2:
                continue
            r = {route.bit(*p) for p in ps}
            if len(r) != 1 or None in r:
                absent[re.sub(r"\d+", "#", pin_class(ps[0][1]))] += 1
        # bound connections between instances on pins the abstracts do not have at all (infra left out of the kit)
        lost = collections.defaultdict(set)
        for (n, port), bits in bound.pins.items():
            if n not in inst:
                continue
            pins = macros[inst[n][0]]["pins"]
            for k, b in enumerate(bits):
                if b is None or b[0] == "const":
                    continue
                here = f"{port}[{k}]" in pins or (k == 0 and port in pins)
                lost[bound.uf.find(b)].add((n, port, here))
        gone = collections.Counter()
        for ps in lost.values():
            if len({p[0] for p in ps}) > 1:
                for n, port, here in ps:
                    if not here:
                        gone[re.sub(r"\d+", "#", port)] += 1
        rep["bound_pins_not_in_abstracts"] = sum(gone.values())
        rep["bound_pins_not_in_abstracts_classes"] = dict(gone.most_common(30))
        rep["bound_nets_not_in_route"] = sum(absent.values())
        rep["bound_nets_not_in_route_classes"] = dict(absent.most_common(30))
    rep["mismatches"] = {k: len(v) for k, v in bad.items()}
    rep["mismatch_examples"] = {k: v[:examples] for k, v in bad.items()}
    rep["verdict"] = "FAIL" if bad else "PASS"
    return rep


def check_kit(kit, route_text=None, bound_text=None, extra_place=None):
    """check() of a written kit (abstracts + grt/grt.tcl placements + grt/route.v)."""
    route, inst, macros = kit_geometry(kit, route_text)
    return check(inst, macros, route, Top(bound_text) if bound_text is not None else None)


_RESET_PIN = re.compile(r"\.(arst_n|rst_n|rst_o_\d+|start_i|start_o_\d+)(\[\d+\])?$")


def reset_parent_only(rep):
    """True when the only mismatch is the die reset / start wavefront taking another parent than the bound top (every
    listed pin is a reset or start pin of a route net).  No pins touch: not a short; release order is a latency matter
    (advisory, OWNER 12-06).  The mismatch stays in netlist_report.json."""
    bad = rep.get("mismatches") or {}
    if set(bad) != {"route_pair_not_one_bound_net"}:
        return False
    ex = rep["mismatch_examples"]["route_pair_not_one_bound_net"]
    return len(ex) == bad["route_pair_not_one_bound_net"] and all(
        _RESET_PIN.search(e[0]) and _RESET_PIN.search(e[1]) and _cluster(e[0]) == _cluster(e[1]) for e in ex)


def _cluster(pin):
    """instance name without its last _part: sl_E1_ctl.arst_n -> sl_E1"""
    return pin.split(".", 1)[0].rsplit("_", 1)[0]


def require(rep):
    if rep["verdict"] != "PASS" and reset_parent_only(rep) and not os.environ.get("OT_LATENCY_STRICT"):
        print(f"ABUT_ADVISORY reset/start wavefront parent differs from the bound top: {rep['mismatches']}", flush=True)
        return rep
    if rep["verdict"] != "PASS":
        lines = [f"{k}: {n} pairs, e.g. " + "; ".join(" | ".join(e[:4]) for e in rep["mismatch_examples"][k][:5])
                 for k, n in rep["mismatches"].items()]
        raise AbutMismatch("abutment netlist mismatch (pin geometry vs netlist):\n  " + "\n  ".join(lines), rep)
    return rep


# ------------------------------------------------------------------------------------------------ census
def kit_geometry(kit, route_text=None):
    """(route netlist, instances {name: (master, origin nm, orient)}, macros) of a die_trial kit
    (grt/route.v, grt/grt.tcl ot_place + read_lef abstracts)."""
    kit = Path(kit)
    route = Top(route_text if route_text is not None else (kit / "grt" / "route.v").read_text())
    tcl = (kit / "grt" / "grt.tcl").read_text()
    place = {m[0]: ((round(float(m[1]) * 1000), round(float(m[2]) * 1000)), m[3])
             for m in re.findall(r"(?m)^ot_place\s+(\S+)\s+([-\d.]+)\s+([-\d.]+)\s+(\S+)", tcl)}
    macros = {}
    for leaf in re.findall(r"(?m)^read_lef\s+/work/abstracts/(\S+)", tcl):
        macros.update(lef_macros((kit / "abstracts" / leaf).read_text()))
    inst = {}
    for n, m in route.inst.items():
        if n not in place:
            raise ValueError("instance without a placement: " + n)
        inst[n] = (m, *place[n])
    return route, inst, macros


def pin_class(pin):
    return re.sub(r"\[\d+\]$", "", pin)


def census(inst, macros, top, pairs=None, examples=40):
    """touching pairs against `top` + the logical nets that touching does not realise."""
    if pairs is None:
        pairs = touching_pairs(die_shapes(inst, macros))
    c = collections.Counter()
    ex = collections.defaultdict(list)
    by_type = collections.defaultdict(collections.Counter)
    abut = Union()
    for a, b in sorted(pairs):
        abut.union(a, b)
        x, y = top.bit(*a), top.bit(*b)
        da, db = macros[inst[a[0]][0]]["pins"][a[1]]["dir"], macros[inst[b[0]][0]]["pins"][b[1]]["dir"]
        if da == db == "OUTPUT":
            c["output_output"] += 1
        if x is None and y is None:
            k = "iii_both_unconnected"
        elif x is None or y is None:
            o = y if x is None else x
            k = "iii_one_unconnected_other_const" if o[0] == "const" else "iii_one_unconnected"
        elif x == y:
            k = "i_same_net"
        elif x[0] == "const" or y[0] == "const":
            k = "iii_tied_constant" if x[0] != y[0] else "ii_two_constants"
        else:
            k = "ii_different_nets_SHORT"
        c[k] += 1
        key = f"{pin_class(a[1])} | {pin_class(b[1])}"
        by_type[k][key] += 1
        if len(ex[k]) < examples:
            ex[k].append([list(a), list(b), repr(x), repr(y)])
    # logical nets among instance pins
    nets = collections.defaultdict(list)
    for n, (m, *_) in inst.items():
        for pin in macros[m]["pins"]:
            b = top.bit(n, pin)
            if b is not None and b[0] != "const":
                nets[b].append((n, pin))
    nc = collections.Counter()
    open_ex = collections.defaultdict(list)
    openk = collections.Counter()
    for b, ps in nets.items():
        if len(ps) < 2:
            nc["single_instance_pin"] += 1
            continue
        if len({p[0] for p in ps}) == 1:
            nc["intra_instance_only"] += 1
            openk["intra " + pin_class(ps[0][1])] += 1
            continue
        groups = len({abut.find(p) for p in ps})
        if groups == 1:
            nc["realised_by_abutment"] += 1
        else:
            k = "needs_die_wire"
            nc[k] += 1
            key = re.sub(r"\d+", "#", b[0])
            openk[key] += 1
            if len(open_ex[key]) < 3:
                open_ex[key].append([list(p) for p in ps[:4]])
    return dict(touching_pairs=len(pairs), pairs=dict(c),
                pair_classes={k: dict(v.most_common(25)) for k, v in by_type.items()}, examples=dict(ex),
                nets=dict(nc), die_wire_name_classes=dict(openk.most_common(60)), die_wire_examples=dict(list(open_ex.items())[:40]))


def intra_instance_nets(top, inst, macros):
    """nets of `top` that join an input and an output pin of ONE instance (and which other instances they reach)."""
    nets = collections.defaultdict(list)
    for n, (m, *_) in inst.items():
        for pin, p in macros[m]["pins"].items():
            b = top.bit(n, pin)
            if b is not None and b[0] != "const":
                nets[b].append((n, pin, p["dir"]))
    out = {}
    for b, ps in nets.items():
        d = collections.defaultdict(set)
        for n, _, dr in ps:
            d[n].add(dr)
        loop = [n for n, s in d.items() if {"INPUT", "OUTPUT"} <= s]
        if loop:
            out[b] = (loop, len(d), ps)
    return out


# ------------------------------------------------------------------------------------------------ GRT guides
def guide_lengths(path):
    """{net: (wire length um, via-free guide rects)} from an OpenROAD route guide (long side minus one gcell per box:
    the centre-line length of a straight guide box; coordinates in DBU = nm)."""
    out = {}
    net, total = None, 0.0
    with open(path) as fh:
        for line in fh:
            t = line.split()
            if not t:
                continue
            if t[0] == "(":
                total = 0.0
            elif t[0] == ")":
                out[net.replace("\\", "")] = total
                net = None
            elif len(t) == 5:
                x0, y0, x1, y1 = (int(v) for v in t[:4])
                w, h = x1 - x0, y1 - y0
                total += max(0, max(w, h) - min(w, h)) / 1000.0
            else:
                net = line.strip()
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["census", "check"])
    ap.add_argument("--kit", required=True)
    ap.add_argument("--netlist", help="census: the logical netlist of record (bound die top or die_top.v)")
    ap.add_argument("--bound-top", help="check: the bound die top the route netlist must agree with")
    ap.add_argument("--guide")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "check":
        rep = check_kit(a.kit, bound_text=Path(a.bound_top).read_text() if a.bound_top else None)
        Path(a.out).write_text(json.dumps(rep, indent=1) + "\n")
        print(json.dumps({k: v for k, v in rep.items() if k != "mismatch_examples"}, indent=1))
        return 0 if rep["verdict"] == "PASS" else 1
    if not a.netlist:
        ap.error("census needs --netlist")
    route, inst, macros = kit_geometry(a.kit)
    top = Top(Path(a.netlist).read_text())
    missing = sorted(set(inst) - set(top.inst))
    extra = sorted(set(top.inst) - set(inst))
    pairs = touching_pairs(die_shapes(inst, macros))
    rep = dict(kit=str(a.kit), netlist=str(a.netlist), instances=len(inst), netlist_instances=len(top.inst),
               instances_not_in_netlist=len(missing), instances_not_in_netlist_ex=missing[:20],
               netlist_only=len(extra), netlist_only_ex=extra[:20])
    rep["bound"] = census(inst, macros, top, pairs)
    r = census(inst, macros, route, pairs)
    rep["route_v"] = r
    for name, t in (("bound", top), ("route_v", route)):
        loops = intra_instance_nets(t, inst, macros)
        rep[name]["intra_instance_in_out_nets"] = len(loops)
        rep[name]["intra_instance_in_out_only_one_inst"] = sum(1 for v in loops.values() if v[1] == 1)
        rep[name]["intra_examples"] = [[repr(k), [list(p) for p in v[2][:6]]] for k, v in list(loops.items())[:6]]
    if a.guide:
        gl = guide_lengths(a.guide)
        loops = intra_instance_nets(route, inst, macros)
        names = collections.defaultdict(set)
        for b, v in loops.items():
            names[f"{b[0]}[{b[1]}]" if route.width.get(b[0], 1) > 1 else b[0]] = v
        agg = collections.defaultdict(lambda: [0, 0.0])
        for net, um in gl.items():
            if net in names:
                k = "intra_only_nets" if names[net][1] == 1 else "intra_plus_hop_nets"
            elif net.startswith(("ft_", "ch_")):
                k = "other_ft_ch_nets"
            else:
                k = "other_nets_" + re.split(r"[_\[]", net)[0]
            agg[k][0] += 1
            agg[k][1] += um
        rep["guide"] = dict(path=a.guide, nets=len(gl), total_um=round(sum(gl.values()), 1),
                            classes={k: dict(nets=v[0], um=round(v[1], 1)) for k, v in sorted(agg.items())})
    Path(a.out).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps({k: (v if not isinstance(v, dict) else {q: w for q, w in v.items()
          if q in ("touching_pairs", "pairs", "nets", "intra_instance_in_out_nets",
                   "intra_instance_in_out_only_one_inst", "total_um", "classes")}) for k, v in rep.items()}, indent=1))


if __name__ == "__main__":
    sys.exit(main())
