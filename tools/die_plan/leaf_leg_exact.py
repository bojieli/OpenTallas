#!/usr/bin/env python3
"""leaf_leg_exact.py -- EXACT per-bit leg checker for the S81 leaf lanes (PROP-LEG-EXACT 11-28, generalised 11-29).

WHY.  A leaf-lane station row (dsdv_slice leafdn_o* / leafup_i*, leaf and kv_leaf leafdn_i0 / leafup_o0) is 595 / 668 bits wide.  The kit
seats it as ONE horizontal row (kit_istations.ordered_station_row: ten consecutive bits per site, 60 / 67 sites over x +- 90 um around the
plan centre, clamped 2 um inside the outline, LSB WEST), as per-core bit groups (kit_bus_bitgroups) or as packed pad points.  Every bit of a
lane meets ONE specific pin of ONE hard core.  Judging a row by "centre + half a row" is up to 200 um coarser than the bit-true leg.  This
module computes the Manhattan leg of EVERY hop of EVERY bit.

MODEL
  chain (OUT lane):  endpoint(bit) -> s0 -> s1 -> ... -> s{n-1} -> face(bit)         s0 is the station next to the launching core
  chain (IN  lane):  face(bit) -> s0 -> s1 -> ... -> s{n-1} -> endpoint(bit)         s0 is the station next to the face
  * endpoint(bit): (a) a HARD-CORE pin: the bit map (below) names the core (plan hard_cores[].inst), the port and the index; the coordinate is
    the pin of that core's pins json (hard_cores[].pins_file, core-local) placed with the core's origin_um and orient (R0 / MX / MY / R180)
    on its outline.  Reset / clock pins (rst_n, rst, arst_n, clk) are NOT endpoints: the reset / clock trees serve them, not the lane's stations.
    (b) a SOFT endpoint (soft_endpoint="plan"): a bit whose source / sink is not a hard-core pin (a register of soft logic read / driven by the
    lane, a core without a pins file) is taken at the plan's core-side end of its station row (internal_stations from_um / to_um as the plan
    states it): for a lane with several per-core rows the mean end of the rows of the bit's OWNER core (kit_bus_bitgroups owners), a bit with no
    owner has no endpoint; for a single-row lane every such bit takes the row's end -- an ASSUMPTION, counted per row in `bits_soft_endpoint`.
    (c) none (constants, unread bits, reset / clock bits, owner-less bits of a per-core lane): counted in `bits_no_endpoint`.
    Default soft_endpoint=None = "plan" for types with NO u_xr (leaf, kv_leaf), "none" for dsdv types (their cap-core bits were never part of
    the xr leg; keeps the c085 numbers byte-identical).  Default endpoint cores: u_xr when the type has one, else every hard core with a pins file.
  * stage order = KIT order: an OUT row whose bound RTL already carries u_ist_<bus>_<j> (native stations, dsdv types) is read as
    native_istations.source_entries does (reversed when to_um is NOT within 2 um of the outline while from_um is); kit-built OUT stations
    (leaf types: no u_ist_ in the bind) as kit_istations does (reversed when launch starts with "face bus", KW-FIX-27, no u_bout pads); IN rows as
    written; per-core bit-group rows by kit_bus_bitgroups.chain_order.  Hold pads (ot_dp_hd, a -> y) are transparent.
  * bit b of a lane wider than 256 bits on an N/S face sits in group g = b // 10 of an ordered row x = lo + (hi - lo) * g / (G - 1),
    G = ceil(W/10), [lo, hi] = [max(2, cx - 90), min(outline_w - 2, cx + 90)]; narrower rows / E-W faces: one point.  W = BOUND lane width.
  * lanes with several per-core rows (leaf types): when the kit would use per-core bit groups (type.bus_bit_groups or
    kit_bus_bitgroups.merged_violates) every bit sits at its OWNER core's stage site (kit_bus_bitgroups.plan_groups, owners traced from the
    bound RTL), else at the bits-weighted merged centroid (ordered row).  in_model="bound" additionally seats an IN lane that has a bound lane
    pad (u_lpad_<bus>, ot_dp_dly D) as D point registers at kit_istations.packed_sites() -- what kit_istations does; in_model="plan" (default)
    judges the plan's stations.
  * face(bit): the bus window_um spread uniformly over width + 1 pins (epoch), lsb_low ascending, on the outline edge (error < 1 um).
  * hops: 'pin' (endpoint <-> its station), 'inner' (station -> station), 'face' (station <-> face pin).  A relay between the chain and the
    pin (u_d1_*, u_y_xd_*, u_d3_*: bit map `relay` = r flops in series) splits that leg (relay_credit=True, default).  Relay seat weights
    (relay_mid.tcl HALF, plan budgets.relay_mid_half_types[type or base name] = {src: "RE=W;..", sink: "RE=W;.."}, RE on the core instance name, W
    default 0.5, smallest match wins, no match 1.0; dsdv_slice_c1x_C: xr source 0.1, xr sink 0.5): the core-adjacent hop of the chain is W x a
    full hop, so the full hop is L / (r + W) (source: first hop W, sink: last hop W) -- pass budgets= (the CLI reads them from the plan,
    --budgets FILE for a scoped file).  Without budgets (or relay_half=False / --no-relay-half) W = 1: the equal split L / (r + 1) that
    reproduces the independent reviewer's older bit-true c085 numbers.  `pin_direct_um` is the direct leg; row["by_port"] lists, per core port,
    the worst direct leg, the leg after the relay split, its relay depth and divisor.
  * MODEL-FALLBACK: relay_half=True (default) with budgets missing, or without relay_mid_half_types / relay_mid_half, while a lane has relay registers
    on its pins is NOT a silent equal split: every affected row carries a "MODEL-FALLBACK" warning (and row["model_fallback"]), legs() returns
    result["model"] {relay_model, in_model, fallback, fallback_rows, budgets}, a RuntimeWarning is issued (generator adapter users) and the CLI
    prints it on stderr; require_budgets=True / --require-budgets (implied by --strict) raises LeafLegError instead.  relay_half=False is the
    explicit equal split; budgets that name no relay_mid_half entry for the type are the kit's own equal hops (not a fallback).
    Every output records the model used: result["relay_model"] = {half, source ("budgets.relay_mid_half_types[<type>]" | "equal-split(fallback)" |
    "equal-split(relay_half=False)" | "direct(no relay credit)" | ...), in_model, credit, fallback, weights, text}.
  * FEED-THROUGH SLOTS (include_ft=True / --ft): per bit in-face pin -> st0 (regs_um[0], or the bit's own bit_sites_um) -> ... -> out-face pin,
    and the landing RING -> st0 hop of every slot with a landing band as the band's NEAREST / FARTHEST point to st0 (the ring flop site is chosen
    by landing_placement at place time, it is not in the plan: only these bounds exist; `ring_to_st0_far_um` is the conservative leg).

BIT MAP (read_bit_map): parsed from the bound RTL text (comments stripped, statements split on ';').  Understood: `assign LHS = {concat}`
(identifiers, [i], [h:l], N'b..., {N{..}} replication; any other operator makes the LHS bits opaque), registers = any instance with .d() and .q()
ports (relay depth = .D(); chain elements u_bin_ u_bout_ u_lpad_ u_ist_ u_cland_ (the landing cascade) are NOT relays), instance port connections, declarations (also
`wire [h:l] a, b;`).  Hard-core instances are matched to plan cores by module name and the longest unique tail of the plan instance path
(u_lf.u_vn.u_a -> u_vn_u_a, g_ln[0] -> g_ln_0).  OUT lane bit: traced backwards to the first undriven net bit that is a port connection of
a hard-core instance -> (core, port, index); other instances give kind "other:<module>", soft registers "soft".  IN lane bit: every hard-core
input port bit whose net is driven is traced backwards to a module input bit <bus>[b] (one bit may feed several pins).  When the RTL has no
per-bit assign for a lane, name_ordered_map() takes the xr pins json (dsdv lanes only: leafdn: g_d rb_d sw_d c_d; leafup: e_c e_d lo_d p_d,
sw_d / lo_d / e_d / p_d split over the lanes by index); the lane then says "source": "name-order(fallback)" and every output prints it.  A lane
the bit map cannot resolve at all is reported in `skipped`, never silently dropped.

ERRORS  LeafLegError(type, conn, reason) (exit code 2) for every failure -- never StopIteration; NoLeafLanes (exit code 3, a LeafLegError
subclass) when the type has no selected lane / ft slot.

API (stdlib only, import-safe; coordinates are the TYPE frame of the plan: y up, face N = y = H)
  XrPins.load(pins_json) | XrPins(list)         core pin table, core-local (x, y) per (port, idx)
  read_bit_map(rtl_text, buses, xr_modules=None, xr_inst=None, cores=None, default_core=None) -> {"module", "xr_inst", "xr_module", "cores",
        "lanes": {bus: lane}}; lane = {"dir", "width", "source", "bits": [[[port, idx, relay(, core)], ...] per bit], "kinds": [...],
        "pad": {"W", "D"} | None, "ist_stages": n}; an entry has a 4th element (plan core inst) only when it is not the default core
  bit_map_for_type(type_dict, rtl_dir_or_file, pins, prefixes=("leafdn", "leafup")) -> bit map of the type's lanes (+ per-core bit owners)
  legs(type_dict, bit_map, pins, limit=405.0, lanes=None, relay_credit=True, in_model="plan", xr_origin=None, xr_orient=None, overrides=None,
       detail=False, endpoint_cores=None, soft_endpoint=None, include_ft=False, core_poses=None, budgets=None, relay_half=True, plan_type=None,
       require_budgets=False, budgets_note=None)
       -> {"type", "limit_um", "relay_model" (dict), "model", "in_model", "xr", "rows": {conn: row}, "summary", "skipped"}; pins = XrPins (the u_xr table) or
        {core inst: XrPins}; in_model = "plan" (the plan's stations) | "bound" (what the kit seats: IN lanes with a bound lane pad = D point
        registers, the pessimistic check); budgets = the plan's top-level budgets (relay seat weights)
        row = {worst_um, worst_bit, worst_hop, worst_by_kind{pin,inner,face}, hops[{name, worst_um, worst_bit}], n_over, over[{bit, leg_um, hop}],
        stations (kit order), reversed, map_source, mode, endpoint counts, warnings, ...}; detail=True adds "leg_um" per bit.
  LegModel(type_dict, bit_map, pins, ...)       precomputed model; .row(conn, ...) per-bit result, .worst_leg_um(conn, ...) exact fast path
  worst_leg_um(type_dict, conn_name, regs_um=None, xr_origin=None, xr_orient=None, *, bit_map=None, xr_pins=None, which="all", detail=False,
               from_um=None, to_um=None, kit_order_given=False, frame_flip=False, entries=None, core_poses=None, in_model=None) -> um
        in_model = None (the model's, default "plan") | "plan" | "bound" per call: the pessimistic bound-pad check of a candidate row is
        worst_leg_um(t, conn, regs, ..., in_model="bound"); LegModel(..., in_model=..., budgets=..., relay_half=...) sets the defaults.
        Generator adapter (unchanged API): exact worst bit leg of row `conn_name` ("bus:leafdn_o0" or "leafdn_o0") for candidate station sites
        regs_um and the xr origin / orient (defaults: the type's own; core_poses={core inst: (origin, orient)} moves other cores).
        which = "all" | "pin" | "inner" | "face".  configure(bit_map, pins) once; the model of a type dict object is cached; one call costs
        O(groups x stations) (~0.3 ms) for ordered / point rows, O(bits x stations) for per-core bit-group rows.  Rows with several per-core
        entries take candidates as entries=[row dicts] (regs_um then only moves a single-entry row).
  configure(bit_map, pins, **model_kw)          defaults for worst_leg_um

CLI   python3 -I leaf_leg_exact.py check PLAN --type T [--rtl DIR] [--pins FILE | --pins-root DIR] [--json OUT] [--limit 405]
          [--lanes leafdn,leafup] [--ft] [--no-relay-credit] [--no-relay-half] [--budgets FILE] [--require-budgets] [--in-model plan|bound]
          [--soft-endpoint plan|none] [--detail] [--strict]
      PLAN = plan json (partition_types), scope json (types) or {type: dict}; DIR = bind output dir (rtl/<module>.sv) or the .sv file.
      exit codes: 0 ok | 1 --strict and bits over the limit | 2 failure (message on stderr) | 3 nothing to check ("no leaf lanes here").

LIMITATIONS  (1) A relay's own seat is not modelled (see relay_credit).  (2) Non-plain rows (bit_route / bit_sites_um / sites=float) are computed
on the plain ordered-row model and warned.  (3) The face flop is taken on the edge at its pin.  (4) Bit-map tracing needs the BOUND RTL; a
re-floored plan keeps lane widths, so the RTL of the plan it was derived from is a proxy.  (5) A net driven by two hard cores' ports (core to core
nets) takes the first core in plan order.  (6) The landing ring is a bound, not a site (see FEED-THROUGH SLOTS).  (7) R90 core orients unsupported.  (8) face(bit) is the pin on the outline edge; the
plan's face-side end of the leaf rows (from_um of t12 leafdn_i0 / leafup_o0) lies ~190 um inside the face, so a face flop seated there would shorten the
face hop.  (9) Bits read by soft logic that no per-core row names (t12 / kv_leaf vp driver registers) have no plan endpoint: they are counted in
bits_no_endpoint, their chain hops (face / inner) are still judged.
"""
import json
import os
import re
import sys
import warnings
from collections import defaultdict

