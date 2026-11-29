#!/usr/bin/env python3
"""leaf_leg_exact.py -- EXACT per-bit leg checker for the S81 xr leaf lanes (PROP-LEG-EXACT 11-28).

WHY.  A leaf-lane station row (leafdn_o*, leafup_i* of the dsdv_slice_*_C types) is 595 / 668 bits wide.  The kit seats it as ONE
horizontal row: kit_istations.ordered_station_row puts ten consecutive bits per site, 60 / 67 sites spread over x +- 90 um around
the plan centre (clamped to 2 um inside the outline), LSB at the WEST end.  Every bit of a lane meets ONE specific pin of the xr
hard core (u_c.u_xr: sw_d, c_d, g_d, rb_d on leafdn; e_c, e_d, lo_d, p_d on leafup).  Judging a row by "centre + half a row" is up
to 200 um coarser than the bit-true leg.  This module computes the Manhattan leg of EVERY hop of EVERY bit.

MODEL (what is parsed / assumed -- see LIMITATIONS)
  chain (OUT lane, leafdn):  xr pin(bit) -> s0 -> s1 -> ... -> s{n-1} -> face(bit)         s0 is the station next to the launching core
  chain (IN  lane, leafup):  face(bit) -> s0 -> s1 -> ... -> s{n-1} -> xr pin(bit)         s0 is the station next to the face
  * stage order = KIT order: an OUT row is reversed (regs_um read backwards) exactly as native_istations.source_entries does, i.e.
    when capture == 'face flop', launch != 'face flop' and face_first() holds (to_um NOT within 2 um of the outline while from_um
    is); an IN row is used as written.  `kit_order_given=True` skips the rule (regs_um already in kit order).
  * bit b sits in group g = b // 10 of every row wider than 256 bits on an N/S face: x = lo + (hi - lo) * g / (G - 1), G = ceil(W/10),
    [lo, hi] = [max(2, cx - 90), min(outline_w - 2, cx + 90)], y = row y; narrower rows / E-W faces: one point (cx, cy) for all bits.
    W is the BOUND lane width (RTL: output [W:0], epoch at W), not the plan bus width.
  * face(bit): the bus window_um spread uniformly over width + 1 pins (epoch), lsb_low ascending, on the outline edge of the face
    (schema.pin_positions snaps to tracks: error < 1 um).
  * pin(bit): the true pin coordinate of the xr pin the bit meets (bit map from the BOUND RTL, below), xr-local table of the pins
    json, placed with the xr origin_um and orient (R0 / MX / MY / R180) on the xr outline.
  * hops reported separately: 'pin' (xr pin <-> its station), 'inner' (station -> station), 'face' (station <-> face pin).
    A relay between the stage chain and the pin (u_d1_*, u_y_xd_*, u_d3_*: bit map `relay` = flops in series) splits that leg: with
    relay_credit=True (DEFAULT; relay_mid.tcl seats relays at equal arcs, and it reproduces the independent reviewer's bit-true c085
    numbers to the um) the pin leg is divided by relay + 1; relay_credit=False reports the direct pin <-> station Manhattan leg
    (`pin_direct_um` in a row reports it either way).
  * bits whose source is not the xr (cap core, constants, rst) have no pin hop; their inner / face hops are still checked.

BIT MAP (read_bit_map): parsed from the bound RTL text (comments stripped, statements split on ';').  Understood: `assign LHS = {concat}`
(identifiers, [i], [h:l], N'b..., {N{..}} replication; any other operator makes the LHS bits opaque), registers = any instance with
.d() and .q() ports (ot_dp_st / ot_dp_dly / ...; relay depth = .D(), chain registers u_bin_ u_bout_ u_lpad_ u_ist_ are NOT relays),
instance port connections (.port(expr)), declarations (input/output/wire/reg).  OUT lane bit b: traced backwards from <bus>[b] through
registers and assigns to the first undriven net bit that is a port connection of the xr instance (module in xr_modules or instance
name ending _u_xr) -> (port, index).  IN lane bit b: every xr input port bit whose net is driven is traced backwards to a module input
bit <bus>[b] (one lane bit may feed several pins).  When the RTL has no per-bit assign for a lane (bus undeclared / nothing reaches
the xr), name_ordered_map() takes the pins json: lane ports in a fixed order (leafdn: g_d rb_d sw_d c_d; leafup: e_c e_d lo_d p_d),
sw_d / lo_d / e_d / p_d split evenly over the lanes of that prefix by lane index; the lane record then says
`"source": "name-order(fallback)"` and every output prints it.  The fallback is a rough placeholder, never a sign-off number.

API (stdlib only, import-safe; coordinates are the TYPE frame of the plan: die y up, face N = y = H)
  XrPins.load(pins_json)                       xr pin table, xr-local (x, y) per (port, idx)
  read_bit_map(rtl_text, buses, xr_modules=None) -> {"module", "xr_inst", "xr_module", "lanes": {bus: lane}}
        buses = {bus: "in" | "out"}; lane = {"dir", "width", "source", "bits": [[[port, idx, relay], ...] per bit], "kinds": [...],
        "pad": {"W", "D"} | None, "ist_stages": n}
  bit_map_for_type(type_dict, rtl_dir_or_file, xr_pins) -> bit map for the leaf buses of a type (RTL, else fallback per lane)
  legs(type_dict, bit_map, xr_pins, limit=405.0, lanes=None, relay_credit=True, in_model="plan", xr_origin=None, xr_orient=None,
       overrides=None, detail=False) -> {"type", "limit_um", "xr", "rows": {conn: row}, "summary"}
        row = {worst_um, worst_bit, worst_hop, worst_by_kind{pin,inner,face}, hops[{name, worst_um, worst_bit}], n_over, over[{bit, leg_um,
        hop}], stations (kit order), reversed, map_source, mode, warnings, ...}; detail=True adds "leg_um" per bit.
  LegModel(type_dict, bit_map, xr_pins, ...)   precomputed model; .row(conn, ...) per-bit result, .worst_leg_um(conn, ...) fast path
  worst_leg_um(type_dict, conn_name, regs_um=None, xr_origin=None, xr_orient=None, *, bit_map=None, xr_pins=None, which="all",
               detail=False, from_um=None, to_um=None, kit_order_given=False, frame_flip=False) -> um
        The generator adapter: exact worst bit leg of the row `conn_name` (e.g. "bus:leafdn_o0" or "leafdn_o0") for candidate station
        sites regs_um (plan form, kit rule applied) and the xr origin / orient (defaults: the type's own).  which = "all" | "pin" |
        "inner" | "face".  Call configure(bit_map, xr_pins) once (or pass them on the first call); the model of a type dict object is
        cached, bit map / pin offsets / group extremes are precomputed, one call costs O(groups x stations), no RTL parsing.
        frame_flip=True: regs_um / xr_origin are in xr_lib.Frame's canonical frame (y' = H - y for an MX xr).
  configure(bit_map, xr_pins, **model_kw)      defaults for worst_leg_um
  generator use:
        import leaf_leg_exact as LLE
        pins = LLE.XrPins.load(pins_json); bm = LLE.bit_map_for_type(type_dict, bound_rtl_dir, pins); LLE.configure(bm, pins)
        um = LLE.worst_leg_um(type_dict, "bus:leafdn_o0", regs_um=cand_regs, xr_origin=(x, y), xr_orient="R0")   # every call: ~0.3 ms
        # the station entry (capture / launch / from_um / to_um, hence the kit reversal rule) is read live from type_dict; only regs_um,
        # from_um / to_um and the xr origin / orient are overridden per call, so a generator may edit the type dict in place between calls.

CLI   python3 -I leaf_leg_exact.py check PLAN --type T --rtl DIR [--pins FILE | --pins-root DIR] [--json OUT] [--limit 405]
          [--lanes leafdn,leafup] [--no-relay-credit] [--in-model plan|bound] [--detail] [--strict]
      PLAN = plan json (partition_types), scope json (types) or {type: dict}; DIR = bind output dir (rtl/<module>.sv) or the .sv file.
      Prints per row the worst leg (bit, hop), the worst of each hop kind and the number of bits over the limit.

LIMITATIONS  (1) IN lanes: in_model="plan" (default) seats the plan's stations as ordered rows; the kit instead realises a bound lane pad
(u_lpad_<bus>, ot_dp_dly D) as D POINT registers at packed_sites() -- in_model="bound" models that (lane["pad"] from the RTL) and warns
when D < the planned station count (longer real hops).  (2) A relay's own seat is not modelled (see relay_credit).  (3) Non-plain rows
(bit_route / bit_sites_um / sites=float) are computed on the plain model and warned.  (4) The face flop is taken on the edge at its pin.
(5) Bit-map tracing needs the BOUND RTL; a re-floored plan keeps lane widths, so the RTL of the plan it was derived from is a proxy.
"""
import json
import os
import re
import sys
from collections import defaultdict

