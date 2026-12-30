"""die_plan.json schema, loader and validator (TOPDOWN-PLAN, owner-approved 2026-10-23).

One die_plan.json per die (physical/die_plan/<die>/die_plan.json) is the single source the G0 checker and every
generator (partition wrapper RTL, partition physical spec, latency table, die assembly) read.  The full field reference
is tools/die_plan/README.md; the machine-readable JSON schema is tools/die_plan/die_plan.schema.json (written from
SCHEMA below by `python3 tools/die_plan/schema.py dump-schema`).

    python3 tools/die_plan/schema.py validate PLAN.json        # structure + references; exit 1 on error
    python3 tools/die_plan/schema.py dump-schema [OUT.json]

Conventions (binding for every tool):
- Units are um and ps.  The die frame has its origin at the die's lower-left corner.
- A partition instance is placed with `origin_um` = the lower-left corner of its placed bounding box and `orient`
  (R0, MX, MY, R180; as DEF/ODB).  Coordinates inside `partition_types` are in the TYPE frame (R0, origin lower-left).
- A port is one inter-partition signal bundle on ONE shared face.  `face` is the face of the SOURCE partition in the
  DIE frame; the destination uses the opposite face.  `window_um` = [lo, hi] along that face in DIE coordinates
  (y for E/W faces, x for N/S faces).  For a port whose src is "@die", `face` is the dst partition's face on the
  die edge.  Both partitions get pins at exactly the same die coordinates (pin_positions()).
- Every port is registered on both sides (a boundary flop at the source pin and at the destination pin).  On the side
  of a REGISTERED-PIN hard partition (its single hard core declares `registered_pins`, tools/die_plan/hard_pinreg.py)
  that flop is the macro's own registered pin (lib: setup+hold / clk->q), not a generated station.
- A feedthrough slot `S` of a partition type defines two buses `S_i` (in, on `in_face`) and `S_o` (out, on `out_face`),
  with `stations` reset-less data registers (+ one reset epoch bit) between them.
- A lane is an ordered list of ports; consecutive ports meet inside a partition at the `_i`/`_o` buses of one ft slot.
  Latency (register stages the lane adds between source leaf and destination leaf) = source out boundary flop +
  sum(stations of crossed slots) + destination in boundary flop + fixed_cycles (lane_latency()).
- Part name "@die" in a port endpoint is the die boundary (bumps / die IO); its bus is the die-level port name.
"""
import bisect
from fractions import Fraction
import json
import math
import re
import sys
from pathlib import Path

if str(Path(__file__).resolve().parent) not in sys.path:      # `python3 -I schema.py validate ...`: isolated mode drops the script
    sys.path.append(str(Path(__file__).resolve().parent))      # directory, and the sibling imports (parent_id_straps) then fail

SCHEMA_ID = "opentallas.die_plan.v1"
DIE_PART = "@die"
FACES = ("N", "S", "E", "W")
OPP = dict(N="S", S="N", E="W", W="E")
ORIENTS = ("R0", "MX", "MY", "R180")
KINDS = ("data", "ctl", "clock", "reset")
STATUS = ("reuse", "rework", "new")

# ASAP7 ORFS tracks (platform openRoad/make_tracks.tcl): H layers use y tracks, V layers x tracks.
ASAP7_LAYERS = [
    dict(name="M2", dir="H", pitch_um=0.036, offset_um=0.045),
    dict(name="M3", dir="V", pitch_um=0.036, offset_um=0.009),
    dict(name="M4", dir="H", pitch_um=0.048, offset_um=0.024),
    dict(name="M5", dir="V", pitch_um=0.048, offset_um=0.024),
    dict(name="M6", dir="H", pitch_um=0.064, offset_um=0.032),
    dict(name="M7", dir="V", pitch_um=0.064, offset_um=0.032),
    dict(name="M8", dir="H", pitch_um=0.080, offset_um=0.040),
    dict(name="M9", dir="V", pitch_um=0.080, offset_um=0.040),
]
# STACK13 die (OWNER 12-08 "ASAP7 plus four layers", tools/die_plan/stack13.py): M10 H / M11 V signal at 124 nm, M12 H / M13 V thick
# 720 nm = die PG, die clock, die reset (no block signal on M12+).  Added to Plan.layers ONLY for a plan whose layer_budget.die_layers
# names M12 or M13, so every pre-stack13 plan (q6c, formG ...) sees exactly ASAP7_LAYERS as before.
STACK13_LAYERS = [
    # M10 / M11 (124 nm signal, a listed exception) are in STACK13_SIGNAL_EXC and join Plan.layers only when the plan lists them.
    dict(name="M12", dir="H", pitch_um=0.720, offset_um=0.360),
    dict(name="M13", dir="V", pitch_um=0.720, offset_um=0.360),
]


STACK13_SIGNAL_EXC = [
    dict(name="M10", dir="H", pitch_um=0.124, offset_um=0.062),
    dict(name="M11", dir="V", pitch_um=0.124, offset_um=0.062),
]


def stack13_lists_layer(layer_budget, name):
    """True when the plan's layer_budget names `name` anywhere (die_layers, ft_route_layers, partition_signal_max ...)"""
    for v in (layer_budget or {}).values():
        if v == name or (isinstance(v, (list, tuple)) and name in v):
            return True
    return False


def is_stack13_die(layer_budget):
    """True when the die infrastructure layers are M12 / M13 (the stack13 die)"""
    return any(L in ("M12", "M13") for L in (layer_budget or {}).get("die_layers") or ())


# M4-M9 (the pin layers) use SYMMETRIC tracks, offset = pitch / 2 (platform make_tracks: 0.012 / 0.016 / 0.116).  With
# partition origins and outlines on the die lattice (GRID_UM, a multiple of every pitch), a track at offset + k*p in the
# type frame lands on a die track for R0, MX, MY and R180 instances alike (h - (p/2 + k p) = p/2 + (h/p - k - 1) p),
# so mirrored / shifted copies of one partition type share one pin table and one hardened view.  The generated
# partition and die kits write these tracks (gen_phys.make_tracks_tcl); M1-M3 keep the platform cell-access tracks.
# 8.64 um = lcm(row 0.27, site 0.054, M2..M9 pitches, PG 4.32/8.64): the DIE LATTICE.  Partition origins and outlines
# on it keep rows, sites, tracks and PG identical in the die and every partition frame, for every orient.
# ORFS base unit (COORD 10-23, mock-array): 2.16 um = 45 x 0.048 = 40 x 0.054 = 8 x 0.27.  grid_um must be a multiple of
# it AND of every pin-layer pitch: 2.16 alone is NOT a multiple of the M6/M7 pitch 0.064 (33.75 tracks), so pins on
# M6/M7 need the 8.64 lattice (4 base units).  Channel widths are multiples of grid_um (8.64 = 4 units, 17.28 = 8).
BASE_LATTICE_UM = 2.16
GRID_UM = 8.64

FACE_PINS_HARD_CAP = 16.0   # pins/um per face pin layer pair: no type budget above this (COORD KV RULING 10-25 (a))
DEFAULT_BUDGETS = dict(face_pins_per_um=6.0, face_pin_layers=2, face_window_um=10.0, pin_track_max=0.6,
                       cut_ratio_max=0.6, cut_step_um=250.0, pin_reg_p90_um=30.0,
                       # R3 (METHODOLOGY 5.1 / ruling 9.4, 2026-10-24; was 750 COORD 10-23): ft stations at most
                       # 405 um apart on every die (SIGNAL_REACH_UM, a ceiling: a plan may only lower it); R4 (CP1 r8 RULING 21:26):
                       # partition clock tap GRID at <= 400 um pitch covering all sinks (CP1 r6: 16 taps @400 =
                       # face-flop spread 68/57 ps TT, seam skew <= 52)
                       ft_station_max_um=405.0, tap_pitch_um=400.0,
                       # PLAN-TOOL5 (COORD 10-23 die review): G0C reach = hop <= reach_margin x the per-layer measured
                       # reach (reach.py); die IO bump fields within io_edge_max_um of a die edge (die_io.py)
                       reach_margin=0.9, io_edge_max_um=200.0)
DEFAULT_CLOCK = dict(insertion_ps=250.0, insertion_tol_ps=40.0, neighbour_skew_ps=80.0, face_xing="budgeted")
DEFAULT_RESET = dict(sync_stages=2, data_reset=False, epoch_bit=True, release="counted")
# METHODOLOGY 5.1 / ruling 9.3 (B#12, 2026-10-24): ALL signal routing -- partition pins, ft and die-top nets -- on
# <= M7; M8/M9 carry only the die clock spine, die reset and PG.  One-cycle signal hop = the 405-um M4-M7 figure
# (reach.py).  `ft_reserved` and any signal on M8/M9 are G0 ERRORs (check.py `m89_signals`); cut_avail is not a
# signal capacity any more (kept in the schema for old plans, ignored by the cut checks).
SIGNAL_LAYER_MAX = "M7"
RESERVED_DIE_LAYERS = ("M8", "M9")
SIGNAL_REACH_UM = 405.0
DEFAULT_LAYER_BUDGET = dict(partition_signal_max="M7", die_layers=["M8", "M9"],
                            die_use=["clock_spine", "reset", "pg"],
                            cut_avail={"M8": 0.0, "M9": 0.0})

# ---------------------------------------------------------------------------------------------------------- schema
_num = {"type": "number"}
_nonneg = {"type": "number", "minimum": 0}
_pos = {"type": "number", "exclusiveMinimum": 0}
_xy = {"type": "array", "items": _num, "minItems": 2, "maxItems": 2}
_wh = {"type": "array", "items": _pos, "minItems": 2, "maxItems": 2}
_rect = {"type": "array", "items": _num, "minItems": 4, "maxItems": 4}
_name = {"type": "string", "minLength": 1}
_early_late = {"type": "object", "required": ["early", "late"], "additionalProperties": False,
               "properties": {"early": {"type": "number", "minimum": 0}, "late": {"type": "number", "minimum": 0}}}
_layer = {"type": "string", "pattern": "^M([1-9]|1[0-3])$"}   # M10-M13: stack13 die (OWNER 12-08), see STACK13_LAYERS
# C-DIECLOCK-TRUNK-UNPINNED: one plan-relative file of the die clock tree of record, pinned by sha12 (sha256 hex, first 12)
_tor_file = {"type": "object", "additionalProperties": False, "required": ["path", "sha12"],
             "properties": {"path": {"type": "string", "minLength": 1}, "sha12": {"type": "string", "pattern": "^[0-9a-f]{12}$"}}}
_win = {"type": "array", "items": _num, "minItems": 2, "maxItems": 2}
_lays = {"type": "array", "items": _layer, "minItems": 1, "maxItems": 3}   # 3 only on a face_layers face (G0 faces)
_order = {"enum": ["lsb_low", "lsb_high"]}
_end = {"type": "object", "required": ["part", "bus"], "additionalProperties": False,
        "properties": {"part": _name, "bus": _name}}
# PATH-KV-POR 10-25 (reset_tree.py "die reset pad"): the die reset source may name its ONE external reset pad (a die_io
# entry kind die_root_pad), the pad's declared analog loads (PLL por_n: {inst, pin} in the root partition), the leaf
# power-on-reset pin regex the binder rebinds to the partition's wavefront reset, and the PLL lock that qualifies the
# root release through its own synchroniser (ot_dp_lockq; stable_cycles consecutive locked cycles)
_reset_source = {"type": "object", "required": ["part", "bus"], "additionalProperties": False,
                 "properties": {"part": _name, "bus": _name, "pad": _name,
                                "analog_loads": {"type": "array", "minItems": 1, "items": {
                                    "type": "object", "required": ["inst", "pin"], "additionalProperties": False,
                                    "properties": {"inst": _name, "pin": _name, "note": {"type": "string"}}}},
                                "por_pins": {"type": "string"},
                                "lock": {"type": "object", "required": ["inst", "pin"], "additionalProperties": False,
                                         "properties": {"inst": _name, "pin": _name,
                                                        "stable_cycles": {"type": "integer", "minimum": 1}}},
                                # QC-RSTCNT 11-24: host-independent root stable counter (no PLL): the same
                                # ot_dp_lockq after u_rst_root with its qualifier tied high (reset_tree.hold_spec)
                                "hold": {"type": "object", "required": ["stable_cycles"], "additionalProperties": False,
                                         "properties": {"stable_cycles": {"type": "integer", "minimum": 1},
                                                        "note": {"type": "string"}}},
                                "note": {"type": "string"}}}

# B2 (PATH-QC-B12 10-25): hard-IP LINE SIDE of a hard core (its bumps, e.g. a UCIe PHY's link_* / far_*): pins absent
# from the as-built die that the binder exports as die-top ports <partition>_<pin> (tools/die_plan/bind.py bump_pins)
_bump_ports = {"type": "array", "items": {"type": "object", "required": ["pin", "dir", "width"],
                                          "additionalProperties": False,
                                          "properties": {"pin": {"type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_]*$"},
                                                         "dir": {"enum": ["input", "output"]},
                                                         "width": {"type": "integer", "minimum": 1},
                                                         "note": {"type": "string"},
                                                         "model_default": {"type": "integer", "minimum": 0}}}}

# Owner decision 2026-10-25 07:01: IDs alone may be constant-driven by the parent.
_physical_id_widths = {"strap_corner": 2, "strap_hid": 2, "strap_bsel": 2, "strap_tile_tid": 6}
# OWNER 2026-10-30 (3)(B): exact physical strap_* aliases over a native ID port (parent_id_straps.PHYSICAL_ID_ALIASES;
# the semantic validator checks master + explicit hard core physical_id_alias mapping)
_alias_id_widths = {"strap_lane_lane_id": 11}
_parent_id_straps = {"type": "object", "additionalProperties": False, "properties": {
    name: {"type": "object", "required": ["width", "value"], "additionalProperties": False,
           "properties": {"width": ({"type": "integer", "const": _physical_id_widths[name]} if name in _physical_id_widths
                                   else {"type": "integer", "minimum": 1}),
                          "value": {"type": "integer", "minimum": 0,
                                    **({"maximum": (1 << _physical_id_widths[name])-1} if name in _physical_id_widths else {})}}}
    for name in ("tile_id", "tile_tid", "map_lane_j", "lane_lane_id", "sidx", "strap_lane_id", *_physical_id_widths)}}
# TXDP-SEL 2026-12-25: selectable link delay, 32 bits = one byte per TX port (exact masters: parent_id_straps.TXDP_SEL_MASTERS)
_parent_id_straps["properties"]["txdp_sel"] = {
    "type": "object", "additionalProperties": False, "required": ["width", "value"],
    "properties": {"width": {"const": 32}, "value": {"type": "integer", "minimum": 0x01010101, "maximum": 0xffffffff}}}
_parent_id_straps["properties"]["sid"] = {
    "type": "object", "required": ["width", "value"], "additionalProperties": False,
    "properties": {"width": {"type": "integer", "const": 4},
                   "value": {"type": "integer", "minimum": 0, "maximum": 15}}}
_parent_id_straps["properties"].update({
    name: {"type": "object", "required": ["width", "value"], "additionalProperties": False,
           "properties": {"width": {"type": "integer", "const": w},
                          "value": {"type": "integer", "minimum": 0, "maximum": (1 << w) - 1}}}
    for name, w in _alias_id_widths.items()})
_physical_id_alias = {"type": "object", "minProperties": 1, "additionalProperties": False,
                      "properties": {name: {"type": "string"} for name in _alias_id_widths}}

_position_id_contract = {"type": "object", "required": ["kind", "pbase", "lane"],
                         "additionalProperties": False, "properties": {
    "kind": {"const": "KEYBUF_LANE_ID"}, "pbase": {"enum": [0, 4]},
    "lane": {"type": "integer", "minimum": 0, "maximum": 3}}}

# Exact identity ports only. G0's semantic validator enforces each port's width;
# allOf gives full JSON-Schema consumers the same cross-field restriction.
_core_id_straps = {"type": "array", "items": {
    "type": "object", "required": ["port", "width", "value"], "additionalProperties": False,
    "properties": {"port": {"enum": list(_physical_id_widths) + list(_alias_id_widths)},
                   "width": {"enum": [2, 6, *_alias_id_widths.values()]},
                   "value": {"type": ["integer", "string"], "minimum": 0,
                             "maximum": max(63, *((1 << w) - 1 for w in _alias_id_widths.values())),
                             "pattern": "^(2'[bB][01]{2}|6'[bB][01]{6}"
                                        + "".join(f"|{w}'[bB][01]{{{w}}}" for w in _alias_id_widths.values()) + ")$"},
                   "note": {"type": "string"}},
    "allOf": [{"if": {"properties": {"port": {"const": "strap_tile_tid"}}},
               "then": {"properties": {"width": {"const": 6}, "value": {"maximum": 63, "pattern": "^6'[bB][01]{6}$"}}},
               "else": {"if": {"properties": {"port": {"enum": list(_alias_id_widths)}}},
                        "then": {},   # per-alias exact width: the if/then rows below
                        "else": {"properties": {"width": {"const": 2},
                                                "value": {"maximum": 3, "pattern": "^2'[bB][01]{2}$"}}}}}]
              + [{"if": {"properties": {"port": {"const": n}}},
                  "then": {"properties": {"width": {"const": w}, "value": {"maximum": (1 << w) - 1,
                                                                           "pattern": f"^{w}'[bB][01]{{{w}}}$"}}}}
                 for n, w in _alias_id_widths.items()]}}

_clock_mesh_region = {
    "type": "object", "additionalProperties": False,
    "required": ["k", "tag", "i0", "i1", "j0", "j1", "box_um"],
    "properties": {
        "k": {"type": "integer", "minimum": 0},
        "tag": {"type": "string", "pattern": "^h[01]*$"},
        "i0": {"type": "integer", "minimum": 0}, "i1": {"type": "integer", "minimum": 1},
        "j0": {"type": "integer", "minimum": 0}, "j1": {"type": "integer", "minimum": 1},
        "box_um": _rect, "strap_box_um": _rect}}

# Optional native clock/reset infrastructure. Strict shape validation supplements
# infra_rtl's complete graph, source-header and M7 interface checks.
_infra_id = {"type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_]*$"}
_infra_port = {"type": "object", "additionalProperties": False,
    "required": ["name", "dir", "kind", "leaf", "xy_um", "layer"],
    "properties": {"name": _infra_id, "dir": {"enum": ["in", "out"]},
        "kind": {"enum": ["clock", "reset"]}, "leaf": _name,
        "xy_um": _xy, "layer": {"const": "M7"}, "native_xy_um": _xy,
        "native_core": _name, "native_port": _infra_id}}
_infra_arc = {"type": "object", "additionalProperties": False,
    "required": ["cell", "source", "sink"],
    "properties": {"cell": _name, "source": _infra_id, "sink": _infra_id,
        "kind": {"enum": ["clock", "reset"]}}}
_infra_binding = {"type": "object", "additionalProperties": False,
    "required": ["part", "port", "net"],
    "properties": {"part": _name, "port": _infra_id, "net": _infra_id}}
_infra_network = {"type": "object", "additionalProperties": False,
    "required": ["nets", "instances", "bindings", "sources"],
    "properties": {
        "sources": {"type": "array", "minItems": 1,
            "items": {"type": "string", "minLength": 1, "pattern": "^(?!/)"}},
        "nets": {"type": "array", "minItems": 1, "items": {
            "type": "object", "additionalProperties": False, "required": ["name", "kind"],
            "properties": {"name": _infra_id, "kind": {"enum": ["clock", "reset", "clock_mesh"]},
                "unused": {"type": "boolean"}, "owner_inventory": _name}}},
        "instances": {"type": "array", "minItems": 1, "items": {
            "type": "object", "additionalProperties": False, "required": ["module", "inst", "bind"],
            "properties": {"module": _infra_id, "inst": _infra_id,
                "bind": {"type": "object", "minProperties": 1, "additionalProperties": {
                    "type": "object", "additionalProperties": False, "required": ["signal", "dir"],
                    "properties": {"signal": _name, "dir": {"enum": ["in", "out"]}}}}}}},
        "bindings": {"type": "array", "minItems": 1, "items": _infra_binding},
        "clock_tap_bindings": {"type": "array", "items": _infra_binding}}}

_CORE_TAP_RESITE = {
    "type": "object", "additionalProperties": False,
    "required": ["port", "inst", "pin", "lef_sha256", "from_xy_um", "x_um"],
    "properties": {
        "port": {"type": "string", "pattern": "^clk_c[0-9]+$"},
        "inst": {"type": "string", "minLength": 1},
        "pin": {"type": "string", "minLength": 1},
        "lef_sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"},
        "from_xy_um": {"type": "array", "minItems": 2, "maxItems": 2,
                       "items": {"type": "number"}},
        "x_um": {"type": "number"}}}

SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": SCHEMA_ID,
    "title": "OpenTallas die plan (TOPDOWN-PLAN)",
    "type": "object",
    "required": ["schema", "die", "partition_types", "partitions", "ports", "lanes"],
    "additionalProperties": False,
    "properties": {
        "schema": {"const": SCHEMA_ID},
        "note": {"type": "string"},
        "infrastructure": _infra_network,
        # HBM-MU-QUAD-3 (opt-in, default absent/false = strict internal_stations): accept the PATH-HBM R8-R13
        # station-model keys on internal_stations[] (STATION_MODEL_PROPS below; consistency in validate_structure)
        "station_model_keys": {"type": "boolean"},
        "die": {
            "type": "object", "required": ["name", "outline_um", "period_ps", "reach_um"],
            "additionalProperties": False,
            "properties": {
                "name": _name, "label": {"type": "string"}, "tech": {"enum": ["asap7"]},
                "pin_tall_rule": {"type": "boolean"},   # landing_contract: real height of edge clock pins
                "outline_um": _wh, "period_ps": _pos,
                "reach_um": _pos,                    # one-cycle signal hop: 405 (M4-M7; larger values are capped, G0 WARN)
                "rep_um": _pos,                      # repeater spacing (450)
                "grid_um": _pos,                     # the die lattice: partition origins + outlines (8.64)
                # HOLD-MARGIN-FAMILY 11-17 (hold_margin_family.py): die-wide reg-to-reg FF hold repair TARGET (ps, 0..100) for
                # every type kit of this die (a type hold_ff_margin_ps wins; per-item OT_HOLD_FF_MARGIN_PS wins over both)
                # P-FLAG-SCHEMA-UNREGISTERED 11-27: die_clock.py reads die.clock.face_pin_keepout_um (default 0 = no rect)
                "clock": {"type": "object", "additionalProperties": False,
                          "properties": {"face_pin_keepout_um": {"type": "number", "minimum": 0}}},
                "hold_ff_margin_ps": {"type": "number", "minimum": 0, "maximum": 100},
                "rows": {"type": "object", "additionalProperties": False,
                         "properties": {"site": _name, "height_um": _pos, "site_w_um": _pos}},
                "layers": {"type": "array", "items": {
                    "type": "object", "required": ["name", "dir", "pitch_um", "offset_um"],
                    "additionalProperties": False,
                    "properties": {"name": _layer, "dir": {"enum": ["H", "V"]}, "pitch_um": _pos,
                                   "offset_um": _nonneg}}},
                "streets": {"type": "object"},   # 12.10c street rule config (streets.config: reach/width/raster/clock/hold/ft/fill, mode, enforce, note)
                "layer_budget": {"type": "object", "additionalProperties": False, "properties": {
                    "partition_signal_max": _layer,
                    # LAYER-DEFAULT 12-17 (stack13.resolve): the default routing stack is M1-M9 whatever these say.  stack_layers: 13 = the
                    # default spelled out; any other value is a LOW stack (refused without OT_ALLOW_LOW_STACK + reason).  stack_exception =
                    # the plan's listed M1-M10 / M1-M11 exception (a reason is required; OT_GEN_STACK13_MAX must name the same layer).
                    "stack_layers": {"type": ["integer", "string"]},
                    "require_signal_m9": {"type": "boolean"},
                    "stack_exception": {"type": "object", "additionalProperties": False, "required": ["max", "reason"],
                                        "properties": {"max": {"enum": ["M10", "M11"]}, "reason": {"type": "string", "minLength": 1}}},
                    "die_layers": {"type": "array", "items": _layer},
                    "die_use": {"type": "array", "items": {"enum": ["clock_spine", "pg", "ft_reserved", "reset"]}},
                    "cut_avail": {"type": "object", "additionalProperties": {"type": "number", "minimum": 0,
                                                                            "maximum": 1}},
                    # layers a lane hop routes on (reach.py), <= M7 only (M8/M9 = G0 ERROR m89_signals)
                    "ft_route_layers": {"type": "array", "items": _layer, "minItems": 1},
                    # LAYER-BUDGET-1 (OWNER 11-11 "grant the leftover M8 for all dies", m8_grant.py): types route
                    # M8 on the tracks the die does not use over them (die PG + cut_avail reserve + die route);
                    # true = every placed type whose ceiling is below M8; object: enable, types (subset), guide
                    # (die-route write_guides file, relative to the plan dir), ndr (die clock NDR, default 4w)
                    "type_m8_grant": {"type": ["boolean", "object"], "additionalProperties": False, "properties": {
                        "enable": {"type": "boolean"}, "types": {"type": "array", "items": {"type": "string"}},
                        "guide": {"type": "string"}, "ndr": {"enum": ["2w", "4w", "8w"]},
                        # r153 fix 4 (FABLE-PD-DRT-1350): shift of the die-track reference (um, a multiple of the layer pitch is
                        # best; rounded to tracks): the die tracks hug the PG band moved by this much; absent / 0 = unchanged
                        "phase_um": {"type": "number"},
                        # HEAD-PLAN-R4 11-18: per-type die route guides (union), m8_grant.kit_grant; absent = `guide`
                        "type_guides": {"type": "object", "additionalProperties": {
                            "anyOf": [{"type": "string"}, {"type": "array", "items": {"type": "string"}, "minItems": 1}]}},
                        "note": {"type": "string"}}},
                    # WAVE-RECIPE-1 11-14 (OWNER ruling: types may use the remaining M8/M9, die infra shapes imported as
                    # obstructions): the same grant on M9 (vertical tracks); an M9 kit also carries the M8 grant
                    "type_m9_grant": {"type": ["boolean", "object"], "additionalProperties": False, "properties": {
                        "enable": {"type": "boolean"}, "types": {"type": "array", "items": {"type": "string"}},
                        "guide": {"type": "string"}, "ndr": {"enum": ["2w", "4w", "8w"]},
                        "note": {"type": "string"}}}}},
                # die IO (COORD 10-23, S81-P5): pad / bump windows of every off-die signal (SerDes PMA pads, HBM PHY
                # memory side, host).  Each window sits over its host partition (the PHY / IO partition), offers
                # `sites` signal bumps/pads, and lists the @die ports it carries (bits <= sites).
                "io": {"type": "array", "items": {
                    # PLAN-TOOL5 (die_io.py): a PHY-macro window may instead declare its interface class + off-die
                    # signal count (`iface`, `signals`; the modelled PHY has no RTL pad ports), and `host` when it
                    # also carries the die's host link (true), or, on a die without a host link, its host traffic
                    # in-band ("in_band", with the on-die `host_route`; S81-XDIE 10-24)
                    "type": "object", "required": ["name", "kind", "rect_um", "sites", "part"],
                    "additionalProperties": False,
                    # die_root_pad (PATH-KV-POR 10-25): the die's ONE external reset pad = the die reset root pin
                    # (iface reset, part = the reset root partition, pad_port = the as-built top port it carries)
                    "properties": {"name": _name, "kind": {"enum": ["bump", "pad", "phy_macro", "die_root_pad"]},
                                   "rect_um": _rect, "pad_port": _name,
                                   "sites": {"type": "integer", "minimum": 1}, "pitch_um": _pos, "layer": _layer,
                                   "part": _name, "ports": {"type": "array", "items": _name, "minItems": 1},
                                   "iface": {"enum": ["serdes", "ucie", "hbm_phy", "host", "refclk", "reset", "other"]},
                                   "signals": {"type": "integer", "minimum": 1}, "host": {"enum": [True, False, "in_band"]},
                                   "host_route": {"type": "string"},
                                   "basis": {"type": "string"}, "note": {"type": "string"},
                                   # rack table macro name (lk_<name>) of this window when its partition is not
                                   # named after it (xdie_io.py; HBM B2l, HBM-ARCH 10-24)
                                   "rack_macro": {"type": "string"},
                                   # S81-XDIE 10-24 (die-corner PHY windows): signal-bump depopulation rects inside the
                                   # window (package corner stress zone); `sites` counts only the bumps outside them
                                   "bump_exclude_um": {"type": "array", "items": _rect, "minItems": 1}}}},
                "channels": {"type": "array", "items": {   # die-level gaps between partitions, each with its reason
                    # either a plain reserved gap (rect_um), or a PLANNED CHANNEL between two partitions (between +
                    # width_um + layers + ports): those ports are routed at die level across the gap, boundary flops
                    # on both sides; their pins keep the same along-face windows; rect_um is derived
                    "type": "object", "required": ["reason"], "additionalProperties": False,
                    "properties": {"rect_um": _rect, "reason": {"type": "string", "minLength": 3},
                                   "name": _name,
                                   "between": {"type": "array", "items": _name, "minItems": 2, "maxItems": 2},
                                   "width_um": _pos,
                                   "layers": {"type": "array", "items": _layer, "minItems": 1},
                                   "ports": {"type": "array", "items": _name}}}},
                "pg": {"type": "object", "additionalProperties": False, "properties": {
                    "partition_pg_max": _layer,
                    # GENBUG (FABLE-PD-HEAD-1115 s3): origins (um, from the type frame) of the PG stripe bands the face-pin spreader keeps
                    # pins off; absent = [0] (the type-frame phase PART_PG_BANDS is written for).  A kit whose pdn.tcl puts the M7 pair at
                    # the core-edge offset (CORE_MARGIN_UM 4.32 from the frame) needs [0, 4.32]: pins then avoid both phases.
                    "pin_band_origins_um": {"type": "array", "minItems": 1, "items": {"type": "number"}},
                    "bumps": {"type": "object", "additionalProperties": False,
                              "properties": {"pitch_um": _pos, "pad_um": _nonneg, "edge_margin_um": _nonneg,
                                             # QC-PG-5 (OWNER 10-28): opt-in fine-pitch power-bump fields (die_trial._field_bumps)
                                             "fields": {"type": "array", "items": {
                                                 "type": "object", "additionalProperties": False,
                                                 "required": ["name", "pitch_um", "pad_um", "keep_um", "rects_um"],
                                                 "properties": {"name": _name, "pitch_um": _pos, "pad_um": _nonneg,
                                                                "keep_um": _nonneg, "note": {"type": "string"},
                                                                "rects_um": {"type": "array", "minItems": 1, "items": {
                                                                    "type": "array", "items": {"type": "number"},
                                                                    "minItems": 4, "maxItems": 4}}}}}}},
                    "grid": {"type": "array", "items": {
                        "type": "object", "required": ["layer", "width_um", "pitch_um", "offset_um"],
                        "additionalProperties": False,
                        "properties": {"layer": _layer, "width_um": _pos, "pitch_um": _pos, "offset_um": _nonneg,
                                       "nets": {"type": "array", "items": _name}}}},
                    # OWNER DECISION 7 (2026-10-24, IR over SerDes windows): a separate PHY supply per window with its own
                    # dense die-layer straps and dedicated power/ground bump rows over the macro (die_io.check_pg_domains)
                    "domains": {"type": "array", "items": {
                        "type": "object", "required": ["name", "nets", "io", "rect_um", "grid", "bumps"],
                        "additionalProperties": False,
                        "properties": {
                            "name": _name, "nets": {"type": "array", "items": _name, "minItems": 2},
                            "io": {"type": "array", "items": _name, "minItems": 1}, "rect_um": _rect,
                            "grid": {"type": "array", "minItems": 1, "items": {
                                "type": "object", "required": ["layer", "width_um", "pitch_um", "offset_um"],
                                "additionalProperties": False,
                                "properties": {"layer": _layer, "width_um": _pos, "pitch_um": _pos,
                                               "offset_um": _nonneg, "nets": {"type": "array", "items": _name}}}},
                            "bumps": {"type": "object", "required": ["rect_um", "pitch_um"], "additionalProperties": False,
                                      "dependentRequired": {"origin_um": ["counts"], "counts": ["origin_um"]},
                                      "properties": {"rect_um": _rect, "pitch_um": _pos,
                                                     "origin_um": _xy,
                                                     "counts": {"type": "array", "minItems": 2, "maxItems": 2,
                                                                "items": {"type": "integer", "minimum": 1}},
                                                     "use": {"enum": ["power_ground"]}, "note": {"type": "string"},
                                                     # S81-XDIE 10-24: no power bumps here (= the window's
                                                     # bump_exclude_um, die-corner stress zone)
                                                     "exclude_um": {"type": "array", "items": _rect, "minItems": 1}}},
                            # S81-XDIE 10-24: the domain's VDDPHY rail-clamp ESD + decap sites (no bumps over them)
                            "esd_um": {"type": "array", "items": _rect, "minItems": 1},
                            # S81.IR split (coordinator 10-25): the PHY macro footprint (die frame) on the die-edge side,
                            # the core strip(s) of the partition outside the domain, the core C4 rule at the domain's
                            # core-facing edges and the macro area target (die_io.check_pg_domains)
                            "phy_macro_um": _rect,
                            # PG-only body coverage: exact declared physical PHY, functional IO window stays fixed.
                            "phy_macro_binding": {"type": "object", "additionalProperties": False,
                                                  "required": ["part", "inst", "module"],
                                                  "properties": {**{k: _name for k in ("part", "inst", "module")},
                                                                 "physical_parts": {"type": "array", "items": _name,
                                                                                    "minItems": 1, "uniqueItems": True}}},
                            "core_strip_um": {"type": "array", "items": _rect},
                            # S81-LINKCLK 12-02: core bumps on the fitted domain's old lattice inside its freed band
                            "core_band_bumps": {"type": "object", "additionalProperties": False,
                                                "required": ["origin_um", "counts", "pitch_um", "rects_um"],
                                                "properties": {"origin_um": _xy,
                                                               "counts": {"type": "array", "minItems": 2, "maxItems": 2,
                                                                          "items": {"type": "integer", "minimum": 1}},
                                                               "pitch_um": _pos, "first_net": {"enum": ["VDD", "VSS"]},
                                                               "rects_um": {"type": "array", "items": _rect, "minItems": 1},
                                                               "exclude_um": {"type": "array", "items": _rect}}},
                            "core_edge_bumps": {"enum": ["relocate", "drop"]},
                            # toolfix-pg-gaps: M8/M9 stripe gaps of this domain's own grid (pg_regions.gap_errors / gap_cuts)
                            "gaps_um": {"type": "array", "minItems": 1, "items": {
                                "type": "object", "required": ["layer", "rect_um"], "additionalProperties": False,
                                "properties": {"layer": {"enum": ["M8", "M9"]}, "rect_um": _rect}}},
                            "phy_area_target_mm2": _pos,
                            "note": {"type": "string"}}}}}},
            }},
        "partition_types": {
            "type": "object", "minProperties": 1,
            "additionalProperties": {
                "type": "object", "required": ["module", "outline_um"], "additionalProperties": False,
                "properties": {
                    "module": _name,                 # generated wrapper module name
                    "pin_tall_rule": {"type": "boolean"},   # per-type override of die.pin_tall_rule
                    # Default-off physical source PREP with unchanged native gold; actual parent/die
                    # producers and expanded-child native EQ are required before any activation.
                    "signed_parent_source": {"type": "object", "required": ["views"], "additionalProperties": False,
                        "properties": {"views": {"type": "object", "minProperties": 1,
                            "additionalProperties": {"type": "string", "minLength": 1}}}},
                    # Untrusted correspondence candidates; lec.py proves each relation inductively.
                    "lec_hints": {"type": "array", "items": {"type": "array", "minItems": 3}},
                    "ft_full_stage_placement_file": {"type": "string", "minLength": 1},
                    "ft_full_stage_preserve_ff_families": {"type": "boolean"},
                    # Proof-layout matching opt-in; ordinary full proof and its guarded receipt remain mandatory.
                    "lec": {"type": "object", "additionalProperties": False,
                            "properties": {"superset_vec": {"type": "boolean"}}},
                    # Per-type placement-core inset [W,S,E,N], default 4.32 um each. PHYs at the die edge may
                    # explicitly retain boundary rows without changing outline, macro origins or pin positions.
                    "kit_core_margins_um": {"type": "array", "minItems": 4, "maxItems": 4,
                                            "items": {"type": "number", "minimum": 0}},
                    # Explicit complete fixed-macro stage: validate every actual BLOCK against the planned
                    # exact LOCKED inventory; ordinary tapcell/PDN/placement follow unchanged.
                    "fully_fixed_macros": {"type": "boolean"},
                    # Opt in per type to die-relative stripe offsets and a reviewed reservation list.
                    "pg_die_phase": {"type": "boolean"},
                    "die_spots_sha256": {"type": "string", "pattern": "^[a-f0-9]{64}$"},
                    # DIE-HEAD-5 10-28 (gen_phys.phy_pg_domains opt-in): the type PHY body is off-model (behind its pads),
                    # so its die.pg.domains region may hold no macro; the note states why
                    "phy_pg_offmodel": {"type": "string", "minLength": 1},
                    # S81-RCK-3 11-06 (gen_phys.phy_pg_west_notch): PHY PG region starts at its westmost macro edge minus
                    # this halo (um) instead of the partition edge, so the PMA clock-pin drivers can sit next to the pins
                    "phy_pg_west_notch_um": {"type": "number", "minimum": 0},
                    # S81-RCK-3 11-06: same for the south edge (lowest macro edge minus this halo, row grid)
                    "phy_pg_south_notch_um": {"type": "number", "minimum": 0},
                    # HEAD-99 rp21z19 (FIX-HEAD-SERDES-BAND): PHY PG region floor (type y, um): region starts at max(domain, this)
                    "phy_pg_floor_um": {"type": "number", "minimum": 0},
                    # S81-TYPES-6 11-07 (gen_phys.phy_pg_clip, COORD 23:0x (a)): PHY PG region + hard blockage clipped to
                    # the PHY macro bounding box grown by this PG landing margin (um) on all four sides
                    "phy_pg_clip_um": {"type": "number", "minimum": 0},
                    # S81-PHYPG-1 11-15 (gen_phys.phy_pg_domains, FABLE-TRIAGE-S81 7.4): the placed blocks that are the PHY
                    # supply loads; only they seed the PHY PG region (key absent = every placed block inside the die domain rect)
                    "phy_pg_macros": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 1}},
                    # S81-RCK-3 11-06 (rck_band.tcl): first-stage capture flops of this receiver macro FIRM on the rows
                    # right under its PHY PG region, at the x of the macro output pin
                    "rck_band": {"type": "object", "additionalProperties": False, "required": ["inst"],
                                 "properties": {"inst": {"type": "string", "minLength": 1},
                                                "rows": {"type": "integer", "minimum": 1, "maximum": 8}}},
                    # PLAN-READERS-1 11-14 (rck_island.py, FABLE-PLAN-B6B 6.4): recovered-clock island.  The std cells of
                    # inst_re in the fan-out of the pad clock `clock` (plus their combinational logic) go into ONE placement
                    # fence rect_um for global placement (serdes_lanes.tcl cfg key islands); released before detail placement
                    # unless release_before_dpl is false.  G0 (Plan): rect inside the outline, holds the sink macros of the
                    # pad clock (u_chn, SRAMs), overlaps no other macro / PHY PG domain
                    "rck_island": {"type": "object", "additionalProperties": False, "required": ["rect_um", "clock", "inst_re"],
                                   "properties": {"rect_um": {"type": "array", "minItems": 4, "maxItems": 4,
                                                              "items": {"type": "number"}},
                                                  "clock": {"type": "string", "minLength": 1},
                                                  "inst_re": {"type": "string", "minLength": 1},
                                                  "release_before_dpl": {"type": "boolean"}}},
                    # S81-RCK-4 11-07 (gen_phys.reset_relay_full): kit copy of ot_dp_rrelay_nl = one posedge flop
                    "reset_relay_full": {"type": "boolean"},
                    # S81-RCK-4 11-07 (chain_even.tcl): equal hops on register chains after GPL, no netlist change
                    "chain_even": {"type": "object", "additionalProperties": False, "required": ["chains"],
                                   "properties": {"chains": {"type": "array", "items": {"type": "array", "minItems": 2, "maxItems": 2,
                                                                                         "items": {"type": "string", "minLength": 1}}},
                                                  "groups": {"type": "array", "items": {"type": "array", "minItems": 5, "maxItems": 5}}}},
                    "infra_ports": {"type": "array", "items": _infra_port},
                    "infra_arcs": {"type": "array", "items": _infra_arc},
                    # HEAD native views: physical (synthesis black-box) source -> simulation model source
                    "simulation_substitutions": {"type": "object",
                                                 "additionalProperties": {"type": "string", "minLength": 1}},
                    # LAND-HEAD-BIND-1: hard-core pass-through FT outputs declared unread (bind key ftspare:<port>)
                    "ft_spare_outputs": {"type": "array", "items": {
                        "type": "object", "additionalProperties": False, "required": ["port", "owner", "reason"],
                        "properties": {"port": {"type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_]*$"},
                                       "core": {"type": "string"}, "core_port": {"type": "string"},
                                       "owner": {"type": "string", "minLength": 1},
                                       "reason": {"type": "string", "minLength": 1}}}},
                    "dead_inputs": {"type": "array", "items": {
                        "type": "object", "additionalProperties": False,
                        "required": ["module", "parameters", "ports", "proof", "source", "module_sha256"],
                        "properties": {
                            "module": _name,
                            "parameters": {"type": "object", "additionalProperties": {"type": "string"}},
                            "ports": {"type": "object", "minProperties": 1, "additionalProperties": {
                                "type": "array", "minItems": 1, "items": {
                                    "type": "array", "minItems": 2, "maxItems": 2,
                                    "items": {"type": "integer", "minimum": 0}}}},
                            "proof": {"type": "string"}, "source": {"type": "string"},
                            "module_sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"}}}},
                    "outline_um": _wh,
                    # S81-SVCRS-3 11-10 (COORD): gen_phys opt-in -- output-port BUF/INV/HB drivers placed on their pin
                    # face before DPL (physical/common_flow/port_buf_at_pin.tcl); absent = off
                    "port_buf_at_pin": {"type": "boolean"},
                    # C-REPAIR-BUF-OVER-MACRO (KV-INT-R3/FIRM 11-27) opt-in: repair repeaters over hard macros / blockages move to the nearest exit before DPL
                    "repair_macro_clear": {"type": "boolean"},
                    # estimated std cells of one instance (synth / census); COORD 10-23 CORE-KS: a type over
                    # CORE_CELLS_MAX (400k) must list hard_cores[] (G0 ERROR).  Else the sum of contents[].cells.
                    "cells": {"type": "integer", "minimum": 0},
                    "hard": {"type": "boolean"},     # hard IP (PHY, closed macro used as-is): no generated wrapper
                    "kit": {"type": "string"},
                    # Source profile shared by synthesis, lint and cross-frontend LEC.
                    # Bare macro names only: no command-line flags or shell syntax.
                    "verilog_defines": {"type": "array", "uniqueItems": True, "items": {
                        "type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_]*$"}},
                    "note": {"type": "string"},
                    "buses": {"type": "array", "items": {
                        "type": "object", "required": ["name", "dir", "width"], "additionalProperties": False,
                        "properties": {"name": _name, "dir": {"enum": ["in", "out"]},
                                       "width": {"type": "integer", "minimum": 1}, "kind": {"enum": list(KINDS)},
                                       "leaf": {"type": "string"},      # "<inst>.<port>" the bus binds to inside
                                       # pin geometry in the TYPE frame (then ports need no window: every instance
                                       # of the type, in any orient, derives its die window from it)
                                       "face": {"enum": list(FACES)}, "window_um": _win, "layers": _lays,
                                       "order": _order,
                                       # PIN-NORM 12-05 (opt-in, absent = byte-identical): explicit TYPE-frame
                                       # coordinate along `face` of every pin (bit 0 first, epoch pin last), written
                                       # by tools/die_plan/pin_norm.py; bit i stays on layers[i % n]
                                       "pin_um": {"type": "array", "minItems": 1, "items": _num},
                                       # DIE-QC-97 HOLDFORM-1 11-10 (opt-in, in buses only; absent / 0 = no change):
                                       # N kept HB4xp67 delay cells per bit (data + epoch) in front of the in-boundary
                                       # flop (gen_rtl.ot_dp_hd, instance u_hdly_<bus>, dont_touch in the kit), the
                                       # structural pad for an unlanded vclk input under the seam in_min contract
                                       "hold_hb4": {"type": "integer", "minimum": 0, "maximum": 8},
                                       "note": {"type": "string"}}}},
                    # DIE-HEAD-5 PGCUT 10-28 (DRT-TRIAL-1, opt-in): cut the kit M6 PG straps over the interior M5
                    # signal pins (in-core island pins) of every hard core whose LEF is known (gen_phys.pg_island_cuts)
                    "pg_island_cut": {"type": "boolean"},
                    # PG-AWARE-1: force the landing-pin PG access rule on (true) or off (false) for this type, overriding
                    # the signed-type exemption list pg_pin_rule_signed.json (landing_contract.pg_rule_applies)
                    "pg_pin_rule": {"type": "boolean"},
                    "pg_face_cut": {"type": ["boolean", "array"], "items": {"enum": ["M5", "M6", "M7"]}},
                    # DIE-HEAD-17 10-28 (opt-in): register clock spine + local trees + core early-tap branches in PRE_CTS
                    # (gen_phys copies reg_spine.json/.py/.tcl into the kit; spec documented in reg_spine.py)
                    "reg_spine": {"type": "object", "required": ["trunk"], "properties": {
                        "trunk": {"type": "array", "minItems": 1, "items": {"type": "array", "minItems": 4,
                                                                             "maxItems": 4}},
                        "express": {"type": "array", "items": {"type": "string"}},
                        "pads": {"type": "object", "additionalProperties": {"type": "integer", "minimum": 0}},
                        "core_taps": {"type": "array", "items": {"type": "object",
                                                                 "required": ["inst", "pin", "xy", "stages"]}}}},
                    # Optional same-cycle private CA status drivers; emitted by clock_landings.
                    "landing_control_status_copy": {"type": "boolean"},
                    # QC-PIPE-RTL: landed buses read out through per-slot capture flops (ot_dp_clk_landing_ca RCAP).
                    "landing_ring_slot_capture": {"type": "array", "items": {"type": "string"}, "uniqueItems": True},
                    "landing_status_reg": {"type": "boolean"},
                    "landing_guard_reg": {"type": "boolean"},   # GUARD-REG-1 (implies landing_status_reg)
                    "landing_guard_reg_buses": {"type": "array", "uniqueItems": True,
                                                "items": {"type": "string", "minLength": 1}},
                    "landing_wen_local": {"type": "boolean"},   # WEN-LOCAL-1 (soft WREG rings; 0 cycles)
                    "landing_relay_start_copy": {"type": "boolean"},
                    # UNIFY-TOOLS ROLE-STRAP: origin and relay copies of one type, strap_ca_relay (count_align_bind)
                    "landing_role_strap": {"type": "boolean"},
                    # RELAY-TX-STAGES (FABLE-FIX-QC 11-19): extra start-relay stages before the tx flop of an origin type
                    "landing_relay_tx_stages": {"type": "integer", "minimum": 0, "maximum": 16},
                    # KV-TX300 12-26: opt-in tighter reach of the start-relay raw-reset copies (u_cland_rst_tx*) of this type
                    "landing_tx_raw_reach_um": {"type": "number", "minimum": 150, "maximum": 405},
                    # RELAY-RX-STAGES (FABLE-FIX-HEAD-LEP0N 11-22): extra start-relay stages before the rx flop of a relay type
                    "landing_relay_rx_stages": {"type": "integer", "minimum": 0, "maximum": 8},
                    "landing_relay_rx_pin_plain": {"type": "boolean"},   # RX-PIN-PLAIN: rx pin stage p0 is a bare flop
                    "private_reset_start_exports": {"type": "boolean"},
                    # HEAD SOURCE7: actual existing registered raw reset Q exports.
                    # head_start_reset_aliases verifies each source instance/net in emitted RTL.
                    "reset_start_raw_exports": {"type": "array", "items": {
                        "type": "object", "additionalProperties": False,
                        "required": ["port", "instance", "net", "xy_um"],
                        "properties": {"port": _name, "instance": {"type": "string", "minLength": 1},
                                       "net": {"type": "string", "minLength": 1}, "xy_um": _xy,
                                       "existing_port": _name,
                                       # DIE-HEAD 12-22: the counted database's own record of this relay (landing_contract.counted_row_confirmed)
                                       "counted_db": {"type": "object", "additionalProperties": False,
                                                      "required": ["odb_sha256", "db_port", "db_instance", "relay_cell", "cell_xy_um", "chain", "chain_end", "distance_um"],
                                                      "properties": {"odb_sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"},
                                                                     "db_port": _name, "db_instance": {"type": "string", "minLength": 1}, "relay_cell": {"type": "string"},
                                                                     "cell_xy_um": _xy, "chain_end": {"type": "string"},
                                                                     "chain": {"type": "array", "minItems": 1, "items": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "string"}}},
                                                                     "distance_um": {"type": "number", "minimum": 0}}}}}},
                    # HEAD-BIND-4 10-27 (OWNER 10-25 option B): per-INSTANCE ID strap input ports of the partition
                    # (strap_* names, exact widths in parent_id_straps.PHYSICAL_ID_WIDTHS).  No pin register, kit SDC
                    # set_false_path -from, each instance ties its own value (partitions[].id_straps) at the die top;
                    # leaves bind them as "strap:<name>".
                    "id_straps": {"type": "array", "items": {
                        "type": "object", "required": ["name", "width"], "additionalProperties": False,
                        "properties": {"name": {"type": "string", "pattern": "^strap_[A-Za-z0-9_]+$"},
                                       "width": {"type": "integer", "minimum": 1}, "note": {"type": "string"},
                                       # DIE-HEAD-5 TILEIO 10-28 (opt-in): interior pin site per bit [x, y] (type
                                       # frame) on `layer`; gen_phys places them and lists them in port_bind_pins
                                       "layer": {"type": "string"},
                                       "sites_um": {"type": "array", "items": _xy}}}},
                    # DIE-KV-51 10-31 (OWNER): bound reset-spine ports (bind ri_*/rs_* wrapper pins) with real interior
                    # sites [x, y] per bit (type frame) on `layer`; gen_phys places them and lists them in port_bind_pins
                    "reset_spine_pins": {"type": "array", "items": {
                        "type": "object", "required": ["name", "width", "layer", "sites_um"],
                        "additionalProperties": False,
                        "properties": {"name": {"type": "string", "pattern": "^r[is]_[A-Za-z0-9_]+$"},
                                       "width": {"type": "integer", "minimum": 1}, "note": {"type": "string"},
                                       "layer": {"type": "string"},
                                       "sites_um": {"type": "array", "items": _xy}}}},
                    # MESO-STRAP-1 (OWNER 12.15a): count-aligned crossing straps strap_ca_* (ring K, origin PAD/EDGE_FALL/
                    # tree select/root), plus OWNER 10-28 R8 pad-count straps strap_r8pad_*. Values per instance from
                    # count_align_bind.strap_ties, tied at the die top by clock_landings.top_rtl, value-audited (straps.py).
                    # DIE-QC-59C 11-01 (COORD 10-26 (2) option B): also the pin entries of the bind's per-instance parent
                    # ID straps (contents parent_id_straps -> strap_<leaf>_<ID port>, bind_parent_id_straps.json), named
                    # by an approved ID port only (parent_id_straps.ID_PORTS: sidx / tile_id / tile_tid / map_lane_j /
                    # lane_lane_id); any other name stays refused
                    "count_straps": {"type": "array", "items": {
                        "type": "object", "required": ["name", "width"], "additionalProperties": False,
                        "properties": {"name": {"type": "string", "pattern":
                                                "^strap_(?:(?:ca|r8pad)_[A-Za-z0-9_]+|[A-Za-z0-9_]+_(?:sidx|tile_id|tile_tid|"
                                                "map_lane_j|lane_lane_id))$"},
                                       "width": {"type": "integer", "minimum": 1}, "note": {"type": "string"},
                                       "layer": {"type": "string"},
                                       "sites_um": {"type": "array", "items": _xy}}}},

                    # HEAD-BIND-4 10-27: off-die PHY pad ports (PMA side of a PHY leaf): NO boundary flop (their
                    # timing belongs to the PHY's own clocks), bound to the leaf as "pad:<name>", carried to the die
                    # top as <part>_<name> (behavioural word pads; die.io phy_macro windows hold the bumps)
                    "pads": {"type": "array", "items": {
                        "type": "object", "required": ["name", "dir", "width"], "additionalProperties": False,
                        "properties": {"name": _name, "dir": {"enum": ["in", "out"]},
                                       "width": {"type": "integer", "minimum": 1}, "clock": {"type": "boolean"},
                                       "layer": _layer, "sites_um": {"type": "array", "items": _xy},
                                       "note": {"type": "string"},
                                       # S81-SERDES-PHY-3 (opt-in, gen_phys.pad_bumps): the pad IS this placed hard
                                       # part's pin (line side, no face flop, top pin on the macro pin)
                                       # PAD-ABUT-SITE 12-19 (opt-in macro_pin.abut): the top pin ABUTS the macro pin from
                                       # outside the macro instead of coinciding with it (kit_contract.abut_rect)
                                       "macro_pin": {"type": "object", "additionalProperties": False,
                                                     "required": ["inst", "pin"],
                                                     "properties": {"inst": _name, "pin": _name, "abut": {"type": "boolean"}}}}}},
                    "ft_slots": {"type": "array", "items": {
                        "type": "object", "required": ["name", "in_face", "out_face", "width"],
                        "additionalProperties": False,
                        "properties": {"name": _name, "in_face": {"enum": list(FACES)},
                                       "out_face": {"enum": list(FACES)},
                                       "turnaround": {"type": "boolean"},  # explicit registered same-face path
                                       "width": {"type": "integer", "minimum": 1},
                                       "stations": {"type": "integer", "minimum": 1},
                                       # START-STATIONS (opt-in, absent = stations): start relays of a street leg, count_align_bind.street_legs
                                       "start_stations": {"type": "integer", "minimum": 1},
                                       "regs_um": {"type": "array", "items": _xy},   # station sites, type frame
                                       "explicit_stage0": {"type": "boolean"},  # opt-in consumer of planned station0
                                       "keep_firm": {"type": "boolean"},  # opt-in preserve FT sites through DPL
                                       "lane_mono": {"type": "boolean"},  # QC-R3-STA 11-27: monotone core exits for this regs-only slot (OT_FT_LANE_MONO_SLOTS)
                                       "buffer_corridor_stages": {"type": "array", "minItems": 2, "maxItems": 2,
                                                                  "items": {"type": "integer", "minimum": 0}},
                                       "bit_sites_um": {"type": "array", "items": {"type": "array", "items": _xy}},
                                       "bit_site_cell_um": _xy,  # allocated cell footprint; explicit sites are lower-left
                                       "layer": _layer,                             # in-partition ft layer (<= M7)
                                       "in_window_um": _win, "out_window_um": _win,  # type frame pin windows
                                       "layers": _lays, "order": _order,
                                       "in_layers": _lays, "out_layers": _lays,
                                       "in_order": _order, "out_order": _order,
                                       "note": {"type": "string"}}}},
                    "clock": {"type": "object", "additionalProperties": False, "properties": {
                        "tap_um": _xy, "layer": _layer, "insertion_ps": _pos, "insertion_tol_ps": _nonneg,
                        # Native START capture location used by physical source planning.
                        "start_capture_um": _xy,
                        # FLOW-CANARY 10-25 opt-in GRT-RC tap pre-pass + pin-register pad (gen_phys._tap_grt_pre: type
                        # clock.tap_grt_pre > plan clock.tap_grt_pre > OT_GEN_TAP_GRT_PRE > default off); DIE-HEAD-55
                        # 11-02: the knob was read by gen_phys but refused here, so it could not be set from a plan
                        "tap_grt_pre": {"type": "boolean"},
                        "landing_origin_clock_port": {"type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_]*$"},
                        "tap_pin_heights_um": {"type": "object", "additionalProperties": {
                            "type": "number", "minimum": 0.768}},
                        # FLOW 10-25 (ruling 9.7 / decision 5e): this type's bound pin-register insertion per corner
                        # (insertion_ps = TT, insertion_ff_ps = FF) = the signed view's routed RCX pin-register mean,
                        # or the parent budget before the first sign-off; insertion_basis says which
                        "insertion_ff_ps": _pos, "insertion_basis": {"type": "string"},
                        # IO-HOLD option A: the signed view's measured guarantee (ps after vclk, FF) that no
                        # output changes earlier = contract guarantee + worst output-hold slack; absent = contract
                        "out_hold_guarantee_ps": {"type": "number"},
                        "keepouts_um": {"type": "array", "items": _rect},
                        # DIE-CLOCK-KEEPOUT 11-29: type-frame rects no die clock cell may take (die_trial SiteMap only)
                        "die_clock_keepouts_um": {"type": "array", "items": _rect},
                        # DIE-FEED-END 11-29: type-frame point where the die clock feed of a one-partition region ends
                        "die_feed_end_um": _xy,
                        # Die clock driver islands are uniform physical reservations, not extra tile IO.
                        "die_islands_um": {"type": "array", "items": _rect},
                        # DIE-BAYS-HALO 12-09 (opt-in, absent = die_bays.tcl's 2.0 um): clearance in um that the kit-time die bays keep from
                        # every fixed macro face (gen_phys writes DIE_BAYS_MACRO_HALO_UM into the kit's config.mk)
                        "die_bays_macro_halo_um": _pos,
                        # FALLBACK-HEAD-2 (opt-in): reserved site rectangles in the type frame (gen_phys
                        # reserved_sites_tcl): die_clock_tree = hard, landing_ring_bank = GPL-only after the rings
                        "tap_clear_um": _pos,
                        "tap_reserved_um": {"type": "array", "items": _rect},
                        # The clock tables were priced on these named sites in the type frame.
                        # tap_site.rekey follows the site if tap generation later renumbers the port.
                        "tap_sites_um": {"type": "object", "additionalProperties": _xy},
                        # S81-BANDTAP-1115: tap windows - rects no ring band may cover, so a legal tap site exists for sinks no tap reaches
                        "band_keepout_um": {"type": "array", "items": _rect},
                        # S81-BANDTAP-1115 opt-in: ring band points within this L1 reach of a planned tap / band_tap_sites_um
                        "band_tap_reach_um": _pos,
                        # S81-BANDTAP-1115: frozen landing bands {bus: band dict with rect_um[/rects_um]}, used verbatim by compose
                        "band_fixed_um": {"type": "object"},
                        # S81-BANDTAP-1115 r186: {bus: {region_um: rect, min_area_um2: n, no_reach: bool}} band placement for one bus
                        "band_place_um": {"type": "object"},
                        # S81-BANDTAP-1115: tap windows (holes) cut in frozen bands: where S81-PHYT1 puts taps for uncovered band points
                        "band_tap_windows_um": {"type": "array", "items": _rect},
                        "band_tap_sites_um": {"type": "array", "items": {"type": "array", "items": {"type": "number"}, "minItems": 2, "maxItems": 2}},
                        "reserved_pocket_fill": {"type": "boolean"},
                        "reserved_sites_um": {"type": "array", "items": {"type": "object", "required": ["rect_um", "kind"],
                            "properties": {"rect_um": _rect, "kind": {"enum": ["die_clock_tree", "landing_ring_bank", "channel_keepout"]},
                                           "ref": {"type": "string"},
                                           "route_layers": {"type": "string"},
                                           # CLKSITE-SPLIT-1120: route_layers over the whole rect, stack_layers only over stack_um
                                           "stack_layers": {"type": "string"},
                                           "stack_um": {"type": "array", "items": _rect},
                                           # CLKSITE-TAP-ESCAPE-1117: per-site opt-outs of the tap escape column / E-W placement pad
                                           "tap_escape": {"type": "boolean"},
                                           "edge_pad_sites": {"type": "integer", "minimum": 0}}}},
                        # PG-only exact remnants, after the ordinary PDN and reservation cuts.
                        "pg_isolated_stripes": {"type": "array", "items": {"type": "object",
                            "required": ["net", "layer", "rect_um"], "additionalProperties": False,
                            "properties": {"net": {"enum": ["VDD", "VSS"]},
                                           "layer": {"enum": ["M5", "M6", "M7"]}, "rect_um": _rect}}},
                        # R4 revised (COORD 10-23): tap grid pitch for this type, sized from the measured tree
                        # (OT_TAP_CHECK WARN suggests it); default budgets.tap_pitch_um
                        "tap_pitch_um": _pos,
                        # CLOCK-KV-R8: opt-in array-facing edge rows (one tap per grid column).
                        "tap_edge_y_um": {"type": "array", "minItems": 1, "uniqueItems": True, "items": _nonneg},
                        # default "grid" (R4, CP1 r8 RULING 21:26).  "grid+sinks" (alias "sinks", KV-P6) = the
                        # grid PLUS sink-anchored taps (taps.py k-medians of face registers + ft stations) ADDED
                        # for face-register clusters; sink taps never replace the grid (CP1 r8: interior logic
                        # 4.5-5.7k sinks piled on one tap, spread 133 ps)
                        # "density" (OWNER decision 5, 10-24; opt-in): NO grid -- taps placed by sink density
                        # (taps.density_taps: <= tap_target_sinks per tap within tap_radius_um, none on a hard
                        # core); sinks = face / ft registers + sink_sites_um + sink_bins_file (internal inventory)
                        "tap_mode": {"enum": ["grid", "grid+sinks", "sinks", "density", "explicit", "grid+explicit"]}, "tap_radius_um": _pos,
                        # DIE-ASSEMBLY 12-07: the block's REAL clock pins [name, x, y] (type frame), taken from its exported
                        # view (view_taps.py); the die clock feeds exactly these, whatever tap_mode says
                        "view_taps": {"type": "array", "items": {"type": "array", "minItems": 3, "maxItems": 3}},
                        # DIE-QC2 12-22: the block's real clk_c<k> (early core tap) pins [name, x, y], from its view
                        # (view_taps.py): core_taps() returns exactly these positions
                        "view_core_taps": {"type": "array", "items": {"type": "array", "minItems": 3, "maxItems": 3}},
                        "view_fixed_pins": {"type": "array", "items": {"type": "string"}},
                        "view_fixed_boxes": {"type": "object"},
                        "view_fixed_waived_pairs": {"type": "array", "items": {"type": "array", "minItems": 2, "maxItems": 2}},
                        # opt-in per type: density taps as frozen plans solved them (pre-0ddc1ccd8c8 anchor lattice, see taps.density_taps)
                        "tap_model": {"enum": ["consumed", "frozen_anchor"]},
                        # C-TAP-DENSITY-GROUPED-NOLEVER: a density type frozen to explicit taps keeps the density kit recipe (gen_phys._density)
                        "tap_recipe": {"enum": ["density"]},
                        # "grid+explicit" (DIE-S81-39 10-31, COORD 00:2x): the R4 grid unchanged + these ADDED light taps
                        # (names clk_t<n_grid+i> in order; taps.grid_explicit_taps validates each one)
                        "added_taps": {"type": "array", "items": {
                            "type": "object", "required": ["name", "xy"], "additionalProperties": False,
                            "properties": {"name": {"type": "string", "pattern": "^clk_t[0-9]+$"}, "xy": _xy}}},
                        # PATH-KV-SYSC2 10-25 (GEOM F2): opt-in "sinks" = an R4 grid tap that tap_clear had to move
                        # off a macro / keepout (its cell centre is blocked) is re-centred on the weighted L1 median of
                        # the planned sinks the kit's nearest-tap rule gives it (taps.recentre_displaced), so it never
                        # sits on a keepout edge with half its circle over a sink-free PHY; undisplaced taps unchanged
                        "tap_recentre": {"enum": ["sinks"]},
                        # OWNER DEC. 16 / FP32 audit (COORD 10-25): PHY-edge clocks a soft type takes as a bound-only
                        # port (QC clk_coll / clk_serdes / clk_d2d at the die period, clk_coll_blk = the /6 block
                        # clock of qfd_ckdiv6).  Each is an interior pin at tap_um and a kit clock (create_clock, period
                        # period_mult x the die period, synchronous with clk: no exception, no clock group).
                        "edge_clocks": {"type": "array", "items": {
                            "type": "object", "required": ["port", "tap_um"], "additionalProperties": False,
                            "properties": {"port": _name, "tap_um": _xy,
                                           "period_mult": {"type": "integer", "minimum": 1},
                                           "source": {"type": "string"}, "note": {"type": "string"},
                                           # DIE-KV-84 11-06 (COORD 16:2x(b), opt-in): an edge clock asynchronous
                                           # to the core clock by design, crossing only through synchronised
                                           # FIFOs / synchronisers (gen_phys.edge_cdc; default: synchronous)
                                           "cdc": {"enum": ["synchronized"]},
                                           "cdc_evidence": {"type": "string", "minLength": 1},
                                           # DIE-HEAD-21 (opt-in): measured arrival of the sender's forwarded clock
                                           # AT this port (sender export + wire; the receiver's own tree is
                                           # propagated by the tool), per corner, as an early/late range.  Emitted
                                           # as set_clock_latency -source -early/-late on the edge clock: TT in
                                           # constraint.sdc, FF in the core_taps_ff.sdc corner overlay.  Early (min)
                                           # times the capture of setup checks, late (max) the capture of holds.
                                           "source_latency_ps": {
                                               "type": "object", "required": ["tt", "ff", "basis"],
                                               "additionalProperties": False, "properties": {
                                                   "tt": _early_late, "ff": _early_late,
                                                   "basis": {"type": "string", "minLength": 1}}}}}},
                        # A hard macro output with a named common-PLL ratio to a synchronous edge clock.
                        "hard_clock_sources": {"type": "array", "items": {
                            "type": "object", "additionalProperties": False,
                            "required": ["name", "source_port", "instance", "pin", "multiply_by", "basis"],
                            "properties": {"name": _name, "source_port": _name, "instance": _name, "pin": _name,
                                           "multiply_by": {"type": "integer", "minimum": 1, "maximum": 64},
                                           "basis": {"type": "string", "minLength": 1}}}},
                        # Default-off: bounded same-bit delay-chain clock affinity before CTS.
                        "tap_chain_affinity": {"type": "object", "additionalProperties": False,
                            "properties": {"radius_um": _pos,
                                           "max_group": {"type": "integer", "minimum": 2, "maximum": 1200}}},
                        # Default-off (DIE-QC-97 11-10, gen_phys.tap_group_exports -> OT_TAP_GROUP_RE, clock_taps.tcl
                        # CLOCK-RESET group form): every sink matching re goes with its group (capture 1 = key) to the
                        # tap nearest the group centroid.  KW-FIX-45 11-12: the key was emitted but not in the schema.
                        # Default-off (PINREG-TAPS 11-23, gen_phys.pinreg_tap_exports -> OT_PINREG_TAPS, clock_taps.tcl last
                        # pass): boundary pin-register chunks only on the named pin-face taps (names from taps/added_taps).
                        "pinreg_taps": {"type": "object", "additionalProperties": False, "required": ["ports"],
                            "properties": {"ports": {"type": "array", "minItems": 1, "items": _name},
                                           "chunk": {"type": "integer", "minimum": 1, "maximum": 4096},
                                           "re": {"type": "string", "minLength": 3}, "note": {"type": "string"}}},
                        # Default-off (KV-HUB-HOLD 11-23, gen_phys -> OT_TAP_LANDING_SEAM, tap_landing_seam.tcl): every landing's
                        # local-clock ring sinks + u_bin capture on one tap that carries no hard clock pin.
                        "tap_landing_seam": {"type": "boolean"},
                        "tap_landing_seam_strict_radius": {"type": "boolean"},
                        "tap_landing_seam_before_reset": {"type": "boolean"},
                        # Default-off (QC-TTC-R2 11-23, gen_phys -> OT_TAP_RELAY_COHORT, tap_relay_cohort.tcl): consecutive reset/run
                        # relays at one site share one tap (no zero-logic relay pair across two trees).
                        "tap_relay_cohort": {"type": "boolean"},
                        "tap_group": {"type": "object", "additionalProperties": False, "required": ["re"],
                            "properties": {"re": {"type": "string", "minLength": 3}, "note": {"type": "string"},
                                "follow_re": {"type": "string"},
                                "fixed_taps": {"type": "object", "propertyNames": {"pattern": "^[A-Za-z0-9_./-]+$"},
                                    "additionalProperties": _name},
                                "fixed_before_reset_split": {"type": "array", "minItems": 1, "uniqueItems": True,
                                    "items": {"type": "string", "pattern": "^[A-Za-z0-9_./-]+$"}}}},
                        # Default-off (HEAD-SERDES-1115 11-15, gen_phys.private_leaf_exports -> OT_PRIVATE_LEAF_LIKE/RE,
                        # private_leaf.tcl, run_kit.sh post-CTS step): clone the leaf clock buffer that drives the anchor
                        # instance's clock pin (a macro) and move only the sinks matching re onto the clone: they get the
                        # anchor's clock arrival on a leaf of their own.  One row per type.
                        "private_leaf": {"type": "array", "minItems": 1, "maxItems": 1,
                            "items": {"type": "object", "additionalProperties": False, "required": ["like", "re"],
                                "properties": {"like": {"type": "string", "minLength": 1},
                                               "re": {"type": "string", "minLength": 3},
                                               "note": {"type": "string"}}}},
                        # Default-off (STB-COMMON 11-24, gen_phys.stb_common_exports -> OT_STB_COMMON): one subtree-balance
                        # target across the type's taps; late outlier sinks re-homed to the nearest leaf.
                        "stb_common": {"oneOf": [{"type": "boolean"},
                            {"type": "object", "additionalProperties": False,
                             "properties": {"outlier_ps": {"type": "number", "minimum": 0, "maximum": 400},
                                            "rehome_um": {"type": "number", "minimum": 0, "maximum": 600},
                                            "max_ps": {"type": "number", "minimum": 50, "maximum": 2000},
                                            "scope": {"enum": ["type", "tap"]},
                                            "rounds": {"type": "integer", "minimum": 1, "maximum": 40},
                                            "cap_ports_re": {"type": "string"},
                                            "taps_equal": {"type": "boolean"},
                                            "fclk_min_ps": {"type": "number", "minimum": 0, "maximum": 600},
                                            "port_hold_pad": {"type": "array", "items": {"type": "string"}},
                                            "offset_ps": {"type": "object", "additionalProperties": {
                                                "type": "number", "minimum": -300, "maximum": 300}}}}]},
                        # Default-off: short reg-to-reg pair tap affinity before CTS (QC-TYPES-6 11-07).
                        "tap_pair_affinity": {"type": "object", "additionalProperties": False,
                            "properties": {"radius_um": _pos,
                                           "max_group": {"type": "integer", "minimum": 2, "maximum": 1200},
                                           "merge_max": {"type": "integer", "minimum": 0, "maximum": 1200},
                                           "pair_um": _pos,
                                           "depth": {"type": "integer", "minimum": 0, "maximum": 4},
                                           "overfull_grow": {"type": "number", "minimum": 0, "maximum": 0.5},
                                           "chains": {"type": "boolean"},
                                           "ring_depth": {"type": "integer", "minimum": 0, "maximum": 4},
                                           "ring_pair_um": _pos,
                                           "scope": {"type": "object", "additionalProperties": False,
                                                     "required": ["re", "pair_um"],
                                                     "properties": {"re": {"type": "string"}, "pair_um": _pos}},
                                           "macro_follow": {"type": "boolean"},
                                           "pair_cap": {"type": "integer", "minimum": 2}}},
                        # Default-off (QC-EVENT-S26 11-11): a tap left with fewer sinks after the affinity passes
                        # merges whole into its nearest tap within tap_radius_um (clock_taps.tcl POST_MIN).
                        "tap_post_merge_min_sinks": {"type": "integer", "minimum": 1, "maximum": 1200},
                        "tap_max_sinks": {"type": "integer", "minimum": 1},
                        # Default-off (QC-REBUILD-B 12-25): last tap pass over the real short register links with a stop on what
                        # is left (tap_link_final.tcl), and one delay cell per very short link (link_delay.tcl).
                        "tap_link_final": {"type": "object", "additionalProperties": False,
                                           "properties": {"um": _pos, "radius_um": _pos, "group": {"type": "integer", "minimum": 2},
                                                          "max_links": {"type": "integer", "minimum": 0}}},
                        "link_delay": {"type": "object", "additionalProperties": False,
                                       "properties": {"um": _pos, "depth": {"type": "integer", "minimum": 0, "maximum": 2},
                                                      "max_cells": {"type": "integer", "minimum": 1}}},
                        # COORD 11-19 sink region rule (opt-in): W + H limit (um) of a tap's sink box; the kit's pair planner keeps
                        # every move inside it (OT_TAP_SPAN_UM) and clock_taps.tcl reports the as-built boxes against it
                        "tap_span_um": _pos,
                        # TAP-GRID-2130 (FABLE-CLOSURE-STRATEGY 21:30 lever 3, opt-in, every die; gen_phys.tap_grid_*): the tap grid.
                        # pitch_um (<= 300) = grid pitch of a grid-mode type and the sink-box (W + H) limit of every tap; regs = a
                        # placed register dump (tap_resolve --dump): explicit / grid+explicit tables get own taps for every bank
                        # over bank_sinks (the tap_density solve, existing taps keep names); pair_um = zero-logic pairs sharing a
                        # tap (tap_pair_affinity); iters / win_ps / raise_ps = tap_balance converge bounds (OT_TAP_CONVERGE)
                        "tap_grid": {"type": "object", "additionalProperties": False,
                                     "properties": {"pitch_um": {"type": "number", "exclusiveMinimum": 0, "maximum": 300},
                                                    "bank_sinks": {"type": "integer", "minimum": 50, "maximum": 3000},
                                                    "regs": {"type": "string", "minLength": 1},
                                                    "pair_um": {"type": "number", "exclusiveMinimum": 0, "maximum": 200},
                                                    "iters": {"type": "integer", "minimum": 1, "maximum": 16},
                                                    "win_ps": {"type": "number", "minimum": 0, "maximum": 300},
                                                    "raise_ps": {"type": "number", "minimum": 0, "maximum": 200}}},
                        # OPUS-FIX-S81-SLICEC 11-20 (opt-in): taps from the PLACED sink count (tap_resolve.apply_density at gen
                        # phys: a register dump of the type, span / target of the solve; appended taps keep the table's names)
                        "tap_density": {"type": "object", "additionalProperties": False, "required": ["regs"],
                                        "properties": {"regs": {"type": "string", "minLength": 1}, "span_um": _pos,
                                                       "target": {"type": "integer", "minimum": 1},
                                                       "max_add": {"type": "integer", "minimum": 1},
                                                       "min_new": {"type": "integer", "minimum": 1}}},
                        # KV-PC-DELTA-1115 (opt-in): second cap-pass reach (um) of clock_taps.tcl for a tap with no room within
                        # half a pitch; and no grid tap over a hard macro (the tap takes no sink, is dropped when empty)
                        "tap_spill_um": {"type": "number", "exclusiveMinimum": 0},
                        # TAP-GRID-R2 11-21 (opt-in; on with tap_grid): clock_taps.tcl cap pass ejection chains (OT_TAP_CAP_CASCADE):
                        # a sink of an over-full tap moves to a full neighbour that passes one sink on to a tap with room
                        "tap_cap_cascade": {"type": "boolean"},
                        # TAP-GRID-R5 11-21 (FABLE-CLOSURE-STRATEGY lever 6 fix 3, opt-in): tap_balance target = the slowest raw tap
                        # mean of the kit (never below the plan insertion; at most tap_slowest_max_ps when set) instead of the fixed
                        # plan insertion, and the post-CTS tree bound (OT_TAP_CHECK) from the same number (OT_TAP_BALANCE_TO=slowest)
                        "tap_balance_to": {"enum": ["plan", "slowest"]},
                        "tap_slowest_max_ps": {"type": "number", "exclusiveMinimum": 0, "maximum": 833},
                        "tap_skip_macro": {"type": "boolean"},
                        # REACH-FIX-1 11-12 (reach_fix.py): the subset of sink_sites_um the tool added (kit flops the
                        # tap planner does not list: landing rings, ring reads, relays), so its check counts them once
                        "reach_fix_sinks": {"type": "array", "items": {"type": "array", "minItems": 2, "maxItems": 3,
                                                                      "items": {"type": "number"}}},
                        # REACH-FIX-1 11-12: per-type opt-in of edge clock ports (incl. forwarded fclk_in_*) into
                        # clock_edge_split.tcl on any die (gen_phys.edge_split_ports)
                        "edge_split_ports": {"type": "array", "items": {"type": "string"}},
                        "tap_target_sinks": {"type": "integer", "minimum": 1},
                        "tap_min_sinks": {"type": "integer", "minimum": 1},
                        # rule LC1 (10-25): density taps also cover the registered control pins (arst_n, start_i,
                        # rst_o_<k>, start_o_<k>), so a remote control pin gets its own light tap (taps.control_pin_sinks)
                        "control_sinks": {"type": "boolean"},
                        "sink_sites_um": {"type": "array", "items": {"type": "array", "minItems": 2, "maxItems": 3,
                                                                     "items": {"type": "number"}}},
                        # Exact actual CS class/stage banks, shared by placement and sink planning.
                        "soft_reg_banks": {"type": "array", "items": {
                            "type": "object", "additionalProperties": False,
                            "required": ["id", "cell_glob", "bit_sites_um", "bit_site_cell_um", "source"],
                            "properties": {
                                "id": {"type": "string", "minLength": 1},
                                "cell_glob": {"type": "string", "minLength": 1},
                                "source": {"type": "string", "minLength": 1},
                                "bit_sites_um": {"type": "array", "minItems": 1, "items": _xy},
                                "bit_site_cell_um": {"type": "array", "minItems": 2, "maxItems": 2,
                                                     "items": {"type": "number", "exclusiveMinimum": 0}}}}},
                        "sink_bins_file": {"type": "string"},
                        # KV-AREA-PVTILE: a row re-arranged the hard cores; landing_remap moves the old tap table with them.
                        "tap_follow_cores": {"type": "boolean"},
                        # Geometry/model PREP from complete native net/FF census. No periods or clock waivers.
                        "native_domains": {"type": "object", "additionalProperties": False,
                            "required": ["schema","census_file","source_odb_sha256","core_root","macro_pins"],
                            "properties": {
                                "schema": {"const": "opentallas.native_clock_domains.v1"},
                                "census_file": _name, "source_odb_sha256": _name, "core_root": {"const": "clk"},
                                "macro_pins": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                                    "required": ["inst","module","pin","root"],
                                    "properties": {"inst":_name,"module":_name,"pin":_name,"root":_name}}},
                                "children": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                                    "required": ["inst","module","pin","root","census_file","source_odb_sha256"],
                                    "properties": {"inst":_name,"module":_name,"pin":_name,"root":_name,
                                                   "census_file":_name,"source_odb_sha256":_name}}},
                                "planned_sink_sites": {"type":"object","additionalProperties": {"type":"array",
                                    "items":{"type":"array","minItems":3,"maxItems":3,"items":{"type":"number"}}}}}},
                        # density kits: tap trees re-balanced on GRT RC after global route ("grt", POST_GLOBAL_ROUTE
                        # tap_balance.tcl) or measured only ("grt_report", default for density); "placement" = off
                        "tap_balance_rc": {"enum": ["placement", "grt_report", "grt"]},
                        # CP2: "early" turns the kind 'core' taps[] into kit clock ports clk_c<k> (core_taps()): the
                        # core's clock pins hang on their own tap, which the spine delivers (insertion_ps - common
                        # latency) early, so the core's internal flops see the common latency.  Absent: taps[] are
                        # plan records only (unchanged kits).
                        "core_taps": {"enum": ["early", "internal"]},
                        # CORE-TAP-OWN 12-25 (S81-LEAF, opt-in, needs core_taps early): every hard_cores[] block must have a core tap of its own;
                        # the generator names each block without one and stops.  Off: a block without one takes the nearest register tap.
                        "core_tap_every_core": {"type": "boolean"},
                        "core_tap_resite": {**_CORE_TAP_RESITE, "type": ["object", "array"],
                                            "minItems": 1, "uniqueItems": True, "items": _CORE_TAP_RESITE},
                        # PLAN-READERS-1 11-14: G0 completeness R4 exemption: this type keeps its own insertion_ps (serdes 450),
                        # the parent prices the offset at the landing; a type with rck_island is exempt without it
                        "insertion_target_override": {"type": "object", "additionalProperties": False, "required": ["reason"],
                                                      "properties": {"reason": {"type": "string", "minLength": 1}}},
                        # Explicit selected parent clock endpoint delta; runtime network required before phys.
                        "core_groups": {"type": "array", "items": {"type": "object", "required":
                            ["name", "port", "xy", "members", "insertion_ps", "insertion_ff_ps", "basis", "source"],
                            "additionalProperties": False, "properties": {
                                "name": _name, "port": _name, "xy": _xy,
                                "members": {"type": "array", "minItems": 1, "items": {"type": "object",
                                    "required": ["inst", "pin", "tap"], "additionalProperties": False,
                                    "properties": {"inst": _name, "pin": _name, "tap": _name}}},
                                "insertion_ps": _pos, "insertion_ff_ps": _pos,
                                "basis": {"enum": ["parent_budget"]}, "source": {"type": "string", "minLength": 1},
                                "network": {"type": "object", "required": ["nodes", "endpoints"], "additionalProperties": False,
                                    "properties": {"nodes": {"type": "array"}, "endpoints": {"type": "array"}}}}}},
                        # PATH-HBM 10-25 (COORD ruling (1) 14:44): planned shared clock branch buffers on std-cell
                        # sites (never on a hard core) -- one buffer drives the core taps it names (taps[].parent),
                        # so a chain hop across a corridor shares its last common clock point (CPPR) with legs
                        # <= the M8/M9 reach.  The insertion budget per buffer is CLOCK-RESET's (budget_owner).
                        "branch_buffers": {"type": "array", "items": {
                            "type": "object", "required": ["name", "xy", "drives"], "additionalProperties": False,
                            "properties": {"name": _name, "xy": _xy,
                                           "drives": {"type": "array", "minItems": 1, "items": _name},
                                           "cell": {"type": "string"}, "legs_um": {"type": "array", "items": _nonneg},
                                           "insertion_ps": _nonneg, "budget_owner": {"type": "string"},
                                           "site": {"type": "string"}, "note": {"type": "string"},
                                           "cell_ll_um": _xy, "orient": {"type": "string"},
                                           # PATH-HBM TKMCOND 10-25 (GEOM 15:24 cond 2): symmetric leg repeaters
                                           # (same count on every driven leg; check.py verifies) + the probe record
                                           "leg_repeaters": {"type": "array", "items": {
                                               "type": "object", "required": ["name", "tap", "k", "xy"],
                                               "additionalProperties": False,
                                               "properties": {"name": _name, "tap": _name,
                                                              "k": {"type": "integer", "minimum": 1}, "xy": _xy,
                                                              "cell": {"type": "string"}, "cell_ll_um": _xy,
                                                              "cell_wh_um": _xy, "orient": {"type": "string"}}}},
                                           "leg_slew_probe": {"type": "object"}}}},
                        # matched M8/M9 branch leaves below the partition root tap_um: one per planned core or
                        # landed glue region (COORD 10-23 07:24; QC-FIX)
                        "taps": {"type": "array", "items": {
                            "type": "object", "required": ["name", "xy"], "additionalProperties": False,
                            "properties": {"name": _name, "xy": _xy, "kind": {"enum": ["core", "glue", "leaf", "landed"]},
                                           # CLOCK-KV-R19: kind landed = PHY-domain core entry, forwarded clock on
                                           # the native non-die clock pin (clock_domain); never a die-clock tap
                                           "clock_domain": {"type": "string", "minLength": 1},
                                           "forwarded": {"type": "boolean"},
                                           "orient": {"enum": list(ORIENTS)}, "insertion_ps": _pos,
                                           # CORELAT 10-25: the core's FF insertion (SIGNED FF pin-register mean,
                                           # or the FF budget); absent -> FF_TT_INSERTION_RATIO x insertion_ps
                                           "insertion_ff_ps": _pos,
                                           # PLAN-GEN-RULES-1 rule A 11-10: where the tap insertion came from (measured
                                           # view / 12.9d model); documentation only, read by plan_gen_rules.py
                                           "insertion_basis": {"type": "string"},
                                           # PLAN-READERS-1 11-14: kind core + clock.core_taps early: the core's clock pins must be
                                           # fed >= this many ps before register arrival (G0: insertion_ps - die common latency
                                           # must already deliver it); rck_early.txt, measured at the post-CTS gate (report only)
                                           "min_early_ps": _nonneg,
                                           "insertion_tol_ps": _nonneg, "budget_owner": {"type": "string"},
                                           # CORE-SCHED (HEAD-WEST 11-24): kind core: intended clock schedule of the core pin, ps LATER
                                           # than the balanced aim (useful skew; tap_balance OT_CORE_SCHED).  insertion_ps stays the
                                           # signed mean; STA propagates the real tree.  Absent = 0 = unchanged kits.
                                           "schedule_ps": {"type": "number", "minimum": -150, "maximum": 150},
                                           "merged_clock_ports": {"type": "array", "minItems": 2, "uniqueItems": True, "items": _name},
                                           "from_root_um": _nonneg, "parent": _name, "note": {"type": "string"}}}}}},
                    # PG-CORECONN-1 10-28 (opt-in): pdngen macro grids land every placed non-PHY macro's LEF PG pins
                    # on the tile strap layer above them (gen_phys.core_pg_grids); off = kit PDN unchanged
                    "core_pg_connect": {"type": "boolean"},
                    # BFT-GENERIC 12-05 (opt-in, default off): real hard-core V4/V5/V6 cuts as cut OBS of the staged abstracts
                    # (core_cut_keepout.py: true = pin selection | pin | reach) and the POST_PDN step that ends parent M6 PG
                    # stripes >= 48 nm from real core M6 metal (core_m6_clear.py)
                    "core_cut_keepout": {"oneOf": [{"type": "boolean"}, {"enum": ["pin", "reach"]}]},
                    "core_m6_clear": {"type": "boolean"},
                    # clock_pin_access.py rule A: {master: pins.json of the signed child's BTerm shapes}; extra advertised ports are cut
                    "clock_pin_reconcile": {"type": "object", "additionalProperties": {"type": "string"}},
                    # S81-COL-LANE 12-13 PAD-KEEPOUT: the die pads (PG via sites on M7 straps, clock / reset tap pads) are kept free of
                    # signal M8/M9 at route time (pad_keepout.tcl chained onto PRE_GLOBAL_PLACE / PRE_GLOBAL_ROUTE, removed again at
                    # POST_DETAIL_ROUTE).  S81-LEAF-OVF 12-17: the key decides for any type; absent = off
                    "pad_keepout": {"type": "boolean"},
                    # hard cores built on PLATFORM tracks (macros inside): a per-core placement offset puts their
                    # boundary pins on the plan tracks (COORD 10-23 08:36; A0: y +0.012)
                    "hard_cores": {"type": "array", "items": {
                        "type": "object", "required": ["inst", "origin_um", "outline_um"],
                        "additionalProperties": False,
                        "properties": {"inst": _name, "module": _name, "origin_um": _xy, "outline_um": _xy,
                                       # DIE-KV-49 10-31: kit-only physical identity (as contents[]): the kit places the
                                       # core by its bound-netlist path (e.g. u_bound.u_head0_e0); inst keeps binding
                                       "physical_inst": _name, "physical_master": _name,
                                       "straps": _core_id_straps,
                                       "parent_id_straps": _parent_id_straps, "parent_id_leaf": {"type": "string"}, "sub_core_parent": {"type": "string", "minLength": 1}, "sub_core_leaf_pin": {"type": "string", "minLength": 1},
                                       # QC-SLECTL-B 11-05: one paramod instance of the bound module hardened as a named
                                       # wrapper master (param_wrap.py: kit-only rename, exact params, no logic)
                                       "param_wrap": {"type": "object", "required": ["base", "params"], "additionalProperties": False,
                                                      "properties": {"base": _name, "params": {"type": "object", "minProperties": 1,
                                                                     "additionalProperties": {"type": "integer"}}}},
                                       # QC-SLECTL-B 11-05: the core reset pin keeps its bound net (e.g. cland_start, rst_n);
                                       # not a wavefront reset target (no relay, no RTL rewire)
                                       "reset_net": _name,
                                       "physical_id_alias": _physical_id_alias,
                                       "position_id_contract": _position_id_contract,
                                       "bump_ports": _bump_ports,
                                       "orient": {"enum": list(ORIENTS)},
                                       "track_offset_um": _xy,      # added to origin_um (lattice) at placement
                                       # Exact native HC128 overlay identity / placement contract. Consumed by
                                       # hc128_apply_templates.py and hc128_core_conns.py; not inferred aliases.
                                       "parent_instance": _name, "cut_instance": _name,
                                       "halo_um": _nonneg,
                                       # PG-EDGE-HALO-1 11-24 (gen_phys.core_pg_halos): tile PG straps stop this far short
                                       # of the placed macro (its own core_pg macro grid, pdngen -halo); unset/0 = unchanged
                                       "pg_halo_um": _nonneg,
                                       # G0C ruling 2b (COORD 10-26 06:01): superset-face master. pin_select = the
                                       # pin group (port copy on another face) this instance binds per port;
                                       # unused_pins = superset groups it leaves unbound (registered, declared)
                                       "pin_select": {"type": "object", "additionalProperties": {"type": "string"}},
                                       "unused_pins": {"type": "array", "items": {"type": "string"}},
                                       "unused_pins_policy": {"type": "string"},
                                       "pins": {"type": "array", "items": {   # core frame (R0, origin 0)
                                           "type": "object", "required": ["name", "layer", "xy"],
                                           "additionalProperties": False,
                                           "properties": {"name": _name, "layer": _layer, "xy": _xy}}},
                                       "pins_file": {"type": "string"},   # JSON [{name|bus+bit, layer, x, y}]
                                       # hardened views (repo-relative): the partition kit places the core as a
                                       # macro at origin_um + track_offset_um (COORD 10-23: kits place content macros)
                                       "lef": {"type": "string"}, "lib": {"type": "string"},
                                       # REGISTERED-PIN hard partition (COORD 10-25 11:31; hard_pinreg.py): the single
                                       # hard core of a hard type whose registered boundary pins (lib: setup+hold on
                                       # every input, clk->q on every output) are the partition's boundary registers
                                       "registered_pins": {"type": "boolean"},
                                       "local_reset_pins": {"type": "array", "items": {"type": "string"}},
                                       # routing obstruction top layer of the core (its LEF OBS/PIN top; G2 probe
                                       # obstructs M1..obs_max, default partition_signal_max when absent)
                                       "obs_max": _layer,
                                       # DIE-QC-97 11-10 (COORD, cbx NK u_t21): parent route channels reserved
                                       # THROUGH this core (core frame R0; EW = full-width y span, NS = full-height x
                                       # span).  The core's own routing stays off `layers` there (master-plan slice
                                       # route_channel keepout), so its abstract carries no OBS on them in the band.
                                       # Every entry of one module must declare the same list (core_route_channel).
                                       "route_channels": {"type": "array", "items": {
                                           "type": "object", "required": ["dir", "span_um", "layers", "reason"],
                                           "additionalProperties": False,
                                           "properties": {"dir": {"enum": ["EW", "NS"]}, "span_um": _win,
                                                          "layers": {"type": "array", "items": _layer,
                                                                     "minItems": 1},
                                                          "reason": {"type": "string", "minLength": 3}}}},
                                       "note": {"type": "string"}}}},
                    "reset": {"type": "object", "additionalProperties": False, "properties": {
                        "tap_um": _xy, "sync_stages": {"type": "integer", "minimum": 2},
                        # QC-PHY-GEN form B (bind): the out epoch bit of a registered-pin hard partition is one clk flop
                        "epoch_station": {"type": "boolean"},
                        # per-type reset relay reach (reset_tree.relay_um): only tightens the die reset.relay_um
                        "relay_um": {"type": "number", "exclusiveMinimum": 25, "maximum": 405},
                        # RESET-RELAY-SITES 12-25 (opt-in): seat of one reset relay {relay net: [x, y]}, reset_tree.for_type
                        "relay_sites_um": {"type": "object", "additionalProperties": _xy},
                        # per-type relay planning slack (reset_tree.plan_margin_um): only widens the default 25 um
                        "plan_margin_um": {"type": "number", "minimum": 25, "maximum": 300},
                        # reset column mode (reset_tree.column_spec): entry/exit on one line, straight relay chain
                        "column": {"type": "object", "additionalProperties": False, "properties": {
                            "axis": {"enum": ["x", "y"]}, "at_um": {"type": "number"}, "entry": {"enum": ["lo", "hi"]}}},
                        # reset relay obstacle model (reset_tree.blockages): default canonical placed union;
                        # "lef_origin" = the frozen pre-11-02 model a published relay graph was solved with
                        "obstacle_model": {"enum": ["canonical", "lef_origin"]},
                        # planned leaf-logic region: reset_tree.leaf_tap binds the leaf rst_n to the tap nearest it
                        "leaf_um": _xy,
                        # EXPORT-SEAT-1125: raw start export port -> seat of its export_q flop near the port (reset_tree._with_export_seats)
                        "export_seats_um": {"type": "object", "additionalProperties": _xy},
                        # RELAY-SITES-WIN-1125: plan relay_sites <u_rrl_N|u_srl_N>/q win over the tree site in reset_tree.tcl
                        "relay_sites_win": {"type": "boolean"},
                        # Type-local control reset copies: emitted old net, equal published depth and core clock.
                        "consumer_localization": {"type": "array", "items": {
                            "type": "object", "additionalProperties": False,
                            "required": ["instance", "pin", "old_reset", "new_reset", "clock_net"],
                            "properties": {k: {"type": "string", "pattern": "^[A-Za-z_][A-Za-z_0-9]*$"}
                                           for k in ("instance", "pin", "old_reset", "new_reset", "clock_net")}}},
                        # Reuse a same-age reset/START sibling at exact named terminal taps.
                        "shared_relay_parent": {"type": "object", "additionalProperties": False,
                            "required": ["donor", "retire", "targets"],
                            "properties": {"donor": {"type": "string", "pattern": "^rst_rl_[0-9]+$"},
                                "retire": {"type": "array", "minItems": 1, "uniqueItems": True,
                                           "items": {"type": "string", "pattern": "^rst_rl_[0-9]+$"}},
                                "targets": {"type": "array", "minItems": 1, "uniqueItems": True,
                                            "items": {"type": "string", "pattern": "^rst_n_t[0-9]+$"}}}},
                        # EXTRA-RELAYS (COORD 12-23): stand-in relays the plan DECLARES for a grown type, taken as given by the bind
                        # (reset_tree.apply_extra_relays): {name rst_rl_<n> (beyond every generated relay), xy, depth, parent (a generated
                        # relay net of depth - 1, or rst_root_n for depth 1), reason}.  A landing's raw may then name it.
                        "extra_relays": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                                         "required": ["name", "xy", "depth", "parent", "reason"],
                                         "properties": {"name": {"type": "string", "pattern": "^rst_rl_[0-9]+$"}, "xy": _xy,
                                                        "depth": {"type": "integer", "minimum": 1},
                                                        "parent": {"type": "string", "pattern": "^(rst_rl_[0-9]+|rst_root_n)$"},
                                                        "reason": {"type": "string", "minLength": 1}}}},
                        # Local synchronous reset/START consumers; clock entry pins are unchanged.
                        "local_taps_um": {"type": "array", "items": _xy},
                        # FACE-SITE-KEEP-1127: {"<S|E|N|W><j>": [x, y]} pins face site j (reset_tree._kept_site; key checked there)
                        "face_sites_um": {"type": "object", "additionalProperties": _xy},
                        # LEAF-CLUSTERS (FAM-KV-HROOT-R1 11-23): per-bus-group reset leaf: the bin/bout/ft flops of the listed buses take
                        # the rst_n_t<k> of the consumer tap nearest leaf_um instead of the type's single leaf (reset_tree.pick_cluster_taps)
                        "leaf_clusters": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                                          "required": ["leaf_um"], "anyOf": [{"required": ["buses"]}, {"required": ["insts"]}],
                                          "properties": {"leaf_um": _xy,
                                                         "buses": {"type": "array", "minItems": 1, "items": {"type": "string"}},
                                                         "insts": {"type": "array", "minItems": 1, "items": {"type": "string"}}}}},
                        # RESET-KEY 11-19: frozen reset consumer sites [[name, x, y], ...]; when present the reset tree is solved from
                        # these, not from the clock tap table, so a clock tap added later needs no new bind (reset_tree._taps).
                        "consumer_sites_um": {"type": "array", "minItems": 1, "items": {"type": "array", "minItems": 3, "maxItems": 3,
                            "prefixItems": [{"type": "string"}, {"type": "number"}, {"type": "number"}]}},
                        # Measured J=1 synchronous entry window only: one falling pre-capture per input.
                        "pin_entry_fall": {"type": "boolean"},
                        # FABLE-FIX-HEAD-RESET 11-17: strap-selected rising/falling capture + local handoff
                        # (pin_entry_phase.py); needs the 1-bit id_strap strap_rst_ph; instances give reset_entry_phase.
                        "pin_entry_phase": {"type": "boolean"},
                        # SEAMHOLD-HB4-HOSTN-RST 11-26 (opt-in, needs pin_entry_phase): N kept HB4xp67 between the pin and the
                        # phase entry's capture registers (pin_entry_phase.CELL_RTL_HB), 0 flops, 0 cycles.
                        "pin_entry_hb4": {"type": "object", "additionalProperties": False, "minProperties": 1,
                            "properties": {"reset": {"type": "integer", "minimum": 0, "maximum": 8},
                                           "start": {"type": "integer", "minimum": 0, "maximum": 8}}},
                        # RESET-RELAY-GEN-R3 11-21: root entry u_rst_in = ot_dp_rrelay_nl (launch-side lockup, 0 cycles)
                        "root_entry_negedge": {"type": "boolean"},
                        # Exact physical input-to-capture technology chain; no new FF/cycle.
                        "pin_entry_delay": {"type": "object", "additionalProperties": False,
                            "required": ["cell", "reset", "start", "reset_sites_um", "start_sites_um", "max_hop_um"],
                            "properties": {
                                "cell": {"enum": ["BUFx4_ASAP7_75t_R"]},
                                "reset": {"type": "integer", "minimum": 0},
                                "start": {"type": "integer", "minimum": 0},
                                "reset_sites_um": {"type": "array", "items": _xy},
                                "start_sites_um": {"type": "array", "items": _xy},
                                "max_hop_um": {"type": "number", "exclusiveMinimum": 0}}},
                        "pin_root_copies": {"type": "object", "additionalProperties": False,
                            "required": ["max_loads", "sites_um"], "properties": {
                                "max_loads": {"type": "integer", "minimum": 1, "maximum": 48},
                                "signals": {"type": "array", "minItems": 1, "maxItems": 2,
                                            "uniqueItems": True, "items": {"enum": ["reset", "start"]}},
                                "start_sites_um": {"type": "array", "minItems": 1, "maxItems": 48, "items": _xy},
                                "sites_um": {"type": "array", "minItems": 1, "maxItems": 48, "items": _xy}}},
                        # Optional physical padding floor for a published wavefront release cohort.
                        "wavefront_min_depth": {"type": "integer", "minimum": 0},
                        # hard partition, reset wavefront: clocks from its arst_n pin to its release (pin reg incl.)
                        "depth": {"type": "integer", "minimum": 1},
                        # reset.start = broadcast plans (reset_tree.start_roles): "mission" (default) = control state
                        # released by reset AND run; "bootstrap" = raw delivered wavefront reset (boot/program/PHY
                        # cal before START) + ONE local registered START tap (leaf bind "start") for the contents'
                        # mission admission.  core_start_roles: per hard-core reset target override {inst: role}
                        "start_role": {"enum": ["bootstrap", "mission"]},
                        "source_live_bootstrap_placement": {"type": "boolean"},
                        "bootstrap_buses": {"type": "array", "uniqueItems": True, "items": _name},
                        "bootstrap_contents": {"type": "array", "uniqueItems": True, "items": _name},
                        "core_start_roles": {"type": "object",
                                             "additionalProperties": {"enum": ["bootstrap", "mission"]}}}},
                    "contents": {"type": "array", "items": {
                        "type": "object", "required": ["inst", "module", "status"], "additionalProperties": False,
                        "properties": {"inst": _name, "module": _name, "status": {"enum": list(STATUS)},
                                       "physical_inst": _name, "physical_master": _name,
                                       # S81-SERDES-PHY-1 10-31 (opt-in): a logical content whose physical form is
                                       # SEVERAL hard leaves of the bound netlist (S81 SerDes: u_phy -> the two analog
                                       # PMA abstracts u_core.u_ptx / u_core.u_prx); the kit places each part, the
                                       # content's own origin/outline stays the logical lot (die IO footprint)
                                       "physical_parts": {"type": "array", "minItems": 1, "items": {
                                           "type": "object", "additionalProperties": False,
                                           "required": ["physical_inst", "physical_master", "lef", "origin_um",
                                                        "outline_um", "orient"],
                                           "properties": {"physical_inst": _name, "physical_master": _name,
                                                          "lef": {"type": "string"}, "lib": {"type": "string"},
                                                          "origin_um": _xy, "outline_um": _wh,
                                                          "orient": {"enum": list(ORIENTS)}, "obs_max": _layer,
                                                          "note": {"type": "string"}}}},
                                       # DIE-KV-51 10-31 (OWNER): declared abutment of this macro to the type's core
                                       # edge (shore PHY): kit_contract.macro_channels accepts a 0-um gap on these sides
                                       "abut_core_edge": {"type": "array", "uniqueItems": True, "minItems": 1,
                                                          "items": {"enum": ["W", "E"]}},
                                       "parent_id_straps": _parent_id_straps, "parent_id_leaf": {"type": "string"}, "sub_core_parent": {"type": "string", "minLength": 1}, "sub_core_leaf_pin": {"type": "string", "minLength": 1},
                                       "position_id_contract": _position_id_contract,
                                       "bump_ports": _bump_ports,
                                       "kit": {"type": "string"}, "geom_pass": {"type": "string"},
                                       "origin_um": _xy, "outline_um": _wh, "note": {"type": "string"},
                                       # a macro leaf (SRAM / ROM / hard block): repo-relative views; the kit places it
                                       # at origin_um (type frame) with orient (mandatory when lef is given)
                                       "lef": {"type": "string"}, "lib": {"type": "string"},
                                       # REGISTERED-PIN hard partition (COORD 10-25 11:31; hard_pinreg.py): the single
                                       # hard core of a hard type whose registered boundary pins (lib: setup+hold on
                                       # every input, clk->q on every output) are the partition's boundary registers
                                       "registered_pins": {"type": "boolean"},
                                       "local_reset_pins": {"type": "array", "items": {"type": "string"}},
                                       "orient": {"enum": list(ORIENTS)},
                                       "obs_max": _layer,   # leaf blockage top layer (G2 probe; default M5)
                                       "cells": {"type": "integer", "minimum": 0},   # est. std cells of this leaf
                                       # leaf port -> "clk" | "rst_n" (partition synchronised reset, active low)
                                       #   | "rst" (active high) | "net:<type net>" | "bus:<bus>" | "epoch:<bus>"
                                       #   | "start" (bootstrap types: the local registered START tap, active high)
                                       "bind": {"type": "object", "additionalProperties": {"type": "string"}},
                                       "params": {"type": "object",
                                                  "additionalProperties": {"type": ["integer", "string"]}}}}},
                    "sources": {"type": "array", "items": {"type": "string"}},   # leaf RTL files (repo paths)
                    "nets": {"type": "array", "items": {                         # internal leaf-to-leaf nets
                        "type": "object", "required": ["name", "width"], "additionalProperties": False,
                        "properties": {"name": _name, "width": {"type": "integer", "minimum": 1}}}},
                    # R3-INTERNAL (COORD 10-23 18:15): FIRM stations of an internal reg-reg connection over
                    # ft_station_max_um (405); face window -> internal block, block -> block; type frame; every hop <= it
                    "internal_stations": {"type": "array", "items": {
                        "type": "object", "required": ["from_um", "to_um", "regs_um"], "additionalProperties": False,
                        "properties": {"conn": {"type": "string"},    # "bus:<bus>" | "<leaf inst>.<port>" | "<a>|<b>"
                                       "from_um": _xy, "to_um": _xy, "regs_um": {"type": "array", "items": _xy},
                                       "bits": {"type": "integer", "minimum": 1}, "launch": {"type": "string"},
                                       "capture": {"type": "string"}, "note": {"type": "string"},
                                       # per-bit station sites (kit_istations): bit b on its own L leaf_um <-> pin b
                                       "leaf_um": _xy, "bit_route": {"enum": ["per_bit"]},
                                       # Exact lower-left FF banks, payload then epoch; one bank per regs_um.
                                       "bit_sites_um": {"type": "array", "items": {"type": "array", "items": _xy}},
                                       "bit_site_cell_um": _xy,
                                       # STATION-STRIP-ROWS: banks sized for the plan bus; kit_istations may keep the
                                       # first bound-width+1 sites when synthesis bound a narrower bus
                                       "bit_sites_trim": {"type": "boolean"},
                                       # one bank per BOUND stage, used only when the packed delay is deeper than regs_um
                                       "bit_sites_deep_um": {"type": "array", "items": {"type": "array", "items": _xy}},
                                       "face_bit_sites_um": {"type": "array", "items": _xy},
                                       # WIDE-FLOAT-1 (kit_istations.chain_floats): "float" on EVERY entry of one bus
                                       # chain keeps its stage count (the lane cycles) but gives its stages no FIRM
                                       # site; GPL places them toward the real consumers (whole-chain form only)
                                       "sites": {"enum": ["float"]},
                                       # Selected native bound width of a narrowed input bus (bind_component.py reads it
                                       # to accept a proven dead-input narrowing); metadata only, no generator effect.
                                       "native_width": {"type": "integer", "minimum": 1}}}},
                    "channels": {"type": "array", "items": {
                        "type": "object", "required": ["rect_um", "reason"], "additionalProperties": False,
                        "properties": {"rect_um": _rect, "reason": {"type": "string", "minLength": 3}}}},
                    "ft_track_frac": {"type": "number", "minimum": 0, "maximum": 1},
                    # HOLD-MARGIN-FAMILY 11-17: reg-to-reg FF hold repair TARGET of this type (ps, 0..100), over die.hold_ff_margin_ps
                    "hold_ff_margin_ps": {"type": "number", "minimum": 0, "maximum": 100},
                    # PLAN-TOOL5 (e): share of the M4-M7 tracks across this type given to ft (default the type's
                    # ft_track_frac); M8 / M9 keys are G0 ERRORs (m89_signals: no over-the-top ft)
                    "ft_budget": {"type": "object", "additionalProperties": {"type": "number", "minimum": 0,
                                                                             "maximum": 1}},
                    # per-type face pin density budget (COORD KV RULING 10-25 05:07 (a)): above the die budget only
                    # after the pins sit in channel gaps, up to the density a per-type G2 probe with hard cores
                    # obstructing routes clean (face_budget_g2: the probe record), pin_track_max unchanged, hard cap
                    # FACE_PINS_HARD_CAP pins/um
                    "face_pins_per_um": {"type": "number", "exclusiveMinimum": 0, "maximum": 16.0},
                    "face_budget_g2": {"type": "string", "minLength": 3},
                    # per-face pin layer sets (type frame faces); every layer <= M7 (an M8 / M9 face layer, e.g. the
                    # 10-23 S81 svc fold / rail faces, is a G0 ERROR since ruling 9.3)
                    "face_layers": {"type": "object", "additionalProperties": False, "properties": {
                        f: {"type": "array", "items": _layer, "minItems": 1} for f in FACES}},
                    # spare slots: reserved face windows WITHOUT ports, so partitions of one slot class keep one
                    # face layout (no tie-offs: a spare is not a port; COORD 10-23)
                    "spare_slots": {"type": "array", "items": {
                        "type": "object", "required": ["name", "face", "window_um", "layers"],
                        "additionalProperties": False,
                        "properties": {"name": _name, "face": {"enum": list(FACES)}, "window_um": _win,
                                       "layers": {"type": "array", "items": _layer, "minItems": 1},
                                       "reason": {"type": "string"}}}},
                    # die-owned FT bands (DIE-FT-HBM 10-25, COORD DIE GRT RULINGS 11:29): a type-frame span (EW: y over
                    # the full width, NS: x over the full height) where `layers` belong to the die (die_share of their
                    # tracks) instead of the ft_track_frac share; the ft pins of the type sit inside them. die_trial
                    # models them with GRT region adjustments; the partition kit keeps its own routing off those layers.
                    "die_ft_bands": {"type": "array", "items": {
                        "type": "object", "required": ["dir", "span_um", "layers"], "additionalProperties": False,
                        "properties": {"dir": {"enum": ["EW", "NS"]}, "span_um": _win,
                                       "layers": {"type": "array", "items": _layer, "minItems": 1},
                                       "die_share": {"type": "number", "minimum": 0, "maximum": 1},
                                       # FTRES-FIX 11-10: the die share over the type's hard-core footprints inside
                                       # this band (the type's own measured need); absent = die_share.  Outside every
                                       # band the die keeps 0 over hard cores (die_trial.band_region_adjust, 12.10c).
                                       "core_share": {"type": "number", "minimum": 0, "maximum": 1},
                                       "note": {"type": "string"}}}},
                }}},
        "partitions": {"type": "array", "minItems": 1, "items": {
            "type": "object", "required": ["name", "type", "origin_um"], "additionalProperties": False,
            "properties": {"name": _name, "type": _name, "origin_um": _xy, "orient": {"enum": list(ORIENTS)},
                           # HEAD-BIND-4 10-27 (OWNER 10-25 option B): this INSTANCE's values of its type's declared
                           # partition ID straps (partition_types.<t>.id_straps), tied at the die top (gen_rtl.die_top)
                           "id_straps": {"type": "object", "additionalProperties": {"type": "integer", "minimum": 0}},
                           # reset/START entry capture edge of this instance, in half cycles EARLIER than the nominal
                           # next rising edge (type reset.pin_entry_phase); strap_rst_ph = value mod 2
                           "reset_entry_phase": {"type": "integer", "minimum": -8, "maximum": 8},
                           "note": {"type": "string"}}}},
        "ports": {"type": "array", "items": {
            "type": "object", "required": ["id", "src", "dst", "width"],   # face/layers/window: or from the type
            "additionalProperties": False,
            "properties": {"id": _name, "src": _end, "dst": _end, "width": {"type": "integer", "minimum": 1},
                           "kind": {"enum": list(KINDS)}, "face": {"enum": list(FACES)},
                           "layers": {"type": "array", "items": _layer, "minItems": 1, "maxItems": 3},
                           "window_um": {"type": "array", "items": _num, "minItems": 2, "maxItems": 2},
                           "order": {"enum": ["lsb_low", "lsb_high"]}, "epoch": {"type": "boolean"},
                           # KV-PLAN-DELTA-9 (COORD 10-27 20:04 ruling (ii)): a MULTI-WINDOW hop.  One port (one
                           # bus, one lane hop, unchanged latency) whose pins are split over several windows on the
                           # SAME face, in pin order: segment k carries the next `pins` pin indices (bit 0 first,
                           # epoch pin last).  window_um must then be the envelope [min lo, max hi].
                           "segments": {"type": "array", "minItems": 2, "items": {
                               "type": "object", "required": ["pins", "window_um"], "additionalProperties": False,
                               "properties": {"pins": {"type": "integer", "minimum": 1},
                                              "window_um": {"type": "array", "items": _num, "minItems": 2,
                                                            "maxItems": 2}}}},
                           "note": {"type": "string"}}}},
        "lanes": {"type": "array", "items": {
            "type": "object", "required": ["id", "ports"], "additionalProperties": False,
            "properties": {"id": _name, "ports": {"type": "array", "items": _name, "minItems": 1},
                           "fixed_cycles": {"type": "integer", "minimum": 0},
                           # Optional delivered age floor. Existing lane pads realise any difference.
                           "min_cycles": {"type": "integer", "minimum": 0},
                           # DEC12 (S81 svc fold rung, 2026-10-24): a lane that carries a word of word_bits in `beats`
                           # consecutive beats (endpoint RTL serialises; port width = ceil(word_bits / beats) + the
                           # beat-index bits ceil(log2 beats), MSB).  cycles stay the lane's register stages (no bind
                           # pads); latency adds word_cycles = cycles + beats - 1 (the last beat lands beats - 1 later)
                           "beats": {"type": "integer", "minimum": 2}, "word_bits": {"type": "integer", "minimum": 1},
                           # PATH-HBM 10-25: beat_index_bits 0 = static slot from boot_start (tkx 2-beat), no index pin
                           "beat_index_bits": {"type": "integer", "minimum": 0},
                           "reach_um": _pos, "param": {"type": "string", "pattern": "^[A-Z][A-Z0-9_]*$"},
                           "route_layers": {"type": "array", "items": _layer, "minItems": 1},
                           "note": {"type": "string"}}}},
        # R8 (COORD 10-23): lanes that must arrive in the SAME cycle: the bits of one as-built bus (valid + data +
        # forwarded bits, groups from BINDER2) split over several lanes.  lane_latency() pads every member to the
        # slowest; replicated consumers of one source (same source bus, same destination type + bus) are grouped
        # automatically (Plan.latency_groups()).
        # Stations a post-plan kit step already built on an ft slot (relay_bay k -> k'): {type: {slot: extra}}.  It lives
        # outside partition_types on purpose: a signed kit that already has these stages keeps its block identity.
        # Counted as stations by lane_natural, the bind and the kit generator, so table, bound RTL and kit RTL agree.
        "built_station_extra": {"type": "object", "additionalProperties": {
            "type": "object", "additionalProperties": {"type": "integer", "minimum": 1}}},
        "latency_groups": {"type": "array", "items": {
            "type": "object", "required": ["name", "lanes"], "additionalProperties": False,
            "properties": {"name": _name, "kind": {"enum": ["bus", "replica", "landed"]},
                           "window": {"type": "integer", "minimum": 2},
                           "lanes": {"type": "array", "items": _name, "minItems": 2},
                           "source": {"type": "string"}, "note": {"type": "string"}}}},
        "clock": {"type": "object", "additionalProperties": False, "properties": {
            "source": _end, "insertion_ps": _pos, "insertion_tol_ps": _nonneg, "neighbour_skew_ps": _pos,
            # TOOLFIX 12-23: gen_phys.tap_core_direct(P.clock) reads it (opt-in, early core taps keep their direct connection); no plan sets it yet
            "core_tap_direct": {"type": "boolean"},
            # TOOLFIX 12-23: gen_phys reads both off P.clock (OT_TAP_WINDOW_PS default 20, OT_TAP_TOL_PS default 10; tools/die_plan/README.md)
            "local_window_ps": _pos, "local_tol_ps": _pos,
            # Accepted die mesh profile and immutable generated cell-site ledger.
            "mesh": {"type": "object", "additionalProperties": False,
                     "properties": {
                         "nx": {"type": "integer", "minimum": 1}, "ny": {"type": "integer", "minimum": 1},
                         "m": {"type": "integer", "minimum": 1}, "rep_um": _pos, "ndr": {"type": "string"},
                         "pitch_um": {"type": "array", "items": _pos, "minItems": 2, "maxItems": 2},
                         "delta": {"type": "string"}, "tool": {"type": "string"},
                         "layers": {"type": "object", "additionalProperties": False,
                                    "properties": {"straps_h": _layer, "straps_v": _layer}},
                         "sites_file": {"type": "string"},
                         "sites_sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"},
                         "regions_depth": {"type": "integer", "minimum": 0},
                         "regions": {"type": "array", "minItems": 1, "items": _clock_mesh_region},
                         "cells": {"type": "integer", "minimum": 1},
                         # CLOCK-KV-R24 (12.2a1): per hard-core module, the core-frame bodies of the die clock cells
                         # pushed down into that core (identical on every instance; apply_clkmesh_sites.py)
                         "core_islands": {"type": "object", "additionalProperties": {
                             "type": "object", "additionalProperties": False,
                             "required": ["rule", "instances", "rects_um", "frame"],
                             "properties": {"rule": {"type": "string"}, "frame": {"type": "string"},
                                            "instances": {"type": "integer", "minimum": 1},
                                            "rects_um": {"type": "array", "minItems": 1, "items": {
                                                "type": "array", "items": {"type": "number"},
                                                "minItems": 4, "maxItems": 4}}}}}}},
            # FLOW 10-25 (ruling 9.7 / decision 5e): die-wide FF pin-register insertion budget (the TT one is
            # insertion_ps / common_latency_ps); absent -> gen_phys.FF_TT_INSERTION_RATIO x TT
            "insertion_ff_ps": _pos,
            "tap_grt_pre": {"type": "boolean"},   # die default of the type knob above (gen_phys._tap_grt_pre)
            # INFRA-FIRST-R4 kit hold window (COORD 10-26 11:24 ruling, opt-in, gen_phys.tap_window_ps): the die
            # delivers every grid tap of one partition within window_ps of each other ([-W, 0] source latency on each
            # real clock port in the kit SDC, CRPR credits same-tap); absent = all taps on one ideal clock (feature off).
            # Requires clock.seam_hold; window_ps <= T/4 is checked in gen_phys.
            "tap_window": {"type": "object", "additionalProperties": False, "required": ["window_ps"],
                           "properties": {"window_ps": _nonneg, "note": {"type": "string"},
                                          # DIE-S81-41 (COORD 2026-10-31 05:2x): per-type W override (measured
                                          # related-pair damage of the type's regions); unlisted types keep window_ps
                                          "per_type_ps": {"type": "object", "additionalProperties": _nonneg},
                                          # KW-FIX-4-SDC (COORD 11-03 10:49): measured per-port window {type: {kit
                                          # clock port: D_p}} (die_sta_related --kit-window-out); gen_phys
                                          # .tap_window_port_table; unlisted types / ports keep the flat W
                                          "per_port_ps": {"type": "object", "additionalProperties": {
                                              "type": "object", "additionalProperties": _nonneg}},
                                          # DIE-HEAD-70 11-05: free-text provenance of per_port_ps (HEAD l48ue carries it)
                                          "per_port_note": {"type": "string"},
                                          # TAPWIN-1109 (COORD tapwin-1109): inter-tap related-pair budget X the kit
                                          # SDC charges an UNMEASURED type instead of the die band window_ps
                                          # (gen_phys.tap_related_pair_ps; no default: absent = window_ps)
                                          "related_pair_ps": _nonneg}},
            # R-CLOCK-7 (FABLE-REVIEW-CLK 1b, COORD 11-14): kit tap ARRIVAL OFFSETS in place of an absolute window.  Per type and
            # kit clock port {TT, FF, tol}: the tap's routed arrival minus the median glue tap of its partition (ps, mean over
            # the type's instances) and the tolerance u = max(10, half the instance range); gen_phys.tap_offset_table emits
            # set_clock_latency -source -early (o - u) / -late (o + u) per corner (TT in constraint.sdc, FF in core_taps_ff.sdc).
            # die_sta_related --kit-offset-out writes per_port_ps.  A type without a row keeps clock.tap_window.
            "tap_offset": {"type": "object", "additionalProperties": False, "required": ["per_port_ps"],
                           "properties": {"per_port_ps": {"type": "object", "additionalProperties": {
                               "type": "object", "additionalProperties": {
                                   "type": "object", "additionalProperties": False, "required": ["TT", "FF", "tol"],
                                   "properties": {"TT": {"type": "number"}, "FF": {"type": "number"}, "tol": _nonneg}}}},
                                          "source": {"type": "string"}, "proof": {"type": "string"},
                                          "sites_required": {"anyOf": [{"type": "array", "items": {"type": "string"}}, {"enum": ["*", True]}]},   # HEAD-HL9: tap_site.guard_types
                                          "schema": {"type": "string"}, "status": {"type": "string"},   # TOOLS-CONVERGE-1116: QC s29 plan carries both (old tree schema was an open object)
                                          "note": {"type": "string"}}},
            # CLOCK-RESET IO-HOLD 10-25 (opt-in seam hold contract, gen_phys.seam_hold): the sender guarantees its
            # output changes >= sender_ps after vclk (+ its half uncertainty), the receiver pads for the rest of
            # seam_ps (>= gen_phys.SEAM_HOLD_MIN_PS = die tap related-pair skew bound + routed-RCX error)
            # S81-RINGHOLD-3 (opt-in, landing_contract.ring_input_sdc): measured min of forwarded-ring data minus its
            # forwarded clock at the sender port, the ring input -min delay in place of the seam fallback.
            # S81-RINGHOLD-4 variant (a) (opt-in write_edge "fall", owner order: merged only if (b) cannot close): every
            # plain forwarded ring writes on the falling fclk edge (ot_dp_clk_landing WNEG=1, T/2 hold by structure) and
            # its ring input max becomes the T/2 budget (landing_contract.ring_input_sdc); "rise" / absent = today.
            # HEAD-RINGHOLD-1: "fall" also puts the count-aligned rings' writer on the falling edge (WFALL=1); the
            # optional write_fall_types list limits the fall write to those receiver types (absent = every type).
            # DIE-QC-97 CLAND-RING-FO (COORD 11-10): die fanout bound of every WREG count-aligned ring (write-enable /
            # read-select register copies, kit set_max_fanout); 0 / absent = legacy.  landing_ring_status_reg: STATUS_REG=1
            # on every count-aligned ring (+1 rv/lap fault cycle, data/ready cycles unchanged); absent = legacy.
            # landing_ring_guard_reg (GUARD-REG-1): GUARD_REG=1 + STATUS_REG=1 on every count-aligned ring, no logic on a
            # half-cycle rclk path (guards 0 added cycles); absent = legacy.
            "landing_ring_fanout_max": {"enum": [0, 1, 2, 4, 8, 16, 32, 64]},
            "landing_ring_status_reg": {"type": "boolean"},
            "landing_ring_guard_reg": {"type": "boolean"},
            "landing_ring_write_chunk": {"enum": [0, 8, 16, 32, 64]},
            "landing_ring_sdc_max_fanout": {"type": "boolean"},
            "ring_hold": {"type": "object", "additionalProperties": False, "required": ["sender_ps"],
                          "properties": {"sender_ps": {"type": "number"}, "write_edge": {"enum": ["rise", "fall"]},
                                         # KV-PLAN-2 RINGHOLD-TYPES (COORD 11-10): per receiver type measured sender
                                         # min overriding sender_ps (landing_contract.ring_sender_ps); absent = die-wide
                                         "sender_ps_types": {"type": "object", "additionalProperties": {"type": "number"}},
                                         "write_fall_types": {"type": "array", "items": {"type": "string"}},
                                         # QC-SEAMS 12-05: seam status monitor rings (clock_landings.ring_monitor_edge)
                                         "monitor_write_edge": {"enum": ["rise", "fall"]},
                                         "monitor_edge_types": {"type": "array", "items": {"type": "string"}},
                                         # SELLK-1 (S81 SERDES-RING 11-24): read-select launch-side lockup on the
                                         # count-aligned rings (ot_meso_dsel SELLK, 0 cycles); _types scopes it
                                         "read_lockup": {"type": "boolean"},
                                         "read_lockup_types": {"type": "array", "items": {"type": "string"}},
                                         # DIE-QC-67/STM: sender data-vs-fclk max (ps) replacing the ft-hop -max on ft ring
                                         # inputs of falling-edge writer types only: a (1-share) T budget cannot be captured
                                         # at T/2 (landing_contract.ring_input_sdc); the real arrival is priced in die STA
                                         "ft_ring_max_ps": {"type": "number", "exclusiveMinimum": 0}}},
            # CLK-ARMD-ADOPT 12-04 (OWNER: clock arm D = the S81 column clock contract; opt-in per listed type, default off):
            # one feed pin per region, H-tree trunk + tap drivers + pad chains (tools/die_plan/clock_htree.tcl).  The trunk
            # insertion re-bases vclk (gen_phys.insertion_binding = base + trunk_tt_ps / trunk_ff_ps); FF is ASSUMED until measured.
            "htree": {"type": "object", "additionalProperties": False, "required": ["types", "trunk_tt_ps", "trunk_ff_ps", "window_ps"],
                      "properties": {"types": {"type": "array", "minItems": 1, "items": {"type": "string"}},
                                     "trunk_tt_ps": _pos, "trunk_ff_ps": _pos,
                                     # padded effective tap arrival spread the IO delays / hold gate price (replaces tap_window)
                                     "window_ps": _pos,
                                     "trunk_ff_basis": {"enum": ["assumed", "measured"]},
                                     "feed_pin": {"type": "string"}, "feed_um": {"type": "array", "minItems": 2, "maxItems": 2,
                                                                                  "items": {"type": "number"}},
                                     "drv_cell": {"type": "string"}, "pad_cell": {"type": "string"},
                                     "pad_step_ps": _pos, "iters": {"type": "integer", "minimum": 1},
                                     "tol_ps": _pos, "layer": {"type": "string"}, "note": {"type": "string"}}},
            "seam_hold": {"type": "object", "additionalProperties": False, "required": ["sender_ps", "seam_ps"],
                          "properties": {"sender_ps": _nonneg, "seam_ps": _nonneg, "note": {"type": "string"},
                                         # FABLE-PD-STRUCT-1840: {type: seam_ps} receiver override (exact or VARIANT-stripped name), falls back to seam_ps
                                         "per_type_ps": {"type": "object", "additionalProperties": _nonneg}}},
            # IO-HOLD option A (COORD 10-25 10:23, opt-in; gen_phys.input_hold_min): "sender_min" = each partition
            # input's min input delay is its driving partition's guaranteed output-min, the related tap pair skew is
            # checked at the parent (io_hold_parent.py); "legacy" / absent = the flat contract above
            "io_hold": {"enum": ["legacy", "sender_min", "plan_demand"]},
            # HOLD-REPAIR 10-26 (12.4a a1, opt-in io_hold plan_demand; gen_phys.hold_demand_ps): plan-declared FF seam
            # hold demand per seam pair (tools/die_plan/hold_demand.py from the plan clock arrival model, source
            # "plan" only); the receiving kit's min input delay = sender guarantee - demand, landed seams keep fallback
            # CLOCK-KV-R21 (RULING CLOCK-KV-R20 (a)): source "die_sta" = per-port-bit demand measured by the shared
            # die gate (tools/die_plan/hold_demand_die_sta.py): file + sha256 + gate JSON sha256 + gate tool sha256
            # (gen_phys.die_sta_hold_demand); source "plan" keeps pairs / landed / default_ps
            "hold_demand": {"type": "object", "required": ["source"], "properties": {
                "source": {"enum": ["plan", "die_sta"]}, "pairs": {"type": "object", "additionalProperties": _nonneg},
                "landed": {"type": "array", "items": {"type": "string"}}, "default_ps": _nonneg,
                "file": {"type": "string", "minLength": 1},
                "sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"},
                "gate_json_sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"},
                "tool_sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"}}},
            # CP1 proof harness (COORD 2026-10-25 23:26 ruling (3), CLOCK-RESET): a cut-out proof die keeps, for each
            # die-edge input that the FULL plan drives from a registered partition, an explicit registered upstream
            # driver view {port id: part, type, bus, out_hold_guarantee_ps, basis}; under io_hold sender_min that
            # port takes the driver's guaranteed output-min (gen_phys.input_hold_min) and the seam is checked on the
            # real parent (io_hold_parent.py) -- never an unconstrained die input, never a waiver
            "io_hold_driver_views": {"type": "object", "additionalProperties": {
                "type": "object", "additionalProperties": False,
                "required": ["part", "type", "bus", "out_hold_guarantee_ps", "basis"],
                "properties": {"part": {"type": "string"}, "type": {"type": "string"}, "bus": {"type": "string"},
                               "out_hold_guarantee_ps": {"type": "number"}, "basis": {"type": "string"},
                               "source_plan": {"type": "string"}}}},
            # R4 owner rule (COORD 10-23 19:55): ONE die-wide common latency target; every partition balances its
            # face-flop insertion to it (seam skew <= 80 ps TT+FF); the IO SDC proxy uses it as vclk latency.
            # Absolute insertion / sinks per tap are guidance (OT_TAP_CHECK WARN).  G0 completeness requires it.
            "common_latency_ps": _pos,
            # ft seam budget split (COORD RULING 2026-10-24 12:37, S81): receiver share of T at the ft face (input delay
            # max (1 - share) T on ft_i, output delay max share T on ft_o); default gen_phys.FT_HOP_IN_SHARE (0.08)
            "ft_hop_in_share": {"type": "number", "exclusiveMinimum": 0, "exclusiveMaximum": 0.5},
            # plain-lane input budget event (DIE-S81-51 11-03, COORD 10:49; gen_phys.plain_seam_split): plain ft-lane
            # receiver input max <= rx_in_max_ps written (raw <= rx_in_raw_max_ps), cut taken from registered senders
            "plain_seam_split": {"type": "object", "additionalProperties": False, "required": ["rx_in_max_ps"],
                                 "properties": {"rx_in_max_ps": {"type": "number", "exclusiveMinimum": 0},
                                                "rx_in_raw_max_ps": {"type": "number", "exclusiveMinimum": 0},
                                                "note": {"type": "string"}}},
            # one time per seam for both sides, with the built values of finished blocks (seam_sum.py)
            "seam_sum": {"type": "object", "additionalProperties": False, "required": ["ft_ps", "bus_ps", "pin_lead_ps", "lead_ff_per_tt", "built"], "properties": {
                "ft_ps": _pos, "bus_ps": _pos, "floor_ps": _pos, "wire_ps_per_um": _pos, "note": {"type": "string"},
                "wire_ps": {"type": "object", "additionalProperties": _nonneg}, "lead_ff_per_tt": _pos,
                "pin_lead_ps": {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": False, "required": ["tt", "ff"],
                                                                           "properties": {"tt": {"type": "number"}, "ff": {"type": "number"}}}},
                "built": {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": False, "properties": {
                    side: {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": False, "required": ["max"],
                                                                      "properties": {"max": {"type": "number"}, "min": {"type": "number"}, "note": {"type": "string"}}}}
                    for side in ("in", "out")} | {"note": {"type": "string"}, "zero": {"enum": ["clock pin"]}} | {
                    k: {"type": "object", "additionalProperties": False, "properties": {"tt": {"type": "number"}, "ff": {"type": "number"}}}
                    for k in ("planned_insertion_ps", "measured_clock_ps")}}}}},
            "face_xing": {"enum": ["budgeted", "forwarded_landing"]},
            "spine": {"type": "object", "additionalProperties": False, "properties": {
                "layers": {"type": "array", "items": _layer}, "root_um": _xy,
                "topology": {"enum": ["htree", "fishbone", "mesh", "link_htree"]},
                # QC-REGION-1 (R-CLOCK-6 draft, COORD 11-13 HOLD-TAP-1 PLAN): topology link_htree = the clock follows
                # the links: one balanced local H-tree per clock region (the plain-seam components of the plan: ports
                # not in clock.landing_network.count_aligned_cycles), fed along the max-bit spanning tree of the region
                # crossing graph (locality.py feed fwd; die_trial --tree-form link_htree --region-trees --feed).
                # region_map / feed name the committed files ({part_region} / {root, parent, tap, joined,
                # frame_offset}); region_form.py derives both from the plan and refuses a plan they do not match.
                "region_map": {"type": "object", "additionalProperties": False, "required": ["path", "sha256"],
                               "properties": {"path": {"type": "string", "minLength": 1},
                                              "sha256": {"type": "string", "pattern": "^[0-9a-f]{16,64}$"},
                                              "regions": {"type": "integer", "minimum": 1}}},
                "feed": {"type": "object", "additionalProperties": False, "required": ["path", "sha256", "root"],
                         "properties": {"path": {"type": "string", "minLength": 1},
                                        "sha256": {"type": "string", "pattern": "^[0-9a-f]{16,64}$"},
                                        "root": _name, "form": {"enum": ["fwd"]},
                                        "frame": {"enum": ["wall_aligned"]}}},
                "note": {"type": "string"},
                # CP2 branch model (spine.py, pair plans): the FULL die's root / outline and each partition's origin
                # in that die; branch latency = H-tree path length x branch_ps_per_mm (default 60), recursion down to
                # regions <= branch_leaf_um (default budgets.tap_pitch_um)
                "die_root_um": _xy, "die_outline_um": _xy,
                "part_die_origin_um": {"type": "object", "additionalProperties": _xy},
                "branch_ps_per_mm": _pos, "branch_leaf_um": _pos,
                # HEAD-CORE-R20 (COORD 2026-10-27 11:15): vertical trunk legs run on a PG-free lane of `layer` when the
                # trunk node column sits on a die PG stripe; riser_um = |lane_x_um - node_x_um| jog at each trunk node
                "trunk": {"type": "object", "additionalProperties": False,
                          "required": ["layer", "node_x_um", "lane_x_um", "riser_um"],
                          "properties": {"layer": _layer, "node_x_um": {"type": "number"},
                                         "lane_x_um": {"type": "number"}, "riser_um": {"type": "number", "minimum": 0}}},
                # C-DIECLOCK-TRUNK-UNPINNED (HEAD-TILE-R3 11-27): the die clock tree of record (kit tree.json, ctree.v, routed
                # TT spef), plan-relative paths + sha12.  tools/clk/ot_clk.py seeds every die clock regen from tree_json
                # (tree_eco, trunk nodes pinned); a plan with a bound trunk and no tree_of_record is refused unless the
                # ot_clk config opts out (eco: {base_tree: none, reason}).
                "tree_of_record": {"type": "object", "additionalProperties": False,
                                   "required": ["tree_json", "ctree_v", "spef_tt"],
                                   "properties": {"tree_json": _tor_file, "ctree_v": _tor_file, "spef_tt": _tor_file,
                                                  "note": {"type": "string"}}}}}}},
        "reset": {"type": "object", "additionalProperties": False, "properties": {
            "source": _reset_source, "sync_stages": {"type": "integer", "minimum": 2},
            # RESET-HOLD 12-28: shortest die reset the plan needs; plan_gate_pre check_resethold compares reset.source.hold/lock
            "reset_min_cycles": {"type": "integer", "minimum": 1},
            "data_reset": {"const": False}, "epoch_bit": {"const": True},
            # OWNER RESET RULE 2026-10-24 (BRIEFING decision 2; tools/die_plan/reset_tree.py): "pipelined" = ONE root
            # synchroniser per die region, then synchronous relay flops every <= relay_um (405) with equal depth to every
            # clock tap; partitions take arst_n as a SYNCHRONOUS input (pin register + equal-depth tree, part_depth K).
            # "counted" = legacy per-tap asynchronous synchronisers (does not meet the rule; G0 warns).
            # OWNER DECISION 13 (2026-10-24, supersedes equal depth): "wavefront" = ONE root synchroniser per die, then
            # every partition registers its incoming reset (arst_n) and re-drives registered rst_o_<k> outs to its
            # neighbours; per-partition release cycles published by reset_tree.py offsets.  hop_um = die hop reach
            # (parent rst_o relay -> child u_rst_in, default relay_um); in_sites {type: [x, y]} overrides the solver's
            # IN pin; root_part names the root partition (default: the one at the die rst_n pin).
            "release": {"enum": ["counted", "pipelined", "wavefront"]}, "relay_um": _pos, "hop_um": _pos,
            # RESET-SLEW: "slew_safe" = die relay reach default reset_tree.SLEW_SAFE_RELAY_UM (measured slew-safe hop)
            "relay_rule": {"enum": ["slew_safe"]},
            # RELAYPLACE (relay_place_check.py): relays inside a block count only if its database holds them
            "relay_place_rule": {"enum": ["fail", "off"]},
            "relay_place_proof": {"type": "object", "additionalProperties": {
                "type": "object", "additionalProperties": False, "required": ["db", "sites_um"], "properties": {
                    "db": {"type": "string", "pattern": "^[0-9a-f]{64}$"},
                    "sites_um": {"type": "array", "items": _xy}, "note": {"type": "string"}}}},
            "in_sites": {"type": "object", "additionalProperties": _xy}, "root_part": _name,
            "attach_order": {"enum": ["alphabetical", "nearest"]},
            # GROWTH-FARPIN-1222: a part whose [parent, site] pin fell out of hop (growth strip) keeps exactly that edge;
            # the long hop needs its reset.die_relays.  A site pin that cannot be kept is an error (reset_tree.wf_solve).
            "far_parent_pins": {"type": "boolean"},
            "parent_pins": {"type": "object", "additionalProperties": {"oneOf": [_name, {"type": "array", "minItems": 2, "maxItems": 2}]}},
            "keep_outs": {"type": "object", "additionalProperties": {"type": "array", "items": {"type": "integer"}}},
            # Exact named reset BTerms and fresh-wavefront instance guards for
            # scoped physical refits with an existing reset release contract.
            "boundary_roles": {"type": "object", "additionalProperties": False,
                "properties": {
                    "outputs": {"type": "object", "additionalProperties": {"type": "array", "minItems": 1,
                        "items": {"type": "object", "additionalProperties": False, "required": ["port", "site", "xy_um"],
                            "properties": {"port": _name, "site": {"type": "integer", "minimum": 0}, "xy_um": _xy}}}},
                    "parents": {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": False,
                        "required": ["type", "source", "input_um", "output_um", "entry_stages", "depth_K", "release"],
                        "properties": {"type": _name, "source": _name, "input_um": _xy, "output_um": _xy,
                                       "entry_stages": {"type": "integer"}, "depth_K": {"type": "integer"},
                                       "release": {"type": "integer"}}}}}},
            # KV-AREA-RST 12-08 host reset spine stages (spine_relays.py): per signal a die-top flop tree
            "spine_relays": {"type": "object", "additionalProperties": {
                "type": "object", "additionalProperties": False, "required": ["source", "depth", "flops", "leaves"],
                "properties": {"source": {"type": "object", "additionalProperties": False, "required": ["part", "pin"],
                                          "properties": {"part": _name, "pin": _name}},
                               "depth": {"type": "integer", "minimum": 0},
                               "flops": {"type": "array", "items": {"type": "array", "minItems": 4, "maxItems": 4}},
                               "leaves": {"type": "object", "additionalProperties":
                                          {"type": "array", "minItems": 2, "maxItems": 2}}}}},
            # R-REACH-1 die reset relays (S81-DIE-R4 11-20; reset_tree.plan_die_relays / reach_relay_plan.py): per child
            # partition, registered die-top relay flops on its wavefront hop (solved parent + rst_o site, die-frame sites,
            # every segment <= hop_um); each relay = +1 release cycle of the child's subtree (reset_tree.wf_plan)
            "die_relays": {"type": "object", "additionalProperties": {
                "type": "object", "additionalProperties": False, "required": ["parent", "site", "sites_um"],
                "properties": {"parent": _name, "site": {"type": "integer", "minimum": 0},
                               "sites_um": {"type": "array", "minItems": 1, "items": _xy},
                               # the LAST stage of the chain drives on the falling edge (hold lockup, no added cycle)
                               "output_fall": {"type": "boolean"}}}},
            # OWNER DECISION 13c: "broadcast" = explicit START broadcast riding the wavefront (start_i / start_o_<k>
            # beside arst_n / rst_o_<k>; control state released by reset AND run; reset_tree.start_broadcast)
            "start": {"enum": ["none", "broadcast"]},
            # CLK FORM #7 (DIE-S81-51 11-03, opt-in; reset_tree.relay_lockup): internal relay->relay hops of the named
            # types use ot_dp_rrelay_nl (posedge state flop + negedge re-launch, 1 cycle); absent = byte-identical
            # RLK-1108 (DIE-HBM-92-RLK 11-08) form "latch": relays stay posedge ot_dp_rrelay, each internal relay->relay
            # hop gets an ot_dp_lk hop lockup latch (u_fl_rst*, launch tap, hop midpoint; 0 cycles, reset_tree.lockup_hops)
            # RDRV-TYPES (OPUS-FIX-HEAD-LEP0N-R8 11-22, opt-in; reset_tree.relay_driver): the named types use the electrical
            # relay drivers (ot_dp_rrelay_drive / ot_dp_rgate_drive, FIRM FF+driver pairs); absent = unchanged
            "relay_driver": {"type": "boolean"}, "relay_driver_types": {"type": "array", "items": _name},
            # SVC-LO-RTL 12-23 (opt-in; reset_tree.relay_copies): {type: {relay name: K}}, K copies of the named relays (keep_hierarchy,
            # same d / run / depth = same release cycle); absent = every tree and kit byte-identical
            "relay_copies": {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": {"type": "integer", "minimum": 2, "maximum": 8}}},
            "relay_lockup": {"type": "object", "additionalProperties": False, "required": ["form", "types"],
                             "properties": {"form": {"enum": ["negedge", "latch"]}, "types": {"type": "array", "items": _name},
                                            "note": {"type": "string"}}},
            # KV-PLAN2 10-25 (opt-in, default false = main wall-only rule): every relay hop keeps one L route outside
            # ALL hard cores / macro leaves of the type, not only outside the walls (G2 kv3_pc: rrl_13 -> rrl_14
            # through kvpc0 gave 1272 M3 overflow)
            "relay_avoid_cores": {"type": "boolean"},
            # PAD-SPREAD-TYPES 11-29 (HEAD-EAST-R5; reset_tree.pad_spread): latency-neutral pad sites on the root -> tap path
            # instead of at the tap.  true = every type; {"types": regex} = only the matching types (re.search); absent = off
            "relay_pad_spread": {"type": ["boolean", "object"], "additionalProperties": False, "required": ["types"],
                                 "properties": {"types": {"type": "string", "minLength": 1}}},
            # RAW-TAP-HOLD (QC-GEOM-UNITS C1o 11-25, opt-in; reset_tree.raw_tap_hold): N kept HB4xp67 after each raw START
            # tap relay (rr_t<i> -> ot_dp_landing_relay rst_raw_n sync reset); types absent = every type; absent = unchanged
            "raw_tap_hold": {"type": "object", "additionalProperties": False, "required": ["n"],
                             "properties": {"n": {"type": "integer", "minimum": 1, "maximum": 4},
                                            "taps": {"enum": ["raw", "all"]},
                                            "types": {"type": "array", "items": _name}, "note": {"type": "string"}}},
            # BOUND-PLAN-CAP / BOUND-SITE-RULE (HEAD-PLAN-R16 11-20, FABLE-PD-HEAD-2040 F2/F3): the reset hop cap (um) and the
            # relay site test this plan's reset trees were BOUND with, as plan authority (cbc_rules.plan_reset_hop_cap,
            # reset_tree.site_rule).  Absent = tool default (300 um, legal sites: new binds).  "interior" = pre-42eeacf87f test.
            "reach_cap_um": _pos, "relay_site_rule": {"enum": ["legal", "interior"]},
            # DQ85-SUL0 11-06 (opt-in, default false = pre-11-06 trees; the QC plan sets it, COORD 19:2x): a relay hop with no L route outside
            # every grown blockage moves the free relays of its chain onto an obstacle-avoiding route
            # (reset_tree.resite_crossing).  relay_resite_skip_types: types kept byte-identical (signed off).
            "relay_resite_crossing": {"type": "boolean"},
            "relay_resite_skip_types": {"type": "array", "items": _name},
            # raw binder: the FUNCTIONAL top input that carries the mission START level to the sources' declared
            # mission-admission inputs (e.g. KV host mission_start); every such sink binds to its partition's local
            # registered START tap start_t<k> (bootstrap types only).  Unset: such a top port stays a die IO.
            "start_port": _name,
            "part_depth": {"type": "integer", "minimum": 1},
            "regions": {"type": "array", "items": {
                "type": "object", "required": ["name"], "additionalProperties": False,
                "properties": {"name": _name, "parts": {"type": "array", "items": _name}, "root_um": _xy,
                               "note": {"type": "string"}}}}}},
        "latency": {"type": "object", "additionalProperties": False, "properties": {
            "lanes": {"type": "object", "additionalProperties": {
                "type": "object", "required": ["cycles"], "additionalProperties": False,
                "properties": {"cycles": {"type": "integer", "minimum": 1}, "stations": {"type": "integer"},
                               "faces": {"type": "integer"}, "fixed": {"type": "integer"},
                               "boundary": {"type": "integer"},
                               "natural": {"type": "integer"}, "pad": {"type": "integer", "minimum": 0},
                               "clock_landing": {"type": "integer", "minimum": 0},   # landed +3k (schema.lane_latency)
                               "beats": {"type": "integer", "minimum": 2}, "word_cycles": {"type": "integer"},
                               "param": {"type": "string"},
                               # BIND-TOL: receiver tolerance, integer N (|delivered - cycles| <= N) or "any" (elastic); latency_tol.py
                               "tol": {"anyOf": [{"type": "integer", "minimum": 0}, {"const": "any"}]}}}},
            # BIND-TOL: tolerance by receiver class, resolved to lanes by sink (latency_tol.py); bad rules fail closed in the bind
            "elastic_receivers": {"type": "array", "items": {
                "type": "object", "required": ["port", "tol"], "additionalProperties": False, "properties": {
                    "type": {"type": "string"}, "module": {"type": "string"}, "port": {"type": "string"},
                    "tol": {"anyOf": [{"type": "integer", "minimum": 0}, {"const": "any"}]}, "note": {"type": "string"}}}},
            # S81-COLGEN-3 11-17: acknowledgement that the token sim / compiler consumed the internal pipe cycles declared in
            # bind_core_input_pipe.json (relay_depth stages); digest = lane_asbuilt_latency.internal_pipe_digest of that record
            # 12-25: {partition type: cycles} a RELAYED query frame leaves the lep later than all other traffic of the same link lane
            # (OT_S81SL_LEP_RXQ1: 1); not a lane budget.  bound_ctl_lanes.query_relay_cycles stops while it is not booked
            "lep_query_relay": {"type": "object", "additionalProperties": {
                "type": "object", "additionalProperties": False, "required": ["cycles"],
                "properties": {"cycles": {"type": "integer", "minimum": 0}, "note": {"type": "string"}}}},
            # KV-INT-R2 11-26: extra cycles the PC read-landing consumer (kv_static_programme profile landing_uncertainty) waits after
            # the PHY->PCC ingress relay_depth stages (kv3_pc* pc__pi); default 0 -> landing_uncertainty stays 1
            "pc_landing_extra": {"type": "integer", "minimum": 0, "maximum": 64},
            "internal_pipe_ack": {"type": "object", "additionalProperties": False, "required": ["digest"],
                                  "properties": {"digest": {"type": "string", "minLength": 8}, "note": {"type": "string"}}},
            # BIND-EQDEPTH 11-23: equal-depth align groups (align_groups.py): bits that must keep cycle alignment across a
            # seam / split / relay lanes carry ONE stage count per partition; optional in+out budget.  Hard bind error.
            "align_groups": {"type": "object", "additionalProperties": {
                "type": "object", "additionalProperties": False, "properties": {
                    "type": _name, "sources": {"type": "array", "items": _name},
                    "sinks": {"type": "array", "items": _name},
                    "max_total": {"type": "integer", "minimum": 0}, "max_total_with": _name,
                    "note": {"type": "string"}}}}}},
        # mandatory G0 census coverage (census_cov.py): [{rows, map, note}] or {"none": reason}
        "census": {"type": ["array", "object"]},
        # QC-START option Z: BT_LAT the st_b region cores (counted flat units) were built with; st_a hard cores keep the param_wrap pin
        "qc_bt_lat_st_b": {"type": "integer", "minimum": 1},
        # METHODOLOGY 12.7c (OWNER 10-26): the die master plan the kits consume, set at the plan freeze through COORD;
        # required=true -> gen.py phys / core kit generators refuse a sign-off kit without a slice (master_slice.py)
        "master_plan": {"type": "object", "properties": {"required": {"type": "boolean"}, "sha256": {"type": "string"},
                                                         "path": {"type": "string"}}},
        # #614 review F3 (COORD 12-22): covered_pending_resolve.py cleared pending_covered under reset bounds LOOSER than its
        # constants (--bounds-reason given).  Present = plan_gate_pre FAILs PENDING-COVERED-LOOSENED unless COORD lists this
        # plan's sha256 in the hub allow file.  In the plan, so a copy without the resolve receipt still carries it.
        "covered_resolve_loosened": {
            "type": "object", "additionalProperties": False, "required": ["pending_id", "type", "loosened", "bounds", "reason"],
            "properties": {
                "pending_id": {"type": "string", "minLength": 64}, "type": {"type": "string", "minLength": 1},
                "loosened": {"type": "array", "minItems": 1, "items": {"type": "string"}},
                "bounds": {"type": "object", "additionalProperties": False,
                           "required": ["relay_count_min_frac", "relay_count_max_frac", "depth_may_grow"],
                           "properties": {"relay_count_min_frac": {"type": "number"}, "relay_count_max_frac": {"type": "number"},
                                          "depth_may_grow": {"type": "boolean"},
                                          "accept_rebind": {"type": "array", "items": {"type": "string", "minLength": 1}}}},
                "reason": {"type": "string", "minLength": 1}}},
        # DEFER-COVERED 12-22 (KV-PV-REBUILD, COORD GO): apply_hard_core_move_override.py --defer-covered wrote a hard-core move
        # that covers explicit fixed points (taps / START stages / station sites) and left them PENDING.  Present = the plan is
        # NOT done: plan_gate_pre FAILs PENDING-COVERED (not skippable) until covered_pending_resolve.py clears the record.
        "pending_covered": {
            "type": "object", "additionalProperties": False,
            "required": ["schema", "id", "tool", "type", "before_sha256", "halo_um", "moves", "items"],
            "properties": {
                "schema": {"const": "opentallas.pending_covered.v1"}, "id": {"type": "string", "minLength": 64},
                "tool": {"type": "string"}, "type": {"type": "string", "minLength": 1},
                "before_sha256": {"type": "string", "minLength": 64}, "receipt": {"type": "string"},
                "halo_um": {"type": "number", "minimum": 0},
                "moves": {"type": "array", "minItems": 1, "items": {
                    "type": "object", "additionalProperties": False,
                    "required": ["inst", "offset_um", "old_rect_um", "new_rect_um"],
                    "properties": {"inst": {"type": "string"}, "offset_um": _xy,
                                   "old_rect_um": {"type": "array", "minItems": 4, "maxItems": 4, "items": {"type": "number"}},
                                   "new_rect_um": {"type": "array", "minItems": 4, "maxItems": 4, "items": {"type": "number"}}}}},
                "items": {"type": "array", "minItems": 1, "items": {
                    "type": "object", "additionalProperties": False, "required": ["class", "type", "path", "xy_um", "core"],
                    "properties": {"class": {"enum": ["tap", "start_stage", "station", "station_end"]}, "type": {"type": "string"},
                                   "path": {"type": "string"}, "name": {"type": "string"}, "xy_um": _xy,
                                   "core": {"type": "string"}}}}}},
        "budgets": {"type": "object", "additionalProperties": False, "properties": dict(
            {k: ({"type": "integer", "minimum": 1} if k == "face_pin_layers" else _pos) for k in DEFAULT_BUDGETS},
            # S81 10-24 (coordinator ruling (a)): R3 reach inside hardened types with declared core connectivity
            # (core_conns.json); no default: unset = those types keep ft_station_max_um (check.py R3-INTERNAL)
            core_internal_reach_um=_pos,
            # Explicit NS face-register geometry; per exact/unsplit type, default unchanged.
            face_flop_ns_dense_pins_per_um={"type": "number", "minimum": 0},
            # XR-MID-1 (S81-GEOM-OPUS 11-18) opt-in: VPW XR cohort mid-wire placement per type/base (s81_vpw_bank.tcl)
            vpw_xr_mid_types={"type": "object", "additionalProperties": {
                "type": "object", "additionalProperties": False, "properties": {
                    "min_um": {"type": "number", "minimum": 0}, "d_um": {"type": "number", "exclusiveMinimum": 0}}}},
            # BANK-AFF (OPUS-FIX-S81-LEAF-R10 11-22) opt-in: VPW bank-k FFs sited at bank u_b<k> per type/base
            vpw_bank_aff_types={"type": "array", "items": {"type": "string"}, "uniqueItems": True},
            face_flop_ns_types={"type": "object", "additionalProperties": {
                "type": "object", "additionalProperties": False, "properties": {
                    "row_stride": {"type": "integer", "minimum": 1, "maximum": 16},
                    "inset_rows": {"type": "integer", "minimum": 0, "maximum": 64}}}},
            # DIE-KV-34 10-29 opt-in: gen phys exports OT_CLAND_FIT_RESERVE=1 (landing_placement fits CLAND cells on
            # their reserved footprint); unset = unchanged kits
            cland_fit_reserve={"type": "boolean"},
            # FLOW-6 10-30 opt-in: gen phys exports OT_CLAND_FIT_RESERVE=resize (landing_placement fits CLAND cells on
            # the widest drive variant of their own family, the in-place GPL upsize; not the w/0.4 reserve of the
            # boolean above, which overfills ring bands); unset = unchanged kits; both keys set = gen error
            cland_fit_resize={"type": "boolean"},
            # FLOW-7 10-30 opt-in: gen phys exports DETAIL_PLACEMENT_ARGS=-use_diamond_legalizer (3_5 DPL). KV-022 SD
            # sdpg 3_4: the default negotiation legalizer stalled at 902 illegal cells after 2847 s around 12308 FIRM
            # landing cells (fragmented 5/9-site gaps, 92.9 % fixed); diamond legalised in 44 s; unset = unchanged kits
            # gen_phys._dpl_window_cap rounds up in um. Zero or false selects the whole outline.
            dpl_window_cap_um={"oneOf": [{"type": "number", "minimum": 0, "maximum": sys.float_info.max},
                                         {"const": False}]},
            dpl_legalizer={"enum": ["diamond"]},
            dpl_legalizer_types={"type": "array", "uniqueItems": True, "items": _name},
            # DIE-QC-66/PLAN 11-03: landing-band kits default to diamond DPL with a whole-kit window; named types opt out
            dpl_legalizer_off_types={"type": "array", "uniqueItems": True, "items": _name},
            # FLOW 10-30: only named types may move landing bands to avoid reset relay/collector sites.
            # Absent/empty preserves all existing bands; compose also accepts the unsplit base type name.
            cland_avoid_reset_types={"type": "array", "uniqueItems": True, "items": _name},
            # FLOW-11 10-30 opt-in (DIE-HEAD-43 (C)): named types (or their unsplit base name) export OT_CLAND_PINSLOT=1:
            # landing_placement fits each ring slot flop next to its own bus-bit pin; absent/empty = unchanged kits
            cland_pinslot_types={"type": "array", "uniqueItems": True, "items": _name},
            # AUTOBUILD-PIPE-4 10-31 (OWNER 12.27 b): pinslot is DEFAULT-ON for every kit; these types (or unsplit base
            # names) keep the legacy band-cursor fill (explicit plan choice)
            cland_pinslot_off_types={"type": "array", "uniqueItems": True, "items": _name},
            # DIE-KV-56 10-31: these types (or unsplit base names) keep the legacy no-fit CLAND footprint while
            # budgets.cland_fit_resize stays default-on for every other type (gen_phys._cland_fit_mode)
            cland_fit_resize_off_types={"type": "array", "uniqueItems": True, "items": _name},
            # DIE-KV-62/stations 11-02 opt-in: these types (or unsplit base names) export OT_CLAND_PINSLOT_DENSE=1 (y-column
            # pinslot rows pack the ring slot flops body to body); absent/empty = unchanged kits
            cland_pinslot_dense_types={"type": "array", "uniqueItems": True, "items": _name},
            # DIE-QC-97 11-09 (opt-in, absent = unchanged kits): OT_CLAND_STRIP_ROWS for the N/S-face ring_ff column
            # strip (landing_placement.tcl, clamped to what the band depth fits).  cland_strip_rows = plan-wide rows;
            # cland_strip_rows_types = {type or unsplit base name: rows}, which wins.  rows 1 packs every strip row
            # (100 % FIRM at the pin-facing band edge: sle_fw_v2 GRT-0116, 3 overflow edges in that top gcell row).
            cland_strip_rows={"type": "integer", "minimum": 1},
            cland_strip_rows_types={"type": "object", "additionalProperties": {"type": "integer", "minimum": 1}},
            # LAND-RING-2 11-12 (opt-in, absent = unchanged kits): OT_CLAND_STRIP_DENS, the target FIRM ring flops per um2
            # of the N/S-face ring_ff strip; landing_placement.tcl sets each ring's strip rows from its own density
            # (clamped to the band depth).  cland_strip_density = plan-wide; _types = {type or base: target}, which wins;
            # 0 opts a type out.  1.0 = the measured routable form (rows-1 strips are ~2.6 and jam GRT).
            cland_strip_density={"type": "number", "minimum": 0},
            cland_strip_density_types={"type": "object", "additionalProperties": {"type": "number", "minimum": 0}},
            # KIT-SYNTH-TARGET-1119 (opt-in, absent = the default recipe): ABC recipe of the kit synthesis,
            # physical/common_flow/abc_<name>.script (stock | kit); abc_recipe = plan-wide, abc_recipe_types = {type or base: name} wins;
            # abc_target_ps = the script's delay target (default 600).
            abc_recipe={"type": "string", "enum": ["stock", "kit"]},
            abc_recipe_types={"type": "object", "additionalProperties": {"type": "string", "enum": ["stock", "kit"]}},
            abc_target_ps={"type": "number", "minimum": 0},
            # QC-S28-VISFORM 11-12 (opt-in, absent = unchanged kits): face_flops.tcl E/W face pin-register band per type
            # or unsplit base: column pitch in sites (default 40 = 2.16 um) and the row stride s (column c takes rows (row + c) mod s = 0)
            face_flop_ew_types={"type": "object", "additionalProperties": {
                "type": "object", "additionalProperties": False, "properties": {
                    "cpitch_sites": {"type": "integer", "minimum": 1}, "row_stride": {"type": "integer", "minimum": 1},
                    # FACE-EW-INSET 11-22 (FABLE-FIX-KV-PV-SINKSPREAD): the band of that face starts this far inside the core edge
                    "inset_um": {"type": "object", "additionalProperties": False, "properties": {
                        "E": {"type": "number", "minimum": 0, "maximum": 200}, "W": {"type": "number", "minimum": 0, "maximum": 200}}}}}},
            # DIE-QC-97 11-10 opt-in (absent = unchanged plans): clock_landing_plan face-home re-sites these types' ring
            # bands that sit > 50 um from their own pin face or off their pin window (rehome_far_bands)
            cland_face_home_types={"type": "array", "uniqueItems": True, "items": _name},
            # CPL-QC-NK-OUT 11-11 opt-in (absent = unchanged kits): gen_phys exports OT_CORE_OUT_LAND=1 for these types,
            # so core_out_land.tcl lands each single-load hard-core output flop FIRM at its pin before GPL (DIE-HEAD-69
            # 11-05; QC NK clk->out ~885 ps leaves ~235 ps TT for the NK pin -> first stage hop).  Exact type names.
            core_out_land_types={"type": "array", "uniqueItems": True, "items": _name},
            # DIE-KV-64 11-03 opt-in: these types (or unsplit base names) tie their plan-declared hard-core ID straps
            # inside the type (bind.emit_type; one value on every instance, else a bind gap); absent/empty = unchanged
            id_straps_in_type_types={"type": "array", "uniqueItems": True, "items": _name})},
    },
}


# ------------------------------------------------------------------------------- structural validator (subset)
# Regional landing pins use the existing clock/reset infrastructure model,
# not functional R8 bus ports. Exact scalar endpoints and <=405um registered
# status hops are checked by landing_contract.py; default plans are unchanged.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_contract"] = {
    "type": "object", "properties": {
        "bands": {"type": "object", "additionalProperties": {"type": "object", "properties": {
            "pinslot_profile": {"type": "object", "additionalProperties": False,
                "required": ["inset_um", "guard_east_um", "guard_seats_um"],
                "properties": {
                    "inset_um": {"type": "array", "minItems": 3, "maxItems": 3, "items": {"type": "number"}},
                    "guard_east_um": {"type": "number"},
                    "reserve_guard_resize": {"type": "boolean"},
                    "actual_pin_y": {"type": "object", "additionalProperties": False,
                        "required": ["pins", "members"], "properties": {
                            "pins": {"type": "array", "minItems": 1,
                                "items": {"type": "array", "minItems": 3, "maxItems": 3,
                                    "items": {"oneOf": [{"type": "string"}, {"type": "number"}]}}},
                            "members": {"type": "array", "minItems": 1,
                                "items": {"type": "array", "minItems": 2, "maxItems": 2,
                                    "items": {"oneOf": [{"type": "string"}, {"type": "integer", "minimum": 0}]}}}
                        }},
                    "guard_seats_um": {"type": "object", "minProperties": 1,
                        "additionalProperties": {"type": "array", "minItems": 2, "maxItems": 2,
                                                 "items": {"type": "number"}}}
                }
            }
        }}}
    }
}
SCHEMA["properties"]["clock"]["properties"]["landing_network"] = {"type": "object"}
# TYPE-SAFE-1/-2 11-06: ft station hop lockup latch (gen_rtl.ft_hop_lockup; absent = off)
SCHEMA["properties"]["clock"]["properties"]["ft_hop_lockup"] = {
    "type": "object", "additionalProperties": False,
    "properties": {"all": {"type": "boolean"}, "except": {"type": "array", "items": {"type": "string"}},
                   "types": {"type": "array", "items": {"type": "string"}}, "note": {"type": "string"},
                   # HBM-VSN-XTAP 11-11: cross-tap hops get a full-cycle hop flop instead (ft_xtap.py; ft_hop_xtap)
                   "xtap_flop": {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": {
                       "type": "array", "items": {"type": "integer", "minimum": 0}}}},
                   # HBM-VSN-XTAP-2 11-11 form A' (DIE-HBM-100): per-hop latch tap and latch site (ft_hop_latch_tap /
                   # ft_hop_latch_frac; gen_phys -> clock_taps.tcl OT_HOP_LATCH_CAPTURE_TAP, face_flops.tcl
                   # OT_HOP_LATCH_FRAC_MAP).  Physical only: RTL, bind, latency and EQ unchanged.
                   "tap": {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": {
                       "type": "object", "propertyNames": {"pattern": "^[0-9]+$"},
                       "additionalProperties": {"enum": ["launch", "capture"]}}}},
                   "latch_frac": {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": {
                       "type": "object", "propertyNames": {"pattern": "^[0-9]+$"},
                       "additionalProperties": {"type": "number", "exclusiveMinimum": 0, "maximum": 1}}}},
                   # HBM-VSN-XTAP-2 11-12 (DIE-HBM-100, option B): per-hop latch list; a type listed here latches only
                   # the listed hops k -> k+1 (ft_hop_latched); absent type = every hop (TYPE-SAFE-1).  RTL / EQ visible.
                   "hops": {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": {
                       "type": "array", "items": {"type": "integer", "minimum": 0}}}}}}
# LATCH-FLOP (COORD 12-05, tools/die_plan/latch_flop.py): latch / half-cycle capture -> full-cycle flop at +1 cycle; absent = off
SCHEMA["properties"]["clock"]["properties"]["latch_flop"] = {
    "type": "object", "additionalProperties": False, "required": ["enable"],
    "properties": {"enable": {"type": "boolean"}, "note": {"type": "string"},
                   "ring_write_rise": {"type": "array", "items": {"type": "string"}},
                   "lk": {"type": "object", "additionalProperties": {"type": "array", "minItems": 1, "items": {"type": "string"}}},
                   "lk_ports": {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": {
                       "type": "array", "items": {"type": "string"}}}},
                   "hop_flop": {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": {
                       "type": "array", "items": {"type": "integer", "minimum": 0}}}},
                   "origin_sync": {"type": "object", "additionalProperties": {"type": "integer", "minimum": 1}}}}
# QC-EVENT-S25 11-11 (QC-NK-HOLD ap2 claude/qc-nk-hold-ap2-1111@fc999610864d, COORD 17:10 APPROVED): plan
# clock.core_input_lockup, read by bind.core_input_lockup / core_input_pipe and gen_phys.core_input_place (absent = off,
# byte-identical kits).  The code read the key; the schema rejected it (clock additionalProperties false).
# LOCKUP-STATION-1130 11-20 (station_rule.py derive / gen_phys.zl_lockup_spec): per type (exact name or 'prefix*') the
# kit_zl_lockup spec of its measured cross-tap zero-logic capture classes; absent = off, byte-identical kits.
_ZL_HOP = {"type": "object", "additionalProperties": False, "required": ["inst"], "properties": {
    "inst": {"type": "string"}, "ports": {"type": "array", "items": _name},
    "groups": {"type": "array", "items": {"type": "array", "items": _name}},
    "types": {"type": "array", "items": _name}, "allow_missing": {"type": "boolean"}}}
_ZL_REG = {"type": "object", "additionalProperties": False, "required": ["reg"], "properties": {
    "reg": {"type": "string"}, "module": _name, "allow_missing": {"type": "boolean"}}}
SCHEMA["properties"]["clock"]["properties"]["zl_lockup"] = {"type": "object", "additionalProperties": {
    "type": "object", "additionalProperties": False, "properties": {
        "guard": {"type": ["string", "null"]}, "note": {"type": "string"},
        "hops": {"type": "array", "items": _ZL_HOP}, "regs": {"type": "array", "items": _ZL_REG},
        "netlist": {"type": "array", "items": {"type": "string", "minLength": 3}},
        "leaf": {"type": "boolean"},
        # LOCKUP-STATION-R2 (FABLE-CLOSURE-1930 lever 2): auto = every zero-logic register hop of the type gets the netlist
        # latch (no measured kit needed), exclude = capture-name regexes left out (default: reset relays, SRAM wrappers);
        # same_tap = what the tap solve does with a latch whose launch and every capture share one tap (bypass only with auto or same_tap: bypass; default keep)
        "auto": {"type": "boolean"},
        "exclude": {"type": "array", "items": {"type": "string", "minLength": 1}},
        "same_tap": {"type": "string", "enum": ["bypass", "keep"]},
        "max_um": {"type": "number", "minimum": 0},
        # LOCKUP-STATION-R3: regexes (matched anywhere in the instance name) of lockup latches hung on their CAPTURE tap
        # (clock_taps.tcl OT_HOP_LATCH_CAPTURE_TAP; not parked on the launch leaf), e.g. internal_stations chains "u_fl_d10_u_t_1_0_n_y_sg1"
        "capture_tap": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 3, "pattern": "^[^\\s]+$"}},
        "ports": {"type": "array", "items": {"type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_]*$"}},
        "clk": {"type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_]*$"}}}}
# C-XTAP-HOLD 11-26 (COORD 09:22 ruling, kit_xtap_seam.py): per type (exact name or 'prefix*') the planned hard-seam hold
# elements on hard-core input pins fed by a neighbouring hard core on another core tap: form hb4 (n kept HB4 per bit on the
# capture-side net) or lockup (negative-level latch on a fabric tap); both 0 cycles.  absent = off, byte-identical kits.
_XS_PAIR = {"type": "object", "additionalProperties": False, "required": ["inst", "ports", "form"], "properties": {
    "inst": {"type": "string", "minLength": 1}, "ports": {"type": "array", "minItems": 1, "items": _name},
    "form": {"type": "string", "enum": ["hb4", "lockup"]}, "types": {"type": "array", "items": _name},
    "n": {"type": "integer", "minimum": 1, "maximum": 12}, "deficit_ps": {"type": "number"},
    "margin_ps": {"type": "number", "minimum": 0}, "delta_ps": {"type": "number"},
    "window_ps": {"type": "number", "minimum": 0},
    "clk": {"type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_]*$"}, "launch": {"type": "string"},
    "allow_missing": {"type": "boolean"}, "note": {"type": "string"}}}
SCHEMA["properties"]["clock"]["properties"]["xtap_seam_element"] = {"type": "object", "additionalProperties": {
    "type": "object", "additionalProperties": False, "required": ["pairs"], "properties": {
        "note": {"type": "string"}, "pairs": {"type": "array", "minItems": 1, "items": _XS_PAIR}}}}
# KV-SENDER-SKEW 11-24 (COORD ruling, landing_contract.fwd_export_spec): per type (exact name or 'prefix*') the forwarded
# clock export form; from = leaf hangs each export buffer on its ring's launch-flop leaf at POST_CTS (fwd_export_leaf.tcl),
# ports = the forwarded outputs covered (default all); absent / from = tap = the source-tap root form, byte-identical kits.
SCHEMA["properties"]["clock"]["properties"]["fwd_export"] = {"type": "object", "additionalProperties": {
    "type": "object", "additionalProperties": False, "properties": {
        "from": {"enum": ["tap", "leaf"]}, "match_insertion": {"const": True}, "note": {"type": "string"},
        "pad_ps": {"type": "number", "minimum": 0, "maximum": 400},
        "ports": {"type": "array", "items": {"type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_]*$"}}}}}
SCHEMA["properties"]["clock"]["properties"]["core_input_lockup"] = {
    "type": "object", "additionalProperties": False, "required": ["modules"],
    "properties": {"modules": {"type": "object", "minProperties": 1, "additionalProperties": {
                       "type": "array", "minItems": 1, "uniqueItems": True, "items": _name}},
                   "all": {"type": "boolean"}, "except": {"type": "array", "uniqueItems": True, "items": _name},
                   "types": {"type": "array", "uniqueItems": True, "items": _name},
                   "pipe": {"type": "integer", "minimum": 0, "maximum": 4},
                   "anchor_latch": {"type": "boolean"},   # C-LOCKUP-NET-UNREPAIRED: latch-only core_input_anchor (gen_phys.core_input_latch_anchor)
                   # C-NK-LOCKUP-HALF-CYCLE (bind.core_input_latch_dropped): true | [types] = no lockup latch on any listed port
                   "no_latch": {"type": ["boolean", "array"], "items": _name},
                   "pipe_except": {"type": "array", "uniqueItems": True, "items": _name},
                   # r541 latch_except (bind.core_input_latch: "<port>" = port-wide, "<port>[<bit>]" = one bit) and the explicit
                   # pad latch_except_hb4 (bind.core_input_latch_except_hb4): the code read the keys, the schema refused them
                   # (plan_gate_pre SCHEMA-UNKNOWN-KEY), so no plan row could use them.
                   "latch_except": {"type": "object", "additionalProperties": {
                       "type": "array", "uniqueItems": True, "items": _name}},
                   "latch_except_by_type": {"type": "object", "additionalProperties": {
                       "type": "object", "propertyNames": {"pattern": r"^[A-Za-z_][A-Za-z0-9_]*$"},
                       "additionalProperties": {
                           "type": "array", "uniqueItems": True, "items": {
                               "type": "string", "pattern": r"^[A-Za-z_][A-Za-z0-9_]*(?:\[[0-9]+\])?$"}}}},
                   "latch_except_hb4_by_type": {"type": "object", "additionalProperties": {
                       "type": "object", "propertyNames": {"pattern": r"^[A-Za-z_][A-Za-z0-9_]*$"},
                       "additionalProperties": {
                           "type": "object", "propertyNames": {"pattern": r"^[A-Za-z_][A-Za-z0-9_]*\[[0-9]+\]$"},
                           "additionalProperties": {"type": "integer", "minimum": 0, "maximum": 8}}}},
                   "latch_except_hb4": {"type": "object", "additionalProperties": {
                       "type": "object", "additionalProperties": {"type": "integer", "minimum": 1, "maximum": 8}}},
                   "note": {"type": "string"}}}
# KV-PVGEN 11-15: plan clock.core_link_pipe, read by bind.core_link_pipe (absent = off, byte-identical RTL): D register
# stages (ot_dp_dly u_pc_lp_*) on named input ports of bound leaves/cores of the listed types; cycles DECLARED in
# bind_core_input_pipe.json.
_LP_D = {"type": "integer", "minimum": 1, "maximum": 4}
_LP_RUN = {"type": "object", "additionalProperties": False, "required": ["D", "bits"], "properties": {
    "D": _LP_D, "bits": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "integer", "minimum": 0}}}}
SCHEMA["properties"]["clock"]["properties"]["core_link_pipe"] = {
    "type": "object", "additionalProperties": False, "anyOf": [{"required": ["modules"]}, {"required": ["sources"]}],
    "properties": {"modules": {"type": "object", "minProperties": 1, "additionalProperties": {
                       "type": "object", "minProperties": 1, "additionalProperties": {"anyOf": [
                           _LP_D, _LP_RUN, {"type": "array", "minItems": 1, "items": _LP_RUN}]}}},
                   "sources": {"type": "object", "minProperties": 1, "additionalProperties": {
                       "type": "object", "minProperties": 1, "additionalProperties": {"anyOf": [
                           _LP_D, _LP_RUN, {"type": "array", "minItems": 1, "items": _LP_RUN}]}}},
                   "all": {"type": "boolean"}, "except": {"type": "array", "uniqueItems": True, "items": _name},
                   "types": {"type": "array", "uniqueItems": True, "items": _name},
                   "keep": {"type": "boolean"},      # FAM-KV-IOPC-R4 11-22: emit the stages as ot_dp_dly_keep (no opt_merge into a twin flop)
                   "keep_types": {"type": "array", "items": {"type": "string"}, "uniqueItems": True},
                   "note": {"type": "string"}}}
# DIE-KV-61/pc 11-02 (COORD ruling): authoritative die clock cohort record (e.g. KV tree_kv58); clock.mesh stays as
# historical metadata when the cohort says mesh_status "historical".
SCHEMA["properties"]["clock"]["properties"]["cohort"] = {"type": "object", "required": ["id", "authority", "source"]}
# Existing PHY pad clocks have an explicit period/source and physical role.
# They are distinct from registered landing clocks and imply no CDC exception, unless an input pin opts in with
# "cdc": "synchronized" + "cdc_evidence" (COORD 10-31 ruling (3), pad_clock.cdc_sdc; default off).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["pad_clock"] = {
    "type": "object", "additionalProperties": False, "required": ["pins"], "properties": {
        "pins": {"type": "array", "minItems": 1, "items": {
            "type": "object", "additionalProperties": False,
            "required": ["name", "dir", "period_ps", "source", "layer", "xy_um"],
            "properties": {"name": _name, "dir": {"enum": ["in", "out"]},
                "period_ps": {"type": "number", "exclusiveMinimum": 0}, "source": _name,
                "layer": _name, "xy_um": _xy, "source_clock_port": _name, "clock_name": _name,
                "cdc": {"enum": ["synchronized"]}, "cdc_evidence": _name,
                "sink_pins": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                    "required": ["module", "pin"], "properties": {"module": _name, "pin": _name}}}}}}}}
# S81-COLGEN-1 11-14 (FABLE-TYPES-S81-COL C2): per-region replication of a reset / flush fan-out driver (reset_replicate.py)
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["reset_replicate"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False,
        "properties": {"driver": {"type": "string"}, "driver_re": {"type": "string"}, "region_re": {"type": "string"},
                       "grid_um": {"type": "number", "exclusiveMinimum": 0}, "optional": {"type": "boolean"}, "min_loads": {"type": "integer", "minimum": 0},
                       # FABLE-DIE-S81 11-16: private k-flop copy chain per region out of the driver's own depth (0 added cycles)
                       "copy_depth": {"type": "integer", "minimum": 1},
                       # KV-D23-REACH 11-18: the driver is a reset spine landing (ot_dp_rsync); copies only from the stages after the 2 sync flops
                       "form": {"enum": ["rsync", "kreg_branch"]},
                       # Opt-in kept asynchronous KREG copies, fed by declared transparent branches.
                       "expected_reset_input": {"type": "string"},
                       "branches": {"type": "array", "minItems": 1, "items": {
                           "type": "object", "additionalProperties": False, "required": ["name", "parent"],
                           "properties": {"name": {"type": "string"}, "parent": {"type": "string"}}}},
                       "local_drivers": {"type": "array", "minItems": 1, "items": {
                           "type": "object", "additionalProperties": False, "required": ["name", "branch"],
                           "properties": {"name": {"type": "string"}, "branch": {"type": "string"}}}},
                       "replicas": {"type": "array", "minItems": 1, "items": {
                           "type": "object", "additionalProperties": False,
                           "required": ["name", "old_driver", "branch", "sinks"],
                           "properties": {"name": {"type": "string"}, "old_driver": {"type": "string"},
                                          "branch": {"type": "string"}, "sinks": {"type": "array", "minItems": 1, "items": {
                                              "type": "object", "additionalProperties": False, "required": ["inst", "module"],
                                              "properties": {"inst": {"type": "string"}, "module": {"type": "string"}}}}}}},
                       # FABLE-FIX-KV-PV 11-20: rsync copies as synchronous shift relays (no spine on their clear pins)
                       "tail_clear": {"enum": ["async", "sync", "sync_output"]},
                       "lockup_regions": {"type": "boolean"}}}}
# S81-COLGEN-3 11-17 (S81-TYPES-R3 col relay chains over hard macros, hops > 405 um): per-type relay depth rows read by
# bind.relay_depth_map: D (1..4) extra relay-named register stages (u_y_xd_*) after the named source leaf's output port, declared
# in bind_core_input_pipe.json.  Written by relay_depth.py from the bound module + plan geometry.
# FIX-KV-PV-MESOFIFO 11-23 (kit_dly_ram.py): landing-pad trunks of the type held in SRAM rings at GEN; absent = unchanged kits
# KV-IDSTRAP 11-30 (rows_kv_idfalse.py): hard-core input pins whose bound driver cone const_id_legs.py proved constant;
# gen_phys writes set_false_path -through on exactly these pins (sdc_lint accepts no other form)
# leaf_output_via.py 12-26 (opt-in): one output bit of a leaf takes a detour through another leaf of the type before its readers
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["leaf_output_via"] = {
    "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False, "required": ["leaf", "pin", "via", "in", "out"],
                                              "properties": {k: {"type": "string", "minLength": 1} for k in ("leaf", "pin", "via", "in", "out")}}}
# leaf_input_copies.py 12-26 (opt-in): kept copies of the in-boundary register of a leaf input bit with a wide fan-out
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["leaf_input_copies"] = {
    "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False, "required": ["leaf", "pin", "in", "copies"],
                                              "properties": {"leaf": {"type": "string", "minLength": 1}, "pin": {"type": "string", "pattern": r"^[A-Za-z_]\w*\[[0-9]+\]$"},
                                                             "in": {"type": "string", "minLength": 1}, "copies": {"type": "integer", "minimum": 2, "maximum": 1024}}}}
# leaf_reset_from.py 12-26 (opt-in): a hard core reset pin driven by a reset output of another leaf of the type
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["leaf_reset_from"] = {
    "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False, "required": ["load", "pin", "source", "port"],
                                              "properties": {k: {"type": "string", "minLength": 1} for k in ("load", "pin", "source", "port")}}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["const_false_path"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["inst", "port", "width"],
        "properties": {"inst": {"type": "string", "pattern": "^u_[A-Za-z0-9_]+$"},
                       "port": {"type": "string", "pattern": "^[A-Za-z0-9_]+$"}, "width": {"type": "integer", "minimum": 1}}}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["pad_ram"] = {
    "type": "object", "additionalProperties": False, "properties": {
        "min_d": {"type": "integer", "minimum": 4}, "min_flops": {"type": "integer", "minimum": 1},
        "hop_um": {"type": "number", "exclusiveMinimum": 0}, "clear_um": {"type": "number", "minimum": 0},
        "edge_um": {"type": "number", "minimum": 0}, "grid_um": {"type": "number", "exclusiveMinimum": 0},
        "max_macros": {"type": "integer", "minimum": 0}, "max_resid": {"type": "integer", "minimum": 0},
        "wide_min_d": {"type": "integer", "minimum": 0},  # KV-PV-CAP 11-23: multi-bit delay lines D >= this too (0 = off)
        "keepout_um": {"type": "array", "items": {"type": "array", "minItems": 4, "maxItems": 4,
                                                  "items": {"type": "number"}}}}}
# KV-PV-CAP 11-23 (kit_dly_ap.py): ot_dp_dly delay lines of the type stored at alternating polarity at GEN (no inverter between
# stages on QN-only flops); true = defaults (min_d 2); absent = unchanged kits
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["dly_alt_pol"] = {
    "oneOf": [{"type": "boolean"}, {"type": "object", "additionalProperties": False,
                                     "properties": {"min_d": {"type": "integer", "minimum": 2}}}]}
# AUTOLOOP MCP (rows_autoloop_lane.py scope mcp:): multicycle access between EXISTING registers (form A); gen_phys writes
# set_multicycle_path setup c / hold c-1 into constraint.sdc through tools/diecomp/constructs/emit.py; absent = unchanged
_MCP_GLOBS = {"type": "array", "minItems": 1, "items": {"type": "string", "pattern": r"^[A-Za-z0-9_.$*]+(/[A-Za-z0-9_.$*]+)?$"}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["mcp"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["name", "c", "from", "to"],
        "properties": {"name": {"type": "string", "minLength": 1}, "c": {"type": "integer", "minimum": 2, "maximum": 16},
                       # LANDING-MCP 12-06: hold multiplier of a landing ring -> read pair (D - 1; emit.mcp_path_lines); absent = c - 1
                       "hold": {"type": "integer", "minimum": 1, "maximum": 16}, "note": {"type": "string"},
                       "from": _MCP_GLOBS, "to": _MCP_GLOBS}}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["relay_depth"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["inst", "D"],
        "properties": {"inst": {"type": "string", "minLength": 1}, "port": {"type": "string"},
                       "side": {"enum": ["source", "sink"]},     # sink = a direct core-to-core wire (no relay on it)
                       "bits": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "integer", "minimum": 0}},
                       # RESET-RELAY-GEN-1530 11-21 (COORD): up to 16 (a reset release leg; rst_n held >= 64 clocks)
                       # KV-PVALIGN 12-06 (OWNER): up to 128.  The PV receiver alignment pads of the bound KV die need 74 (V, intra
                       # partition vport -> bank halfword) and 115 (E, ASTK response -> bank) single-edge stages on one sink bit group;
                       # bind emits one ot_dp_dly D=1 per stage, so this cap is the only gate (largest need plus margin).
                       "D": {"type": "integer", "minimum": 1, "maximum": 128}, "path_um": {"type": "number"},
                       "stages_existing": {"type": "integer", "minimum": 0}, "note": {"type": "string"},
                       # wire_pipe core-pin ingress rows (KV-PCIN 11-29): the face bus whose leg the row stages
                       "ingress_bus": {"type": "string"},
                       # RESET-RELAY-GEN-R2 11-21 (FABLE-CLOSURE-1930 lever 2): a negative-level lockup latch (ot_dp_lk) after
                       # every stage of this row: a same-edge stage pair across clock taps is a zero-logic hold pair
                       "lockup": {"type": "boolean"},
                       # LOCKUP-NEGEDGE 11-22 (bind.relay_depth_lockup_cycles): the latch feeds a FALLING-edge captured core input
                       # = +1 cycle, declared with D in bind_core_input_pipe.json
                       "lockup_cycles": {"type": "integer", "minimum": 0, "maximum": 1}}}}
# RESET-RELAY-GEN-R2 11-21 (COORD, OPUS-FIX-S81-BKSEL-R4): reset stages on the reset pins of a hard core NESTED below a bound
# instance (u_core.u_sel.g_q[0].u_q): the bound text has no call to stage, so these are NOT relay_depth rows (bind would
# refuse them); rows {inst (path below the bound module), ports, D, path_um, src, pins}; sites are relay_sites keys.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["reset_pin_relay"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["inst", "D"],
        "properties": {"inst": {"type": "string", "minLength": 1},
                       "ports": {"type": "array", "items": {"type": "string"}},
                       "D": {"type": "integer", "minimum": 1, "maximum": 16}, "path_um": {"type": "number"},
                       "hop_um": {"type": "number"}, "src": {"type": "string"}, "note": {"type": "string"},
                       "lockup": {"type": "boolean"}}}}
# RESET-RELAY-GEN-1530 11-21 (COORD): register duplication of a relay flop whose sinks no one site reaches
# (reset_leg_plan.py k_cover clusters; kit_istations RELAY_SPLIT_TCL; 0 cycles).  Copies are named <flop>__rs<n> and are
# seated by relay_sites; rows run in order, so a row may list copies of an earlier row as sinks.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["relay_split"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["flop", "clones"],
        "properties": {"flop": {"type": "string", "minLength": 1}, "note": {"type": "string"},
                       # S81-CLASSCOPY 11-24: dissolve the synthesis fan-out BUF tree of the flop before the split (see RELAY_SPLIT_TCL)
                       "unbuffer": {"type": "boolean"}, "absent_ok": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 1}},
                       "clones": {"type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False,
                           "required": ["name", "sinks"], "properties": {
                               "name": {"type": "string", "pattern": "__rs[0-9]+$"},
                               "sinks": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 1}}}}}}}}
# S81-RLYBR-1 11-19 (COORD family class, relay_branch.py): per-branch copies of a relay whose sinks fit no common reach box
# (bind.py, 0 added stages per copy; far branches also carry relay_depth sink rows)
# flush max / hold min: the two rows sit in two dies' plans, so the schema alone keeps the KV hold longer than the ROM release
# KV-ROM pair link 12-25 (pair_cdc.py): cells of the forwarded epoch / reset pads, clock + reset receiver; absent = byte-identical
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["pair_cdc"] = {
    "type": "object", "additionalProperties": False, "required": ["elastic_depth"], "properties": {
        "note": {"type": "string"}, "elastic_depth": {"enum": [16, 32, 64]},
        "cells": {"type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False, "required": ["inst", "cell"],
            "properties": {"inst": {"type": "string", "minLength": 1}, "note": {"type": "string"},
                           "cell": {"enum": ["ot_pair_strobe_tx", "ot_pair_strobe_rx", "ot_pair_rst_rx"]}}}},
        "ckrst": {"type": "object", "additionalProperties": False, "required": ["inst"],
                  "properties": {"inst": {"type": "string", "minLength": 1}, "flush": {"type": "integer", "minimum": 64, "maximum": 512}, "note": {"type": "string"}}},
        "boot_hold": {"type": "object", "additionalProperties": False, "required": ["inst", "link", "rst_n", "rom_rst_n"],
                      "properties": {**{k: {"type": "string", "minLength": 1} for k in ("inst", "link", "rst_n", "rom_rst_n", "note")},
                                     "hold": {"type": "integer", "minimum": 2048}}},
        "rom_out": {"type": "object", "additionalProperties": False, "required": ["inst", "rom_rst_n", "fwd_epoch", "fwd_lrst_n"],
                    "properties": {**{k: {"type": "string", "minLength": 1} for k in ("inst", "rom_rst_n", "fwd_epoch", "fwd_lrst_n", "ck", "note")},
                                   "flush": {"type": "integer", "minimum": 64, "maximum": 1023}, "stages": {"type": "integer", "minimum": 4, "maximum": 32}}},
        "start_out": {"type": "object", "additionalProperties": False, "required": ["inst", "face"],
                      "properties": {k: {"type": "string", "minLength": 1} for k in ("inst", "face", "note")}}}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["relay_branch"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["inst", "copies"],
        "properties": {"inst": {"type": "string", "minLength": 1}, "optional": {"type": "boolean"}, "note": {"type": "string"},
                       # LANDING-DEST-1: the row names direct readers of a lane pad (relay_branch.apply)
                       "direct": {"type": "boolean"},
                       "copies": {"type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False,
                           "required": ["name", "sinks"], "properties": {
                               "name": {"type": "string", "minLength": 1},
                               "sinks": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 1}},
                               "D": {"type": "integer", "minimum": 0, "maximum": 4},
                               "span_um": {"type": "number"}, "path_um": {"type": "number"}}}}}}}
# Opt-in: realize the already priced internal stations in logical and physical source alike.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["realize_internal_stations"] = {"type": "boolean"}
# GEOM-STATION-IN-CORE exceptions (12-24, plan_gate_pre.check_geom): the only way a registered station / relay / flop site may lie inside a hard core's box
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["station_in_core_exceptions"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["site", "core", "reason"],
                               "properties": {"site": {"type": "string", "minLength": 1}, "core": {"type": "string", "minLength": 1},
                                              "reason": {"type": "string", "minLength": 1}}}}
# PLACE-REGION ("region before cycle", FABLE-CLOSURE-STRATEGY lever 5, 11-19; absent = unchanged kit): one placement region per
# named logic cone of the type, sized for a target utilisation (place_regions.tcl).  centre_um or near_re (centroid of the
# matching instances) sites it; with neither it sits at the cone's own macros, else the core centre.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["place_regions"] = {
    "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False, "required": ["name"],
    "properties": {"name": {"type": "string", "pattern": "^[A-Za-z][A-Za-z0-9_]*$"}, "inst_re": {"type": "string", "minLength": 1},
                   "util": {"type": "number", "minimum": 0.1, "maximum": 0.9},
                   "centre_um": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number"}},
                   "near_re": {"type": "string", "minLength": 1}, "note": {"type": "string"},
                   # PLACE-GROUP (FABLE-FIX-CONE-SCATTER 11-22): fence (default, kept through DPL) | soft (GPL only, released before DPL);
                   # box_um explicit box, radius_um box of side 2r around the centre (both grow to fit the cells at util)
                   "kind": {"enum": ["fence", "soft", "fixed"]},
                   "box_um": {"type": "array", "minItems": 4, "maxItems": 4, "items": {"type": "number"}},
                   "radius_um": {"type": "number", "exclusiveMinimum": 0},
                   # cone auto (default: both-way cone, joined under 0.5 coverage, DROP when > 8 x members) | between (only the cells on
                   # member -> member paths join, always; LOCAL-CONE-SCATTER counters / decode cones)
                   "cone": {"enum": ["auto", "between", "exact"]}}}}
# PLACE-BLOCKAGE (CLOSURE-SVC-LO 12-23; absent = unchanged kit): partial placement blockages (max density cap) that exist during global
# placement only; gen_phys.install_place_blockages writes the pre / dpre hooks (the blockage is destroyed before detail place).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["place_blockages"] = {
    "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False,
    "required": ["rect_um", "max_density_pct", "until"],
    "properties": {"rect_um": {"type": "array", "minItems": 4, "maxItems": 4, "items": {"type": "number"}},
                   "max_density_pct": {"type": "number", "exclusiveMinimum": 0, "maximum": 100},
                   "until": {"enum": ["global"]}, "note": {"type": "string"}}}}
# BUS-SPREAD (SVC-HI 12-28; absent = unchanged kit): [from_lo_um, from_hi_um, to_lo_um, to_hi_um] rows; repeaters found in the from
# column are spread over the to band before detail placement (tools/die_plan/bus_spread.tcl, gen_phys.install_bus_spread).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["bus_repeater_spread"] = {
    "type": "array", "minItems": 1, "items": {"type": "array", "minItems": 4, "maxItems": 4, "items": {"type": "number", "minimum": 0}}}
# CLOSED-STRIPS (S81-LEAF 12-25; absent = unchanged kit): gaps that stay empty: hard placement blockage + routing obstructions on the signal layers, supply metal
# allowed (closed_strips.py / .tcl).  top_layer = closed up to this layer, wires above may cross; always named.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["closed_strips"] = {
    "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False, "required": ["name", "rect_um", "top_layer"],
    "properties": {"name": {"type": "string", "pattern": "^[A-Za-z0-9_.-]+$"},
                   "rect_um": {"type": "array", "minItems": 4, "maxItems": 4, "items": {"type": "number", "minimum": 0}},
                   "top_layer": {"enum": ["M%d" % i for i in range(2, 12)]}, "reason": {"type": "string"}, "note": {"type": "string"}}}}
# GPL-ROUTABILITY (12-23; absent = the run-wide setting): per-type GPL_ROUTABILITY_DRIVEN, overrides --gpl-plain / OT_GPL_PLAIN_OPTIN.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["gpl_routability"] = {"enum": ["on", "off"]}
# REPAIR-MODE (12-23; absent = unchanged kit, 'none' = same): 'stage1' = gen_phys.install_repair_mode skips repair_design in 3_4 and the 5_1 incremental
# repair (SKIP_INCREMENTAL_REPAIR=1); the kit is NOT TIMING-READY (marker NOT_TIMING_READY).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["repair_mode"] = {"enum": ["none", "stage1"]}
# REG-CHAIN-EVEN (12-25; absent = unchanged kit, {} = on with the defaults): gen_phys.install_reg_chain_even spreads pure register chains evenly after global placement
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["reg_chain_even"] = {
    "type": "object", "additionalProperties": False, "properties": {
        "hop_um": {"type": "number", "exclusiveMinimum": 0}, "bad_um": {"type": "number", "exclusiveMinimum": 0},
        "fill": {"type": "number", "exclusiveMinimum": 0, "maximum": 1}, "report_only": {"type": "boolean"}}}
# IDSTRAP-HALO (12-24): keep-out (um) of an ID/count strap pin site around every hard core; absent = 0 (only a site inside a core moves); 8.64 = the kits bound with 1ad7d3b81c
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["idstrap_halo_um"] = {"type": "number", "minimum": 0}
# IDSTRAP-INCORE (12-24): "keep" = ID/count strap pin sites inside a core stay where the plan puts them (counted dbs built so); needs idstrap_incore_reason; absent / "move" = they move out
# ROWLESS (12-24; absent = off): blockage over row-less area before global placement (gen_phys.install_rowless_block)
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["rowless_block"] = {
    "type": "object", "additionalProperties": False,
    "properties": {"minw_um": {"type": "number", "exclusiveMinimum": 0}, "maxn": {"type": "integer", "minimum": 1}, "fixed": {"type": "boolean"}}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["idstrap_incore"] = {"enum": ["keep", "move"]}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["idstrap_incore_reason"] = {"type": "string", "minLength": 1}
# Fixed seats name exact native members and their reviewed reservations.
_place_region = SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["place_regions"]["items"]
_place_region["properties"]["fixed_sites"] = {"type": "array", "minItems": 1, "items": {
    "type": "object", "additionalProperties": False, "required": ["instance", "master", "reserve_rect_um"],
    "properties": {
        "instance": {"type": "string", "minLength": 1},
        "master": {"type": "string", "minLength": 1},
        "reserve_rect_um": _place_region["properties"]["box_um"],
    },
}}
_place_region["if"] = {"required": ["kind"], "properties": {"kind": {"const": "fixed"}}}
_place_region["then"] = {"required": ["box_um", "fixed_sites"], "not": {"anyOf": [
    {"required": [key]} for key in ("inst_re", "util", "near_re", "centre_um", "radius_um", "cone")
]}}
_place_region["else"] = {"required": ["inst_re"], "not": {"required": ["fixed_sites"]}}
# PLAN-LEAF-PARAMS (S81-WREG-PARAM 11-24; bind.plan_leaf_params): per-instance RTL parameters on the leaves of one master inside
# every partition of this type (e.g. S81 ot_s81sl_vpw WREG 1 instead of the shared-file define OT_S81SL_VP_WREG); absent = as built.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["leaf_params"] = {
    "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False, "required": ["module", "params"],
    "properties": {"module": _name, "local_re": {"type": "string", "minLength": 1}, "note": {"type": "string"},
                   "params": {"type": "object", "minProperties": 1, "propertyNames": {"pattern": "^[A-Za-z_][A-Za-z0-9_]*$"},
                              "additionalProperties": {"type": ["integer", "string"]}}}}}
# UNIFY-TOOLS-0300 11-20 (FABLE-SUPERSET-0415 section 10, U5): a SUPERSET type carries the union pin set of its class.
# true / object (e.g. {"class": "slw_fe"}) = on; gen_phys.superset_spare_pins pins the ends no die port binds.  Each
# instance then names its unbound ends in partitions[].spare_ends (a spare input is tied 0 at the parent, a spare output
# is open); an unbound end that is not declared stays a G0 error, as on every other type.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["superset"] = {"type": ["boolean", "object"]}
SCHEMA["properties"]["partitions"]["items"]["properties"]["spare_ends"] = {
    "type": "array", "uniqueItems": True, "items": _name}
# TYPE-SAFE-2 11-06: gen-time ft station spread opt-out (ft_spread.py; absent = on)
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["ft_spread"] = {"type": "boolean"}
# LEAF-FTSTRIP 12-05: ft register banks in a core-free perimeter band (ft_band.py); absent = off
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["ft_band"] = {
    "type": "object", "additionalProperties": False,
    "properties": {"width_um": {"type": "number", "exclusiveMinimum": 0}, "sides": {"type": "string", "pattern": "^[WSEN]+$"},
                   "slots": {"type": ["array", "null"], "items": {"type": "string"}}, "reach_um": {"type": "number", "exclusiveMinimum": 0}}}
# FT-HOP-M2-WIRE 11-12 (GEN-CLASS-1): per-type repeater pitch of the ft-station hop nets (gen_phys FT_HOP_MAXWIRE_UM; 0 = off)
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["ft_hop_maxwire_um"] = {"type": "number", "minimum": 0}
# QC-R3-PHYSB-F 11-30: per-type ORFS MACRO_ROWS_HALO_X/Y (gen_phys.macro_rows_halo_cfg); absent = platform 2 2
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["macro_rows_halo_um"] = {
    "type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number", "minimum": 0}}
# QC-R3-PHYSB-F 11-30: seated buffer chains port <-> macro pin along the strip beside a wrapper's macro
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["macro_port_chain"] = {
    "type": "object", "additionalProperties": False, "required": ["cell", "port_cell", "pitch_um"],
    "properties": {"cell": {"type": "string", "pattern": "^BUFx[0-9A-Za-z_]+$"},
                   "port_cell": {"type": "string", "pattern": "^BUFx[0-9A-Za-z_]+$"},
                   "pitch_um": {"type": "number", "minimum": 20, "maximum": 400}}}
# Explicit source-synchronous data pads retain declared budgets on their actual PHY clock.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["pad_clock"]["properties"]["pins"]["items"]["properties"]["data_inputs"] = {
    "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False,
        "required": ["port", "max_ps", "min_ps", "evidence"], "properties": {
            "port": _name, "max_ps": {"type": "number"}, "min_ps": {"type": "number"}, "evidence": _name,
            # DIE-HEAD-74 11-06: optional same-edge eye capture (capture tree near one pad period).
            "capture": {"enum": ["same_edge"]}, "eye_hold_extra_ps": {"type": "number", "exclusiveMinimum": 0}}}}
# S81 RCK2-1109 (COORD loopgap-155x-1109, opt-in): second entries of an input pad clock, each a plan-placed trunk
# (stations_um, one cell per station, hops <= 405 um) to an entry driver whose net carries the sinks in region_um plus
# the listed macro sink_pins (pad_clock.check_entries, pad_clock_entry.tcl PRE_CTS).  Absent = kit unchanged.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["pad_clock"]["properties"]["pins"]["items"]["properties"]["entries"] = {
    "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False,
        "required": ["name", "xy_um", "stations_um", "cell", "region_um", "sink_pins", "evidence"], "properties": {
            "name": _name, "xy_um": _xy, "stations_um": {"type": "array", "items": _xy}, "cell": _name,
            "region_um": {"type": "array", "minItems": 1, "items": {"type": "array", "minItems": 4, "maxItems": 4,
                                                                      "items": {"type": "number"}}},
            "sink_pins": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                          "required": ["module", "pin"], "properties": {"module": _name, "pin": _name}}},
            "evidence": _name,
            # PLAN-READERS-1 11-14 (pad_clock.ENTRY_OPT): the entry's macro pins are clocked at least this long before the
            # earliest register clock pin, no delaybuf chain (u_chn >= 175 ps); rck_early.txt, report only at the post-CTS gate
            "min_early_ps": {"type": "number", "minimum": 0}}}}
# FABLE-FIX-S81-SERDES 11-18 (opt-in): matched-leg star trunk of an input pad clock, planned on the placed sinks at PRE_CTS
# (pad_clock.star, rck_star.tcl / rck_star.py).  Absent = kit unchanged.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["pad_clock"]["properties"]["pins"]["items"]["properties"]["star"] = {
    "type": "object", "required": ["evidence"], "additionalProperties": False,
    "properties": {"evidence": {"type": "string", "minLength": 1}, "max_sinks": {"type": "integer", "minimum": 16, "maximum": 4000},
                   "max_extent_um": {"type": "number", "minimum": 20, "maximum": 1000},
                   "hop_um": {"type": "number", "minimum": 20, "maximum": 405}, "cell": {"type": "string", "minLength": 1},
                   "sub_hubs": {"type": "integer", "minimum": 0, "maximum": 64}, "hub_at_pad": {"type": "boolean"}}}
# FABLE-FIX-S81-SERDES 11-18 (opt-in): die-level trunk of an input pad clock to a pin moved into the type (pad_clock.die_trunks:
# type frame, hops <= 405 um; host die | type).  Validated only; no reader yet, kit unchanged.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["pad_clock"]["properties"]["pins"]["items"]["properties"]["die_trunk"] = {
    "type": "object", "required": ["from_xy_um", "stations_um", "layer", "host", "evidence"], "additionalProperties": False,
    "properties": {"from_xy_um": {"type": "array", "items": {"type": "number"}, "minItems": 2, "maxItems": 2},
                   "stations_um": {"type": "array", "items": {"type": "array", "items": {"type": "number"}, "minItems": 2, "maxItems": 2}},
                   "layer": {"type": "string", "minLength": 1}, "host": {"enum": ["die", "type"]},
                   "cell": {"type": "string", "minLength": 1}, "evidence": {"type": "string", "minLength": 1}}}
# S81 LEAF-CLKENTRY-1109 (opt-in): core-clock REGIONAL entries of a tapped type.  Each is the RCK2 trunk form sourced at
# an existing die-spine tap port (tap: clk / clk_t<k>): stations_um (one cell per station, hops <= 405 um) to an entry
# driver at xy_um whose net takes the std-cell sinks inside region_um that the nearest-tap split left on any tap port of
# take_taps (pad_clock.tap_entries, pad_clock_entry.tcl PRE_CTS).  Ports, RTL, SDC, reset tree and die top unchanged;
# absent = kit unchanged.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_entries"] = {
    "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False,
        "required": ["name", "tap", "take_taps", "xy_um", "stations_um", "cell", "region_um", "evidence"], "properties": {
            "name": _name, "tap": _name, "take_taps": {"type": "array", "minItems": 1, "items": _name},
            "xy_um": _xy, "stations_um": {"type": "array", "items": _xy}, "cell": _name,
            "region_um": {"type": "array", "minItems": 1, "items": {"type": "array", "minItems": 4, "maxItems": 4,
                                                                      "items": {"type": "number"}}},
            "evidence": _name}}}
# Output pad data uses the real exported PHY clock, retaining explicit budgets.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["pad_clock"]["properties"]["pins"]["items"]["properties"]["data_outputs"] = {
    "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False,
        "required": ["port", "max_ps", "min_ps", "evidence"], "properties": {
            "port": _name, "max_ps": {"type": "number"}, "min_ps": {"type": "number"}, "evidence": _name}}}
# HEAD-CROSSING-1119 11-19 (COORD): EXPORT INSERTION of an output pad clock (pma_tck): the declared delay from the type's
# source clock port (source_clock_port) to the pad pin, per corner, so the forwarded clock's insertion is a plan number in the
# die clock budget and not only a post.  basis says where the number comes from; measured true = a routed kit value.  Data
# only (pad_clock.export_insertion reads it; written to the pad_clock.json sidecar); absent = byte-identical SDC and kit.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["pad_clock"]["properties"]["pins"]["items"]["properties"]["export_insertion_ps"] = {
    "type": "object", "additionalProperties": False, "required": ["TT", "FF", "basis"], "properties": {
        "TT": {"type": "number", "minimum": 0}, "FF": {"type": "number", "minimum": 0},
        "basis": {"type": "string", "minLength": 1}, "measured": {"type": "boolean"}}}
# FLOW-GEN-2 CTS-0114 (DIE-HEAD-14/15): a forwarded clock output leaves through ONE dedicated buffer at its source tap
# (landing_contract.export_tcl "fwd_buffer", the DEFAULT since AUTOBUILD-PIPE-3 10-31), not tied onto the clk root net;
# explicit "tie" = legacy text (TritonCTS CTS-0114 on any kit with the generated export clock).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_export_form"] = {
    "enum": ["tie", "fwd_buffer"]}
# FLOW-GEN-2 (DIE-HEAD-14 OT_CLOCK_FAMILY, opt-in): tap_balance.tcl follows a hard-core input with only combinational
# Liberty arcs (island ft clock pass-through, e.g. ft_ck0_i) to its outputs instead of measuring it as a clock sink.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_passthrough"] = {
    "type": "boolean"}
# DH59-TILE 11-03, both opt-in: OT_TAP_CORE_ETAP as a plan form (tap_balance.tcl early-source core re-hang, was C9-only) and
# the placement-basis FF hold repair before the first GRT (pregrt_ff_hold.py).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_core_etap"] = {"type": "boolean"}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["pregrt_ff_hold"] = {"type": "boolean"}
# S81-COL-CLK-1116 (Spec 0, both opt-in): tap_core_src "tree" (with tap_core_etap) exports OT_TAP_CORE_SRC = tree; core_pin_lead_ps
# declares a physical clock-pin arrival lead per hard-core module/pin (ROM clock pins), applied to the core_latency rows.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_core_src"] = {"enum": ["tree"]}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["core_pin_lead_ps"] = {
    "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False, "required": ["module_re", "pin", "lead_ps"],
    "properties": {"module_re": {"type": "string", "minLength": 1}, "pin": {"type": "string", "minLength": 1},
                   # USKEW-1 11-18: inst_re (optional) = only these instances; lead_ps < 0 = a declared capture LAG (useful skew)
                   "inst_re": {"type": "string", "minLength": 1},
                   "lead_ps": {"type": "number", "minimum": -300, "maximum": 1000, "not": {"const": 0}}}}}
# FABLE-FIX-S81-COLTAP 11-16 (default absent = byte-identical): clock.core_tap_lead_ps L = the in-type run every EARLY core tap of the
# type is given between its port clk_c<k> and the core clock pin: the spine delivers the tap L ps earlier (core_tap_early_ps + L, FF
# FF_TT_INSERTION_RATIO x L) and the kit's tap_balance pads the pin back to the type target.  Without it an override type (450) prices
# early = insertion - 450 (COORD r104), i.e. zero run: the port-to-pin wire and any view latency above the declared insertion land the
# core late with nothing to trim (col_h9_r2: element halves declared 465.39, view 533 / 553 -> effective 520 / 542 against 450).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["core_tap_lead_ps"] = {
    "type": "number", "minimum": 0, "maximum": 450}
# S81-SEAM-RST-1115 (default off): the last reset stage of an async clear takes the clock tap of its sinks (tap_reset_affinity.tcl).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_reset_affinity"] = {"type": "boolean"}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_reset_span_guard"] = {"type": "boolean"}
# QC-COLL RST-COTAP 11-22 (default off): every async sink of a last reset stage gets a copy of that stage on its own clock tap
# (tap_reset_split.tcl, after tap_reset_affinity.tcl; true also turns the affinity pass on).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_reset_split"] = {"type": "boolean"}
# TOOL-RESET T2 11-28 (opt-in): placement-driven reset tree synthesiser (rst_tree.tcl, PRE_CTS): each wide async reset source
# is re-clustered by THIS placement into local copies of the same stage (same depth, LEC duplicate registers), launch stages too.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["rst_tree"] = {
    "oneOf": [{"type": "boolean"},
              {"type": "object", "additionalProperties": False,
               "properties": {"fanout": {"type": "integer", "minimum": 2}, "radius_um": {"type": "number", "exclusiveMinimum": 0},
                              "min_span_um": {"type": "number", "minimum": 0}, "reach_um": {"type": "number", "exclusiveMinimum": 0},
                              "launch_depth": {"type": "integer", "minimum": 0}, "rounds": {"type": "integer", "minimum": 1}, "repair_wire_um": {"type": "number", "exclusiveMinimum": 0},
                              "launch_fanout": {"type": "integer", "minimum": 2}, "reseat_um": {"type": "number", "minimum": 0}, "leg_tap": {"type": "boolean"}}}]}
# QC-COLL RST-LAUNCH 11-23 (opt-in, with tap_reset_split): every moved/copied last reset stage also gets its launching
# synchroniser stage(s) on its own tap (tap_reset_split.tcl, OT_TAP_RESET_SPLIT_LAUNCH): no zero-logic tap-to-tap shift.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_reset_split_launch"] = {"type": "boolean"}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_reset_split_sync_keep"] = {"type": "integer", "minimum": 2}
# The async ownership tree can require more than four cotap passes. The setting applies only to launch mode.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_reset_split_rounds"] = {
    "type": "integer", "minimum": 1}
# LEP-RSPLIT-CAP-1 (HEAD-R18 11-23, opt-in, with tap_reset_split): a reset source / launcher is put on at most this many taps
# (its own + per-tap copies); beyond it the source is left as the affinity pass placed it (tap_reset_split.tcl
# OT_TAP_RESET_SPLIT_MAX_TAPS).  Absent = no cap (unchanged).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_reset_split_max_taps"] = {
    "type": "integer", "minimum": 2}
# LEP-RSPLIT-REPAIR-1 (HEAD-EAST-REPLAN 11-24, opt-in, with tap_reset_split): the per-tap copies are placed at their sinks'
# centroid AFTER the placement repair_design, so the shared D / RESETN net from the launcher to every copy stays unbuffered
# (hd_lep0N rscap 4_cts post-hook: u_srl_302 -> u_rrl_303 copy 655 um, slew 2906 ps, -468.7; u_rstr root -> group copies,
# slew 2800 ps, -785.8).  true = one repair_design (max wire tap_reset_split_repair_wire_um, default 300) right after the
# split (tap_reset_split.tcl OT_TAP_RESET_SPLIT_REPAIR); buffers only, 0 cycles, LEC unchanged.  Absent = unchanged.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_reset_split_repair"] = {"type": "boolean"}
# KV-C3PC-R4 RSPLIT-DEEP 12-03: INV/BUF levels tap_reset_split.tcl walks to the async sinks (default 4).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_reset_split_depth"] = {"type": "integer", "minimum": 4}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_reset_split_repair_wire_um"] = {
    "type": "number", "exclusiveMinimum": 0}
# R-CLOCK (HOLD-TAP-1 11-13): the build is opt-in, pregrt_ff_hold true (COORD 07:2x); pregrt_hold_guard_ps = the
# cross-tap route guard (default 45 ps).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["pregrt_hold_guard_ps"] = {
    "type": "number", "minimum": 0, "maximum": 100}
# CORE-LAUNCH 12-25: true = the cross-tap guard also covers paths launched at a core tap (pregrt_ff_hold.py); absent = off.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["pregrt_hold_core_launch"] = {"type": "boolean"}

# QC s29 (COORD 11-14, KIT-OPS-3 overlay): DIE-level R-CLOCK hold build default + note (a partition type's own clock.pregrt_ff_hold wins;
# pregrt_ff_hold.set_die_clock merges it) and bind-side bookkeeping hard_cores_deferred (accepted, ignored at gen).
SCHEMA["properties"]["clock"]["properties"]["pregrt_ff_hold"] = {"type": "boolean"}
SCHEMA["properties"]["clock"]["properties"]["pregrt_ff_hold_note"] = {"type": "string"}
SCHEMA["properties"]["clock"]["properties"]["pregrt_hold_guard_ps"] = {"type": "number", "minimum": 0, "maximum": 100}
SCHEMA["properties"]["clock"]["properties"]["pregrt_hold_core_launch"] = {"type": "boolean"}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores_deferred"] = {"type": "array"}
# HEAD START-export fanout: retained copies of existing data states, zero added cycles.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_origin_export_copy"] = {"type": "boolean"}
# TAP-RESERVE-SNAP (DIE-KV, PRs #796/#820/#822): opt-in; gen_phys.tap_reserve_snap / landing_contract read it (a type that sets it keeps its
# tap/landing pins off the feedthrough reservation).  It was never declared here: G0 rejected a plan that used it (KV-HGI-WIDE gate 12-23).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_reserve_snap"] = {"type": "boolean"}
# CHAIN-RELAY-1 (DIE-KV 12-23, tools/die_plan/chain_relay.py): design TARGET hop (um, Manhattan) of the START chains
# landing_reader_start / landing_writer_start of this type; the tool adds stages (and sets depth) only to a hop over the HARD
# BOUND 405 um (--max-um may lower it).  Absent = no effect.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_chain_relay_um"] = {
    "type": "number", "minimum": 50, "maximum": 405}
# Uniform, physically planned reader-only START delivery.  K is compensated
# at the strap/parameter binding; writer/mission START and data cycles stay fixed.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_reader_start"] = {
    "type": "object", "additionalProperties": False, "required": ["depth", "branches"],
    "properties": {
        "depth": {"type": "integer", "minimum": 1},
        "origin_rect_um": {"type": "array", "minItems": 4, "maxItems": 4,
                           "items": {"type": "number"}},
        # R-REACH-1 (RULEBOOK-1113): equal stage prefixes are one kept relay (clock_landings.reader_start_owners)
        "share_trunk": {"type": "boolean"},
        "branches": {"type": "object", "additionalProperties": {
            "type": "object", "additionalProperties": False, "required": ["stages"],
            "properties": {"stages": {"type": "array", "minItems": 1, "items": {
                "type": "object", "additionalProperties": False, "required": ["xy_um", "raw_reset"],
                "properties": {"xy_um": {"type": "array", "minItems": 2, "maxItems": 2,
                                         "items": {"type": "number"}},
                               "raw_reset": {"type": "string", "pattern": "^[A-Za-z_]\\w*$"},
                               # BAND-CAP (HEAD-PLAN-R4 11-17): opt-in landing box w x h um for a stage holding many
                               # relay flops (shared trunk); absent = the 4.32 x 4.32 box, byte-identical
                               "box_um": {"type": "array", "minItems": 2, "maxItems": 2,
                                          "items": {"type": "number", "minimum": 4.32}}}}}}}}}}
# KV R8 maximum-capacity static pad bank: opt-in type-local hardware depth/count width, default 15 / four bits.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["r8_strap_pad_max"] = {
    "type": "integer", "minimum": 15,
    "description": "Declared capacity of this type's R8 static pad banks; binder emits enough count bits and DMAX stages. Absent = 15."}
# PAD-RING 12-25 (strap_pads.py): landing pads of the named in-bus bits (or kept stages behind a leaf output) as SRAM rings / register banks with a parent-tied depth
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["strap_pads"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["form"], "properties": {
        "bus": {"type": "string", "pattern": "^[A-Za-z][A-Za-z0-9_]*$"}, "out_bus": {"type": "string", "pattern": "^[A-Za-z][A-Za-z0-9_]*$"},
        "source": {"type": "string", "pattern": "^[^ ]+\\.\\w+$"}, "form": {"enum": ["ring", "registers"]},
        "bits": {"type": "array", "minItems": 1, "items": {"type": "array", "minItems": 2, "maxItems": 2,
                                                           "items": {"type": "integer", "minimum": 0}}},
        "lead": {"type": "integer", "minimum": 0}, "trail": {"type": "integer", "minimum": 0},
        "fixed_ring": {"type": "integer", "minimum": 4, "maximum": 130},
        "span": {"type": "integer", "minimum": 1, "maximum": 31},
        "pad": {"type": "integer", "minimum": 1}, "note": {"type": "string"},
        "sites_um": {"type": "array", "items": _xy}}}}
# R-REACH (RULEBOOK-1113, tools/die_plan/reach_rules.py): reach_homes = where the soft logic of the named face buses is
# placed (rule 2, macro barriers; rule 3, bus windows); budgets.r_reach = G0 severity of check "r_reach".
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["reach_homes"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["name", "rect_um", "buses"],
                               "properties": {"name": {"type": "string"},
                                              "rect_um": {"type": "array", "minItems": 4, "maxItems": 4,
                                                          "items": {"type": "number"}},
                                              "buses": {"type": "array", "items": {"type": "string"}},
                                              "note": {"type": "string"}}}}
# reach_pairs (REACH-TOOL-3 11-13, R-REACH-2 route round a macro): register-to-register routes between two relay_sites
# register groups (from / to: relay_sites name prefix); reach_rules.py rule 2 checks the route round the macros.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["reach_pairs"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["name", "from", "to"],
                               "properties": {"name": {"type": "string", "minLength": 1},
                                              "from": {"type": "string", "minLength": 1},
                                              "to": {"type": "string", "minLength": 1},
                                              "bits": {"type": "integer", "minimum": 1},
                                              "note": {"type": "string"}}}}
# STRIP-BODY (FAM-S81-SLICE-R4 11-21, strip_body.py): strip / body sub-tile split of one type (S81 c1x_C, lepe_mu_C split B);
# the strip region is a RULE (perimeter band minus hard-core / extra keep-out boxes + halo) resolved by strip_body.resolve
_SB_RECT = {"type": "array", "minItems": 4, "maxItems": 4, "items": {"type": "number"}}
_SB_PART = {"type": "object", "additionalProperties": False, "properties": {
    "suffix": {"type": "string", "pattern": "^__[A-Za-z0-9_]+$"},
    "members": {"type": "array", "items": {"type": "string", "minLength": 1}},
    "members_by_face": {"type": "object", "additionalProperties": False, "properties": {
        f: {"type": "array", "items": {"type": "string", "minLength": 1}} for f in ("S", "W", "N", "E")}},
    "note": {"type": "string"}}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["strip_body"] = {
    "type": "object", "additionalProperties": False, "required": ["band_um", "strip"],
    "properties": {
        "band_um": {"anyOf": [{"type": "number", "exclusiveMinimum": 0},
                              {"type": "object", "additionalProperties": False, "minProperties": 1,
                               "properties": {f: {"type": "number", "minimum": 0} for f in ("S", "W", "N", "E")}}]},
        "faces": {"type": "array", "minItems": 1, "items": {"enum": ["S", "W", "N", "E"]}},
        "halo_um": {"type": "number", "minimum": 0},
        "cutouts": {"type": "object", "additionalProperties": False, "properties": {
            "hard_cores": {"anyOf": [{"type": "boolean"}, {"type": "array", "items": {"type": "string"}}]},
            "contents": {"type": "boolean"},
            "extra_um": {"type": "array", "items": _SB_RECT},
            "note": {"type": "string"}}},
        "strip": _SB_PART,
        "body": _SB_PART,
        "crossing": {"type": "object", "additionalProperties": False, "properties": {
            "cycles": {"type": "integer", "minimum": 0},
            "registered": {"enum": ["both_sides", "strip_side", "body_side"]},
            "note": {"type": "string"}}},
        "split_axis": {"enum": ["x", "y", "auto"]},
        "lattice_um": {"type": "number", "exclusiveMinimum": 0},
        "trigger": {"type": "string"},
        "note": {"type": "string"}}}
# S81-COLGEN-3 11-17: relay_mid.tcl fails a relay chain hop > 405 um (gen_phys._relay_hop_fail; off = advisory WARN as before)
SCHEMA["properties"]["budgets"]["properties"]["relay_hop_fail"] = {"type": "boolean"}
# FT-CORE-DETOUR (CLASS-OWNERS-B C-FT-CROSSES-CORE 11-26, ft_core_detour.py): opt-in, default absent = byte-identical; zero-cycle re-site of
# hop-chain stations so no hop needs a path through a hard core (optional types = restrict to these partition types)
SCHEMA["properties"]["ft_core_detour"] = {"type": "object", "additionalProperties": False, "properties": {
    "enable": {"type": ["integer", "boolean"]}, "types": {"type": "array", "items": {"type": "string"}}}}
# RELAY-SPREAD (CLASS-OWNERS-B C-RELAY-SEAT 11-26, relay_spread.py): opt-in, default absent = byte-identical; the tool spreads relay_sites
# stacks (> stack_min - 1 keys on one point) over the kit's station grid within max_um / the hop margin / 0.3 x clock.tap_radius_um
SCHEMA["properties"]["relay_spread"] = {"type": "object", "additionalProperties": False, "properties": {
    "enable": {"type": ["integer", "boolean"]}, "stack_min": {"type": "integer", "minimum": 2}, "max_um": {"type": "number", "exclusiveMinimum": 0},
    "halo_um": {"type": "number", "minimum": 0}, "margin_um": {"type": "number", "minimum": 0}, "tap_frac": {"type": "number", "exclusiveMinimum": 0}}}
# CLK-LAND-CLEAR (CLASS-OWNERS-B C-CLK-LAND-OBS 11-26, clk_land_clear.py): opt-in, default absent = byte-identical; clock taps, reserved die clock
# sites and relay seats inside a hard macro body / halo / OBS stack are re-sited in P.types
SCHEMA["properties"]["clk_land_clear"] = {"type": "object", "additionalProperties": False, "properties": {
    "enable": {"type": ["integer", "boolean"]}, "land_clear_um": {"type": "number", "minimum": 0},  # clk_land_clear._opts reads it (P-FLAG-SCHEMA-UNREGISTERED)
    "types": {"type": "array", "items": {"type": "string"}},
    "classes": {"type": "array", "items": {"enum": ["tap", "reserved", "relay"]}},
    "clear_um": {"type": "number", "minimum": 0}, "max_move_um": {"type": "number", "exclusiveMinimum": 0}}}
SCHEMA["properties"]["budgets"]["properties"]["relay_hop_fail_types"] = {"type": "array", "items": {"type": "string"}}
# TAP-REACH (CLASS-OWNERS-B C-TAP-REACH 11-26, tap_reach_fix.py): opt-in, default absent = byte-identical; the per-cut generator appends sink
# taps (explicit clock.taps / added_taps) for FIRM seats beyond the type's tap radius, optionally splits taps over span_um
SCHEMA["properties"]["tap_reach"] = {"type": "object", "additionalProperties": False, "properties": {
    "enable": {"type": ["integer", "boolean"]}, "radius_um": {"type": "number", "exclusiveMinimum": 0},
    "span_um": {"type": "number", "exclusiveMinimum": 0}, "rounds": {"type": "integer", "minimum": 1},
    "jobs": {"type": "integer", "minimum": 1}, "types": {"type": "string"}, "restamp_types": {"type": "string", "minLength": 1},
    "append_types": {"type": "string", "minLength": 1}}}
# FRAME-SHIFT (KV-DIEPLAN 12-05, frame_shift.py): {type: [dx, dw]} a row declared when it moved a type's contents east inside its widened frame
SCHEMA["properties"]["frame_shift_um"] = {"type": "object", "additionalProperties": {
    "type": "array", "items": {"type": ["number", "array"]}, "minItems": 2, "maxItems": 3}}   # [dx, dw] or [dx, dw, [[x_cut, gap], ...]] (CUTS form)
# TAPREBIND-1216 (tap_rebind.py): {type: {old tap name: {to: new tap name, from_um: [x, y]}}} an edit that renames a tap onto another
# site records the remap; it covers OLD only while the base still has OLD at from_um (plan_gate_pre TAPREBIND)
SCHEMA["properties"]["tap_remap"] = {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": {
    "type": "object", "additionalProperties": False, "required": ["to", "from_um"], "properties": {
        "to": {"type": "string", "minLength": 1},
        "from_um": {"type": "array", "items": {"type": "number"}, "minItems": 2, "maxItems": 2},
        "why": {"type": "string"}}}}}
# GPL-TD (CLASS-OWNERS-B C-GPL-TD-INFLATION 11-26, gpl_td.py) and STREET-PG (C-STREET-R2 11-26, street_rule.plan_street_cfg): top-level
# opt-in flags the generator / advisories already read; declared so PRE SCHEMA-UNKNOWN-KEY admits a plan that sets them (HEAD-EAST-R3
# 11-26: the flag-ready probes used private plan copies and never met the schema check).  Value rules stay in gpl_td.spec.
SCHEMA["properties"]["gpl_td"] = {"type": "object", "additionalProperties": False, "properties": {
    "top_overflow_trigger": {"type": ["integer", "number", "boolean"]}, "firm_small_clusters": {"type": ["integer", "boolean"]},
    "cell_growth_gate": {"type": ["integer", "boolean"]},
    "post_td_exit": {"type": ["integer", "number", "boolean"]},   # C-GPL-POSTTD-TAIL-SPARSE 11-27 (gpl_td.py)
    "types": {"type": "string", "minLength": 1}}}   # FLAG-SCOPE 11-27: optional type-name regex (absent = every type)
SCHEMA["properties"]["pin_track_pg"] = {"type": "object", "additionalProperties": False, "properties": {
    "pg": {"anyOf": [{"type": "boolean"}, {"type": "integer", "enum": [0, 1]}]},
}}
# P-FLAG-SCHEMA-UNREGISTERED 11-27 (test_schema_generator_keys.py): top-level plan inputs the tools already read but the schema did not list.
# C-COMPOSE-DROP-FORM-SCHEMA (QC-R3-TT 11-29): row_gate seals the declared drops of its rows INTO the plan (P-COMPOSE-DROP-FORM,
# compose_drop_guard.SEALED_KEY); undeclared, PRE stopped every gate whose rows drop anything with SCHEMA-UNKNOWN-KEY 'compose_drop_list'.
SCHEMA["properties"]["compose_drop_list"] = {"type": "array", "items": {"type": "string", "pattern": "^DROP "}}
# TOOL-REGDUP Y1 (gen_phys.keep_duplicate_modules): modules whose registers are all kept from opt_merge (replica banks).
# gen_phys read the key at plan level and per type, but schema refused both as unknown keys, so no plan could set it (KV Row G).
_KEEP_DUP = {"type": "array", "items": {"type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_$]*$"}}
SCHEMA["properties"]["keep_duplicate_modules"] = _KEEP_DUP
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["keep_duplicate_modules"] = _KEEP_DUP
# TOOL-REGDUP N3 (gen_phys.regdup_cfg): false turns it off for a type; an object tunes the automatic selection.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["regdup"] = {
    "type": ["boolean", "object"], "additionalProperties": False,
    "properties": {"cap": {"type": "integer", "minimum": 1}, "radius_um": {"type": "number", "exclusiveMinimum": 0},
                   "fanout": {"type": "integer", "minimum": 2}, "bbox_um": {"type": "number", "minimum": 0},
                   "refuse_re": {"type": "string", "minLength": 1}}}
# whole_word_lanes 12-25 (SVC-RTL, whole_word_lanes.py): named as-built words go whole onto one plan lane before the bind packs by order.
SCHEMA["properties"]["whole_word_lanes"] = {"type": "array", "minItems": 1, "items": {
    "type": "object", "additionalProperties": False, "required": ["lane", "pins", "rebuild"], "properties": {
        "lane": {"type": "string", "minLength": 1}, "note": {"type": "string"},
        "pins": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 1}},
        "rebuild": {"type": "array", "minItems": 1, "maxItems": 2, "items": {"type": "string", "minLength": 1}}}}}
# DIRECT-NETS 12-24 (COORD ruling, DIE-S81 brief DIRECT-NETS-VALIDATOR-BRIEF-1224): rigid pairs whose two ends are offset along the face by
# <= DIRECT_NET_MAX_OFFSET_UM are accepted as direct die nets ONLY if the port id is listed here and the pin-to-pin length (along-face
# offset + gap: the declared width_um of the port's die channel if it has one, else the gap between the two partitions' facing faces) is
# < DIRECT_NET_MAX_LEN_UM.  Face / layers / order mismatches are never accepted.
SCHEMA["properties"]["direct_nets"] = {"type": "array", "items": {"type": "string", "minLength": 1}}
SCHEMA["properties"]["rtl_local_allow"] = {"type": ["array", "object"]}      # adv_tree_drift: deliberate private RTL edits (paths or {path: why})
SCHEMA["properties"]["census_fork_modules"] = {"type": "string", "minLength": 1}   # census_cov: regex of broadcast fork / relaunch leaf modules
SCHEMA["properties"]["plan_root"] = {"type": ["string", "array"], "items": {"type": "string"}}   # plan_inputs / pin_track_pg / reset_tree: extra input roots
SCHEMA["properties"]["street_sizing"] = {"type": "object", "additionalProperties": False, "properties": {
    "pg": {"type": ["integer", "boolean"]}, "pg_track_loss": {"type": "number", "minimum": 0},
    "types": {"type": "string", "minLength": 1}}}   # FLAG-SCOPE 11-27: optional type-name regex (absent = every type)

# Exact native launch group for a slot-local polarity inverter placement hook.
FT_POLARITY_GROUP_PATTERN = r"(?:[A-Za-z0-9_]+[./])*u_ft_[A-Za-z0-9_]+_(?:s[0-9]+|[io]_[0-9]+)"
SCHEMA["properties"]["budgets"]["properties"]["ft_polarity_local_group_by_type"] = {
    "type": "object", "additionalProperties": {"type": "string", "pattern": "^" + FT_POLARITY_GROUP_PATTERN + "$"}
}
# An authored table covers every payload bit of the exact type/group selector.
SCHEMA["properties"]["budgets"]["properties"]["ft_polarity_local_sites_by_type"] = {
    "type": "object", "additionalProperties": {
        "type": "array", "minItems": 1, "items": {
            "type": "array", "minItems": 3, "maxItems": 3,
            "prefixItems": [{"type": "integer", "minimum": 0},
                            {"type": "number", "minimum": 0},
                            {"type": "number", "minimum": 0}],
        },
    },
}
# C-STATION-BIT-SCRAMBLE (STATION-BITORDER 11-27, gen_phys _ft_lane_mono): opt-in chain-planned core exits for ft station banks.
# P-FLAG-SCHEMA-UNREGISTERED: the flag keys gen_phys already read for ft_polarity_local / relay_mid_fit / relay_mid_stagger /
# relay_fallback_max_frac were never declared, so PRE refused a plan that set them (test_kit_flag_registry.py keeps this list whole).
_BT = SCHEMA["properties"]["budgets"]["properties"]
_TYPE_LIST = {"type": "array", "items": {"type": "string", "minLength": 1}}
for _k in ("ft_lane_mono", "ft_polarity_local", "relay_mid_fit", "relay_mid_stagger"):
    _BT[_k] = {"type": "boolean"}
for _k in ("ft_lane_mono_types", "ft_polarity_local_types", "relay_mid_fit_types", "relay_mid_stagger_types"):
    _BT[_k] = dict(_TYPE_LIST)
_BT["relay_fallback_max_frac"] = {"type": ["number", "null"], "exclusiveMinimum": 0}   # null = advisory only
SCHEMA["properties"]["budgets"]["properties"]["r_reach"] = {"enum": ["error", "warn", "off"]}
# ROUTED-REACH (KV-PV-RIDER 11-18, routed_reach.py): G0 severity of check "routed_reach" (internal_stations hops routed
# round the hard cores whose LEF OBS reaches partition_signal_max); default warn
SCHEMA["properties"]["budgets"]["properties"]["routed_reach"] = {"enum": ["error", "warn", "off"]}
SCHEMA["properties"]["budgets"]["properties"]["r_reach_even"] = {"type": "boolean"}   # R-REACH-5 default chains (gen_phys)
SCHEMA["properties"]["budgets"]["properties"]["r_dly_spread"] = {"anyOf": [{"type": "boolean"}, {"type": "array", "items": {"type": "string", "minLength": 1}}]}   # DLY-SPREAD G8: true | [type base names] (gen_phys dly_spread.tcl)
# FABLE-FIX-KV-HG 11-18 (gen_phys _relay_mid_re / _relay_mid_tail / _relay_mid_soft_frac, relay_mid.tcl): the opt-in plan
# form of the KV hst g/t1/t2 pipeline siting keys (0 cycles, kit-side).  Absent = byte-identical kits.
_B = SCHEMA["properties"]["budgets"]["properties"]
_B["relay_mid_re"] = {"type": "string", "minLength": 1}
_B["r_dly_spread_station_um"] = {"type": "object", "additionalProperties": {"type": "number", "exclusiveMinimum": 0}}   # XTAP-A 11-20 (gen_phys dly_spread_station_um)
_B["r_r8_core_seat"] = {"anyOf": [{"type": "boolean"}, {"type": "array", "items": {"type": "string", "minLength": 1}}]}   # R8-CORE-SEAT 11-21 (gen_phys r8_core_seat_on): true | [type base names]
_B["r_hdly_seat"] = {"anyOf": [{"type": "boolean"}, {"type": "array", "items": {"type": "string", "minLength": 1}}]}   # HDLY-SEAT 12-05 (gen_phys hdly_seat_on): true | [type base names]
# KV-PC-HUB 12-05 (bind.py _intra_extra_stages): extra register stages on matching intra-partition links, {partition type: [rule]}
_B["intra_extra_stages"] = {"type": "object", "additionalProperties": {"type": "array", "items": {"type": "object", "additionalProperties": False,
    "required": ["extra"], "properties": {"src": {"type": "string"}, "port": {"type": "string"}, "sink": {"type": "string"}, "extra": {"type": "integer", "minimum": 0},
    "class": {"enum": ["rf", "rb", "rv"]}}}}}   # QC-PIPE-RTL 12-24: su_c status-net class (red_fault / red_busy / rd_v), read by Binder.intra_extra_class_depths; bind ignores it
# KV-HUB-HGI 12-25 (bind.py _intra_bit_stages): total register stages per bit range of one intra-partition bus, {partition type: [rule]}.  native = the
# stages the bound netlist has on that bus (the bind stops when it has others); bits = [first, last, stages], together every bit 0..width-1 exactly once.
# arrive has one [lanes, more] per entry of bits: the lanes the field crosses before the pipe, plus cycles outside the lane table (landing pads).
# The bind stops unless lanes + more + stages = total for every field, so a changed lane cannot leave the depths behind
_B["intra_bit_stages"] = {"type": "object", "additionalProperties": {"type": "array", "items": {"type": "object", "additionalProperties": False,
    "required": ["src", "port", "sink", "native", "width", "bits", "arrive", "total"], "properties": {"src": {"type": "string", "minLength": 1}, "port": {"type": "string", "minLength": 1},
    "sink": {"type": "string", "minLength": 1}, "native": {"type": "integer", "minimum": 0}, "width": {"type": "integer", "minimum": 1}, "note": {"type": "string"}, "total": {"type": "integer", "minimum": 1},
    "arrive": {"type": "array", "minItems": 1, "items": {"type": "array", "minItems": 2, "maxItems": 2, "prefixItems": [
        {"type": "array", "minItems": 1, "items": {"type": "string", "pattern": "^L[0-9]+$"}}, {"type": "integer", "minimum": 0}]}},
    "bits": {"type": "array", "minItems": 1, "items": {"type": "array", "minItems": 3, "maxItems": 3, "items": {"type": "integer", "minimum": 0}}}}}}}
_B["relay_mid_re_types"] = {"type": "object", "additionalProperties": {"type": "string", "minLength": 1}}
# GRT-ITERS-PLAN 11-22 (gen_phys _grt_cong_iters): GRT congestion iterations per round from the plan (GEN env OT_GRT_CONG_ITERS still wins)
_B["grt_cong_iters"] = {"type": "integer", "minimum": 0, "maximum": 200}
_B["grt_cong_iters_types"] = {"type": "object", "additionalProperties": {"type": "integer", "minimum": 0, "maximum": 200}}
# RANK-SEAT auto 11-22 (kit_istations rank_line_cfg / auto_rank_line): {type-name regex: row}; packed lane-pad ranks of buses of
# at least min_bits (512) sit on a line of span_um (180) across the bus travel direction (45 degrees at a turn); min_um (40) of
# free line or the rank keeps its point block.  Absent = byte-identical kits.
_B["rank_line_types"] = {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": False, "properties": {
    "min_bits": {"type": "integer", "minimum": 1}, "span_um": {"type": "number", "exclusiveMinimum": 0}, "min_um": {"type": "number", "exclusiveMinimum": 0},
    "inserted": {"type": "boolean"}}}}   # REVIEW-KV3-SYS 12-26: inserted u_ist_ stations on lines too (kit_istations inserted_rank_lines)
_B["r_dly_lockup"] = {"type": "object", "additionalProperties": {"type": "object", "additionalProperties": False, "properties": {
    "seg": {"type": "integer", "minimum": 1}, "tail_groups": {"type": "integer", "minimum": 0}, "pad_min_stations": {"type": "integer", "minimum": 0},
    "inst_seg": {"type": "object", "additionalProperties": {"type": "integer", "minimum": 1}},
    "r2r_margin_ps": {"type": "number", "minimum": 0, "maximum": 100},
    "no_latch": {"type": "object", "additionalProperties": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 3}}},
    "out_latch_re": {"type": "string", "minLength": 1}}}}   # XTAP-C 11-20 (gen_phys dly_lockup_cfg, kit_dly_lockup.py); out_latch_re: LANDFACE 11-29
_B["pad_chain_pitch_cap_um"] = {"type": "number", "exclusiveMinimum": 0}   # PAD-PITCH-CAP 11-20 (FABLE-CBC-QK-0130 s3, gen_phys pad_chain_pitch_cap_um, pad_chain_site.tcl)
_B["relay_mid_tail"] = {"type": "boolean"}
# QC-PLAN-R8 11-20 (cbc_rules.ft_in_budget_ps): per receiver ft input port ("<slot>_i" or "<type>/<slot>_i") registered-
# sender seam budget, ps or {"seam_um": L} (50 + 0.65 x min(L, hop cap)).  Absent = die-wide 245 ps, byte-identical kits.
_B["ft_in_budget_ps"] = {"type": "object", "additionalProperties": {   # type list: _check has no anyOf
    "type": ["number", "object"], "exclusiveMinimum": 0, "additionalProperties": False, "required": ["seam_um"],
    "properties": {"seam_um": {"type": "number", "minimum": 0}}}}
_HALF = {"type": "object", "additionalProperties": False,
         "properties": {"src": {"type": "string", "minLength": 1}, "sink": {"type": "string", "minLength": 1}}}
_B["relay_mid_half"] = _HALF          # OPUS-FIX-S81-SLICEC 11-20: relay_mid.tcl HALF (gen_phys._relay_mid_half)
_B["relay_mid_half_types"] = {"type": "object", "additionalProperties": _HALF}
_B["relay_mid_tail_types"] = {"type": "array", "uniqueItems": True, "items": {"type": "string", "minLength": 1}}
_B["relay_mid_soft_frac"] = {"type": "number", "minimum": 0, "maximum": 1}
_B["relay_mid_soft_frac_types"] = {"type": "object", "additionalProperties": {"type": "number", "minimum": 0, "maximum": 1}}
# FAM-S81-COL-R3 11-21 (gen_phys._relay_mid_fit_chain, relay_mid.tcl FIT CHAIN): opt-in actual-seat leg check
_B["relay_mid_fit_chain"] = {"type": "boolean"}
_B["relay_mid_fit_chain_types"] = {"type": "array", "uniqueItems": True, "items": {"type": "string", "minLength": 1}}
# CORE-PIN-RELAY-1930 (gen_phys._core_pin_relay, relay_depth.pin_weight): relay stages / landing flops seated at hard-core pins
_B["core_pin_relay"] = {"oneOf": [{"type": "boolean"}, {"type": "object", "additionalProperties": False, "properties": {
    "re": {"type": "string", "minLength": 1}, "w": {"type": "number", "exclusiveMinimum": 0, "maximum": 1},
    "hop_um": {"type": "number", "exclusiveMinimum": 0}}}]}
_B["core_pin_relay_types"] = {"type": "array", "uniqueItems": True, "items": {"type": "string", "minLength": 1}}
del _B
# W1 forwarded-writer START (DIE-HEAD-38): W relays before the FSTART face flop of the listed output rings;
# every receiving crossing binds K+W-R. Default absent = byte-identical.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_writer_start"] = {
    "type": "object", "additionalProperties": False, "required": ["depth", "branches"],
    "properties": {
        "depth": {"type": "integer", "minimum": 1},
        "share_trunk": {"type": "boolean"},      # R-REACH-1, as landing_reader_start.share_trunk
        "branches": {"type": "object", "minProperties": 1, "additionalProperties": {
            "type": "object", "additionalProperties": False, "required": ["stages"],
            "properties": {"stages": {"type": "array", "minItems": 1, "items": {
                "type": "object", "additionalProperties": False, "required": ["xy_um", "raw_reset"],
                "properties": {"xy_um": {"type": "array", "minItems": 2, "maxItems": 2,
                                         "items": {"type": "number"}},
                               "raw_reset": {"type": "string", "pattern": "^[A-Za-z_]\\w*$"},
                               # BAND-CAP (HEAD-PLAN-R4 11-17): opt-in landing box w x h um for a stage holding many
                               # relay flops (shared trunk); absent = the 4.32 x 4.32 box, byte-identical
                               "box_um": {"type": "array", "minItems": 2, "maxItems": 2,
                                          "items": {"type": "number", "minimum": 4.32}}}}}}}}}}
# R1-NARROW: opt-in per-type narrow soft CA rings; default leaves every generated kit unchanged.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_ring_narrow"] = {"type": "boolean"}
# RING-LITE-1: opt-in per-type data-path-only narrow CA rings under one full monitor ring per (source, K) group
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_ring_lite"] = {
    "type": "object", "additionalProperties": False,
    "properties": {"max_width": {"type": "integer", "minimum": 1, "maximum": 64}, "monitors": {"type": "integer", "minimum": 1},
                   # RING-LITE-2 (FABLE-KV-DIE 11-22): also group the rings of a landing_control_status_copy type
                   "status_copy": {"type": "boolean"}}}
# WREG-1 (DIE-HEAD-58 TURNB 11-03, opt-in, default absent = byte-identical): receiver rings on the listed buses take
# ot_dp_clk_landing_cas WREG=1 (writer START registered at the face + one write-enable flop per (slot, 64-bit chunk))
# and DSREP read-select copies per chunk; strap K + 1 (count_align_bind.strap_ties), 0 data cycles.  "freg": true adds
# the rising-fclk face register on data + start (FREG=1): one more K and ONE added data cycle on that crossing.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_ring_wreg"] = {
    "type": "object", "additionalProperties": False, "required": ["buses"],
    "properties": {"buses": {"type": "array", "minItems": 1, "items": {"type": "string", "pattern": "^[A-Za-z_]\\w*$"}},
                   "dsrep": {"type": "integer", "enum": [1, 2, 4, 8, 16]},
                   "freg": {"type": "boolean"},
                   "freg_buses": {"type": "array", "minItems": 1, "uniqueItems": True,
                                  "items": {"type": "string", "pattern": "^[A-Za-z_]\\w*$"}},
                   # START-REG-1: buses with a falling-edge START flop at the pin (u_cland_ws_<bus>); subset of buses, one more K
                   "start_reg_buses": {"type": "array", "minItems": 1, "uniqueItems": True,
                                       "items": {"type": "string", "pattern": "^[A-Za-z_]\\w*$"}},
                   "write_chunk": {"type": "integer", "enum": [1, 2, 4, 8, 16, 32, 64]},
                   "read_chunk": {"type": "integer", "minimum": 0, "maximum": 64},
                   "write_tail": {"type": "boolean"},
                   "freg_numeric_order": {"type": "boolean"}}}
# START-RELAY-1: {bus: [[x, y], ...]} falling-edge flops on the forwarded START only (u_cland_fsr<k>_<bus>), K + N, 0 cycles.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_start_relay"] = {
    "type": "object", "minProperties": 1, "propertyNames": {"pattern": "^[A-Za-z_]\\w*$"},
    "additionalProperties": {"type": "array", "minItems": 1, "maxItems": 8,
                             "items": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number"}}}}
# Independent registered read-select replication, no write-register or K/cycle delta.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_ring_dsrep"] = {
    "type": "object", "additionalProperties": False, "required": ["buses", "dsrep"],
    "properties": {"buses": {"type": "array", "minItems": 1, "items": {"type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_]*$"}},
                   "dsrep": {"type": "integer", "enum": [1, 2, 4, 8, 16, 32, 64]}}}
# Legacy free-running landing input capture: one extra payload cycle on each
# listed bus. Clock_landings validates bus membership, sidecar pricing and mode.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_input_freg"] = {
    "type": "array", "minItems": 1, "uniqueItems": True,
    "items": {"type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_]*$"}}
# SEAMHOLD-CTL-K5-DI 11-26 (opt-in, default absent = byte-identical): {landed input bus: N} puts N kept HB4xp67 (gen_rtl.ot_dp_hd,
# instances u_hdly_cland_ctl_<bus> / u_hdly_cland_fs_<bus>) in front of the dataflow ring's three control inputs
# cland_dn_ready_<bus>, cland_dn_fault_<bus> and cland_fstart_in_<bus> (the ring d bits above the data and t_rst_n): 0 flops,
# 0 cycles.  For a seam whose receiver capture insertion exceeds the sender launch (host_w -> st_k5 d_i, FF hold -50 ps).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_ctl_hold_hb4"] = {
    "type": "object", "minProperties": 1, "additionalProperties": {"type": "integer", "minimum": 1, "maximum": 8},
    "propertyNames": {"pattern": "^[A-Za-z_][A-Za-z0-9_]*$"}}
# Two kept noninverting buffers per raw data bit of the priced West RX W568 ring.
# Default absent and byte-identical. The binder checks the physical ring form.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_raw_data_hold_hb4"] = {
    "type": "integer", "const": 2}
# CLAND-QREG-1 (opt-in, default absent = byte-identical): one rclk register stage on the landing ring output q of
# each listed input bus (legacy and count-aligned rings), +1 data cycle on that crossing (counted by clock_landings).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_output_qreg"] = {
    "type": "array", "minItems": 1, "uniqueItems": True,
    "items": {"type": "string", "pattern": "^[A-Za-z_][A-Za-z0-9_]*$"}}
# DIE-HEAD-38 R2 (opt-in, default absent = byte-identical): registered 1-input status relays on ONE landed ring's
# ready/fault before the N-input status collect of <target> ("agg" = the aggregate chain, or a local status output
# bus), at planned sites; +len(stages) status cycles on that input only, 0 data cycles.  Anchors pin existing
# u_cland_agg_<k> / u_cland_loc_<bus>_<k> status stages along the path.
_XY2 = {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number"}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_status_input_stages"] = {
    "type": "object", "minProperties": 1, "additionalProperties": {
        "type": "object", "minProperties": 1, "additionalProperties": {
            "type": "array", "minItems": 1, "items": {
                "type": "object", "additionalProperties": False, "required": ["xy_um"],
                "properties": {"xy_um": _XY2}}}}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_status_anchors"] = {
    "type": "object", "minProperties": 1,
    "propertyNames": {"pattern": "^u_cland_(agg_[0-9]+|loc_\\w+_[0-9]+)$"},
    "additionalProperties": _XY2}
# DIE-HEAD-38 R1 (opt-in): same-cycle local reset copies.  Each copy is a kept ot_dp_rrelay u_cland_lrst_<name>
# (d = a registered wavefront raw relay Q of the SAME depth as the consumer's current reset parent, so every
# release edge is unchanged) at a planned site; the listed landing consumers take it instead of the shared reset.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["landing_local_resets"] = {
    "type": "array", "minItems": 1, "items": {
        "type": "object", "additionalProperties": False, "required": ["name", "raw", "xy_um", "consumers"],
        "properties": {"name": {"type": "string", "pattern": "^[A-Za-z0-9_]+$"},
                       "raw": {"type": "string", "pattern": "^[A-Za-z_]\\w*$"},
                       "xy_um": _XY2,
                       "consumers": {"type": "array", "minItems": 1, "uniqueItems": True,
                                     "items": {"type": "string", "pattern": "^u_(?:cland|bin)_\\w+$"}}}}}
# FE3 source-only START transport: reuse its existing registered relay Q as the first
# writer phase; literal raw branches preserve every original reset equation/depth.
_CKPROPS = SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]
_CKPROPS["scalar_hold_pads"] = {
    "type": "array", "minItems": 1, "items": {
        "type": "object", "additionalProperties": False,
        "required": ["port", "capture", "count"],
        "properties": {
            "port": {"type": "string", "minLength": 1},
            "capture": {"type": "string", "minLength": 1},
            "count": {"type": "integer", "minimum": 1, "maximum": 4},
            "through_logic": {"type": "boolean"},
        },
    },
}
_CKPROPS["landing_writer_start"]["properties"]["reuse_relay_origin"] = {"type": "boolean"}
_CKPROPS["landing_writer_start"]["properties"]["direct_fstart_buses"] = {
    "type": "array", "uniqueItems": True,
    "items": {"type": "string", "pattern": r"^[A-Za-z_]\w*$"}}
# KV-TYPES-3 11-07: optional FIRM home of the whole START origin (landing_place._origin_home_groups).
_CKPROPS["landing_origin_rect_um"] = {"type": "array", "minItems": 4, "maxItems": 4, "items": {"type": "number"}}
# RELAY-ANCHOR (DIE-QC-97 11-10, reset_anchor.py): the site of every generated relay the START transport / local
# resets name, and the reset-tree input shas it was recorded on; bind re-picks a renumbered name by site.
_ANCHOR_SHA = {"type": "string"}
_CKPROPS["reset_tree_anchor"] = {
    "type": "object", "additionalProperties": False, "required": ["inputs", "tol_um", "relays"],
    "properties": {
        "inputs": {"type": "object", "additionalProperties": False,
                   "properties": {"sink_bins": _ANCHOR_SHA, "ft_slots": _ANCHOR_SHA, "taps": _ANCHOR_SHA}},
        "tol_um": {"type": "number", "minimum": 0},
        "relays": {"type": "object", "propertyNames": {"pattern": "^rst_rl_\\d+$"}, "additionalProperties": {
            "type": "object", "additionalProperties": False, "required": ["depth", "xy"],
            "properties": {"depth": {"type": "integer", "minimum": 0},
                           "xy": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number"}}}}}}}
_CKPROPS["depth_raised"] = {      # reanchor_grown --allow-depth: the landing's reset depth was raised; reset_anchor.resolve refuses a row without rtl_declared
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["path", "old", "new"],
                               "properties": {"path": {"type": "string"}, "old": {"type": "integer", "minimum": 0}, "new": {"type": "integer", "minimum": 0},
                                              "old_relay": {"type": "string"}, "new_relay": {"type": "string"}, "rtl_declared": {"type": "string"}}}}
# Registered count origin selected from input-ring resets by clock_landings.
_CKPROPS["landing_origin_raw"] = {"type": "string", "pattern": r"^[A-Za-z_][A-Za-z0-9_]*$"}
_CKPROPS["landing_raw_branches"] = {
    "type": "array", "minItems": 1, "items": {
        "type": "object", "additionalProperties": False,
        "required": ["name", "base", "stages", "consumers"],
        "properties": {
            "name": {"type": "string", "pattern": "^[A-Za-z_]\\w*$"},
            "base": {"type": "string", "pattern": "^[A-Za-z_]\\w*$"},
            "hard_boot_prefix_um": {"type": "array", "minItems": 1, "items": _XY2},
            "stages": {"type": "array", "minItems": 1, "items": {
                "type": "object", "additionalProperties": False, "required": ["original", "xy_um"],
                "properties": {"original": {"type": "string", "pattern": "^[A-Za-z_]\\w*$"}, "xy_um": _XY2}}},
            "consumers": {"type": "array", "minItems": 1, "uniqueItems": True,
                          "items": {"type": "string", "pattern": "^(origin|tstart|reader:\\w+:[0-9]+|writer:\\w+:[0-9]+|fstart:\\w+|local_reset:\\w+)$"}}
        }}}

# Default-OFF TT_C source-event PREP. This pointer is admitted only with exact
# source/model identity; global source/slot/reset/clock consumers still gate it.
_CKPROPS["landing_regional_origin"] = {
    "type": "object", "additionalProperties": False,
    "required": ["enabled", "model_file", "model_sha256"],
    "properties": {
        "enabled": {"type": "boolean", "default": False},
        "model_file": {"type": "string", "pattern": "^/", "minLength": 2},
        "model_sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"}}}

# clock-landing cohort types (clock_landing_plan.compose) name the base plan type they were split from.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["landing_base_type"] = {"type": "string"}
# CLOCK-KV-R22: declared die-top data landing islands (landing_islands.py; hold cells for hard->hard seams)
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["landing_islands"] = {
    "type": "array", "items": {"type": "object", "required": ["name", "port", "rect_um", "cells", "owner", "demand"]}}


# DIE-S81-34/KVT2-SITE 10-30 (OWNER 12.20a form ii): declared PER-TYPE exception to the S81 MACRO site rule
# (no macro under an ft corridor): macros whose LEF OBS stops at obs_max may sit under the named slots, whose corridor
# layers all lie above it; ft stations j >= 1 (station_bands, +halo), landing bands and pins stay macro-free.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["macro_under_ft"] = {
    "type": "object", "required": ["rule", "obs_max", "corridor_layers", "slots", "halo_um", "station_bands"],
    "properties": {"rule": {"type": "string", "minLength": 1}, "obs_max": {"type": "string"},
                   "corridor_layers": {"type": "array", "minItems": 1, "items": {"type": "string"}},
                   "slots": {"type": "array", "minItems": 1, "uniqueItems": True, "items": {"type": "string"}},
                   "halo_um": {"type": "number", "minimum": 0},
                   "station_bands": {"type": "array", "items": {"type": "object", "required": ["slot", "j", "rect_um"]}}}}

# QC event: exact opt-in schema fields carried from native100 af589e572a.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]['clock']["properties"]['out_hold_check_ps'] = {'minimum': 0, 'type': 'number'}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]['clock']["properties"]['io_hold'] = {'enum': ['legacy', 'sender_min']}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]['reset']["properties"]['physical_stages'] = {'items': {'additionalProperties': False,
           'properties': {'selector': {'minLength': 1, 'type': 'string'},
                          'xy_um': {'items': {'type': 'number'},
                                    'maxItems': 2,
                                    'minItems': 2,
                                    'type': 'array'}},
           'required': ['selector', 'xy_um'],
           'type': 'object'},
 'type': 'array'}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]['reset']["properties"]['keep_modules'] = {'items': {'minLength': 1, 'type': 'string'}, 'type': 'array'}
# KV-TYPES-5 11-08: opt-in synchronous reset relays from a delivered reset to named ot_dp_st sinks (reset_port_relays.py)
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]['reset']["properties"]['port_relays'] = {
    'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['name', 'depth', 'sinks'],
                               'properties': {'name': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z_0-9]*$'},
                                              'depth': {'type': 'integer', 'minimum': 1, 'maximum': 16},
                                              'sinks': {'type': 'array', 'minItems': 1, 'uniqueItems': True,
                                                        'items': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z_0-9]*$'}}}}}
# CBC-RULES-1119 (r713 rule 4): bank rst_n pins re-pointed to the nearest equal-depth generated-tree tap (bank_reset_delta.py,
# realised by reset_port_relays.apply_bank_taps at the bind): 0 cycles, 0 flops
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]['reset']["properties"]['bank_taps'] = {
    'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['tap', 'sinks'],
                               'properties': {'tap': {'type': 'integer', 'minimum': 0},
                                              'sinks': {'type': 'array', 'minItems': 1, 'uniqueItems': True,
                                                        'items': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z_0-9]*$'}}}}}
# RESET-RELAY-GEN-1530 (FABLE-CLOSURE-1515 lever 1): any emitted instance reset port moved from its generated-tree net to the
# equal-depth tap nearest its PLACED reset sinks (reset_leg_plan.py; reset_port_relays.apply_inst_taps at bind and kit-rtl): 0 cycles
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]['reset']["properties"]['inst_taps'] = {
    'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['tap', 'sinks'],
                               'properties': {'tap': {'type': 'integer', 'minimum': 0},
                                              'port': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z_0-9]*$'},
                                              'sinks': {'type': 'array', 'minItems': 1, 'uniqueItems': True,
                                                        'items': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z_0-9]*$'}}}}}
# KV-RESET 12-06: equal-depth relay tree on a LANE-DELIVERED reset net (lane_reset_tree.py plans it, reset_port_relays.apply_lane_trees
# realises it at the bind): consumers' reset ports move onto their leaf relay, every consumer D clocks after the lane net
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]['reset']["properties"]['lane_trees'] = {
    'type': 'array', 'items': {'type': 'object', 'additionalProperties': False, 'required': ['name', 'net', 'nodes'],
                               'properties': {'name': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z_0-9]*$'},
                                              'net': {'type': 'string', 'pattern': r'^[A-Za-z_][A-Za-z_0-9]*(\[[0-9]+\])?$'},
                                              'nodes': {'type': 'array', 'minItems': 1, 'items': {
                                                  'type': 'object', 'additionalProperties': False, 'required': ['id', 'parent', 'sinks'],
                                                  'properties': {'id': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z_0-9]*$'},
                                                                 'parent': {'type': ['string', 'null']},
                                                                 'sinks': {'type': 'array', 'items': {
                                                                     'type': 'array', 'minItems': 2, 'maxItems': 2,
                                                                     'items': {'type': 'string'}}}}}}}}}
# KV-RESET 12-06: forwarded-timebase tree (li_tb[6:0], OT_LI_HBM_TIMEBASE): ot_li_tb_root (one per domain, hclk) + ot_li_tb_relay stages
# only, any depth (timebase_tree.py; realised at the bind by timebase_tree.apply); class "timebase", not a latency lane
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]['timebase_trees'] = {
    'type': 'array', 'items': {'type': 'object', 'additionalProperties': False,
                               'required': ['name', 'bus', 'src', 'clk', 'nodes', 'P', 'W'],
                               'properties': {'name': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z_0-9]*$'},
                                              'bus': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z_0-9]*$'},
                                              'clk': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z_0-9]*$'},
                                              'P': {'type': 'integer', 'minimum': 2},
                                              'W': {'type': 'integer', 'minimum': 1, 'maximum': 16},
                                              'src': {'type': 'object', 'minProperties': 1, 'maxProperties': 1},
                                              'nodes': {'type': 'array', 'minItems': 1, 'items': {
                                                  'type': 'object', 'additionalProperties': False, 'required': ['id', 'parent', 'sinks'],
                                                  'properties': {'id': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z_0-9]*$'},
                                                                 'parent': {'type': ['string', 'null']},
                                                                 'sinks': {'type': 'array', 'items': {
                                                                     'type': 'array', 'minItems': 2, 'maxItems': 2,
                                                                     'items': {'type': 'string'}}}}}}}}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"]["items"]["properties"]["bound_group"] = {'additionalProperties': False,
 'properties': {'kind': {'const': 'exact_post_bind_group'},
                'members': {'items': {'additionalProperties': False,
                                      'properties': {'inst': {'minLength': 1, 'type': 'string'},
                                                     'module': {'minLength': 1, 'type': 'string'},
                                                     'reset_pin': {'const': 'rst_n'}},
                                      'required': ['inst', 'module', 'reset_pin'],
                                      'type': 'object'},
                            'maxItems': 5,
                            'minItems': 5,
                            'type': 'array'},
                'memory_alignment': {'minimum': 0, 'type': 'integer'},
                'kv_wr_pipe': {'enum': [0, 1]},
                'memory_read_extra': {'minimum': 0, 'type': 'integer'},
                'reset_pin': {'const': 'rst_n'}},
 'required': ['kind', 'reset_pin', 'memory_alignment', 'members'],
 'type': 'object'}
# DIE-HBM-25 (HBM-047/048): split piece of a reuse content bound whole -> where the piece reset comes from in the master
# CODEX KV 11-06: opt-in exact native AHUB/ck7 projected hard boundary (KV-AHUB-RH1 11-21: + qkd_ahub_ck7_strap, AP_OFS/FR_OFS tied to strap pins).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"]["items"]["properties"]["native_boundary_adapter"] = {"enum": ["qkd_ahub_ck7_r27", "qkd_ahub_ck7_strap"]}
# Explicit independent physical FT ports: exact qualified proof, never a pin-check exemption.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"]["items"]["properties"]["physical_ft"] = {
 "type": "object", "additionalProperties": False,
 "required": ["proof", "proof_sha256", "unconsumed_outputs"],
 "properties": {"proof": {"type": "string", "minLength": 1},
                "proof_sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"},
                "unconsumed_outputs": {"type": "array", "uniqueItems": True, "minItems": 2, "maxItems": 2,
                                        "items": {"type": "string", "minLength": 1}}}}
# DIE-KV-69 11-04 (kv3_astk): core port form vs the native leaf ports the bind wires; kit_core_clocks.adapt_core_ports.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"]["items"]["properties"]["native_port_adapter"] = {'additionalProperties': False,
 'properties': {'merge': {'additionalProperties': {'items': {'minLength': 1, 'type': 'string'}, 'minItems': 1, 'type': 'array'}, 'type': 'object'},
                'tie': {'additionalProperties': {'minLength': 1, 'type': 'string'}, 'type': 'object'},
                'cycles': {'const': 0}, 'note': {'type': 'string'}},
 'required': ['merge', 'cycles'], 'type': 'object'}
# Explicit same-edge consumer slices (HBM brmw/injector pin-view join); default adapters unchanged.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"]["items"]["properties"]["native_port_adapter"]["properties"]["slice"] = {
    "type": "object", "minProperties": 1, "additionalProperties": {
        "type": "object", "additionalProperties": False,
        "properties": {"msb": {"type": "integer", "minimum": 0}, "lsb": {"type": "integer", "minimum": 0},
                       "source_width": {"type": "integer", "minimum": 1}, "evidence": {"type": "string", "minLength": 1}},
        "required": ["msb", "lsb", "source_width", "evidence"]}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"]["items"]["properties"]["reset_from_master"] = {'additionalProperties': False,
 'properties': {'kind': {'enum': ['port', 'internal']}, 'content': {'minLength': 1, 'type': 'string'},
                'pin': {'const': 'rst_n'}, 'source': {'minLength': 1, 'type': 'string'}},
 'required': ['kind', 'content', 'source'], 'type': 'object'}
# DIE-QC-63/SC 11-02 (opt-in, QC SC event): explicit source parameters of a hardened leaf (the bind applies them to
# the bound leaf through the die param_regen hook; the core build uses them as top params) + its measured std cells
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"]["items"]["properties"]["params"] = {"type": "object", "minProperties": 1, "additionalProperties": {"type": ["integer", "string"]}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"]["items"]["properties"]["cells"] = {"type": "integer", "minimum": 0}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"]["items"]["properties"]["cells_basis"] = {"type": "string"}
# XTAP2 12-05 (opt-in): one delay cell on a hard-core clock pin after CTS (core_ck_delay.py)
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"]["items"]["properties"]["clk_pin_delay"] = {
    "type": "object", "required": ["pin", "cell"], "additionalProperties": False,
    "properties": {"pin": {"type": "string", "minLength": 1}, "cell": {"type": "string", "minLength": 1}}}
# CORE-LAT-1 (DIE-QC-103 11-14): declared hard-core cycles {out:{bus:n}, in:{pin:n}, note}; tools/die_plan/core_latency.py
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"]["items"]["properties"]["core_latency"] = {"type": "object"}
# CORE-LAT-2 (COORD 11-19): declared cycles in the type's own soft logic {out:{bus:n}, inst, note}; core_latency.soft_out_cycles
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["soft_latency"] = {
    "type": "object", "required": ["inst"], "minProperties": 2, "additionalProperties": False,
    "properties": {"out": {"type": "object", "minProperties": 1, "additionalProperties": {"type": "integer", "minimum": 1}},
                   "in": {"type": "object", "minProperties": 1, "additionalProperties": {"type": "integer", "minimum": 1}},
                   "inst": {"type": "string", "minLength": 1}, "note": {"type": "string"}}}
# LEP-ROS-LATCHECK (COORD 11-24): soft_latency.in {bus: n} = receiver-side soft cycles (core_latency.soft_in_cycles)
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["internal_stations"]["items"]["properties"]["bit_route"]["enum"].append("chain")
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["internal_stations"]["items"]["properties"]["core_glob"] = {"type":"string"}
# SUL0-PINFACE-1 (DIE-QC-97 11-10): per-hard-core pin-face chain (kit_istations.core_pin_stations)
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["internal_stations"]["items"]["properties"]["core"] = {"oneOf": [
    {"type": "string", "minLength": 1},
    {"type": "array", "items": {"type": "string", "minLength": 1}, "minItems": 2, "uniqueItems": True}]}
# SUL0-PINFACE-1 11-11: a landed bus's chain starts at its landing macro's output pins (kit_istations.chain_starts)
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["internal_stations"]["items"]["properties"]["start_core"] = {"type": "string", "minLength": 1}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["internal_stations"]["items"]["properties"]["start_port"] = {"type": "string", "minLength": 1}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["internal_stations"]["items"]["properties"]["start_um"] = {"type": "array", "minItems": 2, "items": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number"}}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["internal_stations"]["items"]["properties"]["leg_order"] = {"enum": ["normal_first", "along_first", "channel"]}
# KIT-CHAN-1 (DIE-QC-97 11-11): leg_order channel routes each bit through column/row lo + (hi - lo) (b + 0.5) / nbits of
# channel_um [lo, hi] (x for an E/W bus face, y for N/S; istation_channel.py); required with channel (kit / gate fail closed)
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["internal_stations"]["items"]["properties"]["channel_um"] = {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number"}}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["internal_stations"]["items"]["properties"]["core_bits"] = {"type": "array", "items": {"type": "integer", "minimum": 0}, "minItems": 1}
SCHEMA["properties"]["die"]["properties"]["channels"]["items"]["properties"]["clock_channel"] = {"type":"boolean"}
# KV-RESET 12-06: optional die-top root of the forwarded timebase (timebase_tree.die_wiring; emitted by bind.emit_top)
SCHEMA["properties"]["die"]["properties"]["timebase"] = {
    'type': 'array', 'items': {'type': 'object', 'additionalProperties': False,
                               'required': ['name', 'port', 'clk_domain', 'rst_n', 'parts', 'P', 'W'],
                               'properties': {'name': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z_0-9]*$'},
                                              'port': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z_0-9]*$'},
                                              'clk_domain': {'type': 'string', 'minLength': 1},
                                              'rst_n': {'type': 'string', 'minLength': 1},
                                              'P': {'type': 'integer', 'minimum': 2},
                                              'W': {'type': 'integer', 'minimum': 1, 'maximum': 16},
                                              'parts': {'type': 'array', 'minItems': 1, 'uniqueItems': True,
                                                        'items': {'type': 'string', 'minLength': 1}}}}}
SCHEMA["properties"]["die"]["properties"]["abut_connected_ok"] = {"type": "boolean"}   # abut_g0.plan_pairs: connected abutting macro pairs are accepted
# DIE-QC-97 11-09 (KW-FIX-43 ALERT 11:02): param_class_split.py (__pv clones) records the base type and the logic
# parameter values each clone binds; provenance only, gen ignores them.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["param_base_type"] = {"type": "string", "minLength": 1}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["param_set"] = {"type": "object", "additionalProperties": {"type": ["integer", "string", "boolean", "number"]}}
# TYPE-TEMPLATE (OWNER 11-19, tools/fleet/type_template.py): the type shares its kit with every marked type of equal plan layout key and
# bound RTL key; the wave builds one representative per group.  Provenance for the wave and the counter only: gen and bind ignore it.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["type_template"] = {"type": "boolean"}
# DIE-KV-59 10-31 (opt-in): FIRM sites of existing RTL stage flops, {flop name below the bound inst: [x_um, y_um]}
# DIE-HEAD-79 11-07: registered hops that cross a hard core: one strong driver, no repair on the net (kit_istations.py)
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["macro_cross"] = {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["sink_glob", "sink_pin", "cell"], "properties": {"sink_glob": {"type": "string"}, "sink_pin": {"type": "string"}, "cell": {"type": "string"}}}}
# HBM-KITIST-1 11-12 (opt-in, kit_istation_forms.py): per-bit station depth of a bus chain / shared-trunk station tree
_PT = SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]
_RUNS = {"type": "array", "minItems": 1, "items": {"type": "array", "minItems": 3, "maxItems": 3,
                                                   "items": {"type": "integer", "minimum": 0}}}
_BITS = {"type": "array", "minItems": 1, "items": {"oneOf": [{"type": "integer", "minimum": 0}, {
    "type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "integer", "minimum": 0}}]}}
_XY = {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number"}}
_PT["pad_landing"] = {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["bus", "bit_depth"], "properties": {
    "bus": {"type": "string", "minLength": 1}, "bit_depth": _RUNS, "stage_sites_um": {"type": "array", "items": _XY},
    "peer": {"type": "object", "additionalProperties": False, "properties": {
        "type": {"type": "string"}, "bus": {"type": "string"}}}, "k": {"type": "integer", "minimum": 0},
    "reach_waiver": {"type": "boolean"}, "note": {"type": "string"}}}}
_ATT = {"type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False, "required": ["node"], "properties": {
    "node": {"type": "string", "minLength": 1}, "core": {"type": "string", "minLength": 1}, "name": {"type": "string"},
    "prefix": {"type": "array", "items": {"type": "string", "minLength": 1}}, "bits": _BITS}}}
_PT["station_trees"] = {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["bus", "nodes"], "properties": {
    "bus": {"type": "string", "minLength": 1}, "note": {"type": "string"},
    "nodes": {"type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False, "required": ["id", "parent"], "properties": {
        "id": {"type": "string", "minLength": 1}, "parent": {"type": ["string", "null"]}, "site_um": _XY,
        # exact node bank: width+1 cell lower-left sites (node bit order, then the epoch bit), as one internal_stations bit_sites_um stage
        "bit_sites_um": {"type": "array", "minItems": 1, "items": _XY}, "bit_site_cell_um": _XY}}},
    "readers": _ATT, "sources": _ATT}}}
# Optional soft placement windows for named hierarchies, consumed by region_guide.from_plan.
_PT["placement_guides"] = {
    "type": "array",
    "items": {
        "type": "object",
        "required": ["bbox_um", "kind"],
        "oneOf": [{"required": ["inst"]}, {"required": ["insts"]}],  # insts: exact flat-bus ODB names (region_guide.from_plan)
        "additionalProperties": False,
        "properties": {
            "inst": {"type": "string", "minLength": 1},
            "insts": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 1}},
            "bbox_um": {"type": "array", "items": {"type": "number"}, "minItems": 4, "maxItems": 4},
            "kind": {"enum": ["soft_region"]},
            "note": {"type": "string"},
        },
    },
}
# RELAY-SITES 11-09: opt-in per type, reset relays numbered from their site (reset_tree.site_relay_id); absent = visit order
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["reset_relay_names"] = {"enum": ["site"]}
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["relay_sites"] = {"type": "object", "additionalProperties": {"type": "array", "items": {"type": "number"}, "minItems": 2, "maxItems": 2}}
# QC-GLUE 11-25: opt-in per type placement clusters (logic_cluster.py): odb region + group, GPL/DPL fence; absent = byte-identical kits
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["logic_cluster_rects_um"] = {"type": "array", "minItems": 1, "items": {
    "type": "object", "additionalProperties": False, "required": ["name", "patterns", "rect_um"], "properties": {
        "name": {"type": "string"}, "patterns": {"type": "array", "minItems": 1, "items": {"type": "string"}},
        "rect_um": {"type": "array", "minItems": 4, "maxItems": 4, "items": {"type": "number"}}}}}
# Opt-in post-landing, pre-GPL receive-ring logic regions with native bit-role paths.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["receive_ring_depth"] = {
    "type": "object", "additionalProperties": False, "required": ["version", "regions", "source_bins"],
    "properties": {
        "version": {"const": 1},
        "regions": {"type": "array", "minItems": 1, "items": {
            "type": "object", "additionalProperties": False, "required": ["name", "ring", "rect_um", "capacity_um2"],
            "properties": {
                "name": {"type": "string"}, "ring": {"type": "string"},
                "rect_um": {"type": "array", "items": {"type": "number"}, "minItems": 4, "maxItems": 4},
                "capacity_um2": {"type": "number", "exclusiveMinimum": 0},
            },
        }},
        "source_bins": {"type": "array", "minItems": 1, "items": {
            "type": "object", "additionalProperties": False, "required": ["key", "required_um2", "picks"],
            "properties": {
                "key": {"type": "array", "items": {"type": "integer", "minimum": 0}, "minItems": 2, "maxItems": 2},
                "required_um2": {"type": "number", "exclusiveMinimum": 0},
                "picks": {"type": "array", "minItems": 1, "items": {
                    "type": "object", "additionalProperties": False, "required": ["region", "anchor", "path", "area_um2"],
                    "properties": {
                        "region": {"type": "string"}, "area_um2": {"type": "number", "exclusiveMinimum": 0},
                        "anchor": {"type": "array", "prefixItems": [
                            {"type": "integer", "minimum": 0}, {"enum": ["storage", "read"]},
                            {"type": "integer", "minimum": 0},
                        ], "minItems": 3, "maxItems": 3},
                        "path": {"type": "array", "minItems": 1, "maxItems": 6, "items": {
                            "type": "array", "items": {"type": "string"}, "minItems": 2, "maxItems": 2,
                        }},
                    },
                }},
            },
        }},
    },
}
# RANK-SEAT 11-22 (FABLE-FIX-S81-COL-RANKSEAT; kit_istations rank_sites_lines / rs_rank_line): opt-in per type, every bit of a wide
# register rank (key = register name without its last [bit]) FIRM on the line line_um, bit 0 first (asc); absent = byte-identical kits
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["relay_rank_sites"] = {"type": "object", "additionalProperties": {
    "type": "object", "additionalProperties": False, "required": ["line_um"], "properties": {
        "line_um": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "array", "items": {"type": "number"}, "minItems": 2, "maxItems": 2}},
        "order": {"enum": ["asc", "desc"]}, "note": {"type": "string"}}}}
# KV-PCIN-R2 12-03 (opt-in, class MERGED-TRANSPORT-COPY): ot_dp_dly instance-name regexes emitted as ot_dp_dly_keep in the
# private kit copy of the bound module (bind.py kit-rtl -> kit_transport_keep.py; 0 added cycles); absent = byte-identical
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["transport_keep"] = {
    "type": "array", "items": {"type": "string", "minLength": 1}}
# SLE-CTL-RTL 12-22 (opt-in, class PAD-LOOKAHEAD): soft leaves with a look-ahead form that hold the last `pre` stages of the
# R8 pad in front of them, in the private kit copy of the bound module (bind.py kit-rtl -> kit_pad_lookahead.py; pad + leaf
# depth unchanged, 0 added cycles); nc = how many low bits of the leaf's split port are early; absent = byte-identical
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["pad_lookahead"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["inst", "pre"], "properties": {
        "inst": {"type": "string", "minLength": 1}, "pre": {"type": "integer", "minimum": 1},
        "nc": {"type": "integer", "minimum": 1}, "note": {"type": "string"}}}}

# S81-LNB-1 11-08 (opt-in, class LN-BROADCAST): per-lane kept copies of the S81 vp coefficient words and per-lane reset
# relay bits in the private kit copy of the bound module (bind.py kit-rtl -> kit_ln_copies.py; 0 added cycles)
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["ln_copies"] = {
    "type": ["boolean", "object"], "additionalProperties": False, "properties": {
        "cf": {"type": "boolean"}, "relay": {"type": "boolean"}, "mem": {"type": "string", "minLength": 1},
        "relay_inst": {"type": "string", "minLength": 1}, "lane_re": {"type": "string", "minLength": 1}}}

# KV-HG-SPLIT-1 11-12 (opt-in): soft instances of a module that is also a hard core master of the type get a kit-local
# renamed exact copy (bind.py kit-rtl -> soft_clone.py; 0 added cycles); absent = byte-identical kits
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["soft_clones"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False,
                               "required": ["physical_inst", "base", "master"],
                               "properties": {"physical_inst": {"type": "string",
                                                                "pattern": "^u_bound\\.[A-Za-z_][A-Za-z0-9_]*$"},
                                              "base": {"type": "string", "minLength": 1},
                                              "master": {"type": "string", "minLength": 1}}}}

# Private opt-in actual-LEF entry geometry. No default OBS exemption.
_CLOCK_ENTRY_ACCESS = {
    "type":"object", "additionalProperties":False, "required":["pin","footprints_um"],
    "properties":{"pin":{"type":"string","minLength":1},
                  "footprints_um":{"type":"object","additionalProperties":False,
                    "required":["M5","M6","M7"],"properties":{
                        layer:{"type":"array","minItems":1,"items":{
                            "type":"array","minItems":4,"maxItems":4,"items":{"type":"number"}}}
                        for layer in ("M5","M6","M7")}}}}
# One entry (DIE-QC-91) or, for a core with several clock root pins (DIE-S81-85 11-09), one entry per declared root
# pin: check.py proves every listed pin by its own footprint (no pin is exempted by another's entry).
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["hard_cores"]["items"]["properties"]["clock_entry_access"] = {
    "type": ["object", "array"], "additionalProperties": False, "required": ["pin", "footprints_um"],
    "properties": _CLOCK_ENTRY_ACCESS["properties"], "minItems": 1, "items": _CLOCK_ENTRY_ACCESS}

# DIE-S81-85 11-09 (T51 native split class fix 2): an ft slot whose stations are registers of hard children of the type
# (a native split: the parent holds no register) names those children; check.py geometry accepts the slot's stations
# inside them, and check_cuts carries the slot's crossing bits inside a named child on that child's own routing
# (bounded by the child's own signal ports) instead of parent tracks over its OBS.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["ft_slots"]["items"]["properties"]["stations_in"] = {
    "type": "array", "minItems": 1, "uniqueItems": True, "items": _name}
# FABLE-FIX-S81-LEAF-TAPHOLD 11-22 (HOLDFORM-1 for ft slots; opt-in, absent / 0 = no change): N kept HB4xp67 per bit (data + epoch) in
# front of the slot's FIRST station (gen_rtl.ot_dp_hd, instance u_hdly_<slot>_i, dont_touch in the kit): the structural pad of a plain
# (unlanded, vclk) ft input under the seam in_min contract.  S81 leaf t39 GRT DB: 1,980 of 2,578 input-port FF hold ends are ft2_i / ft3_i /
# ft4_i -> station 0 (ws -97 at the bound vclk), which the in-flow ECO repair pads at ~2 cells per 25 s iteration.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["ft_slots"]["items"]["properties"]["hold_hb4"] = {
    "type": "integer", "minimum": 0, "maximum": 8}
# OPUS-FIX-S81-LEAF-TAPHOLD-R2 11-23 (opt-in, absent / false = no change): the slot's spare plan bits (bound narrower than the plan
# slot on both sides, bind kit-rtl spare station chain) get the same hold_hb4 pad in front of their first station.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["ft_slots"]["items"]["properties"]["hold_hb4_spare"] = {
    "type": "boolean"}

# DIE-S81-85 11-09 (class fix 1): clock.child_root_taps = a soft parent with 0 flip-flops whose explicit type taps land
# on hard-child clock root pins (taps.child_root_tap_sites); each such tap carries lands_on.
_CK = SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]
_CK["child_root_taps"] = {"type": "object", "additionalProperties": False, "required": ["parent_ffs", "rule"],
                          "properties": {"parent_ffs": {"const": 0}, "rule": {"type": "string", "minLength": 1},
                                         "forwarded_roots": {"type": "array", "items": _name}}}
_CK["taps"]["items"]["properties"]["lands_on"] = {
    "type": "array", "minItems": 1, "items": {"type": "object", "additionalProperties": False, "required": ["pin", "xy"],
                                              "properties": {"pin": {"type": "string", "minLength": 3}, "xy": _xy}}}


def _check(v, s, path, errs):
    """Minimal draft-2020-12 subset (type, const, enum, required, properties, additionalProperties, items, min/max*,
    pattern, minLength, minProperties).  No external dependency, so it runs on every fleet host."""
    import re
    if "const" in s and v != s["const"]:
        errs.append(f"{path}: must be {s['const']!r}")
        return
    if "enum" in s and v not in s["enum"]:
        errs.append(f"{path}: {v!r} not in {s['enum']}")
        return
    t = s.get("type")
    ok = {"object": lambda x: isinstance(x, dict), "array": lambda x: isinstance(x, list),
          "string": lambda x: isinstance(x, str), "boolean": lambda x: isinstance(x, bool),
          "integer": lambda x: isinstance(x, int) and not isinstance(x, bool),
          "number": lambda x: isinstance(x, (int, float)) and not isinstance(x, bool),
          "null": lambda x: x is None}          # clock.zl_lockup.<T>.guard ["string", "null"] (station_rule seams)
    if t and not any(ok[x](v) for x in (t if isinstance(t, list) else [t])):
        errs.append(f"{path}: expected {t}, got {type(v).__name__}")
        return
    if isinstance(t, list):
        t = next(x for x in t if ok[x](v))
    if t == "object":
        for r in s.get("required", ()):
            if r not in v:
                errs.append(f"{path}: missing '{r}'")
        if len(v) < s.get("minProperties", 0):
            errs.append(f"{path}: needs >= {s['minProperties']} entries")
        props = s.get("properties", {})
        addl = s.get("additionalProperties", True)
        for k, x in v.items():
            if k in props:
                _check(x, props[k], f"{path}.{k}", errs)
            elif addl is False:
                errs.append(f"{path}: unknown key '{k}'")
            elif isinstance(addl, dict):
                _check(x, addl, f"{path}.{k}", errs)
    elif t == "array":
        if len(v) < s.get("minItems", 0):
            errs.append(f"{path}: needs >= {s['minItems']} items")
        if "maxItems" in s and len(v) > s["maxItems"]:
            errs.append(f"{path}: needs <= {s['maxItems']} items")
        if "items" in s:
            for i, x in enumerate(v):
                _check(x, s["items"], f"{path}[{i}]", errs)
    elif t == "string":
        if len(v) < s.get("minLength", 0):
            errs.append(f"{path}: empty")
        if "pattern" in s and not re.search(s["pattern"], v):
            errs.append(f"{path}: {v!r} does not match {s['pattern']}")
    elif t in ("number", "integer"):
        if "minimum" in s and v < s["minimum"]:
            errs.append(f"{path}: {v} < {s['minimum']}")
        if "maximum" in s and v > s["maximum"]:
            errs.append(f"{path}: {v} > {s['maximum']}")
        if "exclusiveMinimum" in s and v <= s["exclusiveMinimum"]:
            errs.append(f"{path}: {v} <= {s['exclusiveMinimum']}")


# HBM-MU-QUAD-3: PATH-HBM R8-R13 station-model keys (hbm_r11_delta / hbm_mu_quad pack), accepted only with the
# top-level opt-in "station_model_keys": true.  serial_k = registered beats of one word (bits = ceil(bits_parallel /
# serial_k), the serialised wire count); r9_segments = hub segment of the two ends; r9_share = face share;
# r10 = face-pin interval record; r10_we_chain / r11_cc_serial / r13_face_affine = model flags; r13 = R13 class.
STATION_MODEL_PROPS = {
    "serial_k": {"type": "integer", "minimum": 1},
    "bits_parallel": {"type": "integer", "minimum": 1},
    "r9_segments": {"type": "array", "items": {"type": "integer", "minimum": 0}, "minItems": 2, "maxItems": 2},
    "r9_share": {"type": "number", "minimum": 0, "maximum": 1},
    "r10": {"type": "object", "required": ["face", "fend", "bus"], "additionalProperties": False,
            "properties": {"face": {"enum": list(FACES)}, "fend": {"enum": ["from", "to"]}, "bus": {"type": "string"},
                           "ivx": _win, "ivy": _win, "pin_frac": {"type": "number", "minimum": 0, "maximum": 1},
                           "bcast": {"type": "boolean"}}},
    "r10_we_chain": {"type": "boolean"},
    "r11_cc_serial": {"type": "boolean"},
    "r13": {"enum": ["mcast", "in_surplus", "soft_glue"]},
    "r13_face_affine": {"type": "boolean"},
}
_SCHEMA_STATION_MODEL = None


def _schema_station_model():
    """SCHEMA with STATION_MODEL_PROPS added to partition_types.*.internal_stations[] (built once)."""
    global _SCHEMA_STATION_MODEL
    if _SCHEMA_STATION_MODEL is None:
        import copy
        sc = copy.deepcopy(SCHEMA)
        it = sc["properties"]["partition_types"]["additionalProperties"]["properties"]["internal_stations"]["items"]
        it["properties"].update(copy.deepcopy(STATION_MODEL_PROPS))
        _SCHEMA_STATION_MODEL = sc
    return _SCHEMA_STATION_MODEL


def station_model_errors(obj):
    """Consistency of the opt-in station-model keys: serial_k and bits_parallel come together and
    bits == ceil(bits_parallel / serial_k) (the serialised beats carry exactly the parallel word)."""
    errs = []
    for tn, t in obj.get("partition_types", {}).items():
        for i, e in enumerate(t.get("internal_stations", [])):
            k, bp = e.get("serial_k"), e.get("bits_parallel")
            if (k is None) != (bp is None):
                errs.append(f"partition type {tn}: internal_stations[{i}]: serial_k and bits_parallel must be given "
                            "together")
            elif k is not None and "bits" in e and e["bits"] != -(-bp // k):
                errs.append(f"partition type {tn}: internal_stations[{i}]: bits {e['bits']} != ceil(bits_parallel "
                            f"{bp} / serial_k {k}) = {-(-bp // k)}")
    return errs


def valid_dpl_window_cap(value):
    """Only explicit false or a finite nonnegative JSON number in the generator's float range."""
    if value is False:
        return True
    return (isinstance(value, (int, float)) and not isinstance(value, bool)
            and 0 <= value <= sys.float_info.max)


def validate_structure(obj):
    errs = []
    opt = isinstance(obj, dict) and obj.get("station_model_keys") is True
    _check(obj, _schema_station_model() if opt else SCHEMA, "$", errs)
    # The dependency-free checker does not implement oneOf. Check this field before generation too.
    budgets = obj.get("budgets") if isinstance(obj, dict) else None
    if isinstance(budgets, dict) and "dpl_window_cap_um" in budgets and not valid_dpl_window_cap(budgets["dpl_window_cap_um"]):
        errs.append("$.budgets.dpl_window_cap_um: expected a finite nonnegative number or false")
    if opt and not errs:
        errs += station_model_errors(obj)
    if not errs and isinstance(obj, dict) and any(t.get("pad_landing") for t in obj.get("partition_types", {}).values()):
        try:                                    # HBM-KITIST-1: pad_landing seams must preserve per-bit lane cycles
            from . import kit_istation_forms as _KF
        except ImportError:
            import kit_istation_forms as _KF
        errs += [f"pad_landing: {m}" for m in _KF.pair_problems(obj)]
    id_types = {tn: t for tn, t in obj.get("partition_types", {}).items()
                if any(d.get("parent_id_straps") or d.get("straps") for d in t.get("contents", []) + t.get("hard_cores", []))} if not errs else {}
    if id_types:
        try:
            from .parent_id_straps import type_parent_id_straps
        except ImportError:
            from parent_id_straps import type_parent_id_straps
        for tn, t in id_types.items():
            try:
                type_parent_id_straps(t)
            except ValueError as e:
                errs.append(f"partition type {tn}: {e}")
    if not errs:
        errs += _id_strap_errors(obj)
    return errs


def _id_strap_errors(obj):
    """HEAD-BIND-4: partition ID straps = approved strap_* port + exact width; every instance of a declaring type gives
    exactly one value per declared strap, fitting its width; instances of other types give none."""
    try:
        from . import parent_id_straps as PID
    except ImportError:
        import parent_id_straps as PID
    errs, decl = [], {}
    for tn, t in obj.get("partition_types", {}).items():
        d = {}
        for s in t.get("id_straps", []):
            n, w = s["name"], s["width"]
            expected_width = PID.PHYSICAL_ID_WIDTHS.get(n)
            if n == PID.VQ_SID_PARENT_STRAP:
                child = PID.type_parent_id_straps(t).get(PID.VQ_SID_BOUND_LEAF, {})
                expected_width = child.get("sid", {}).get("width")
            if expected_width != w:
                errs.append(f"partition type {tn}: id_strap {n} width {w}: not an approved ID strap of that width "
                            f"(parent_id_straps.PHYSICAL_ID_WIDTHS)")
            if n in d:
                errs.append(f"partition type {tn}: id_strap {n} declared twice")
            d[n] = w
        decl[tn] = d
    for p in obj.get("partitions", []):
        d = decl.get(p.get("type"), {})
        v = p.get("id_straps", {})
        if set(v) != set(d):
            errs.append(f"partition {p.get('name')}: id_straps {sorted(v)} != type {p.get('type')} declared {sorted(d)}")
            continue
        for n, x in v.items():
            if x >= 1 << d[n]:
                errs.append(f"partition {p.get('name')}: id_strap {n}={x} does not fit {d[n]} bits")
    try:
        from .pin_entry_phase import plan_errors
    except ImportError:
        from pin_entry_phase import plan_errors
    return errs + plan_errors(obj)


# ------------------------------------------------------------------------------------------------------- loader
def _ft_hop_map(raw, key, type_name):
    lk = ((raw or {}).get("clock") or {}).get("ft_hop_lockup") or {}
    return {s: {int(k): v for k, v in m.items()} for s, m in ((lk.get(key) or {}).get(type_name) or {}).items()}


def ft_hop_latch_tap(raw, type_name):
    """HBM-VSN-XTAP-2 11-11 form A' (DIE-HBM-100): {slot: {k: "launch"|"capture"}} the clock tap of the ft hop lockup
    latch u_fl_<slot>_<face>_<k> of `type_name` (plan clock.ft_hop_lockup.tap).  "launch" = the default (clock_taps.tcl
    follow-D pass; it also overrides a die-default capture regex such as u_fl_L201x, 11-12); "capture" = hung on its
    capture station's tap.  Rule: the EARLIER tap of the pair (per-pair paper
    check on routed STA), so latch -> capture gets T/2 + |skew|.  Absent = {} (no change)."""
    return _ft_hop_map(raw, "tap", type_name)


def ft_hop_latch_frac(raw, type_name):
    """HBM-VSN-XTAP-2 11-11 form A': {slot: {k: f}} latch site launch + f * (capture - launch) of the ft hop lockup
    latch (plan clock.ft_hop_lockup.latch_frac, 0 < f <= 1; face_flops.tcl).  f near 1 = capture-biased: the long wire
    goes into the full-cycle launch -> latch leg (time borrow through the open latch).  Absent = {} (the midpoint)."""
    return _ft_hop_map(raw, "latch_frac", type_name)


def ft_hop_latch_hops(raw, type_name):
    """HBM-VSN-XTAP-2 11-12 (DIE-HBM-100 option B): {slot: [k]} the ONLY ft hops k -> k+1 of `type_name` that carry the
    ft_hop_lockup latch (plan clock.ft_hop_lockup.hops[type]); None = the type is not listed = every hop (TYPE-SAFE-1).
    For types whose type-level latch would push the kit past the cell cap: the paper check lists the cross-tap hops."""
    lk = ((raw or {}).get("clock") or {}).get("ft_hop_lockup") or {}
    m = (lk.get("hops") or {}).get(type_name)
    return None if m is None else {s: sorted({int(k) for k in ks}) for s, ks in m.items()}


def ft_hop_latched(raw, type_name, slot, k):
    """True when hop k -> k+1 of ft slot `slot` of a lockup type carries the latch (ft_hop_latch_hops; None = all)."""
    m = ft_hop_latch_hops(raw, type_name)
    return m is None or int(k) in m.get(slot, [])


def ft_hop_xtap(raw, type_name, slot):
    """HBM-VSN-XTAP 11-11 (COORD 04:18, tools/die_plan/ft_xtap.py): sorted hop indices k of ft slot `slot` of
    `type_name` whose hop k -> k+1 crosses clock taps and so carries a full-cycle hop flop u_fx_* (+1 register stage
    each) instead of the ft_hop_lockup latch.  Plan clock.ft_hop_lockup.xtap_flop {type: {slot: [k]}}; absent = []."""
    lk = ((raw or {}).get("clock") or {}).get("ft_hop_lockup") or {}
    return sorted({int(k) for k in ((lk.get("xtap_flop") or {}).get(type_name) or {}).get(slot, [])})


def built_station_extra(raw, type_name, slot):
    """stations of ft slot `slot` of `type_name` already built beyond plan ft_slots[].stations (0 when none)"""
    return int(((raw.get("built_station_extra") or {}).get(type_name) or {}).get(slot, 0))


class Plan:
    """Loaded plan with defaults filled and lookup helpers.  `raw` is the JSON exactly as read."""

    def __init__(self, raw, path=None):
        self.raw = raw
        self.path = path
        d = raw["die"]
        self.die = d
        self.name = d["name"]
        self.W, self.H = d["outline_um"]
        # signal hop: die.reach_um capped at the 405-um M4-M7 figure (ruling 9.3; check.py WARNs on a larger value)
        self.die_reach_um = float(d["reach_um"])
        self.reach = min(self.die_reach_um, SIGNAL_REACH_UM)
        self.rep_um = float(d.get("rep_um", 450.0))
        self.grid = float(d.get("grid_um", GRID_UM))
        self.layers = {L["name"]: L for L in d.get("layers", ASAP7_LAYERS)}
        if is_stack13_die(d.get("layer_budget")):
            for L in STACK13_LAYERS:
                self.layers.setdefault(L["name"], L)
            for L in STACK13_SIGNAL_EXC:        # the lattice / pitch checks see M10/M11 only if the plan uses them
                if stack13_lists_layer(d.get("layer_budget"), L["name"]):
                    self.layers.setdefault(L["name"], L)
        _org = (d.get("pg") or {}).get("pin_band_origins_um")
        if _org:        # GENBUG: opt-in extra stripe-band phases for the face-pin spreader (copy: ASAP7_LAYERS is shared)
            self.layers = {n: (dict(L, pg_origins=tuple(float(o) for o in _org)) if n in PART_PG_BANDS else L) for n, L in self.layers.items()}
        self.layer_budget = dict(DEFAULT_LAYER_BUDGET, **d.get("layer_budget", {}))
        self.types = raw["partition_types"]
        self.parts = {p["name"]: p for p in raw["partitions"]}
        self.ports = {p["id"]: self._resolve_port(p) for p in raw["ports"]}
        self.lanes = {l["id"]: l for l in raw["lanes"]}
        self.clock = dict(DEFAULT_CLOCK, **raw.get("clock", {}))
        if "common_latency_ps" in self.clock:       # R4 owner rule: the ONE die-wide target is the insertion every
            self.clock["insertion_ps"] = float(self.clock["common_latency_ps"])   # kit balances to + vclk latency
        self.reset = dict(DEFAULT_RESET, **raw.get("reset", {}))
        self.budgets = dict(DEFAULT_BUDGETS, **raw.get("budgets", {}))
        self._separate_landing_pins()
        self.clk_land_clear_ledger = []
        self._clear_clock_landings()

    def _clear_clock_landings(self):
        """C-CLK-LAND-OBS 11-26: plan flag clk_land_clear {"enable": 1} (default off): clock taps, reserved die clock sites and relay seats
        inside a hard macro body / halo / OBS stack are re-sited in P.types (clk_land_clear.py); raw stays exactly as read.  Flag absent:
        nothing runs and P.types stays raw["partition_types"]."""
        v = self.raw.get("clk_land_clear")
        if not (isinstance(v, dict) and v.get("enable")):
            return
        if str(Path(__file__).resolve().parent) not in sys.path:
            sys.path.append(str(Path(__file__).resolve().parent))
        import clk_land_clear as CLC
        self.types = dict(self.types)
        self.clk_land_clear_ledger = CLC.apply(self.types, self.raw, self.path, P=self)

    def _separate_landing_pins(self):
        """DIE-QC-67 PINDUP 11-03: two landing pins of a type on one site abort global route (GRT-0080).  Every tool
        sees the separated sites through P.types; raw stays exactly as read, so plan digests and hashes do not move.
        A plan without such a pair keeps P.types is raw["partition_types"], byte-identical."""
        hit = [tn for tn, t in self.types.items() if t.get("clock", {}).get("landing_contract", {}).get("pins")]
        if not hit:
            return
        if str(Path(__file__).resolve().parent) not in sys.path:
            sys.path.append(str(Path(__file__).resolve().parent))
        import landing_contract as LC
        hit = [tn for tn in hit if LC.overlapping_pins(self, self.types[tn])]
        if hit:
            types = dict(self.types)
            self.types = types
            for tn in sorted(hit):
                moved = LC.separate_pins(self, tn)
                if moved is not None:       # None: every flagged pin is view-fixed and its pair passes or is waived: the type stays as read
                    types[tn] = moved

    # -- port geometry from the type's bus declaration
    def _type_geom(self, part, bus):
        """(type face, window, layers, order) declared on the partition's type for `bus`, or None."""
        if part == DIE_PART or part not in self.parts or self.parts[part]["type"] not in self.types:
            return None
        t = self.types[self.parts[part]["type"]]
        for b in t.get("buses", []):
            if b["name"] == bus and "window_um" in b and "face" in b and "layers" in b:
                return b["face"], b["window_um"], b["layers"], b.get("order", "lsb_low")
        for s_ in t.get("ft_slots", []):
            for sfx, fk, wk in (("_i", "in_face", "in_window_um"), ("_o", "out_face", "out_window_um")):
                if bus == s_["name"] + sfx and wk in s_:
                    stem = "in" if sfx == "_i" else "out"
                    lays = s_.get(stem + "_layers", s_.get("layers"))
                    if lays:
                        return s_[fk], s_[wk], lays, s_.get(stem + "_order", s_.get("order", "lsb_low"))
        return None

    def type_pin_um(self, tn, bus):
        """PIN-NORM: the explicit per-pin coordinates of type bus `bus` (type frame, along its face); None without them."""
        for b in self.types.get(tn, {}).get("buses", []):
            if b["name"] == bus:
                return b.get("pin_um")
        return None

    def geom_to_die(self, part, g):
        """type-frame (face, window, layers, order) -> die-frame (face, window, layers, order) for one instance."""
        tf, (a, b), lays, order = g
        p = self.parts[part]
        w, h = self.types[p["type"]]["outline_um"]
        o = p.get("orient", "R0")
        df = self.die_face(part, tf)
        if tf in "EW":
            base, ext, flip = p["origin_um"][1], h, o in ("MX", "R180")
        else:
            base, ext, flip = p["origin_um"][0], w, o in ("MY", "R180")
        if flip:
            a, b = ext - b, ext - a
            order = "lsb_high" if order == "lsb_low" else "lsb_low"
        return df, [round(base + a, 6), round(base + b, 6)], list(lays), order

    def port_geom_from(self, pr, side):
        g = self._type_geom(pr[side]["part"], pr[side]["bus"])
        if g is None:
            return None
        df, win, lays, order = self.geom_to_die(pr[side]["part"], g)
        if side == "dst" and pr["src"]["part"] != DIE_PART:
            df = OPP[df]
        return df, win, lays, order

    def _resolve_port(self, pr):
        if all(k in pr for k in ("face", "layers", "window_um")):
            return pr
        for side in ("src", "dst"):
            try:
                g = self.port_geom_from(pr, side)
            except (KeyError, TypeError):
                g = None
            if g:
                q = dict(pr)
                q.setdefault("face", g[0])
                q.setdefault("window_um", g[1])
                q.setdefault("layers", g[2])
                q.setdefault("order", g[3])
                q["_geom_from"] = side
                return q
        return pr

    # -- partitions
    def ptype(self, part):
        return self.types[self.parts[part]["type"]]

    def orient(self, part):
        return self.parts[part].get("orient", "R0")

    def channel_of(self, pid):
        """the planned die.channels entry carrying port pid (or None = abutted)."""
        if not hasattr(self, "_chan_of"):
            self._chan_of = {}
            for c in self.die.get("channels", []):
                for q in c.get("ports", []):
                    self._chan_of[q] = c
        return self._chan_of.get(pid)

    def channel_rect(self, c):
        """rect of a channel: rect_um, or the gap between its two partitions' facing faces."""
        if "rect_um" in c:
            return tuple(c["rect_um"])
        a, b = (self.rect(n) for n in c["between"])
        if a[2] <= b[0] + 1e-6 or b[2] <= a[0] + 1e-6:          # side by side: vertical channel
            l, r = (a, b) if a[2] <= b[0] + 1e-6 else (b, a)
            return (l[2], max(l[1], r[1]), r[0], min(l[3], r[3]))
        lo, hi = (a, b) if a[3] <= b[1] + 1e-6 else (b, a)
        return (max(lo[0], hi[0]), lo[3], min(lo[2], hi[2]), hi[1])

    def rect(self, part):
        """placed bbox in the die frame: (x0, y0, x1, y1)."""
        if part == DIE_PART:
            return (0.0, 0.0, float(self.W), float(self.H))
        p = self.parts[part]
        w, h = self.ptype(part)["outline_um"]
        x0, y0 = p["origin_um"]
        return (x0, y0, x0 + w, y0 + h)

    def to_die(self, part, pt):
        """type-frame point -> die frame."""
        p = self.parts[part]
        w, h = self.ptype(part)["outline_um"]
        x, y = pt
        o = self.orient(part)
        X, Y = {"R0": (x, y), "MX": (x, h - y), "MY": (w - x, y), "R180": (w - x, h - y)}[o]
        return (p["origin_um"][0] + X, p["origin_um"][1] + Y)

    def to_type(self, part, pt):
        """die-frame point -> type frame (the four orients are involutions)."""
        p = self.parts[part]
        w, h = self.ptype(part)["outline_um"]
        x, y = pt[0] - p["origin_um"][0], pt[1] - p["origin_um"][1]
        o = self.orient(part)
        return {"R0": (x, y), "MX": (x, h - y), "MY": (w - x, y), "R180": (w - x, h - y)}[o]

    def type_face(self, part, die_face):
        """die-frame face of a placed partition -> face in its type frame."""
        o = self.orient(part)
        if o in ("MX", "R180") and die_face in "NS":
            return OPP[die_face]
        if o in ("MY", "R180") and die_face in "EW":
            return OPP[die_face]
        return die_face

    def type_top_layer(self, tn):
        """highest pin / route layer of a type: partition_signal_max, raised by its face_layers (M8 faces)."""
        top = self.layer_budget["partition_signal_max"]
        for ls in self.types[tn].get("face_layers", {}).values():
            for ln in ls:
                if int(ln[1:]) > int(top[1:]):
                    top = ln
        return top

    def die_face(self, part, type_face):
        return self.type_face(part, type_face)   # involution

    def buses(self, part):
        """{bus name: dict(dir, width, kind, slot?)} incl. the _i/_o buses of every ft slot."""
        if part == DIE_PART:
            return None
        tn = self.parts[part]["type"]
        if not hasattr(self, "_bus_cache"):
            self._bus_cache = {}
        if tn not in self._bus_cache:
            self._bus_cache[tn] = self._type_buses(tn)
        return self._bus_cache[tn]

    def _type_buses(self, tn):
        t = self.types[tn]
        out = {b["name"]: dict(b) for b in t.get("buses", [])}
        for s in t.get("ft_slots", []):
            out[s["name"] + "_i"] = dict(name=s["name"] + "_i", dir="in", width=s["width"], kind="data",
                                         slot=s["name"], face=s["in_face"])
            out[s["name"] + "_o"] = dict(name=s["name"] + "_o", dir="out", width=s["width"], kind="data",
                                         slot=s["name"], face=s["out_face"])
        return out

    def spare_ends(self, part):
        """UNIFY-TOOLS-0300: the declared spare bus ends of a superset-type instance (partitions[].spare_ends; an ft slot
        name stands for both its _i and _o), as plan bus names.  Empty for every other partition."""
        if part == DIE_PART or part not in self.parts:
            return frozenset()
        out = set()
        for n in self.parts[part].get("spare_ends", []):
            out |= {n + "_i", n + "_o"} if self.slot(part, n) is not None else {n}
        return frozenset(out)

    def slot(self, part, name):
        for s in self.ptype(part).get("ft_slots", []):
            if s["name"] == name:
                return s
        return None

    # -- ports
    def port_pins(self, pid):
        """[(bit, layer, die coordinate along the face)].  A port whose geometry comes from a TYPE declaration gets its
        pins computed in that type's frame and transformed to the die: the pin table is a property of the type, so
        every instance (any orient, any lattice origin) carries the identical hardened pins."""
        pr = self.ports[pid]
        side = pr.get("_geom_from")
        if not side:
            return pin_positions(dict(pr, pg_free=True) if self.port_pg_free(pr) else pr, self.layers)
        part = pr[side]["part"]
        tf, win, lays, order = self._type_geom(part, pr[side]["bus"])
        tp = dict(pr, face=tf, window_um=win, layers=lays, order=order)
        if self.port_pg_free(pr):
            tp["pg_free"] = True          # QC-PHY-1 11-14 (COORD, either end): the macro's own pins are fixed; no PG keep-out
        tp.pop("segments", None)          # type-declared geometry is one window (segments are die-frame port data)
        xy = self.type_pin_um(self.parts[part]["type"], pr[side]["bus"])
        if xy is not None:
            tp["pin_um"] = xy
        p = self.parts[part]
        w, h = self.types[p["type"]]["outline_um"]
        o = p.get("orient", "R0")
        if tf in "EW":
            base, ext, flip = p["origin_um"][1], h, o in ("MX", "R180")
        else:
            base, ext, flip = p["origin_um"][0], w, o in ("MY", "R180")
        return sorted((b, ln, round(base + (ext - c if flip else c), 6)) for b, ln, c in pin_positions(tp, self.layers))

    def port_pg_free(self, pr):
        """QC-PHY-1: True when EITHER end of the port is a full-area hard IP instance (COORD 11-14 option b): the macro's pins
        are fixed physical facts, so the port's window on both sides (the neighbour's too) ignores the partition PG keep-out."""
        for side in ("src", "dst"):
            e = pr.get(side) or {}
            part = e.get("part")
            if part and part != DIE_PART and part in self.parts and self.parts[part]["type"] in self.types \
                    and full_area_hard_ip(self.types[self.parts[part]["type"]]):
                return True
        return False

    def port_point(self, pid):
        """centre of the port window on its face, die frame."""
        pr = self.ports[pid]
        x0, y0, x1, y1 = self.rect(self.face_part(pid))
        f = pr["face"]
        c = (pr["window_um"][0] + pr["window_um"][1]) / 2.0
        return {"E": (x1, c), "W": (x0, c), "N": (c, y1), "S": (c, y0)}[f]

    def face_part(self, pid):
        """the partition whose face `face` names: src, or dst when src is the die boundary."""
        pr = self.ports[pid]
        return pr["src"]["part"] if pr["src"]["part"] != DIE_PART else pr["dst"]["part"]

    # -- lanes
    def lane_crossings(self, lid):
        """[(part, slot, in_port, out_port)] for every partition the lane crosses (between consecutive ports)."""
        ln = self.lanes[lid]
        out = []
        for a, b in zip(ln["ports"], ln["ports"][1:]):
            pa, pb = self.ports[a], self.ports[b]
            part = pa["dst"]["part"]
            slot = pa["dst"]["bus"][:-2] if pa["dst"]["bus"].endswith("_i") else None
            out.append((part, slot, a, b))
        return out

    def latency_groups(self):
        """R8: [(name, kind, [lanes])]: the plan's latency_groups (bus groups from BINDER2) + automatic replica groups
        (lanes from one source bus into the same destination type + bus on different partitions)."""
        out = [(g["name"], g.get("kind", "bus"), list(g["lanes"])) for g in self.raw.get("latency_groups", [])]
        rep = {}
        for lid, ln in self.lanes.items():
            a, b = self.ports[ln["ports"][0]], self.ports[ln["ports"][-1]]
            if b["dst"]["part"] == DIE_PART:
                continue
            key = (a["src"]["part"], a["src"]["bus"], self.parts[b["dst"]["part"]]["type"], b["dst"]["bus"])
            rep.setdefault(key, []).append(lid)
        for (sp, sb, dt, db), lids in sorted(rep.items()):
            if len(lids) > 1:
                out.append((f"replica:{sp}.{sb}->{dt}.{db}", "replica", sorted(lids)))
        return out

    def landed_skew(self):
        """LANDED BUNDLES (COORD rule 10-23, r8.py doc): a latency group of kind `landed` = the lanes of one bundle
        that lands in ONE forwarded-clock landing ring with one K strap (window = ring depth D cycles, default 4).  The
        bundle arrives at ONE group depth (lane_pads pads every lane to the slowest, as a bus group); its natural
        per-lane spread must stay under the landing window margin D - 1, else the bundle cannot land coherently and the
        stations must be re-planned.  Returns [message] for every landed group over the margin."""
        bad = []
        for g in self.raw.get("latency_groups", []):
            if g.get("kind") != "landed" or not all(l in self.lanes for l in g["lanes"]):
                continue
            nat = {l: self.lane_natural(l)["cycles"] for l in g["lanes"]}
            d = g.get("window", 4)
            if max(nat.values()) - min(nat.values()) > d - 1:
                bad.append(f"landed group {g['name']}: natural lane spread {max(nat.values()) - min(nat.values())} "
                           f"cycles {nat} > landing window margin {d - 1} (re-plan the stations so the bundle lands "
                           "in one window)")
        return bad

    def lane_pads(self):
        """Receiver pads for declared lane-age floors and R8 alignment across overlapping groups."""
        if getattr(self, "_pads", None) is not None:
            return self._pads
        nat = {lid: self.lane_natural(lid)["cycles"] for lid in self.lanes}
        cyc = {lid: max(cycles, self.lanes[lid].get("min_cycles", 0)) for lid, cycles in nat.items()}
        groups = [g for g in self.latency_groups() if all(l in self.lanes for l in g[2])]
        for _ in range(len(self.lanes) + 1):
            moved = False
            for _, _, lids in groups:
                m = max(cyc[l] for l in lids)
                for l in lids:
                    if cyc[l] < m:
                        cyc[l], moved = m, True
            if not moved:
                break
        self._pads = {lid: cyc[lid] - nat[lid] for lid in self.lanes}
        return self._pads

    def lane_pad_sites(self, lid):
        """candidate sites of a lane's pad stages, preferred first: the destination in bus, then the source out bus."""
        ln = self.lanes[lid]
        a, b = self.ports[ln["ports"][0]], self.ports[ln["ports"][-1]]
        out = []
        if b["dst"]["part"] != DIE_PART:
            out.append((self.parts[b["dst"]["part"]]["type"], b["dst"]["bus"]))
        if a["src"]["part"] != DIE_PART:
            out.append((self.parts[a["src"]["part"]]["type"], a["src"]["bus"]))
        return out

    def bus_pads(self):
        """R8: ({(type, bus): pad}, [conflicts]).  Pad stages are a TYPE property (hardened once): every lane through
        a (type, bus) site must want the same pad there.  Each padded lane takes its destination in bus, else its
        source out bus; a lane that fits neither is a conflict (split the type, or move the delay with fixed_cycles /
        ft stations)."""
        pads = self.lane_pads()
        want = {}                                  # site -> {lane: pad} for every lane touching the site
        for lid in self.lanes:
            for site in self.lane_pad_sites(lid):
                want.setdefault(site, {})[lid] = None
        chosen, bad, got = {}, [], {lid: 0 for lid in self.lanes}
        for lid in sorted(self.lanes, key=lambda l: (-pads[l], l)):
            need = pads[lid] - got[lid]
            if not need:
                continue
            for site in self.lane_pad_sites(lid):
                if site in chosen:
                    continue
                # a site pads EVERY lane through it: each must still need exactly this much
                if all(pads[o] - got[o] == need for o in want[site]):
                    chosen[site] = need
                    for o in want[site]:
                        got[o] += need
                    break
            else:
                bad.append(f"lane {lid}: pad {need} fits no site {self.lane_pad_sites(lid)} (other lanes of the same "
                           "type bus need a different pad: split the type or move the delay with fixed_cycles)")
        return chosen, bad

    def lane_latency(self, lid):
        """lane_natural() + the R8 group pad: dict(cycles, natural, pad, stations, boundary, faces, fixed)."""
        d = self.lane_natural(lid)
        pad = self.lane_pads()[lid]
        d["natural"], d["pad"] = d["cycles"], pad
        d["cycles"] += pad
        if d.get("beats"):
            d["word_cycles"] = d["cycles"] + d["beats"] - 1     # DEC12 2-beat lanes: the whole word's arrival
        return d

    def lane_natural(self, lid):
        """dict(cycles, stations, boundary, faces, fixed).  cycles = the register stages a lane adds between the source
        leaf and the destination leaf: the source partition's out boundary flop + the stations of every crossed ft
        slot + the destination's in boundary flop (a die-IO end has no partition flop) + fixed_cycles."""
        ln = self.lanes[lid]
        st = 0
        for part, slot, _, _ in self.lane_crossings(lid):
            s = self.slot(part, slot) if slot else None
            st += (int(s.get("stations", 1)) + built_station_extra(self.raw, self.parts[part]["type"], slot)
                   + len(ft_hop_xtap(self.raw, self.parts[part]["type"], slot))) if s else 1
        fixed = int(ln.get("fixed_cycles", 0))
        a, b = self.ports[ln["ports"][0]], self.ports[ln["ports"][-1]]
        bnd = (a["src"]["part"] != DIE_PART) + (b["dst"]["part"] != DIE_PART)
        d = dict(cycles=bnd + st + fixed, stations=st, boundary=bnd, faces=len(ln["ports"]), fixed=fixed)
        if not hasattr(self,"_lane_clock_landing_cycles"):
            import clock_landings
            self._lane_clock_landing_cycles=clock_landings.network_lane_cycles(self.raw)
        landing=self._lane_clock_landing_cycles.get(lid,0)
        if landing:
            d["clock_landing"]=landing
            d["cycles"]+=landing
        if ln.get("beats"):
            d["beats"] = int(ln["beats"])     # word_cycles (cycles + beats - 1) is added by lane_latency()
        return d


def tap_pitch(P, tn):
    """R4 revised: the type's tap GRID pitch (clock.tap_pitch_um, sized from the measured trees) else
    budgets.tap_pitch_um (400).  Also with added sink-anchored taps: the grid stays (CP1 r8 RULING)."""
    ck = P.types[tn].get("clock", {})
    p = float(ck.get("tap_pitch_um", P.budgets.get("tap_pitch_um", 400.0)))
    # TAP-GRID-2130: clock.tap_grid caps the GRID pitch of a grid-mode type (grid / grid+sinks).  Table types (explicit,
    # grid+explicit, density) keep their grid and names: their pitch limit is the sink-box rule + own bank taps (gen_phys).
    if ck.get("tap_grid") is not None and ck.get("tap_mode", "grid") in ("grid", "grid+sinks", "sinks"):
        p = min(p, float(ck["tap_grid"].get("pitch_um", 300.0)))
    return p


def sink_tap_mode(t):
    """True when the type adds sink-anchored taps to its grid (clock.tap_mode "grid+sinks", or the KV-P6 alias
    "sinks", which since the CP1 r8 RULING no longer replaces the grid)."""
    return t.get("clock", {}).get("tap_mode") in ("grid+sinks", "sinks", "density", "explicit")


def bare_hard(t):
    """a hard type with no hard_cores: a hard wrapper / macro whose clock entry is clock.tap_um."""
    return bool(t.get("hard")) and not t.get("hard_cores")


def bare_hard_single_tap(t):
    """FLOW-20 11-01 (DIE-KV-60 01:21 ASK, COORD ruled): a bare hard wrapper keeps its ONE clock terminal at
    clock.tap_um unless the plan gives it clock.tap_mode "explicit" (taps[] table: clk, clk_t1, ...) or
    "grid+explicit" (clk at tap_um + added_taps clk_t1, ...): then the die clock tool feeds every entry (KV kv3_phy:
    E column / landing ring / origin sinks ~960 um apart, one entry cannot meet the 12.25 arrival contract).  Absent
    tap_mode = unchanged."""
    return bare_hard(t) and t.get("clock", {}).get("tap_mode") not in ("explicit", "grid+explicit")


def tap_grid(P, tn):
    """COORD 10-23 R4: the partition's clock taps, [(port, x, y)] in the type frame (unsnapped).  A grid of
    ceil(w/pitch) x ceil(h/pitch) taps at the cell centres (pitch = budgets.tap_pitch_um, 400), so every sink is
    within ~200 um of a tap.  A type that fits one cell keeps its clock.tap_um.  Tap 0 is the port 'clk', the others
    'clk_t<i>' (row-major from the type's SW corner); the kit connects each flop to its nearest tap (clock_taps.tcl).
    CP1 r8 RULING (COORD 10-23 21:26): the grid is THE method on every die; clock.tap_mode "grid+sinks" (or "sinks")
    only ADDS sink-anchored taps (taps.py) for face-register clusters after the grid taps, numbered on from the grid;
    a sink tap within taps.SEP_UM of a grid tap is dropped (same spine drop)."""
    t = P.types[tn]
    vt = (t.get("clock", {}) or {}).get("view_taps")
    if vt:
        return [(str(n), float(x), float(y)) for n, x, y in vt]
    if bare_hard_single_tap(t):
        # A bare hard macro (e.g. a PHY with registered FDI pins, COORD 10-25 11:31 option B) has ONE physical clock
        # terminal, its LEF/lib clk pin at clock.tap_um: no R4 grid, no sink taps.  Same rule as die_clock.plan_taps,
        # so the die tree, the die top, the kit stand-ins and the binder agree on the macro clock ports.
        xy = t.get("clock", {}).get("tap_um")
        if isinstance(xy, (list, tuple)) and len(xy) == 2:
            return [("clk", float(xy[0]), float(xy[1]))]
    if t.get("clock", {}).get("tap_mode") == "explicit":
        import taps
        return [(n, x, y) for n, x, y, _, _ in taps.explicit_taps(P, tn)]
    if t.get("clock", {}).get("tap_mode") == "grid+explicit":
        import taps
        return [(n, x, y) for n, x, y, _, _ in taps.grid_explicit_taps(P, tn)]
    if t.get("clock", {}).get("tap_mode") == "density":
        import taps
        return [(n, x, y) for n, x, y, _, _ in taps.density_taps(P, tn)]
    out = _grid_taps(P, tn)
    if sink_tap_mode(t):
        import taps
        for _, x, y, _, _ in taps.sink_taps(P, tn):
            if any(abs(x - a) + abs(y - b) < taps.SEP_UM for _, a, b in out):
                continue
            x, y = tap_clear(t, x, y, [(a, b) for _, a, b in out])
            out.append((f"clk_t{len(out)}", x, y))
    return out


def core_taps(P, tn):
    """CP2: the type's EARLY core taps [(port, x, y, tap)] (type frame, unsnapped): clock.taps[] kind 'core' when
    clock.core_taps == 'early', ports clk_c<k> in taps[] order.  A tap names its core (`<inst>`, every clock pin) or one
    clock pin (`<inst>.<pin>`); tap['insertion_ps'] = the core's internal clock latency.  Otherwise []."""
    ck = P.types[tn].get("clock", {}) or {}
    if ck.get("core_taps") != "early":
        return []
    out = []
    for tp in ck.get("taps", []) or []:
        if tp.get("kind") == "core":
            out.append((f"clk_c{len(out)}", float(tp["xy"][0]), float(tp["xy"][1]), tp))
    import core_clock_groups as CG
    out = CG.merge_taps(P, tn, out)
    vc = ck.get("view_core_taps")
    if vc:
        pos = {str(n): (float(x), float(y)) for n, x, y in vc}
        miss = [p for p, *_ in out if p not in pos]
        if miss:
            raise ValueError(f"{tn}: core tap(s) {miss} have no pin in clock.view_core_taps (the view has none: stop)")
        out = [(p, pos[p][0], pos[p][1], tp) for p, _x, _y, tp in out]
    return out


# = gen_phys.FF_TT_INSERTION_RATIO (routed RCX FF/TT pin-register mean ratio); used only when a plan gives no FF value
FF_TT_INSERTION_RATIO = 0.81


def _corner(corner):
    c = str(corner).upper()
    if c not in ("TT", "FF"):
        raise ValueError(f"corner {corner!r}: sign-off is TT setup / FF hold only")
    return c


def type_override_clock(t):
    """S81-TAPROWS 11-15 (COORD r104): the type clock dict when the type carries clock.insertion_target_override and its own
    insertion_ps (col / leaf / serdes 450 types), else None."""
    ck = (t or {}).get("clock") or {}
    ov = ck.get("insertion_target_override")
    if isinstance(ov, dict) and ov.get("reason") and ck.get("insertion_ps") is not None:
        return ck
    return None


def common_latency_ps(P, corner="TT", t=None):
    """the common (pin-register) latency the early taps of a type are priced against, at a corner.  Die: TT clock.insertion_ps;
    FF clock.insertion_ff_ps, absent -> FF_TT_INSERTION_RATIO x TT (250 -> 202.5).  `t` = a partition type: when it carries
    clock.insertion_target_override its OWN budget is the basis (TT clock.insertion_ps, FF clock.insertion_ff_ps, absent ->
    ratio x TT: 450 -> 364.5); otherwise the die value."""
    ck = type_override_clock(t)
    if ck is not None:
        tt = float(ck["insertion_ps"])
        if _corner(corner) == "TT":
            return tt
        return float(ck.get("insertion_ff_ps", round(FF_TT_INSERTION_RATIO * tt, 3)))
    tt = float(P.clock["insertion_ps"])
    if _corner(corner) == "TT":
        return tt
    return float(P.clock.get("insertion_ff_ps", round(FF_TT_INSERTION_RATIO * tt, 3)))


def core_tap_insertion_ps(tp, corner="TT"):
    """a core tap's declared core insertion at a corner: TT insertion_ps; FF insertion_ff_ps, absent ->
    FF_TT_INSERTION_RATIO x TT."""
    tt = float(tp.get("insertion_ps", 0.0))
    if _corner(corner) == "TT":
        return tt
    return float(tp.get("insertion_ff_ps", round(FF_TT_INSERTION_RATIO * tt, 3)))


def core_tap_lead_ps(t, corner="TT"):
    """the declared in-type run of the type's early core taps at a corner (clock.core_tap_lead_ps; FF = FF_TT_INSERTION_RATIO x
    TT: it is a buffer chain); 0 when the type has no key."""
    lead = float(((t or {}).get("clock") or {}).get("core_tap_lead_ps", 0.0) or 0.0)
    return lead if _corner(corner) == "TT" else round(FF_TT_INSERTION_RATIO * lead, 3)


def core_tap_early_ps(P, tp, corner="TT", t=None):
    """how early the spine delivers a core tap at a corner: max(0, core insertion - the common latency), both
    at that corner (CORELAT 10-25: FF = insertion_ff_ps - clock.insertion_ff_ps, never the TT number).  `t` = the tap's type:
    an override type (450) is priced against its own budget, not the die 250 (COORD r104), plus the type's declared in-type
    run clock.core_tap_lead_ps (core_tap_lead_ps; col: 200 -> 465.39 - 450 + 200 = 215.39)."""
    return max(0.0, core_tap_insertion_ps(tp, corner) - common_latency_ps(P, corner, t) + core_tap_lead_ps(t, corner))


def full_area_hard_ip(t):
    """QC-PHY-1 11-14 (COORD ruling, QC phy_serdes/phy_serdes_b/phy_ucie_kv): a bare hard type whose only content is one
    placed hard IP covering >= 95% of the partition (licensed PHY abstract used as-is).  There is no free site for an
    R4 grid tap and no clock sink inside the abstract: its one clock terminal is clock.tap_um (same as bare_hard_single_tap).
    False for every other type, so existing kits and budgets are unchanged."""
    if not bare_hard_single_tap(t):
        return False
    cs = t.get("contents", []) or []
    if len(cs) != 1 or not cs[0].get("lef") or not cs[0].get("origin_um") or not cs[0].get("outline_um"):
        return False
    w, h = t["outline_um"]
    mw, mh = cs[0]["outline_um"]
    return w > 0 and h > 0 and (mw * mh) >= 0.95 * (w * h)


def _grid_taps(P, tn):
    """the R4 pitch grid of tap_grid (no added sink taps)."""
    t = P.types[tn]
    xy = t.get("clock", {}).get("tap_um")
    if full_area_hard_ip(t) and isinstance(xy, (list, tuple)) and len(xy) == 2:
        return [("clk", float(xy[0]), float(xy[1]))]
    if (bare_hard(t) and t.get("clock", {}).get("tap_mode") == "grid+explicit"
            and isinstance(xy, (list, tuple)) and len(xy) == 2):
        # FLOW-20 11-01: the "grid" of a bare hard wrapper (grid+explicit) is its terminal at clock.tap_um, exactly
        return [("clk", float(xy[0]), float(xy[1]))]
    w, h = t["outline_um"]
    pitch = tap_pitch(P, tn)
    nx, ny = max(1, math.ceil(w / pitch - 1e-9)), max(1, math.ceil(h / pitch - 1e-9))
    if nx == 1 and ny == 1 and not t.get("clock", {}).get("tap_edge_y_um"):
        x, y = t.get("clock", {}).get("tap_um", [w / 2, h / 2])
        x, y = tap_clear(t, float(x), float(y))
        return [("clk", x, y)]
    out = []
    moved = []
    for j in range(ny):
        for i in range(nx):
            k = len(out)
            cx, cy = (i + 0.5) * w / nx, (j + 0.5) * h / ny
            x, y = tap_clear(t, cx, cy, [(a, b) for _, a, b in out])
            if abs(x - cx) > 1e-6 or abs(y - cy) > 1e-6:
                moved.append((k, (i * w / nx, j * h / ny, (i + 1) * w / nx, (j + 1) * h / ny)))
            out.append(("clk" if k == 0 else f"clk_t{k}", x, y))
    if moved and t.get("clock", {}).get("tap_recentre") == "sinks":
        import taps
        out = taps.recentre_displaced(P, tn, out, moved)
    edge = t.get("clock", {}).get("tap_edge_y_um")
    if edge:
        # CLOCK-KV-R8 (opt-in, COORD RULING CLOCK-KV-R7 (3) option a): a band partition outside the driven die-mesh rows
        # takes its die clock entries on the array-facing edge(s) only: every grid column keeps one tap per listed
        # type-frame y (plan-computed from the die mesh cover), the partition CTS reaches the interior (12.3 target).
        xs_ = sorted({round((i + 0.5) * w / nx, 6) for i in range(nx)})
        new = []
        for ey in edge:
            for cx in xs_:
                x, y = tap_clear(t, cx, float(ey), [(a, b) for _, a, b in new])
                new.append(("clk" if not new else f"clk_t{len(new)}", x, y))
        out = new
    return out


def placed_macro_boxes(t, halo=0.0):
    """Type-frame obstacles shared by FT siting, clock taps and geometry gates.

    Planned hard cores remain obstacles even before a view exists. Physical
    contents (LEF-bearing SRAM/ROM/hard leaves) are equally real obstacles.
    Match kit placement: a hard-core record wins over the same content instance,
    and its track offset is applied once. R0/MX/MY/R180 preserve box dimensions; R90/R270/MXR90/MYR90 swap them.
    Logical contents without a physical view do not reserve a macro footprint.
    """
    entries = {c['inst']: c for c in t.get('hard_cores', []) or []}
    for c in t.get('contents', []) or []:
        if c.get('lef') and c['inst'] not in entries:
            entries[c['inst']] = c
        for p in c.get('physical_parts', []) or []:     # S81-SERDES-PHY-1: each placed part is a real obstacle
            entries.setdefault(p['physical_inst'], p)
    boxes = {}
    cores = {c['inst'] for c in t.get('hard_cores', []) or []}
    for name, c in entries.items():
        if 'origin_um' not in c or 'outline_um' not in c:
            raise ValueError(f"physical macro {name}: origin_um and outline_um required")
        x, y = map(float, c['origin_um']); w, h = map(float, c['outline_um'])
        dx, dy = c.get('track_offset_um', [0.0, 0.0]) if name in cores else (0.0, 0.0)
        x += dx; y += dy
        # outline_um is the unrotated cell size; a quarter turn swaps the placed footprint (same rule as gen_phys
        # _hard_obstacles, master_slice and pg_placed_blocks)
        if c.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
            w, h = h, w
        if not all(math.isfinite(v) for v in (x, y, w, h, halo)) or w <= 0 or h <= 0:
            raise ValueError(f"physical macro {name}: nonphysical footprint")
        boxes[name] = (x-halo, y-halo, x+w+halo, y+h+halo)
    return boxes


TAP_CLEAR_UM = 8.64       # tap pin (and its root buffer) >= one lattice step off every hard core / macro of the type
TAP_STEP_UM = 2.16


def type_tap_clear(t):
    """S81-PHYT1 11-15 (FABLE-PD-S81-0850 lever 3): per-type clock.tap_clear_um (default TAP_CLEAR_UM 8.64).  A type whose
    macro channels are 10.8-17.28 um wide fits no tap with an 8.64 um clear on each side; 4.32 does."""
    v = (t.get("clock") or {}).get("tap_clear_um")
    return TAP_CLEAR_UM if v is None else float(v)


def tap_clear(t, x, y, taken=(), clear=None, strict=False, *, pin_snap=None, legal_axes=None):
    """S81-P8 10-23 (GEOM-REVIEW5 15:14 condition (b)): an R4 grid tap at a cell centre landed ON a ROM / hard-core
    macro in 4-10 of 10 interior pins of the S81 frame kits (h9_r1: all), so its root buffer sat on a macro.  Move the
    tap to the nearest point (rings of 2.16 um) that is >= `clear` from every hard_cores box of the type (a channel),
    inside the outline by `clear`, and >= `clear` from the taps already placed.  Types without hard cores, or whose
    tap is already in a channel, are unchanged (strict=True, density taps: the outline / taken spacing applies even
    without hard cores)."""
    clear = type_tap_clear(t) if clear is None else clear
    w, h = t["outline_um"]
    # Density clock pins are consumed on PG-safe routing tracks. Their legal
    # candidate axes come from gen_phys, rather than an anchor lattice that
    # can disappear when the pin is snapped. Other callers retain the legacy
    # anchor search. Keep both early-core anchors and consumed pins reserved.
    if (pin_snap is None) != (legal_axes is None):
        raise ValueError('consumed clock placement requires both pin_snap and legal_axes')
    eps = 1e-8 if legal_axes is not None else 0.0
    if pin_snap is not None:
        taken = list(taken) + [pin_snap(a, b) for a, b in taken]
    keep = [(a - clear, b - clear, c + clear, d + clear) for a, b, c, d in t.get("clock", {}).get("keepouts_um", [])]
    # a macro wholly inside a clock keepout blocks nothing the keepout does not (S81 PMA in the shore keepout): its box
    # would only add candidate edges and move grid taps that tie on the ring distance
    from placement_obstacles import placement_boxes
    if t.get("clock", {}).get("tap_model") == "frozen_anchor":
        pool = placed_macro_boxes(t, halo=clear)
    else:
        pool = placement_boxes(t, halo=clear)
    boxes = [m for m in pool.values()
             if not any(k[0] <= m[0] and k[1] <= m[1] and m[2] <= k[2] and m[3] <= k[3] for k in keep)] + keep

    def free(px, py):
        if not (clear - eps <= px <= w - clear + eps and clear - eps <= py <= h - clear + eps):
            return False
        if any(abs(px - a) < clear - eps and abs(py - b) < clear - eps for a, b in taken):
            return False
        return not any(x0 + eps < px < x1 - eps and y0 + eps < py < y1 - eps
                       for x0, y0, x1, y1 in boxes)
    consumed = pin_snap(x, y) if pin_snap is not None else (x, y)
    if (not boxes and not strict) or free(*consumed):
        return consumed
    # Legal regions have axis-aligned boundaries. Project each boundary onto the same origin-centred 2.16-um
    # lattice as the old expanding rings; their Cartesian product contains the nearest legal ring site. This
    # avoids enumerating millions of interior points when an analog window pushes a tap hundreds of um.
    def candidates(origin, extent, edges, axis):
        if legal_axes is not None:
            from bisect import bisect_left
            tracks = legal_axes[axis]
            values = set()
            for edge in [origin, clear, extent - clear] + list(edges):
                j = bisect_left(tracks, edge)
                values.update(tracks[k] for k in (j - 1, j) if 0 <= k < len(tracks))
            return values
        values = {origin}
        for edge in [clear, extent - clear] + list(edges):
            q = (edge - origin) / TAP_STEP_UM
            for k in (math.floor(q), math.ceil(q)):
                v = round(origin + k * TAP_STEP_UM, 8)
                if clear - 1e-7 <= v <= extent - clear + 1e-7:
                    values.add(v)
        return values
    obs = boxes + [(a - clear, b - clear, a + clear, b + clear) for a, b in taken]
    xs = candidates(x, w, [v for a, b, c, d in obs for v in (a, c)], 0)
    ys = candidates(y, h, [v for a, b, c, d in obs for v in (b, d)], 1)
    # Each obstacle blocks the same Y candidates for every X column. Compute
    # those exact comparisons once, then combine bitmasks per column instead
    # of scanning every obstacle at every Cartesian candidate. Keep abs() for
    # taken taps: rewriting it as interval bounds changes floating edge cases.
    ys = list(ys)
    inside = sum(1 << i for i, py in enumerate(ys) if clear - eps <= py <= h - clear + eps)
    blockers = [(x0, x1, sum(1 << i for i, py in enumerate(ys) if y0 + eps < py < y1 - eps))
                for x0, y0, x1, y1 in boxes]
    neighbours = [(a, sum(1 << i for i, py in enumerate(ys) if abs(py - b) < clear - eps))
                  for a, b in taken]
    def column(px):
        bits = inside
        for x0, x1, blocked in blockers:
            if x0 + eps < px < x1 - eps:
                bits &= ~blocked
        for a, blocked in neighbours:
            if abs(px - a) < clear - eps:
                bits &= ~blocked
        while bits:
            low = bits & -bits
            yield px, ys[low.bit_length() - 1]
            bits ^= low

    def legal_candidates():
        for px in xs:
            if not clear - eps <= px <= w - clear + eps:
                continue
            yield from column(px)
    key = lambda p: (round(abs(p[0] - x) + abs(p[1] - y) if legal_axes is not None
                           else max(abs(p[0] - x), abs(p[1] - y)), 7),
                     (p[0] - x) ** 2 + (p[1] - y) ** 2, p)
    if math.isfinite(x) and math.isfinite(y):
        # TAPS-ASSIGN (DIE-QC-97 11-11): the same minimum, columns nearest x first.  Every key is unique (it ends in
        # p) and its first term is >= round(|px - x|, 7) (|dx| + |dy| >= |dx| and max(|dx|, |dy|) >= |dx| in float,
        # round() is monotone), so once that bound exceeds the best first term no later column can win or tie.
        best = bk = None
        for px in sorted(xs, key=lambda v: (abs(v - x), v)):
            if not clear - eps <= px <= w - clear + eps:
                continue
            if bk is not None and round(abs(px - x), 7) > bk[0]:
                break
            for p in column(px):
                k = key(p)
                if bk is None or k < bk:
                    best, bk = p, k
    else:
        best = min(legal_candidates(), key=key, default=None)
    if best is not None:
        return round(best[0], 4), round(best[1], 4)
    raise ValueError(f"no legal clock tap site in {t.get('module', 'type')} near ({x}, {y}); "
                     f"clearance {clear} um, {len(boxes)} keepouts")


def has_epoch(port):
    """a lane bundle carries one in-band reset epoch bit (bit index `width`, the MSB of the generated port) unless it is
    a clock/reset port, a die-IO port, or `epoch` is set false."""
    if "epoch" in port:
        return bool(port["epoch"])
    return port.get("kind", "data") in ("data", "ctl") and DIE_PART not in (port["src"]["part"], port["dst"]["part"])


def port_pins_count(port):
    return int(port["width"]) + (1 if has_epoch(port) else 0)


# Partition PG stripe bands per pin layer (gen_phys.PDN): (pitch, band centre offset, half exclusion width) in um.
# Each band is a VDD+VSS stripe pair. Its centre (2.16 + 4.32k, or 4.32 + 8.64k) is mirror-symmetric in every lattice
# frame (outlines are multiples of 8.64), so the same periodic pattern holds in the die frame and in every type frame,
# for every orient. Half exclusion = half the pair span + half the pin width + 2 track pitches. One pitch was too
# tight: DRT-0073 (no access point) on an M5 pin 0.048 um from an M5 stripe in the CP1 mock run.
# Pins on M5, M6 or M7 never sit on a stripe: the CP1 mock run on OpenROAD master found PSM-0043 shorts there
# (check_power_grid), from M7 frame_int pins on the N face.
PART_PG_BANDS = {"M5": (4.32, 2.16, 0.264), "M6": (4.32, 2.16, 0.48), "M7": (8.64, 4.32, 0.48),
                 # M8 (face_layers only): the DIE PG grid's M8 stripes (default die.pg: 0.48 wide, pitch 8.64,
                 # offset 4.32, VDD/VSS -> a stripe every 4.32 at 0 mod 4.32) run over every partition
                 "M8": (4.32, 0.0, 0.66),
                 # M9 (face_layers only, N/S faces: the vertical die layer): die M9 stripes, same default grid as M8
                 "M9": (4.32, 0.0, 0.66)}
# M8 band: die.pg default M8 stripes w0.48 pitch 8.64 offset 4.32, VDD + VSS (spacing pitch/2) -> one stripe every
# 4.32.  The band covers the stripe whether pdngen's offset names its edge ([4.32, 4.80]) or its centre ([4.08, 4.56])
# plus 2 M8 pitches; a plan with a different die.pg M8 grid must keep its stripes inside these bands.


def pg_blocked(ln, c):
    b = PART_PG_BANDS.get(ln)
    if not b:
        return False
    pitch, cen, half = b
    d = (c - cen) % pitch
    return min(d, pitch - d) < half - 1e-9


def pg_blocked_any(L, ln, c):
    """pg_blocked for a layer dict that may carry pg_origins (die.pg.pin_band_origins_um, set by Plan): the track c is blocked when
    ANY stripe-band phase blocks it.  A layer without pg_origins = the single type-frame phase (byte-identical to pg_blocked)."""
    org = L.get("pg_origins") if isinstance(L, dict) else None
    if not org:
        return pg_blocked(ln, c)
    return any(pg_blocked(ln, c - o) for o in org)


def spread(A, n, lo, hi):
    """n of the usable tracks A (sorted, track units), UNIFORM in coordinate over the window [lo, hi]: pin j goes to
    the usable track nearest its cell centre lo + (j + 0.5) (hi - lo) / n, so any sub-window holds the window's average
    density to within one pin (the G0 face check's measure).  Ties go toward the window centre and each half is picked
    from its own end, so the pick commutes with the frame mirror (the usable set is mirror-symmetric).  When nearest-
    track picks collide (window close to full), fall back to an even pick in index space.  Returns indices into A."""
    m = len(A)
    if n == 0:
        return []
    # exact arithmetic (KV-P2 10-23): window ends snapped to 1e-6 track and kept as Fractions, so the nearest-track ties
    # resolve identically in mirrored replicas (die-frame float error broke them: G0 'pin table differs')
    lo, hi = Fraction(str(round(lo, 6))), Fraction(str(round(hi, 6)))
    cen = (lo + hi) / 2
    L = hi - lo

    def nearest(t):
        i = bisect.bisect_left(A, t)
        best = None
        for k in (i - 1, i):
            if 0 <= k < m:
                # exact ties (fp-noise-free) -> nearer the window centre -> nearer the middle usable track (index
                # (m-1)/2): all three commute with the frame mirror, so the pick is mirror-equivariant whenever m is
                # odd (an odd pin count on an even usable-track count with the centre between two tracks has no
                # mirror-symmetric pick: generators size such windows to an odd track count)
                key = (round(abs(A[k] - t), 6), round(abs(A[k] - cen), 6), abs(2 * k - (m - 1)))
                if best is None or key < best[0]:
                    best = (key, k)
        return best[1]
    # lower half from the left end, upper half mirrored from the right end; a pick that collides with the previous
    # one (targets inside a PG band) moves to the next free usable track
    half = n // 2
    low, prev = [], -1
    for j in range(half):
        k = max(nearest(lo + (j + 0.5) * L / n), prev + 1)
        low.append(k)
        prev = k
    high, prev = [], m
    for j in range(half):
        k = min(nearest(hi - (j + 0.5) * L / n), prev - 1)
        high.append(k)
        prev = k
    mid = [nearest(cen)] if n % 2 else []
    idx = low + mid + list(reversed(high))
    if all(a < b for a, b in zip(idx, idx[1:])) and idx[0] >= 0 and idx[-1] < m:
        return idx
    if n == 1:
        return [(m - 1) // 2]
    lowh = [((j * (m - 1)) // (n - 1)) for j in range(n // 2)]
    return lowh + ([(m - 1) // 2] if n % 2 else []) + [m - 1 - i for i in reversed(lowh)]


def usable_tracks(L, ln, lo, hi, pg_free=False):
    """number of tracks of layer ln (dict L: pitch_um, offset_um) inside [lo, hi] off the partition PG bands
    (pg_free: a full-area hard IP port, QC-PHY-1: its pins are the macro's own, no PG band applies)."""
    p, off = L["pitch_um"], L["offset_um"]
    k0 = math.ceil((lo - off) / p - 1e-9)
    k1 = math.floor((hi - off) / p + 1e-9)
    return sum(1 for k in range(k0, k1 + 1) if pg_free or not pg_blocked_any(L, ln, off + k * p))


def window_for(lo, pins, names, layers=None, per_um=6.0, track_max=0.6, pg_free=False):
    """helper for plan generators: the smallest hi (on a 0.016-um step) so that `pins` pins over the layer list `names`
    fit [lo, hi] at <= per_um pins/um and <= track_max of the usable (PG-band-free) tracks on every layer."""
    layers = layers or {L["name"]: L for L in ASAP7_LAYERS}
    nl = len(names)
    need = [len(range(i, pins, nl)) for i in range(nl)]
    hi = lo + max(pins / per_um, 0.016)
    while True:
        if all(usable_tracks(layers[ln], ln, lo, hi, pg_free) * track_max >= n for ln, n in zip(names, need)):
            return round(hi, 4)
        hi += 0.016


def pin_positions(port, layers):
    """Deterministic pin assignment of one port, die frame: [(bit, layer, coord_um)] with coord along the face.

    Bits alternate over the port's layers (bit i -> layers[i % n]); on each layer the bits are spread evenly over
    [lo, hi] at an integer multiple of that layer's track pitch, snapped to offset + k * pitch.  Both partitions of a
    face use this same function, so their pins coincide by construction.  Raises ValueError if the window cannot hold
    the bits on whole tracks."""
    w = port_pins_count(port)
    if port.get("pin_um") is not None:
        return _explicit_pins(port, layers, port["pin_um"], w)
    segs = port_segments(port)
    if len(segs) > 1:
        # KV-PLAN-DELTA-9 multi-window hop: each segment is placed as its own window; a bit keeps its global layer
        # (bit i -> layers[i % n]) so the layer parity of a lane is the same with or without the split
        out = []
        for b0, b1, win in segs:
            out += _window_pins(port, layers, win, list(range(b0, b1)))
        out.sort()
        return out
    return _window_pins(port, layers, port["window_um"], list(range(w)))


def port_segments(port):
    """[(first pin, end pin, window)] of a port: one entry for a plain port, one per `segments` entry otherwise
    (pin order, bit 0 first, epoch pin last).  Raises ValueError when the segments do not cover the port's pins."""
    w = port_pins_count(port)
    sg = port.get("segments")
    if not sg:
        return [(0, w, port["window_um"])]
    out, b = [], 0
    for s in sg:
        out.append((b, b + int(s["pins"]), s["window_um"]))
        b += int(s["pins"])
    if b != w:
        raise ValueError(f"port {port['id']}: segments carry {b} pins, the port has {w}")
    return out


def _explicit_pins(port, layers, coords, w):
    """PIN-NORM: the declared per-pin coordinates, checked: one per pin, inside the window, on a track of the pin's
    layer (layers[bit % n]), off the PG stripe bands (unless pg_free), one pin per track and layer."""
    if len(coords) != w:
        raise ValueError(f"port {port['id']}: pin_um has {len(coords)} coordinates, the port has {w} pins")
    lo, hi = sorted(port["window_um"])
    names, out, used = port["layers"], [], set()
    for b, c in enumerate(coords):
        ln = names[b % len(names)]
        L = layers[ln]
        k = round((c - L["offset_um"]) / L["pitch_um"])
        if abs(L["offset_um"] + k * L["pitch_um"] - c) > 5e-4:
            raise ValueError(f"port {port['id']}: pin_um[{b}] = {c} is off the {ln} tracks")
        if c < lo - 5e-4 or c > hi + 5e-4:
            raise ValueError(f"port {port['id']}: pin_um[{b}] = {c} outside window [{lo}, {hi}]")
        if not port.get("pg_free") and pg_blocked_any(L, ln, c):
            raise ValueError(f"port {port['id']}: pin_um[{b}] = {c} sits on a {ln} PG stripe band")
        if (ln, k) in used:
            raise ValueError(f"port {port['id']}: pin_um[{b}] = {c} shares a {ln} track")
        used.add((ln, k))
        out.append((b, ln, round(c, 6)))
    return out


def _window_pins(port, layers, window, pins):
    """pins (global pin indices) of `port` spread on `window`: per layer evenly, on whole off-PG tracks."""
    lo, hi = sorted(window)
    names = port["layers"]
    nl = len(names)
    rev = port.get("order", "lsb_low") == "lsb_high"
    out = []
    for li, ln in enumerate(names):
        L = layers[ln]
        p, off = L["pitch_um"], L["offset_um"]
        bits = [b for b in pins if b % nl == li]
        n = len(bits)
        if n == 0:
            continue
        k0 = math.ceil((lo - off) / p - 1e-9)
        k1 = math.floor((hi - off) / p + 1e-9)
        # usable tracks: in the window and off the partition PG stripe bands (PART_PG_BANDS)
        pgf = bool(port.get("pg_free"))     # QC-PHY-1 11-14 (COORD): full-area hard IP pins sit on the macro's own pins
        A = [k for k in range(k0, k1 + 1) if pgf or not pg_blocked_any(L, ln, off + k * p)]
        m = len(A)
        if m < n:
            raise ValueError(f"port {port['id']}: {n} bits on {ln} need {n} tracks, window has {m} off the PG "
                             f"stripes ({max(k1 - k0 + 1, 0)} in all)")
        idx = spread(A, n, (lo - off) / p, (hi - off) / p)
        for j, b in enumerate(bits):
            slot = (n - 1 - j) if rev else j
            out.append((b, ln, round(off + A[idx[slot]] * p, 6)))
    out.sort()
    return out


def load(path):
    raw = json.loads(Path(path).read_text())
    return raw


_TYPE_ERR = re.compile(r"^type (\S+?):")


def scope_errors(errs, types=None):
    """KW-FIX-45 11-11 (COORD): `gen phys --types T` validated the WHOLE plan, so one invalid type (slw_su_l1__clcc9d0155
    in the QC 12:00 cut) aborted the gen of every other type ("gen phys: ERROR plan invalid").  With an explicit type
    selection keep the errors of the selected types and every error that does not name a type (die level: ports,
    lanes, partitions, ...); drop only the "type X: ..." errors of types that are not selected.  types None/empty =
    unchanged (whole plan)."""
    if not types:
        return errs
    keep = set(types)
    out = []
    for e in errs:
        m = _TYPE_ERR.match(e)
        if m is None or m.group(1) in keep:
            out.append(e)
    return out


_TYPE_ERR_ANY = re.compile(r"^(?:partition )?type (\S+?)(?::| slot )")
_PATH_TYPE_ERR = re.compile(r"^\$\.partition_types\.([^.\[:]+)")


def scope_errors_typed(errs, types, raw):
    """KIT-OVERLAY-1: type-scoped validation for a per-type kit.  Keeps only the errors that belong to the selected
    types (named "type X:", "partition type X:", "type X slot S:", the schema path $.partition_types.X..., a partition
    of a selected type, a port with an end on one, a lane over such ports) and every error that names none of the above.
    Errors that name another type, a partition of another type or a port/lane that touches no selected type are
    dropped: one bad type elsewhere in the plan no longer stops this type's kit.  scope_errors (above) is unchanged and
    remains the default."""
    keep = set(types or ())
    if not keep:
        return errs
    parts = {p.get("name"): p.get("type") for p in raw.get("partitions", [])}
    in_part = {n for n, tn in parts.items() if tn in keep}
    ports = {}
    for pr in raw.get("ports", []):
        ends = {(pr.get(k) or {}).get("part") for k in ("src", "dst")}
        ports[pr.get("id")] = bool(ends & in_part)
    lanes = {ln.get("id"): any(ports.get(x, False) for x in ln.get("ports", [])) for ln in raw.get("lanes", [])}
    out = []
    for e in errs:
        m = _TYPE_ERR_ANY.match(e) or _PATH_TYPE_ERR.match(e)
        if m is not None:
            if m.group(1) in keep:
                out.append(e)
            continue
        for pat, table in ((r"^partition (\S+?):", {n: n in in_part for n in parts}),
                           (r"^port (\S+?):", ports), (r"^lane (\S+?):", lanes)):
            m = re.match(pat, e)
            if m is not None and m.group(1) in table:
                if table[m.group(1)]:
                    out.append(e)
                break
        else:
            out.append(e)
    return out


PLAN_SCOPE_ENV = "OT_PLAN_VALIDATE_SCOPE"
PLAN_ERRORS_MARKER = "DO_NOT_COUNT_PLAN_ERRORS"
PLAN_FOREIGN_FILE = "plan_validate_foreign.json"
# the port-geometry error texts of validate() / port_segments(): "port <id>: <one of these>".  Anything else with a port id (unknown partition,
# bus, direction, width, lanes ...) is NOT a geometry error and always refuses.
_PORT_GEOM_TAIL = (r"(?:no pin geometry\b.*|(?:port|src type|dst type) geometry .* != (?:port|src type|dst type) geometry .* in the die frame|window lo >= hi|layer \S+ not in die\.layers"
                   r"|layer \S+ is [HV], a [NSEW]+ face needs [HV]|window_um \[.*\] is not the envelope of its segments .*"
                   r"|segments \[.*\] and \[.*\] overlap|segments carry \d+ pins, the port has \d+"
                   r"|pin_um has \d+ coordinates, the port has \d+ pins|pin_um\[\d+\] = \S+ (?:is off the \S+ tracks|outside window \[.*\]"
                   r"|sits on a \S+ PG stripe band|shares a \S+ track)|\d+ bits on \S+ need \d+ tracks.*)")
_PORT_GEOM_ERR = re.compile(r"^port (\S+?): " + _PORT_GEOM_TAIL + r"$", re.S)
_PORT_ANY_ERR = re.compile(r"^port (\S+?):")


def plan_scope_mode(env=None, trial=False, types=None):
    """OT_PLAN_VALIDATE_SCOPE: '' (default, unchanged) or 'type' (opt-in; TRIAL kits with an explicit type selection only).  Any other value, or
    'type' without --trial / --types, raises ValueError (a typo must not silently keep the default)."""
    import os
    v = (os.environ if env is None else env).get(PLAN_SCOPE_ENV, "")
    if v == "":
        return ""
    if v != "type":
        raise ValueError(f"{PLAN_SCOPE_ENV}={v!r}: only 'type' is defined")
    if not trial or not types:
        raise ValueError(f"{PLAN_SCOPE_ENV}=type is for TRIAL kits with an explicit type selection (--trial and --types)")
    return "type"


def split_foreign_port_errors(errs, types, raw):
    """OT_PLAN_VALIDATE_SCOPE=type: -> (errors that still refuse, foreign port-geometry errors).  A foreign error is a PORT-GEOMETRY error
    (exact text patterns above) whose port id is in the plan and that has no end on a partition of the kit's own types (all instances).
    Everything else refuses as today: every non-geometry error, every error of an own port (both ends of an own<->partner port), and every
    geometry error line that cannot be mapped exactly (port id not in the plan, text not one of the known forms)."""
    keep = set(types or ())
    if not keep:                       # no selection: the whole plan is the kit's, nothing is foreign
        return list(errs), []
    parts = {p.get("name"): p.get("type") for p in raw.get("partitions", [])}
    own = {n for n, tn in parts.items() if tn in keep}
    ports = {pr.get("id"): pr for pr in raw.get("ports", [])}
    # exact mapping: a port id that is not in the plan, an end on a partition that is not in the plan, or text that is no known form refuses HERE (not only through validate())
    # COORD 12-24: only a port with an end on a partition of the own types (ALL their instances) enters the kit.
    # COORD 12-25 (SVC-HI): a port on a lane THROUGH the own type with both ends on other blocks is foreign too.  The kit takes the lane's cycles
    # (Plan.lane_natural: stations + boundary flops + fixed + landing cycles), never the position of such a port:
    # moving all 68 such ports of S81 svc_hi rs t6_rs by 51.84 um left all 373 files of the finished generation byte-identical.
    read = {pid for pid, pr in ports.items() if {(pr.get(k) or {}).get("part") for k in ("src", "dst")} & own}
    mine, foreign = [], []
    for e in errs:
        m = _PORT_GEOM_ERR.match(e)
        if m is None or m.group(1) not in ports:
            mine.append(e)
            continue
        pr = ports[m.group(1)]
        ends = [(pr.get(k) or {}).get("part") for k in ("src", "dst")]
        if any(x not in parts for x in ends):          # an end on a partition that is not in the plan (or a missing end): cannot be shown foreign
            mine.append(e)
            continue
        (mine if m.group(1) in read else foreign).append(e)
    return mine, foreign


def write_foreign_receipt(kit, plan_sha, foreign):
    """the kit dir gets plan_validate_foreign.json (plan sha + the full error list) and the DO_NOT_COUNT_PLAN_ERRORS marker"""
    kit = Path(kit)
    kit.mkdir(parents=True, exist_ok=True)
    (kit / PLAN_FOREIGN_FILE).write_text(json.dumps(dict(schema="opentallas.plan_validate_foreign.v1", scope="type", plan_sha256=plan_sha,
                                                         errors=list(foreign)), indent=1) + "\n")
    (kit / PLAN_ERRORS_MARKER).write_text(
        f"{len(foreign)} port-geometry error(s) of the die plan {plan_sha[:12]} with no end on this kit's type were "
        f"not stopped ({PLAN_SCOPE_ENV}=type, trial kit); see {PLAN_FOREIGN_FILE}.  Never counted, signed off, exported for count or bound.\n")


def mark_do_not_count(kit, why, findings):
    """adds a reason to the kit's DO_NOT_COUNT_PLAN_ERRORS marker, which sign-off, export, backfill, tally and die bind all refuse"""
    kit = Path(kit)
    kit.mkdir(parents=True, exist_ok=True)
    text = "\n".join([f"KNOWN-DEFECT {why}.  Never counted, signed off, exported for count or bound; never export.", *map(str, findings)]) + "\n"
    for name in (PLAN_ERRORS_MARKER, "DO_NOT_COUNT"):         # DO_NOT_COUNT: the name the counter copy on the hub reads (COUNT 12-25)
        have = (kit / name).read_text(errors="replace") if (kit / name).is_file() else ""
        if text not in have:                                  # a marker that is there keeps its text; the same reason stands in it once
            with (kit / name).open("a") as f:
                f.write(("\n" if have and not have.endswith("\n") else "") + text)


def spare_end_errors(P, use):
    """UNIFY-TOOLS-0300 (FABLE-SUPERSET-0415 U5, OWNER 11-20 superset pinouts): partitions[].spare_ends rules.
    A spare end is legal only on a superset type, must name a declared bus / ft slot (or slot end) of that type, must not
    be bound by any port (a spare is the absence of a lane), and an ft slot is spare at both ends or at neither (a lane
    passes a slot _i -> _o).  use: {(part, bus): [port ids]}."""
    errs = []
    for part, p in P.parts.items():
        names = p.get("spare_ends") or []
        if not names:
            continue
        t = P.ptype(part)
        if not t.get("superset"):
            errs.append(f"partition {part}: spare_ends {names[:3]} on type {p['type']} without the superset key")
            continue
        buses = P.buses(part)
        for n in names:
            if n not in buses and P.slot(part, n) is None:
                errs.append(f"partition {part}: spare end '{n}' is not a bus or ft slot of type {p['type']}")
        spare = P.spare_ends(part)
        for bn in sorted(spare):
            if use.get((part, bn)):
                errs.append(f"partition {part}: spare end '{bn}' is bound by port(s) {use[(part, bn)]}")
            if bn in buses and P._type_geom(part, bn) is None:
                errs.append(f"partition {part}: spare end '{bn}' declares no type face/window/layers")
        for sl in t.get("ft_slots", []):
            ends = {sl["name"] + "_i", sl["name"] + "_o"}
            if len(ends & spare) == 1:
                errs.append(f"partition {part}: ft slot '{sl['name']}' is spare at one end only {sorted(ends & spare)}")
    return errs


def port_geom_decls(P, pr):
    """[(name, (face, window, layers, order))] of every pin geometry declared for port `pr` (raw port dict): the port
    itself and/or the src / dst type bus, all in the die frame (dst face flipped to the src side of the abutment)."""
    decl = []
    if all(k in pr for k in ("face", "layers", "window_um")):
        decl.append(("port", (pr["face"], [float(v) for v in pr["window_um"]], list(pr["layers"]),
                              pr.get("order", "lsb_low"))))
    for side in ("src", "dst"):
        try:
            g = P.port_geom_from(pr, side)
        except (KeyError, TypeError):
            g = None
        if g:
            decl.append((f"{side} type", (g[0], [float(v) for v in g[1]], list(g[2]), g[3])))
    return decl


DIRECT_NET_MAX_OFFSET_UM = 165.0      # COORD ruling 12-24: window offset of a listed rigid pair
DIRECT_NET_MAX_LEN_UM = 390.0         # pin-to-pin length (offset + facing-face gap) must stay below this


def direct_net_listed(P):
    dn = P.raw.get("direct_nets")
    return {x for x in dn if isinstance(x, str)} if isinstance(dn, list) else set()


def direct_net_length(P, pr, conf):
    """(offset_um, length_um) of a window-only conflict of port `pr`, or None when it is not a pure window offset between two placed
    partitions (face / layers / order mismatch, a die-edge end, no placed rect): such a pair is never a direct net."""
    off = 0.0
    for _na, ga, _nb, gb in conf:
        if ga[0] != gb[0] or ga[2] != gb[2] or ga[3] != gb[3]:
            return None
        off = max(off, *(abs(x - y) for x, y in zip(ga[1], gb[1])))
    a, b = pr["src"]["part"], pr["dst"]["part"]
    if DIE_PART in (a, b) or a not in P.parts or b not in P.parts:
        return None
    ch = P.channel_of(pr["id"])
    if ch is not None and isinstance(ch.get("width_um"), (int, float)):
        gap = float(ch["width_um"])        # a planned die channel: its declared width is the distance the seam net crosses
    else:
        ra, rb = P.rect(a), P.rect(b)
        face = conf[0][1][0]
        gap = {"E": rb[0] - ra[2], "W": ra[0] - rb[2], "N": rb[1] - ra[3], "S": ra[1] - rb[3]}.get(face)
        if gap is None:
            return None
    return off, off + max(0.0, gap)


def direct_net_accepts(P, pr, conf):
    """True when port `pr` is listed in the plan's direct_nets and its window offset is <= 165 um and its pin-to-pin length < 390 um."""
    if pr.get("id") not in direct_net_listed(P):
        return False
    m = direct_net_length(P, pr, conf)
    return m is not None and m[0] <= DIRECT_NET_MAX_OFFSET_UM + 1e-6 and m[1] < DIRECT_NET_MAX_LEN_UM


def port_geom_conflicts(P, pr):
    """consecutive declared geometries of port `pr` that disagree in the die frame: [(na, ga, nb, gb)].  validate()
    turns each into the 'geometry != geometry in the die frame' schema error; port_geometry_precheck.py reuses it."""
    decl = port_geom_decls(P, pr)
    conf = [(na, ga, nb, gb) for (na, ga), (nb, gb) in zip(decl, decl[1:])
            if ga[0] != gb[0] or ga[2] != gb[2] or ga[3] != gb[3]
            or any(abs(x - y) > 1e-6 for x, y in zip(ga[1], gb[1]))]
    if conf and direct_net_accepts(P, pr, conf):
        return []
    return conf


def validate(raw):
    """Structure + references + local consistency.  Returns a list of error strings (empty = valid).
    Geometric / budget checks (abutment, cuts, faces, hops) are the G0 checker's job (check.py)."""
    errs = validate_structure(raw)
    if errs:
        return errs
    P = Plan(raw)
    # names unique
    for what, lst, key in (("partition", raw["partitions"], "name"), ("port", raw["ports"], "id"),
                           ("lane", raw["lanes"], "id")):
        seen = set()
        for x in lst:
            if x[key] in seen:
                errs.append(f"{what} '{x[key]}' defined twice")
            seen.add(x[key])
    for tn, t in raw["partition_types"].items():
        if t.get('clock', {}).get('pad_clock') is not None:
            import pad_clock as PC
            try:
                PC.pins(P, tn)
                if PC.has_min_early(t):
                    PC.early_rows(P, tn)          # PLAN-READERS-1: min_early_ps sinks resolve, early core taps deliver it
            except (ValueError, KeyError, TypeError) as exc:
                errs.append(f'type {tn}: {exc}')
        if t.get('rck_island') is not None:
            import rck_island as RI               # PLAN-READERS-1 G0: rect inside the outline, holds u_chn + SRAMs
            try:
                errs += RI.check(P, tn)
            except (ValueError, KeyError, TypeError) as exc:
                errs.append(f'type {tn}: rck_island: {exc}')
        for y in t.get("clock", {}).get("tap_edge_y_um", []):
            if not 0 <= y <= t["outline_um"][1]:
                errs.append(f"type {tn}: clock edge y {y} outside outline")
        if any(e.get("core") for e in t.get("internal_stations", [])):   # SUL0-PINFACE-1 macro-clear chain gate
            import kit_istations as KI
            try:
                errs += KI.core_chain_geometry_errors(P, tn, Path(P.path).resolve().parent if getattr(P, "path", None) else None)
            except (ValueError, KeyError, TypeError) as exc:
                errs.append(f"type {tn}: core chain geometry: {exc}")
        import core_clock_groups as CG
        try:
            CG.groups(P, tn)
            if t.get("clock", {}).get("core_groups") and all("network" in g for g in t["clock"]["core_groups"]):
                CG.network_manifest(P, tn)
        except (ValueError, KeyError, TypeError) as exc:
            errs.append(f"type {tn}: {exc}")
        names = [b["name"] for b in t.get("buses", [])] + \
            [s["name"] + sfx for s in t.get("ft_slots", []) for sfx in ("_i", "_o")]
        dup = {n for n in names if names.count(n) > 1}
        if dup:
            errs.append(f"type {tn}: bus names defined twice: {sorted(dup)}")
        for s in t.get("ft_slots", []):
            from ft_bit_sites import validate_slot
            try:
                validate_slot(s)
            except ValueError as exc:
                errs.append(f"type {tn} slot {s['name']}: {exc}")
            if "buffer_corridor_stages" in s:
                first, last = s["buffer_corridor_stages"]
                if not (0 <= first <= last < s.get("stations", 1) - 1):
                    errs.append(f"type {tn} slot {s['name']}: buffer corridor must join two existing internal registers")
            if s["in_face"] == s["out_face"]:
                if not s.get("turnaround", False):
                    errs.append(f"type {tn} slot {s['name']}: in_face == out_face")
                else:
                    # A registered U-turn has independent ingress and egress pins on one
                    # edge. Keep their windows disjoint; all station/reach/bit-site and
                    # generated _i/_o checks continue unchanged.
                    iw, ow = s.get("in_window_um"), s.get("out_window_um")
                    if iw is None or ow is None or min(iw[1], ow[1]) > max(iw[0], ow[0]):
                        errs.append(f"type {tn} slot {s['name']}: turnaround needs disjoint in/out windows")
            if s.get("start_stations", 1) > s.get("stations", 1):
                errs.append(f"type {tn} slot {s['name']}: start_stations {s['start_stations']} > {s.get('stations', 1)} stations")
            if "regs_um" in s and len(s["regs_um"]) != s.get("stations", 1):
                errs.append(f"type {tn} slot {s['name']}: {len(s['regs_um'])} regs_um for {s.get('stations', 1)} "
                            "stations")
        insts = [c["inst"] for c in t.get("contents", [])]
        if len(set(insts)) != len(insts):
            errs.append(f"type {tn}: duplicate content instance names")
    for p in raw["partitions"]:
        if p["type"] not in raw["partition_types"]:
            errs.append(f"partition {p['name']}: unknown type '{p['type']}'")
        if p["name"] == DIE_PART:
            errs.append(f"partition name '{DIE_PART}' is reserved")
    pids = {pr["id"] for pr in raw["ports"]}
    owned = {}
    for i, c in enumerate(raw["die"].get("channels", [])):
        nm = c.get("name", f"channels[{i}]")
        planned = any(k in c for k in ("between", "width_um", "layers", "ports"))
        if not planned and "rect_um" not in c:
            errs.append(f"die channel {nm}: needs rect_um (reserved gap) or between/width_um/layers/ports (planned)")
        if planned:
            miss = [k for k in ("between", "width_um", "layers", "ports") if k not in c]
            if miss:
                errs.append(f"die channel {nm}: planned channel lacks {miss}")
                continue
            for n in c["between"]:
                if n not in P.parts:
                    errs.append(f"die channel {nm}: unknown partition '{n}'")
            for q in c["ports"]:
                if q not in pids:
                    errs.append(f"die channel {nm}: unknown port '{q}'")
                elif q in owned:
                    errs.append(f"die channel {nm}: port '{q}' already in channel {owned[q]}")
                owned[q] = nm
    import pg_regions                       # die.pg.domains[].gaps_um: layer, rect inside the domain, same-net crossings on both sides
    errs += pg_regions.gap_errors(raw["die"])
    if errs:
        return errs
    # ports: endpoints, buses, widths, directions
    for pr in raw["ports"]:
        pid = pr["id"]
        for side, want in (("src", "out"), ("dst", "in")):
            e = pr[side]
            if e["part"] == DIE_PART:
                continue
            if e["part"] not in P.parts:
                errs.append(f"port {pid}: {side} partition '{e['part']}' unknown")
                continue
            b = P.buses(e["part"]).get(e["bus"])
            if b is None:
                errs.append(f"port {pid}: {side} bus '{e['bus']}' not on type '{P.parts[e['part']]['type']}'")
                continue
            if b["dir"] != want:
                errs.append(f"port {pid}: {side} bus '{e['bus']}' is dir {b['dir']}, needs {want}")
            if b["width"] != pr["width"]:
                errs.append(f"port {pid}: width {pr['width']} != {side} bus '{e['bus']}' width {b['width']}")
        if pr["src"]["part"] == DIE_PART and pr["dst"]["part"] == DIE_PART:
            errs.append(f"port {pid}: both ends on {DIE_PART}")
        if pr["src"]["part"] == pr["dst"]["part"]:
            errs.append(f"port {pid}: src and dst are the same partition")
        rp = P.ports[pid]
        if not all(k in rp for k in ("face", "layers", "window_um")):
            errs.append(f"port {pid}: no pin geometry (give face/layers/window_um on the port, or face/window_um/"
                        "layers on the src or dst type's bus / slot)")
            continue
        # a geometry declared on both sides (port and/or both types) must agree in the die frame
        for na, ga, nb, gb in port_geom_conflicts(P, pr):
            errs.append(f"port {pid}: {na} geometry {ga} != {nb} geometry {gb} in the die frame")
        pr = rp
        if pr["window_um"][0] >= pr["window_um"][1]:
            errs.append(f"port {pid}: window lo >= hi")
        for ln in pr["layers"]:
            if ln not in P.layers:
                errs.append(f"port {pid}: layer {ln} not in die.layers")
                continue
            want_dir = "H" if pr["face"] in "EW" else "V"
            if P.layers[ln]["dir"] != want_dir:
                errs.append(f"port {pid}: layer {ln} is {P.layers[ln]['dir']}, a {pr['face']} face needs {want_dir}")
    # KV-PLAN-DELTA-9 multi-window hops: segments cover the pins, sit inside the envelope window, do not overlap
    for pr in raw["ports"]:
        if not pr.get("segments"):
            continue
        try:
            sg = port_segments(pr)
        except ValueError as e:
            errs.append(str(e))
            continue
        env = sorted(pr.get("window_um", [0, 0]))
        ws = sorted(sorted(w) for _, _, w in sg)
        if abs(ws[0][0] - env[0]) > 1e-6 or abs(max(w[1] for w in ws) - env[1]) > 1e-6:
            errs.append(f"port {pr['id']}: window_um {env} is not the envelope of its segments {ws}")
        for (a0, a1), (b0, b1) in zip(ws, ws[1:]):
            if b0 < a1 - 1e-6:
                errs.append(f"port {pr['id']}: segments [{a0:g},{a1:g}] and [{b0:g},{b1:g}] overlap")
    # every bus endpoint used exactly once (no open / unbound / multiply-driven bus)
    use = {}
    for pr in raw["ports"]:
        for side in ("src", "dst"):
            e = pr[side]
            if e["part"] != DIE_PART:
                use.setdefault((e["part"], e["bus"]), []).append(pr["id"])
    errs += spare_end_errors(P, use)
    for part in P.parts:
        spare = P.spare_ends(part)
        for bn in P.buses(part):
            u = use.get((part, bn), [])
            if not u:
                if bn not in spare:
                    errs.append(f"partition {part}: bus '{bn}' is unbound (no port; tie-offs are not allowed)")
            elif len(u) > 1:
                errs.append(f"partition {part}: bus '{bn}' bound by {len(u)} ports {u}")
    # direct_nets: every listed name must be a port of the plan (a stale / mistyped name must not silently widen the exception)
    _dn = raw.get("direct_nets", [])
    for x in _dn:
        if x not in P.ports:
            errs.append(f"direct_nets: unknown port '{x}'")
    if len(set(_dn)) != len(_dn):
        errs.append("direct_nets: duplicate names")
    # lanes: continuity through ft slots, each port in exactly one lane
    inlane = {}
    for ln in raw["lanes"]:
        lid = ln["id"]
        for x in ln["ports"]:
            if x not in P.ports:
                errs.append(f"lane {lid}: unknown port '{x}'")
            inlane.setdefault(x, []).append(lid)
        if any(x not in P.ports for x in ln["ports"]):
            continue
        for a, b in zip(ln["ports"], ln["ports"][1:]):
            pa, pb = P.ports[a], P.ports[b]
            if pa["dst"]["part"] != pb["src"]["part"]:
                errs.append(f"lane {lid}: port {a} ends in {pa['dst']['part']} but {b} starts in {pb['src']['part']}")
                continue
            ib, ob = pa["dst"]["bus"], pb["src"]["bus"]
            if not (ib.endswith("_i") and ob.endswith("_o") and ib[:-2] == ob[:-2]
                    and P.slot(pa["dst"]["part"], ib[:-2])):
                errs.append(f"lane {lid}: {a}->{b} inside {pa['dst']['part']} must pass one ft slot "
                            f"(<slot>_i -> <slot>_o), got {ib} -> {ob}")
        first, last = P.ports[ln["ports"][0]], P.ports[ln["ports"][-1]]
        if first["src"]["bus"].endswith("_o") and first["src"]["part"] != DIE_PART and \
                P.buses(first["src"]["part"])[first["src"]["bus"]].get("slot"):
            errs.append(f"lane {lid}: starts at an ft slot output (lane must start at a functional bus)")
        if last["dst"]["part"] != DIE_PART and P.buses(last["dst"]["part"])[last["dst"]["bus"]].get("slot"):
            errs.append(f"lane {lid}: ends at an ft slot input (lane must end at a functional bus)")
    for pid in P.ports:
        n = len(inlane.get(pid, []))
        if n != 1:
            errs.append(f"port {pid}: in {n} lanes (each port belongs to exactly one lane)")
    # QC-REGION-1: a link_htree die clock names its region map and feed (region_form.py checks their content)
    sp = (raw.get("clock", {}) or {}).get("spine", {}) or {}
    if sp.get("topology") == "link_htree":
        for k in ("region_map", "feed"):
            if not sp.get(k):
                errs.append(f"clock.spine.topology link_htree needs clock.spine.{k}")
    # reset / clock references
    for k in ("clock", "reset"):
        src = raw.get(k, {}).get("source")
        if src and src["part"] != DIE_PART and src["part"] not in P.parts:
            errs.append(f"{k}.source: unknown partition {src['part']}")
    for tn, slots in (raw.get("built_station_extra") or {}).items():
        names = {s["name"] for s in raw["partition_types"].get(tn, {}).get("ft_slots", [])}
        for sn in slots:
            if sn not in names:
                errs.append(f"built_station_extra: {tn} has no ft slot '{sn}'")
    for g in raw.get("latency_groups", []):
        for lid in g["lanes"]:
            if lid not in P.lanes:
                errs.append(f"latency_groups {g['name']}: unknown lane '{lid}'")
    # latency table keys
    lat = raw.get("latency", {}).get("lanes", {})
    for lid in lat:
        if lid not in P.lanes:
            errs.append(f"latency: entry for unknown lane '{lid}'")
    return errs


# CORE-SHAPE-GATE-1 (OWNER 11-11 CORE-SHAPE FREEZE): a plan event may move or rotate a hard core but not change its outline,
# unless it declares a measured reason, old -> new shape (check.py --core-shape-index, G0 ERROR core_shape_change).
# core = module name (all instances), or "<type>/<inst>", or inst; old/new = outline_um [w, h]; measured_by = the evidence.
SCHEMA["properties"]["core_shape_exceptions"] = {"type": "array", "items": {
    "type": "object", "additionalProperties": False, "required": ["core", "old", "new", "reason", "measured_by"],
    "properties": {"core": {"type": "string", "minLength": 1}, "old": _wh, "new": _wh,
                   "reason": {"type": "string", "minLength": 1}, "measured_by": {"type": "string", "minLength": 1}}}}


# DIE-S81-92 / FIX-RELAYPOLY 11-14: per-type relay waypoint polylines (opt-in, absent = unchanged kits); gen_phys._relay_polylines reads it
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["relay_polylines"] = {
    "type": "array", "items": {"type": "object", "required": ["group_re", "polyline_um"], "additionalProperties": False,
    "properties": {"group_re": {"type": "string", "minLength": 1}, "sink": {"type": "string", "minLength": 1},
                   "polyline_um": {"type": "array", "minItems": 1, "items": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number"}}},
                   "max_hop_um": {"type": "number"}}}}

# REG-LEAF-SPLIT 11-19 (FABLE-FIX-KV-HG K): kept copies of a pure registered soft leaf per consumer pin group (opt-in, absent =
# unchanged kits); gen_phys.write_type_kit -> reg_leaf_split.apply / install read it
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["reg_leaf_split"] = {
    "type": "array", "items": {"type": "object", "required": ["leaf", "copies"], "additionalProperties": False,
    "properties": {"leaf": {"type": "string", "minLength": 1},
                   "copies": {"type": "array", "minItems": 1, "items": {
                       "type": "object", "required": ["name", "pins", "site_um"], "additionalProperties": False,
                       "properties": {"name": {"type": "string", "minLength": 1},
                                      "pins": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 3}},
                                      "site_um": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number"}}}}}}}}

# Duplicate only selected data slices of a fixed-depth packed lane pad in the staged kit.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["lane_pad_fork"] = {
    "type": "object", "additionalProperties": False,
    "required": ["bound_sha256", "name", "tail", "slices", "sinks", "sites"],
    "properties": {
        "bound_sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"},
        "name": {"type": "string", "pattern": "^[A-Za-z_][A-Za-z_0-9]*$"},
        "tail": {"type": "integer", "minimum": 2},
        "slices": {"type": "array", "minItems": 1, "items": {
            "type": "array", "minItems": 3, "maxItems": 3, "prefixItems": [
                {"type": "string", "minLength": 1}, {"type": "integer", "minimum": 0}, {"type": "integer", "minimum": 0}]}},
        "sinks": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 1}},
        "sites": {"type": "object", "minProperties": 1, "additionalProperties": {
            "type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number", "minimum": 0}}}}}

# DIE-S81-92 R-COL-2 (B3x2): plan budgets that gen_phys already reads (gutter_block.tcl) were not in the schema -> G0 schema ERROR x3
SCHEMA["properties"]["budgets"]["properties"]["gutter_block_um"] = {"type": "number", "exclusiveMinimum": 0}
SCHEMA["properties"]["budgets"]["properties"]["gutter_block_min_span_um"] = {"type": "number", "exclusiveMinimum": 0}
SCHEMA["properties"]["budgets"]["properties"]["gutter_block_types"] = {"type": "array", "items": {"type": "string", "minLength": 1}}
SCHEMA["properties"]["budgets"]["properties"]["gutter_block_keep_types"] = {"type": "array", "items": {"type": "string", "minLength": 1}}   # GUTTER-KEEP 11-23


def main(argv):
    if len(argv) >= 2 and argv[1] == "validate":
        bad = 0
        for f in argv[2:]:
            errs = validate(load(f))
            for e in errs:
                print(f"{f}: ERROR {e}")
            print(f"{f}: {'FAIL' if errs else 'PASS'} ({len(errs)} errors)")
            bad |= bool(errs)
        return 1 if bad else 0
    if len(argv) >= 2 and argv[1] == "dump-schema":
        out = argv[2] if len(argv) > 2 else str(Path(__file__).with_name("die_plan.schema.json"))
        Path(out).write_text(json.dumps(SCHEMA, indent=1) + "\n")
        print(out)
        return 0
    print(__doc__)
    return 2


# S81-RLYBR-1 11-19 (relay_branch.join_rows, kit_istations.join_stations): an out-bus slice joins its station chain at stage k
# through k local flops (0 added cycles); stations 0..k-1 carry zeros in those bits
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["internal_stations"]["items"]["properties"]["join"] = {
    "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["bits", "stage"],
        "properties": {"bits": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "integer", "minimum": 0}},
                       "stage": {"type": "integer", "minimum": 1}, "src": {"type": "string"},
                       "src_um": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number"}},
                       "stage0_um": {"type": "number"}, "stage_um": {"type": "number"}}}}


# QC-COLL-FAULT 11-21 (kit_istations.or_group_stations): a 1-bit OUT bus fed by an OR cone of far-apart sources takes its
# stations as parallel same-depth chains, one per group (atoms matched by regex on the bound OR-cone leaves, ["*"] = the
# remainder); or_groups[0].regs_um = the row's regs_um (the priced chain).  0 cycles against the plain row.
SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["internal_stations"]["items"]["properties"]["or_groups"] = {
    "type": "array", "minItems": 2, "items": {"type": "object", "additionalProperties": False, "required": ["name", "match", "regs_um"],
        "properties": {"name": {"type": "string", "pattern": "^[A-Za-z][A-Za-z0-9_]*$"},
                       "match": {"type": "array", "minItems": 1, "items": {"type": "string", "minLength": 1}},
                       "regs_um": {"type": "array", "minItems": 1, "items": {"type": "array", "minItems": 2, "maxItems": 2, "items": {"type": "number"}}},
                       "note": {"type": "string"}}}}


# CBC-RULES-1119 (COORD r713, amended 11-19): die-level close-by-construction key read by tools/die_plan/cbc_pass.py.
# Absent or true = ON with the default thresholds (cbc_pass HOP_UM / DEPTH_LEVELS / TAP_SINKS / RESET_LEAF); false = off;
# an object = on (enabled false turns it off) with per-die threshold overrides.
SCHEMA["properties"]["cbc"] = {"oneOf": [{"type": "boolean"}, {
    "type": "object", "additionalProperties": False,
    "properties": {"enabled": {"type": "boolean"}, "hop_um": {"type": "number", "exclusiveMinimum": 25, "maximum": 405},
                   "depth_levels": {"type": "integer", "minimum": 4}, "tap_sinks": {"type": "integer", "minimum": 100},
                   "reset_leaf": {"type": "integer", "minimum": 1, "maximum": 48}, "note": {"type": "string"}}}]}

# C-LAND-REACH 11-26 (land_reach.py; row_normalize runs it when enabled; default off): re-seat a hard clock-landing core + band within the
# data-wire allowance of its port.  Absent = byte-identical plans and reports.
SCHEMA["properties"]["land_reach"] = {
    "type": "object", "additionalProperties": False,
    "properties": {"enable": {"type": ["integer", "boolean"]}, "margin_ps": {"type": "number", "maximum": 0},
                   "target_ps": {"type": "number", "maximum": 200}, "types": {"type": "string"},
                   "landings": {"type": "array", "uniqueItems": True, "items": {"type": "string"}},
                   "sidecar": {"type": "string"}, "note": {"type": "string"}}}

# Exact sites for existing DLY lockup latches. The physical kit checks their
# data connectivity, row legality and the exact launch and capture taps.
_PT["dly_latch_sites"] = {
    "type": "array", "minItems": 1, "items": {
        "type": "object", "additionalProperties": False,
        "required": ["latch", "master", "launch", "capture", "launch_tap", "capture_tap", "origin_um"],
        "properties": {
            "latch": {"type": "string", "pattern": r"^u_bound[.]u_fl_\S+$"},
            "master": {"type": "string", "pattern": "^(DLL|DHL)[A-Za-z0-9_]+$"},
            "launch": {"type": "string", "pattern": r"^u_bound[.]\S+$"},
            "capture": {"type": "string", "pattern": r"^u_bound[.]\S+$"},
            "launch_tap": {"type": "string", "pattern": "^clk(_t[0-9]+)?$"},
            "capture_tap": {"type": "string", "pattern": "^clk(_t[0-9]+)?$"},
            "origin_um": _XY,
        },
    },
}


if __name__ == "__main__":
    sys.exit(main(sys.argv))