LIMIT_UM = 405.0
GROUP = 10                    # kit_istations.ordered_station_row: ten adjacent bits per site
HALF_SPAN_UM = 90.0           # row x +- 90 um
EDGE_MARGIN_UM = 2.0          # row clamped 2 um inside the outline
ORDERED_MIN_WIDTH = 256       # width <= 256 (or E/W face): one point
LANE_PREFIXES = ("leafdn", "leafup")
CHAIN_PREFIXES = ("u_bin_", "u_bout_", "u_lpad_", "u_ist_", "u_cland_")      # lane chain registers / the lane's clock-landing cascade: not relays
FALLBACK_PORTS = {"leafdn": ("g_d", "rb_d", "sw_d", "c_d"), "leafup": ("e_c", "e_d", "lo_d", "p_d")}
SPLIT_PORTS = ("sw_d", "lo_d", "e_d", "p_d")
LEGACY_CORE = "@xr"           # core key of a read_bit_map call without plan cores (xr_modules / xr_inst form)
MODEL_FALLBACK_MSG = ("MODEL-FALLBACK: no plan budgets (budgets.relay_mid_half_types / relay_mid_half) were given, so relayed pin legs use the EQUAL split "
                      "L/(relay+1) instead of the kit's relay_mid HALF weights (dsdv_slice_c1x_C: xr source 0.1, xr sink 0.5): the numbers are OPTIMISTIC for "
                      "relayed pins.  Pass budgets= (the plan's top-level budgets), --budgets FILE, or relay_half=False to ask for the equal split on purpose.")
CONTROL_PORTS = ("rst_n", "rst", "arst_n", "clk")      # served by the reset / clock trees, never by a lane's station chain: not an endpoint


# ------------------------------------------------------------------------------------------------ errors
class LeafLegError(Exception):
    """a failure with its type, conn and reason; CLI exit code 2"""
    exit_code = 2

    def __init__(self, type_name, conn, reason):
        self.type_name, self.conn, self.reason = type_name, conn, reason
        super().__init__("%s %s: %s" % (type_name or "?", conn or "-", reason))


class NoLeafLanes(LeafLegError):
    """the type has no lane / ft slot this check covers (not a failure of the check); CLI exit code 3"""
    exit_code = 3


