"""G0 die-plan check (TOPDOWN-PLAN): seconds, read-only, no EDA tools.

    python3 tools/die_plan/check.py PLAN.json [--out DIR] [--png] [--json-only] [--strict]

Checks (each finding is ERROR or WARN; G0 PASS = no ERROR):
  schema      structure + references (schema.validate): buses bound exactly once, no tie-offs, lane continuity
  geometry    partitions inside the die, on die.grid_um, pairwise non-overlapping; uncovered die area not in
              die.channels (WARN); partition larger than one hop without extra stations (WARN)
  abutment    every port's src face and dst face coincide (same line, window inside both edges, or on the die edge
              for @die); the pins (schema.pin_positions) land on tracks in BOTH partition frames; ports sharing a
              face + layer do not overlap; ft slot buses sit on the slot's in/out face; every instance of a
              replicated type yields the IDENTICAL pin table (bus, bit, layer, type-frame face and coordinate)
  layers      port and ft layers <= die.layer_budget.partition_signal_max
  m89_signals METHODOLOGY 5.1 / ruling 9.3 (B#12 2026-10-24): no signal on M8/M9 -- they carry only the die clock
              spine, die reset and PG.  ERROR for die_use ft_reserved, ft_route_layers / lane route_layers / port /
              bus / spare-slot / face_layers / ft slot / channel layers on M8/M9, type ft_budget on M8/M9, and
              partition_signal_max above M7
  faces       per partition face: pins / um <= face_pins_per_um averaged over every face_window_um window (all
              layers together, at most face_pin_layers layers per port); per port + layer pins / tracks <= pin_track_max
  cuts        cut sweep every cut_step_um, vertical and horizontal lines: the bits of every lane route crossing the
              line against the free tracks (M4-M7, core OBS union removed, per-layer FT-band shares or ft_track_frac); full line and per partition
              segment <= cut_ratio_max (the die layers M8/M9 add no signal capacity, ruling 9.3; the M8/M9-only
              ratio is still reported as research info)
  hops        every register-to-register hop of every lane <= reach (lane.reach_um, else die.reach_um; both capped
              at the 405-um M4-M7 signal reach, ruling 9.3); ft stations <= ft_station_max_um (default 405, R3,
              ruling 9.4) apart; a plan budget above 405 is an ERROR
  types       type count, instances per type, near-duplicate types (same outline + interface, other offsets: merge
              them; replicated types should declare type-frame pin windows)
  latency     the latency table lists every lane and equals Plan.lane_latency() (only source for RTL + compiler)
  ft_channel_tracks (ERROR; budgets.ft_channel_tracks warn|off) ft bit sites in each vertical channel beside a hard core
              <= budgets.ft_channel_track_max (0.70) of budgets.ft_channel_tracks_per_um (45.6) tracks/um
  pin_sites   (ERROR, pin_sites.py) two different interior pins of a type (taps incl. arst_n / start_i, reset outs, straps,
              reset spine, landing_contract pins) on one layer site: GRT-0080 'Invalid pin placement' at route
  collector_reach (ERROR, SEAM-HOP-1, collector_reach.py) every ACTIVE reverse-collector edge (reset relay -> parent on the path
              from a collector source tap to the root) and source -> tap hop <= 405 um: the rule landing_collector.build_local
              enforces at bind ("EMIT <type>: reverse collector a->b: N um exceeds 405")
  seam_hop    (advisory, SEAM-HOP-1, seam_hop.py) per lane, the hop from the last station inside one partition to the first
              station of the next one (through the seam pin, Manhattan) over the 405-um signal reach: WARN only, off with
              --seam-hop off, ignored by --strict
  r8          COORD R8 bus-coherent latency on BINDER2's as-built bus groups (--groups bus_groups.json, else
              PLANDIR/{r8,bind}/bus_groups.json): one added delay per as-built bus, equal across replicated consumers, no
              as-built order inversion, one landing pad per site of a replicated type (r8.py); depth = the R8 landing
              table (--landing, else PLANDIR/**/<die>_r8_landing.json from gen.py latency --groups) or the bound top
  hard_pinreg registered-pin hard types (hard_pinreg.py): single hard core with registered_pins + lib, no ft slots;
              every lib corner view has setup+hold on every input and clk->q on every output (fail closed)
  abut_pairs  (abut_g0.py, --abut-rule) REPORT-ONLY (COORD 12-05): hard cores of a type that overlap, abut pin on pin or
              leave < 10.8 um with >= 16 facing pins that do not cross straight; WARN only, never an ERROR
  clock/reset every non-hard type has a clock tap inside its outline on a die layer and a reset synchronizer;
              data_reset false, epoch bit true (schema)
  clock_mesh  (--clock-build DIR, repeatable; COORD PATH-S81-PD12 ruling A 10-27) the die clock mesh build in DIR is
              ONE connected net: an M8-M9 VIA89 at every strap crossing, emitted (mesh.json meta.mesh_vias) and in the
              routed DB (OT_MESH_VIAS of combo_<corner>.log); ERROR in G0 and G0C (die_clock_mesh.mesh_via_findings)
  start_tap_ports (ERROR, start_tap_ports.py, C-START-TAP-PORT-MISSING) every START stage clock_port t_st_<id>__clk exists on the die clock
              Verilog (--die-ctree / OT_DIE_CTREE); WARN when no die clock Verilog can be resolved
  clock_entry_macro (G0C) plan clock entry / island (clock_entries.json) over a hard-core macro of core_macros.json
  merged_clock_view (G0C, HBM-STREETS-3, COORD 10-27 19:12 ruling 1) every merged core tap (merged_clock_ports) checked on
              its own vs the native LEF+Liberty (merged_core_clocks.audit): mismatch = ERROR; a core with no native view is
              a PENDING-VIEW item (never PASS: verdict PENDING-VIEW, exit 3 when it is the only finding class)
  streets     (G0C, METHODOLOGY 12.10c street rule, streets.py) street_reach: every hard-core point <= 400 um from the
              street network (free area >= die.streets.width_um wide, largest connected component); street_width: width >=
              (clock + hold + FT repeater widths) / 0.6; street_clock_leg: no die-clock H-tree leg / driver of a
              --clock-build across a hard core, unplaced build rows = ERROR; street_die_leg: no lane station inside a core
  core_pg     (PG-CORECONN-2) a type placing hard-core / hardened macros (non-PHY) with core_pg_connect: false, or a
              macro LEF whose VDD/VSS pins no connect rule reaches (no M4/M5/M6/M7 pin, or every tile strap over them
              cut by the view's strap-layer OBS at the placement): WARN; ERROR with --strict-core-pg.  The static
              strap-reach judgement (PG-CORECONN-4R, line PG-MACRO-UNREACHABLE) is always WARN (report-only; sign-off
              pg_connectivity measures the routed DB)
  plan_geom   (G0C, OWNER 12.23 (A), plan_geom.py) the EXISTING AUTO-GEOM rules at the SAME limits on the geometry the plan
              fixes per non-hard type: geom_clock_reach (every plan sink <= 220 um from its nearest clock entry),
              geom_tap_sinks (die-clock sinks per grid tap <= 1500, plan sinks = lower bound), geom_pin_reg (pin -> plan
              register site p90 <= 30 / max <= 150), geom_r2r (plan stages <= 405), geom_aspect (<= 2.0),
              geom_partial_face (plan pin table); granted exceptions kept (plan_geom.EXCEPTIONS)
  G0C (--completeness): hard_cores, core_faces, complete, clock_entry_macro; PLAN-TOOL5 cross-die rules die_io_plan (die_io.py),
              cut_lines / reach / face_tracks / ft_budget (xdie.py, per-layer reach table reach.py)
  xtap_latency (WARN only, XTAP-SWEEP-1 11-11) ft hops between taps whose modeled source latency differs > 50 ps and no
              clock.ft_hop_lockup (xtap flop / latch); one [xtap-count] line
  band_capacity (HEAD-PLAN-R4 11-17) landing band fill from PLANDIR/band_fill/<type>.json (band_capacity.py measure on the
              synthesized netlist), band area from the plan's current native_stage_groups rect: WARN > 0.7, ERROR > 1.0
  landing_band_core (ERROR, FLOW-FLEET-R1 11-22, closure lever 7, landing_band_core.py) every landing band of a placed type
              (clock.landing_contract bands / native_stage_groups / group_rects_um) clear of every core / macro footprint
              (placement_boxes, no halo); touching is legal.  S81 kv_leaf t5: a regrid put vp cores on ft0_i / ft1_i / monitor_0.
              ERROR only for an overlap new or larger vs --band-base PLAN (the event's base plan of record); inherited = WARN
              (listed in the summary); no --band-base = WARN for all
  tap_sink_cap (WARN default / --tap-sink-cap error, XTAP-SWEEP-1 11-11) a clock tap whose plan sink count exceeds gen_phys._tap_cap (3000 grid /
              1500 density; lower bound without a sink inventory); one [tapcap-count] line
Outputs in --out (default: next to the plan): g0_report.json and, with --png, die_plan.png (the G1 render).
"""
import argparse
import bisect
from functools import cache
import json
import math
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reach as RT  # noqa: E402
import schema as S  # noqa: E402
from schema import DIE_PART, OPP  # noqa: E402

EPS = 1e-6
PART_FT_LAYERS = dict(H=("M4", "M6"), V=("M5", "M7"))   # in-partition ft layers (M2/M3 are cell-local)
FT_TRACK_FRAC = 0.25                                       # default share of those tracks a partition gives to ft


def lnum(name):
    return int(name[1:])


# G0C (COORD 10-23 ~20:10): the plan-completeness / hard-core rules are ERRORs only under `check.py --completeness`;
# plain G0 reports them as WARN "[G0C] ..." so a plan that passed G0 keeps passing while it is completed.
G0C_CHECKS = ("hard_cores", "cell_budget", "core_faces", "complete",
              # PLAN-TOOL5 (COORD die-plan visual review 10-23, cross-die items (a)-(e)): die_io.py / xdie.py
              "die_io_plan", "cut_lines", "reach", "face_tracks", "ft_budget",
              # HBM-MU-QUAD-6/CLK (COORD 10-27): a core clock entry (12.8a) / its island never sits over a hard-core macro
              "clock_entry_macro", "merged_clock_view",
              # HBM-STREETS-1 (OWNER 10-27 ~18:4x, METHODOLOGY 12.10c): street rule (streets.py)
              "street_reach", "street_width", "street_clock_leg", "street_die_leg",
              # OWNER 12.23 (A) 10-30 (AUTOBUILD-GATE-1): the existing AUTO-GEOM rules at PLAN time (plan_geom.py)
              "geom_clock_reach", "geom_tap_sinks", "geom_pin_reg", "geom_r2r", "geom_aspect", "geom_partial_face")


class Report:
    def __init__(self, completeness=False):
        self.items = []
        self.completeness = completeness

    def err(self, check, msg, **kw):
        if check in G0C_CHECKS:
            kw["g0c"] = True
            if not self.completeness:
                self.items.append(dict(level="WARN", check=check, msg="[G0C] " + msg, **kw))
                return
        self.items.append(dict(level="ERROR", check=check, msg=msg, **kw))

    def warn(self, check, msg, **kw):
        self.items.append(dict(level="WARN", check=check, msg=msg, **kw))

    def errors(self):
        return [i for i in self.items if i["level"] == "ERROR"]

    def pending(self, check, msg, **kw):
        """PENDING-VIEW item (HBM-STREETS-3): never an ERROR, never a PASS."""
        self.items.append(dict(level="PENDING-VIEW", check=check, msg=msg, g0c=True, **kw))

    def pendings(self):
        return [i for i in self.items if i["level"] == "PENDING-VIEW"]


def check_merged_clock_view(P, R):
    """merged_clock_view: merged_core_clocks.audit over every merged core tap (no stop at the first core)."""
    import merged_core_clocks as MC
    rows = MC.audit(P)
    for r in rows:
        if r["status"] == "FAIL":
            R.err("merged_clock_view", r["msg"], type=r["type"])
        elif r["status"] == "PENDING-VIEW" and R.completeness:
            R.pending("merged_clock_view", r["msg"], type=r["type"])
    by = defaultdict(int)
    for r in rows:
        by[r["status"]] += 1
    mods = sorted({r["module"] for r in rows if r["status"] == "PENDING-VIEW"})
    return dict(taps=len(rows), by_status=dict(by), pending_view_modules=mods)


def on_grid(v, g):
    k = v / g
    return abs(k - round(k)) < 1e-6


def face_line(rect, face):
    """(axis coordinate of the face line, lo, hi along the face)."""
    x0, y0, x1, y1 = rect
    return {"E": (x1, y0, y1), "W": (x0, y0, y1), "N": (y1, x0, x1), "S": (y0, x0, x1)}[face]


def on_track(c, L):
    k = (c - L["offset_um"]) / L["pitch_um"]
    return abs(k - round(k)) < 1e-4


# --------------------------------------------------------------------------------------------------- geometry
def check_ft_macro_sites(P, R):
    """Reject station cells inside placed SRAM/ROM/core footprints at actual bit sites."""
    import gen_phys
    import ft_bit_sites
    from ft_full_stage import load
    from placement_obstacles import probe_blockages
    count = 0
    for tn, t in P.types.items():
        try:
            boxes = S.placed_macro_boxes(t)
            # Match G2 placement blockages, including reuse leaves without LEFs.
            # Split-core containers stay open between their actual hard cuts.
            for c in probe_blockages(t):
                x, y = c['origin_um']; w, h = c['outline_um']
                boxes.setdefault(c['inst'], (x, y, x+w, y+h))
        except ValueError as exc:
            R.err('geometry', f'type {tn}: {exc}', type=tn)
            continue
        try:
            full = load(P, tn)
        except (ValueError, KeyError, OSError) as exc:
            R.err('geometry', f'type {tn}: invalid full-stage FT packet: {exc}', type=tn)
            continue
        if not boxes or not t.get('ft_slots'):
            continue
        pins = defaultdict(dict)
        for bus, bit, _layer, x, y, face in gen_phys.type_pins(P, tn):
            pins[bus][bit] = (x, y, face)
        for slot in t['ft_slots']:
            try:
                ft_bit_sites.validate_slot(slot)
            except ValueError as exc:
                R.err('geometry', f'type {tn} slot {slot["name"]}: {exc}', type=tn)
                continue
            name = slot['name']; stages = int(slot.get('stations', 1)); hits = 0; example = None
            # stations_in (DIE-S81-85 11-09): the slot's stations are registers of these hard children, so a station
            # inside one of them is that child's own cell; every other macro is still checked
            own = set(slot.get('stations_in') or ())
            unknown = own - {hc['inst'] for hc in t.get('hard_cores') or []}
            if unknown:
                R.err('geometry', f'type {tn} slot {name}: stations_in names no hard core of the type: {sorted(unknown)}', type=tn)
            sboxes = {m: b for m, b in boxes.items() if m not in own}
            if name in full:
                for (j,bit), row in full[name].items():
                    x,y=row['xy']; w,h=row['size']
                    for macro,(x0,y0,x1,y1) in sboxes.items():
                        if min(x+w,x1)-max(x,x0)>EPS and min(y+h,y1)-max(y,y0)>EPS:
                            hits+=1; example=example or (j,bit,macro); break
                if hits:
                    j,bit,macro=example; count+=hits
                    R.err('geometry', f'type {tn} slot {name}: {hits} exact full-stage cells intersect physical macros (stage {j}, bit {bit}, macro {macro})', type=tn)
                continue
            pi, po = pins[name+'_i'], pins[name+'_o']
            for bit in sorted(set(pi) | set(po)):
                ap = pi.get(bit) or po[bit]; bp = po.get(bit) or pi[bit]
                from die_hop_scan import input_site, normal_slot
                a, b = input_site(ap), input_site(bp); route = zroute(a, b, ap[2], bp[2]); length = plen(route)
                normal = normal_slot(P, tn, name, full=full)
                for j in range(stages):
                    if name in full:
                        row = full[name][j,bit]; x,y = row['xy']; w,h = row['size']
                        rect = (x,y,x+w,y+h)
                    elif slot.get('bit_sites_um') and j > 0:
                        x, y = slot['bit_sites_um'][j-1][bit]; w, h = slot['bit_site_cell_um']
                        rect = (x, y, x+w, y+h)
                    else:
                        xy = a if (j == 0 and normal) or slot.get('bit_sites_um') else tuple(slot['regs_um'][j]) if slot.get('regs_um') else point_at(route, length*j/stages)
                        x, y = xy; rect = (x, y, x, y)
                    for macro, (x0,y0,x1,y1) in sboxes.items():
                        # Centres have no extent; explicit cells must clear with their whole envelope.
                        hit = (x0+EPS < rect[0] < x1-EPS and y0+EPS < rect[1] < y1-EPS) if rect[0] == rect[2] else (min(rect[2],x1)-max(rect[0],x0)>EPS and min(rect[3],y1)-max(rect[1],y0)>EPS)
                        if hit:
                            hits += 1; example = example or (j, bit, macro); break
            if hits:
                j, bit, macro = example; count += hits
                R.err('geometry', f'type {tn} slot {name}: {hits} actual-bit station cells/sites intersect physical macros (stage {j}, bit {bit}, macro {macro})', type=tn)
    return count


FT_CHANNEL_TRACKS_PER_UM = 45.6      # FABLE-PD-S81-0720: t34 west seam, 1,385 GRT-usable vertical tracks over 30.37 um
FT_CHANNEL_TRACK_MAX = 0.70          # FABLE-CLOSURE-STRATEGY 11-17: blocking per-channel use


def ft_channels(t, per_um=FT_CHANNEL_TRACKS_PER_UM):
    """[(rect, bits, util)] of every vertical channel beside a placed macro of type t: the strip from the macro's west
    (east) face to the nearest macro or outline edge on that side whose y span overlaps it, over the macro's y span.
    bits = explicit ft station bit sites (bit_sites_um, every stage, of the N/S-face slots) whose lower-left lies inside the strip;
    util = bits / (per_um x width).  Abutted faces (width <= EPS) carry no channel."""
    boxes = list(S.placed_macro_boxes(t).values())
    W = float((t.get("outline_um") or [0, 0])[0])
    sites = [xy for sl in t.get("ft_slots") or [] if {sl.get("in_face"), sl.get("out_face")} <= {"N", "S"}
             for st in sl.get("bit_sites_um") or [] for xy in st]          # N/S lanes run along a vertical channel; E/W cross it
    seen, out = set(), []
    for (x0, y0, x1, y1) in boxes:
        ov = [b for b in boxes if b[1] < y1 - EPS and b[3] > y0 + EPS]
        west = max([b[2] for b in ov if b[2] <= x0 + EPS] + [0.0])
        east = min([b[0] for b in ov if b[0] >= x1 - EPS] + [W])
        for lo, hi in ((west, x0), (x1, east)):
            key = (round(lo, 3), round(hi, 3), round(y0, 3), round(y1, 3))
            if hi - lo <= EPS or key in seen:
                continue
            seen.add(key)
            bits = sum(1 for x, y in sites if lo - EPS <= x < hi - EPS and y0 - EPS <= y <= y1 + EPS)
            if bits:
                out.append(((lo, y0, hi, y1), bits, bits / (per_um * (hi - lo))))
    return out


def check_ft_channel_tracks(P, R, max_msgs=40):
    """FT-CHANNEL-TRACKS-1 (S81-DIE-R3 11-17, FABLE-CLOSURE-STRATEGY): ft station bits packed into a narrow channel beside a
    hard core overflow its vertical tracks at GRT (S81 strip t34: 1,766 bits in the 30.4-um VE_m west seam, util 1.12 ->
    GRT-0116 M6/M8 overflow).  ERROR when bits / (budgets.ft_channel_tracks_per_um x width) > budgets.ft_channel_track_max
    (0.70); budgets.ft_channel_tracks = "warn" reports only, "off" skips.  Fix = move the core (core_place seed) or the slot."""
    B = P.budgets
    mode = B.get("ft_channel_tracks", "error")
    if mode == "off":
        return {}
    lim = float(B.get("ft_channel_track_max", FT_CHANNEL_TRACK_MAX)); per = float(B.get("ft_channel_tracks_per_um", FT_CHANNEL_TRACKS_PER_UM))
    say = R.err if mode == "error" else R.warn
    worst, over, n = {}, 0, 0
    for tn, t in sorted(P.types.items()):
        if not t.get("ft_slots"):
            continue
        try:
            chans = ft_channels(t, per)
        except ValueError:
            continue                                    # check_ft_macro_sites reports the bad macro record
        for (lo, y0, hi, y1), bits, u in chans:
            if u > worst.get(tn, (0,))[0]:
                worst[tn] = (round(u, 3), bits, round(hi - lo, 2), [round(lo, 2), round(y0, 2), round(hi, 2), round(y1, 2)])
            if u > lim + EPS:
                over += 1
                if n < max_msgs:
                    n += 1
                    say("ft_channel_tracks", f"type {tn}: {bits} ft bit sites in the {hi - lo:.2f}-um channel x {lo:.2f}-{hi:.2f} "
                        f"y {y0:.2f}-{y1:.2f} = {u:.2f} of {per:g} tracks/um > {lim:g}", type=tn)
    top = sorted(worst.items(), key=lambda kv: -kv[1][0])[:10]
    return dict(limit=lim, tracks_per_um=per, mode=mode, over=over, worst={k: v for k, v in top})


def check_clock_entry_macro(P, R, plan_dir=None, macros_file=None, entries_file=None, eps=1e-3):
    """HBM-MU-QUAD-6/CLK (COORD 10-27, METHODOLOGY 12.8a): every hard core's plan clock entry (PLANDIR/clock_entries.json,
    core frame) sits in a std-cell region: its island rect and its point must not overlap any macro rectangle (+ halo) of
    that core's module in the plan macro sidecar (PLANDIR/core_macros.json, opentallas.core_macros.v1: cores[module] =
    {status KNOWN|NONE|UNKNOWN, macros[{name, rect_um}]}, halo_um).  Overlap = ERROR (G0C); touching edges is legal.
    Missing sidecar / entries, modules with UNKNOWN macro positions and hard cores without an entry are WARN."""
    out = dict(entries=0, checked=0, over_macro=0, unknown_macros=0, no_entry=0, sidecar=None)
    pd = Path(plan_dir) if plan_dir else None
    mf = Path(macros_file) if macros_file else (pd / "core_macros.json" if pd else None)
    ef = Path(entries_file) if entries_file else (pd / "clock_entries.json" if pd else None)
    if not ef or not ef.is_file():
        return out
    CEN = json.loads(ef.read_text())
    if not mf or not mf.is_file():
        R.warn("clock_entry_macro", f"no core macro sidecar ({mf}): clock entries vs hard-core macros unchecked")
        return out
    MAC = json.loads(mf.read_text())
    out["sidecar"] = str(mf)
    halo = float(MAC.get("halo_um", 0.0))
    cores = MAC.get("cores", {})

    def ov(a, b):
        return (min(a[2], b[2] + halo) - max(a[0], b[0] - halo) > eps and
                min(a[3], b[3] + halo) - max(a[1], b[1] - halo) > eps)

    def pin(p, b):
        return b[0] - halo + eps < p[0] < b[2] + halo - eps and b[1] - halo + eps < p[1] < b[3] + halo - eps

    unknown, seen = set(), set()
    for tn, t in P.types.items():
        ents = CEN.get(tn) or {}
        for c in t.get("hard_cores", []) or []:
            inst = c.get("inst")
            e = ents.get(inst)
            if not isinstance(e, dict):
                e = ents.get(re.sub(r"__q\d+$", "", inst or ""))      # hub split u_x__q0/__q1 share u_x's entry
            if not isinstance(e, dict):
                out["no_entry"] += 1
                R.warn("clock_entry_macro", f"type {tn} hard core {inst} ({c.get('module')}): no plan clock entry", type=tn)
                continue
            out["entries"] += 1
            m = c.get("module")
            cm = cores.get(m) or {}
            if cm.get("status") != "KNOWN":
                if cm.get("status") != "NONE" and m not in unknown:
                    unknown.add(m)
                    R.warn("clock_entry_macro", f"module {m}: macro positions {cm.get('status', 'not in sidecar')} -- "
                           "clock entry vs macros unchecked", type=tn)
                continue
            out["checked"] += 1
            key = (m, tuple(e["xy_um"]), tuple(e["island_um"]))
            hits = [mm.get("name") for mm in cm.get("macros", [])
                    if ov(e["island_um"], mm["rect_um"]) or pin(e["xy_um"], mm["rect_um"])]
            if hits:
                out["over_macro"] += 1
                if key not in seen:
                    seen.add(key)
                    R.err("clock_entry_macro", f"type {tn} core {inst} ({m}): clock entry {e['xy_um']} / island "
                          f"{e['island_um']} over macro(s) {hits[:3]} (+halo {halo:g}): move the entry to a std-cell "
                          "region at the core's clock centroid (12.8a)", type=tn)
    out["unknown_macros"] = len(unknown)
    return out


def channel_flows(P):
    """declared partition channels that state a bit count ("N bits" in channel.reason): a flow along the channel's
    long axis through its centre (die frame), for the per-street demand."""
    import re as _re
    out = []
    for n, p in P.parts.items():
        for k, ch in enumerate(P.types[p["type"]].get("channels", []) or []):
            m = _re.search(r"(\d+)\s*bits", str(ch.get("reason", "")))
            if not m or not ch.get("rect_um"):
                continue
            x, y, w, h = ch["rect_um"]
            a, b = ((x, y + h / 2), (x + w, y + h / 2)) if w >= h else ((x + w / 2, y), (x + w / 2, y + h))
            a, b = P.to_die(n, a), P.to_die(n, b)
            if abs(a[0] - b[0]) < 1e-6 or abs(a[1] - b[1]) < 1e-6:
                out.append((f"{n}/channel{k}", int(m.group(1)), [tuple(a), tuple(b)]))
    return out


def phy_core_station_exempt(P, ko, pts):
    """COORD 11-12 (DIE-KV-99 ask a, APPROVED): a die lane station INSIDE a signed PHY hard core is that core's own
    interior, which the core builds and signs itself, so it is not a die leg over a foreign core (street_die_leg).
    Exempt only when the keepout is a die io rect of kind phy_macro whose part is a hard partition and the station
    lies in no other keepout.  Hops from the PHY pins to the first station outside the core stay checked (lane hop
    rules are unchanged), and clock legs / clock points are never exempt.  Returns (kept points, exempt points)."""
    hard_phy = set()
    for e in P.die.get("io") or []:
        if str(e.get("kind")) != "phy_macro":
            continue
        part = P.parts.get(e.get("part"))
        if part is not None and P.types.get(part.get("type"), {}).get("hard"):
            hard_phy.add("io/" + str(e.get("name")))
    if not hard_phy:
        return pts, []

    def _in(q, r):
        return r[0] < q[0] < r[2] and r[1] < q[1] < r[3]

    phy = [r for r in ko if str(r[4]) in hard_phy]
    rest = [r for r in ko if str(r[4]) not in hard_phy]
    kept, ex = [], []
    for q in pts:
        if (q[2] == "lane_station" and any(_in(q[1], r) for r in phy)
                and not any(_in(q[1], r) for r in rest)):
            ex.append(q)
        else:
            kept.append(q)
    return kept, ex