LIMIT_UM = 405.0
GROUP = 10                    # kit_istations.ordered_station_row: ten adjacent bits per site
HALF_SPAN_UM = 90.0           # row x +- 90 um
EDGE_MARGIN_UM = 2.0          # row clamped 2 um inside the outline
ORDERED_MIN_WIDTH = 256       # width <= 256 (or E/W face): one point
LANE_PREFIXES = ("leafdn", "leafup")
CHAIN_PREFIXES = ("u_bin_", "u_bout_", "u_lpad_", "u_ist_")      # lane chain registers, not relays
FALLBACK_PORTS = {"leafdn": ("g_d", "rb_d", "sw_d", "c_d"), "leafup": ("e_c", "e_d", "lo_d", "p_d")}
SPLIT_PORTS = ("sw_d", "lo_d", "e_d", "p_d")


# ------------------------------------------------------------------------------------------------ geometry helpers
def md(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def orient_point(pt, orient, w, h):
    """xr-local point -> offset from the placed lower-left of the xr box (box w x h after orient; R90 family unsupported)"""
    o = orient or "R0"
    x, y = pt
    if o == "R0":
        return (x, y)
    if o == "MX":
        return (x, h - y)
    if o == "MY":
        return (w - x, y)
    if o == "R180":
        return (w - x, h - y)
    raise ValueError("unsupported xr orient %r (R0 / MX / MY / R180)" % (orient,))


def face_first(e, typ, tol=2.0):
    """native_istations.face_first: True unless the entry is provably written core -> face (to_um on the outline, from_um inside)"""
    o = typ.get("outline_um")
    a, z = e.get("from_um"), e.get("to_um")
    if not o or not a or not z:
        return True
    edge = lambda p: min(p[0], p[1], o[0] - p[0], o[1] - p[1]) <= tol
    return not (edge(z) and not edge(a))


def kit_order(entry, typ, direction):
    """(regs [(x, y)] in the order the kit seats stage 0..n-1, reversed?) -- native_istations.source_entries for OUT rows, as written for IN"""
    regs = [tuple(map(float, p)) for p in entry.get("regs_um") or []]
    if direction == "out" and entry.get("capture") == "face flop" and entry.get("launch") != "face flop" and face_first(entry, typ):
        return regs[::-1], True
    return regs, False


def merged_entry(typ, conn):
    """the ONE row the kit seats for a bus (kit_istations.bus_entries: per-core rows merge to the deepest chain, bits-weighted centroid)"""
    es = [e for e in typ.get("internal_stations") or [] if e.get("conn") == conn and not e.get("core") and e.get("regs_um")]
    if not es:
        return None
    if len(es) == 1 or any(e.get("bit_route") or "bit_sites_um" in e or "face_bit_sites_um" in e for e in es):
        return es[0]
    n = max(len(e["regs_um"]) for e in es)
    deep = [e for e in es if len(e["regs_um"]) == n]
    w = sum(int(e.get("bits", 1)) for e in deep)
    regs = [[round(sum(e["regs_um"][j][k] * int(e.get("bits", 1)) for e in deep) / w, 3) for k in (0, 1)] for j in range(n)]
    return dict(deep[0], regs_um=regs)


def row_x_sites(width, cx, outline_w):
    """x of group 0..G-1 of an ordered row (kit_istations.ordered_station_row)"""
    groups = (width + GROUP - 1) // GROUP
    lo, hi = cx - HALF_SPAN_UM, cx + HALF_SPAN_UM
    if outline_w:
        lo, hi = max(EDGE_MARGIN_UM, lo), min(float(outline_w) - EDGE_MARGIN_UM, hi)
    if hi < lo:
        raise ValueError("wide station row has no legal horizontal outline span")
    return [lo + (hi - lo) * g / (groups - 1) for g in range(groups)]


def packed_sites(regs, depth):
    """kit_istations.packed_sites: [(register j, planned site index)] of a packed receiver delay of `depth` registers"""
    n = len(regs)
    if depth >= n:
        return [(j, j) for j in range(n)]
    return [(j, round((j + 1) * (n + 1) / (depth + 1)) - 1) for j in range(depth)]


def face_coords(bus, nbits):
    """along-face coordinate of the face pin of bits 0..nbits-1 (window spread over width + 1 pins, lsb_low ascending)"""
    a, b = sorted(bus["window_um"])
    npins = int(bus["width"]) + 1
    nl = max(1, len(bus.get("layers") or [1]))
    desc = bus.get("order", "lsb_low") == "lsb_high"
    out = []
    for i in range(nbits):
        t = (i + 0.5 * nl) / npins
        out.append(b - (b - a) * t if desc else a + (b - a) * t)
    return out


def face_edge(face, outline):
    w, h = outline
    return {"N": h, "S": 0.0, "E": w, "W": 0.0}[face]


# ------------------------------------------------------------------------------------------------ xr pins
_PIN_RE = re.compile(r"^(.*?)(?:\[(\d+)\])?$")


class XrPins:
    """xr pin table, xr-LOCAL coordinates: {(port, idx): (x, y)}"""

    def __init__(self, pins):
        self.xy = {}
        self.count = defaultdict(int)
        for p in pins:
            m = _PIN_RE.match(p["name"])
            port, idx = m.group(1), int(m.group(2)) if m.group(2) is not None else 0
            self.xy[(port, idx)] = (float(p["x"]), float(p["y"]))
            self.count[port] += 1

    @classmethod
    def load(cls, path):
        d = json.load(open(path))
        return cls(d["pins"] if isinstance(d, dict) else d)

    def get(self, port, idx):
        return self.xy.get((port, idx))


# ------------------------------------------------------------------------------------------------ RTL reader
_COMMENT = re.compile(r"//[^\n]*|/\*.*?\*/", re.S)
_TOK = re.compile(r"\s*(\d+\s*'\s*[sS]?[bBoOdDhH]\s*[0-9a-fA-FxXzZ_?]+|[A-Za-z_][\w$]*|\d+|[{}\[\]:,])")
_KW = {"module", "endmodule", "assign", "always", "initial", "generate", "endgenerate", "parameter", "localparam", "genvar", "function",
       "endfunction", "task", "endtask", "if", "else", "for", "case", "begin", "end", "wire", "reg", "logic", "input", "output", "inout",
       "defparam", "specify", "timescale", "default_nettype"}
_INST = re.compile(r"^\s*([A-Za-z_]\w*)\s*(#\s*\(.*?\))?\s*([A-Za-z_]\w*)\s*\((.*)\)\s*$", re.S)
_DECL1 = re.compile(r"\s*(input|output|inout|wire|reg|logic)\b(?:\s+(?:wire|reg|logic))?\s*(?:\[\s*(\d+)\s*:\s*(\d+)\s*\])?\s*(.*)$", re.S)
_DECL = re.compile(r"\b(input|output|inout|wire|reg|logic)\b(?:\s+(?:wire|reg|logic))?\s*(?:\[\s*(\d+)\s*:\s*(\d+)\s*\])?\s*([A-Za-z_]\w*)")


def _tokens(s):
    out, pos = [], 0
    s = s.strip()
    while pos < len(s):
        m = _TOK.match(s, pos)
        if not m:
            return None
        out.append(re.sub(r"\s+", "", m.group(1)))
        pos = m.end()
    return out


def _split_top(s):
    parts, depth, cur = [], 0, []
    for ch in s:
        if ch in "({[":
            depth += 1
        elif ch in ")}]":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    if "".join(cur).strip():
        parts.append("".join(cur))
    return parts


class Netlist:
    """bit-level view of one bound module: driver[(net, idx)], portconn[(net, idx)], regs, declarations"""

    def __init__(self, text, xr_modules=None, xr_inst=None):
        self.decl = {}                        # name -> (hi, lo)
        self.inputs = set()
        self.driver = {}                      # (net, idx) -> ("net", ref) | ("reg", inst, depth, ref|None) | ("const",) | ("opaque",)
        self.portconn = defaultdict(list)     # (net, idx) -> [(inst, module, port, j)]
        self.insts = {}                       # inst -> (module, {port: [bit refs LSB first]})
        self.module = None
        self.xr_modules = set(xr_modules or ())
        self.xr_inst_name = xr_inst
        code = _COMMENT.sub(" ", text)
        m = re.search(r"\bmodule\s+(\w+)", code)
        self.module = m.group(1) if m else None
        stmts = code.split(";")
        for s in stmts:                       # declarations first (widths are needed to parse any expression)
            single = _DECL1.match(s)
            if single and not s.lstrip().startswith("module"):          # `wire [h:l] a, b, c;`
                kind, hi, lo, rest = single.groups()
                found = [(kind, hi, lo, re.match(r"\s*([A-Za-z_]\w*)", part).group(1)) for part in _split_top(rest) if re.match(r"\s*([A-Za-z_]\w*)", part)]
            else:                                                       # module header: one keyword per port
                found = [d.groups() for d in _DECL.finditer(s)]
            for kind, hi, lo, name in found:
                if name in _KW:
                    continue
                self.decl.setdefault(name, (int(hi), int(lo)) if hi is not None else (0, 0))
                if kind == "input":
                    self.inputs.add(name)
        for s in stmts:
            self._stmt(s)

    # -- expressions -> bit refs, MSB first; None = unparsable
    def expr(self, s):
        toks = _tokens(s)
        if not toks:
            return None
        try:
            bits, i = self._items(toks, 0, top=True)
        except (IndexError, ValueError, KeyError):
            return None
        return bits if i == len(toks) else None

    def _items(self, toks, i, top=False):
        if top and toks[i] != "{":
            return self._term(toks, i)
        if toks[i] == "{":
            i += 1
        out = []
        while True:
            t = toks[i]
            if re.fullmatch(r"\d+", t) and toks[i + 1] == "{":
                inner, j = self._items(toks, i + 2)
                out += inner * int(t)
                i = j
            elif t == "{":
                inner, i = self._items(toks, i)
                out += inner
            else:
                b, i = self._term(toks, i)
                out += b
            if toks[i] == ",":
                i += 1
                continue
            if toks[i] == "}":
                return out, i + 1
            raise ValueError("concat")

    def _term(self, toks, i):
        t = toks[i]
        m = re.match(r"(\d+)'[sS]?[bBoOdDhH]", t)
        if m:
            return [None] * int(m.group(1)), i + 1
        if re.fullmatch(r"\d+", t):
            return [None] * 32, i + 1
        if not re.match(r"[A-Za-z_]", t):
            raise ValueError("term")
        hi, lo = self.decl.get(t, (0, 0))
        i += 1
        if i < len(toks) and toks[i] == "[":
            a = int(toks[i + 1])
            if toks[i + 2] == "]":
                return [(t, a)], i + 3
            if toks[i + 2] == ":" and toks[i + 4] == "]":
                b = int(toks[i + 3])
                return [(t, k) for k in (range(a, b - 1, -1) if a >= b else range(a, b + 1))], i + 5
            raise ValueError("select")
        return [(t, k) for k in (range(hi, lo - 1, -1) if hi >= lo else range(hi, lo + 1))], i

    def _stmt(self, s):
        s = re.sub(r"^\s*(?:(?:end|begin)\b\s*)+", "", s)
        w = re.match(r"\s*(\w+)", s)
        if not w:
            return
        head = w.group(1)
        if head == "assign":
            m = re.match(r"\s*assign\s+(.*?)\s*=\s*(.*)$", s, re.S)
            if m:
                self._assign(m.group(1), m.group(2))
            return
        if head in ("wire", "reg", "logic") and "=" in s and "(" not in s.split("=")[0]:
            m = re.match(r"\s*(?:wire|reg|logic)\s*(?:\[[^\]]*\])?\s*([A-Za-z_]\w*)\s*=\s*(.*)$", s, re.S)
            if m:
                self._assign(m.group(1), m.group(2))
            return
        if head in _KW:
            return
        m = _INST.match(s)
        if not m or "." not in m.group(4):
            return
        mod, params, inst, body = m.group(1), m.group(2) or "", m.group(3), m.group(4)
        ports = {}
        for item in _split_top(body):
            pm = re.match(r"^\s*\.(\w+)\s*\((.*)\)\s*$", item, re.S)
            if pm:
                ports[pm.group(1)] = pm.group(2)
        bits = {}
        for p, e in ports.items():
            b = self.expr(e) if e.strip() else []
            bits[p] = list(reversed(b)) if b is not None else None
        self.insts[inst] = (mod, bits)
        if "d" in bits and "q" in bits and bits["d"] is not None and bits["q"] is not None:
            dm = re.search(r"\.D\(\s*(\d+)\s*\)", params)
            depth = int(dm.group(1)) if dm else 1
            for k, qb in enumerate(bits["q"]):
                if qb is not None:
                    self.driver[qb] = ("reg", inst, depth, bits["d"][k] if k < len(bits["d"]) else None)
            return
        for p, bl in bits.items():
            if bl is None:
                continue
            for j, bref in enumerate(bl):
                if bref is not None:
                    self.portconn[bref].append((inst, mod, p, j))

    def _assign(self, lhs, rhs):
        L, R = self.expr(lhs), self.expr(rhs)
        if L is None:
            return
        L = list(reversed(L))
        if R is None:
            for lb in L:
                if lb is not None:
                    self.driver[lb] = ("opaque",)
            return
        R = list(reversed(R))
        for k, lb in enumerate(L):
            if lb is None:
                continue
            rb = R[k] if k < len(R) else None
            self.driver[lb] = ("net", rb) if rb is not None else ("const",)

    # -- tracing
    def is_xr(self, inst, mod):
        return mod in self.xr_modules or inst == self.xr_inst_name or (not self.xr_modules and inst.endswith("_u_xr"))

    def trace_back(self, bit):
        """-> (kind, info, relay): kind 'xr' info (inst, port, j) | 'other' (inst, module, port, j) | 'input' (net, idx) | 'const' | 'opaque' | 'undriven'"""
        relay = 0
        for _ in range(100000):
            d = self.driver.get(bit)
            if d is None:
                if bit[0] in self.inputs:
                    return "input", bit, relay
                pcs = self.portconn.get(bit) or []
                for inst, mod, port, j in pcs:
                    if self.is_xr(inst, mod):
                        return "xr", (inst, port, j), relay
                if pcs:
                    inst, mod, port, j = pcs[0]
                    return "other", (inst, mod, port, j), relay
                return "undriven", bit, relay
            if d[0] == "net":
                bit = d[1]
            elif d[0] == "reg":
                _, inst, depth, src = d
                if not inst.startswith(CHAIN_PREFIXES):
                    relay += depth
                if src is None:
                    return "const", None, relay
                bit = src
            elif d[0] == "const":
                return "const", None, relay
            else:
                return "opaque", None, relay
        return "opaque", None, relay


def _lane_kind(name):
    for p in LANE_PREFIXES:
        if name.startswith(p):
            return p
    return None


def read_bit_map(rtl_text, buses, xr_modules=None, xr_inst=None):
    """bit map of the lanes `buses` ({bus: "in"|"out"}) from the bound RTL text; lanes the RTL does not resolve are absent from the result"""
    nl = Netlist(rtl_text, xr_modules=xr_modules, xr_inst=xr_inst)
    xr = [i for i, (mod, _) in nl.insts.items() if nl.is_xr(i, mod)]
    res = {"module": nl.module, "xr_inst": xr[0] if xr else None, "xr_module": nl.insts[xr[0]][0] if xr else None, "lanes": {}}
    if not xr:
        return res
    in_src = defaultdict(list)                # (bus, bit) -> [[port, idx, relay]]
    if any(d == "in" for d in buses.values()):
        for inst in xr:
            for port, bl in nl.insts[inst][1].items():
                for j, bref in enumerate(bl or []):
                    if bref is None or (bref not in nl.driver and bref[0] not in nl.inputs):
                        continue              # undriven net = an xr OUTPUT port
                    kind, info, relay = nl.trace_back(bref)
                    if kind == "input" and info[0] in buses:
                        in_src[info].append([port, j, relay])
    for bus, direction in buses.items():
        if bus not in nl.decl:
            continue
        hi, lo = nl.decl[bus]
        width = hi - lo                       # [W:0] = W data bits + epoch at W
        bits, kinds = [], []
        for b in range(width):
            if direction == "out":
                kind, info, relay = nl.trace_back((bus, b))
                if kind == "xr":
                    bits.append([[info[1], info[2], relay]])
                    kinds.append("xr")
                else:
                    bits.append([])
                    kinds.append(kind if kind != "other" else "other:" + info[1])
            else:
                lst = in_src.get((bus, b), [])
                bits.append(lst)
                kinds.append("xr" if lst else "none")
        if not any(bits):
            continue
        pad = re.search(r"\bot_dp_dly\s*#\(\s*\.W\((\d+)\)\s*,\s*\.D\((\d+)\)\s*\)\s+u_lpad_" + re.escape(bus) + r"\b", _COMMENT.sub(" ", rtl_text))
        res["lanes"][bus] = {
            "dir": direction, "width": width, "source": "rtl", "bits": bits, "kinds": kinds,
            "pad": {"W": int(pad.group(1)), "D": int(pad.group(2))} if pad else None,
            "ist_stages": len(set(re.findall(r"\bu_ist_" + re.escape(bus) + r"_(\d+)\b", rtl_text)))}
    return res


def name_ordered_map(bus, direction, width, xr_pins, n_lanes=5):
    """FALLBACK bit map when the RTL has no per-bit assign: lane ports in a fixed order, bits assigned to pins in index order"""
    kind = _lane_kind(bus)
    if kind is None:
        return None
    k = int(re.search(r"(\d+)$", bus).group(1)) if re.search(r"(\d+)$", bus) else 0
    order = []
    for port in FALLBACK_PORTS[kind]:
        cnt = xr_pins.count.get(port, 0)
        if not cnt:
            continue
        per = cnt // n_lanes if port in SPLIT_PORTS and cnt % n_lanes == 0 else cnt
        base = k * per if per != cnt else 0
        order += [(port, base + i) for i in range(per)]
    bits = [[[p, i, 0]] if t < len(order) and xr_pins.get(*order[t]) else [] for t, (p, i) in enumerate(order[:width])]
    bits += [[] for _ in range(width - len(bits))]
    return {"dir": direction, "width": width, "source": "name-order(fallback)", "bits": bits, "kinds": ["xr" if b else "none" for b in bits],
            "pad": None, "ist_stages": 0}


def find_rtl(rtl, module):
    """RTL file for a type module: a file, DIR/<module>.sv, DIR/rtl/<module>.sv"""
    if os.path.isfile(rtl):
        return rtl
    for cand in (os.path.join(rtl, module + ".sv"), os.path.join(rtl, "rtl", module + ".sv")):
        if os.path.isfile(cand):
            return cand
    raise FileNotFoundError("no bound RTL %s.sv under %s" % (module, rtl))


def leaf_buses(type_dict, prefixes=LANE_PREFIXES):
    return {b["name"]: b["dir"] for b in type_dict.get("buses", []) if b["name"].startswith(tuple(prefixes))}


def bit_map_for_type(type_dict, rtl, xr_pins, prefixes=LANE_PREFIXES):
    """bit map of the leaf buses of a type: RTL where it resolves, else the name-ordered fallback (lane source says which)"""
    buses = leaf_buses(type_dict, prefixes)
    xr = next(h for h in type_dict["hard_cores"] if h["inst"].endswith("u_xr"))
    bm = {"module": type_dict.get("module"), "xr_inst": None, "xr_module": xr.get("module"), "lanes": {}}
    if rtl:
        path = find_rtl(rtl, type_dict.get("module") or "")
        got = read_bit_map(open(path).read(), buses, xr_modules=[xr.get("module")] if xr.get("module") else None)
        bm.update(module=got["module"], xr_inst=got["xr_inst"], lanes=got["lanes"])
    plan_bus = {b["name"]: b for b in type_dict["buses"]}
    for bus, d in buses.items():
        if bus not in bm["lanes"]:
            fb = name_ordered_map(bus, d, int(plan_bus[bus]["width"]), xr_pins)
            if fb:
                bm["lanes"][bus] = fb
    return bm


# ------------------------------------------------------------------------------------------------ the model
class LegModel:
    """per-type model: bit map + pins + bus geometry precomputed once; .row() = per-bit result, .worst_leg_um() = fast exact worst"""

    def __init__(self, type_dict, bit_map, xr_pins, limit=LIMIT_UM, lanes=None, relay_credit=True, in_model="plan"):
        self.t = type_dict
        self.W, self.H = map(float, type_dict["outline_um"])
        xr = next(h for h in type_dict["hard_cores"] if h["inst"].endswith("u_xr"))
        self.xr_origin = tuple(map(float, xr["origin_um"]))
        self.xr_orient = xr.get("orient", "R0")
        self.xr_wh = tuple(map(float, xr["outline_um"]))
        self.pins, self.limit, self.relay_credit, self.in_model = xr_pins, float(limit), bool(relay_credit), in_model
        self.lanes = {}
        buses = {b["name"]: b for b in type_dict["buses"]}
        for bus, b in buses.items():
            if lanes is not None and bus not in lanes:
                continue
            if lanes is None and _lane_kind(bus) is None:
                continue
            lm = (bit_map or {}).get("lanes", {}).get(bus)
            if lm is None:
                lm = name_ordered_map(bus, b["dir"], int(b["width"]), xr_pins)
            if lm is None:
                continue
            width = int(lm["width"])
            self.lanes[bus] = dict(bus=bus, dir=b["dir"], face=b["face"], width=width, bits=lm["bits"], map_source=lm["source"],
                                   pad=lm.get("pad"), fc=face_coords(b, width), kinds=lm.get("kinds"), plan_width=int(b["width"]))
        self._off, self._ext, self._fext = {}, {}, {}

    # -- cached per-orient pin offsets / group extremes
    def _offsets(self, orient):
        if orient not in self._off:
            w, h = self.xr_wh
            per = {}
            for bus, ln in self.lanes.items():
                rows = []
                for pl in ln["bits"]:
                    one = []
                    for port, idx, relay in pl:
                        xy = self.pins.get(port, idx)
                        if xy is not None:
                            dx, dy = orient_point(xy, orient, w, h)
                            one.append((dx, dy, int(relay)))
                    rows.append(one)
                per[bus] = rows
            self._off[orient] = per
        return self._off[orient]

    def _group_of(self, ln, ordered):
        return (lambda b: b // GROUP) if ordered else (lambda b: 0)

    def _pin_ext(self, bus, orient, ordered):
        key = (bus, orient, ordered, self.relay_credit)
        if key not in self._ext:
            ln, gb = self.lanes[bus], self._group_of(self.lanes[bus], ordered)
            acc = {}
            for b, one in enumerate(self._offsets(orient)[bus]):
                for dx, dy, relay in one:
                    k = (gb(b), relay + 1 if self.relay_credit else 1)
                    s, d = dx + dy, dx - dy
                    e = acc.get(k)
                    acc[k] = [s, s, d, d] if e is None else [min(e[0], s), max(e[1], s), min(e[2], d), max(e[3], d)]
            self._ext[key] = acc
        return self._ext[key]

    def _face_ext(self, bus, ordered):
        key = (bus, ordered)
        if key not in self._fext:
            ln, gb = self.lanes[bus], self._group_of(self.lanes[bus], ordered)
            acc = {}
            for b, c in enumerate(ln["fc"]):
                g = gb(b)
                e = acc.get(g)
                acc[g] = [c, c] if e is None else [min(e[0], c), max(e[1], c)]
            self._fext[key] = acc
        return self._fext[key]

    # -- row geometry
    def _geometry(self, bus, regs_um=None, from_um=None, to_um=None, kit_order_given=False, entry=None, in_model=None):
        ln = self.lanes[bus]
        e = dict(entry or merged_entry(self.t, "bus:" + bus) or {})
        warnings = []
        if regs_um is not None:
            e["regs_um"] = [list(p) for p in regs_um]
        if from_um is not None:
            e["from_um"] = list(from_um)
        if to_um is not None:
            e["to_um"] = list(to_um)
        if any(k in e for k in ("bit_route", "bit_sites_um", "face_bit_sites_um")) or e.get("sites") == "float":
            warnings.append("row form is not plain (bit_route / bit_sites_um / sites=float): computed on the plain ordered-row model")
        if kit_order_given:
            regs, rev = [tuple(map(float, p)) for p in e.get("regs_um") or []], False
        else:
            regs, rev = kit_order(e, self.t, ln["dir"])
        ordered = ln["width"] > ORDERED_MIN_WIDTH and ln["face"] in ("N", "S")
        if (in_model or self.in_model) == "bound" and ln["dir"] == "in" and ln.get("pad"):
            D = ln["pad"]["D"]
            sites = packed_sites(regs, D)
            if D < len(regs):
                warnings.append("bound lane pad D=%d < %d planned stations: the kit seats %d point register(s) at planned sites %s" %
                                (D, len(regs), D, [k for _, k in sites]))
            regs, ordered = [regs[k] for _, k in sites], False
        xs = [row_x_sites(ln["width"], x, self.W) for x, _ in regs] if ordered else None
        return dict(regs=regs, reversed=rev, ordered=ordered, xs=xs, ys=[y for _, y in regs], warnings=warnings)

    def _site(self, geo, j, g):
        return (geo["xs"][j][g], geo["ys"][j]) if geo["ordered"] else geo["regs"][j]

    def _origin(self, xr_origin, xr_orient, frame_flip):
        o, ori = self.xr_origin, self.xr_orient
        if xr_origin is not None:
            o = tuple(map(float, xr_origin))
            if frame_flip and (xr_orient or ori) == "MX":
                o = (o[0], self.H - (o[1] + self.xr_wh[1]))
        return o, (xr_orient or ori)

    def _unflip(self, regs, frame_flip, orient):
        if frame_flip and orient == "MX" and regs is not None:
            return [[p[0], self.H - p[1]] for p in regs]
        return regs

    # -- per-bit exact result
    def row(self, conn, regs_um=None, xr_origin=None, xr_orient=None, from_um=None, to_um=None, kit_order_given=False, frame_flip=False,
            detail=False, entry=None, in_model=None):
        bus = conn[4:] if conn.startswith("bus:") else conn
        ln = self.lanes[bus]
        (ox, oy), orient = self._origin(xr_origin, xr_orient, frame_flip)
        regs_um = self._unflip(regs_um, frame_flip, orient)
        geo = self._geometry(bus, regs_um, from_um, to_um, kit_order_given, entry, in_model)
        n = len(geo["regs"])
        offs = self._offsets(orient)[bus]
        edge, axis = face_edge(ln["face"], (self.W, self.H)), "x" if ln["face"] in ("N", "S") else "y"
        out = ln["dir"] == "out"
        names = ["pin->face" if out else "face->pin"] if n == 0 else \
            (["pin->s0"] if out else ["face->s0"]) + ["s%d->s%d" % (j, j + 1) for j in range(n - 1)] + (["s%d->face" % (n - 1)] if out else ["s%d->pin" % (n - 1)])
        kind_of = ([("pin" if out else "face")] + ["inner"] * (n - 1) + [("face" if out else "pin")]) if n else ["pin"]
        hop_w = [[0.0, -1] for _ in names]
        by_kind = {"pin": [0.0, -1], "inner": [0.0, -1], "face": [0.0, -1]}
        legs_bit, over, no_pin, direct = [], [], 0, 0.0
        for b in range(ln["width"]):
            g = b // GROUP if geo["ordered"] else 0
            c = ln["fc"][b]
            fpt = (c, edge) if axis == "x" else (edge, c)
            pts = [self._site(geo, j, g) for j in range(n)]
            vals = []                                       # (hop index, value)
            pins = [(ox + dx, oy + dy, r) for dx, dy, r in offs[b]]
            if not pins:
                no_pin += 1
            if n == 0:
                for px, py, r in pins:
                    direct = max(direct, md((px, py), fpt))
                    vals.append((0, md((px, py), fpt) / (r + 1 if self.relay_credit else 1)))
            else:
                for j in range(n - 1):
                    vals.append((1 + j, md(pts[j], pts[j + 1])))
                if out:
                    vals.append((len(names) - 1, md(pts[-1], fpt)))
                    for px, py, r in pins:
                        direct = max(direct, md((px, py), pts[0]))
                        vals.append((0, md((px, py), pts[0]) / (r + 1 if self.relay_credit else 1)))
                else:
                    vals.append((0, md(fpt, pts[0])))
                    for px, py, r in pins:
                        direct = max(direct, md((px, py), pts[-1]))
                        vals.append((len(names) - 1, md((px, py), pts[-1]) / (r + 1 if self.relay_credit else 1)))
            mx = 0.0
            mh = 0
            for hi_, v in vals:
                if v > hop_w[hi_][0]:
                    hop_w[hi_] = [v, b]
                k = kind_of[hi_]
                if v > by_kind[k][0]:
                    by_kind[k] = [v, b]
                if v > mx:
                    mx, mh = v, hi_
            legs_bit.append(mx)
            if mx > self.limit:
                over.append({"bit": b, "leg_um": round(mx, 3), "hop": names[mh]})
        wi = max(range(len(names)), key=lambda i: hop_w[i][0])
        res = {
            "conn": "bus:" + bus, "bus": bus, "dir": ln["dir"], "face": ln["face"], "width": ln["width"],
            "mode": "no-row" if n == 0 else ("ordered-row" if geo["ordered"] else "point"), "map_source": ln["map_source"], "n_stations": n,
            "stations": [list(p) for p in geo["regs"]], "reversed": geo["reversed"], "bits_without_pin": no_pin,
            "worst_um": round(hop_w[wi][0], 3), "worst_bit": hop_w[wi][1], "worst_hop": names[wi],
            "worst_by_kind": {k: {"um": round(v[0], 3), "bit": v[1]} for k, v in by_kind.items()},
            "hops": [{"name": nm, "worst_um": round(w[0], 3), "worst_bit": w[1]} for nm, w in zip(names, hop_w)],
            "limit_um": self.limit, "n_over": len(over), "over": over, "warnings": list(geo["warnings"]),
            "relay_credit": self.relay_credit, "pin_direct_um": round(direct, 3)}
        if ln["pad"] and ln["dir"] == "in":
            res["lane_pad"] = ln["pad"]
            if (in_model or self.in_model) == "plan" and ln["pad"]["D"] < n:
                res["warnings"].append("bound lane pad D=%d < %d planned stations (in_model=plan judges the planned stations; "
                                       "in_model=bound judges what the kit seats)" % (ln["pad"]["D"], n))
        if detail:
            res["leg_um"] = [round(v, 3) for v in legs_bit]
        return res

    # -- fast exact worst
    def worst_leg_um(self, conn, regs_um=None, xr_origin=None, xr_orient=None, which="all", detail=False, from_um=None, to_um=None,
                     kit_order_given=False, frame_flip=False, entry=None, in_model=None):
        bus = conn[4:] if conn.startswith("bus:") else conn
        ln = self.lanes[bus]
        (ox, oy), orient = self._origin(xr_origin, xr_orient, frame_flip)
        regs_um = self._unflip(regs_um, frame_flip, orient)
        geo = self._geometry(bus, regs_um, from_um, to_um, kit_order_given, entry, in_model)
        n = len(geo["regs"])
        if n == 0:
            r = self.row(conn, regs_um, (ox, oy), orient, from_um, to_um, kit_order_given, False, False, entry, in_model)
            return r["worst_by_kind"]["pin"]["um"] if which == "pin" else r["worst_um"]
        ordered, out = geo["ordered"], ln["dir"] == "out"
        edge, axis = face_edge(ln["face"], (self.W, self.H)), ln["face"] in ("N", "S")
        worst = {"pin": 0.0, "inner": 0.0, "face": 0.0}
        gl = range(len(geo["xs"][0])) if ordered else (0,)
        if which in ("all", "inner"):
            for g in gl:
                for j in range(n - 1):
                    a, c = self._site(geo, j, g), self._site(geo, j + 1, g)
                    worst["inner"] = max(worst["inner"], abs(a[0] - c[0]) + abs(a[1] - c[1]))
        if which in ("all", "face"):
            end = n - 1 if out else 0
            for g, (cmin, cmax) in self._face_ext(bus, ordered).items():
                x, y = self._site(geo, end, g)
                v = (max(abs(x - cmin), abs(x - cmax)) + abs(y - edge)) if axis else (max(abs(y - cmin), abs(y - cmax)) + abs(x - edge))
                worst["face"] = max(worst["face"], v)
        if which in ("all", "pin"):
            pend = 0 if out else n - 1
            for (g, div), (mnS, mxS, mnD, mxD) in self._pin_ext(bus, orient, ordered).items():
                x, y = self._site(geo, pend, g)
                X, Y = x - ox, y - oy
                v = max((X + Y) - mnS, mxS - (X + Y), (X - Y) - mnD, mxD - (X - Y)) / div
                worst["pin"] = max(worst["pin"], v)
        v = max(worst.values()) if which == "all" else worst[which]
        return dict(worst, worst_um=v) if detail else v


def legs(type_dict, bit_map, xr_pins, limit=LIMIT_UM, lanes=None, relay_credit=True, in_model="plan", xr_origin=None, xr_orient=None,
         overrides=None, detail=False, type_name=None):
    """every leaf lane row of the type, per bit; overrides = {conn: {"regs_um": ..., "from_um": ..., "to_um": ...}} candidate rows"""
    m = LegModel(type_dict, bit_map, xr_pins, limit=limit, lanes=lanes, relay_credit=relay_credit, in_model=in_model)
    (ox, oy), orient = m._origin(xr_origin, xr_orient, False)
    rows = {}
    for bus in m.lanes:
        conn = "bus:" + bus
        ov = (overrides or {}).get(conn, {})
        rows[conn] = m.row(conn, xr_origin=xr_origin, xr_orient=xr_orient, detail=detail, **ov)
    worst = max(rows.values(), key=lambda r: r["worst_um"], default=None)
    return {"type": type_name or type_dict.get("module"), "limit_um": float(limit), "xr": {"origin_um": [ox, oy], "orient": orient},
            "rows": rows,
            "summary": {"rows": len(rows), "n_over_total": sum(r["n_over"] for r in rows.values()),
                        "worst_um": worst["worst_um"] if worst else 0.0, "worst_row": worst["conn"] if worst else None,
                        "fallback_rows": [c for c, r in rows.items() if r["map_source"] != "rtl"]}}


# ------------------------------------------------------------------------------------------------ generator adapter
_DEFAULTS = {"bit_map": None, "pins": None, "kw": {}}
_MODELS = {}


def configure(bit_map=None, xr_pins=None, **model_kw):
    _DEFAULTS.update(bit_map=bit_map, pins=xr_pins, kw=model_kw)
    _MODELS.clear()


def model_for(type_dict, bit_map=None, xr_pins=None, **kw):
    ent = _MODELS.get(id(type_dict))
    if ent is not None and ent[0] is type_dict and not (bit_map or xr_pins or kw):
        return ent[1]
    bm = bit_map or _DEFAULTS["bit_map"]
    pins = xr_pins or _DEFAULTS["pins"]
    if pins is None:
        raise ValueError("leaf_leg_exact.worst_leg_um: no xr pins (configure(bit_map, xr_pins) or pass xr_pins=)")
    mk = dict(_DEFAULTS["kw"], **kw)
    m = LegModel(type_dict, bm, pins, **mk)
    _MODELS[id(type_dict)] = (type_dict, m)
    return m


def worst_leg_um(type_dict, conn_name, regs_um=None, xr_origin=None, xr_orient=None, *, bit_map=None, xr_pins=None, model=None, **kw):
    """exact worst bit leg (um) of row `conn_name` -- see the module doc.  kw: which, detail, from_um, to_um, kit_order_given, frame_flip, in_model"""
    m = model or model_for(type_dict, bit_map, xr_pins)
    return m.worst_leg_um(conn_name, regs_um=regs_um, xr_origin=xr_origin, xr_orient=xr_orient, **kw)


# ------------------------------------------------------------------------------------------------ CLI
def load_type(plan_path, type_name):
    d = json.load(open(plan_path))
    for key in ("partition_types", "types"):
        if isinstance(d.get(key), dict) and type_name in d[key]:
            return d[key][type_name]
    if type_name in d:
        return d[type_name]
    raise SystemExit("type %s not found in %s" % (type_name, plan_path))


def resolve_pins(type_dict, plan_path, pins=None, pins_root=None):
    if pins:
        return pins
    xr = next(h for h in type_dict["hard_cores"] if h["inst"].endswith("u_xr"))
    rel = xr.get("pins_file", "")
    roots = [pins_root, os.environ.get("OT_S81_PINS_ROOT"), os.path.dirname(os.path.abspath(plan_path)),
             "/srv/opentallas-scratch2/claude/S81-INT-R3-SETTLE/fork_c085/physical/die_plan/s81"]
    for r in roots:
        if r and os.path.isfile(os.path.join(r, rel)):
            return os.path.join(r, rel)
        if r and os.path.isfile(os.path.join(r, "inputs", "core_pins", os.path.basename(rel))):
            return os.path.join(r, "inputs", "core_pins", os.path.basename(rel))
    raise SystemExit("xr pins json %s not found (use --pins FILE or --pins-root DIR)" % rel)


def format_report(res):
    lines = ["type %s  xr %s %s  limit %.0f um" % (res["type"], res["xr"]["origin_um"], res["xr"]["orient"], res["limit_um"])]
    for conn, r in res["rows"].items():
        k = r["worst_by_kind"]
        lines.append("%-16s %-3s %s W%-4d n=%d%s %-12s worst %6.1f um (bit %d, %s)  pin %6.1f (direct %6.1f) inner %6.1f face %6.1f  over%.0f: %d bits  map=%s%s" % (
            conn, r["dir"], r["face"], r["width"], r["n_stations"], " REV" if r["reversed"] else "    ", r["mode"], r["worst_um"], r["worst_bit"],
            r["worst_hop"], k["pin"]["um"], r["pin_direct_um"], k["inner"]["um"], k["face"]["um"], res["limit_um"], r["n_over"], r["map_source"],
            "".join("\n    WARN " + w for w in r["warnings"])))
    s = res["summary"]
    lines.append("summary: %d rows, %d bits over %.0f um, worst %.1f um (%s)%s" % (
        s["rows"], s["n_over_total"], res["limit_um"], s["worst_um"], s["worst_row"],
        ("; FALLBACK bit map (name-order) for " + ", ".join(s["fallback_rows"])) if s["fallback_rows"] else ""))
    return "\n".join(lines)


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(prog="leaf_leg_exact.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="exact per-bit leg of every leaf lane row of one type")
    c.add_argument("plan")
    c.add_argument("--type", required=True)
    c.add_argument("--rtl", help="bound RTL: bind output dir (rtl/<module>.sv) or the .sv file; without it every lane uses the fallback map")
    c.add_argument("--pins", help="xr pins json (default: derived from the plan's pins_file)")
    c.add_argument("--pins-root")
    c.add_argument("--json", dest="json_out")
    c.add_argument("--limit", type=float, default=LIMIT_UM)
    c.add_argument("--lanes", default=",".join(LANE_PREFIXES), help="comma list of bus-name prefixes")
    c.add_argument("--no-relay-credit", action="store_true", help="direct pin <-> station legs (default: a relay on the pin leg splits it)")
    c.add_argument("--in-model", choices=("plan", "bound"), default="plan")
    c.add_argument("--detail", action="store_true", help="per-bit legs in the json")
    c.add_argument("--strict", action="store_true", help="exit 1 when any bit is over the limit")
    a = ap.parse_args(argv)
    t = load_type(a.plan, a.type)
    pins = XrPins.load(resolve_pins(t, a.plan, a.pins, a.pins_root))
    prefixes = tuple(x for x in a.lanes.split(",") if x)
    bm = bit_map_for_type(t, a.rtl, pins, prefixes)
    lanes = [b for b in leaf_buses(t, prefixes) if b in bm["lanes"]]
    res = legs(t, bm, pins, limit=a.limit, lanes=lanes, relay_credit=not a.no_relay_credit, in_model=a.in_model, detail=a.detail, type_name=a.type)
    print(format_report(res))
    if a.json_out:
        json.dump(res, open(a.json_out, "w"), indent=1)
    return 1 if a.strict and res["summary"]["n_over_total"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