# ------------------------------------------------------------------------------------------------ geometry helpers
def md(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def orient_point(pt, orient, w, h):
    """core-local point -> offset from the placed lower-left of the core box (box w x h after orient; R90 family unsupported)"""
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
    raise ValueError("unsupported core orient %r (R0 / MX / MY / R180)" % (orient,))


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


def core_end_of(e, direction, reversed_=False):
    """the CORE-side end of a station row as the plan states it (kit_bus_bitgroups: to_um when the row is written face first)"""
    ff = direction == "in" or str(e.get("launch", "")).startswith("face bus")
    if reversed_:
        ff = not ff
    p = e.get("to_um") if ff else e.get("from_um")
    return tuple(map(float, p)) if p else None


def core_rows(typ, conn):
    """the plan's station rows of one bus conn, in plan order"""
    return [e for e in typ.get("internal_stations") or [] if e.get("conn") == conn and not e.get("core") and e.get("regs_um")]


def merge_rows(es):
    """the ONE row the kit seats for a bus (kit_istations.bus_entries: per-core rows merge to the deepest chain, bits-weighted centroid)"""
    if not es:
        return None
    if len(es) == 1 or any(e.get("bit_route") or "bit_sites_um" in e or "face_bit_sites_um" in e for e in es):
        return es[0]
    n = max(len(e["regs_um"]) for e in es)
    deep = [e for e in es if len(e["regs_um"]) == n]
    w = sum(int(e.get("bits", 1)) for e in deep)
    regs = [[round(sum(e["regs_um"][j][k] * int(e.get("bits", 1)) for e in deep) / w, 3) for k in (0, 1)] for j in range(n)]
    return dict(deep[0], regs_um=regs)


def merged_entry(typ, conn):
    return merge_rows(core_rows(typ, conn))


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


def rect_dist(p, r):
    """(nearest, farthest) Manhattan distance from point p to the rect [x0, y0, x1, y1]"""
    dx = max(r[0] - p[0], 0.0, p[0] - r[2])
    dy = max(r[1] - p[1], 0.0, p[1] - r[3])
    far = max(abs(p[0] - r[0]), abs(p[0] - r[2])) + max(abs(p[1] - r[1]), abs(p[1] - r[3]))
    return dx + dy, far


def flat_name(s):
    return re.sub(r"[^A-Za-z0-9_]+", "_", s).strip("_")


def parse_half_list(spec):
    """relay_mid.tcl rm_half_list: `RE[=W];RE[=W]..` -> [(compiled RE, W)], W default 0.5, W in (0, 1]"""
    out = []
    for e in filter(None, (spec or "").split(";")):
        m = re.match(r"^(.*)=([0-9.]+)$", e)
        rx, w = (m.group(1), float(m.group(2))) if m else (e, 0.5)
        if not 0 < w <= 1:
            raise ValueError("relay_mid_half weight must be in (0, 1]: %r" % (e,))
        out.append((re.compile(rx), w))
    return out


def half_config(budgets, type_name):
    """gen_phys._relay_mid_half without env: plan budgets.relay_mid_half, overridden by relay_mid_half_types[type or unsplit base name]
    -> {"src": [(RE, W)], "sink": [(RE, W)], "from": where it came from}"""
    b = budgets or {}
    v, where = b.get("relay_mid_half") or {}, "budgets.relay_mid_half"
    per = b.get("relay_mid_half_types") or {}
    if type_name:
        for k in (type_name, type_name.split("__")[0]):
            if k in per:
                v, where = per[k], "budgets.relay_mid_half_types[%s]" % k
                break
    return {"src": parse_half_list(v.get("src")), "sink": parse_half_list(v.get("sink")), "from": where if v else None,
            "spec": {"src": v.get("src"), "sink": v.get("sink")}}


def half_w(lst, name):
    """relay_mid.tcl rm_half_w: the smallest weight of a matching regex, 1.0 when none matches"""
    return min([w for rx, w in lst if rx.search(name)] + [1.0])


def core_table(t):
    """{plan hard-core inst: {inst, module, origin, orient, wh, pins_file}}"""
    out = {}
    for h in t.get("hard_cores") or []:
        if h.get("origin_um") and h.get("outline_um") and h.get("inst"):
            out[h["inst"]] = dict(inst=h["inst"], module=h.get("module"), origin=tuple(map(float, h["origin_um"])), orient=h.get("orient", "R0"),
                                  wh=tuple(map(float, h["outline_um"])), pins_file=h.get("pins_file"))
    return out


def default_core_of(t):
    """the u_xr hard core of a dsdv type (legacy 3-element bit-map entries mean this core), else None"""
    for inst in core_table(t):
        if inst.endswith("u_xr"):
            return inst
    return None


def map_cores(insts, cores):
    """{RTL instance: plan core inst}: same module, longest unique tail of the plan path (u_lf.u_vn.u_a -> u_vn_u_a, g_ln[0] -> g_ln_0)"""
    out = {}
    for core in cores:
        cands = [i for i, (mod, _) in insts.items() if mod == core["module"]]
        comps = core["inst"].split(".")
        pick = None
        for k in range(len(comps)):
            tail = flat_name(".".join(comps[k:]))
            m = [i for i in cands if i == "u_" + tail or i.endswith("_" + tail)]
            if len(m) == 1:
                pick = m[0]
                break
            if len(m) > 1:
                break
        if pick is None and len(cands) == 1:
            pick = cands[0]
        if pick is not None and pick not in out:
            out[pick] = core["inst"]
    return out


# ------------------------------------------------------------------------------------------------ core pins
_PIN_RE = re.compile(r"^(.*?)(?:\[(\d+)\])?$")


class XrPins:
    """core pin table, core-LOCAL coordinates: {(port, idx): (x, y)} (any hard core's pins json)"""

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
_REFSCAN = re.compile(r"([A-Za-z_][\w$]*)\s*(?:\[\s*(\d+)\s*(?::\s*(\d+)\s*)?\])?")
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

    def __init__(self, text, xr_modules=None, xr_inst=None, cores=None):
        self.decl = {}                        # name -> (hi, lo)
        self.inputs = set()
        self.driver = {}                      # (net, idx) -> ("net", ref) | ("reg", inst, depth, ref|None) | ("const",) | ("opaque",)
        self.portconn = defaultdict(list)     # (net, idx) -> [(inst, module, port, j)]
        self.insts = {}                       # inst -> (module, {port: [bit refs LSB first]})
        self.module = None
        self.xr_modules = set(xr_modules or ())
        self.xr_inst_name = xr_inst
        self.cores = cores                    # None = legacy xr form; else [{inst, module}] plan hard cores
        self.core_of = {}                     # RTL instance -> plan core inst
        self.soft_reads = set()               # net bits read by soft logic (non-blocking assigns, logic assigns, non-core instances)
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
        if cores is not None:
            self.core_of = map_cores(self.insts, cores)
        for inst, (mod, bits) in self.insts.items():                  # non-core, non-register instances read their port nets
            if inst in self.core_of or mod.startswith("ot_dp_hd") or self.plan_core(inst, mod) or ("d" in bits and "q" in bits):
                continue
            for bl in bits.values():
                for bref in bl or []:
                    if bref is not None and (bref in self.driver or bref[0] in self.inputs):
                        self.soft_reads.add(bref)

    def _scan_reads(self, text):
        for m in _REFSCAN.finditer(text):
            name = m.group(1)
            if name not in self.decl:
                continue
            hi, lo = self.decl[name]
            if m.group(2) is None:
                self.soft_reads.update((name, k) for k in range(min(hi, lo), max(hi, lo) + 1))
            else:
                a = int(m.group(2))
                b = int(m.group(3)) if m.group(3) is not None else a
                self.soft_reads.update((name, k) for k in range(min(a, b), max(a, b) + 1))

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
        if head in ("always", "if", "else", "initial", "case") and "<=" in s:        # soft registers: the right-hand sides are soft reads
            for m in re.finditer(r"<=\s*(.*)$", s, re.S):
                self._scan_reads(m.group(1))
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
        if mod.startswith("ot_dp_hd") and bits.get("a") is not None and bits.get("y") is not None:      # hold pad: transparent a -> y
            for k, yb in enumerate(bits["y"]):
                if yb is not None:
                    self.driver[yb] = ("net", bits["a"][k]) if k < len(bits["a"]) and bits["a"][k] is not None else ("const",)
            return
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
            self._scan_reads(rhs)                              # logic on the right: its operands are soft reads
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
    def plan_core(self, inst, mod):
        """plan core key of an RTL instance (LEGACY_CORE for the xr_modules / xr_inst form), else None"""
        if self.cores is not None:
            return self.core_of.get(inst)
        if mod in self.xr_modules or inst == self.xr_inst_name or (not self.xr_modules and inst.endswith("_u_xr")):
            return LEGACY_CORE
        return None

    def core_insts(self):
        if self.cores is not None:
            return dict(self.core_of)
        return {i: LEGACY_CORE for i, (mod, _) in self.insts.items() if self.plan_core(i, mod)}

    def trace_back(self, bit):
        """-> (kind, info, relay): 'core' (plan core, port, j) | 'other' (inst, module, port, j) | 'input' (net, idx) | 'const' | 'opaque' | 'soft'"""
        relay = 0
        for _ in range(100000):
            d = self.driver.get(bit)
            if d is None:
                if bit[0] in self.inputs:
                    return "input", bit, relay
                pcs = self.portconn.get(bit) or []
                for inst, mod, port, j in pcs:
                    pc = self.plan_core(inst, mod)
                    if pc:
                        return "core", (pc, port, j), relay
                if pcs:
                    inst, mod, port, j = pcs[0]
                    return "other", (inst, mod, port, j), relay
                return "soft", bit, relay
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


def read_bit_map(rtl_text, buses, xr_modules=None, xr_inst=None, cores=None, default_core=None):
    """bit map of the lanes `buses` ({bus: "in"|"out"}) from the bound RTL text; lanes the RTL does not resolve are absent from the result.
    cores = [{inst, module}] plan hard cores (every hard core is an endpoint; entries of a core other than default_core carry the core as a
    4th element); without cores the legacy xr form (xr_modules / xr_inst / instance name ending _u_xr) with 3-element entries."""
    nl = Netlist(rtl_text, xr_modules=xr_modules, xr_inst=xr_inst, cores=cores)
    dflt = LEGACY_CORE if cores is None else default_core
    cinst = nl.core_insts()
    xr_rtl = next((i for i, c in cinst.items() if c == dflt), None) if dflt else None
    res = {"module": nl.module, "xr_inst": xr_rtl, "xr_module": nl.insts[xr_rtl][0] if xr_rtl else None, "cores": cinst, "lanes": {}}
    in_src = defaultdict(list)                # (bus, bit) -> [[port, idx, relay(, core)]]
    if any(d == "in" for d in buses.values()):
        for inst, pc in cinst.items():
            for port, bl in nl.insts[inst][1].items():
                for j, bref in enumerate(bl or []):
                    if bref is None or (bref not in nl.driver and bref[0] not in nl.inputs):
                        continue              # undriven net = a core OUTPUT port
                    kind, info, relay = nl.trace_back(bref)
                    if kind == "input" and info[0] in buses:
                        in_src[info].append([port, j, relay] + ([] if pc == dflt else [pc]))
    soft_in = set()                           # (bus, bit) read by soft logic
    if any(d == "in" for d in buses.values()):
        for r in nl.soft_reads:
            kind, info, _ = nl.trace_back(r)
            if kind == "input" and info[0] in buses:
                soft_in.add(info)
    code = _COMMENT.sub(" ", rtl_text)
    for bus, direction in buses.items():
        if bus not in nl.decl:
            continue
        hi, lo = nl.decl[bus]
        width = hi - lo                       # [W:0] = W data bits + epoch at W
        bits, kinds = [], []
        for b in range(width):
            if direction == "out":
                kind, info, relay = nl.trace_back((bus, b))
                if kind == "core":
                    bits.append([[info[1], info[2], relay] + ([] if info[0] == dflt else [info[0]])])
                    kinds.append("xr" if info[0] == dflt else "core")
                else:
                    bits.append([])
                    kinds.append("other:" + info[1] if kind == "other" else kind)
            else:
                lst = in_src.get((bus, b), [])
                bits.append(lst)
                kinds.append(("xr" if all(len(e) == 3 for e in lst) else "core") if lst else ("soft" if (bus, b) in soft_in else "none"))
        if direction == "in" and not any(bits) and "soft" not in kinds:
            continue
        if direction == "out" and not any(k not in ("const", "input") for k in kinds):
            continue
        pad = re.search(r"\bot_dp_dly\s*#\(\s*\.W\((\d+)\)\s*,\s*\.D\((\d+)\)\s*\)\s+u_lpad_" + re.escape(bus) + r"\b", code)
        res["lanes"][bus] = {
            "dir": direction, "width": width, "source": "rtl", "bits": bits, "kinds": kinds,
            "pad": {"W": int(pad.group(1)), "D": int(pad.group(2))} if pad else None,
            "ist_stages": len(set(re.findall(r"\bu_ist_" + re.escape(bus) + r"_(\d+)\b", code))),
            "bout_pads": len(set(re.findall(r"\bu_bout_" + re.escape(bus) + r"_pad(\d+)\b", code)))}
    return res


def name_ordered_map(bus, direction, width, xr_pins, n_lanes=5):
    """FALLBACK bit map when the RTL has no per-bit assign (dsdv lanes with an xr pins table only): lane ports in a fixed order"""
    kind = _lane_kind(bus)
    if kind is None or xr_pins is None:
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
            "pad": None, "ist_stages": 0, "bout_pads": 0}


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


def _bg():
    """kit_bus_bitgroups (the kit's own per-core bit-group planner), imported lazily from this directory"""
    try:
        import kit_bus_bitgroups as BG
    except ImportError:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        try:
            import kit_bus_bitgroups as BG
        except ImportError as e:
            raise LeafLegError(None, None, "kit_bus_bitgroups is not importable (per-core bit groups need tools/die_plan): %s" % e)
    return BG


def lane_owners(typ, bus, direction, width, rtl_text):
    """{bit: [plan core]} of a bus with several per-core rows (kit_bus_bitgroups owners from the bound RTL), else None"""
    rows = core_rows(typ, "bus:" + bus)
    if len(rows) < 2:
        return None
    BG = _bg()
    hard = [h["inst"] for h in typ.get("hard_cores", [])]
    cores = sorted({BG.core_of_entry(r, hard) for r in rows} - {None})
    n = re.sub(r"\W", "_", bus)
    ow = BG.in_bit_owners(rtl_text, n, cores) if direction == "in" else BG.out_bit_owners(rtl_text, n, width, cores)
    return {str(b): sorted(cs) for b, cs in ow.items()} if ow else None