def check_streets(P, R, plan_dir=None, clock_builds=(), geo=None, max_msgs=40, png=None, keep=None):
    """METHODOLOGY 12.10c STREET RULE (G0C, streets.py): hard cores on a street grid, every core point <= reach_um
    (400) from the street network, street width >= repeater + hold + FT budget / fill, no clock leg (clock builds:
    htree legs, driver sites, unplaced rows) across a hard core, every die lane station off the hard cores."""
    import die_clock as DC
    import streets as ST
    ko = DC.keepouts(P)
    cfg = ST.config(P.die.get("streets"))
    legs, pts, unpl = [], [], []
    for b in clock_builds or ():
        lg, pt, up = ST.clock_build_legs(b)
        legs += lg
        pts += pt
        unpl += up
    flows = []
    for lid, (lpts, regs, _xs) in (geo or {}).items():
        pts += [(f"{lid}#{k}", tuple(p), "lane_station") for k, p in enumerate(regs[1:-1], 1)]
        try:
            bits = int(P.ports[P.lanes[lid]["ports"][0]]["width"])
        except (KeyError, IndexError, TypeError, ValueError):
            bits = 0
        flows.append((lid, bits, [tuple(q) for q in lpts]))
    flows += channel_flows(P)
    pts, phy_exempt = phy_core_station_exempt(P, ko, pts)
    # HBM-STREETS-2 (COORD 10-27 18:52): per-street demand replaces the flat 34.56-um width; a plan may still pin the
    # legacy flat width with die.streets.mode = "flat"
    if str((P.die.get("streets") or {}).get("mode", "demand")) == "flat":
        flows = None
    A = ST.analyze(float(P.W), float(P.H), ko, cfg, legs, pts, unpl, flows=flows)
    A["phy_core_exempt"] = [dict(name=q[0], xy=list(q[1])) for q in phy_exempt]
    if png:
        ST.render(A, ko, png, float(P.W), float(P.H), P.name)
    if keep is not None:
        keep.append((A, ko))      # ROOT-MERGE-82: run() renders streets.png AFTER the G1 render (see run)
    # severity (COORD 10-27 18:52): ERROR on hbm (12.10c); REPORT-ONLY (WARN) on the other dies until their own ruling;
    # die.streets.enforce overrides
    enforce = (P.die.get("streets") or {}).get("enforce")
    if enforce is None:
        enforce = str(getattr(P, "name", "")).lower().startswith("hbm")
    emit = R.err if enforce else R.warn
    n = {}
    for chk, core, msg in A["errors"]:
        n[chk] = n.get(chk, 0) + 1
        if n[chk] <= max_msgs:
            emit(chk, msg)
    for chk, c in n.items():
        if c > max_msgs:
            emit(chk, f"... {c - max_msgs} more {chk} findings (g0_report summary.streets)")
    over = [c for c in A["cores"] if c["street_dist_um"] is None or c["street_dist_um"] > cfg["reach_um"] + 1e-6]
    return dict(enforce=bool(enforce), cfg={k: v for k, v in cfg.items()}, clock_builds=len(clock_builds or ()), streets=A["streets"], cores=len(A["cores"]), cores_over_reach=len(over),
                worst_cores=A["worst_cores"], clock_legs=len(legs), clock_legs_over_core=len(A["legs_over_core"]),
                legs_over_core=A["legs_over_core"][:50], points_in_core=len(A["points_in_core"]),
                points_in_core_rows=A["points_in_core"][:50], unplaced=len(unpl), counts=n)


def check_geometry(P, R):
    g = P.grid
    for nm, base in [("ORFS base lattice", S.BASE_LATTICE_UM)] + \
            [(f"{L} pitch", P.layers[L]["pitch_um"]) for L in sorted(P.layers) if int(L[1:]) >= 4]:
        k = g / base
        if abs(k - round(k)) > 1e-6:
            R.err("geometry", f"die.grid_um {g:g} is not a multiple of the {nm} {base:g} um")
    W, H = P.W, P.H
    rects = {n: P.rect(n) for n in P.parts}
    for n, (x0, y0, x1, y1) in rects.items():
        if x0 < -EPS or y0 < -EPS or x1 > W + EPS or y1 > H + EPS:
            R.err("geometry", f"partition {n} {fmt_rect((x0, y0, x1, y1))} outside the die {W}x{H}", part=n)
        for v in (x0, y0):
            if not on_grid(v, P.grid):
                R.err("geometry", f"partition {n} origin {x0},{y0} not on the {P.grid}-um grid", part=n)
                break
    for tn, t in P.types.items():
        for v in t["outline_um"]:
            if not on_grid(v, P.grid):
                R.err("geometry", f"type {tn} outline {t['outline_um']} not on the {P.grid}-um grid", type=tn)
                break
    names = sorted(rects, key=lambda n: rects[n][0])
    xs = [rects[n][0] for n in names]
    for i, a in enumerate(names):
        ax0, ay0, ax1, ay1 = rects[a]
        j = i + 1
        while j < len(names) and xs[j] < ax1 - EPS:
            b = names[j]
            bx0, by0, bx1, by1 = rects[b]
            if min(ax1, bx1) - max(ax0, bx0) > EPS and min(ay1, by1) - max(ay0, by0) > EPS:
                R.err("geometry", f"partitions {a} and {b} overlap", part=a, other=b)
            j += 1
    area = sum((r[2] - r[0]) * (r[3] - r[1]) for r in rects.values())
    chan = 0.0
    chans = []
    for c in P.die.get("channels", []):
        r = P.channel_rect(c)
        chan += max(0.0, r[2] - r[0]) * max(0.0, r[3] - r[1])
        if "ports" in c:
            vert = (r[2] - r[0]) < (r[3] - r[1])            # vertical channel: wires cross it horizontally
            _bt = c.get("between") or []
            if len(_bt) == 2 and _bt[0] in rects and _bt[1] in rects:
                # the partitions the channel lies between decide the orientation (a gap wider than the
                # partitions are tall, e.g. s_1N_x06 | s_2N_x06 after a refloor, is still a vertical channel)
                _a, _b = rects[_bt[0]], rects[_bt[1]]
                _xsep = _a[2] <= _b[0] + EPS or _b[2] <= _a[0] + EPS
                _ysep = _a[3] <= _b[1] + EPS or _b[3] <= _a[1] + EPS
                _xov = min(_a[2], _b[2]) - max(_a[0], _b[0]) > EPS
                _yov = min(_a[3], _b[3]) - max(_a[1], _b[1]) > EPS
                if _xsep and _yov and not _ysep:
                    vert = True
                elif _ysep and _xov and not _xsep:
                    vert = False
            along, wdir = ((r[3] - r[1]), "H") if vert else ((r[2] - r[0]), "V")
            tr = sum(along / P.layers[L]["pitch_um"] for L in c["layers"] if P.layers[L]["dir"] == wdir)
            bits = sum(S.port_pins_count(P.ports[q]) for q in c["ports"])
            ratio = bits / tr if tr else math.inf
            if abs((r[2] - r[0] if vert else r[3] - r[1]) - c["width_um"]) > 1e-3:
                R.err("geometry", f"channel {c.get('name', '?')}: gap between {c['between']} is "
                      f"{(r[2] - r[0] if vert else r[3] - r[1]):g} um, width_um {c['width_um']:g}")
            if ratio > P.budgets["cut_ratio_max"] + EPS:
                R.err("cuts", f"channel {c.get('name', '?')}: {bits} pins on {tr:.0f} {wdir} tracks = {ratio:.2f} > "
                      f"{P.budgets['cut_ratio_max']}")
            chans.append(dict(name=c.get("name"), between=c["between"], rect_um=[round(v, 4) for v in r],
                              width_um=c["width_um"], area_mm2=round((r[2] - r[0]) * (r[3] - r[1]) / 1e6, 5),
                              bits=bits, tracks=round(tr), ratio=round(ratio, 4)))
    gap = W * H - area - chan
    if gap > 0.001 * W * H:
        R.warn("geometry", f"{gap / 1e6:.3f} mm2 ({100 * gap / (W * H):.1f}% of the die) is neither partition nor a "
               "die.channels entry with a reason")
    for tn, t in P.types.items():
        w, h = t["outline_um"]
        for sl in t.get("ft_slots", []):
            fs = {sl["in_face"], sl["out_face"]}
            span = w if fs == {"E", "W"} else h if fs == {"N", "S"} else (w + h) / 2.0
            if span > P.reach * sl.get("stations", 1) + EPS:
                R.warn("geometry", f"type {tn} slot {sl['name']}: crossing ~{span:.0f} um > {sl.get('stations', 1)} "
                       f"station(s) x reach {P.reach:.0f} (see hops)", type=tn)
    macro_hits = check_ft_macro_sites(P, R)
    return dict(partition_area_mm2=area / 1e6, channel_area_mm2=chan / 1e6, uncovered_mm2=max(gap, 0) / 1e6,
                fill=area / (W * H), planned_channels=chans, station_macro_intersections=macro_hits)


def check_kit_core_fit(P, R):
    """KITFIT-1116 (S81 F2s3: 372 half pairs overlapping by 1.116 um at their kit offsets passed G0): every hard core placed at origin_um +
    track_offset_um as gen_phys.type_macros places it; an overlap, a halo breach (type macro_halo_um) or a box outside the outline is an ERROR"""
    import kit_fit as KF
    msgs = KF.findings(P.types, core_margin=KF.CORE_MARGIN_UM)
    for m in msgs:
        R.err("kit_fit", m)
    return dict(findings=len(msgs))


def fmt_rect(r):
    return "[" + ",".join(f"{v:g}" for v in r) + "]"


# --------------------------------------------------------------------------------------------------- abutment
def check_abutment(P, R):
    """returns {(part, die_face): [(coord, layer, port)]} for the face-density check."""
    face_pins = defaultdict(list)
    type_tables = defaultdict(dict)    # type -> {inst: {(bus, bit): (layer, tface, coord)}}
    for part, inst in P.parts.items():
        if P.types[inst["type"]].get("superset"):
            type_tables[inst["type"]][part] = {}
    smax = lnum(P.layer_budget["partition_signal_max"])
    for pid, pr in P.ports.items():
        f = pr["face"]
        # per-face layer sets (COORD 10-23): a type may list face_layers[type face]; then every pin layer on that
        # face must be in the set, and a layer above partition_signal_max is allowed only when EVERY partition end
        # lists it for its face (still <= M7: an M8/M9 face layer is an m89_signals ERROR, ruling 9.3)
        pend = []
        if pr["src"]["part"] != DIE_PART:
            pend.append((pr["src"]["part"], f))
        if pr["dst"]["part"] != DIE_PART:
            pend.append((pr["dst"]["part"], OPP[f] if pr["src"]["part"] != DIE_PART else f))
        fl = [(pt, P.type_face(pt, df), P.ptype(pt).get("face_layers", {}).get(P.type_face(pt, df)))
              for pt, df in pend]
        for ln in pr["layers"]:
            for pt, tf, allowed in fl:
                if allowed is not None and ln not in allowed:
                    R.err("layers", f"port {pid}: pin layer {ln} not in {pt}'s face_layers[{tf}] {allowed}",
                          port=pid)
            if ln in P.layers and lnum(ln) > smax and not (fl and all(a and ln in a for _, _, a in fl)):
                R.err("layers", f"port {pid}: pin layer {ln} above partition_signal_max "
                      f"{P.layer_budget['partition_signal_max']} (allowed only via the type's face_layers)",
                      port=pid)
        try:
            pins = P.port_pins(pid)
        except (ValueError, KeyError) as e:
            R.err("abutment", f"port {pid}: {e}", port=pid)
            continue
        ends = []
        if pr["src"]["part"] != DIE_PART:
            ends.append(("src", pr["src"], f))
        if pr["dst"]["part"] != DIE_PART:
            ends.append(("dst", pr["dst"], OPP[f] if pr["src"]["part"] != DIE_PART else f))
        lo, hi = sorted(pr["window_um"])
        lines = []
        for side, e, df in ends:
            line, a, b = face_line(P.rect(e["part"]), df)
            lines.append((side, e["part"], df, line))
            if lo < a - EPS or hi > b + EPS:
                R.err("abutment", f"port {pid}: window [{lo:g},{hi:g}] outside the {df} face [{a:g},{b:g}] of "
                      f"{e['part']}", port=pid)
        ch = P.channel_of(pid)
        if ch and len(lines) == 2:
            if {pr["src"]["part"], pr["dst"]["part"]} != set(ch["between"]):
                R.err("abutment", f"port {pid}: in channel {ch.get('name', '?')} but its ends are not "
                      f"{ch['between']}", port=pid)
            elif abs(abs(lines[0][3] - lines[1][3]) - ch["width_um"]) > 1e-3:
                R.err("abutment", f"port {pid}: faces {lines[0][3]:g} / {lines[1][3]:g} are not one channel width "
                      f"({ch['width_um']:g}) apart", port=pid)
            for ln in pr["layers"]:
                if ln not in ch["layers"]:
                    R.err("abutment", f"port {pid}: pin layer {ln} not a layer of channel {ch.get('name', '?')} "
                          f"{ch['layers']}", port=pid)
        elif len(lines) == 2 and abs(lines[0][3] - lines[1][3]) > EPS:
            R.err("abutment", f"port {pid}: {lines[0][1]}.{lines[0][2]} at {lines[0][3]:g} and {lines[1][1]}."
                  f"{lines[1][2]} at {lines[1][3]:g} do not abut", port=pid)
        if DIE_PART in (pr["src"]["part"], pr["dst"]["part"]) and lines:
            side, part, df, line = lines[0]
            edge = {"E": P.W, "W": 0.0, "N": P.H, "S": 0.0}[df]
            if abs(line - edge) > EPS:
                R.err("abutment", f"port {pid}: die IO on {part}.{df} at {line:g}, not on the die edge {edge:g}",
                      port=pid)
        for side, e, df in ends:
            part = e["part"]
            tf = P.type_face(part, df)
            b = P.buses(part).get(e["bus"], {})
            if b.get("slot") and b.get("face") != tf:
                R.err("abutment", f"port {pid}: {part}.{e['bus']} is on type face {tf}, slot face is {b['face']}",
                      port=pid)
            tab = type_tables[P.parts[part]["type"]].setdefault(part, {})
            o = P.orient(part)
            w, h = P.ptype(part)["outline_um"]
            ox, oy = P.parts[part]["origin_um"]
            if df in "EW":     # 1-D transform of the along-face coordinate into the type frame
                flip, base, ext = o in ("MX", "R180"), oy, h
            else:
                flip, base, ext = o in ("MY", "R180"), ox, w
            for bit, ln, c in pins:
                tc = (ext - (c - base)) if flip else (c - base)
                if not on_track(tc, P.layers[ln]):
                    R.err("abutment", f"port {pid}: bit {bit} {ln} at die {c:.3f} is off-track in {part}'s frame "
                          f"({P.orient(part)}, type coord {tc:.4f})", port=pid, part=part)
                    break
                tab[(e["bus"], bit)] = (ln, tf, round(tc, 4))
            for bit, ln, c in pins:
                face_pins[(part, df)].append((c, ln, pid))
    # spare slots (COORD 10-23): reserved type-face windows with NO pins
    for tn, t in P.types.items():
        sp = t.get("spare_slots", [])
        if not sp:
            continue
        w, h = t["outline_um"]
        for s_ in sp:
            lo, hi = sorted(s_["window_um"])
            ext = h if s_["face"] in "EW" else w
            if lo < -EPS or hi > ext + EPS:
                R.err("abutment", f"type {tn} spare slot {s_['name']}: window [{lo:g},{hi:g}] outside face "
                      f"{s_['face']} [0,{ext:g}]", type=tn)
            for fs in t.get("ft_slots", []):
                for fk, wk in (("in_face", "in_window_um"), ("out_face", "out_window_um")):
                    if fs.get(fk) == s_["face"] and fs.get(wk):
                        a, b = sorted(fs[wk])
                        if a < hi and lo < b and set(fs.get("layers") or s_["layers"]) & set(s_["layers"]):
                            R.err("abutment", f"type {tn} spare slot {s_['name']} overlaps ft slot {fs['name']} "
                                  f"{wk} [{a:g},{b:g}]", type=tn)
        for part, tab in type_tables.get(tn, {}).items():
            for (bus, bit), (ln, tf, tc) in tab.items():
                for s_ in sp:
                    lo, hi = sorted(s_["window_um"])
                    if s_["face"] == tf and ln in s_["layers"] and lo - EPS <= tc <= hi + EPS:
                        R.err("abutment", f"{part}.{bus}[{bit}] {ln} at type {tf} {tc:g} lies in spare slot "
                              f"{s_['name']} [{lo:g},{hi:g}] (a spare slot carries no pins)", part=part)
                        break
    # overlapping ports on one face + layer
    for (part, df), pins in face_pins.items():
        by = defaultdict(list)
        for c, ln, pid in pins:
            by[ln].append((c, pid))
        for ln, lst in by.items():
            lst.sort()
            for (c0, p0), (c1, p1) in zip(lst, lst[1:]):
                if p0 != p1 and abs(c1 - c0) < P.layers[ln]["pitch_um"] - EPS:
                    R.err("abutment", f"{part}.{df} {ln}: ports {p0} and {p1} share track {c0:.3f}", part=part)
                    break
    # replicated types: identical pin tables
    for tn, insts in type_tables.items():
        if P.types[tn].get("superset"):
            superset_pin_tables(P, R, tn, insts)
            continue
        ref_name, ref = None, None
        for inst, tab in sorted(insts.items()):
            if ref is None:
                ref_name, ref = inst, tab
                continue
            if tab != ref:
                diff = set(tab.items()) ^ set(ref.items())
                k = sorted(diff)[0]
                R.err("abutment", f"type {tn}: instance {inst} pin table differs from {ref_name} ({len(diff)} "
                      f"entries, e.g. {k[0][0]}[{k[0][1]}] {k[1]}) -- a replicated type must have identical pins",
                      type=tn)
    return face_pins


def superset_pin_tables(P, R, tn, insts):
    """UNIFY-TOOLS-0300 (FABLE-SUPERSET-0415 5: compare the full type table, not the bound subset): every instance of a
    superset type carries the class pin table.  A pin two instances both bind must sit at the same type-frame place; a
    bus an instance does not bind must be one of its declared spare_ends (gen_phys pins it from the type window)."""
    import gen_phys

    spare_buses = set().union(*(P.spare_ends(inst) for inst in insts))
    # A type with no bound port on one instance still gets every spare pin from
    # its declared window. Match the generator's pin coordinates bit for bit.
    try:
        declared = gen_phys.superset_spare_pins(P, tn, set(P._type_buses(tn)) - spare_buses)
    except (KeyError, ValueError) as e:
        R.err("abutment", str(e), type=tn)
        return
    window_pins = {(bus, bit): (layer, face, y if face in "EW" else x)
                   for bus, bit, layer, x, y, face in declared}
    union, owner = {}, {}
    for inst, tab in sorted(insts.items()):
        for k, v in tab.items():
            if k[0] in spare_buses and window_pins.get(k) != v:
                R.err("abutment", f"type {tn}: superset pin {k[0]}[{k[1]}] {v} on {inst} differs from "
                      f"its declared window pin {window_pins.get(k)}", type=tn)
                return
            if k in union and union[k] != v:
                R.err("abutment", f"type {tn}: superset pin {k[0]}[{k[1]}] {v} on {inst} != {union[k]} on {owner[k]} "
                      "-- a superset type must have one pin table", type=tn)
                return
            union.setdefault(k, v)
            owner.setdefault(k, inst)
    buses = {k[0] for k in union}
    for inst, tab in sorted(insts.items()):
        lack = sorted(buses - {k[0] for k in tab} - P.spare_ends(inst))
        if lack:
            R.err("abutment", f"type {tn}: instance {inst} lacks bus(es) {lack[:3]} of the superset pin table and "
                  "does not declare them in spare_ends", type=tn)


# ------------------------------------------------------------------------------------------------------ faces
def explicit_pins(P, pr):
    """True when the port's pins are declared one by one (port pin_um, or the pin_um of the type bus its geometry comes from)"""
    if pr.get("pin_um") is not None:
        return True
    for side in ("src", "dst"):
        e = pr.get(side) or {}
        if e.get("part") in (None, DIE_PART) or e["part"] not in P.parts:
            continue
        if P.type_pin_um(P.parts[e["part"]]["type"], e.get("bus")) is not None:
            return True
    return False


def check_faces(P, R, face_pins):
    B = P.budgets
    win = B["face_window_um"]
    # allowance of 2 pins per pin layer, so a window spread at exactly the budget passes (PLAN-HBM 10-23):
    # 1 pin for whole-track quantisation;
    # 1 pin for pins pushed out of the partition PG bands (schema.spread, coordinate-uniform, nearest usable track).
    worst = []
    for (part, df), pins in face_pins.items():
        # a type face whose face_layers lists n > face_pin_layers layers (S81 svc fold: M7/M5 + M8 from the die
        # budget, COORD 10-23 07:43) gets the per-layer budget on each layer: face_pins_per_um * n / face_pin_layers
        fl = P.ptype(part).get("face_layers", {}).get(P.type_face(part, df))
        nl = max(B["face_pin_layers"], len(fl) if fl else 0)
        # per-type budget (G2-proven, KV RULING 10-25 (a)) where the type declares one, never above the hard cap
        tb = P.ptype(part).get("face_pins_per_um")
        per = min(float(tb), S.FACE_PINS_HARD_CAP) if tb else B["face_pins_per_um"]
        if tb and not P.ptype(part).get("face_budget_g2"):
            R.err("faces", f"{part}: type face_pins_per_um {tb:g} without face_budget_g2 (the G2 probe that proves "
                  "it)", part=part)
        lim = per * nl / B["face_pin_layers"] * win + 2 * nl
        cs = sorted(c for c, _, _ in pins)
        mx, at = 0, None
        for i, c in enumerate(cs):
            j = bisect.bisect_right(cs, c + win - EPS)
            if j - i > mx:
                mx, at = j - i, c
        worst.append((mx / win, part, df))
        if mx > lim + EPS:
            R.err("faces", f"{part}.{df}: {mx} pins in the {win:g}-um window at {at:.2f} "
                  f"({mx / win:.2f}/um > {per:g})", part=part)
    for pid, pr in P.ports.items():
        if len(pr["layers"]) > B["face_pin_layers"]:
            ends = [(pr[k]["part"], pr["face"] if k == "src" else OPP[pr["face"]]) for k in ("src", "dst")
                    if pr[k]["part"] != DIE_PART]
            if not ends or not all(set(pr["layers"]) <= set(P.ptype(pt).get("face_layers", {}).get(
                    P.type_face(pt, df), [])) for pt, df in ends):
                R.err("faces", f"port {pid}: {len(pr['layers'])} pin layers > {B['face_pin_layers']} "
                      "(more only on a face_layers face listed by both ends)", port=pid)
        nl = len(pr["layers"])
        if explicit_pins(P, pr):
            # PIN-NORM / COL-PLAN 12-05: a port with declared per-pin coordinates (pin_um, e.g. a wing face following the
            # pins of the hard core behind it) is judged on those exact pins by schema.pin_positions (on a track, off the PG
            # bands, one pin per track and layer).  pin_track_max is the estimate for pins SPREAD over a window; on the
            # envelope of fixed coordinates it rejected 11 narrow ports of the pin-normalised BFWING that route at DRC 0.
            continue
        # per window: a multi-window hop (KV-PLAN-DELTA-9 `segments`) is judged on each of its segment windows
        for b0, b1, swin in S.port_segments(pr):
            lo, hi = sorted(swin)
            for li, ln in enumerate(pr["layers"]):
                if ln not in P.layers:
                    continue
                nb = sum(1 for k in range(b0, b1) if k % nl == li)
                tr = max(1, S.usable_tracks(P.layers[ln], ln, lo, hi, pg_free=P.port_pg_free(pr)))     # tracks off the PG stripes (M5-M8)
                if nb / tr > B["pin_track_max"] + EPS:
                    R.err("faces", f"port {pid}: {nb} pins on {tr} {ln} tracks = {nb / tr:.2f} > "
                          f"{B['pin_track_max']}", port=pid)
    worst.sort(reverse=True)
    return [dict(part=p, face=f, pins_per_um=round(v, 3)) for v, p, f in worst[:10]]


# ---------------------------------------------------------------------------------------------- lane routes
def zroute(a, b, face_in, face_out=None):
    """rectilinear route from a to b inside a partition entered on face_in: an L for a turning slot (out face
    perpendicular to the in face: along the in face's normal, then along the out face's normal), else a Z through the
    midpoint (straight-through slot with a jog)."""
    if abs(a[0] - b[0]) < EPS or abs(a[1] - b[1]) < EPS:
        return [a, b]
    if face_out and (face_in in "EW") != (face_out in "EW"):
        return [a, (b[0], a[1]), b] if face_in in "EW" else [a, (a[0], b[1]), b]
    if face_in in "EW":
        xm = (a[0] + b[0]) / 2.0
        return [a, (xm, a[1]), (xm, b[1]), b]
    ym = (a[1] + b[1]) / 2.0
    return [a, (a[0], ym), (b[0], ym), b]


def plen(pts):
    return sum(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(pts, pts[1:]))


def point_at(pts, t):
    for p, q in zip(pts, pts[1:]):
        d = abs(p[0] - q[0]) + abs(p[1] - q[1])
        if t <= d + EPS:
            f = 0.0 if d == 0 else t / d
            return (p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1]))
        t -= d
    return pts[-1]