def bit_map_for_type(type_dict, rtl, pins, prefixes=LANE_PREFIXES):
    """bit map of the leaf buses of a type: RTL where it resolves (hard cores of the plan as endpoints, per-core bit owners), else the
    name-ordered fallback (dsdv lanes with an xr pins table); lane["source"] says which.  Raises NoLeafLanes when the type has no such bus."""
    tn = type_dict.get("module")
    buses = leaf_buses(type_dict, prefixes)
    if not buses:
        raise NoLeafLanes(tn, None, "no bus with a name starting %s" % (", ".join(prefixes),))
    cores = [dict(inst=h["inst"], module=h.get("module")) for h in type_dict.get("hard_cores", []) if h.get("inst")]
    dc = default_core_of(type_dict)
    bm = {"module": tn, "xr_inst": None, "xr_module": (core_table(type_dict).get(dc) or {}).get("module"), "cores": {}, "lanes": {}}
    if rtl:
        try:
            path = find_rtl(rtl, tn or "")
        except FileNotFoundError as e:
            raise LeafLegError(tn, None, str(e))
        text = open(path).read()
        got = read_bit_map(text, buses, cores=cores, default_core=dc)
        bm.update(module=got["module"], xr_inst=got["xr_inst"], cores=got["cores"], lanes=got["lanes"])
        for bus, lane in bm["lanes"].items():
            try:
                ow = lane_owners(type_dict, bus, lane["dir"], lane["width"], text)
            except (ValueError, KeyError) as e:
                ow = None
                lane["owners_error"] = "%s: %s" % (type(e).__name__, e)
            if ow:
                lane["owners"] = ow
    xp = pins if isinstance(pins, XrPins) else ((pins or {}).get(dc) if dc else None)
    plan_bus = {b["name"]: b for b in type_dict["buses"]}
    for bus, d in buses.items():
        if bus not in bm["lanes"] or not any(bm["lanes"][bus]["bits"]):
            fb = name_ordered_map(bus, d, int(plan_bus[bus]["width"]), xp)
            if fb:                            # a dsdv lane with no xr hit in the RTL: the name-ordered placeholder, marked
                bm["lanes"][bus] = fb
    return bm


# ------------------------------------------------------------------------------------------------ the model
def _check_in_model(tn, v):
    if v not in (None, "plan", "bound"):
        raise LeafLegError(tn, None, "in_model must be 'plan' or 'bound', not %r" % (v,))


def _norm_pins(tn, t, pins):
    """{core inst: XrPins}: a single XrPins is the u_xr table"""
    if pins is None:
        return {}
    if isinstance(pins, XrPins):
        dc = default_core_of(t)
        if dc is None:
            raise LeafLegError(tn, None, "a single XrPins table needs a type with a u_xr core; pass {core inst: XrPins}")
        return {dc: pins}
    return dict(pins)