def lane_geometry(P, lid):
    """route polyline (die frame), register points in order, and per-crossing info."""
    ln = P.lanes[lid]
    pts = [P.port_point(ln["ports"][0])]
    regs = [pts[0]]
    xs = []
    for part, slot, a, b in P.lane_crossings(lid):
        pa, pb = P.port_point(a), P.port_point(b)
        s = P.slot(part, slot) or {}
        fin = P.die_face(part, s.get("in_face", "W"))
        fout = P.die_face(part, s.get("out_face", "E"))
        seg = zroute(pa, pb, fin, fout)
        # STREET-SPLIT: pa lies on the UPSTREAM partition's out face, so zroute(pa, pb) = street + the route inside this
        # partition. The slot's own stations only cover the inside part: its route starts at the point of the in face
        # level with pa; the street (pa -> that point) is a hop of its own, judged by check_street_hops.
        x0, y0, x1, y1 = P.rect(part)
        entry = {"W": (x0, pa[1]), "E": (x1, pa[1]), "S": (pa[0], y0), "N": (pa[0], y1)}[fin]
        seg_in = zroute(entry, pb, fin, fout)
        L = plen(seg_in)
        k = int(s.get("stations", 1))
        from ft_full_stage import load, centre
        full = load(P, P.parts[part]["type"])
        if slot in full:
            st = [P.to_die(part, centre(full[slot][j,0])) for j in range(k)]
        elif s.get("regs_um"):
            st = [P.to_die(part, tuple(r)) for r in s["regs_um"]]
            from die_hop_scan import normal_slot, input_site
            if normal_slot(P, P.parts[part]['type'], slot, full=full):
                # Nominal window-centre view; the first-hop check below uses
                # every real typed input bit, not an unused moved S0 hint.
                st[0] = input_site((pa[0], pa[1], fin))
        else:
            st = [point_at(seg_in, L * j / k) for j in range(k)]
        regs.extend(st)
        xs.append(dict(part=part, slot=slot, len_um=round(L, 1), stations=k, street_um=round(plen(seg) - L, 1),
                       up_part=P.face_part(a)))
        pts.extend(seg[1:])
    regs.append(P.port_point(ln["ports"][-1]))
    return pts, regs, xs



TIMED_PIN_ROUTED = []   # accepted routed ends, listed by name (never silent); filled only when OT_TIMED_PIN_ROUTED is set
_TIMED_CACHE = {}


def _timed_pin_routed():
    """Opt-in (default OFF): env OT_TIMED_PIN_ROUTED = JSON file {"routed": routed_file, "sdc_dir": dir with <type>__ax_*/6_final.sdc}.
    Returns (timed_pin_ends module, routed type set, sdc_for_type) or None.  COORD ruling 12-24: the in-block register-to-pin piece of a
    ROUTED type may be accepted when its record SDC leaves >= 100 ps after stub and flop (timed_pin_ends.py) AND the placed station is at most
    40 um from the pin; unrouted types always move the register."""
    cfg = os.environ.get("OT_TIMED_PIN_ROUTED")
    if not cfg:
        return None
    if cfg not in _TIMED_CACHE:
        import glob
        import timed_pin_ends as T
        c = json.loads(Path(cfg).read_text())
        routed = {line.split()[0] for line in open(c["routed"]) if line.strip()}
        cache = {}

        def sdc(t):
            if t not in cache:
                g = sorted(glob.glob(os.path.join(c["sdc_dir"], t + "__ax_*", "6_final.sdc")))
                cache[t] = open(g[0]).read() if g else None
            return cache[t]
        _TIMED_CACHE[cfg] = (T, routed, sdc)
    return _TIMED_CACHE[cfg]


def lane_pin_hops(P, lid, regs, timed=None):
    """FF-to-FF reach through mandatory slot pins, including inter-partition seams.

    Manhattan distance between FF centres can shortcut a required output/input
    pin detour. Each intervening declared pin is part of the actual net route.
    This remains a geometric lower bound; routed wire may be longer.

    timed (opt-in, see _timed_pin_routed): the piece INSIDE a routed block (register -> its pin) is not counted when the block's record
    SDC allowance passes and the placed register is within STUB_UM of the pin; every such accepted end (with the sha256 of the record SDC
    used) is appended to TIMED_PIN_ROUTED.  Default None = unchanged behaviour."""
    if not regs:
        return []

    def drop(piece, port, side, part):
        """in-block piece length actually counted: 0 for an accepted routed end, else piece"""
        if timed is None:
            return piece
        T, routed, sdc = timed
        if piece < T.MIN_PIECE_UM:      # nothing to accept: the in-block piece is ~0 (end_table judges routed type, SDC allowance and the placed distance)
            return piece
        t = P.parts[part]["type"] if part in P.parts else None
        row = T.end_table(dict(ports=[dict(id=port, src=P.ports[port]["src"], dst=P.ports[port]["dst"])],
                               partitions=[dict(name=part, type=t)]), [port], sdc, routed, stub_um=piece)
        row = [r for r in row if r["side"] == side]      # end_table only returns rows of `part` (the one partition passed in)
        if not row or not row[0]["ok"]:
            return piece
        TIMED_PIN_ROUTED.append(dict(lane=lid, port=port, side=side, part=part, type=t, in_block_um=round(piece, 3),
                                     allowance_ps=row[0]["allow"], need_ps=row[0]["need"], margin_ps=row[0]["margin"],
                                     sdc_sha256=row[0]["sdc_sha256"]))
        return 0.0
    hops = []
    previous = regs[0]
    length = 0.0
    index = 1
    first = True
    for part, slot, a, b in P.lane_crossings(lid):
        pa, pb = P.port_point(a), P.port_point(b)
        seg = abs(previous[0] - pa[0]) + abs(previous[1] - pa[1])
        length += drop(seg, a, "src", P.ports[a]["src"]["part"]) if first else seg
        first = False
        previous = pa
        count = int((P.slot(part, slot) or {}).get("stations", 1))
        for k, point in enumerate(regs[index:index + count]):
            seg = abs(previous[0] - point[0]) + abs(previous[1] - point[1])
            length += drop(seg, a, "dst", part) if k == 0 else seg
            hops.append(length)
            previous, length = point, 0.0
        index += count
        seg = abs(previous[0] - pb[0]) + abs(previous[1] - pb[1])
        length += drop(seg, b, "src", part)
        previous = pb
    endpoint = regs[-1]
    seg = abs(previous[0] - endpoint[0]) + abs(previous[1] - endpoint[1])
    length += drop(seg, b, "dst", P.ports[b]["dst"]["part"]) if P.lane_crossings(lid) else seg
    hops.append(length)
    return hops


def station_max(P, R=None):
    """R3 (ruling 9.4): ft stations at most ft_station_max_um apart, a ceiling of 405 um (SIGNAL_REACH_UM)."""
    v = float(P.budgets.get("ft_station_max_um", S.SIGNAL_REACH_UM))
    if R is not None and v > S.SIGNAL_REACH_UM + EPS:
        R.err("stations", f"budgets.ft_station_max_um {v:g} > {S.SIGNAL_REACH_UM:g} um (R3, ruling 9.4: stations every "
              f"<= {S.SIGNAL_REACH_UM:g} um); judged at {S.SIGNAL_REACH_UM:g}")
    return min(v, S.SIGNAL_REACH_UM)


def check_m89_signals(P, R, max_msgs=40):
    """ruling 9.3: signals (partition pins, ft, die-top nets) only on <= M7; M8/M9 = die clock spine / reset / PG."""
    res = set(S.RESERVED_DIE_LAYERS)
    smax = lnum(S.SIGNAL_LAYER_MAX)
    if S.is_stack13_die(P.layer_budget):       # q6d (OWNER 12-08 13-layer stack): die clock / reset / PG on M12-M13, block signal up to M9
        res = set(P.layer_budget["die_layers"])
        smax = lnum("M9")
    cnt = defaultdict(int)
    n = [0]

    def bad(what, msg, **kw):
        cnt[what] += 1
        n[0] += 1
        if n[0] <= max_msgs:
            R.err("m89_signals", msg + " (ruling 9.3: M8/M9 carry only the die clock spine, reset and PG)", **kw)

    lb = P.layer_budget
    if lnum(lb["partition_signal_max"]) > smax:
        bad("partition_signal_max", f"layer_budget.partition_signal_max {lb['partition_signal_max']} above "
            f"{S.SIGNAL_LAYER_MAX}")
    if "ft_reserved" in lb.get("die_use", []):
        bad("ft_reserved", "layer_budget.die_use lists ft_reserved (over-the-top ft on M8/M9)")
    if res & set(lb.get("ft_route_layers", [])):
        bad("ft_route_layers", f"layer_budget.ft_route_layers {lb['ft_route_layers']} include M8/M9")
    for lid, ln in P.lanes.items():
        if res & set(ln.get("route_layers", [])):
            bad("lane_route_layers", f"lane {lid}: route_layers {ln['route_layers']} include M8/M9", lane=lid)
    for tn, t in P.types.items():
        for f, ls in t.get("face_layers", {}).items():
            if res & set(ls):
                bad("face_layers", f"type {tn}: face_layers[{f}] {ls} include M8/M9", type=tn)
        for b in t.get("buses", []):
            if res & set(b.get("layers", [])):
                bad("bus_layers", f"type {tn} bus {b['name']}: layers {b['layers']} include M8/M9", type=tn)
        for sl in t.get("ft_slots", []):
            if res & ({sl.get("layer")} | set(sl.get("layers", []))):
                bad("ft_slot_layers", f"type {tn} ft slot {sl['name']}: on M8/M9", type=tn)
        for sp in t.get("spare_slots", []):
            if res & set(sp.get("layers", [])):
                bad("spare_slot_layers", f"type {tn} spare slot {sp['name']}: layers {sp['layers']} include M8/M9",
                    type=tn)
        fb = {k: v for k, v in t.get("ft_budget", {}).items() if k in res and v > 0}
        if fb:
            bad("ft_budget", f"type {tn}: ft_budget {fb} reserves M8/M9 tracks for ft", type=tn)
    for pid, pr in P.ports.items():
        if res & set(pr.get("layers", [])):
            bad("port_layers", f"port {pid}: pin layers {pr['layers']} include M8/M9", port=pid)
    for ch in P.die.get("channels", []):
        if "ports" in ch and res & set(ch.get("layers", [])):
            bad("channel_layers", f"channel {ch.get('name', '?')}: signal layers {ch['layers']} include M8/M9")
    if n[0] > max_msgs:
        R.err("m89_signals", f"... {n[0] - max_msgs} more signal uses of M8/M9 (counts in summary.m89_signals)")
    dr = P.die_reach_um
    if dr > S.SIGNAL_REACH_UM + EPS:
        R.warn("hops", f"die.reach_um {dr:g} > the {S.SIGNAL_REACH_UM:g}-um M4-M7 signal reach (ruling 9.3); hops "
               f"are judged at {S.SIGNAL_REACH_UM:g}")
    return dict(total=n[0], by=dict(cnt))


def ft_s0_window_um(t, slot):
    """distance (um) from an ft slot's plan station 0 (regs_um[0]) to where the kit puts station 0, or None.

    face_flops.tcl registers each in bit at its in-port face flop, placed in the face band at the bit's pin (the pins
    sit on in_face inside in_window_um) and ignores regs_um[0].  Returns (near, far): Manhattan distance from
    regs_um[0] to the nearest and to the farthest point of the in window on the in face edge (near = lower bound for
    every bit, far = the worst bit)."""
    regs, win, face = slot.get("regs_um"), slot.get("in_window_um"), slot.get("in_face")
    if not regs or not win or face not in ("N", "S", "E", "W") or not t.get("outline_um"):
        return None
    w, h = map(float, t["outline_um"])
    x, y = map(float, regs[0])
    lo, hi = sorted(map(float, win[:2]))
    if face in ("E", "W"):
        e, a = abs((0.0 if face == "W" else w) - x), y
    else:
        e, a = abs((0.0 if face == "S" else h) - y), x
    return e + max(lo - a, 0.0, a - hi), e + max(abs(a - lo), abs(a - hi))


XTAP_LAT_DELTA_PS = 50.0     # XTAP-SWEEP-1 11-11: hop tap-latency difference above which an unlocked hop is listed


def xtap_latency_hops(P, thresh=XTAP_LAT_DELTA_PS):
    """XTAP-SWEEP-1 11-11 (COORD, NW_iorly hold): ft station-chain hops k -> k+1 (ft_slots, per type) whose two stations
    hang on kit clock taps whose MODELED source latency differs by more than `thresh` ps.  Modeled latency of a tap port
    p = -D_p, the early source latency the kit SDC gives it (plan clock.tap_window.per_port_ps via
    gen_phys.port_window_ps; late 0 on every port), so delta = |D_a - D_b| (bit with the largest delta decides).
    Stations map to taps the way ft_xtap.predict_slot does (nearest grid tap by Manhattan distance); the kit's cap /
    merge passes can still move sinks.  A hop is COVERED when its type is on clock.ft_hop_lockup (latch u_fl_*) and
    either the hop is on clock.ft_hop_lockup.xtap_flop (full-cycle hop flop) or carries a latch tap / latch_frac entry;
    a hop of a lockup type with neither is `latch_only` (counted, not listed).  Types / hops with no site data count
    as unknown (never listed).  Returns (mode, hops, stats): mode "per_port" | "flat" | "none"."""
    import ft_xtap
    import gen_phys
    import gen_rtl
    tw = (P.raw.get("clock") or {}).get("tap_window")
    if not tw:
        mode = "none"
    elif (tw.get("per_port_ps") or {}):
        mode = "per_port"
    else:
        mode = "flat"            # one window W on every port
    stats = dict(hops_total=0, hops_unknown=0, latch_only=0, flat_xtap_hops=0, flat_window_ps=None,
                 per_port_types=len(((tw or {}).get("per_port_ps") or {})))
    out = []
    if mode == "none":
        return mode, out, stats
    stats["flat_window_ps"] = gen_phys.tap_window_ps(P)
    for tn in sorted(P.types):
        t = P.types[tn]
        slots = [s for s in (t.get("ft_slots") or []) if int(s.get("stations", 1)) >= 2]
        if not slots:
            continue
        try:
            taps = S.tap_grid(P, tn)
        except Exception as ex:
            stats["types_uncomputable"] = stats.get("types_uncomputable", 0) + 1
            why = stats.setdefault("why", {})
            k = f"{type(ex).__name__}: {str(ex)[:90]}"
            why[k] = why.get(k, 0) + 1
            continue
        if len(taps) < 2:
            continue
        lock = gen_rtl.ft_hop_lockup(P.raw, tn)
        pin_index = ft_xtap.type_pin_index(P, tn)

        # All slots here share one read-only type geometry and tap contract.
        # Keep the caches local so a different plan or type cannot reuse them.
        @cache
        def site_tap(site):
            return ft_xtap._nearest(taps, *site)

        @cache
        def port_window(port):
            return gen_phys.port_window_ps(P, tn, port)

        for s in slots:
            st, _nb = ft_xtap.station_sites(P, tn, s, pin_index=pin_index)
            xt = set(S.ft_hop_xtap(P.raw, tn, s["name"])) if lock else set()
            ltap = S.ft_hop_latch_tap(P.raw, tn).get(s["name"], {}) if lock else {}
            lfrac = S.ft_hop_latch_frac(P.raw, tn).get(s["name"], {}) if lock else {}
            for k in range(len(st) - 1):
                a, b = st[k], st[k + 1]
                stats["hops_total"] += 1
                if not a or not b:
                    stats["hops_unknown"] += 1
                    continue
                m = max(len(a), len(b))
                best = None
                for i in range(m):
                    na = site_tap(a[min(i, len(a) - 1)])
                    nb_ = site_tap(b[min(i, len(b) - 1)])
                    if na == nb_:
                        continue
                    # COORD intent: a hop between different tap PORTS pays the full window (same port: CRPR credit)
                    d = max(port_window(na), port_window(nb_))
                    if best is None or d > best[0]:
                        best = (d, na, nb_)
                if best is None or best[0] <= thresh:
                    continue
                covered = lock and (k in xt or k in ltap or k in lfrac)
                if lock and not covered:
                    stats["latch_only"] += 1
                if not lock:
                    out.append(dict(type=tn, slot=s["name"], hop=k, delta_ps=best[0], launch_tap=best[1],
                                    capture_tap=best[2]))
    return mode, out, stats


def check_xtap_latency(P, R, max_msgs=20):
    """XTAP-SWEEP-1 11-11: ADVISORY (WARN, never ERROR) list of ft hops between taps with modeled latency difference
    > XTAP_LAT_DELTA_PS and no lockup (xtap_latency_hops).  Always one count line."""
    mode, hops, st = xtap_latency_hops(P)
    hops.sort(key=lambda h: (-h["delta_ps"], h["type"], h["slot"], h["hop"]))
    for h in hops[:max_msgs]:
        R.warn("xtap_latency", f"type {h['type']} slot {h['slot']} hop {h['hop']}->{h['hop'] + 1}: {h['launch_tap']} -> "
               f"{h['capture_tap']} different tap ports, window {h['delta_ps']:g} ps (> {XTAP_LAT_DELTA_PS:g}), no "
               "clock.ft_hop_lockup (xtap flop / latch)", type=h["type"])
    if len(hops) > max_msgs:
        R.warn("xtap_latency", f"... {len(hops) - max_msgs} more unlocked cross-tap hops (see summary)")
    worst = max((h["delta_ps"] for h in hops), default=0.0)
    tops = defaultdict(int)
    for h in hops:
        tops[h["type"]] += 1
    if mode == "none":
        note = "NOT COMPUTABLE: plan models no tap latency (no clock.tap_window)"
    elif mode == "flat":
        note = f"flat tap window {st['flat_window_ps']:g} ps on every port"
    else:
        note = "per-port tap window"
    if hops:                       # a clean plan adds no item (counts stay in summ["xtap_latency"])
        R.warn("xtap_latency", f"[xtap-count] {len(hops)} unlocked hops with tap latency delta > {XTAP_LAT_DELTA_PS:g} ps "
               f"(worst {worst:g} ps; {st['hops_total']} hops, {st['hops_unknown']} unknown sites, {st['latch_only']} "
               f"latch-only); {note}")
    return dict(mode=mode, hops=len(hops), worst_delta_ps=worst, top_types=sorted(tops.items(), key=lambda kv: -kv[1])[:5],
                **st)


def _bins_basis(P, ck):
    """the sink_bins_file basis ("tap_net" = only registers on a tap-tree root net by the netlist, TAP-GRID-R3), "" if unread"""
    import taps as TP
    try:
        _pp = getattr(P, "path", None)
        return json.loads(TP.input_path(ck["sink_bins_file"], Path(_pp).parent if _pp else None).read_text()).get("basis", "")
    except Exception:
        return ""


def tap_sink_loads(P):
    """XTAP-SWEEP-1 11-11 (COORD): per-tap clock sink counts from the PLAN, [(type, tap, sinks, cap)] + stats.
    Cap = gen_phys._tap_cap (clock.tap_max_sinks, else 3000 grid / 1500 density = the kit's OT_TAP_MAX_SINKS; the same
    value plan_gen_rules.tap_cap / clock_taps.tcl use; no second constant here).  Sinks of a tap = the plan's sink
    inventory of the type (taps.sink_sites: the firm-planned face registers + ft stations + control sinks, plus
    clock.sink_sites_um and clock.sink_bins_file when the plan carries them, weights summed) assigned to the type's
    taps (schema.tap_grid) by the kit's nearest-tap rule (taps.tap_loads, no cap re-assignment, so an overloaded tap
    shows).  The registers the row seats (internal_stations, relay_sites) count since DIE-KV 12-26.  Without a sink_bins_file
    this is a LOWER BOUND (interior synthesized flops are not in the plan): a tap over the cap is certain, a tap under it is not proven.  A type whose inventory cannot be
    built is counted `uncomputable` (never guessed)."""
    import gen_phys
    import taps as TP
    rows, stats = [], dict(types=0, computed=0, uncomputable=0, inventory_types=0, bound_types=0, taps=0, max_sinks=0,
                           tap_net_types=0)
    for tn in sorted(P.types):
        t = P.types[tn]
        stats["types"] += 1
        try:
            tp = S.tap_grid(P, tn)
            sinks = TP.load_sites(P, tn)                      # the seated stations and relay registers too (taps.load_sites)
            loads = TP.tap_loads([(x, y) for _n, x, y in tp], sinks)
        except Exception as ex:
            stats["uncomputable"] += 1
            why = stats.setdefault("why", {})
            k = f"{type(ex).__name__}: {str(ex)[:90]}"
            why[k] = why.get(k, 0) + 1
            continue
        stats["computed"] += 1
        ck = t.get("clock", {}) or {}
        stats["inventory_types" if (ck.get("sink_bins_file") or ck.get("sink_sites_um")) else "bound_types"] += 1
        if ck.get("sink_bins_file") and _bins_basis(P, ck) == "tap_net":
            stats["tap_net_types"] += 1
        cap = gen_phys._tap_cap(t)
        for (name, _x, _y), (n, _far) in zip(tp, loads):
            stats["taps"] += 1
            stats["max_sinks"] = max(stats["max_sinks"], int(round(n)))
            rows.append((tn, name, int(round(n)), cap))
    return rows, stats


def check_tap_sink_cap(P, R, max_msgs=20, severity="warn"):
    """XTAP-SWEEP-1 11-11 (COORD): `severity` "error" = ERROR (the COORD ruling), "warn" (DEFAULT until the plan count is
    validated as predictive of the built tap load: the kit splits ports into dtap subtrees) = WARN with the same text.
    Finding on any clock tap whose plan sink count exceeds the tap cap (tap_sink_loads;
    q_spt2's taps drove 3k-12k sinks: 290-376 ps tap spread, early capture of the face registers).  One
    [tapcap-count] WARN line with computability."""
    rows, st = tap_sink_loads(P)
    over = sorted((r for r in rows if r[2] > r[3]), key=lambda r: (-r[2], r[0], r[1]))
    for tn, name, n, cap in over[:max_msgs]:
        (R.err if severity == "error" else R.warn)("tap_sink_cap", f"[tapcap] type {tn} tap {name}: {n} clock sinks > cap "
                                                   f"{cap}", type=tn)
    if len(over) > max_msgs:
        (R.err if severity == "error" else R.warn)("tap_sink_cap", f"[tapcap] ... {len(over) - max_msgs} more taps over the cap")
    by = defaultdict(int)
    for r in over:
        by[r[0]] += 1
    if over:
        R.warn("tap_sink_cap", f"[tapcap-count] {len(over)} taps over cap in {len(by)} types (max {st['max_sinks']} "
               f"sinks/tap; {st['computed']}/{st['types']} types computed, {st['uncomputable']} not computable; "
               f"{st['inventory_types']} with a sink inventory ({st['tap_net_types']} tap-net by netlist clock root, the rest "
               f"unqualified: may hold registers of other clock nets), {st['bound_types']} planned face/ft sinks only = lower bound)")
    return dict(taps_over=len(over), types_over=len(by), worst=max((r[2] for r in over), default=0),
                top_types=sorted(by.items(), key=lambda kv: -kv[1])[:5], **st)


def read_measured_sinks(path):
    """[(x, y, 1.0)] clk-tap sinks of a placed/CTS netlist: an OpenROAD sink dump (one line per clocked pin:
    `<root port> <x um> <y um> <master> <inst>`; only roots `clk` / `clk_t<i>` are kept, so early core taps clk_c*,
    forwarded fclk_in_* and PHY-edge domains, which clock_taps.tcl does not split, stay out) or a taps.py bins JSON
    ({"bins": [[x, y, n], ...]}, weights n)."""
    import re
    text = Path(path).read_text()
    if text.lstrip().startswith("{"):
        return [(float(b[0]), float(b[1]), float(b[2]) if len(b) > 2 else 1.0) for b in json.loads(text)["bins"]]
    tap = re.compile(r"^clk(_t\d+)?$")
    out = []
    for ln in text.splitlines():
        f = ln.split()
        if len(f) >= 3 and tap.match(f[0]):
            out.append((float(f[1]), float(f[2]), 1.0))
    return out


def check_tap_sink_measured(P, R, specs, severity="error"):
    """KV-D23-PC 11-18 (FABLE-PD-KV-2200 finding 2): opt-in G0 tap load on MEASURED sinks.  specs = ["TYPE=FILE", ...]
    (read_measured_sinks).  The type's taps (grid+explicit: taps.grid_explicit_sites, else schema.tap_grid) take the
    sinks by the kit's split (taps.assign = clock_taps.tcl: nearest tap, then cap re-assignment within the reach
    clock.tap_radius_um, default 200); a tap holding more than gen_phys._tap_cap (clock.tap_max_sinks) is an ERROR
    (severity "warn": WARN).  The plan's planned-sink count (check_tap_sink_cap) is a lower bound; this is the netlist."""
    import gen_phys
    import taps as TP
    out = {}
    for spec in specs:
        tn, _, path = spec.partition("=")
        if tn not in P.types or not path:
            R.err("tap_sink_measured", f"[tapload] bad --tap-sinks {spec!r} (TYPE=FILE, TYPE in the plan)")
            continue
        t = P.types[tn]
        ck = t.get("clock", {}) or {}
        sites = TP.grid_explicit_sites(P, tn) if ck.get("tap_mode") == "grid+explicit" else S.tap_grid(P, tn)
        sinks = read_measured_sinks(path)
        cap = gen_phys._tap_cap(t)
        reach = float(ck.get("tap_radius_um", 200.0))
        load, far, _ = TP.assign(sites, sinks, cap, reach, max_distance_um=reach)
        over = [(n, int(round(v))) for (n, _x, _y), v in zip(sites, load) if v > cap]
        for n, v in over:
            (R.err if severity == "error" else R.warn)("tap_sink_measured", f"[tapload] type {tn} tap {n}: {v} measured "
                                                       f"clock sinks > cap {cap} (reach {reach:g} um)", type=tn)
        out[tn] = dict(file=str(path), sinks=len(sinks), taps=len(sites), cap=cap, max_load=int(round(max(load, default=0))),
                       over=len(over), empty=sum(1 for v in load if v == 0), max_reach_um=round(max(far, default=0.0), 1))
    return out


def check_ft_s0_window(P, R, max_msgs=40):
    """ft_s0_window (COORD 11-11 03:0x, explorer hop audit HBM q_b010 L1259x2 2004 um): an ft slot whose plan
    station 0 (regs_um[0]) is more than one reach (ft_station_max_um, <= 405) from its own in window is an ERROR: the
    kit places station 0 at the window pin, so the real first hop is pin -> regs_um[1], not the planned one."""
    reach = station_max(P)
    n = 0
    worst = []
    slots = 0
    for tn, t in P.types.items():
        for sl in t.get("ft_slots", []) or []:
            d = ft_s0_window_um(t, sl)
            if d is None:
                continue
            slots += 1
            if d[0] > reach + EPS:
                n += 1
                worst.append((round(d[0], 1), tn, sl["name"]))
                if n <= max_msgs:
                    R.err("ft_s0_window", f"type {tn} ft slot {sl['name']}: regs_um[0] {list(sl['regs_um'][0])} is "
                          f"{d[0]:.0f} um (worst bit {d[1]:.0f} um) from its {sl['in_face']} in window "
                          f"{list(sl['in_window_um'])} > reach {reach:.0f}; the kit puts station 0 at the window pin "
                          f"(face_flops.tcl), so re-derive regs_um from the in window", type=tn)
    if n > max_msgs:
        R.err("ft_s0_window", f"... {n - max_msgs} more ft slots with regs_um[0] over reach from the in window")
    worst.sort(reverse=True)
    return dict(slots=slots, over_reach=n, worst=[dict(um=a, type=b, slot=c) for a, b, c in worst[:10]])