class LegModel:
    """per-type model: bit map + pins + bus geometry precomputed once; .row() = per-bit result, .worst_leg_um() = exact worst"""

    def __init__(self, type_dict, bit_map, xr_pins, limit=LIMIT_UM, lanes=None, relay_credit=True, in_model="plan", endpoint_cores=None,
                 soft_endpoint=None, include_ft=False, type_name=None, budgets=None, relay_half=True, plan_type=None, require_budgets=False,
                 budgets_note=None):
        t = self.t = type_dict
        self.tn = type_name or t.get("module")
        self.plan_type = plan_type or type_name or re.sub(r"^s81p_", "", t.get("module") or "")
        _check_in_model(self.tn, in_model)
        try:
            self.W, self.H = map(float, t["outline_um"])
        except (KeyError, TypeError, ValueError):
            raise LeafLegError(self.tn, None, "type has no outline_um")
        self.cores, self.dcore = core_table(t), default_core_of(t)
        self.core_pins = _norm_pins(self.tn, t, xr_pins)
        if endpoint_cores is None:
            ec = [self.dcore] if self.dcore else [c for c in self.cores if c in self.core_pins]
        elif endpoint_cores == "all":
            ec = [c for c in self.cores if c in self.core_pins]
        else:
            ec = list(endpoint_cores)
        self.endpoint = {c for c in ec if c in self.core_pins and c in self.cores}
        if soft_endpoint is None:
            soft_endpoint = "plan" if self.dcore is None else "none"
        if soft_endpoint not in ("plan", "none"):
            raise LeafLegError(self.tn, None, "soft_endpoint must be 'plan' or 'none', not %r" % (soft_endpoint,))
        self.soft_mode = soft_endpoint
        self.limit, self.relay_credit, self.in_model = float(limit), bool(relay_credit), in_model
        # relay seat weights (relay_mid.tcl HALF): with plan budgets the core-adjacent hop of a relay chain is f x a full hop, f from
        # relay_mid_half_types (xr source 0.1, sink 0.5); the full hop of r relays is L / (r + f).  f = 1 = the equal split 1/(r + 1).
        # Missing budgets are NEVER a silent equal split: MODEL-FALLBACK warning in every row with relayed pins (and a RuntimeWarning),
        # or LeafLegError with require_budgets=True.
        has_cfg = bool(budgets) and ("relay_mid_half_types" in budgets or "relay_mid_half" in budgets)
        empty = {"src": [], "sink": [], "from": None, "spec": {}}
        self._fallback_cond = False
        if not relay_credit:
            self.half, source, text = empty, "direct(no relay credit)", "direct (no relay credit)"
        elif not relay_half:
            self.half, source, text = empty, "equal-split(relay_half=False)", "equal split 1/(relay+1) (relay_half=False)"
        elif not has_cfg:
            self.half, source, text = empty, "equal-split(fallback)", "equal split 1/(relay+1) -- MODEL-FALLBACK (no plan budgets)"
            self._fallback_cond = True
        else:
            self.half = half_config(budgets, self.plan_type)
            if self.half["from"]:
                source = self.half["from"]
                text = "half weights src %s sink %s (%s)" % (self.half["spec"].get("src"), self.half["spec"].get("sink"), source)
            else:
                source = "equal-split(budgets have no relay_mid_half entry for %s)" % self.plan_type
                text = "equal split 1/(relay+1) (the plan's budgets name no relay_mid_half for %s: the kit seats equal hops)" % self.plan_type
        self._model_source, self.relay_model_text = source, text
        self._rtl_name = {pc: rtl for rtl, pc in ((bit_map or {}).get("cores") or {}).items()}
        self.hard = [h["inst"] for h in t.get("hard_cores", []) if h.get("inst")]
        self.lanes, self.skipped, self.ft = {}, {}, {}
        buses = {b["name"]: b for b in t.get("buses", [])}
        want = [n for n in buses if (_lane_kind(n) if lanes is None else n in lanes)]
        for n in (lanes or []):
            if n not in buses:
                self.skipped[n] = "no such bus in the type"
        for bus in want:
            b = buses[bus]
            if "face" not in b or "window_um" not in b:
                self.skipped[bus] = "bus has no face / window_um"
                continue
            lm = (bit_map or {}).get("lanes", {}).get(bus)
            if lm is None:
                lm = name_ordered_map(bus, b["dir"], int(b["width"]), self.core_pins.get(self.dcore) if self.dcore else None)
            if lm is None:
                self.skipped[bus] = "no bit map: the bound RTL does not resolve this lane and there is no name-order fallback for this type"
                continue
            width = int(lm["width"])
            bitpins, ctl = [], []
            for pl in lm["bits"]:
                one, is_ctl = [], False
                for e in pl:
                    core = e[3] if len(e) > 3 else self.dcore
                    if core is None:
                        raise LeafLegError(self.tn, "bus:" + bus, "3-element bit-map entry %r but the type has no u_xr core" % (e,))
                    if e[0] in CONTROL_PORTS:
                        is_ctl = True
                    elif core in self.endpoint and self.core_pins[core].get(e[0], e[1]) is not None:
                        one.append((core, e[0], int(e[1]), int(e[2]), self._div(core, b["dir"], int(e[2])), e[0] if core == self.dcore else "%s:%s" % (core, e[0])))
                bitpins.append(one)
                ctl.append(is_ctl)
            kinds = lm.get("kinds") or ["none"] * width
            soft_ok = [(self.soft_mode == "plan" and not bitpins[i] and not ctl[i] and (kinds[i] in ("soft", "opaque", "core", "xr") or kinds[i].startswith("other:")))
                       for i in range(width)]
            self.lanes[bus] = dict(bus=bus, dir=b["dir"], face=b["face"], width=width, map_source=lm["source"], pad=lm.get("pad"),
                                   ist=int(lm.get("ist_stages", 0)), bout_pads=int(lm.get("bout_pads", 0)), fc=face_coords(b, width), kinds=kinds, bitpins=bitpins, soft_ok=soft_ok,
                                   owners=lm.get("owners"), owners_error=lm.get("owners_error"), cores_used=sorted({p[0] for pl in bitpins for p in pl}), busd=b)
        if include_ft:
            for s in t.get("ft_slots") or []:
                if not s.get("regs_um") and not (s.get("bit_sites_um") and s.get("explicit_stage0")):
                    self.skipped["ft:" + s["name"]] = "the plan carries no regs_um / bit_sites_um for this slot (the kit sites its %s stations): nothing to judge" % s.get("stations")
                else:
                    self.ft[s["name"]] = s
        for ln in self.lanes.values():
            ln["relayed"] = any(p[3] > 0 for pl in ln["bitpins"] for p in pl)
        self.fallback_rows = ["bus:" + b for b, ln in self.lanes.items() if ln["relayed"]] if self._fallback_cond else []
        self.fallback = bool(self.fallback_rows)
        if self.fallback and require_budgets:
            raise LeafLegError(self.tn, None, "require_budgets: " + MODEL_FALLBACK_MSG + "  (rows with relayed pins: %s)" % ", ".join(self.fallback_rows))
        if self.fallback:
            warnings.warn("%s: %s  Rows: %s" % (self.tn, MODEL_FALLBACK_MSG, ", ".join(self.fallback_rows)), RuntimeWarning, stacklevel=3)
        self.relay_model = {"half": bool(self.half["from"]), "source": self._model_source, "in_model": self.in_model, "credit": bool(relay_credit),
                            "fallback": self.fallback, "weights": dict(self.half["spec"]), "text": self.relay_model_text}
        self.model = {"relay_model": self.relay_model, "in_model": self.in_model, "relay_credit": bool(relay_credit), "fallback": self.fallback,
                      "fallback_rows": list(self.fallback_rows), "budgets": budgets_note or ("given" if budgets else "none"),
                      "soft_endpoint": self.soft_mode, "endpoint_cores": sorted(self.endpoint)}
        if not self.lanes and not self.ft:
            if not want and not self.skipped:
                raise NoLeafLanes(self.tn, None, "no bus named %s* and no ft slot selected" % "*/".join(LANE_PREFIXES))
            raise LeafLegError(self.tn, None, "no lane could be resolved: " + "; ".join("%s: %s" % kv for kv in sorted(self.skipped.items())))
        self._off, self._ext, self._fext, self._sg = {}, {}, {}, {}

    def _div(self, core, direction, relay):
        """the pin leg's divisor: full hop = L / (relay + f), f the core-adjacent hop weight (relay_mid HALF); 1.0 = no relay / no credit"""
        if not self.relay_credit or relay <= 0:
            return 1.0
        name = self._rtl_name.get(core) or flat_name(core)
        return relay + half_w(self.half["src" if direction == "out" else "sink"], name)

    # -- cached per-orient pin offsets / group extremes
    def _offsets(self, bus, core, orient):
        key = (bus, core, orient)
        if key not in self._off:
            w, h = self.cores[core]["wh"]
            pins = self.core_pins[core]
            rows = []
            for pl in self.lanes[bus]["bitpins"]:
                one = []
                for c, port, idx, relay, dv, pk in pl:
                    if c == core:
                        dx, dy = orient_point(pins.get(port, idx), orient, w, h)
                        one.append((dx, dy, relay, dv, pk))
                rows.append(one)
            self._off[key] = rows
        return self._off[key]

    def _pin_ext(self, bus, core, orient, ordered):
        key = (bus, core, orient, ordered, self.relay_credit)
        if key not in self._ext:
            acc = {}
            for b, one in enumerate(self._offsets(bus, core, orient)):
                g = b // GROUP if ordered else 0
                for dx, dy, relay, dv, pk in one:
                    k = (g, dv)
                    s, d = dx + dy, dx - dy
                    e = acc.get(k)
                    acc[k] = [s, s, d, d] if e is None else [min(e[0], s), max(e[1], s), min(e[2], d), max(e[3], d)]
            self._ext[key] = acc
        return self._ext[key]

    def _face_ext(self, bus, ordered):
        key = (bus, ordered)
        if key not in self._fext:
            acc = {}
            for b, c in enumerate(self.lanes[bus]["fc"]):
                g = b // GROUP if ordered else 0
                e = acc.get(g)
                acc[g] = [c, c] if e is None else [min(e[0], c), max(e[1], c)]
            self._fext[key] = acc
        return self._fext[key]

    def _soft_groups(self, bus, ordered):
        key = (bus, ordered)
        if key not in self._sg:
            ln = self.lanes[bus]
            self._sg[key] = {(b // GROUP if ordered else 0) for b in range(ln["width"]) if ln["soft_ok"][b] and not ln["bitpins"][b]}
        return self._sg[key]

    # -- poses
    def _poses(self, xr_origin, xr_orient, frame_flip, core_poses):
        poses = {c: (v["origin"], v["orient"]) for c, v in self.cores.items()}
        if xr_origin is not None or xr_orient is not None:
            if self.dcore is None:
                raise LeafLegError(self.tn, None, "xr_origin / xr_orient given but the type has no u_xr core: use core_poses={core inst: (origin, orient)}")
            o, ori = poses[self.dcore]
            ori = xr_orient or ori
            if xr_origin is not None:
                o = tuple(map(float, xr_origin))
                if frame_flip and ori == "MX":
                    o = (o[0], self.H - (o[1] + self.cores[self.dcore]["wh"][1]))
            poses[self.dcore] = (o, ori)
        for c, (o, ori) in (core_poses or {}).items():
            if c not in self.cores:
                raise LeafLegError(self.tn, None, "core_poses names unknown core %r" % (c,))
            poses[c] = (tuple(map(float, o)), ori)
        return poses

    def _unflip(self, regs, frame_flip, poses):
        if frame_flip and self.dcore and poses[self.dcore][1] == "MX" and regs is not None:
            return [[p[0], self.H - p[1]] for p in regs]
        return regs

    # -- row geometry (what the kit seats)
    def _geometry(self, ln, regs_um, from_um, to_um, kit_order_given, entry, entries, in_model):
        bus, d, conn = ln["bus"], ln["dir"], "bus:" + ln["bus"]
        es = [dict(e) for e in entries] if entries is not None else ([dict(entry)] if entry is not None else core_rows(self.t, conn))
        warnings = []
        if ln.get("owners_error"):
            warnings.append("per-core bit owners not resolved (%s): per-core rows merge at their centroid" % ln["owners_error"])
        if regs_um is not None or from_um is not None or to_um is not None:
            if len(es) > 1:
                raise LeafLegError(self.tn, conn, "regs_um / from_um / to_um override on a row with %d per-core entries: pass entries=[...]" % len(es))
            e0 = dict(es[0]) if es else {}
            if regs_um is not None:
                e0["regs_um"] = [list(p) for p in regs_um]
            if from_um is not None:
                e0["from_um"] = list(from_um)
            if to_um is not None:
                e0["to_um"] = list(to_um)
            es = [e0]
        es = [e for e in es if e.get("regs_um")]
        geo = dict(mode="point", regs=[], xs=None, bg=None, reversed=False, ce=None, ce_bits=None, warnings=warnings, n=0, ys=[])
        if not es:
            return geo
        merged = merge_rows(es)
        if any(e.get("bit_route") or "bit_sites_um" in e or "face_bit_sites_um" in e or e.get("sites") == "float" for e in es):
            warnings.append("row form is not plain (bit_route / bit_sites_um / sites=float): computed on the plain ordered-row model")
        wide = ln["width"] > ORDERED_MIN_WIDTH and ln["face"] in ("N", "S")
        merged_regs = [tuple(map(float, p)) for p in merged["regs_um"]]
        pad = ln["pad"] if ((in_model or self.in_model) == "bound" and d == "in") else None
        special = any(e.get("bit_route") or "bit_sites_um" in e or "face_bit_sites_um" in e for e in es)
        if pad:
            sites = packed_sites(merged_regs, pad["D"])
            if pad["D"] < len(merged_regs):
                warnings.append("bound lane pad D=%d < %d planned stations: the kit seats %d point register(s) at planned sites %s" %
                                (pad["D"], len(merged_regs), pad["D"], [k for _, k in sites]))
            geo.update(mode="point", regs=[merged_regs[k] for _, k in sites], ce=core_end_of(merged, d))
            self._owner_ends(ln, es, d, geo)
        else:
            use_bg = False
            if len(es) > 1 and not special and ln.get("owners"):
                BG = _bg()
                use_bg = bool(self.t.get("bus_bit_groups")) or BG.merged_violates(es, merged_regs, d == "in")
            plan = None
            if use_bg:
                owners = {int(b): set(cs) for b, cs in ln["owners"].items()}
                plan = BG.plan_groups(es, d == "in", len(merged_regs), ln["width"], owners, self.hard)
            native = ln["ist"] > 0 or ln["map_source"] != "rtl"
            regs_k, rev, ce_rev = merged_regs, False, False
            if d == "out" and not kit_order_given:
                if native:                                           # native_istations.source_entries
                    regs_k, rev = kit_order(merged, self.t, d)
                    ce_rev = rev
                elif not ln["bout_pads"] and str(merged.get("launch", "")).startswith("face bus"):       # kit_istations KW-FIX-27: stage 0 at the leaf side
                    regs_k, rev = merged_regs[::-1], True
            if plan is not None:
                per = []
                for j in range(len(merged_regs)):
                    row = [regs_k[j]] * ln["width"]
                    for lo, hi, x, y in plan["stages"][j]:
                        for b in range(lo, min(hi, ln["width"] - 1) + 1):
                            row[b] = (x, y)
                    per.append(row)
                geo.update(mode="bg", regs=regs_k, reversed=rev, bg=per, ce=core_end_of(merged, d))
                self._owner_ends(ln, es, d, geo)
                if plan["unresolved_bits"]:
                    warnings.append("%d bits have no resolvable owner core: they sit at the merged site" % plan["unresolved_bits"])
                warnings.append("per-core bit groups (kit_bus_bitgroups): %s" % ", ".join("%s %d bits" % (c, g["bits"]) for c, g in sorted(plan["groups"].items())))
            else:
                if len(es) > 1 and ln["map_source"] == "rtl" and not ln.get("owners"):
                    warnings.append("%d per-core rows merged at their bits-weighted centroid (no bit owners resolved from the RTL)" % len(es))
                geo.update(mode="ordered" if wide else "point", regs=regs_k, reversed=rev, ce=core_end_of(merged, d, ce_rev))
                self._owner_ends(ln, es, d, geo)
        geo["n"], geo["ys"] = len(geo["regs"]), [p[1] for p in geo["regs"]]
        if geo["mode"] == "ordered":
            geo["xs"] = [row_x_sites(ln["width"], x, self.W) for x, _ in geo["regs"]]
        return geo

    def _owner_ends(self, ln, es, d, geo):
        """lanes with several per-core rows and RTL bit owners: a soft bit's endpoint is the core-side end of its OWNER core's rows (the plan states
        one per core); a bit with no owner has no endpoint.  Single-row lanes: every soft bit takes the row's end (geo["ce"])."""
        if len(es) < 2 or not ln.get("owners"):
            return
        BG = _bg()
        ce_core = {}
        for c in sorted({BG.core_of_entry(e, self.hard) for e in es} - {None}):
            rr = [e for e in es if BG.core_of_entry(e, self.hard) == c and core_end_of(e, d)]
            w = sum(int(e.get("bits", 1)) for e in rr)
            if rr and w:
                ce_core[c] = (sum(core_end_of(e, d)[0] * int(e.get("bits", 1)) for e in rr) / w, sum(core_end_of(e, d)[1] * int(e.get("bits", 1)) for e in rr) / w)
        ceb = []
        for b in range(ln["width"]):
            pts = [ce_core[c] for c in (ln["owners"].get(str(b)) or []) if c in ce_core]
            ceb.append((sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)) if pts else None)
        geo["ce_bits"] = ceb

    @staticmethod
    def _site(geo, j, b):
        if geo["mode"] == "ordered":
            return geo["xs"][j][b // GROUP], geo["ys"][j]
        if geo["mode"] == "bg":
            return geo["bg"][j][b]
        return geo["regs"][j]

    def _hops(self, out, n):
        if n == 0:
            return ["pin->face" if out else "face->pin"], ["pin"]
        names = (["pin->s0"] if out else ["face->s0"]) + ["s%d->s%d" % (j, j + 1) for j in range(n - 1)] + (["s%d->face" % (n - 1)] if out else ["s%d->pin" % (n - 1)])
        return names, [("pin" if out else "face")] + ["inner"] * (n - 1) + [("face" if out else "pin")]

    def _eval(self, ln, geo, poses, detail=False):
        """per-bit evaluation of one row geometry"""
        n, out, W = geo["n"], ln["dir"] == "out", ln["width"]
        edge, xaxis = face_edge(ln["face"], (self.W, self.H)), ln["face"] in ("N", "S")
        names, kind_of = self._hops(out, n)
        hop_w = [[0.0, -1] for _ in names]
        by_kind = {"pin": [0.0, -1], "inner": [0.0, -1], "face": [0.0, -1]}
        legs_bit, over = [], []
        n_hard = n_soft = n_none = 0
        direct = 0.0
        by_port = {}
        offs = [(poses[c][0], self._offsets(ln["bus"], c, poses[c][1])) for c in ln["cores_used"] if c in poses]
        for b in range(W):
            pts = [self._site(geo, j, b) for j in range(n)]
            c = ln["fc"][b]
            fpt = (c, edge) if xaxis else (edge, c)
            pins = [(o[0] + dx, o[1] + dy, dv, r, pk) for o, ol in offs for dx, dy, r, dv, pk in ol[b]]
            if pins:
                n_hard += 1
            else:
                ce = geo["ce_bits"][b] if geo["ce_bits"] is not None else geo["ce"]
                if ln["soft_ok"][b] and ce is not None:
                    pins = [(ce[0], ce[1], 1.0, 0, "(soft)")]
                    n_soft += 1
                else:
                    n_none += 1
            vals = []
            if n == 0:
                for px, py, dv, r, pk in pins:
                    direct = max(direct, md((px, py), fpt))
                    vals.append((0, md((px, py), fpt) / dv))
                    self._by_port(by_port, pk, md((px, py), fpt), dv, r, b)
            else:
                for j in range(n - 1):
                    vals.append((1 + j, md(pts[j], pts[j + 1])))
                end, hi_ = (pts[0], 0) if out else (pts[-1], len(names) - 1)
                if out:
                    vals.append((len(names) - 1, md(pts[-1], fpt)))
                else:
                    vals.append((0, md(fpt, pts[0])))
                for px, py, dv, r, pk in pins:
                    direct = max(direct, md((px, py), end))
                    vals.append((hi_, md((px, py), end) / dv))
                    self._by_port(by_port, pk, md((px, py), end), dv, r, b)
            mx, mh = 0.0, 0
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
        return dict(names=names, hop_w=hop_w, by_kind=by_kind, legs=legs_bit, over=over, direct=direct, n_hard=n_hard, n_soft=n_soft, n_none=n_none,
                    by_port=by_port)

    @staticmethod
    def _by_port(acc, key, direct, dv, relay, bit):
        """per (core) port: the worst direct pin <-> station leg and the leg after the relay split, with the bit of the worst direct leg"""
        e = acc.get(key)
        if e is None:
            e = acc[key] = {"direct_um": 0.0, "leg_um": 0.0, "bit": -1, "relay": relay, "divisor": dv}
        if direct > e["direct_um"]:
            e.update(direct_um=direct, bit=bit, relay=relay, divisor=dv)
        e["leg_um"] = max(e["leg_um"], direct / dv)

    # -- per-bit exact result
    def row(self, conn, regs_um=None, xr_origin=None, xr_orient=None, from_um=None, to_um=None, kit_order_given=False, frame_flip=False,
            detail=False, entry=None, in_model=None, entries=None, core_poses=None):
        if conn.startswith("ft:"):
            return self._ft_row(conn[3:], regs_um, detail, core_poses)
        bus = conn[4:] if conn.startswith("bus:") else conn
        _check_in_model(self.tn, in_model)
        ln = self._lane(bus)
        poses = self._poses(xr_origin, xr_orient, frame_flip, core_poses)
        regs_um = self._unflip(regs_um, frame_flip, poses)
        geo = self._geometry(ln, regs_um, from_um, to_um, kit_order_given, entry, entries, in_model)
        r = self._eval(ln, geo, poses, detail)
        hw = r["hop_w"]
        wi = max(range(len(hw)), key=lambda i: hw[i][0])
        res = {
            "conn": "bus:" + bus, "bus": bus, "dir": ln["dir"], "face": ln["face"], "width": ln["width"], "mode": "no-row" if geo["n"] == 0 else
            {"ordered": "ordered-row", "point": "point", "bg": "per-core-bit-groups"}[geo["mode"]],
            "map_source": ln["map_source"], "n_stations": geo["n"], "stations": [list(p) for p in geo["regs"]], "reversed": geo["reversed"],
            "bits_without_pin": r["n_soft"] + r["n_none"], "bits_hard_pin": r["n_hard"], "bits_soft_endpoint": r["n_soft"], "bits_no_endpoint": r["n_none"],
            "endpoint_cores": sorted(self.endpoint), "soft_endpoint": self.soft_mode,
            "worst_um": round(hw[wi][0], 3), "worst_bit": hw[wi][1], "worst_hop": r["names"][wi],
            "worst_by_kind": {k: {"um": round(v[0], 3), "bit": v[1]} for k, v in r["by_kind"].items()},
            "hops": [{"name": nm, "worst_um": round(w[0], 3), "worst_bit": w[1]} for nm, w in zip(r["names"], hw)],
            "limit_um": self.limit, "n_over": len(r["over"]), "over": r["over"], "warnings": list(geo["warnings"]),
            "relay_credit": self.relay_credit, "relay_model": self.relay_model_text, "model_fallback": bool(self.fallback and ln["relayed"]),
            "pin_direct_um": round(r["direct"], 3),
            "by_port": {k: {"direct_um": round(v["direct_um"], 3), "leg_um": round(v["leg_um"], 3), "bit": v["bit"], "relay": v["relay"],
                            "divisor": round(v["divisor"], 4)} for k, v in sorted(r["by_port"].items())}}
        if self.fallback and ln["relayed"]:
            res["warnings"].insert(0, MODEL_FALLBACK_MSG)
        if ln["pad"] and ln["dir"] == "in":
            res["lane_pad"] = ln["pad"]
            if (in_model or self.in_model) == "plan" and ln["pad"]["D"] < geo["n"]:
                res["warnings"].append("bound lane pad D=%d < %d planned stations (in_model=plan judges the planned stations; "
                                       "in_model=bound judges what the kit seats)" % (ln["pad"]["D"], geo["n"]))
        if r["n_soft"]:
            res["warnings"].append("%d bits use the plan's core-side row end as endpoint (soft endpoint assumption)" % r["n_soft"])
        if geo["n"] == 0 and not r["n_hard"] and not r["n_soft"]:
            res["warnings"].append("no station row and no endpoint for any bit: nothing was judged (0.0 um is not a measurement)")
        rects = self._band_rects(bus) if ln["dir"] == "in" and geo["n"] else []
        if rects:                                              # the landing ring of this lane: a bound, not a site
            near = far = 0.0
            for b in range(ln["width"]):
                p0 = self._site(geo, 0, b)
                near, far = max(near, min(rect_dist(p0, q)[0] for q in rects)), max(far, max(rect_dist(p0, q)[1] for q in rects))
            res.update(ring_to_st0_near_um=round(near, 3), ring_to_st0_far_um=round(far, 3), ring_band_rects=rects)
            res["warnings"].append("ring -> st0: the landing-ring flop site is chosen at place time: ring_to_st0_near_um / _far_um bound it")
        if detail:
            res["leg_um"] = [round(v, 3) for v in r["legs"]]
        return res

    def _band_rects(self, name):
        band = ((self.t.get("clock") or {}).get("landing_contract") or {}).get("bands", {}).get(name)
        if not band:
            return []
        return [r for r in (band.get("rects_um") or ([band["rect_um"]] if band.get("rect_um") else [])) if len(r) == 4]

    def _lane(self, bus):
        if bus not in self.lanes:
            raise LeafLegError(self.tn, "bus:" + bus, self.skipped.get(bus) or "not a selected lane of this type (lanes: %s)" % ", ".join(sorted(self.lanes)))
        return self.lanes[bus]

    # -- fast exact worst
    def worst_leg_um(self, conn, regs_um=None, xr_origin=None, xr_orient=None, which="all", detail=False, from_um=None, to_um=None,
                     kit_order_given=False, frame_flip=False, entry=None, in_model=None, entries=None, core_poses=None):
        if which not in ("all", "pin", "inner", "face"):
            raise LeafLegError(self.tn, conn, "which must be all | pin | inner | face, not %r" % (which,))
        if conn.startswith("ft:"):
            r = self._ft_row(conn[3:], regs_um, False, core_poses)
            v = r["worst_um"] if which == "all" else r["worst_by_kind"].get(which, {"um": 0.0})["um"]
            return dict(r["worst_by_kind"], worst_um=v) if detail else v
        bus = conn[4:] if conn.startswith("bus:") else conn
        _check_in_model(self.tn, in_model)
        ln = self._lane(bus)
        poses = self._poses(xr_origin, xr_orient, frame_flip, core_poses)
        regs_um = self._unflip(regs_um, frame_flip, poses)
        geo = self._geometry(ln, regs_um, from_um, to_um, kit_order_given, entry, entries, in_model)
        n = geo["n"]
        if n == 0 or geo["mode"] == "bg" or geo["ce_bits"] is not None:
            r = self._eval(ln, geo, poses)
            worst = {k: v[0] for k, v in r["by_kind"].items()}
        else:
            ordered, out = geo["mode"] == "ordered", ln["dir"] == "out"
            edge, xaxis = face_edge(ln["face"], (self.W, self.H)), ln["face"] in ("N", "S")
            worst = {"pin": 0.0, "inner": 0.0, "face": 0.0}
            gl = range(len(geo["xs"][0])) if ordered else (0,)
            site = lambda j, g: (geo["xs"][j][g], geo["ys"][j]) if ordered else geo["regs"][j]
            if which in ("all", "inner"):
                for g in gl:
                    for j in range(n - 1):
                        a, c = site(j, g), site(j + 1, g)
                        worst["inner"] = max(worst["inner"], abs(a[0] - c[0]) + abs(a[1] - c[1]))
            if which in ("all", "face"):
                end = n - 1 if out else 0
                for g, (cmin, cmax) in self._face_ext(bus, ordered).items():
                    x, y = site(end, g)
                    v = (max(abs(x - cmin), abs(x - cmax)) + abs(y - edge)) if xaxis else (max(abs(y - cmin), abs(y - cmax)) + abs(x - edge))
                    worst["face"] = max(worst["face"], v)
            if which in ("all", "pin"):
                pend = 0 if out else n - 1
                for core in ln["cores_used"]:
                    if core not in poses:
                        continue
                    (ox, oy), orient = poses[core]
                    for (g, dv), (mnS, mxS, mnD, mxD) in self._pin_ext(bus, core, orient, ordered).items():
                        x, y = site(pend, g)
                        X, Y = x - ox, y - oy
                        v = max((X + Y) - mnS, mxS - (X + Y), (X - Y) - mnD, mxD - (X - Y)) / dv
                        worst["pin"] = max(worst["pin"], v)
                ce = geo["ce"]
                if ce is not None:
                    for g in self._soft_groups(bus, ordered):
                        x, y = site(pend, g)
                        worst["pin"] = max(worst["pin"], abs(x - ce[0]) + abs(y - ce[1]))
        v = max(worst.values()) if which == "all" else worst[which]
        return dict(worst, worst_um=v) if detail else v

    # -- feed-through slots
    def _ft_row(self, name, regs_um=None, detail=False, core_poses=None):
        conn = "ft:" + name
        s = self.ft.get(name)
        if s is None:
            raise LeafLegError(self.tn, conn, "not a selected ft slot (include_ft=True; slots: %s)" % ", ".join(sorted(self.ft)))
        W = int(s["width"])
        regs = [tuple(map(float, p)) for p in (regs_um if regs_um is not None else s.get("regs_um") or [])]
        sites = s.get("bit_sites_um")
        if not regs and not (sites and s.get("explicit_stage0")):
            raise LeafLegError(self.tn, conn, "ft slot has no regs_um (stage 0 site)")
        n = int(s.get("stations", len(regs) or (len(sites) if sites else 0)))
        if regs_um is None and len(regs) not in (0, n) and not sites:
            raise LeafLegError(self.tn, conn, "ft slot regs_um has %d stations, the slot says %d" % (len(regs), n))

        def st(j, b):
            if sites is not None:
                if s.get("explicit_stage0") and len(sites) == n:
                    return tuple(sites[j][b])
                if j >= 1 and j - 1 < len(sites):
                    return tuple(sites[j - 1][b])
            return regs[min(j, len(regs) - 1)]
        pin = lambda side: face_coords({"window_um": s[side + "_window_um"], "width": W, "layers": s.get("layers"),
                                        "order": s.get(side + "_order", s.get("order", "lsb_low"))}, W)
        fin, fout = pin("in"), pin("out")
        ein, eout = face_edge(s["in_face"], (self.W, self.H)), face_edge(s["out_face"], (self.W, self.H))
        pt_in = lambda b: (fin[b], ein) if s["in_face"] in ("N", "S") else (ein, fin[b])
        pt_out = lambda b: (fout[b], eout) if s["out_face"] in ("N", "S") else (eout, fout[b])
        rects = self._band_rects(name + "_i")
        names = ["in->s0"] + ["s%d->s%d" % (j, j + 1) for j in range(n - 1)] + ["s%d->out" % (n - 1)]
        hop_w = [[0.0, -1] for _ in names]
        near_w = far_w = 0.0
        legs_bit, over = [], []
        for b in range(W):
            pts = [st(j, b) for j in range(n)]
            vals = [md(pt_in(b), pts[0])] + [md(pts[j], pts[j + 1]) for j in range(n - 1)] + [md(pts[-1], pt_out(b))]
            for i, v in enumerate(vals):
                if v > hop_w[i][0]:
                    hop_w[i] = [v, b]
            mx = max(vals)
            if rects:
                nr = min(rect_dist(pts[0], r)[0] for r in rects)
                fr = max(rect_dist(pts[0], r)[1] for r in rects)
                near_w, far_w = max(near_w, nr), max(far_w, fr)
            legs_bit.append(mx)
            if mx > self.limit:
                over.append({"bit": b, "leg_um": round(mx, 3), "hop": names[vals.index(mx)]})
        wi = max(range(len(names)), key=lambda i: hop_w[i][0])
        kind = lambda i: "inner" if 0 < i < len(names) - 1 else "face"
        bk = {"pin": {"um": 0.0, "bit": -1}, "inner": {"um": 0.0, "bit": -1}, "face": {"um": 0.0, "bit": -1}, "ring": {"um": round(far_w, 3), "bit": -1}}
        for i, (v, b) in enumerate(hop_w):
            if v > bk[kind(i)]["um"]:
                bk[kind(i)] = {"um": round(v, 3), "bit": b}
        res = {"conn": conn, "bus": name, "dir": "ft", "face": s["in_face"] + ">" + s["out_face"], "width": W, "mode": "ft-slot", "map_source": "plan",
               "n_stations": n, "stations": [list(p) for p in regs], "reversed": False, "bits_without_pin": 0, "bits_hard_pin": 0, "bits_soft_endpoint": 0,
               "bits_no_endpoint": 0, "worst_um": round(hop_w[wi][0], 3), "worst_bit": hop_w[wi][1], "worst_hop": names[wi], "worst_by_kind": bk,
               "hops": [{"name": nm, "worst_um": round(w[0], 3), "worst_bit": w[1]} for nm, w in zip(names, hop_w)],
               "limit_um": self.limit, "n_over": len(over), "over": over, "warnings": [], "relay_credit": False, "pin_direct_um": 0.0,
               "ring_to_st0_far_um": round(far_w, 3) if rects else None, "ring_to_st0_near_um": round(near_w, 3) if rects else None,
               "ring_band_rects": rects}
        if rects:
            res["warnings"].append("ring -> st0: the ring flop site is chosen at place time, not in the plan: ring_to_st0_far_um / _near_um bound it "
                                   "(band rect corner farthest / nearest to the st0 site)")
            if far_w > self.limit:
                res["warnings"].append("ring_to_st0_far_um %.1f > %.0f: over the limit only if the ring flop sits at the far end of its band" % (far_w, self.limit))
        if detail:
            res["leg_um"] = [round(v, 3) for v in legs_bit]
        return res


def legs(type_dict, bit_map, xr_pins, limit=LIMIT_UM, lanes=None, relay_credit=True, in_model="plan", xr_origin=None, xr_orient=None,
         overrides=None, detail=False, type_name=None, endpoint_cores=None, soft_endpoint=None, include_ft=False, core_poses=None,
         budgets=None, relay_half=True, plan_type=None, require_budgets=False, budgets_note=None):
    """every selected lane row (and ft slot) of the type, per bit; overrides = {conn: {"regs_um": ..., "from_um": ..., "to_um": ...}} candidate rows"""
    m = LegModel(type_dict, bit_map, xr_pins, limit=limit, lanes=lanes, relay_credit=relay_credit, in_model=in_model,
                 endpoint_cores=endpoint_cores, soft_endpoint=soft_endpoint, include_ft=include_ft, type_name=type_name,
                 budgets=budgets, relay_half=relay_half, plan_type=plan_type, require_budgets=require_budgets, budgets_note=budgets_note)
    poses = m._poses(xr_origin, xr_orient, False, core_poses)
    rows = {}
    for conn in ["bus:" + b for b in m.lanes] + ["ft:" + n for n in m.ft]:
        ov = (overrides or {}).get(conn, {})
        rows[conn] = m.row(conn, xr_origin=xr_origin, xr_orient=xr_orient, detail=detail, core_poses=core_poses, **ov)
    worst = max(rows.values(), key=lambda r: r["worst_um"], default=None)
    xr = poses.get(m.dcore) if m.dcore else None
    return {"type": type_name or type_dict.get("module"), "limit_um": float(limit), "relay_model": m.relay_model, "model": m.model, "in_model": m.in_model,
            "xr": {"origin_um": list(xr[0]), "orient": xr[1]} if xr else None, "rows": rows, "skipped": dict(m.skipped),
            "summary": {"rows": len(rows), "n_over_total": sum(r["n_over"] for r in rows.values()),
                        "worst_um": worst["worst_um"] if worst else 0.0, "worst_row": worst["conn"] if worst else None,
                        "fallback_rows": [c for c, r in rows.items() if r["map_source"] not in ("rtl", "plan")],
                        "soft_endpoint_bits": sum(r["bits_soft_endpoint"] for r in rows.values())}}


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
        raise LeafLegError(type_dict.get("module"), None, "leaf_leg_exact.worst_leg_um: no core pins (configure(bit_map, pins) or pass xr_pins=)")
    m = LegModel(type_dict, bm, pins, **dict(_DEFAULTS["kw"], **kw))
    _MODELS[id(type_dict)] = (type_dict, m)
    return m


def worst_leg_um(type_dict, conn_name, regs_um=None, xr_origin=None, xr_orient=None, *, bit_map=None, xr_pins=None, model=None, **kw):
    """exact worst bit leg (um) of row `conn_name` -- see the module doc.  kw: which, detail, from_um, to_um, kit_order_given, frame_flip,
    in_model, entries, core_poses"""
    m = model or model_for(type_dict, bit_map, xr_pins)
    return m.worst_leg_um(conn_name, regs_um=regs_um, xr_origin=xr_origin, xr_orient=xr_orient, **kw)


# ------------------------------------------------------------------------------------------------ CLI
def load_plan_type(plan_path, type_name, info=None):
    """(type dict, plan top-level budgets or {}) of a plan json (partition_types), a scope json (types) or {type: dict}; info (dict) receives
    info["budgets_note"]: where the budgets came from, or that the file is a scoped file WITHOUT them (relay_mid_half weights unavailable)"""
    try:
        d = json.load(open(plan_path))
    except (OSError, ValueError) as e:
        raise LeafLegError(type_name, None, "cannot read plan %s: %s" % (plan_path, e))
    bud = d.get("budgets") if isinstance(d.get("budgets"), dict) else {}
    if info is not None:
        scoped = "partition_types" not in d
        info["budgets_note"] = ("plan file %s" % plan_path) if bud else (
            "NONE: %s %s has no top-level budgets: relay_mid_half seat weights are unavailable -- pass --budgets FILE" %
            ("scoped file" if scoped else "plan file", plan_path))
    for key in ("partition_types", "types"):
        if isinstance(d.get(key), dict) and type_name in d[key]:
            return d[key][type_name], bud
    if type_name in d and isinstance(d[type_name], dict):
        return d[type_name], bud
    raise LeafLegError(type_name, None, "type not found in %s" % plan_path)


def load_type(plan_path, type_name):
    return load_plan_type(plan_path, type_name)[0]


def resolve_core_pins(type_dict, plan_path, pins=None, pins_root=None, only=None):
    """{core inst: XrPins} from each hard core's pins_file (roots, tree-relative only: --pins-root, then the plan's directory;
    each as <root>/<pins_file> or <root>/inputs/core_pins/<basename>); --pins FILE = the u_xr table"""
    tn, out, cache = type_dict.get("module"), {}, {}
    ct = core_table(type_dict)
    if pins:
        dc = default_core_of(type_dict)
        if dc is None:
            raise LeafLegError(tn, None, "--pins FILE is the u_xr table but the type has no u_xr core (use --pins-root)")
        out[dc] = XrPins.load(pins)
    roots = [pins_root, os.path.dirname(os.path.abspath(plan_path))]
    for inst, c in ct.items():
        if inst in out or (only is not None and inst not in only) or not c.get("pins_file"):
            continue
        rel = c["pins_file"]
        for r in roots:
            if not r:
                continue
            for p in (os.path.join(r, rel), os.path.join(r, "inputs", "core_pins", os.path.basename(rel))):
                if os.path.isfile(p):
                    if p not in cache:
                        cache[p] = XrPins.load(p)
                    out[inst] = cache[p]
                    break
            if inst in out:
                break
    return out


def resolve_pins(type_dict, plan_path, pins=None, pins_root=None):
    """path of the u_xr pins json (kept for callers of the 11-28 CLI)"""
    xr = next((h for h in type_dict["hard_cores"] if h["inst"].endswith("u_xr")), None)
    if pins:
        return pins
    if xr is None:
        raise LeafLegError(type_dict.get("module"), None, "the type has no u_xr core")
    for r in (pins_root, os.path.dirname(os.path.abspath(plan_path))):
        for p in (os.path.join(r or "", xr.get("pins_file", "")), os.path.join(r or "", "inputs", "core_pins", os.path.basename(xr.get("pins_file", "")))):
            if r and os.path.isfile(p):
                return p
    raise LeafLegError(type_dict.get("module"), None, "xr pins json %s not found (use --pins FILE or --pins-root DIR)" % xr.get("pins_file"))


def format_report(res):
    xr = res["xr"]
    rm = res.get("relay_model") or {}
    lines = ["type %s  %slimit %.0f um  in_model %s  relay model: %s [source %s]" % (res["type"], ("xr %s %s  " % (xr["origin_um"], xr["orient"])) if xr else "", res["limit_um"],
                                                                                   res.get("in_model", "plan"), rm.get("text", "?"), rm.get("source", "?"))]
    if (res.get("model") or {}).get("fallback"):
        lines.append("!! " + MODEL_FALLBACK_MSG + "  Rows: " + ", ".join(res["model"]["fallback_rows"]))
    for conn, r in res["rows"].items():
        k = r["worst_by_kind"]
        extra = ("  ring->st0 %.0f..%.0f" % (r["ring_to_st0_near_um"], r["ring_to_st0_far_um"])) if r.get("ring_to_st0_far_um") is not None else ""
        rel = ["%s %.1f->%.1f (/%.2f)" % (pk, v["direct_um"], v["leg_um"], v["divisor"]) for pk, v in sorted(r.get("by_port", {}).items()) if v["divisor"] != 1.0]
        extra += ("  relayed pin legs: " + ", ".join(rel)) if rel else ""
        lines.append("%-16s %-3s %s W%-4d n=%d%s %-19s worst %6.1f um (bit %d, %s)  pin %6.1f (direct %6.1f) inner %6.1f face %6.1f  over%.0f: %d bits  map=%s%s%s" % (
            conn, r["dir"], r["face"], r["width"], r["n_stations"], " REV" if r["reversed"] else "    ", r["mode"], r["worst_um"], r["worst_bit"],
            r["worst_hop"], k["pin"]["um"], r["pin_direct_um"], k["inner"]["um"], k["face"]["um"], res["limit_um"], r["n_over"], r["map_source"], extra,
            "".join("\n    WARN " + w for w in r["warnings"])))
    for bus, why in sorted(res.get("skipped", {}).items()):
        lines.append("SKIPPED %s: %s" % (bus, why))
    s = res["summary"]
    lines.append("summary: %d rows, %d bits over %.0f um, worst %.1f um (%s)%s%s" % (
        s["rows"], s["n_over_total"], res["limit_um"], s["worst_um"], s["worst_row"],
        ("; FALLBACK bit map (name-order) for " + ", ".join(s["fallback_rows"])) if s["fallback_rows"] else "",
        ("; %d bits use the soft (plan row end) endpoint" % s["soft_endpoint_bits"]) if s["soft_endpoint_bits"] else ""))
    return "\n".join(lines)


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(prog="leaf_leg_exact.py", description=__doc__.split("\n")[0],
                                 epilog="exit codes: 0 ok | 1 --strict and bits over the limit | 2 failure | 3 no leaf lanes / ft slots to check")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="exact per-bit leg of every selected lane row of one type")
    c.add_argument("plan")
    c.add_argument("--type", required=True)
    c.add_argument("--rtl", help="bound RTL: bind output dir (rtl/<module>.sv) or the .sv file; without it every lane uses the fallback map")
    c.add_argument("--pins", help="u_xr pins json (default: each hard core's pins_file under --pins-root / the plan dir)")
    c.add_argument("--pins-root")
    c.add_argument("--json", dest="json_out")
    c.add_argument("--limit", type=float, default=LIMIT_UM)
    c.add_argument("--lanes", default=",".join(LANE_PREFIXES), help="comma list of bus-name prefixes")
    c.add_argument("--ft", action="store_true", help="also the feed-through slots (in pin -> st0 -> ... -> out pin, ring -> st0 bounds)")
    c.add_argument("--no-relay-credit", action="store_true", help="direct pin <-> station legs (default: a relay on the pin leg splits it)")
    c.add_argument("--in-model", choices=("plan", "bound"), default="plan")
    c.add_argument("--budgets", help="json with the plan's budgets (relay_mid_half_types) when PLAN is a scoped file without them")
    c.add_argument("--require-budgets", action="store_true", help="fail (exit 2) instead of falling back to the equal split when the plan budgets are missing "
                   "and a lane has relay registers (--strict implies it)")
    c.add_argument("--no-relay-half", action="store_true", help="split a relayed pin leg equally 1/(relay+1) instead of the plan's relay_mid_half weights")
    c.add_argument("--soft-endpoint", choices=("plan", "none"), default=None, help="default: plan for types without u_xr, none otherwise")
    c.add_argument("--detail", action="store_true", help="per-bit legs in the json")
    c.add_argument("--strict", action="store_true", help="exit 1 when any bit is over the limit")
    a = ap.parse_args(argv)
    try:
        info = {}
        t, budgets = load_plan_type(a.plan, a.type, info)
        if a.budgets:
            try:
                budgets = json.load(open(a.budgets))
            except (OSError, ValueError) as e:
                raise LeafLegError(a.type, None, "cannot read --budgets %s: %s" % (a.budgets, e))
            info["budgets_note"] = "--budgets %s" % a.budgets
        if not budgets and not a.no_relay_half and not a.no_relay_credit:
            sys.stderr.write("leaf_leg_exact: NOTE %s\n" % info.get("budgets_note"))
        prefixes = tuple(x for x in a.lanes.split(",") if x)
        dc = default_core_of(t)
        pins = resolve_core_pins(t, a.plan, a.pins, a.pins_root, only=None if dc is None else {dc})
        if dc is not None and dc not in pins and leaf_buses(t, prefixes):
            # a wrong --pins-root used to drop every u_xr endpoint and report "0 bits over" (S81-DSDVDENS 11-30)
            raise LeafLegError(a.type, None, "no pin table for default core %s: pass --pins-root <dir holding its pins_file> (or --pins FILE)" % dc)
        if not a.ft and not leaf_buses(t, prefixes):
            raise NoLeafLanes(a.type, None, "no bus named %s* (no leaf lanes here)" % "*/".join(prefixes))
        bm = bit_map_for_type(t, a.rtl, pins, prefixes) if leaf_buses(t, prefixes) else {"lanes": {}}
        lanes = list(leaf_buses(t, prefixes))
        if not bm["lanes"] and not a.ft:
            raise LeafLegError(a.type, None, "no lane resolved: pass --rtl DIR (bound RTL) -- fallback maps exist for dsdv u_xr types only")
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)          # the CLI reports MODEL-FALLBACK itself (stderr below)
            res = legs(t, bm, pins, limit=a.limit, lanes=lanes, relay_credit=not a.no_relay_credit, in_model=a.in_model, detail=a.detail,
                       type_name=a.type, soft_endpoint=a.soft_endpoint, include_ft=a.ft, budgets=budgets, relay_half=not a.no_relay_half,
                       require_budgets=a.require_budgets or a.strict, budgets_note=info.get("budgets_note"))
        if res["model"]["fallback"]:
            sys.stderr.write("leaf_leg_exact: %s Rows: %s\n" % (MODEL_FALLBACK_MSG, ", ".join(res["model"]["fallback_rows"])))
    except LeafLegError as e:
        sys.stderr.write("leaf_leg_exact: %s%s\n" % ("NO-LEAF-LANES " if isinstance(e, NoLeafLanes) else "ERROR ", e))
        return e.exit_code
    except (OSError, ValueError, KeyError) as e:
        sys.stderr.write("leaf_leg_exact: ERROR %s: %s: %s\n" % (a.type, type(e).__name__, e))
        return 2
    print(format_report(res))
    if a.json_out:
        json.dump(res, open(a.json_out, "w"), indent=1)
    return 1 if a.strict and res["summary"]["n_over_total"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