def street_hop_stage1(environ=None):
    """COORD 12-23 (grown S81: 124 street-hop errors since #898 failed every row gate): only OT_STAGE=1 (named, exactly) makes a street hop over
    the reach a WARN (class STREET_HOP, stage_profile); unset / invalid / 2 / 3 / OT_STAGE1_STRICT=1|STREET_HOP keep the ERROR."""
    env = os.environ if environ is None else environ
    if str(env.get("OT_STAGE") or "").strip() != "1":
        return False
    try:
        import stage_profile as SP
    except ImportError:
        return False
    return SP.is_advisory("STREET_HOP", environ)


def check_street_hops(P, R, geo):
    """STREET-SPLIT: the hop from the last station before a crossed partition, over the street and the mandatory pins,
    to the first station inside it (S0) is judged on its own: every one of them is <= reach or an ERROR 'street'
    (one per lane crossing, not only the worst hop of the lane that check_hops names). The slot's stations check
    (check_hops) charges the slot only with the route inside its own partition.
    At OT_STAGE=1 (street_hop_stage1) each is a WARN 'street' "STREET-HOP STAGE1-ADVISORY ..." plus one count line: the list stays, it is a die obligation
    of the die owner (stage 2 / 3 and strict keep the ERROR)."""
    demote = street_hop_stage1()
    n = 0
    for lid, (pts, regs, xs) in geo.items():
        reach = min(float(P.lanes[lid].get("reach_um", P.reach)), P.reach)
        hops = lane_pin_hops(P, lid, regs)
        index = 0
        for x in xs:
            if index < len(hops) and hops[index] > reach + EPS:
                msg = (f"lane {lid}: street hop {index} from {x['up_part']} over {x['street_um']:.0f} um of street to "
                       f"{x['part']}.{x['slot']} S0 is {hops[index]:.0f} um > reach {reach:.0f} (add stations in the street between "
                       "the partitions, a die-level row; the slot's own stations do not cover it)")
                if demote:
                    R.warn("street", "STREET-HOP STAGE1-ADVISORY " + msg, lane=lid)
                    n += 1
                else:
                    R.err("street", msg, lane=lid)
            index += x["stations"]
    if n:
        R.warn("street", f"STREET-HOP STAGE1-ADVISORY: {n} street hop(s) over the reach listed above; a die obligation (OT_STAGE=2 or OT_STAGE1_STRICT=STREET_HOP restores the ERROR)")


def check_hops(P, R, geo):
    worst = []
    TIMED_PIN_ROUTED.clear()
    from die_hop_scan import pin_table, first_internal_hops
    input_tables, first_cache, lane_first = {}, {}, {}
    def first(tn, sn):
        key = tn, sn
        if key not in first_cache:
            slot = next((s for s in P.types[tn].get('ft_slots', []) if s['name'] == sn), None)
            if slot is None:
                first_cache[key] = (0., None)
            else:
                if tn not in input_tables:
                    input_tables[tn] = pin_table(P, tn)
                rows = first_internal_hops(P, tn, slot, pins=input_tables[tn])
                first_cache[key] = max(((d, bit) for bit, d in rows), default=(0., None))
        return first_cache[key]
    for lid, (pts, regs, xs) in geo.items():
        reach = min(float(P.lanes[lid].get("reach_um", P.reach)), P.reach)
        from ft_full_stage import lane_hops
        has_full = any(P.types[P.parts[x["part"]]["type"]].get("ft_full_stage_placement_file") for x in xs)
        hops = lane_hops(P, lid) if has_full else lane_pin_hops(P, lid, regs, timed=_timed_pin_routed())
        h = max(hops) if hops else 0.0
        native_first = max(((first(P.parts[x['part']]['type'], x['slot'])[0],
                             x['part'], x['slot'], first(P.parts[x['part']]['type'], x['slot'])[1])
                            for x in xs), default=(0., None, None, None))
        lane_first[lid] = native_first
        nominal = h
        h = max(h, native_first[0])
        worst.append((h / reach, lid, h, reach))
        if h > reach + EPS:
            if native_first[0] > nominal:
                _, part, sn, bit = native_first
                R.err('hops', f'lane {lid}: normal FT {part}.{sn} real input bit {bit} S0->S1 is {h:.0f} um > reach {reach:.0f}; regs_um[0] is not a native placement', lane=lid)
            else:
                i = hops.index(h)
                R.err("hops", f"lane {lid}: hop {i} via mandatory slot pins is {h:.0f} um > reach {reach:.0f} (add stations to the crossed "
                      "partition's slot or shorten it)", lane=lid)
    seen_end = set()
    for e in TIMED_PIN_ROUTED:
        k = (e['lane'], e['port'], e['side'])
        if k not in seen_end:
            seen_end.add(k)
            R.warn('timed_pin', f"lane {e['lane']}: routed end accepted as TIMED PIN: port {e['port']} {e['side']} in {e['part']} ({e['type']}), in-block piece {e['in_block_um']} um not counted; "
                   f"allowance {e['allowance_ps']} ps vs need {e['need_ps']:.1f} ps (margin {e['margin_ps']:.1f} ps); record SDC sha256 {e['sdc_sha256']}", lane=e['lane'])
    # R3 (ruling 9.4): ft stations at most budgets.ft_station_max_um (<= 405) apart inside every crossed partition
    smax = station_max(P, R)
    seen = set()
    for lid, (pts, regs, xs) in geo.items():
        for x in xs:
            key = (P.parts[x["part"]]["type"], x["slot"])
            if key in seen:
                continue
            seen.add(key)
            from ft_full_stage import load, centre
            full = load(P, key[0])
            if key[1] in full:
                rows = full[key[1]]
                k = x["stations"]
                width = next(s["width"]+1 for s in P.types[key[0]]["ft_slots"] if s["name"]==key[1])
                sp = max((sum(abs(a-b) for a,b in zip(centre(rows[j,b]),centre(rows[j+1,b]))) for b in range(width) for j in range(k-1)), default=0)
            else:
                sp = x["len_um"] / max(1, x["stations"])
                sp = max(sp, first(*key)[0])
            if sp > smax + EPS:
                detail = "exact per-bit internal hop" if key[1] in full else (
                    "real normal input S0->S1" if first(*key)[0] > x['len_um']/max(1,x['stations'])
                    else f"{x['len_um']:.0f}um route inside the partition / {x['stations']} stations")
                R.err("stations", f"type {key[0]} slot {key[1]}: {detail} = {sp:.0f} um > ft_station_max_um {smax:.0f}", type=key[0])
    check_street_hops(P, R, geo)
    worst.sort(reverse=True)
    result = []
    for _, lid, h, reach in worst[:10]:
        regs = geo[lid][1]
        direct = max((abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(regs, regs[1:])), default=0.0)
        result.append(dict(lane=lid, hop_um=round(h, 1), reach_um=reach,
                           direct_ff_hop_um=round(direct, 1),
                           normal_s0_first_hop_um=round(lane_first[lid][0], 1),
                           via_pin_role="mandatory seam pin lower bound"))
    return result


# ------------------------------------------------------------------------------------------------------- cuts
def track_density(P, names, frac):
    return sum(frac / P.layers[n]["pitch_um"] for n in names if n in P.layers)


def cut_interval_tracks(lo, hi, pitch, frac, blocked=(), bands=(), derate=()):
    """Exact free tracks on a cut: OBS union wins; bands replace the base share.

    blocked=[(lo,hi)], bands=[(lo,hi,share)] are intervals on ONE layer.
    Integrating all boundaries avoids double-counting overlapping OBS or bands.
    derate=[(lo,hi,cov)] (CORE-OBS-COV 11-12): a core whose LEF OBS covers cov <= 0.5 of the layer; the
    tracks there are scaled by (1 - max cov) on top of the share.
    """
    points={float(lo),float(hi)}
    for a,b in blocked:
        points.update((max(lo,min(hi,a)),max(lo,min(hi,b))))
    for a,b,_ in bands:
        points.update((max(lo,min(hi,a)),max(lo,min(hi,b))))
    for a,b,_ in derate:
        points.update((max(lo,min(hi,a)),max(lo,min(hi,b))))
    points=sorted(points);tracks=0.0
    for a,b in zip(points,points[1:]):
        mid=(a+b)/2
        if b-a<=EPS or any(u<mid<v for u,v in blocked):continue
        shares=[share for u,v,share in bands if u<=mid<=v]
        dr=[cov for u,v,cov in derate if u<=mid<=v]
        tracks+=(b-a)*(max(shares) if shares else frac)*(1.0-max(dr) if dr else 1.0)/pitch
    return tracks


def _child_die_rects(P, part):
    """{'<part>/<inst>': die-frame box} of the type's hard cores (origin + track_offset through the part orient)"""
    t = P.ptype(part)
    out = {}
    for hc in t.get("hard_cores") or []:
        (x, y), (w, h) = hc["origin_um"], hc["outline_um"]
        dx, dy = hc.get("track_offset_um", [0.0, 0.0])
        a, b = P.to_die(part, (x + dx, y + dy))
        c, d = P.to_die(part, (x + dx + w, y + dy + h))
        out[f"{part}/{hc['inst']}"] = (min(a, c), min(b, d), max(a, c), max(b, d))
    return out


def cut_owned_segments(P, geo):
    """{lane: {segment index: {'<part>/<child>': die box}}} for the lane segments inside a partition whose ft slot
    declares stations_in (the segment indices follow lane_geometry: pts = port, then each crossing's zroute[1:])."""
    out = {}
    for lid in geo:
        i, tags = 0, {}
        for part, slot, a, b in P.lane_crossings(lid):
            s = P.slot(part, slot) or {}
            pa, pb = P.port_point(a), P.port_point(b)
            seg = zroute(pa, pb, P.die_face(part, s.get("in_face", "W")), P.die_face(part, s.get("out_face", "E")))
            n = len(seg) - 1
            if s.get("stations_in"):
                boxes = _child_die_rects(P, part)
                own = {k: r for k, r in boxes.items() if k.split("/", 1)[1] in set(s["stations_in"])}
                for j in range(i, i + n):
                    tags[j] = own
            i += n
        if tags:
            out[lid] = tags
    return out


def cut_child_ports(P):
    """{'<part>/<child>': signal port count} of every hard core of a type with a stations_in slot"""
    out = {}
    for part in P.parts:
        t = P.ptype(part)
        if not any(s.get("stations_in") for s in t.get("ft_slots") or []):
            continue
        for hc in t.get("hard_cores") or []:
            try:
                out[f"{part}/{hc['inst']}"] = len(core_pins(hc, Path(P.path).parent if getattr(P, "path", None) else None))
            except (OSError, ValueError, KeyError):
                out[f"{part}/{hc['inst']}"] = 0
    return out


def _cut_lanes(hits, lo, hi):
    """[lane, bits] of the crossings inside [lo, hi] on one cut line, most bits first (CUT-SEGMENTS-1)."""
    acc = {}
    for y, w, lid in hits:
        if lo - EPS <= y <= hi + EPS:
            acc[lid] = acc.get(lid, 0) + w
    return sorted(([k, _up(v)] for k, v in acc.items()), key=lambda t: (-t[1], str(t[0])))


def lane_point_windows(P, lid, pts):
    """CUT-WINDOW-1 (COORD 12-23): per lane point, {axis: (lo, hi)} of the port window that fixes that coordinate.
    The lane polyline runs through the window CENTRE; its bits are spread over the whole window (t52 lane ft5 leaves
    on the W face at y 6..246: 320 of its 1105 bits end below a cut at y 75.6, the centre line crosses it)."""
    out = [dict() for _ in pts]
    ports = [P.ports[p] for p in P.lanes[lid]["ports"]]
    wins = []
    for pr in ports:
        if not pr.get("window_um") or not pr.get("face"):
            continue
        lo, hi = pr["window_um"]
        wins.append(("y" if pr["face"] in "EW" else "x", (lo + hi) / 2.0, (float(lo), float(hi))))
    for i, p in enumerate(pts):
        for ax, c0, win in wins:
            k = 1 if ax == "y" else 0
            if abs(p[k] - c0) < EPS and win[1] - win[0] > EPS and ax not in out[i]:
                out[i][ax] = win
    return out


def _up(x):
    return int(math.ceil(x - 1e-9))


def cut_cross_fraction(a, b, wa, wb, c, n=256):
    """share of a lane's bits whose own end coordinates (uniform over the end windows wa / wb, order preserving;
    None = the point itself) put the segment across the cut c. No window = the centre line alone: 1.0 or 0.0."""
    if not wa and not wb:
        return 1.0 if min(a, b) < c - EPS and max(a, b) > c + EPS else 0.0
    ea = wa or (a, a)
    eb = wb or (b, b)
    if not (min(ea + eb) < c - EPS and max(ea + eb) > c + EPS):
        return 0.0
    # the plan does not state the bit order across a window: with windows at BOTH ends take the larger of the two
    # orders (same direction, reversed); undercounting a cut is the unsafe direction. The SAME window at both ends is a
    # straight run: the bits cannot swap places, so only the same order counts.
    best = 0
    for flip in ((False, True) if (wa and wb and tuple(wa) != tuple(wb)) else (False,)):
        hit = 0
        for i in range(n):
            t = (i + 0.5) / n
            u = ea[0] + t * (ea[1] - ea[0])
            v = eb[0] + (1 - t if flip else t) * (eb[1] - eb[0])
            if min(u, v) < c - EPS and max(u, v) > c + EPS:
                hit += 1
        best = max(best, hit)
    return best / n


def check_cuts(P, R, geo, full_cut="verdict"):
    """full_cut: verdict (default) = a full-line cut over cut_ratio_max is an ERROR; band (GRT-CALIB-1, COORD 11-11) =
    it is a die-band WARN [cuts_full_band] only: the full line assumes perfect spreading along the line and predicted
    2 of 110 measured type GRT failures, so it is no feasibility input; partition-segment cuts stay ERRORs."""
    # Same rectangles as the die-route capacity model: declared/routed core
    # obstructions (union), transformed through each instance orientation,
    # plus the explicitly reserved per-layer feedthrough bands.
    from die_trial import die_core_cover, ft_band_rects
    # CORE-OBS-COV (COORD 11-12): a core blocks a layer only where its LEF OBS covers > 50%; below that the
    # layer is free minus the OBS share (derate).  Declared obs_max and LEF-less cores block as before.
    _cov={L:die_core_cover(P,L) for L in {l for ls in PART_FT_LAYERS.values() for l in ls}}
    cores={L:v[0] for L,v in _cov.items()}
    partial={L:v[1] for L,v in _cov.items()}
    bands=ft_band_rects(P)
    B = P.budgets
    step = B["cut_step_um"]
    lim = B["cut_ratio_max"]
    avail = P.layer_budget.get("cut_avail", {})
    die_l = [n for n in P.layer_budget["die_layers"] if n in P.layers]
    out = dict(vertical=[], horizontal=[])
    # segment list: (x0, y0, x1, y1, bits)
    segs = []
    owned = cut_owned_segments(P, geo)
    for lid, (pts, _, _) in geo.items():
        w = P.ports[P.lanes[lid]["ports"][0]]["width"]
        tags = owned.get(lid) or {}
        pw = lane_point_windows(P, lid, pts)
        for i, (p, q) in enumerate(zip(pts, pts[1:])):
            segs.append((p, q, w, tags.get(i), lid, pw[i], pw[i + 1]))
    carried = {}
    rects = {n: P.rect(n) for n in P.parts}
    worst_full, worst_loc = (0, None), (0, None)
    over_segs = []
    for orient, D, along in (("vertical", P.W, P.H), ("horizontal", P.H, P.W)):
        wire_dir = "H" if orient == "vertical" else "V"     # wires crossing a vertical line run horizontally
        dl = [n for n in die_l if P.layers[n]["dir"] == wire_dir]
        die_den = 0.0           # ruling 9.3: M8/M9 carry no signals, cut_avail adds no capacity
        die_den_raw = sum(1.0 / P.layers[n]["pitch_um"] for n in dl)
        n = int(D // step)
        for k in range(1, n + 1):
            c = k * step
            if c >= D - EPS:
                break
            hits = []
            for p, q, w0, own, lid, wp, wq in segs:
                a, b = (p[0], q[0]) if orient == "vertical" else (p[1], q[1])
                ax = "x" if orient == "vertical" else "y"
                fr = cut_cross_fraction(a, b, wp.get(ax), wq.get(ax), c)
                if fr > 0:
                    w = w0 if fr >= 1.0 else w0 * fr      # fractional bits stay in the sum; rounded UP once per total
                    y_ = p[1] if orient == "vertical" else p[0]
                    pt = (c, y_) if orient == "vertical" else (y_, c)
                    # stations_in (DIE-S81-85 11-09): a slot's bits crossing the cut inside a hard child that owns
                    # the slot's stations run on that child's own (signed) routing between its own ports, not on
                    # parent tracks over its OBS; bounded below by the child's signal port count
                    ch = next((k for k, r in (own or {}).items()
                               if r[0] + EPS < pt[0] < r[2] - EPS and r[1] + EPS < pt[1] < r[3] - EPS), None)
                    if ch is not None:
                        carried.setdefault((orient, c, ch), 0)
                        carried[(orient, c, ch)] += w
                        continue
                    hits.append((y_, w, lid))
            bits = _up(sum(w for _, w, _ in hits))
            cap = along * die_den
            parts_cap = 0.0
            loc = []
            seg_lanes = {}
            for pn, r in rects.items():
                lo, hi, a0, a1 = (r[1], r[3], r[0], r[2]) if orient == "vertical" else (r[0], r[2], r[1], r[3])
                if not (a0 < c - EPS and a1 > c + EPS):
                    continue
                t = P.ptype(pn)
                frac = t.get("ft_track_frac", FT_TRACK_FRAC)
                seg_cap=0.0
                for L in PART_FT_LAYERS[wire_dir]:
                    if L not in P.layers:continue
                    obs=[((cr[1],cr[3]) if orient=="vertical" else (cr[0],cr[2]))
                         for cr in cores[L] if ((cr[0]+EPS<c<cr[2]-EPS) if orient=="vertical" else (cr[1]+EPS<c<cr[3]-EPS))]
                    reserved=[(*((br[2],br[4]) if orient=="vertical" else (br[1],br[3])),br[5])
                              for br in bands if br[0]==L and
                              ((br[1]+EPS<c<br[3]-EPS) if orient=="vertical" else (br[2]+EPS<c<br[4]-EPS))]
                    derate=[(*((cr[1],cr[3]) if orient=="vertical" else (cr[0],cr[2])),cr[4])
                            for cr in partial[L] if cr[4]>0 and
                            ((cr[0]+EPS<c<cr[2]-EPS) if orient=="vertical" else (cr[1]+EPS<c<cr[3]-EPS))]
                    seg_cap+=cut_interval_tracks(lo,hi,P.layers[L]["pitch_um"],frac,obs,reserved,derate)
                parts_cap+=seg_cap
                sb = _up(sum(w for y, w, _ in hits if lo - EPS <= y <= hi + EPS))
                if sb:
                    loc.append((sb / seg_cap if seg_cap else math.inf, pn, sb, seg_cap))
                    seg_lanes[pn] = _cut_lanes(hits, lo, hi)
            for ch in P.die.get("channels", []):          # planned channels: their own layers are die-route tracks
                if "ports" not in ch:
                    continue
                r = P.channel_rect(ch)
                lo, hi, a0, a1 = (r[1], r[3], r[0], r[2]) if orient == "vertical" else (r[0], r[2], r[1], r[3])
                if not (a0 < c - EPS and a1 > c + EPS):
                    continue
                cden = sum(1.0 / P.layers[L]["pitch_um"] for L in ch["layers"] if P.layers[L]["dir"] == wire_dir
                           and L not in dl)
                seg_cap = (hi - lo) * (cden + die_den)
                parts_cap += (hi - lo) * cden
                sb = _up(sum(w for y, w, _ in hits if lo - EPS <= y <= hi + EPS))
                if sb:
                    loc.append((sb / seg_cap if seg_cap else math.inf, f"channel:{ch.get('name', '?')}", sb, seg_cap))
            cap += parts_cap
            ratio = bits / cap if cap else (math.inf if bits else 0.0)
            m89 = bits / (along * die_den_raw) if die_den_raw else 0.0
            rec = dict(at_um=c, bits=bits, tracks=round(cap), ratio=round(ratio, 4), m89_only_ratio=round(m89, 4))
            if loc:
                lr, lp, lb, lc = max(loc)
                rec.update(worst_part=lp, worst_part_ratio=round(lr, 4), worst_part_bits=lb)
                if lr > lim + EPS:
                    R.err("cuts", f"{orient} cut at {c:g}: {lp} segment carries {lb} bits on {lc:.0f} tracks "
                          f"= {lr:.2f} > {lim}", part=lp)
                # CUT-SEGMENTS-1 (S81-DIE-R3 11-17, COORD): the ERROR above names the worst segment of the cut only;
                # every other segment of the same cut over the limit is listed too (WARN cuts_segments + summary
                # over_segments, with its lanes and every segment of the line), so a plan event sees the full set.
                over = [x for x in loc if x[0] > lim + EPS]
                if over:
                    line = [dict(part=p_, ratio=round(r_, 4), bits=b_, tracks=round(c_), slack_bits=int(lim * c_ - b_))
                            for r_, p_, b_, c_ in sorted(loc, key=lambda x: -x[0])]
                    for r_, p_, b_, c_ in sorted(over, key=lambda x: -x[0]):
                        if p_ != lp:
                            R.warn("cuts_segments", f"{orient} cut at {c:g}: {p_} segment carries {b_} bits on {c_:.0f} "
                                   f"tracks = {r_:.2f} > {lim} (not the worst segment of this cut)", part=p_)
                        over_segs.append(dict(orient=orient, at_um=c, part=p_, ratio=round(r_, 4), bits=b_,
                                              tracks=round(c_), need_bits=int(math.ceil(b_ - lim * c_)),
                                              worst_of_cut=p_ == lp, lanes=seg_lanes.get(p_, []), line=line))
                if lr > worst_loc[0]:
                    worst_loc = (lr, f"{orient}@{c:g}:{lp}")
            if ratio > lim + EPS:
                if full_cut == "band":
                    R.warn("cuts_full_band", f"{orient} cut at {c:g}: {bits} bits on {cap:.0f} tracks = {ratio:.2f} > "
                           f"{lim} (die band, not a feasibility verdict)")
                else:
                    R.err("cuts", f"{orient} cut at {c:g}: {bits} bits on {cap:.0f} tracks = {ratio:.2f} > {lim}")
            if ratio > worst_full[0]:
                worst_full = (ratio, f"{orient}@{c:g}")
            out[orient].append(rec)
    out["worst_full"] = dict(ratio=round(worst_full[0], 4), at=worst_full[1])
    ports = cut_child_ports(P)
    for (orient, c, ch), b in sorted(carried.items()):
        b = _up(b)
        if b > ports.get(ch, 0):
            R.err("cuts", f"{orient} cut at {c:g}: {b} stations_in bits inside child {ch} > its {ports.get(ch, 0)} "
                  "signal ports")
    out["child_carried"] = [dict(orient=o, at_um=c, child=ch, bits=_up(b)) for (o, c, ch), b in sorted(carried.items())]
    out["worst_partition_segment"] = dict(ratio=round(worst_loc[0], 4), at=worst_loc[1])
    out["over_segments"] = over_segs
    out["model"] = dict(partition_ft_layers=PART_FT_LAYERS, ft_track_frac_default=FT_TRACK_FRAC,
                        die_layers=die_l, cut_avail=avail, step_um=step,
                        core_obs="declared/routed union", ft_bands="piecewise per-layer reserved shares")
    return out


# ---------------------------------------------------------------------------------------------- latency etc.
def check_latency(P, R):
    tab = P.raw.get("latency", {}).get("lanes")
    if tab is None:
        R.err("latency", "no latency table (generate it: python3 tools/die_plan/gen.py latency PLAN.json --inplace)")
        return {}
    for lid in P.lanes:
        ln_ = P.lanes[lid]
        if ln_.get("beats") or ln_.get("word_bits"):
            # DEC12 multi-beat lane: both keys, and the port carries ceil(word / beats) + beat-index bits
            bt, wb = int(ln_.get("beats", 0)), int(ln_.get("word_bits", 0))
            w0 = int(P.ports[ln_["ports"][0]]["width"])
            need = -(-wb // bt) + int(ln_.get("beat_index_bits", max(1, (bt - 1).bit_length()))) if bt and wb else None
            if need is None or w0 != need:
                R.err("latency", f"lane {lid}: beats {bt} / word_bits {wb} need port width {need}, got {w0}", lane=lid)
        want = P.lane_latency(lid)
        got = tab.get(lid)
        if got is None:
            R.err("latency", f"lane {lid}: missing from the latency table", lane=lid)
        elif got["cycles"] != want["cycles"]:
            R.err("latency", f"lane {lid}: table says {got['cycles']} cycles, plan gives {want['cycles']}", lane=lid)
        elif got.get("word_cycles") != want.get("word_cycles"):
            R.err("latency", f"lane {lid}: table word_cycles {got.get('word_cycles')} != plan {want.get('word_cycles')}",
                  lane=lid)
    # R8: one cycle per latency group (bus groups from BINDER2 + replicated consumers), checked on the TABLE (what the
    # binder / compiler read), and pads realisable per type
    for name, kind, lids in P.latency_groups():
        got = {l: tab.get(l, {}).get("cycles") for l in lids if l in P.lanes}
        if len(set(got.values())) > 1:
            R.err("latency", f"{kind} group {name}: unequal delays {got} (regenerate: gen.py latency --inplace pads "
                  "every member to the slowest)")
    _, bad = P.bus_pads()
    for m in bad + P.landed_skew():
        R.err("latency", m)
    return {lid: P.lane_latency(lid)["cycles"] for lid in P.lanes}


def check_clock_reset(P, R):
    die_l = set(P.layer_budget["die_layers"])
    for tn, t in P.types.items():
        if t.get("hard"):
            continue
        ck = t.get("clock")
        if ck and "tap_um" in ck:
            w, h = t["outline_um"]
            x, y = ck["tap_um"]
            if not (0 <= x <= w and 0 <= y <= h):
                R.err("clock", f"type {tn}: clock tap {x},{y} outside the outline", type=tn)
            if ck.get("layer") and ck["layer"] not in die_l and not (
                    S.is_stack13_die(P.layer_budget) and lnum(ck["layer"]) <= lnum(P.layer_budget["partition_signal_max"])):
                R.err("clock", f"type {tn}: clock tap layer {ck['layer']} is not a die layer {sorted(die_l)}", type=tn)
            far = max(abs(x - a) + abs(y - b) for a in (0, w) for b in (0, h))
            ck_reach = min(RT.TABLE[n]["measured_um"] for n in S.RESERVED_DIE_LAYERS)   # clock wire: M8/M9 relay reach
            if far > 2 * ck_reach:
                R.warn("clock", f"type {tn}: farthest boundary point {far:.0f} um from the tap (> 2 hops)", type=tn)
        insts = {c["inst"] for c in t.get("contents", [])}
        for b in t.get("buses", []):
            lf = b.get("leaf")
            if lf is None:
                R.warn("schema", f"type {tn}: bus {b['name']} has no leaf binding", type=tn)
            elif lf.split(".")[0] not in insts:
                R.err("schema", f"type {tn}: bus {b['name']} binds to unknown instance {lf}", type=tn)
        smax = lnum(P.layer_budget["partition_signal_max"])
        for s in t.get("ft_slots", []):
            if s.get("layer") and lnum(s["layer"]) > smax:
                R.err("layers", f"type {tn} slot {s['name']}: ft layer {s['layer']} above partition_signal_max",
                      type=tn)


CLOCK_LEG_MAX_UM = 405.0   # OWNER 10-17 planned reach; GEOM-REVIEW-2 11:35 R1 (3) chain-hop taps <= ~400 um
CLOCK_BUF_HALO_UM = 2.0   # GEOM-REVIEW 15:24 [PATH-HBM-TKMCLKBUF] (1): halo to any FT bit site / station register


def _buf_near_station(t, q, cell=(1.404, 0.27), full=None):
    """First FT bit site / ft station / internal station register whose cell box (bit_site_cell_um, LL at the point)
    comes within CLOCK_BUF_HALO_UM of the buffer point q, else None."""
    h = CLOCK_BUF_HALO_UM

    def hit(p, wh):
        return (p[0] - h - EPS < q[0] < p[0] + wh[0] + h + EPS) and (p[1] - h - EPS < q[1] < p[1] + wh[1] + h + EPS)

    for slot, rows in (full or {}).items():
        for row in rows.values():
            if hit(row["xy"], row["size"]):
                return f"ft {slot} full-stage {row['stage']}/{row['bit']}"
    for f in t.get("ft_slots", []) or []:
        if f["name"] in (full or {}):
            continue
        wh = f.get("bit_site_cell_um") or cell
        for p in f.get("regs_um", []) or []:
            if hit(p, wh):
                return f"ft {f['name']} station {p}"
        for grp in f.get("bit_sites_um", []) or []:
            for p in grp:
                if hit(p, wh):
                    return f"ft {f['name']} bit site {p}"
    for s in t.get("internal_stations", []) or []:
        for p in s.get("regs_um", []) or []:
            if hit(p, cell):
                return f"internal station {s.get('conn')} {p}"
    return None

def check_clock_branch_buffers(P, R):
    """PATH-HBM 10-25 (COORD ruling (1) 14:44): clock.branch_buffers are real std-cell clock buffers: none inside a
    hard core, every driven tap exists and names the buffer as its parent (and every taps[].parent is a buffer),
    and every leg (buffer -> driven tap, Manhattan) is <= CLOCK_LEG_MAX_UM."""
    from ft_full_stage import load
    out = dict(buffers=0, worst_leg_um=0.0, types=[])
    reach = CLOCK_LEG_MAX_UM
    for tn, t in P.types.items():
        full = load(P, tn)
        ck = t.get("clock") or {}
        bufs = ck.get("branch_buffers") or []
        taps = {tp["name"]: tp for tp in ck.get("taps", []) or []}
        names = [b["name"] for b in bufs]
        bad = False
        if len(set(names)) != len(names):
            R.err("clock", f"type {tn}: duplicate branch buffer names", type=tn)
            bad = True
        for nm, tp in taps.items():
            if tp.get("parent") and tp["parent"] not in names:
                R.err("clock", f"type {tn}: tap {nm} parent {tp['parent']} is not a branch buffer", type=tn)
                bad = True
        boxes = []
        for c in t.get("hard_cores", []) or []:
            x, y = c["origin_um"]
            dx, dy = c.get("track_offset_um", [0, 0])
            w, h = c["outline_um"]
            boxes.append((c["inst"], x + dx, y + dy, x + dx + w, y + dy + h))
        for b in bufs:
            out["buffers"] += 1
            q = b["xy"]
            hit = next((n for n, x0, y0, x1, y1 in boxes
                        if x0 + EPS < q[0] < x1 - EPS and y0 + EPS < q[1] < y1 - EPS), None)
            if hit:
                R.err("clock", f"type {tn}: branch buffer {b['name']} at {q} is inside hard core {hit}", type=tn)
                bad = True
            near = _buf_near_station(t, q, full=full)
            if near:
                R.err("clock", f"type {tn}: branch buffer {b['name']} at {q} within {CLOCK_BUF_HALO_UM} um halo of "
                               f"{near}", type=tn)
                bad = True
            for d in b["drives"]:
                tp = taps.get(d)
                if tp is None:
                    R.err("clock", f"type {tn}: branch buffer {b['name']} drives unknown tap {d}", type=tn)
                    bad = True
                    continue
                if tp.get("parent") != b["name"]:
                    R.err("clock", f"type {tn}: tap {d} driven by {b['name']} but its parent is {tp.get('parent')}",
                          type=tn)
                    bad = True
                leg = abs(tp["xy"][0] - q[0]) + abs(tp["xy"][1] - q[1])
                out["worst_leg_um"] = max(out["worst_leg_um"], round(leg, 2))
                if leg > reach + EPS:
                    R.err("clock", f"type {tn}: branch buffer {b['name']} leg to {d} {leg:.1f} um > reach {reach:g}",
                          type=tn)
                    bad = True
            # GEOM-REVIEW 15:24 (2): leg repeaters (slew) are SYMMETRIC -- the same count on every leg of a buffer --
            # std cells off every hard core and the station halo; every segment buffer -> rep -> ... -> tap <= reach
            reps = b.get("leg_repeaters")
            if reps is not None:
                cnt = {d: [r for r in reps if r.get("tap") == d] for d in b["drives"]}
                if len({len(v) for v in cnt.values()}) != 1 or any(r.get("tap") not in cnt for r in reps):
                    R.err("clock", f"type {tn}: branch buffer {b['name']} leg repeaters not symmetric "
                                   f"{ {d: len(v) for d, v in cnt.items()} }", type=tn)
                    bad = True
                for d, rl in cnt.items():
                    tp = taps.get(d)
                    pts = [q] + [r["xy"] for r in sorted(rl, key=lambda r: r["k"])] + ([tp["xy"]] if tp else [])
                    for a_, b_ in zip(pts, pts[1:]):
                        if abs(a_[0] - b_[0]) + abs(a_[1] - b_[1]) > reach + EPS:
                            R.err("clock", f"type {tn}: {b['name']} leg {d} segment {a_}->{b_} > reach {reach:g}",
                                  type=tn)
                            bad = True
                    for r in rl:
                        ll, (cw, ch_) = r["cell_ll_um"], r.get("cell_wh_um", (1.404, 0.27))
                        hit = next((n for n, x0, y0, x1, y1 in boxes if ll[0] < x1 - EPS and ll[0] + cw > x0 + EPS
                                    and ll[1] < y1 - EPS and ll[1] + ch_ > y0 + EPS), None)
                        if hit:
                            R.err("clock", f"type {tn}: leg repeater {r['name']} cell at {ll} overlaps hard core {hit}",
                                  type=tn)
                            bad = True
                        near = _buf_near_station(t, r["xy"], full=full)
                        if near:
                            R.err("clock", f"type {tn}: leg repeater {r['name']} within {CLOCK_BUF_HALO_UM} um halo of "
                                           f"{near}", type=tn)
                            bad = True
                        out["leg_repeaters"] = out.get("leg_repeaters", 0) + 1
        if bad:
            out["types"].append(tn)
    return out


def check_station_core(P, R, max_msgs=60):
    """STATION-CORE (advisory, FABLE-FIX-QC-SLE-R2 11-21, station_core.py): station sites inside / per-bit station routes over
    a hard macro, for EVERY station row on the kit's site model (the core-chain gate in schema.check covers `core` rows only)."""
    import station_core as SC
    used = {p["type"] for p in P.parts.values()}
    n = types = 0
    for tn in sorted(P.types):
        if tn not in used:
            continue
        try:
            ls = SC.lines(P, tn)
        except Exception as ex:      # advisory census: never stops G0
            R.warn("station_core", f"type {tn}: census skipped ({type(ex).__name__}: {str(ex)[:120]})", type=tn)
            continue
        types += bool(ls)
        for ln in ls:
            n += 1
            if n <= max_msgs:
                R.warn("station_core", ln, type=tn)
    if n > max_msgs:
        R.warn("station_core", f"... {n - max_msgs} more station rows with sites in / routes over a hard macro")
    return dict(rows=n, types=types)


def check_reset(P, R):
    """OWNER RESET RULE 2026-10-24 (reset_tree.py): pipelined plans -- every type's equal-depth relay tree builds with
    hops <= reset.relay_um under the plan contract part_depth, the die region trees reach every partition; counted
    plans -- one WARN (the rule is not met yet).  Summary: release, K, per region die depth E / release clocks /
    hosting."""
    import reset_tree
    errs, warns, info = reset_tree.check(P)
    for e in errs:
        R.err("reset", e)
    for w in warns:
        R.warn("reset", w)
    if info is None:
        return dict(release=P.reset.get("release", "counted"))
    if info.get("release") == "wavefront":     # OWNER DECISION 13: per-partition release offsets (reset_tree.py offsets)
        import head_native_release as HNR
        return {**{k: info[k] for k in ("release", "sync_stages", "root", "hop_um", "relay_um", "max_release",
                                        "max_die_hop_um", "unreachable")},
                "native_release": HNR.status(info.get("release_qualification"))}
    return dict(release=info["release"], part_depth_K=info["part_depth_K"], relay_um=info["relay_um"],
                regions=[{k: v for k, v in r.items() if k not in ("nonuniform_types", "busiest_hosts")}
                         for r in info["regions"]])


# ------------------------------------------------------------------------------------------- taps, hard cores
def _orient_pt(o, w, h, x, y):
    """pin (x, y) of the unrotated w x h macro frame -> offset from the placed lower-left corner, all 8 orientations
    (STREET-MX-PINS; same table as route_supply.ORIENT_XY, DEF aliases accepted)."""
    o = {"N": "R0", "S": "R180", "W": "R90", "E": "R270", "FN": "MY", "FS": "MX", "FW": "MXR90", "FE": "MYR90"}.get(o, o)
    return {"R0": (x, y), "MX": (x, h - y), "MY": (w - x, y), "R180": (w - x, h - y),
            "R90": (h - y, x), "R270": (y, w - x), "MXR90": (y, x), "MYR90": (h - y, w - x)}[o]


CORE_CELLS_MAX = 400_000      # COORD 10-23 (CORE-KS): above this a partition type must be built from hard cores
MIRROR_SKIP = ("M2", "M3")    # platform cell-access tracks: not the plan lattice in a mirrored instance's die frame


def type_cells(t):
    """estimated std cells of one instance: type.cells, else the sum of contents[].cells (None when unknown)."""
    if "cells" in t:
        return int(t["cells"])
    cs = [c["cells"] for c in t.get("contents", []) if "cells" in c]
    return sum(cs) if cs else None


_PIN_CACHE = {}


def clock_entry_access_by_pin(hc):
    """{pin: access entry} of a hard core's clock_entry_access (one object, or a list of one entry per root pin);
    a pin listed twice is an error (ValueError)."""
    acc = hc.get("clock_entry_access") or []
    rows = [acc] if isinstance(acc, dict) else list(acc)
    out = {}
    for a in rows:
        if a.get("pin") in out:
            raise ValueError(f"core {hc.get('inst')}: clock_entry_access lists pin {a.get('pin')} twice")
        out[a.get("pin")] = a
    return out


def child_root_landings(P, tn, plan_dir=None):
    """-> [error text] for clock.child_root_taps: every tap landing names a pin of the named hard core whose type-frame
    centre (origin + track_offset + R0 pin) equals the declared landing xy, and every clock root pin of those children
    that is a type clock port (clk / clk_t<k>) is landed by the tap of the same name (forwarded_roots excepted)."""
    import re as _re
    t = P.types[tn]
    ck = t.get("clock", {})
    if ck.get("child_root_taps") is None:
        return []
    errs = []
    hcs = {hc["inst"]: hc for hc in t.get("hard_cores") or []}
    tabs = {}
    for inst, hc in hcs.items():
        if hc.get("orient", "R0") != "R0":
            errs.append(f"child-root core {inst}: orient {hc.get('orient')} (R0 only)")
            continue
        try:
            tabs[inst] = {nm: (ln, x, y) for nm, ln, x, y in core_pins(hc, plan_dir)}
        except (OSError, ValueError, KeyError) as e:
            errs.append(f"child-root core {inst}: pins {e}")
    landed = {}
    for tp in ck.get("taps", []):
        if tp.get("kind") == "core":
            continue
        for ld in tp.get("lands_on") or []:
            inst, _, pin = ld["pin"].rpartition(".")
            row = tabs.get(inst, {}).get(pin)
            if row is None:
                errs.append(f"tap {tp['name']} lands on {ld['pin']}: no such child pin")
                continue
            hc = hcs[inst]
            dx, dy = hc.get("track_offset_um", [0.0, 0.0])
            px, py = hc["origin_um"][0] + dx + row[1], hc["origin_um"][1] + dy + row[2]
            if abs(px - ld["xy"][0]) > 1e-3 or abs(py - ld["xy"][1]) > 1e-3:
                errs.append(f"tap {tp['name']} landing {ld['pin']} xy {ld['xy']} != pin centre [{px:.4f}, {py:.4f}]")
            if pin != tp["name"]:
                errs.append(f"tap {tp['name']} lands on {ld['pin']}: a different clock port")
            landed[ld["pin"]] = tp["name"]
    fwd = set(ck["child_root_taps"].get("forwarded_roots") or [])
    for inst, tab in tabs.items():
        for nm in tab:
            if _re.fullmatch(r"clk(_t\d+)?", nm) and nm not in fwd and f"{inst}.{nm}" not in landed:
                errs.append(f"child {inst} clock root {nm}: no tap lands on it")
    return errs


def core_pins(hc, plan_dir=None):
    """[(name, layer, x, y)] of one hard core in its own frame (R0, origin 0): pins[] + pins_file (cached)."""
    pins = [(p_["name"], p_["layer"], *p_["xy"]) for p_ in hc.get("pins", [])]
    if hc.get("pins_file"):
        key = str(Path(plan_dir or ".") / hc["pins_file"])
        if key not in _PIN_CACHE:
            js = json.loads(Path(key).read_text())
            js = js.get("pins", js) if isinstance(js, dict) else js
            _PIN_CACHE[key] = [(q.get("name") or f"{q['bus']}[{q.get('bit', 0)}]", q["layer"], q["x"], q["y"])
                               for q in js]
        pins += _PIN_CACHE[key]
    return pins


def check_taps_cores(P, R, plan_dir=None, evidence=None):
    """clock.taps[] inside the type outline, unique names; hard_cores[]: pins land on the plan tracks after
    origin + track_offset and the core orient, in the type frame AND in every placed instance's die frame (MX/MY)."""
    out = dict(taps=0, hard_cores=0, core_pins=0, core_pins_off_track=0, types_no_cells=0, over_cap_no_cores=0)
    import cells as CE
    est, out["cell_sources"] = CE.estimate(P.raw, plan_dir, evidence or ())
    # R-CAP (RULES-CAP-1, RULEBOOK 11-13): projected movable cells after place resize per type against the 400k place
    # budget (cap_estimate.py): ERROR cell_budget with the split for an OVER type, WARN inside the +-25 % band.
    # A G0C check like hard_cores: an ERROR with --completeness, a [G0C] WARN in plain G0.
    import cap_estimate as CAP
    out["cell_budget"] = CAP.check_plan(P, R, est)
    no_cells = []
    for tn, t in P.types.items():
        w, h = t["outline_um"]
        nc, basis = est.get(tn, (None, None))
        if nc is None:
            out["types_no_cells"] += 1
            no_cells.append(tn)
        elif nc > CORE_CELLS_MAX and not t.get("hard_cores"):
            out["over_cap_no_cores"] += 1
            R.warn("hard_cores", f"type {tn}: {nc} cells ({basis}) > {CORE_CELLS_MAX} and no hard_cores[] (info, "
                   "LIMIT-BIND-1 11-14: the cell cap is removed; a big type just builds)", type=tn)
        ck = t.get("clock", {})
        names = set()
        for tp in ck.get("taps", []):
            out["taps"] += 1
            x, y = tp["xy"]
            if not (-EPS <= x <= w + EPS and -EPS <= y <= h + EPS):
                R.err("clock", f"type {tn}: clock tap {tp['name']} at ({x:g},{y:g}) outside the outline", type=tn)
            if tp["name"] in names:
                R.err("clock", f"type {tn}: duplicate clock tap {tp['name']}", type=tn)
            names.add(tp["name"])
        for e in child_root_landings(P, tn, plan_dir):
            R.err("clock", f"type {tn}: {e}", type=tn)
        for hc in t.get("hard_cores", []):
            out["hard_cores"] += 1
            cw, chh = hc["outline_um"]
            o = hc.get("orient", "R0")
            ox, oy = hc["origin_um"]
            dx, dy = hc.get("track_offset_um", [0.0, 0.0])
            if abs(ox / P.grid - round(ox / P.grid)) > 1e-6 or abs(oy / P.grid - round(oy / P.grid)) > 1e-6:
                R.err("hard_cores", f"type {tn} core {hc['inst']}: origin {hc['origin_um']} not on the "
                      f"{P.grid:g}-um lattice (put the sub-lattice shift in track_offset_um)", type=tn)
            if max(abs(dx), abs(dy)) >= S.BASE_LATTICE_UM:
                R.err("hard_cores", f"type {tn} core {hc['inst']}: track_offset {hc.get('track_offset_um')} is not a "
                      "sub-lattice shift", type=tn)
            X0, Y0 = ox + dx, oy + dy
            if X0 < -EPS or Y0 < -EPS or X0 + cw > w + EPS or Y0 + chh > h + EPS:
                R.err("hard_cores", f"type {tn} core {hc['inst']}: placed box outside the type outline", type=tn)
            try:
                pins = core_pins(hc, plan_dir)
            except (OSError, ValueError, KeyError) as e:
                pins = [(p_["name"], p_["layer"], *p_["xy"]) for p_ in hc.get("pins", [])]
                R.err("hard_cores", f"type {tn} core {hc['inst']}: pins_file {hc['pins_file']}: {e}", type=tn)
            if not pins:
                R.err("hard_cores", f"type {tn} core {hc['inst']}: no pins listed (pins / pins_file): the core pins "
                      "must be proven on the kit tracks", type=tn)
            if hc.get("straps") or hc.get("parent_id_straps"):
                from parent_id_straps import validate_parent_id_straps
                try:
                    validate_parent_id_straps(hc, pins=pins)
                except ValueError as e:
                    R.err("hard_cores", f"type {tn} core {hc['inst']}: {e}", type=tn)
            insts = [n for n, p_ in P.parts.items() if p_["type"] == tn]
            # DIE-QC-91 11-07 (QC NL clock event): the one pin a hard core names in clock_entry_access is reached by
            # that declared via stack (GEN validate_access + kit guard), not by a parent wire on the pin centre.  Its
            # track proof is the declared footprint on the pin layer: footprint centre on the plan track and within
            # half a pitch of the pin centre.  Every other pin (and an access without such a footprint) is unchanged.
            # DIE-S81-85 11-09: clock_entry_access may list one entry per clock root pin; each listed pin is proven by
            # its own entry exactly as the single-entry form (an unlisted pin is never covered by another's entry).
            try:
                acc_by = clock_entry_access_by_pin(hc)
            except ValueError as e:
                R.err("hard_cores", f"type {tn} {e}", type=tn)
                acc_by = {}
            bad = 0
            for nm, ln, x, y in pins:
                out["core_pins"] += 1
                L = P.layers.get(ln)
                if L is None or ln == "M1":
                    continue
                tx, ty = _orient_pt(o, cw, chh, x, y)
                tx, ty = X0 + tx, Y0 + ty
                acc = acc_by.get(nm)
                if acc:
                    for r_ in (acc.get("footprints_um") or {}).get(ln, []):
                        fx, fy = (r_[0] + r_[2]) / 2, (r_[1] + r_[3]) / 2
                        near = abs((fx - tx) if L["dir"] == "V" else (fy - ty)) <= L["pitch_um"] / 2 + EPS
                        inside = (r_[1] - EPS <= ty <= r_[3] + EPS) if L["dir"] == "V" else (r_[0] - EPS <= tx <= r_[2] + EPS)
                        if near and inside and on_track(fx if L["dir"] == "V" else fy, L):
                            out["core_pins_access_footprint"] = out.get("core_pins_access_footprint", 0) + 1
                            tx, ty = fx, fy
                            break
                # M2/M3 keep the platform cell-access tracks: checked in the type frame and unmirrored instances
                # only (a mirrored instance's die frame is not their lattice; CORE-KS false M3 errors)
                frames = [("type", tx, ty)] + [(pi, *P.to_die(pi, (tx, ty))) for pi in insts
                                               if ln not in MIRROR_SKIP or P.parts[pi].get("orient", "R0") == "R0"]
                for fr, fx, fy in frames:
                    c = fx if L["dir"] == "V" else fy
                    if not on_track(c, L):
                        bad += 1
                        if bad <= 5:
                            R.err("hard_cores", f"type {tn} core {hc['inst']} pin {nm} {ln}: "
                                  f"{'x' if L['dir'] == 'V' else 'y'} {c:.4f} off the plan track "
                                  f"(offset {L['offset_um']:g}, pitch {L['pitch_um']:g}) in the {fr} frame", type=tn)
                        break
            out["core_pins_off_track"] += bad
            if bad > 5:
                R.err("hard_cores", f"type {tn} core {hc['inst']}: {bad} pins off the plan tracks", type=tn)
    out["no_cells"] = no_cells
    if False and out["types_no_cells"]:
        R.warn("hard_cores", f"{out['types_no_cells']} types without a cell estimate (type.cells, contents[].cells or "
               f"a cells.py evidence file): the > {CORE_CELLS_MAX}-cell hard-core rule is unchecked for them: "
               f"{', '.join(no_cells[:30])}{' ...' if len(no_cells) > 30 else ''}")
    return out


# ------------------------------------------------------------------------- core pin face form + island ft rows
# CLOCK-KV hm_r26q3 (COORD 10-27): two plan-view rules every hardened-core kit relies on.
#  core_pin_form: a face of one pin view uses ONE pin form: edge (pin centre on the outline, d = 0) or centre
#    (pin centre inside, 0 < d < 0.5 um, the kit's half-pin form).  A mixed face (kv3_head_eighth_e1 N:
#    strap_bsel[0..1] at y = 216.000 beside the 215.904 bus pins) is an ERROR.
#  island_ft_rows: every island_ft arc rect of every pin view (12.2a1 in-core clock islands) sits on a real
#    std-cell row and site of the kit core area (CORE_AREA = outline inset 4.32, rows 0.27, sites 0.054) in the
#    view's own frame AND in its R0/MX/MY/R180 images, is n x cell-width by one row, is one of the plan
#    clock.mesh.core_islands rects of its module, and its ports are interior M5 pins on the M5 tracks on the row.
CORE_INSET_UM, CORE_ROW_UM, CORE_SITE_UM = 4.32, 0.27, 0.054
CORE_M5 = dict(offset_um=0.024, pitch_um=0.048)
FT_CELL_W = {"BUFx24_ASAP7_75t_R": 1.62}
PIN_FORM_D_MAX = 0.5


def _pin_views(P, plan_dir):
    """{pins_file: (module, (w, h), doc)} of every hard core that names a pins_file (one entry per file)."""
    out = {}
    for t in P.types.values():
        for hc in t.get("hard_cores", []):
            pf = hc.get("pins_file")
            if pf and pf not in out:
                try:
                    doc = json.loads((Path(plan_dir or ".") / pf).read_text())
                except (OSError, ValueError):
                    continue          # check_taps_cores reports unreadable pin files
                out[pf] = (hc.get("module"), tuple(hc["outline_um"]), doc if isinstance(doc, dict) else {"pins": doc})
    return out


def _img_rect(o, w, h, r):
    x0, y0, x1, y1 = r
    xs = (x0, x1) if o in ("R0", "MX") else (w - x1, w - x0)
    ys = (y0, y1) if o in ("R0", "MY") else (h - y1, h - y0)
    return (xs[0], ys[0], xs[1], ys[1])


def check_core_pin_forms(P, R, plan_dir=None, views=None):
    out = dict(views=0, faces=0, mixed=0)
    for pf, (mod, (w, h), doc) in sorted((views or _pin_views(P, plan_dir)).items()):
        out["views"] += 1
        forms = {}
        for q in doc.get("pins", []):
            x, y = q["x"], q["y"]
            d, face = min((h - y, "N"), (y, "S"), (w - x, "E"), (x, "W"))
            if d < -EPS or d >= PIN_FORM_D_MAX:
                continue
            form = "edge" if d <= 1e-4 else "centre"
            forms.setdefault(face, {}).setdefault(form, []).append(q.get("name"))
        for face, fm in sorted(forms.items()):
            out["faces"] += 1
            if len(fm) == 1 and "edge" in fm and any("centre" in f2 for f2 in forms.values()) \
                    and not all(str(n).startswith("strap_") for n in fm["edge"]):
                # data-pin faces of mixed-form views (qkd_hr_* edge N/S + centre W): kitted as is -> WARNING only
                R.warn("core_pin_form", f"{pf} ({mod}) face {face}: {len(fm['edge'])} edge-form pins in a view with "
                       f"centre-form faces")
                continue
            if len(fm) == 1 and "edge" in fm and any("centre" in f2 for f2 in forms.values()):
                # COORD 10-27 (hm_r26q4): one VIEW uses one form.  In a centre-form view (0 < d < 0.5 um, e.g. 0.096 /
                # 215.904, what the kits emit) a face whose only pins are edge form (x=0 / y=h; e.g. the e0/e2/e6
                # strap faces) breaks PREFLIGHT pins_canonical against the kits.  All-edge views (qkd_hr_*) stay legal.
                out["edge_only"] = out.get("edge_only", 0) + 1
                R.err("core_pin_form", f"{pf} ({mod}) face {face}: {len(fm['edge'])} edge-form pins and no centre-form "
                      f"pin; plan pins use the centre form ({', '.join(fm['edge'][:6])})")
                continue
            if len(fm) > 1:
                out["mixed"] += 1
                few = min(fm, key=lambda k: len(fm[k]))
                R.err("core_pin_form", f"{pf} ({mod}) face {face}: {len(fm['edge'])} edge-form + {len(fm['centre'])} "
                      f"centre-form pins; one face uses one form (minority {few}: {', '.join(fm[few][:6])})")
    return out


def check_island_ft_rows(P, R, plan_dir=None, views=None):
    out = dict(views=0, arcs=0, bad=0)
    ci = (P.clock.get("mesh") or {}).get("core_islands") or {}
    for pf, (mod, (w, h), doc) in sorted((views or _pin_views(P, plan_dir)).items()):
        isl = doc.get("island_ft")
        if not isl:
            continue
        out["views"] += 1
        plan_rects = [tuple(round(v, 4) for v in r) for r in (ci.get(mod) or {}).get("rects_um", [])]
        pins = {q["name"]: q for q in doc.get("pins", [])}
        x0c, y0c, x1c, y1c = CORE_INSET_UM, CORE_INSET_UM, w - CORE_INSET_UM, h - CORE_INSET_UM
        for a in isl.get("arcs") or []:
            out["arcs"] += 1
            bad = []
            r = tuple(float(v) for v in a["rect_um"])
            n, cw = a.get("cells"), FT_CELL_W.get(a.get("master"))
            if cw is None or not isinstance(n, int) or abs((r[2] - r[0]) - n * cw) > 1e-4 \
                    or abs((r[3] - r[1]) - CORE_ROW_UM) > 1e-4:
                bad.append(f"not {n} x {a.get('master')} by one row")
            for o in ("R0", "MX", "MY", "R180"):
                q = _img_rect(o, w, h, r)
                if q[0] < x0c - EPS or q[1] < y0c - EPS or q[2] > x1c + EPS or q[3] > y1c + EPS:
                    bad.append(f"{o} image {fmt_rect(q)} outside the core area"); continue
                if not on_grid(round(q[1] - y0c, 6), CORE_ROW_UM) or not on_grid(round(q[0] - x0c, 6), CORE_SITE_UM):
                    bad.append(f"{o} image {fmt_rect(q)} off the std row/site grid")
            if cw:
                cells = [tuple(round(v, 4) for v in (r[0] + j * cw, r[1], r[0] + (j + 1) * cw, r[3]))
                         for j in range(n or 0)]
                if plan_rects and not all(c in plan_rects for c in cells):
                    bad.append(f"cells {cells} not in clock.mesh.core_islands.{mod}.rects_um")
            for nm in (a.get("source"), a.get("sink")):
                p = pins.get(nm)
                if p is None:
                    bad.append(f"port {nm} missing"); continue
                if p["layer"] != "M5" or not on_track(p["x"], CORE_M5) or not (r[1] - EPS <= p["y"] <= r[3] + EPS):
                    bad.append(f"port {nm} {p['layer']} ({p['x']:g},{p['y']:g}) not an M5-track pin on the island row")
            if bad:
                out["bad"] += 1
                R.err("island_ft_rows", f"{pf} ({mod}) island_ft {a.get('source')} rect {fmt_rect(r)}: " + "; ".join(bad))
    return out


# ------------------------------------------------------------------------------------- hard-core face rule
_NORMAL = dict(N=(0.0, 1.0), S=(0.0, -1.0), E=(1.0, 0.0), W=(-1.0, 0.0))
FACE_AWAY_COS = -0.1     # a core port whose pins' mean best cos(face normal, direction to a partner) is below this
FACE_WARN_COS = 0.0      # FAILs; between the two (pins about perpendicular to the partner) it WARNs


def _core_face(o, x, y, cw, ch):
    """face of a core-frame pin, in the type frame after the core orient."""
    f = min([(x, "W"), (cw - x, "E"), (y, "S"), (ch - y, "N")])[1]
    if o in ("MX", "R180") and f in "NS":
        f = OPP[f]
    if o in ("MY", "R180") and f in "EW":
        f = OPP[f]
    return f


def _bus_bit_targets(P, tn):
    """{bus: {bit: (x, y)}} type-frame pin of every bit of the type's planned partition ports (schema port_pins of the
    first instance that carries the bus, die -> type frame); a bus whose pins cannot be placed is left out."""
    insts = {n for n, p_ in P.parts.items() if p_["type"] == tn}
    out = {}
    for pid, pr in P.ports.items():
        if "face" not in pr or "window_um" not in pr:
            continue
        for side in ("src", "dst"):
            e = pr[side]
            if e["part"] not in insts or e["bus"] in out:
                continue
            df = pr["face"] if side == "src" or pr["src"]["part"] == DIE_PART else OPP[pr["face"]]
            x0, y0, x1, y1 = P.rect(e["part"])
            try:
                pins = P.port_pins(pid)
            except (ValueError, KeyError):
                continue
            pts = {}
            for b, _ln, c in pins:
                dpt = dict(N=(c, y1), S=(c, y0), E=(x1, c), W=(x0, c))[df]
                pts[str(b)] = P.to_type(e["part"], dpt)
            out[e["bus"]] = pts
    return out


def _bus_targets(P, tn):
    """{bus: (x, y) type-frame point on the partition face that carries it}: the type's bus face/window when
    declared, else the first planned port of an instance of the type (die window -> type frame)."""
    t = P.types[tn]
    w, h = t["outline_um"]

    def pt(face, a, b):
        m = 0.5 * (a + b)
        return dict(N=(m, h), S=(m, 0.0), E=(w, m), W=(0.0, m))[face]
    out = {}
    for b in t.get("buses", []):
        if "face" in b and "window_um" in b:
            out[b["name"]] = (b["face"], pt(b["face"], *b["window_um"]))
    insts = {n for n, p_ in P.parts.items() if p_["type"] == tn}
    for pr in P.ports.values():
        if "face" not in pr or "window_um" not in pr:
            continue
        for side in ("src", "dst"):
            e = pr[side]
            if e["part"] not in insts or e["bus"] in out:
                continue
            df = pr["face"] if side == "src" or pr["src"]["part"] == DIE_PART else OPP[pr["face"]]
            a, b_ = pr["window_um"]
            x0, y0, x1, y1 = P.rect(e["part"])
            m = 0.5 * (a + b_)
            dpt = dict(N=(m, y1), S=(m, y0), E=(x1, m), W=(x0, m))[df]
            tf = P.type_face(e["part"], df)
            out[e["bus"]] = (tf, P.to_type(e["part"], dpt))
    return out


def best_face(dirs):
    """core face (type frame) that best faces a set of partner directions [(what, ux, uy)] (re-pin hint)."""
    return max("NSEW", key=lambda f: sum(_NORMAL[f][0] * ux + _NORMAL[f][1] * uy for _, ux, uy in dirs))


def load_core_conns(plan_dir=None, path=None):
    """optional sidecar {type: {core inst: {core port: ["bus:<type bus>" | "core:<inst>" | "leaf:<content inst>" |
    "face:<N|S|E|W>", ...]}}} (default PLANDIR/core_conns.json): core connectivity the plan JSON does not carry
    (cores nested inside a content leaf, e.g. S81 frame qbanks; KV head cores), written by the binder / plan owner."""
    f = Path(path) if path else Path(plan_dir or ".") / "core_conns.json"
    if path is not None and not f.is_file():
        raise FileNotFoundError(f"explicit --core-conns file does not exist: {f}")
    return json.loads(f.read_text()) if f.is_file() else {}


def check_core_faces(P, R, plan_dir=None, conns_file=None, max_msgs=5, per_core=None, collect=None):
    """Connectivity-aware hard-core face rule (GEOM-REVIEW face rule; COORD 10-23 PLAN-TOOL4).

    Every hard-core pin group (core port) that connects to a partition face or to another core / placed leaf must
    sit on a core face that faces a partner.  Connectivity: type.buses[].leaf "<inst>.<port>", contents[].bind
    "bus:/epoch:<bus>" and "net:<net>" (leaf-to-leaf), and the core_conns.json sidecar.  A core matches a leaf inst
    when equal or split from it ("<leaf>_<piece>").  Score, in the type frame: per pin, the best cosine over the
    port's partners between the pin's face normal and the direction from the core centre to the partner (partition
    face: the bus window centre; core / leaf: its centre); the port FAILs when the mean over its pins is < 0
    (most pins on the far side: the route wraps the core).  Cores with no known connectivity are counted
    (unchecked) and WARNed per type.  `collect` (optional list, DIE-HBM-15 core_face_repin.py) receives one record per
    scored port {type, inst, port, faces, dirs, mean}; it changes nothing else."""
    out = dict(groups=0, groups_away=0, pins=0, pins_away=0, types_away=0, cores=0, cores_unchecked=0)
    side = load_core_conns(plan_dir, conns_file)
    for tn, t in P.types.items():
        hcs = t.get("hard_cores", [])
        if not hcs:
            continue
        w, h = t["outline_um"]
        bt = None
        boxes = {}
        for hc in hcs:
            cw, ch = hc["outline_um"]
            dx, dy = hc.get("track_offset_um", [0.0, 0.0])
            boxes[hc["inst"]] = (hc["origin_um"][0] + dx + cw / 2, hc["origin_um"][1] + dy + ch / 2)
        cent = dict(boxes)
        for c in t.get("contents", []):
            if c["inst"] not in cent and "origin_um" in c and "outline_um" in c:
                cent[c["inst"]] = (c["origin_um"][0] + c["outline_um"][0] / 2,
                                   c["origin_um"][1] + c["outline_um"][1] / 2)
        ist_bus = [e for e in t.get("internal_stations", [])
                   if str(e.get("conn", "")).startswith("bus:") and e.get("regs_um")]
        # Broadcast buses may have distinct final relay legs for each capture core.
        # Unscoped legacy entries retain their previous last-entry behavior.
        ist_last = {e["conn"][4:]: tuple(e["regs_um"][-1]) for e in ist_bus
                    if not e.get("capture") or str(e["capture"]).startswith("face bus ")}
        ist_capture = {(e["conn"][4:], str(e["capture"])): tuple(e["regs_um"][-1])
                       for e in ist_bus if e.get("capture") and not str(e["capture"]).startswith("face bus ")}
        conns = {}          # (leaf inst, leaf port) -> [(kind, name)]
        for b in t.get("buses", []):
            if b.get("leaf") and "." in b["leaf"]:
                li, lp = b["leaf"].split(".", 1)
                conns.setdefault((li, lp), []).append(("bus", b["name"]))
        net_ends = {}
        for c in t.get("contents", []):
            for lp, v in c.get("bind", {}).items():
                k, _, nm = v.partition(":")
                if k in ("bus", "epoch") and nm:
                    conns.setdefault((c["inst"], lp), []).append(("bus", nm))
                elif k == "net" and nm:
                    conns.setdefault((c["inst"], lp), []).append(("net", nm))
                    net_ends.setdefault(nm, set()).add(c["inst"])
        for ci, ports in side.get(tn, {}).items():
            for lp, lst in ports.items():
                for v in lst:
                    k, _, nm = v.partition(":")
                    conns.setdefault((ci, lp), []).append((k, nm))
        bad_t = unchecked = 0
        for hc in hcs:
            ci = hc["inst"]
            out["cores"] += 1
            mine = [(lp, tg) for (li, lp), tg in conns.items() if li == ci or ci.startswith(li + "_")]
            if not mine:
                unchecked += 1
                continue
            try:
                pins = core_pins(hc, plan_dir)
            except (OSError, ValueError, KeyError):
                continue
            cw, ch = hc["outline_um"]
            o = hc.get("orient", "R0")
            cx, cy = boxes[ci]
            by_base = {}
            for nm, _ln, x, y in pins:
                by_base.setdefault(re.sub(r"\[\d+\]$", "", nm), []).append(_core_face(o, x, y, cw, ch))
            ports = {}
            for lp, tg in mine:
                ports.setdefault(lp, []).extend(tg)
            for lp, tg in ports.items():
                faces = by_base.get(lp)
                if not faces:
                    continue
                pts = []
                for kind, nm in tg:
                    if kind == "bus":
                        if bt is None:
                            bt = _bus_targets(P, tn)
                        if (nm, ci + "." + lp) in ist_capture:
                            pts.append((f"station {nm} -> {ci}.{lp}", ist_capture[(nm, ci + "." + lp)]))
                        elif (nm, ci) in ist_capture:
                            pts.append((f"station {nm} -> {ci}", ist_capture[(nm, ci)]))
                        elif nm in ist_last:
                            # R3-INTERNAL: a bus with FIRM internal stations reaches the core from its last station
                            # (regs_um[-1], the register next to the core pin), not from the face window
                            pts.append((f"station {nm}", ist_last[nm]))
                        elif nm in bt:
                            pts.append((f"face {bt[nm][0]} ({nm})", bt[nm][1]))
                    elif kind == "net":
                        pts += [(f"{oi} (net {nm})", cent[oi]) for oi in sorted(net_ends.get(nm, ()))
                                if oi != ci and not ci.startswith(oi + "_") and oi in cent]
                    elif kind in ("core", "leaf") and nm not in cent and nm.rpartition(".")[0] in cent \
                            and nm.rpartition(".")[0] != ci:
                        # core_conns "core:<inst>.<port>" (bind / netlist form, intra-type header pairs): the partner core
                        pts.append((nm, cent[nm.rpartition(".")[0]]))
                    elif kind in ("core", "leaf") and nm in cent and nm != ci:
                        pts.append((nm, cent[nm]))
                    elif kind == "face" and nm in _NORMAL:
                        pts.append((f"face {nm}", dict(N=(cx, h), S=(cx, 0.0), E=(w, cy), W=(0.0, cy))[nm]))
                dirs = []
                for what, (tx, ty) in pts:
                    d = math.hypot(tx - cx, ty - cy)
                    if d > 1e-6:
                        dirs.append((what, (tx - cx) / d, (ty - cy) / d))
                if not dirs:
                    continue
                best = {f: max(_NORMAL[f][0] * ux + _NORMAL[f][1] * uy for _, ux, uy in dirs) for f in set(faces)}
                cs = [best[f] for f in faces]
                away = sum(1 for c_ in cs if c_ < -1e-9)
                mean = sum(cs) / len(cs)
                out["groups"] += 1
                out["pins"] += len(cs)
                out["pins_away"] += away
                if collect is not None:
                    collect.append(dict(type=tn, inst=ci, port=lp, faces=list(faces), dirs=dirs, mean=mean))
                if per_core is not None:        # CLOCK-KV-R12: per-core away-pin tally (core_pins_orient.py)
                    pc = per_core.setdefault((tn, ci), [0, 0])
                    pc[0] += away
                    pc[1] += 1 if mean < FACE_AWAY_COS else 0
                if mean < FACE_WARN_COS:
                    bf = best_face(dirs)
                    part = ", ".join(sorted({wh for wh, _, _ in dirs})[:3]) + (" ..." if len(dirs) > 3 else "")
                    msg = (f"type {tn} core {ci} port {lp}: {len(cs)} pins on face {'/'.join(sorted(set(faces)))} "
                           f"face away from its partner(s) {part}: mean cos {mean:+.2f}, {away} pins on the far "
                           f"side (re-pin to face {bf})")
                    if mean >= FACE_AWAY_COS:
                        out["groups_side"] = out.get("groups_side", 0) + 1
                        if out["groups_side"] <= 50:
                            R.warn("core_faces", msg + " [about perpendicular: WARN]", type=tn)
                        continue
                    out["groups_away"] += 1
                    bad_t += 1
                    if bad_t <= max_msgs:
                        R.err("core_faces", msg, type=tn)
        if bad_t > max_msgs:
            R.err("core_faces", f"type {tn}: {bad_t} core ports face away from their partners "
                  f"({bad_t - max_msgs} more not listed)", type=tn)
        if unchecked:
            R.warn("core_faces", f"type {tn}: {unchecked}/{len(hcs)} hard cores with no known connectivity (no "
                   "buses[].leaf / contents[].bind / core_conns.json entry): face rule unchecked for them", type=tn)
        out["cores_unchecked"] += unchecked
        out["types_away"] += bool(bad_t)
    return out


# ------------------------------------------------------------------------------------- plan completeness
COMPLETE_FIELDS = ("cells", "track_offset", "clock_method", "common_latency", "insertion_target", "reset_sync",
                   "face_flop", "internal_station")


def _box_dist(pt, box):
    """Manhattan distance from a point to a box (x0, y0, x1, y1); 0 inside."""
    x, y = pt
    return max(box[0] - x, 0, x - box[2]) + max(box[1] - y, 0, y - box[3])


def _hops_ok(a, regs, b, smax):
    pts = [tuple(a)] + [tuple(r) for r in regs] + [tuple(b)]
    return max(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(pts, pts[1:])) <= smax + EPS


def check_completeness(P, R, no_cells=(), max_msgs=5, side=None, plan_dir=None):
    """PLAN COMPLETENESS (COORD 10-23 ~20:00): G0 is a completeness check; a missing field is an ERROR.
    Per partition type (hard IP types: cells / clock / reset / face flops not required):
      cells            a cell estimate (type.cells, contents[].cells or cells.py evidence)
      track_offset     every hard_cores[] entry declares track_offset_um (pins on tracks / > 400k: hard_cores check)
      clock_method     type.clock with tap_um, taps[] or tap_mode
      insertion_target a type clock.insertion_ps equal to the die common latency (one die-wide target, R4 b)
      reset_sync       type.reset (one async-assert / sync-deassert synchronizer)
      face_flop        every type bus is carried by a planned port with face geometry (face + window + layers), so
                       the R2 face flop is FIRM at its pin (the schema pass already refuses unbound buses and ports
                       without geometry; this re-counts them for the completeness table)
      internal_station every estimated internal reg-reg connection > ft_station_max_um (face window -> leaf / core
                       box, core <-> core net) has internal_stations[] whose hops are all <= the limit (R3-INTERNAL)
                       S81 10-24 (coordinator ruling (a), R3 inside hardened types): with budgets.core_internal_reach_um
                       set, the types with declared core connectivity (core_conns.json sidecar) use that reach for their
                       internal_stations[] hops, and every declared core port bundle -- bus window -> core box, core box
                       -> partner core box (lower bounds) -- longer than it needs an entry (conn "bus:<bus>" with capture
                       "<core>.<port>", or conn "core:<core>.<port>|core:<partner>" either way round)
                       S81-CORES-R25 10-27 (COORD ruling: pin-to-pin, not box-to-box): where the core has plan pins
                       (pins[] / pins_file) the length is measured from its PINS (origin + track_offset + orient), per
                       bit: bus window point -> each pin of the port; core -> partner "core:<inst>.<port>" = per-bit pin
                       -> partner pin Manhattan (max over common bits); a partner named without a port = pin -> partner
                       box.  The box distance stays the floor, so a pin-aware length is never shorter than the old one.
                       A bus target is measured per bit (the bus's planned partition pin, schema port_pins -> core
                       port bit of the same index) when the port covers all bus bits but at most max(2, width/32)
                       side bits (valid, tag); a port that is a slice of a wider bus has no known bit map -> pin ->
                       window centre.
                       An entry covers a core -> bus bundle with conn "bus:<bus>" and capture OR launch "<core>.<port>".
    Die: clock.common_latency_ps (R4 owner rule)."""
    miss = {f: 0 for f in COMPLETE_FIELDS}
    smax0 = smax = station_max(P)
    creach = P.budgets.get("core_internal_reach_um")
    cside = side or {}
    n_msg = defaultdict(int)

    def bad(field, tn, msg):
        miss[field] += 1
        n_msg[field] += 1
        if True:
            R.err("complete", f"[{field}] " + (f"type {tn}: " if tn else "") + msg, type=tn, field=field)
    raw_ck = P.raw.get("clock", {})
    common = raw_ck.get("common_latency_ps")
    if common is None:
        bad("common_latency", None, "die clock.common_latency_ps missing (R4: one die-wide common latency target "
            "every partition balances its face-flop insertion to; vclk latency of the IO SDC)")
    no_cells = set(no_cells)
    ends = defaultdict(set)              # type -> buses used by a port
    for pr in P.ports.values():
        for side in ("src", "dst"):
            e = pr[side]
            if e["part"] != DIE_PART and e["part"] in P.parts:
                ends[P.parts[e["part"]]["type"]].add((e["bus"], pr["id"], "face" in pr and "window_um" in pr
                                                      and "layers" in pr))
    for tn, t in P.types.items():
        hard = bool(t.get("hard"))
        if tn in no_cells and not hard:
            bad("cells", tn, "no cell estimate (type.cells, contents[].cells or a cells.py evidence file)")
        for hc in t.get("hard_cores", []):
            if "track_offset_um" not in hc:
                bad("track_offset", tn, f"hard core {hc['inst']}: no track_offset_um (state [0, 0] if on the plan "
                    "tracks)")
        if hard:
            continue
        ck = t.get("clock") or {}
        if not ({"tap_um", "taps", "tap_mode"} & set(ck)):
            bad("clock_method", tn, "no clock method (clock.tap_um, clock.taps[] or clock.tap_mode)")
        if common is not None and "insertion_ps" in ck:
            # PLAN-READERS-1 11-14 (COORD item 4): a type with rck_island (serdes recovered-clock island) or an explicit
            # clock.insertion_target_override {"reason": str} carries its own insertion_ps; the parent prices the offset at the
            # landing.  Non-numeric values are reported, never a TypeError.
            ov = ck.get("insertion_target_override")
            exempt = bool(t.get("rck_island")) or (isinstance(ov, dict) and isinstance(ov.get("reason"), str) and ov["reason"].strip())
            if ov is not None and not (isinstance(ov, dict) and isinstance(ov.get("reason"), str) and ov["reason"].strip()):
                bad("insertion_target", tn, "clock.insertion_target_override needs a nonempty reason")
            try:
                ins, com = float(ck["insertion_ps"]), float(common)
            except (TypeError, ValueError):
                bad("insertion_target", tn, f"clock.insertion_ps {ck['insertion_ps']!r} / die common latency {common!r} not numeric")
            else:
                if abs(ins - com) > EPS and not exempt:
                    bad("insertion_target", tn, f"clock.insertion_ps {ins:g} != die common latency {com:g} "
                        "(R4: one die-wide target; exempt: type rck_island or clock.insertion_target_override {reason})")
        if "reset" not in t:
            bad("reset_sync", tn, "no reset synchronizer entry (one per partition)")
        used = {bus for bus, _pid, _ok in ends.get(tn, ())}
        nf = [pid for bus, pid, ok in ends.get(tn, ()) if not ok] + \
             [b["name"] for b in t.get("buses", []) if b["name"] not in used]
        if nf:
            bad("face_flop", tn, f"{len(nf)} bus(es) with no planned port / face geometry, e.g. {nf[0]}: the R2 "
                "face flop has no FIRM pin site")
        # internal reg-reg length estimate (lower bound: point to box / box to box, Manhattan)
        boxes = {}
        for hc in t.get("hard_cores", []):
            dx, dy = hc.get("track_offset_um", [0.0, 0.0])
            x0, y0 = hc["origin_um"][0] + dx, hc["origin_um"][1] + dy
            boxes[hc["inst"]] = (x0, y0, x0 + hc["outline_um"][0], y0 + hc["outline_um"][1])
        for c in t.get("contents", []):
            if c["inst"] not in boxes and "origin_um" in c and "outline_um" in c:
                x0, y0 = c["origin_um"]
                boxes[c["inst"]] = (x0, y0, x0 + c["outline_um"][0], y0 + c["outline_um"][1])
        if not boxes:
            continue
        smax = float(creach) if creach and tn in cside else smax0
        ist = t.get("internal_stations", [])
        for e in ist:
            if not _hops_ok(e["from_um"], e["regs_um"], e["to_um"], smax):
                bad("internal_station", tn, f"internal_stations {e.get('conn', e['from_um'])}: a hop > {smax:g} um")
        conns = {e.get("conn") for e in ist if e.get("conn")}
        hcs = {hc["inst"]: hc for hc in t.get("hard_cores", [])}
        cpin = {}

        def port_pins(ci, lp):
            """{bit: (x, y)} of core ci's port lp in the type frame; None when the core has no plan pins."""
            if ci not in cpin:
                hc = hcs.get(ci)
                tab = None
                if hc is not None and (hc.get("pins") or hc.get("pins_file")):
                    try:
                        raw = core_pins(hc, plan_dir)
                    except (OSError, ValueError, KeyError):
                        raw = []
                    if raw:
                        tab = defaultdict(dict)
                        cw_, ch_ = hc["outline_um"]
                        o_ = hc.get("orient", "R0")
                        dx_, dy_ = hc.get("track_offset_um", [0.0, 0.0])
                        for nm_, _ln, x_, y_ in raw:
                            pn, _, bit = nm_.partition("[")
                            tx, ty = _orient_pt(o_, cw_, ch_, x_, y_)
                            tab[pn][bit.rstrip("]")] = (hc["origin_um"][0] + dx_ + tx, hc["origin_um"][1] + dy_ + ty)
                cpin[ci] = tab
            tab = cpin[ci]
            return None if tab is None or lp not in tab else tab[lp]

        def covered(key, a, b_box):
            if key in conns:
                return True
            return any(abs(e["from_um"][0] - a[0]) + abs(e["from_um"][1] - a[1]) <= 50.0
                       and _box_dist(e["to_um"], b_box) <= 50.0 for e in ist)
        bt = None
        nets = defaultdict(set)
        for c in t.get("contents", []):
            for lp, v in c.get("bind", {}).items():
                if v.startswith("net:"):
                    nets[v[4:]].add(c["inst"])
        todo = []
        for b in t.get("buses", []):
            lf = b.get("leaf") or ""
            li = lf.split(".")[0]
            cand = [ci for ci in boxes if ci == li or ci.startswith(li + "_")] if li else []
            if not cand:
                continue
            if bt is None:
                bt = _bus_targets(P, tn)
            if b["name"] not in bt:
                continue
            a = bt[b["name"]][1]
            d = min(_box_dist(a, boxes[ci]) for ci in cand)
            if d > smax and not covered(f"bus:{b['name']}", a, boxes[cand[0]]) and not covered(lf, a, boxes[cand[0]]):
                todo.append((f"bus {b['name']} (face window -> {lf})", d))
        for nm, insts in nets.items():
            ins = sorted(i for i in insts if i in boxes)
            for i, x in enumerate(ins):
                for y in ins[i + 1:]:
                    bx, by = boxes[x], boxes[y]
                    d = max(bx[0] - by[2], by[0] - bx[2], 0) + max(bx[1] - by[3], by[1] - bx[3], 0)
                    if d > smax and f"{x}|{y}" not in conns and f"{y}|{x}" not in conns:
                        todo.append((f"net {nm} ({x} <-> {y})", d))
        if creach and tn in cside:
            ents = {(e.get("conn"), e.get("capture")) for e in ist} | {(e.get("conn"), e.get("launch")) for e in ist}
            bbt = None
            for ci, ports in cside[tn].items():
                if ci not in boxes:
                    continue
                for lp, tgs in ports.items():
                    for tg in tgs:
                        kd, _, nm = tg.partition(":")
                        if kd == "bus":
                            if bt is None:
                                bt = _bus_targets(P, tn)
                            if nm not in bt:
                                continue
                            d = _box_dist(bt[nm][1], boxes[ci])
                            pp = port_pins(ci, lp)
                            if pp:
                                if bbt is None:
                                    bbt = _bus_bit_targets(P, tn)
                                bq = bbt.get(nm) or {}
                                if bq and set(pp) <= set(bq) and len(bq) - len(pp) <= max(2, len(pp) // 32):
                                    d = max(d, max(abs(v[0] - bq[k][0]) + abs(v[1] - bq[k][1]) for k, v in pp.items()))
                                else:
                                    q = bt[nm][1]
                                    d = max(d, max(abs(v[0] - q[0]) + abs(v[1] - q[1]) for v in pp.values()))
                            ok = (f"bus:{nm}", f"{ci}.{lp}") in ents
                        elif kd == "core" and (nm in boxes or nm.rpartition(".")[0] in boxes) and nm != ci:
                            np_ = None
                            if nm not in boxes:
                                nm, _, np_ = nm.rpartition(".")
                            if nm == ci:
                                continue
                            bx, by = boxes[ci], boxes[nm]
                            d = max(bx[0] - by[2], by[0] - bx[2], 0) + max(bx[1] - by[3], by[1] - bx[3], 0)
                            pa = port_pins(ci, lp)
                            pb = port_pins(nm, np_) if np_ else None
                            common = set(pa) & set(pb) if pa and pb else set()
                            if common:
                                d = max(d, max(abs(pa[k][0] - pb[k][0]) + abs(pa[k][1] - pb[k][1]) for k in common))
                            elif pa:
                                d = max(d, max(_box_dist(v, by) for v in pa.values()))
                            ok = any(c_ == f"core:{ci}.{lp}|core:{nm}" or
                                     (str(c_).startswith(f"core:{nm}.") and str(c_).endswith(f"|core:{ci}")
                                      and cap == f"{ci}.{lp}") for c_, cap in ents)
                        else:
                            continue
                        if d > smax + EPS and not ok:
                            todo.append((f"core bundle {ci}.{lp} -> {tg}", d))
        for what, d in todo:
            bad("internal_station", tn, f"internal {what} >= {d:.0f} um > {smax:g} um with no internal_stations[] "
                "entry (R3-INTERNAL: FIRM plan stations)")
    if any(miss.values()):
        R.warn("complete", "missing-field counts: " + ", ".join(f"{k} {v}" for k, v in miss.items() if v))
    return miss


# ------------------------------------------------------------------------------------------------------ types
def check_die_io(P, R):
    """COORD 10-23 (S81-P5): every off-die port lands in a declared pad / bump window over its host partition."""
    io = P.die.get("io")
    die_ports = {pid: pr for pid, pr in P.ports.items() if DIE_PART in (pr["src"]["part"], pr["dst"]["part"])}
    if not io:
        if die_ports:
            R.warn("die_io", f"{len(die_ports)} die IO ports ({sum(int(p['width']) for p in die_ports.values())} b) "
                   "and no die.io pad / bump windows: off-die pads (SerDes PMA, HBM PHY memory side, host) unplanned")
        return dict(windows=0, ports=len(die_ports))
    seen = {}
    for w in io:
        x0, y0, x1, y1 = w["rect_um"]
        if not (0 <= x0 < x1 <= P.W + EPS and 0 <= y0 < y1 <= P.H + EPS):
            R.err("die_io", f"io window {w['name']}: rect {w['rect_um']} outside the die")
        if w["part"] not in P.parts:
            R.err("die_io", f"io window {w['name']}: unknown host partition {w['part']}")
            continue
        px0, py0, px1, py1 = P.rect(w["part"])
        if x0 < px0 - EPS or y0 < py0 - EPS or x1 > px1 + EPS or y1 > py1 + EPS:
            R.err("die_io", f"io window {w['name']}: not inside its host partition {w['part']}")
        bits = 0
        for pid in w.get("ports", []):
            pr = P.ports.get(pid)
            if pr is None or pid not in die_ports:
                R.err("die_io", f"io window {w['name']}: {pid} is not a die IO port")
                continue
            if pid in seen:
                R.err("die_io", f"die IO port {pid} in two windows ({seen[pid]}, {w['name']})")
            seen[pid] = w["name"]
            end = pr["dst"]["part"] if pr["src"]["part"] == DIE_PART else pr["src"]["part"]
            if end != w["part"]:
                R.err("die_io", f"io window {w['name']}: port {pid} ends in {end}, not the host {w['part']}")
            bits += S.port_pins_count(pr)
        if bits > w["sites"]:
            R.err("die_io", f"io window {w['name']}: {bits} signal bits > {w['sites']} sites")
    for pid in sorted(set(die_ports) - set(seen)):
        R.err("die_io", f"die IO port {pid} ({die_ports[pid]['width']} b) has no pad / bump window (die.io)")
    return dict(windows=len(io), ports=len(die_ports), placed=len(seen))


def check_seams(P, R):
    """Seam-net invariant (COORD 10-23, OpenROAD abutment semantics): every inter-partition port bit is ONE 2-pin net,
    boundary flop to boundary flop -- one out bus (src boundary flop or ft station) to one in bus (dst boundary flop or
    station), same layer and coordinate on both sides, no fan-out, no die-port tap, no clock / reset kind.  Abutted
    seams must be pin-to-pin same-layer overlaps (dbNet::isConnectedByAbutment); planned-channel seams are the die
    route's only signal nets.  Returns per partition pair {abutted, channel} pin counts = the audit's expected nets."""
    seen = defaultdict(list)
    pairs = defaultdict(lambda: dict(abutted=0, channel=0))
    for pid, pr in P.ports.items():
        a, b = pr["src"]["part"], pr["dst"]["part"]
        if DIE_PART in (a, b):
            continue
        for side in ("src", "dst"):
            e = pr[side]
            seen[(e["part"], e["bus"])].append(pid)
            bus = P.buses(e["part"]).get(e["bus"], {})
            if bus.get("kind", "data") not in ("data", "ctl"):
                R.err("seams", f"port {pid}: {e['part']}.{e['bus']} is kind {bus.get('kind')}; a seam carries only "
                      "registered data / ctl (clock and reset come from the die spine taps)", port=pid)
        n = S.port_pins_count(pr)
        key = "|".join(sorted((a, b)))
        pairs[key]["channel" if P.channel_of(pid) else "abutted"] += n
    for (part, bus), pids in seen.items():
        if len(pids) > 1:
            R.err("seams", f"{part}.{bus} is an end of {len(pids)} seam ports {pids}: fan-out on a seam", part=part)
    tot = dict(abutted=sum(v["abutted"] for v in pairs.values()), channel=sum(v["channel"] for v in pairs.values()))
    return dict(nets=tot, pairs=dict(pairs))


def check_core_pg(P, R, plan_dir=None, strict=False, max_msgs=1000):
    """PG-CORECONN-2 (measured failure PG-CORECONN-1 10-28: hd_tile 10/10 core PG terms / 744 M5 pin shapes, S81
    col_h10_r2 134/134 / 21001 untouched by tile PG metal = physical open).  Every type that places hard-core /
    hardened macros (gen_phys.type_macros, PHY-domain macros excluded: their VDDPHY grid lands them) must set
    partition_types.<t>.core_pg_connect: true, and every such macro LEF must carry PG pin geometry gen_phys can land
    (gen_phys.core_pg_mode: tile grid landing or M7 pin publication for the die grid).  WARN by default;
    ERROR with --strict-core-pg (COORD flips it once the dies have regenerated).  A LEF that does not resolve is a WARN
    (unchecked) in both modes."""
    import cores as C
    import gen_phys as GP
    emit = R.err if strict else R.warn
    out = dict(mode="ERROR" if strict else "WARN", types_with_macros=0, types_missing=[], macro_insts_missing=0,
               lefs_no_pg={}, lefs_unresolved=[], insts_no_pg=0,
               # hard_cores declared without a plan LEF (view attached at kit generation): not checkable here
               types_cores_without_lef=sorted(tn for tn, t in P.types.items()
                                              if any(not c.get("lef") for c in t.get("hard_cores", []))))
    n = [0]

    def say(f, msg, **kw):
        n[0] += 1
        if n[0] <= max_msgs:
            f("core_pg", msg, **kw)

    lef_ok = {}
    for tn in sorted(P.types):
        try:
            mac = GP.type_macros(P, tn)
        except (ValueError, KeyError, TypeError) as ex:
            say(R.warn, f"type {tn}: macros not enumerable ({ex}); core PG landing unchecked", type=tn)
            continue
        try:
            phy = {i for d in GP.phy_pg_domains(P, tn) for i in d[4]}
        except (ValueError, KeyError, TypeError):
            phy = set()
        mac = [m for m in mac if m[0] not in phy]
        if not mac:
            continue
        out["types_with_macros"] += 1
        ninst = sum(1 for p in P.parts.values() if p["type"] == tn)
        if not GP.core_pg_on(P, tn):     # PG-CORECONN-2 11-03: default-on, only explicit false is missing
            out["types_missing"].append(tn)
            out["macro_insts_missing"] += len(mac) * max(ninst, 1)
            say(emit, f"type {tn}: {len(mac)} placed hard-core macro(s) ({mac[0][0]} ...) without core_pg_connect: true "
                f"-- the kit PDN lands no via on their PG pins (physical PG open); set core_pg_connect and regenerate",
                type=tn)
        strict_landing = GP._core_pg_strict(P, tn)
        for inst, _mod, lef, *_ in mac:
            key = (lef, strict_landing)
            if key not in lef_ok:
                cand = [C.resolve(lef)] + ([Path(plan_dir) / lef] if plan_dir and not Path(lef).is_absolute() else [])
                f = next((c for c in cand if c.is_file()), None)
                if f is None:
                    lef_ok[key] = "unresolved"
                    if lef not in out["lefs_unresolved"]:
                        out["lefs_unresolved"].append(lef)
                    say(R.warn, f"type {tn}: macro {inst} LEF {lef} not found; PG pin geometry unchecked", type=tn)
                else:
                    try:
                        GP.core_pg_mode(f, strict=strict_landing)
                        lef_ok[key] = "ok"
                    except ValueError as ex:
                        lef_ok[key] = "failed"
                        out["lefs_no_pg"].setdefault(lef, 0)
                        say(emit, f"type {tn}: macro {inst}: {ex}", type=tn)
            if lef_ok[key] == "ok":     # PG-CORECONN-4: the tile straps against this placement
                f = next((c for c in [C.resolve(lef)] + ([Path(plan_dir) / lef] if plan_dir and not Path(lef).is_absolute() else [])
                          if c.is_file()))
                pdn, ll = GP.core_pg_tile_pdn(P.types[tn])
                for _i, hi, nets in GP.core_pg_unreached(pdn, [(inst, _mod, str(f), *_[:4])], ll)[0]:
                    say(R.warn, GP.core_pg_reach_line(dict(type=tn, macro=inst, master=_mod, net=nets,
                        reason=f"no tile {hi} strap reaches the pins at this placement (report-only): {lef}")), type=tn)
                    out["insts_no_pg"] += max(ninst, 1)
                    out["lefs_no_pg"].setdefault(lef, 0)
                    out["lefs_no_pg"][lef] += max(ninst, 1)
            if lef_ok[key] == "failed":
                out["lefs_no_pg"][lef] += max(ninst, 1)
                out["insts_no_pg"] += max(ninst, 1)
    if n[0] > max_msgs:
        R.warn("core_pg", f"... {n[0] - max_msgs} more core_pg findings (counts in summary.core_pg)")
    out["types_missing_n"] = len(out["types_missing"])
    out["types_cores_without_lef_n"] = len(out["types_cores_without_lef"])
    return out


def check_types(P, R):
    """type count, instances per type, and near-duplicate types: same outline + same bus interface (name, dir, width,
    kind) + same ft slots (faces, width, stations), differing only in pin offsets / contents.  Such types should be
    ONE type placed with orient / lattice shifts and pins declared on the type (type-frame windows)."""
    inst = defaultdict(int)
    for p in P.parts.values():
        inst[p["type"]] += 1
    sig = defaultdict(list)
    for tn, t in P.types.items():
        k = (tuple(t["outline_um"]),
             tuple(sorted((b["name"], b["dir"], b["width"], b.get("kind", "data")) for b in t.get("buses", []))),
             tuple(sorted((s["in_face"], s["out_face"], s["width"], s.get("stations", 1))
                          for s in t.get("ft_slots", []))))
        sig[k].append(tn)
    groups = [sorted(v) for v in sig.values() if len(v) > 1]
    for g in groups:
        R.warn("types", f"near-duplicate types {g[:8]}{'...' if len(g) > 8 else ''} ({len(g)}): same outline, buses and "
               "slots -- merge into one type (orient MX/MY/R180 + lattice origin, pins declared on the type)")
    no_geo = [tn for tn, t in P.types.items() if inst[tn] > 1 and any(
        "window_um" not in b for b in t.get("buses", []))]
    if no_geo:
        R.warn("types", f"{len(no_geo)} replicated types without type-frame pin windows on their buses (e.g. "
               f"{no_geo[:5]}): declare face/window_um/layers on the type so every instance shares one pin table")
    return dict(types=len(P.types), partitions=len(P.parts), singleton_types=sum(1 for v in inst.values() if v == 1),
                max_instances=max(inst.values()) if inst else 0, near_duplicate_groups=len(groups),
                near_duplicate_types=sum(len(g) for g in groups), mergeable_saving=sum(len(g) - 1 for g in groups))


def check_registered_pins(P, R, plan_dir=None, repo_root=None):
    """REGISTERED-PIN hard partitions (COORD 10-25 11:31; hard_pinreg.py): declaration (hard type, single hard core,
    lib, no ft slots) and the lib claim (setup+hold on every input, clk->q on every output, every corner view).  Fails
    closed: an ERROR, the binder then refuses the type too."""
    import hard_pinreg as HP
    bases = tuple(path for path in (plan_dir, repo_root) if path is not None)
    errs, summ = HP.check_plan(P.raw, bases)
    for e in errs:
        m = re.match(r"type (\S+):", e)
        R.err("hard_pinreg", e, **({"type": m.group(1)} if m else {}))
    return summ


def check_r8(P, R, plan_dir=None, groups=None, landing=None, strap_pads=False, landing_extra=(), asbuilt=None):
    """COORD R8 (r8.py) on BINDER2's bus groups.  No bus groups -> WARN (R8 cannot be judged without the bind)."""
    import r8
    pd = Path(plan_dir) if plan_dir else None
    if groups is None and pd is not None:
        groups = next((q for q in (pd / "bus_groups.json", pd / "r8" / "bus_groups.json", pd / "bind" / "bus_groups.json")
                       if q.exists()), None)
    if groups is None:
        if pd is None:
            return dict(checked=False)
        # DIE-HBM-92-LCHK: a bind output beside the plan that adds stages to as-built 0-stage crossings makes a
        # missing bus_groups.json an ERROR (the HBM wave never ran R8; 303 torn groups passed as a WARN)
        lat = next((q for d in (pd, pd / "r8", pd / "bind") for q in (d / "bind_latency.json", d / "bind_latency.json.gz")
                    if q.exists()), None)
        if lat is not None:
            import gzip
            with (gzip.open(lat, "rt") if lat.suffix == ".gz" else open(lat)) as f:
                buses = json.load(f).get("buses", [])
            adds = [b for b in buses if b.get("delta", 0) > 0 and min(b.get("asbuilt_stages") or [0]) == 0]
            if adds:
                R.err("r8", f"R8 not checked: {lat} shows the bind adds stages to {len(adds)} as-built 0-stage crossing "
                      "buses but no bus_groups.json is beside it (pass --groups; bind.py writes it)")
                return dict(checked=False, bind_latency=str(lat), adds=len(adds))
        R.warn("r8", "R8 not checked: no as-built bus groups (BINDER2 bind.py bus_groups.json; pass --groups)")
        return dict(checked=False)
    bg = json.loads(Path(groups).read_text())
    if landing is None and pd is not None:
        hits = sorted(pd.glob(f"*/{P.name}_r8_landing.json")) + sorted(pd.glob(f"{P.name}_r8_landing.json"))
        landing = hits[0] if hits else None
    lmap = None
    try:
        r8.require_extra_applied(asbuilt, landing_extra, "check.py r8", plan_raw=P.raw)
    except ValueError as e:
        R.err("r8", str(e) + ("" if landing is not None else " (and no R8 landing table was found)"))
    if landing is None and landing_extra:
        R.err("r8", "LAND_R8_EXTRA_WITHOUT_LANDING: extra pad tables were passed but no R8 landing table was found to apply them to")
    if landing is not None:
        lmap, ljs = r8.load_landing(landing)
        if landing_extra:
            ljs, _xi = r8.overlay_extra(ljs, landing_extra)
            lmap = {m["id"]: m["landed"] for m in ljs["members"]}
        if ljs.get("bus_groups_digest") != r8.bg_digest(bg):
            R.err("r8", f"R8 landing table {landing} was made from other bus groups (digest {ljs.get('bus_groups_digest')}"
                  f" != {r8.bg_digest(bg)}): regenerate with gen.py latency --groups")
        mode = dict(replica=ljs.get("replica", "all"), bus=ljs.get("bus", "part"))
    else:
        mode = dict(replica="all", bus="part")
    # The landing table records the same options that produced its classes. Respect
    # those options here too; another plan checked in this process must not inherit them.
    old_exempt = list(r8.EXEMPT)
    old_landed = dict(r8.LANDED, rx=list(r8.LANDED["rx"]))
    try:
        if landing is not None:
            try:
                import land_r8_derive as LR8
                import math
                if ljs.get("exempt") is not None and (not isinstance(ljs["exempt"], list)
                        or not all(isinstance(x, str) for x in ljs["exempt"])):
                    raise ValueError("exempt must be a list of regex strings")
                ld = ljs.get("landed")
                if ld is not None and not isinstance(ld, dict):
                    raise ValueError("landed must be an object")
                if (ld or {}).get("rx") is not None and (not isinstance(ld["rx"], list)
                        or not all(isinstance(x, str) for x in ld["rx"])):
                    raise ValueError("landed.rx must be a list of regex strings")
                opts = LR8.options(ljs)
                if opts["replica"] not in ("all", "type") or opts["bus"] not in ("part", "leaf"):
                    raise ValueError("invalid replica or bus mode")
                if (opts["over"] not in ("keep", "collapse") or opts["window"] < 1
                        or not math.isfinite(opts["stage_cycles"]) or opts["stage_cycles"] <= 0):
                    raise ValueError("invalid landed window, stage_cycles or over_margin")
                r8.configure(opts["exempt"], opts["landed"], opts["window"], opts["stage_cycles"], opts["over"])
                mode = dict(replica=opts["replica"], bus=opts["bus"])
            except (ValueError, TypeError, re.error) as exc:
                R.err("r8", f"invalid R8 landing table options in {landing}: {exc}")
                return dict(checked=False, groups_file=str(groups), landing_file=str(landing), invalid_options=True)
        msgs, st = r8.check(bg, P.raw, lmap, strap_pads=strap_pads, **mode)
    finally:
        r8.EXEMPT[:] = old_exempt
        r8.LANDED.clear()
        r8.LANDED.update(old_landed)
    for sev, m in msgs:
        (R.err if sev == "ERROR" else R.warn)("r8", m)
    st.update(checked=True, groups_file=str(groups), landing_file=str(landing) if landing else None)
    return st


# ------------------------------------------------------------------------------------------------------- run
def check_clock_mesh(R, builds):
    """--clock-build DIRs: fail-closed mesh continuity (die_clock_mesh.mesh_via_findings); a plain G0 ERROR."""
    import die_clock_mesh as DCM
    out = []
    for b in builds or []:
        p = Path(b) / "mesh.json"
        if not p.is_file():
            R.err("clock_mesh", f"--clock-build {b}: no mesh.json")
            out.append(dict(build=str(b), continuous=False, findings=["no mesh.json"]))
            continue
        M = json.loads(p.read_text())
        f_ = DCM.mesh_via_findings(M, b)
        for m_ in f_:
            R.err("clock_mesh", f"{b}: {m_}")
        out.append(dict(build=str(b), continuous=not f_, crossings={str(g["k"]): DCM.mesh_crossings(M, g)
                                                                     for g in DCM.mesh_regions(M)},
                        emitted=M["meta"].get("mesh_vias"), routed=DCM.routed_mesh_vias(b)[0], findings=f_))
    return out


KNOWN_ERRORS_FILE = "g0c_known_errors.json"


def apply_known_errors(R, plan_dir, completeness):
    """NAMED KNOWN-ERROR LIST (COORD 10-27 18:21, S81 gunit plan event): PLANDIR/g0c_known_errors.json
    {"owner": lane, "rule": ..., "errors": [{"check": c, "msg": exact finding text}, ...]} lists G0C ERRORs that a
    reviewed plan event newly exposed and that a named owner fixes.  Under --completeness each listed ERROR is reported
    as WARN "[KNOWN-ERROR <owner>] ..." (counted in summary.known_errors), so the check stays ON for every other
    finding.  The list may only shrink: an entry that no longer matches an ERROR is itself an ERROR (remove it), and
    the list must be empty before the die freeze.  No file = no effect."""
    f = Path(plan_dir) / KNOWN_ERRORS_FILE if plan_dir else None
    if not completeness or f is None or not f.is_file():
        return None
    K = json.loads(f.read_text())
    owner = K.get("owner")
    want = {(e["check"], e["msg"]) for e in K.get("errors", [])}
    hit = set()
    for i in R.items:
        key = (i["check"], i["msg"])
        if i["level"] == "ERROR" and key in want:
            i["level"] = "WARN"
            i["msg"] = f"[KNOWN-ERROR {owner}] " + i["msg"]
            i["known_error"] = True
            hit.add(key)
    stale = sorted(want - hit)
    for c, m in stale:
        R.err("known_errors", f"{KNOWN_ERRORS_FILE}: entry no longer matches an ERROR ({c}: {m[:160]}); remove it "
                              f"(the list may only shrink)")
    if want and not owner:
        R.err("known_errors", f"{KNOWN_ERRORS_FILE}: no owner named")
    return dict(file=str(f), owner=owner, listed=len(want), matched=len(hit), stale=len(stale))


def g0c_summary(P, R):
    """per partition type: G0C findings by check; types with none are G3-eligible (as far as the plan goes)."""
    by = {tn: defaultdict(int) for tn in P.types}
    die = defaultdict(int)
    for i in R.items:
        if not i.get("g0c"):
            continue
        tgt = by.get(i.get("type"), die)
        tgt[i["check"] + (f":{i['field']}" if i.get("field") else "")] += 1
    bad = {tn: dict(c) for tn, c in by.items() if c}
    return dict(types=len(P.types), clean=len(P.types) - len(bad), die_level=dict(die),
                g3_eligible=sorted(tn for tn in P.types if tn not in bad and not die), by_type=bad)


def _file_sha(path):
    """sha256 of the plan file a report judged (None when the file is not readable, e.g. a plan loaded through a stub)"""
    import hashlib
    try:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()
    except OSError:
        return None


def find_native_reset_receipt(P, repo_root=None):
    """HEAD-DIE-R 11-16 (COORD): every G0 of a plan picks up the native reset release receipt bound to THAT plan, so no
    caller has to remember --native-reset-receipt.  Looks in <root>/results/*/native_release_receipt.json (root =
    --repo-root, else this checkout) for schema opentallas.head_native_release.v1 whose plan_sha256 equals this plan's
    digest; the receipt is then fully re-verified by head_native_release.qualify (sources, proof logs, all targets).
    No match -> None: the native release stays PENDING (unchanged default).  An explicit --native-reset-receipt wins."""
    import head_native_release as HNR
    root = Path(repo_root) if repo_root else Path(__file__).resolve().parents[2]
    want = None
    for f in sorted((root / "results").glob("*/native_release_receipt.json")):
        try:
            r = json.loads(f.read_text())
        except (OSError, ValueError):
            continue
        if not isinstance(r, dict) or r.get("schema") != "opentallas.head_native_release.v1":
            continue
        if want is None:
            want = HNR.digest(P.raw)
        if r.get("plan_sha256") == want:
            return str(f)
    return None


def _plan_geom_default():
    import plan_geom as PGEO
    return PGEO.DEFAULT_MODE


def native_cover_error(raw, band_raw, receipt_path):
    """P-RESET-RECEIPT item 8 (HEAD-PROBE-R3 11-27; BLOCKING by default since COORD 1447, opt-out OT_NATIVE_COVER_REQUIRED=0 is only an advisory): when the hd_serdes partitions of this plan differ from the event's
    base plan (--band-base), the native reset receipt must come with changed_binding_cover.json (written by rebind_nr_serdes --new-receipt) that lists every
    partition with a binding change. A translation alone needs the exact plan receipt. -> None if applicable checks pass."""
    import json as _json
    import os as _os
    if _os.environ.get("OT_NATIVE_COVER_REQUIRED") == "0" or band_raw is None:
        return None

    differing = _native_cover_differences(raw, band_raw)
    if not differing:
        return None
    if receipt_path is None:
        return "hd_serdes partitions differ from the band base (%s) and there is no native reset receipt" % ", ".join(differing[:4])
    binding_changes = _native_cover_differences(raw, band_raw, ignore_translation=True)
    if binding_changes != differing and _native_cover_exact_receipt(raw, receipt_path):
        differing = binding_changes
        if not differing:
            return None
    cover = Path(receipt_path).parent / "changed_binding_cover.json"
    if not cover.is_file():
        return "hd_serdes partitions differ from the band base (%s) but %s is missing: the receipt was not produced by the changed-binding guard" % (", ".join(differing[:4]), cover.name)
    try:
        c = _json.loads(cover.read_text())
        covered = {x.split("]")[0].split("[", 1)[1] for x in c["covered"]}
    except (ValueError, KeyError, IndexError, TypeError, AttributeError):
        return "changed_binding_cover.json is malformed"
    missing = [n for n in differing if n not in covered]
    if missing:
        return "changed_binding_cover.json does not cover differing partition(s) %s" % ", ".join(missing[:4])
    return None


def native_cover_optout_advisory(raw, band_raw):
    """OT_NATIVE_COVER_REQUIRED=0 skips the cover requirement; when the hd_serdes partitions differ that is reported as an advisory"""
    import os as _os
    if _os.environ.get("OT_NATIVE_COVER_REQUIRED") != "0" or band_raw is None:
        return None

    differing = _native_cover_differences(raw, band_raw)
    if not differing:
        return None
    return "OT_NATIVE_COVER_REQUIRED=0: hd_serdes partitions differ from the band base (%s) and the changed-binding cover is NOT required" % ", ".join(differing[:4])


def _native_cover_differences(raw, band_raw, ignore_translation=False):
    def parts(r):
        types = {n for n, t in (r.get("partition_types") or {}).items()
                 if n == "hd_serdes" or t.get("module") == "ot_s81hd_serdes"} or {"hd_serdes"}
        return {p["name"]: p for p in (r.get("partitions") or []) if p.get("type") in types}

    a, b = parts(band_raw), parts(raw)
    if ignore_translation:
        for name in a.keys() & b.keys():
            if "origin_um" in a[name] and "origin_um" in b[name]:
                a[name] = {key: value for key, value in a[name].items() if key != "origin_um"}
                b[name] = {key: value for key, value in b[name].items() if key != "origin_um"}
    return sorted(n for n in set(a) | set(b) if a.get(n) != b.get(n))


def _native_cover_exact_receipt(raw, receipt_path):
    import json
    import head_native_release as HNR

    try:
        receipt = json.loads(Path(receipt_path).read_text())
    except (OSError, ValueError):
        return False
    return (isinstance(receipt, dict) and receipt.get("schema") == "opentallas.head_native_release.v1"
            and receipt.get("plan_sha256") == HNR.digest(raw))


def run(raw, png=None, plan_dir=None, groups=None, landing=None, evidence=None, core_conns=None, completeness=False,
        clock_builds=None, core_macros=None, strict_core_pg=False, plan_geom=None, native_reset_receipt=None,
        seam_hop="warn", core_shape_index=None, m8_grant_lock=None, m8_grant_guide=None, full_cut="verdict", tap_sink_cap="warn",
        street_rule="off", r8_strap_pads=False, landing_extra=(), asbuilt=None, timing_audit="warn", repo_root=None, tap_sinks=(), routed_reach=None, band_base=None,
        pre=None, start_stages=None, die_ctree=None, abut_rule="warn"):
    R = Report(completeness)
    io_src = "plan" if raw.get("die", {}).get("io") else None
    sc = Path(plan_dir) / "die_io.json" if plan_dir else None
    if io_src is None and sc is not None and sc.exists():
        # PLAN-TOOL5: die IO sidecar (die_io.py plan --out PLANDIR/die_io.json) when the plan has no die.io: it survives
        # the die generators' regeneration; a die.io list in the plan always wins
        raw = dict(raw, die=dict(raw["die"], io=json.loads(sc.read_text())))
        io_src = str(sc)
    errs = S.validate(raw)
    for e in errs:
        R.err("schema", e)
    if errs:
        return R, dict()
    # Plan-relative declarations (core pins_file for the reset wavefront) resolve against the plan's own directory.
    P = S.Plan(raw, Path(plan_dir) / "die_plan.json" if plan_dir else None)
    if native_reset_receipt is None:
        native_reset_receipt = find_native_reset_receipt(P, repo_root)
    _ce = native_cover_error(raw, band_base, native_reset_receipt)
    if _ce:
        R.err("native_reset_cover", _ce)
    _ca = native_cover_optout_advisory(raw, band_base)
    if _ca:
        R.warn("native_reset_cover", _ca)
    if native_reset_receipt is not None:
        P._native_reset_release_receipt = native_reset_receipt
        summ_receipt = str(native_reset_receipt)
    else:
        summ_receipt = None
    summ = dict(die=P.name, partitions=len(P.parts), types=len(P.types), ports=len(P.ports), lanes=len(P.lanes),
                bits=sum(p["width"] for p in P.ports.values()))
    if summ_receipt:
        summ["native_reset_receipt"] = summ_receipt
    if any(t.get("infra_ports") for t in P.types.values()):
        import infra_rtl as IR
        try:
            IR.die_lines(P)
        except (ValueError, KeyError, TypeError) as ex:
            R.err("infrastructure", str(ex))
    summ["types"] = check_types(P, R)
    summ["core_pg"] = check_core_pg(P, R, plan_dir, strict=strict_core_pg)
    summ["taps_cores"] = check_taps_cores(P, R, plan_dir, evidence)
    summ["core_faces"] = check_core_faces(P, R, plan_dir, core_conns)
    _views = _pin_views(P, plan_dir)
    summ["core_pin_form"] = check_core_pin_forms(P, R, plan_dir, _views)
    summ["island_ft_rows"] = check_island_ft_rows(P, R, plan_dir, _views)
    summ["complete"] = check_completeness(P, R, summ["taps_cores"].get("no_cells", ()), plan_dir=plan_dir,
                                          side=load_core_conns(plan_dir, core_conns))
    # R-REACH (RULEBOOK 11-13, reach_rules.py): START fan fanout / reach, macro barriers, bus windows, forwarded
    # clock sources.  WARNING under check "r_reach" by default (budgets.r_reach "error" opts in to ERROR, "off" skips);
    # fix = reach_rules.py fix
    import reach_rules as RRL
    summ["r_reach"] = RRL.check_plan(P, R)
    # STRIP-BODY (FAM-S81-SLICE-R4 11-21, strip_body.py): every type that declares strip_body resolves (WARN only)
    import strip_body as SBY
    summ["strip_body"] = SBY.check_plan(P, R)
    # ROUTED-REACH (KV-PV-RIDER 11-18, FABLE-PD-KV-2200 #1): internal_stations hops measured ROUND the hard cores whose
    # LEF OBS reaches the partition signal ceiling (routed_reach.py); WARN by default, --routed-reach / budgets.routed_reach
    # "error" makes a hop over the reach an ERROR, "off" skips
    import routed_reach as RRCH
    summ["routed_reach"] = RRCH.check_plan(P, R, mode=routed_reach, root=repo_root)
    summ["g0c"] = g0c_summary(P, R)
    summ["geometry"] = check_geometry(P, R)
    summ["kit_fit"] = check_kit_core_fit(P, R)          # KITFIT-1116: boxes at the kit's real offsets, every type
    import landing_band_core as LBC                     # FLOW-FLEET-R1 11-22 lever 7: landing band x core/macro footprint = ERROR
    summ["landing_band_core"] = LBC.check(P, R, base=band_base)   # COORD 11-22: ERROR new/larger vs --band-base, WARN inherited
    import band_capacity as BCAP                        # HEAD-PLAN-R4 11-17: landing band fill (PLANDIR/band_fill/*.json)
    summ["band_capacity"] = BCAP.check(P, R, plan_dir)  # WARN fill > 0.7, ERROR > 1.0; silent when unmeasured
    summ["clock_entry_macro"] = check_clock_entry_macro(P, R, plan_dir, core_macros)
    summ["merged_clock_view"] = check_merged_clock_view(P, R)
    import landing_islands as LI
    li_errs = LI.check(raw)
    for e in li_errs:
        R.err("landing_islands", e)
    for e in LI.check_die_islands(raw):
        R.err("die_islands", e)
        li_errs.append(e)
    summ["landing_islands"] = dict(islands=sum(len(t.get("landing_islands") or []) for t in raw["partition_types"].values()),
                                   errors=len(li_errs))
    fp = check_abutment(P, R)
    summ["worst_faces"] = check_faces(P, R, fp)
    geo = {lid: lane_geometry(P, lid) for lid in P.lanes}
    summ["m89_signals"] = check_m89_signals(P, R)
    summ["worst_hops"] = check_hops(P, R, geo)
    if timing_audit != "off":
        # PLAN-READERS-1 (FABLE-METHOD levers 1 + 8): reach priced in ps + measured core clock depth vs the type budget
        import plan_timing_audit as PTA
        summ["timing_audit"] = PTA.g0(P, R, root=repo_root, mode=timing_audit, geo=geo)
    summ["ft_s0_window"] = check_ft_s0_window(P, R)
    summ["ft_channel_tracks"] = check_ft_channel_tracks(P, R)
    summ["xtap_latency"] = check_xtap_latency(P, R)
    if tap_sink_cap != "off":
        summ["tap_sink_cap"] = check_tap_sink_cap(P, R, severity=tap_sink_cap)
    if tap_sinks:
        summ["tap_sink_measured"] = check_tap_sink_measured(P, R, tap_sinks)
    summ["cuts"] = check_cuts(P, R, geo, full_cut)
    summ["latency"] = check_latency(P, R)
    summ["r8"] = check_r8(P, R, plan_dir, groups, landing, strap_pads=r8_strap_pads, landing_extra=landing_extra, asbuilt=asbuilt)
    rp = check_registered_pins(P, R, plan_dir, repo_root)
    if rp:
        summ["registered_pins"] = rp
    import landing_contract as LC
    cland = LC.check(P)
    if P.clock.get("landing_network"):
        summ["clock_landings"] = {k: v for k, v in cland.items() if k != "errors"}
        for err in cland["errors"]:
            R.err("clock_landings", err)
    check_clock_reset(P, R)
    summ["station_core"] = check_station_core(P, R)
    summ["clock_branch_buffers"] = check_clock_branch_buffers(P, R)
    summ["reset"] = check_reset(P, R)
    import pin_sites as PS          # HEAD-96 11-13: two different interior pins on one site = GRT-0080 at route
    _pe, _pw = PS.check(P)
    for e in _pe:
        R.err("pin_sites", e)
    for w in _pw:
        R.warn("pin_sites", w)
    summ["pin_sites"] = dict(duplicates=len(_pe), not_computable=len(_pw))
    import collector_reach as CRH      # SEAM-HOP-1: the bind's reverse-collector reach rule, plan-only (ERROR)
    summ["collector_reach"] = CRH.check_collector_reach(P, R)
    summ["seams"] = check_seams(P, R)
    summ["die_io"] = check_die_io(P, R)
    # PLAN-TOOL5 cross-die G0C rules (COORD DIE-PLAN VISUAL REVIEW 10-23 (a)-(e))
    import die_io
    import xdie
    summ["die_io"]["plan"] = die_io.check(P, R)
    summ["die_io"]["pg_domains"] = die_io.check_pg_domains(P, R)
    summ["die_io"]["source"] = io_src
    summ["cut_lines"] = xdie.check_cut_lines(P, R, geo)
    summ["reach"] = xdie.check_reach(P, R, geo)
    if seam_hop != "off":
        import seam_hop as SH      # SEAM-HOP-1: advisory WARN only, never an ERROR
        summ["seam_hops"] = SH.check_seam_hops(P, R, geo)
    summ["face_tracks"] = xdie.check_face_tracks(P, R, fp)
    summ["ft_budget"] = xdie.check_ft_budget(P, R, fp)
    _st = []
    summ["streets"] = check_streets(P, R, plan_dir, clock_builds, geo, keep=_st)
    if plan_geom:
        # OWNER 12.23 (A): the same AUTO-GEOM rules at the same limits on the plan-fixed geometry (plan_geom.py)
        import plan_geom as PGEO
        summ["plan_geom"] = PGEO.check(P, R, mode=plan_geom)
    summ["g0c"] = g0c_summary(P, R)
    summ["xdie_counts"] = {c: sum(1 for i in R.items if i["check"] == c and i.get("g0c")) for c in G0C_CHECKS}
    import census_cov
    try:
        summ["census"] = census_cov.coverage(P, plan_dir or ".", R)
    except OSError as ex:       # G0-MISSING-INPUT-1216 (KV-HUBC: census_rows_v32.tsv.gz, plan placed outside its tree): an ERROR, not a crash
        what = ("not found" if isinstance(ex, FileNotFoundError) else "not readable" if isinstance(ex, PermissionError)
                else "corrupt or unreadable")
        R.err("census", f"census input {what}: {getattr(ex, 'filename', None) or ex} ({type(ex).__name__}: {str(ex)[:120]}; census rows "
              f"/ map paths are relative to the plan dir {plan_dir}: a plan placed outside its tree cannot be judged; run G0 on the plan "
              f"in its tree); later census[] entries not checked")
        summ["census"] = dict(declared=True, missing_input=str(getattr(ex, "filename", None) or ex))
    if clock_builds:
        summ["clock_mesh"] = check_clock_mesh(R, clock_builds)
    # C-START-TAP-PORT-MISSING (P-FALSE-GREEN, COORD safety fix): every START stage tap port must exist on the die clock; BLOCKING
    import start_tap_ports as STP
    summ["start_tap_ports"] = STP.check(raw, R, plan_dir=plan_dir, start_stages=start_stages, die_ctree=die_ctree)
    if street_rule != "off" and plan_dir:
        # STREET-RULE-1 (COORD 11-12, opt-in): hard cores inside a type abut or face a street sized by the pins facing it
        # R-STREET (RULES-STREET-1 11-13): + type pin-face streets (face_street) and station alleys (station_alley)
        import street_rule as SRULE
        summ["street_gap"] = SRULE.g0_check(raw, R, Path(plan_dir), street_rule)
    if abut_rule != "off" and plan_dir:
        # core-abutment report (COL-ABUT 12-05, report only): hard cores closer than a channel
        import abut_g0
        summ["abut_pairs"] = abut_g0.g0_check(raw, R, Path(plan_dir), repo=repo_root)
    if core_shape_index:
        # CORE-SHAPE-GATE-1 (OWNER 11-11 CORE-SHAPE FREEZE, opt-in): outline of a signed RTL identity never changes silently
        import core_shape
        summ["core_shape"] = core_shape.check_core_shape(raw, R, core_shape_index)
    if m8_grant_lock:
        # LAYER-BUDGET-1 lock: a die event may not put die M8 (PG, reserve, die route) on a signed type's granted track
        import m8_grant
        summ["m8_grant_lock"] = m8_grant.check_lock(P, R, m8_grant_lock, m8_grant_guide)
    summ["known_errors"] = apply_known_errors(R, plan_dir, completeness)
    if png:
        import render
        render.render(P, geo, R, png, pre=pre)      # R6-RENDER-LEGEND-STREET: title = G0 counts + PRE/static class counts
        summ["png"] = str(png)
        # ROOT-MERGE-82 (COORD 18:52): the street map renders after the G1 render, so a render failure (e.g. no
        # matplotlib) surfaces from the existing die_plan.png render first, as before the street rule
        import streets as ST
        A_, ko_ = _st[0]
        ST.render(A_, ko_, Path(png).with_name("streets.png"), float(P.W), float(P.H), P.name)
        summ["streets_png"] = str(Path(png).with_name("streets.png"))
    return R, summ


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--out")
    ap.add_argument("--png", action="store_true")
    ap.add_argument("--pre", help="plan_gate_pre --json record or log for the render title (PRE / static class FAIL counts)")
    ap.add_argument("--strict", action="store_true", help="WARN counts as failure")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--groups", help="R8: BINDER2 bus_groups.json (default PLANDIR/bind/bus_groups.json)")
    ap.add_argument("--landing", help="R8: <die>_r8_landing.json (default PLANDIR/*/<die>_r8_landing.json)")
    ap.add_argument("--landing-extra", action="append", default=[], help="R8: owner pad table (asbuilt.land_r8_extra), authoritative per id")
    ap.add_argument("--asbuilt", help="R8: as-built json (default: the plan's own asbuilt section; NONE = none); every land_r8_extra it lists must be passed with --landing-extra")
    ap.add_argument("--r8-strap-pads", action="store_true",
                    help="R8: check static-count pad banks when the actual asbuilt manifest enables "
                         "land_r8_strap_pads; default off. Does not waive bank-capacity checks.")
    ap.add_argument("--cells-evidence", action="append", default=[],
                    help="cells.py evidence file (type / partition / module cell table or Yosys stat); repeatable; "
                         "PLANDIR cells_est.json, plan_notes.json, l1_cores_v3*.json, cells_evidence.json are read too")
    ap.add_argument("--completeness", action="store_true",
                    help="G0C: plan-completeness + hard-core rules are ERRORs (default: WARN '[G0C]'); per-type "
                         "summary in summary.g0c (types with 0 findings = G3-eligible)")
    ap.add_argument("--core-conns", help="hard-core connectivity sidecar (default PLANDIR/core_conns.json)")
    ap.add_argument("--core-macros", help="hard-core macro sidecar for clock_entry_macro (default PLANDIR/core_macros.json)")
    ap.add_argument("--start-stages", help="start_stages.json[.gz] (ot_start_stages/1): START stage tap ports required on the die clock (env OT_START_STAGES; "
                    "else the plan start_tree provider nodes, PLANDIR/start_stages.json*, one ../provider_*/start_stages.json*)")
    ap.add_argument("--die-ctree", help="die clock Verilog (first module header = its ports) the START tap ports are checked against (env OT_DIE_CTREE; "
                    "else PLANDIR/ctree.v, die_ctree.v, ../die_clock/ctree.v); missing port = ERROR [start_tap_ports], none resolvable = WARN")
    ap.add_argument("--clock-build", action="append", default=[],
                    help="die clock mesh build dir (die_clock_mesh build/combo); repeatable: ERROR unless the mesh is one "
                         "connected net (VIA89 at every strap crossing, emitted + routed DB)")
    ap.add_argument("--plan-geom", choices=("enforce", "report", "off"), default=None,
                    help="G0C plan-time AUTO-GEOM estimate (plan_geom.py, OWNER 12.23 (A)): enforce = ERROR, "
                         "report = WARN [G0C-GEOM], off = skip; default plan_geom.DEFAULT_MODE under --completeness")
    ap.add_argument("--strict-core-pg", action="store_true",
                    help="core_pg: a type placing hard-core macros without core_pg_connect, or a macro LEF with no "
                         "connectable PG geometry, is an ERROR (default WARN until the dies regenerate their kits)")
    ap.add_argument("--seam-hop", choices=("warn", "off"), default="warn",
                    help="SEAM-HOP-1 advisory (seam_hop.py): WARN per seam hop (last station -> first station of the next "
                         "partition) over the 405-um signal reach; never an ERROR, ignored by --strict")
    ap.add_argument("--tap-sink-cap", choices=("warn", "error", "off"), default="warn",
                    help="XTAP-SWEEP-1: a tap whose PLAN sink count exceeds gen_phys._tap_cap: WARN (default until validated "
                         "against built tap loads), ERROR (COORD ruling), off")
    ap.add_argument("--tap-sinks", action="append", default=[], metavar="TYPE=FILE",
                    help="KV-D23-PC: ERROR when a tap of TYPE holds more than clock.tap_max_sinks of the MEASURED sinks in FILE "
                         "(OpenROAD sink dump `root x y master inst`, clk/clk_t<i> roots, or a taps.py bins JSON) under the kit's "
                         "nearest + cap split (taps.assign, reach clock.tap_radius_um); repeatable, opt-in")
    ap.add_argument("--full-cut", choices=("verdict", "band"), default="verdict",
                    help="full-line cut over cut_ratio_max: verdict (default) = ERROR; band = GRT-CALIB-1 die-band WARN "
                         "[cuts_full_band], advisory, ignored by --strict (partition-segment cuts stay ERRORs)")
    ap.add_argument("--native-reset-receipt", help="explicit measured native conditional reset receipt; no core-cycle deadline or CDC waiver")
    ap.add_argument("--abut-rule", choices=("warn", "off"), default="warn",
                    help="core-abutment report (abut_g0.py): WARN per type and pair class; report only, never an ERROR, "
                         "ignored by --strict")
    ap.add_argument("--core-shape-index", help="CORE-SHAPE-GATE-1: cached signed-shape index (core_shape.py build-index); a hard core whose "
                    "outline matches no signed shape of its module and has no core_shape_exceptions entry is an ERROR "
                    "[core_shape_change] (default: check off)")
    ap.add_argument("--m8-grant-lock", help="LAYER-BUDGET-1: dir (or file) of SIGNED types' m8_grant.json; ERROR "
                    "[m8_grant_lock] when this plan's die M8 lands on a granted type track (default: check off)")
    ap.add_argument("--m8-grant-guide", help="die route write_guides file for --m8-grant-lock (die clock/reset/top)")
    ap.add_argument("--street-rule", choices=("warn", "error", "off"), default="off",
                    help="STREET-RULE-1 street-or-abut rule per type (street_rule.py): two hard cores (or a core and the "
                         "outline) abut or leave a street >= max(43.2, facing pins x 0.048 / (3 x 0.6)) um; warn = WARN, "
                         "error = street/wall/outline_street are ERRORs; default off (reads every core pin table).  "
                         "R-STREET (RULEBOOK-1113): the same check also raises face_street (a macro behind the type's own "
                         "pin face keeps max(43.2, shadowed pins / (37.5 x open ends)) um, cap 129.6) and station_alley "
                         "(>= 16 station bits in a macro slot < 43.2 um); street_rule.py legalize is the auto-fix")
    ap.add_argument("--timing-audit", choices=("warn", "error", "off"), default="warn",
                    help="PLAN TIMING AUDIT (plan_timing_audit.py): lane hops priced in ps against period - setup - 150, and the "
                         "MEASURED core clock depth / boundary arcs against the type clock budget; warn = WARN per failing type, "
                         "error = ERROR (UNMEASURED cores never fail; reported with the LIB fallback depth); default warn (COORD 11-15; flip to error per die after its next plan event)")
    ap.add_argument("--routed-reach", choices=("warn", "error", "off"), default=None,
                    help="ROUTED-REACH (routed_reach.py): internal_stations hops routed round the hard cores whose LEF OBS "
                         "reaches the partition signal ceiling; a hop over the reach is a WARN (default, or budgets."
                         "routed_reach), error = ERROR, off = skipped")
    ap.add_argument("--band-base", help="landing_band_core: base plan of record of this event; its overlaps are inherited (WARN), new / "
                    "larger ones ERROR; without it every overlap is a WARN (publish_gate passes the die's live plan)")
    ap.add_argument("--repo-root", help="checkout holding the core views (default: this checkout)")
    a = ap.parse_args(argv)
    raw = S.load(a.plan)
    out = Path(a.out) if a.out else Path(a.plan).resolve().parent
    out.mkdir(parents=True, exist_ok=True)
    return _main_run(a, raw, out)


def _missing_input_verdict(a, out, ex):
    # G0-MISSING-INPUT-1216 (KV-HUBC 12-16: a plan placed outside its source tree crashed G0 on a missing plan-relative input with
    # no verdict): any input G0 cannot open is a FAIL verdict with the path, written to g0_report.json like every verdict
    miss = str(getattr(ex, "filename", None) or ex)
    msg = (f"input not found: {miss} ({type(ex).__name__}: {str(ex)[:160]}); plan-relative inputs resolve against the plan dir "
           f"{Path(a.plan).resolve().parent}: a plan placed outside its tree cannot be judged")
    rep = dict(schema="opentallas.die_plan.g0.v1", plan=str(Path(a.plan).resolve()), plan_sha256=_file_sha(a.plan),
               verdict="FAIL", pending_view=0, mode="G0C" if a.completeness else "G0", errors=1, warnings=0,
               summary={"missing_input": miss}, findings=[dict(level="ERROR", check="input_missing", msg=msg)])
    (out / "g0_report.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(f"ERROR [input_missing] {msg}")
    print(f"{rep['mode']} FAIL: 1 errors (missing input {miss}); report {out / 'g0_report.json'}")
    return 1


def _main_run(a, raw, out):
    try:
        R, summ = _run_main(a, raw, out)
    except OSError as ex:         # only input reading is guarded: report writing / printing errors are not "missing input"
        return _missing_input_verdict(a, out, ex)
    return _verdict(a, out, R, summ)


def _run_main(a, raw, out):
    return run(raw, png=(out / "die_plan.png") if a.png else None, plan_dir=Path(a.plan).resolve().parent, pre=a.pre,
                  groups=a.groups, landing=a.landing, r8_strap_pads=a.r8_strap_pads, landing_extra=a.landing_extra, asbuilt=a.asbuilt,
                  evidence=a.cells_evidence, core_conns=a.core_conns,
                  completeness=a.completeness, clock_builds=a.clock_build,
                  core_macros=a.core_macros, strict_core_pg=a.strict_core_pg, native_reset_receipt=a.native_reset_receipt, seam_hop=a.seam_hop, tap_sink_cap=a.tap_sink_cap, tap_sinks=a.tap_sinks, core_shape_index=a.core_shape_index,
                  m8_grant_lock=a.m8_grant_lock, m8_grant_guide=a.m8_grant_guide,
                  full_cut=a.full_cut, street_rule=a.street_rule, timing_audit=a.timing_audit, repo_root=a.repo_root, routed_reach=a.routed_reach,
                  abut_rule=a.abut_rule,
                  plan_geom=(a.plan_geom or _plan_geom_default()) if a.completeness else None,
                  band_base=S.load(a.band_base) if a.band_base else None, start_stages=a.start_stages, die_ctree=a.die_ctree)


def _verdict(a, out, R, summ):
    ne = len(R.errors())
    npv = len(R.pendings())
    nw = len(R.items) - ne - npv
    n_adv = sum(1 for i in R.items if i["check"] in ("seam_hop", "cuts_full_band", "abut_pairs")
                or (i["check"] == "landing_band_core" and i["level"] == "WARN"))   # inherited band overlaps never fail --strict   # advisory: not a --strict failure
    ok = ne == 0 and not (a.strict and nw - n_adv)
    verdict = ("PENDING-VIEW" if npv else "PASS") if ok else "FAIL"   # PENDING-VIEW is never PASS
    rep = dict(schema="opentallas.die_plan.g0.v1", plan=str(Path(a.plan).resolve()),
               plan_sha256=_file_sha(a.plan),     # P-FALSE-GREEN-1126: the plan file this verdict judged
               verdict=verdict, pending_view=npv,
               mode="G0C" if a.completeness else "G0",
               errors=ne, warnings=nw, summary=summ, findings=R.items)
    (out / "g0_report.json").write_text(json.dumps(rep, indent=1) + "\n")
    if not a.quiet:
        for i in R.items[:200]:
            print(f"{i['level']:5s} [{i['check']}] {i['msg']}")
        if len(R.items) > 200:
            print(f"... {len(R.items) - 200} more in g0_report.json")
    c = summ.get("cuts", {})
    ty = summ.get("types", {})
    g = summ.get("g0c", {})
    print(f"G0C per type: {g.get('clean')}/{g.get('types')} types clean (G3-eligible: {len(g.get('g3_eligible', []))}); "
          f"die-level {g.get('die_level')}; {'ERRORs' if a.completeness else 'reported as WARN (run --completeness)'}")
    print(f"{rep['mode']} {rep['verdict']}: {ne} errors, {npv} pending-view, {nw} warnings; {ty.get('types')} types / {ty.get('partitions')} "
          f"partitions ({ty.get('near_duplicate_types')} in near-duplicate groups); worst cut {c.get('worst_full')}, worst partition "
          f"segment {c.get('worst_partition_segment')}; report {out / 'g0_report.json'}")
    return (3 if npv else 0) if ok else 1


if __name__ == "__main__":
    sys.exit(main())
