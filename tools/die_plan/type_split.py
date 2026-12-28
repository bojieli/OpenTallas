#!/usr/bin/env python3
"""type_split: plan-level N-way partition-type SPLIT along one axis (KV-SPLIT-1 11-13, owner rule R-CAP-3).

    python3 -I tools/die_plan/type_split.py split   SPEC.json --out DIR      the split plan event (files below)
    python3 -I tools/die_plan/type_split.py census  SPEC.json --bind BIND_OUT --out J
                                                    crossing bits of a base bind that the split cuts (sizes the cut lanes)

SPEC (JSON, paths relative to the repo root unless absolute):
  plan, sidecar, asbuilt              the base plan, its clock_landing_table sidecar and the as-built manifest
  plan_cells                          optional: the manifest's plan_cells table (default asbuilt.plan_cells)
  plan_dir                            optional: the plan dir the plan's relative paths (pins_file, census) resolve
                                      against (default: the plan file's dir; set it when the plan sits outside it)
  census_base                         optional: dir of the plan's census map / rows paths (default: plan_dir)
  core_moves {type: {inst: [x, y]}}   hard cores MOVED (no re-shape) before the split; station_moves {type: {slot:
                                      {reg: [dx, dy]}}} moves ft stations out of a moved box (see Event._core_moves)
  event                               tag written into notes / port ids
  family                              type names; every member takes the SAME cut (R-CAP-3.4); a member's type is
                                      split for all of its partitions
  axis "x" | "y", cuts_um [..]        cut lines in the TYPE frame (R0), sorted; every cut on spec.lattice_um (default:
                                      the plan grid, 8.64 um: piece outlines and origins stay on the partition lattice)
  parts [{suffix}, ..]                one per piece, low coordinate first; suffix "" keeps the type / partition names
  parts_by_type / keep_by_type        per-type overrides of parts / keep (the keep piece holds the collector up link)
  keep                                index of the piece that keeps the names, the region origin and the START pins
                                      (the other pieces become count-aligned RELAY partitions of the same region).
                                      The collector up link stays in the piece that holds the up pins (normally the
                                      keep piece; the other pieces are collector children towards it).  With relay
                                      pieces on both sides of the keep piece each side gets its own START tx pin.
  contents {type: [[regex, piece]..]} content -> piece (fullmatch on inst, first rule wins); a content that is a member
                                      of a hard core (hard_core note "<x>: a + b + ...;") follows the core geometry
  dead_input_pieces {type: {module: piece}}   assign typed dead-input proofs to the piece containing their module
  cut_lanes {type: [{from, to, stem, width}]}   generic leaf/forward cut lanes (census sizes them); legs and ft slots
                                      that cross a cut get their own cut buses automatically
  lane_reference                      optional: the split lane reference frozen from the BASE bind
                                      (split_lane_reference_export.py).  The split publishes it next to the plan with
                                      part_groups = {base partition: its pieces} and names it in the as-built manifest
                                      (split_lane_reference), so the split bind first puts every old lane's as-built
                                      payload back (through the cut lanes) before its greedy packing: an old lane whose
                                      sources moved to another piece keeps its bits (native stations need one lane per
                                      OUT bus) and the census-sized cut lanes are not overfilled
  clip_windows                        a window on a face parallel to the axis that straddles a cut is clipped to
                                      the piece holding most of it (clip_margin_um 4.32 off the cut, at most
                                      clip_max_pins_per_um 8; both port ends share the window; strip_body.py)
  fold_legs                           drop one internal station next to the cut where both hops stay <= reach
                                      (the cut boundary flop pair replaces it: +1 cycle instead of +2)
  cut_pins_per_um, cut_face_margin_um  cut-face pin budget (default 8.0, 90 % of it is spent) and the keep-out of the cut
                                      windows from the two ends of the cut face (default 8.64 um)
  cut_window_pref {type: [[regex, along_um]..]}   window centre of a cut route ("<frm>><to>:<stem>") or of an internal
                                      station leg ("<a>><b>:<oname>") along the cut face
  landing_recompose                   HEAD region-monitor types: required; the landing rows of the existing buses follow
                                      their bus, the cut-bus rows / relay pins / root node are written by the landing compose
  net_drivers {type: {net: "inst.port"}}   gen-mode types (contents talk only through type `nets`): the driving leaf
                                      port of every net whose two leaf ports fall in different pieces.  The net becomes
                                      a cut bus pair (driver bind -> bus:o_<net>, load bind -> bus:i_<net>) + port + lane
  net_kinds {type: {net: kind}}       bus kind of a cut net (default "data")
  content_params {type: {inst: {param: value | null}}}   parameter delta of a content applied with the split (null
                                      removes): the cut boundary flop pair replaces native stages of the content, so the
                                      cut costs no cycle.  native_stage_groups params follow the content row
  native_stage_drop {type: [regex]}   native_stage_groups rows (fullmatch on the prefix) that no longer exist after
                                      content_params (the stages the boundary pair replaced)
  align_groups {name: {..}}           BIND-EQDEPTH: equal-depth groups written to plan latency.align_groups (align_groups.py
                                      form: type, sources / sinks "<inst>.<port>[hi:lo]", max_total, max_total_with);
                                      the bind refuses any group whose bits carry different stage counts
  drop_clock_keys [key, ..]           clock keys derived from the whole type (HEAD START / status / reset-tree keys:
                                      landing_reader_start, landing_writer_start, landing_status_anchors,
                                      landing_status_input_stages, reset_tree_anchor) dropped for re-derivation per piece
  drop_type_keys [key, ..]            the same for type keys; only reset_start_raw_exports (head_reset_exports.py)

What moves (every element is decided by geometry or by the spec; anything else fails closed):
  buses              the piece of every port window of the bus (all instances agree); faces normal to the axis go to
                     the outer pieces
  hard cores         their extent (a core across a cut is an error)
  contents           spec rules / core membership; physical_parts must lie inside the piece
  nets               a net whose leaf ports sit in one piece stays a net of that piece; a two-leaf net across pieces
                     becomes a cut route (spec net_drivers); sources go to every piece
  native stage groups  (landing_contract.native_stage_groups) rows follow their content (the longest content instance
                     their prefix starts with), rect shifted; a piece with several such contents gets the v2 form
  ft slots           whole slot when its stations lie in one piece, else one slot per piece: the next piece gets a new
                     in-face station at the cut (+1 cycle per cut) and every lane through the slot a new port
  internal stations  one leg per piece; each cut adds a bus pair (o_<stem>_p -> i_<stem>_p) + lane, fixed_cycles moved
                     with the stations (native_istations rule: fixed = source + receiver stations)
  plan cells         per piece; a cell / bus driver whose inputs sit in another piece gets a cut bus; ot_dp_efault is
                     split per piece and the non-keep pieces' faults are ORed into the keep piece's fault bus
  clock              R4 edge grid per piece (tap_edge_y_um kept on the outer edges), added taps by position (renamed
                     clk_t<n>), core taps, sink sites, edge clocks / landing pins / bands by bus, collector pins
  reset              tap (kept when inside, else the piece centre), local taps by position, in_sites
  count straps       strap_ca_k_<bus> by bus, others on every piece (re-derived by count_align_bind.strap_ties)
  partitions         piece origins by orientation; the new partitions follow their base partition
  sidecar            ONE landing region per base partition (all pieces), rows renamed, collector parts/edges/types,
                     count_aligned relay roles (one origin per region) and K of the relay pieces' crossings
  as-built map       map.parts of the type's contents -> their piece
Fail-closed: a straddling element, an unassigned content, a crossing form the code does not handle, a cut-face window
that does not fit, a lane whose latency changes without being touched.
"""
import argparse
import copy
import hashlib
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

EPS = 1e-6
G = 0.432            # cut-face window grid (precedent hg_split windows_for)
BANK_SPLIT_GRID_UM = 4.32
OPP = {"N": "S", "S": "N", "E": "W", "W": "E"}
LAND_PIN = re.compile(r"^(fclk_in|fclk_out|cland_fstart_in|cland_fstart_out)_(.*)$")
COLL_PIN = re.compile(r"^(cland_up_ready|cland_up_fault|fclk_out_cland_up|cland_dn_ready_(\d+)|cland_dn_fault_(\d+)|"
                      r"fclk_in_cland_dn_(\d+))$")
START_PINS = ("cland_tstart_in", "cland_tstart_out", "cland_raw_reset_out")
# HEAD region-monitor landing (FABLE-FIX-HEAD-LEP0N-R7): per-bus collector / raw reset START sideband pins
HEAD_BUS_PIN = re.compile(r"^(cland_dn_ready|cland_dn_fault|cland_up_ready|cland_up_fault|rst_start_raw)_(.+)$")
PIN_MARGIN = 2.16    # landing pin keep-in from a piece edge along the cut axis
PIN_STEP = 0.96      # landing pin nudge step (two 0.48 tracks)
# clock keys copied to every piece unchanged (HEAD gen-mode types, FABLE-FIX-HEAD-LEP0N-R6 11-21): budget / form scalars
# and the tap_group instance regexes (a pattern that names no instance of a piece groups nothing there)
CLOCK_COPY_KEYS = {"insertion_basis", "insertion_ff_ps", "landing_export_form", "tap_grt_pre", "tap_model",
                   "tap_passthrough", "tap_group", "tap_pair_affinity", "tap_reset_split",
                   "landing_ring_lite", "landing_ring_narrow"}   # RING-LITE-1 type flags: copied to both pieces


def carried_fixed(f0, old, new):
    """lane fixed_cycles after a split moves its station rows old -> new: f0 - old + new, but a carried short base lane
    (f0 < old) never falls below its new station rows (FLOW-STRIPBODY-R2 11-22)"""
    f = int(f0) - int(old) + int(new)
    return max(int(new), f) if int(f0) < int(old) else f


class SplitError(ValueError):
    pass


def port_face(ev, pr):
    """die-frame face of a port at its src end.  HEAD gen-mode ports carry no face / window (both ends take their type's
    bus geometry): resolve it the way the pin generator does (schema.Plan), without publishing it on the port."""
    if pr.get("face"):
        return pr["face"]
    import schema
    if not hasattr(ev, "_native_port_geometry"):
        ev._native_port_geometry = schema.Plan(copy.deepcopy(ev.raw), ev.plan_path)
    f = ev._native_port_geometry.ports[pr["id"]].get("face")
    if f is None:
        raise SplitError(f"port {pr['id']} has no face")
    return f


def rnd(v, n=6):
    return round(float(v) + 0.0, n)


def jdump(o, path):
    txt = json.dumps(o, indent=1) + "\n"
    p = Path(path)
    if p.exists() or p.is_symlink():
        p.unlink()                  # never write through a hard link of a cp -al tree
    p.write_text(txt)
    return hashlib.md5(txt.encode()).hexdigest()


def rpath(p):
    p = Path(p)
    return p if p.is_absolute() else ROOT / p


# ---------------------------------------------------------------------------------------------------------------- geometry
class Cut:
    """the cut lines of one family: pieces along `axis` (0 = x, 1 = y) of a type of extent L."""

    def __init__(self, axis, cuts, L):
        self.ax = {"x": 0, "y": 1}[axis]
        self.cuts = [float(c) for c in cuts]
        if self.cuts != sorted(self.cuts) or not all(EPS < c < L - EPS for c in self.cuts):
            raise SplitError(f"cuts {cuts} must be sorted and inside (0, {L})")
        self.L = float(L)
        self.bounds = [0.0] + self.cuts + [self.L]
        self.n = len(self.cuts) + 1

    def lo(self, i):
        return self.bounds[i]

    def hi(self, i):
        return self.bounds[i + 1]

    def ext(self, i):
        return rnd(self.hi(i) - self.lo(i))

    def piece(self, a, b=None, what=""):
        """piece of the interval [a, b] along the axis; straddling a cut is an error"""
        b = a if b is None else b
        a, b = min(a, b), max(a, b)
        for i in range(self.n):
            if a >= self.lo(i) - EPS and b <= self.hi(i) + EPS:
                # an interval that only touches a cut line belongs to the piece holding its interior
                if b - a > EPS or (i == self.n - 1 or a < self.hi(i) - EPS) or i == 0:
                    return i
        raise SplitError(f"{what} [{a:.3f}, {b:.3f}] straddles a cut {self.cuts}")

    def ppiece(self, xy, what=""):
        return self.piece(float(xy[self.ax]), what=what)

    def sh(self, xy, i):
        o = list(xy)
        o[self.ax] = rnd(float(xy[self.ax]) - self.lo(i))
        return o

    def unsh(self, xy, i):
        """piece-frame point -> type frame"""
        o = list(xy)
        o[self.ax] = rnd(float(xy[self.ax]) + self.lo(i))
        return o

    def shr(self, r, i):
        o = list(r)
        o[self.ax] = rnd(r[self.ax] - self.lo(i))
        o[self.ax + 2] = rnd(r[self.ax + 2] - self.lo(i))
        return o

    def clip_rect(self, rect, piece):
        a = max(rect[self.ax], self.lo(piece))
        b = min(rect[self.ax + 2], self.hi(piece))
        if b - a <= EPS:
            return None
        clipped = list(rect)
        clipped[self.ax], clipped[self.ax + 2] = a, b
        return clipped

    def rect_piece(self, r, what=""):
        return self.piece(r[self.ax], r[self.ax + 2], what)

    def low_face(self):
        return "S" if self.ax == 1 else "W"

    def high_face(self):
        return "N" if self.ax == 1 else "E"

    def axis_faces(self):
        return (self.low_face(), self.high_face())


def local_face(orient, df):
    """die face -> type-frame face of an instance with this orientation"""
    flipx, flipy = orient in ("MY", "R180"), orient in ("MX", "R180")
    if df in "NS":
        return OPP[df] if flipy else df
    return OPP[df] if flipx else df


def die_face(orient, lf):
    return local_face(orient, lf)      # the flips are involutions


# ------------------------------------------------------------------------------------------------------------- the split
def relay_tx_sites(cut, keep, children, mid, tn=""):
    """START relay tx pins of the keep (region origin) piece: [(pin name, xy_um in the keep piece, [relay pieces])].

    Relay pieces on one side only (every 2-way split, a chain away from an end keep piece): ONE pin cland_rstart_out at
    the keep piece centre, as before.  Relay pieces on BOTH sides of the keep piece (FABLE-FIX-KV-PV-CUT 11-16): one pin
    per side on that side's cut face, next to the neighbour's rx pin (cland_rstart_out towards the low pieces,
    cland_rstart_out_1 towards the high pieces; clock_landings puts one tx flop behind each pin, same D = the origin
    start, so every relay piece still starts RELAY_STAGES = tx + rx counts after the origin).  A centre pin cannot
    reach both neighbours within the 405 um hop, and an infrastructure pin drives exactly one edge."""
    lo, hi = [i for i in children if i < keep], [i for i in children if i > keep]
    off = rnd(mid - 4.32)
    if not (lo and hi):
        tx = [0.0, 0.0]
        tx[cut.ax] = rnd(round(cut.ext(keep) / 2 / 0.27) * 0.27)
        tx[1 - cut.ax] = off
        return [("cland_rstart_out", tx, lo + hi)]
    out = []
    for side, nb, name, at in ((lo, keep - 1, "cland_rstart_out", 2.656),
                               (hi, keep + 1, "cland_rstart_out_1", rnd(cut.ext(keep) - 2.656))):
        if side != [nb]:
            raise SplitError(f"{tn}: START relay pin {name} would serve pieces {side}: one adjacent relay piece per "
                             f"side of the keep piece {keep} (a pin drives one edge within the hop limit)")
        tx = [0.0, 0.0]
        tx[cut.ax] = at
        tx[1 - cut.ax] = off
        out.append((name, tx, side))
    return out


class TypeSplit:
    def __init__(self, ev, tn):
        self.ev, self.tn = ev, tn
        raw = ev.raw
        self.t = raw["partition_types"][tn]
        if self.t.get("landing_base_type") and "cells" not in self.t:
            # A cohort can inherit an estimate from a base no longer present in the raw plan.
            # Materialize it once before allocating shares, so each child does not inherit the whole base.
            import cells
            estimates, _ = cells.estimate(raw, getattr(ev, "plan_dir", None))
            if tn not in estimates:
                raise SplitError(f"{tn}: landing cohort has no resolvable cell estimate")
            count, basis = estimates[tn]
            self.t = copy.deepcopy(self.t)
            self.t["cells"] = int(count)
            raw["partition_types"][tn] = self.t
            ev.rep["notes"].append(f"{tn}: materialized cohort cells {count} ({basis}); new split hardware counted separately")
        # internal-station rows repeated with identical geometry (one per core of the same chain; bind and the kit
        # merge them) are ONE chain: kept once so the cut gives it one leg / one cut bus (notes joined)
        ist, seen, ndup = [], {}, 0
        for r in self.t.get("internal_stations", []):
            key = json.dumps({k: v for k, v in r.items() if k != "note"}, sort_keys=True)
            if key in seen:
                ndup += 1
                if r.get("note") and r["note"] not in (seen[key].get("note") or ""):
                    seen[key]["note"] = (seen[key].get("note", "") + " | " + r["note"]).lstrip(" |")
                continue
            seen[key] = r = copy.deepcopy(r)
            ist.append(r)
        if ndup:
            self.t = dict(self.t, internal_stations=ist)
            raw["partition_types"][tn] = self.t
            ev.rep["notes"].append(f"{tn}: {ndup} internal-station rows repeated with identical geometry kept once")
        if self.t.get("hard"):
            raise SplitError(f"{tn}: a hard type is not split (R-CAP-3 splits soft partition types)")
        self.W, self.H = map(float, self.t["outline_um"])
        self.cut = Cut(ev.spec["axis"], ev.spec["cuts_um"], self.H if ev.spec["axis"] == "y" else self.W)
        self.n = self.cut.n
        parts = (ev.spec.get("parts_by_type") or {}).get(tn, ev.spec["parts"])
        if len(parts) != self.n:
            raise SplitError(f"spec.parts has {len(parts)} entries for {self.n} pieces")
        self.parts = [p for p in raw["partitions"] if p["type"] == tn]
        if not self.parts:
            raise SplitError(f"{tn}: no partition")
        sfx = [p["suffix"] for p in parts]
        self.tnames = [tn + s for s in sfx]
        # keep_by_type: the piece that holds the type's collector up link / region origin may differ per type
        self.keep = int((ev.spec.get("keep_by_type") or {}).get(tn, ev.spec.get("keep", 0)))
        if sfx[self.keep] != "":
            raise SplitError("the keep piece must keep the names (suffix '')")
        clash = [x for x in self.tnames if x != tn and x in raw["partition_types"]]
        if clash:
            raise SplitError(f"{tn}: piece type names already exist {clash}")
        self.pname = {p["name"]: [p["name"] + s for s in sfx] for p in self.parts}
        self.bus_piece = {}
        self.rep = dict(pieces=self.tnames, cut_um=self.cut.cuts, axis=ev.spec["axis"], notes=[])
        self.new_bus = [[] for _ in range(self.n)]
        self.cutbus = []          # [dict(src, dst, oname, iname, width, kind, x, key, fixed, ...)]

    # -------------------------------------------------------------- bus pieces from the ports
    def _port_ends(self):
        ends = defaultdict(list)
        names = {p["name"]: p for p in self.parts}
        for pr in self.ev.raw["ports"]:
            for e in ("src", "dst"):
                part = pr[e]["part"]
                if part not in names:
                    continue
                p = names[part]
                f = port_face(self.ev, pr)
                df = f if (e == "src" or pr["src"]["part"] == "@die") else OPP[f]
                ends[pr[e]["bus"]].append((pr, e, p, df))
        return ends

    def _end_piece(self, pr, p, df, segment=None):
        o = p.get("orient", "R0")
        lf = local_face(o, df)
        lo_f, hi_f = self.cut.axis_faces()
        if lf == lo_f:
            return 0
        if lf == hi_f:
            return self.n - 1
        # a face parallel to the axis: the window runs along the axis
        ox, oy = p["origin_um"]
        flip = o in (("MX", "R180") if self.cut.ax == 1 else ("MY", "R180"))
        org = oy if self.cut.ax == 1 else ox
        win = segment or pr.get("window_um")
        if win is None:
            # Mirrored M3 edges intentionally use their type-frame geometry.
            # Resolve the same die window as the pin generator, without
            # publishing one that would switch their pin placement mode.
            import schema
            if not hasattr(self.ev, "_native_port_geometry"):
                self.ev._native_port_geometry = schema.Plan(copy.deepcopy(self.ev.raw), self.ev.plan_path)
            win = self.ev._native_port_geometry.ports[pr["id"]].get("window_um")
            if win is None:
                raise SplitError(f"{self.tn}: port {pr['id']} has no pin window")
        L = self.cut.L
        loc = [(org + L - v) if flip else (v - org) for v in win]
        return self.cut.piece(min(loc), max(loc), f"{self.tn} port {pr['id']} window")

    def compute_bus_pieces(self):
        ends = self._port_ends()
        self.ends = ends
        for bus, es in ends.items():
            ps = set()
            for pr, e, p, df in es:
                segs = [s["window_um"] for s in pr.get("segments") or []] or [None]
                for sg in segs:
                    ps.add(self._end_piece(pr, p, df, sg))
            if len(ps) != 1:
                raise SplitError(f"{self.tn}.{bus}: port windows put it in pieces {sorted(ps)}")
            self.bus_piece[bus] = ps.pop()
        for b in self.t.get("buses", []):
            if b["name"] not in self.bus_piece:
                raise SplitError(f"{self.tn}.{b['name']}: bus without a port (no piece)")

    def bp(self, bus):
        if bus not in self.bus_piece:
            raise SplitError(f"{self.tn}: bus {bus} has no piece")
        return self.bus_piece[bus]

    # -------------------------------------------------------------- contents
    def core_members(self):
        mem = {}
        for h in self.t.get("hard_cores", []):
            m = re.match(r'"?[\w]+: ([^;]*);', h.get("note", ""))
            if m:
                for x in m.group(1).split(" + "):
                    mem[x.strip().split()[0]] = h["inst"]     # "a + b (module x2)": the member names only
        return mem

    def core_piece(self, h):
        a = h["origin_um"][self.cut.ax]
        w = h["outline_um"][self.cut.ax]
        return self.cut.piece(a, a + w, f"{self.tn} hard core {h['inst']}")

    def content_pieces(self):
        rules = [(re.compile(rx), int(i)) for rx, i in self.ev.spec.get("contents", {}).get(self.tn, [])]
        mem = self.core_members()
        cores = {h["inst"]: h for h in self.t.get("hard_cores", [])}
        out = {}
        for c in self.t.get("contents", []):
            inst = c["inst"]
            byrule = next((i for rx, i in rules if rx.fullmatch(inst)), None)
            bycore = (self.core_piece(cores[mem[inst]]) if inst in mem else
                      self.core_piece(cores[inst]) if inst in cores else None)   # a content hardened as its own core
            if bycore is not None and byrule is not None and bycore != byrule:
                raise SplitError(f"{self.tn}: content {inst} is a member of core {mem[inst]} (piece {bycore}) "
                                 f"but the spec puts it in piece {byrule}")
            s = bycore if bycore is not None else byrule
            if s is None:
                raise SplitError(f"{self.tn}: content {inst} has no piece (spec.contents)")
            out[inst] = s
        self.content_piece = out
        return out

    # -------------------------------------------------------------- gen-mode: content params, type nets
    def _content_params(self):
        """spec content_params {type: {inst: {param: value | null}}} (FABLE-FIX-HEAD-LEP0N-R5 11-21): the parameter
        delta a content takes WITH the split (hd_lep0N: the cut boundary flop pair replaces two native TXI / KRX stages
        of the crossing lanes, so the W | E cut costs 0 data cycles).  Applied to the piece content rows; an unknown
        content or a delta that changes nothing fails closed."""
        delta = (self.ev.spec.get("content_params") or {}).get(self.tn) or {}
        rows = {c["inst"]: c for x in self.T for c in x["contents"]}
        rep = {}
        for inst, d in delta.items():
            if inst not in rows:
                raise SplitError(f"{self.tn}: content_params names no content {inst}")
            p = rows[inst].setdefault("params", {})
            before = dict(p)
            for k, v in d.items():
                if v is None:
                    p.pop(k, None)
                else:
                    p[k] = v
            if p == before:
                raise SplitError(f"{self.tn}: content_params of {inst} changes nothing")
            rep[inst] = {k: [before.get(k), p.get(k)] for k in d}
        if rep:
            self.rep["content_params"] = rep

    def _type_nets(self):
        """type `nets` of a gen-mode type (HEAD: plan wrappers from gen_rtl, contents[].bind port -> "net:N"; no
        as-built plan cells).  A net whose leaf ports all sit in one piece stays a net of that piece.  A net across
        pieces must have exactly two leaf ports and a driver named in spec net_drivers: it is queued as a cut route
        (Event._net_requests: bus pair + port + lane) and both binds are re-pointed at the cut buses.  Anything else
        fails closed (a three-leaf net across a cut needs an RTL fan-out first)."""
        nets = self.t.get("nets")
        self.net_cuts = []
        use = defaultdict(list)
        for i in range(self.n):
            for c in self.T[i]["contents"]:
                for port, v in (c.get("bind") or {}).items():
                    if isinstance(v, str) and v.startswith("net:"):
                        use[v[4:]].append((i, c, port))
        names = [nt["name"] for nt in nets or []]
        stray = sorted(set(use) - set(names))
        if stray:
            raise SplitError(f"{self.tn}: contents bind nets {stray[:5]} that the type does not declare")
        if nets is None:
            return
        drivers = (self.ev.spec.get("net_drivers") or {}).get(self.tn) or {}
        kinds = (self.ev.spec.get("net_kinds") or {}).get(self.tn) or {}
        unknown = sorted((set(drivers) | set(kinds)) - set(names))
        if unknown:
            raise SplitError(f"{self.tn}: spec net_drivers / net_kinds name no net {unknown[:5]}")
        rep = self.rep.setdefault("nets", dict(kept=[0] * self.n, cut=[]))
        for nt in nets:
            nm, leaves = nt["name"], use.get(nt["name"], [])
            ps = sorted({i for i, _, _ in leaves})
            if not ps:
                raise SplitError(f"{self.tn}: net {nm} has no leaf port")
            if len(ps) == 1:
                self.T[ps[0]].setdefault("nets", []).append(copy.deepcopy(nt))
                rep["kept"][ps[0]] += 1
                continue
            if len(leaves) != 2:
                raise SplitError(f"{self.tn}: net {nm} crosses pieces {ps} with {len(leaves)} leaf ports "
                                 f"(a cut net has one driver and one load: fan it out in the RTL first)")
            want = drivers.get(nm)
            drv = [x for x in leaves if want in (x[1]["inst"], f"{x[1]['inst']}.{x[2]}")]
            if len(drv) != 1:
                names_ = [c["inst"] + "." + port for _, c, port in leaves]
                raise SplitError(f"{self.tn}: net {nm} crosses pieces {ps}: spec net_drivers must name its driving "
                                 f"leaf port (got {want!r}; leaves {names_})")
            load = next(x for x in leaves if x is not drv[0])
            self.net_cuts.append(dict(net=nm, width=int(nt["width"]), kind=kinds.get(nm, "data"), drv=drv[0], load=load))

    def _native_stage_groups(self, cfg, L):
        """landing_contract.native_stage_groups per piece (gen-mode HEAD types).  Base form: v1 (one content) or v2
        (contents [{content, module, params}]).  A row follows the content whose instance name its prefix starts with
        (longest wins), its rect shifts into the piece frame and must lie inside the piece; rows named by spec
        native_stage_drop are removed (stages replaced by the cut boundary pair, see content_params).  module / params
        are re-read from the piece content rows so they match what gen_rtl instantiates."""
        if cfg is None:
            return
        v1 = {"schema", "content", "module", "params", "groups"}
        v2 = {"schema", "contents", "groups"}
        if set(cfg) == v1 and cfg["schema"] == "opentallas.native_stage_groups.v1":
            owners = [cfg["content"]]
        elif set(cfg) == v2 and cfg["schema"] == "opentallas.native_stage_groups.v2":
            owners = [c["content"] for c in cfg["contents"]]
        else:
            raise SplitError(f"{self.tn}: native_stage_groups schema/fields not handled")
        rows = {c["inst"]: c for x in self.T for c in x["contents"]}
        missing = [o for o in owners if o not in rows]
        if missing:
            raise SplitError(f"{self.tn}: native_stage_groups content {missing} is not a content of the type")
        drops = [re.compile(rx) for rx in (self.ev.spec.get("native_stage_drop") or {}).get(self.tn) or []]
        hit = [0] * len(drops)
        by = [defaultdict(list) for _ in range(self.n)]
        rep = self.rep.setdefault("native_stage_groups", dict(pieces=[0] * self.n, dropped=[]))
        for row in cfg["groups"]:
            k = next((j for j, rx in enumerate(drops) if rx.fullmatch(row["prefix"])), None)
            if k is not None:
                hit[k] += 1
                rep["dropped"].append(row["prefix"])
                continue
            own = [o for o in owners if row["prefix"].startswith(re.escape(o))]
            if not own:
                raise SplitError(f"{self.tn}: native stage group {row['prefix']} starts with no listed content")
            o = max(own, key=len)
            i = self.content_piece[o]
            r = row["rect_um"]
            if self.cut.piece(r[self.cut.ax], r[self.cut.ax + 2], f"{self.tn} native stage group {row['prefix']}") != i:
                raise SplitError(f"{self.tn}: native stage group {row['prefix']} rect {r} lies outside piece {i} of "
                                 f"its content {o} (move the stage row before the split)")
            by[i][o].append(copy.deepcopy(row) | {"rect_um": self.cut.shr(r, i)})
            rep["pieces"][i] += 1
        idle = [rx.pattern for rx, h in zip(drops, hit) if not h]
        if idle:
            raise SplitError(f"{self.tn}: native_stage_drop {idle} matches no native stage group")
        for i in range(self.n):
            if not by[i]:
                continue
            groups = [g for o in owners for g in by[i].get(o, [])]
            heads = [dict(content=o, module=rows[o]["module"], params=copy.deepcopy(rows[o].get("params", {})))
                     for o in owners if o in by[i]]
            if len(heads) == 1:
                L[i]["native_stage_groups"] = dict(schema="opentallas.native_stage_groups.v1", **heads[0], groups=groups)
            else:
                L[i]["native_stage_groups"] = dict(schema="opentallas.native_stage_groups.v2", contents=heads, groups=groups)

    # -------------------------------------------------------------- the type split
    def _core_tap_piece(self, tp):
        """OPUS-FIX-S81-SVC-R7 11-21 (hi4 x_epoch split, kit_rtl 'core tap ... names no hard_cores[]' on the rest part):
        a kind=core clock tap named <hard core inst>.<pin> goes to the piece of that core, not to the piece its xy falls
        in, and its xy must lie on the core (a core moved by a repack without its tap fails closed here instead of
        leaving a tap in a piece without the core)."""
        name = tp.get("name", "")
        inst = name.rsplit(".", 1)[0] if "." in name else name
        cores = {h["inst"]: h for h in self.t.get("hard_cores", [])}
        h = cores.get(inst) or cores.get(name)
        if h is None:
            if tp.get("kind") == "core":
                raise SplitError(f"{self.tn}: core tap {name} names no hard core")
            return None
        (x, y), (w, hh) = h["origin_um"], h["outline_um"]
        if str(h.get("orient", "R0")) in ("R90", "R270", "MXR90", "MYR90"):
            w, hh = hh, w
        tx, ty = (float(v) for v in tp["xy"][:2])
        if not (x - 2.0 <= tx <= x + w + 2.0 and y - 2.0 <= ty <= y + hh + 2.0):
            # HEAD (FABLE-FIX-HEAD-LEP0N-R7 11-21): a pair core's tap is declared at its band-side source (hd_lep0N
            # u_rg<i>.u_pair.clk, 250 um off the pair).  Legal when the tap point lies in the piece of its core.
            v = (tx, ty)[self.cut.ax]
            pc = self.core_piece(h)
            if not (self.cut.lo(pc) - EPS <= v <= self.cut.hi(pc) + EPS):
                raise SplitError(f"{self.tn}: core tap {name} at {tp['xy']} is not on its core {inst} "
                                 f"({x}, {y}) + ({w}, {hh}) and not in its piece; re-site the tap with the core before "
                                 f"the split")
            return pc
        return self.core_piece(h)

    def split(self):
        t, cut, n = self.t, self.cut, self.n
        self.compute_bus_pieces()
        self.content_pieces()
        T = [dict() for _ in range(n)]
        handled = {"outline_um", "buses", "ft_slots", "clock", "reset", "contents", "hard_cores", "internal_stations",
                   "count_straps", "module", "note", "hard", "face_pins_per_um", "face_budget_g2", "core_pg_connect",
                   "landing_control_status_copy", "reset_spine_pins", "pads", "reach_homes", "cells", "landing_base_type",
                   "verilog_defines", "port_buf_at_pin", "face_layers", "dead_inputs", "ft_track_frac",
                   "relay_depth", "relay_polylines", "relay_sites", "reset_replicate", "strip_body", "nets", "sources",
                   "id_straps", "private_reset_start_exports", "reset_start_raw_exports", "relay_split",
                   "dly_alt_pol", "pad_ram", "place_regions", "pin_tall_rule"}
        unknown = set(t) - handled
        if unknown:
            raise SplitError(f"{self.tn}: unhandled type keys {sorted(unknown)} (extend type_split.py)")
        for i in range(n):
            T[i]["module"] = (t.get("module") or self.tn + "_part") if i == self.keep else self.tnames[i] + "_part"
            o = list(t["outline_um"])
            o[cut.ax] = cut.ext(i)
            T[i]["outline_um"] = o
            T[i]["hard"] = False
            # A landing height override follows the type, including False under a die-wide True.
            # Omitted overrides stay omitted so each piece continues to inherit the die setting.
            for k in ("face_pins_per_um", "face_budget_g2", "landing_base_type", "pin_tall_rule",
                      "verilog_defines", "port_buf_at_pin", "face_layers", "ft_track_frac", "sources",
                      "dly_alt_pol"):
                if k in t:
                    T[i][k] = copy.deepcopy(t[k])
            if "pad_ram" in t:
                pad_ram = T[i]["pad_ram"] = copy.deepcopy(t["pad_ram"])
                if "keepout_um" in pad_ram:
                    keepouts = []
                    for rect in pad_ram["keepout_um"]:
                        clipped = cut.clip_rect(rect, i)
                        if clipped is not None:
                            keepouts.append(cut.shr(clipped, i))
                    pad_ram["keepout_um"] = keepouts
            T[i]["note"] = (f"{self.ev.tag}: piece {i} of {self.tn} ({'xy'[cut.ax]} {cut.lo(i)}..{cut.hi(i)} of the "
                            f"type frame, shifted by -{cut.lo(i)}) | " + t.get("note", ""))
        proof_pieces = self.ev.spec.get("dead_input_pieces", {}).get(self.tn, {})
        for proof in t.get("dead_inputs", []):
            module = proof["module"]
            i = proof_pieces.get(module)
            if type(i) is not int or not 0 <= i < n:
                raise SplitError(f"{self.tn}: dead-input proof for {module} needs a piece")
            T[i].setdefault("dead_inputs", []).append(copy.deepcopy(proof))
        self.T = T
        # buses
        for i in range(n):
            T[i]["buses"] = []
        for b in t.get("buses", []):
            piece = self.bp(b["name"])
            local = copy.deepcopy(b)
            self._shift_piece_window(local, "face", "window_um", piece)
            T[piece]["buses"].append(local)
        for region in t.get("place_regions", []):
            if region.get("kind") == "fixed":
                raise SplitError(f"{self.tn}: fixed placement sites require native members of the new pieces")
            rect = region["box_um"]
            piece = cut.piece(rect[cut.ax], rect[cut.ax + 2], f"{self.tn} place region {region['name']}")
            local = copy.deepcopy(region)
            local["box_um"] = cut.shr(rect, piece)
            T[piece].setdefault("place_regions", []).append(local)
        # hard cores
        for i in range(n):
            T[i]["hard_cores"] = []
        for h in t.get("hard_cores", []):
            i = self.core_piece(h)
            hh = copy.deepcopy(h)
            hh["origin_um"] = cut.sh(h["origin_um"], i)
            T[i]["hard_cores"].append(hh)
        # contents
        for i in range(n):
            T[i]["contents"] = []
        for c in t.get("contents", []):
            i = self.content_piece[c["inst"]]
            cc = copy.deepcopy(c)
            # Inline SRAM geometry and explicit physical_parts are both
            # expressed in the base type frame and must shift with the cut.
            rects = [cc] if "origin_um" in cc and "outline_um" in cc else []
            rects.extend(cc.get("physical_parts") or [])
            for q in rects:
                a = q["origin_um"][cut.ax]
                name = q.get("physical_inst", q.get("inst"))
                if cut.piece(a, a + q["outline_um"][cut.ax], f"{self.tn} {name}") != i:
                    raise SplitError(f"{self.tn}: physical part {name} lies outside piece {i}")
                q["origin_um"] = cut.sh(q["origin_um"], i)
            T[i]["contents"].append(cc)
        self._content_params()
        self._type_nets()
        self._ft_slots()
        self._internal_stations()
        self._clock()
        self._reset()
        self._reset_spine_pins()
        self._count_straps()
        self._id_straps()
        self._reset_start_exports()
        self._relay_keys()
        self._legalize_split_bit_adjustments()
        if t.get("reach_homes"):
            raise SplitError(f"{self.tn}: reach_homes present (drop them before the split; re-derive after)")
        if "pads" in t:
            self._pads()
        if "cells" in t:
            # the type's cell estimate (cell_check.py) split by register share (clock sink bins) else by area
            sb = getattr(self, "sink_bins", None)
            w = [sum(int(b[2]) for b in sb[i]["bins"]) for i in range(n)] if sb else \
                [T[i]["outline_um"][0] * T[i]["outline_um"][1] for i in range(n)]
            for i in range(n):
                T[i]["cells"] = int(round(int(t["cells"]) * w[i] / sum(w)))
            T[-1]["cells"] += int(t["cells"]) - sum(q["cells"] for q in T)
            self.rep["cells_split"] = dict(base=t["cells"], by="registers" if sb else "area",
                                           pieces=[T[i]["cells"] for i in range(n)])
        for i in range(n):
            if "core_pg_connect" in t and T[i].get("hard_cores"):
                T[i]["core_pg_connect"] = copy.deepcopy(t["core_pg_connect"])   # the piece places hard-core macros
            if "landing_control_status_copy" in t and \
                    ((T[i].get("clock") or {}).get("landing_contract") or {}).get("bands"):
                T[i]["landing_control_status_copy"] = t["landing_control_status_copy"]   # needs its count-aligned rings
        for i in range(n):
            T[i]["buses"] += self.new_bus[i]
            for k in ("internal_stations", "count_straps", "hard_cores", "contents"):
                if k in T[i] and not T[i][k] and k not in t:
                    del T[i][k]
            if not T[i].get("internal_stations") and "internal_stations" in T[i]:
                del T[i]["internal_stations"]
        names = [Counter(b["name"] for b in T[i]["buses"]) for i in range(n)]
        for i in range(n):
            d = [k for k, v in names[i].items() if v > 1]
            if d:
                raise SplitError(f"{self.tnames[i]}: duplicate bus names {d}")
        return T

    def _shift_piece_window(self, end, face_key, window_key, piece):
        """An inherited window on a face spanning pieces has a new local origin."""
        if window_key not in end or end.get(face_key) in self.cut.axis_faces():
            return
        if end.get(face_key) not in ("N", "S", "E", "W"):
            return
        offset = self.cut.lo(piece)
        if offset:
            end[window_key] = [rnd(v - offset, 6) for v in end[window_key]]

    def _split_bank(self, bank, cell, piece, label):
        """Translate an FF bank without moving bits already owned by the same piece."""
        cut = self.cut
        points = [cut.sh(p, piece) for p in bank]
        ax, extent, grid = cut.ax, cut.ext(piece), BANK_SPLIT_GRID_UM
        displaced = []
        for bit, xy in enumerate(points):
            x = xy[ax]
            if x < -EPS:
                delta = math.ceil((grid - x - EPS) / grid) * grid
            elif x + cell[ax] > extent + EPS:
                delta = -math.ceil((x + cell[ax] - extent + grid - EPS) / grid) * grid
            else:
                continue
            if x + delta < -EPS or x + delta + cell[ax] > extent + EPS:
                raise SplitError(f"{self.tn} {label}: bit {bit} footprint does not fit piece {piece}")
            xy[ax] = rnd(x + delta, 6)
            displaced.append((bit, xy, rnd(delta, 6)))
        if displaced:
            adjustments = self.__dict__.setdefault("_split_bit_adjustments", {})
            for bit, xy, _ in displaced:
                adjustments.setdefault(piece, []).append((f"{label}:{bit}", xy, cell))
            self.rep.setdefault("split_bit_banks_shifted", []).append(
                dict(bank=label, piece=piece, bits=len(displaced),
                     max_delta_um=max(abs(delta) for _, _, delta in displaced)))
        return points

    def _legalize_split_bit_adjustments(self):
        """Reserve inherited seats before finding free rows for bits displaced by the cut."""
        if not getattr(self, "_split_bit_adjustments", None):
            return
        from ft_bit_sites import legalize_slots
        from kit_fit import kit_core_area
        from placement_obstacles import placement_boxes

        for piece, adjustments in self._split_bit_adjustments.items():
            child = self.T[piece]
            area = kit_core_area(child)
            pending = {id(xy) for _, xy, _ in adjustments}
            fixed = []
            for key in ("ft_slots", "internal_stations"):
                for row in child.get(key, []):
                    cell = row.get("bit_site_cell_um")
                    if not cell:
                        continue
                    banks = list(row.get("bit_sites_um") or [])
                    if row.get("face_bit_sites_um"):
                        banks.append(row["face_bit_sites_um"])
                    fixed.extend(("", *xy, *cell) for bank in banks for xy in bank if id(xy) not in pending)
            slots = [dict(name=name, bit_site_cell_um=cell, bit_sites_um=[[xy]])
                     for name, xy, cell in adjustments]
            try:
                seated, moves = legalize_slots(slots, area[:2], area,
                                               blocks=placement_boxes(child, halo=1.08).values(), fixed=fixed)
            except ValueError as exc:
                raise SplitError(f"{self.tn} piece {piece}: cut bit sites: {exc}") from exc
            for (_, xy, _), slot in zip(adjustments, seated):
                xy[:] = slot["bit_sites_um"][0][0]
            self.rep.setdefault("split_bit_banks_legalized", []).append(dict(piece=piece, moved=len(moves)))

    @staticmethod
    def _ft_stage_banks(slot):
        sites = slot.get("bit_sites_um") or []
        explicit = slot.get("explicit_stage0") is True and len(sites) == int(slot["stations"])
        return dict(enumerate(sites, 0 if explicit else 1))

    # -------------------------------------------------------------- ft slots
    def _ft_slots(self):
        t, cut, T = self.t, self.cut, self.T
        self.ft_cut = []
        self.ft_in = {}           # (slot, piece) -> (piece slot dict, previous station type-frame, next station type-frame)
        for i in range(self.n):
            T[i]["ft_slots"] = []
        reroute = (self.ev.spec.get("slot_reroute") or {}).get(self.tn, {})
        unknown = set(reroute) - {f["name"] for f in t.get("ft_slots", [])}
        if unknown:
            raise SplitError(f"{self.tn}: slot_reroute names unknown slots {sorted(unknown)}")
        for f in t.get("ft_slots", []):
            if f["name"] in reroute:
                f = self._reroute_slot(f, reroute[f["name"]])
            regs = f["regs_um"]
            if f.get("bit_sites_um") is not None:
                from ft_bit_sites import validate_slot

                try:
                    validate_slot(f)
                except ValueError as exc:
                    raise SplitError(f"{self.tn}.{f['name']}: {exc}") from exc
            if int(f.get("stations", len(regs))) != len(regs):
                raise SplitError(f"{self.tn}.{f['name']}: stations {f.get('stations')} != {len(regs)} regs")
            si, so = self.bp(f["name"] + "_i"), self.bp(f["name"] + "_o")
            seq = [cut.ppiece(r, f"{self.tn}.{f['name']} station") for r in regs]
            # a station that dips across a cut and comes back (re-entry) within station_snap_um of the cut is moved
            # just across it (cut +- 4.32 um), with its bit sites: the chain then crosses once
            snap = float(self.ev.spec.get("station_snap_um", 0.0))
            full = seq + ([so] if seq[-1] != so else [])
            k = 1
            while snap > 0 and k < len(seq):
                if seq[k] != seq[k - 1]:
                    e = k
                    while e < len(seq) and seq[e] == seq[k]:
                        e += 1
                    after = seq[e] if e < len(seq) else so
                    if after == seq[k - 1]:
                        c = cut.hi(seq[k]) if seq[k - 1] > seq[k] else cut.lo(seq[k])
                        to_ = c + 4.32 if seq[k - 1] > seq[k] else c - 4.32
                        reach = float(self.ev.raw.get("budgets", {}).get("ft_station_max_um", 405.0)) - 8.64
                        chain = [list(p) for p in regs]
                        for q in range(k, e):
                            chain[q][cut.ax] = to_
                        nxt = chain[e] if e < len(chain) else self._face_point(f["name"] + "_o")
                        pts_ = chain[k - 1:e] + [nxt]
                        hops_ok = all(abs(a[0] - b[0]) + abs(a[1] - b[1]) <= reach for a, b in zip(pts_, pts_[1:]))
                        if hops_ok and all(abs(regs[q][cut.ax] - c) <= snap for q in range(k, e)):
                            f = copy.deepcopy(f)
                            regs = f["regs_um"]
                            stage_banks = self._ft_stage_banks(f)
                            to = c + 4.32 if seq[k - 1] > seq[k] else c - 4.32
                            for q in range(k, e):
                                dv = to - regs[q][cut.ax]
                                regs[q][cut.ax] = rnd(to)
                                for p in stage_banks.get(q, []):
                                    p[cut.ax] = rnd(p[cut.ax] + dv)
                                seq[q] = seq[k - 1]
                                self.rep.setdefault("stations_snapped", []).append(
                                    dict(slot=f["name"], station=q, moved_um=rnd(dv, 3), to=list(regs[q])))
                    k = e
                else:
                    k += 1
            if seq[0] != si:
                raise SplitError(f"{self.tn}.{f['name']}: in-face station in piece {seq[0]}, bus {f['name']}_i in {si}")
            # runs of pieces along the chain; each run must be a different piece, adjacent to the previous one
            runs = []
            for k, s in enumerate(seq):
                if not runs or runs[-1][0] != s:
                    runs.append([s, []])
                runs[-1][1].append(k)
            if runs[-1][0] != so:
                runs.append([so, []])      # the chain leaves its last station towards a face in the next piece
            ps = [r[0] for r in runs]
            if len(set(ps)) != len(ps) or any(abs(a - b) != 1 for a, b in zip(ps, ps[1:])):
                raise SplitError(f"{self.tn}.{f['name']}: re-entrant / non-adjacent crossing {ps}")
            bs = f.get("bit_sites_um")
            localized = {}
            if bs is not None:
                for k, bank in self._ft_stage_banks(f).items():
                    localized[k] = self._split_bank(bank, f["bit_site_cell_um"], seq[k], f"{f['name']} stage {k}")
            if len(runs) == 1:
                g = copy.deepcopy(f)
                for end in ("in", "out"):
                    self._shift_piece_window(g, f"{end}_face", f"{end}_window_um", si)
                g["regs_um"] = [cut.sh(r, si) for r in regs]
                if bs is not None:
                    g["bit_sites_um"] = list(localized.values())
                T[si]["ft_slots"].append(g)
                continue
            pieces = []
            for j, (s, ks) in enumerate(runs):
                g = copy.deepcopy(f)
                rr = [cut.sh(regs[k], s) for k in ks]
                sites = [localized[k] for k in ks if k in localized] if bs is not None else None
                if j > 0:
                    # new in-face station at the cut where the chain enters this piece (+1 cycle)
                    prev = regs[runs[j - 1][1][-1]]
                    nxt = regs[ks[0]] if ks else self._face_point(f["name"] + "_o")
                    c = cut.hi(runs[j - 1][0]) if s > runs[j - 1][0] else cut.lo(runs[j - 1][0])
                    xc = self._cross(prev, nxt, c)
                    face_xy = [0.0, 0.0]
                    face_xy[cut.ax] = 0.0 if s > runs[j - 1][0] else cut.ext(s)
                    face_xy[1 - cut.ax] = xc
                    rr = [face_xy] + rr
                    # The new station is placed at its cut pin instead of
                    # taking ownership of the original explicit stage zero.
                    g.pop("explicit_stage0", None)
                    g["in_face"] = cut.low_face() if s > runs[j - 1][0] else cut.high_face()
                if j < len(runs) - 1:
                    g["out_face"] = cut.high_face() if runs[j + 1][0] > s else cut.low_face()
                if j == 0:
                    self._shift_piece_window(g, "in_face", "in_window_um", s)
                if j == len(runs) - 1:
                    self._shift_piece_window(g, "out_face", "out_window_um", s)
                g["regs_um"] = rr
                g["stations"] = len(rr)
                if sites is not None:
                    g["bit_sites_um"] = sites
                g["note"] = (g.get("note", "") + f" | {self.ev.tag}: piece {s} of the crossing slot "
                             f"{f['name']} ({len(rr)} of {f['stations']}+{len(runs) - 1} stations)").lstrip(" |")
                T[s]["ft_slots"].append(g)
                pieces.append(dict(piece=s, stations=len(rr), xc=rr[0][1 - cut.ax] if j > 0 else None))
                if j > 0:
                    self.ft_in[(f["name"], s)] = (g, list(prev), list(nxt))
            self.ft_cut.append(dict(slot=f["name"], width=int(f["width"]), pieces=pieces, old=int(f["stations"]),
                                    new=sum(p["stations"] for p in pieces)))
            for j in range(len(runs) - 1):
                a, b = runs[j][0], runs[j + 1][0]
                self.bus_piece.setdefault(f["name"] + "_o@%d" % a, a)
        self.rep["ft_cut"] = self.ft_cut

    def _reroute_slot(self, f, how):
        """spec slot_reroute {type: {slot: {"waypoints": [[x, y], ...]}}}: the station chain follows the polyline
        regs[0] -> waypoints -> regs[-1] (type frame) with its station count kept; stations 1..n-2 sit evenly along
        it, each station's bit sites move with it.  Every hop (and the in/out ends) stays at reach."""
        f = copy.deepcopy(f)
        regs = f["regs_um"]
        if len(regs) < 2:
            raise SplitError(f"{self.tn}.{f['name']}: reroute needs >= 2 stations")
        poly = [list(regs[0])] + [list(map(float, w)) for w in how["waypoints"]] + [list(regs[-1])]
        W, H = self.t["outline_um"]
        for p in poly:
            if not (0 <= p[0] <= W and 0 <= p[1] <= H):
                raise SplitError(f"{self.tn}.{f['name']}: reroute waypoint {p} outside the outline")
        seg = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(poly, poly[1:])]
        total = sum(seg)
        if any(a[0] != b[0] and a[1] != b[1] for a, b in zip(poly, poly[1:])):
            raise SplitError(f"{self.tn}.{f['name']}: reroute polyline must be rectilinear")

        def at(d):
            for (a, b), L in zip(zip(poly, poly[1:]), seg):
                if d <= L + 1e-9:
                    u = d / L if L else 0.0
                    return [rnd(a[0] + (b[0] - a[0]) * u, 3), rnd(a[1] + (b[1] - a[1]) * u, 3)]
                d -= L
            return list(poly[-1])
        n = len(regs)
        new = [list(regs[0])] + [at(total * k / (n - 1)) for k in range(1, n - 1)] + [list(regs[-1])]
        reach = float(self.ev.raw.get("budgets", {}).get("ft_station_max_um", 405.0))
        hop = total / (n - 1)
        if hop > reach:
            raise SplitError(f"{self.tn}.{f['name']}: reroute hop {hop:.0f} um > reach {reach:.0f}")
        for k, bank in self._ft_stage_banks(f).items():
            dx, dy = new[k][0] - regs[k][0], new[k][1] - regs[k][1]
            for p in bank:
                p[0], p[1] = rnd(p[0] + dx), rnd(p[1] + dy)
                if not (0 <= p[0] <= W and 0 <= p[1] <= H):
                    raise SplitError(f"{self.tn}.{f['name']}: rerouted station {k} bit site {p} outside the outline")
        old_len = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(regs, regs[1:]))
        f["regs_um"] = new
        f["note"] = (f.get("note", "") + f" | {self.ev.tag}: rerouted via {how['waypoints']} ({n} stations kept, "
                     f"hop {hop:.0f} um)").lstrip(" |")
        self.rep.setdefault("slots_rerouted", []).append(dict(type=self.tn, slot=f["name"], old=regs, new=new,
                                                                 chain_um=[rnd(old_len, 1), rnd(total, 1)]))
        return f

    def _face_point(self, bus):
        """type-frame centre of the bus's first port window (for a chain that crosses after its last station)"""
        pr, e, p, df = self.ends[bus][0]
        o = p.get("orient", "R0")
        lf = local_face(o, df)
        ox, oy = p["origin_um"]
        a, b = pr["window_um"]
        if lf in "EW":
            y = (a + b) / 2 - oy
            return [self.W if lf == "E" else 0.0, y]
        x = (a + b) / 2 - ox
        return [x, self.H if lf == "N" else 0.0]

    def _cross(self, p, q, c):
        """the other coordinate where segment p -> q crosses the axis value c (snapped to the window grid)"""
        ax = self.cut.ax
        a0, a1 = float(p[ax]), float(q[ax])
        b0, b1 = float(p[1 - ax]), float(q[1 - ax])
        f = 0.5 if abs(a1 - a0) < EPS else (c - a0) / (a1 - a0)
        v = b0 + (b1 - b0) * min(1.0, max(0.0, f))
        return rnd(round(v / G) * G, 3)

    # -------------------------------------------------------------- internal stations (legs)
    def _new_bus_name(self, piece, base):
        # unique across ALL pieces of the type: one leg keeps one stem on every piece (window keys, readability)
        have = set()
        for i in range(self.n):
            have |= {b["name"] for b in self.T[i]["buses"]} | {b["name"] for b in self.new_bus[i]} | \
                {f["name"] + s for f in self.T[i].get("ft_slots", []) for s in ("_i", "_o")}
        nm = base + "_p"
        k = 2
        while nm in have:
            nm = f"{base}_p_{k}"           # '_p' and digit tokens keep bind name affinity (bind._aff drops them)
            k += 1
        return nm

    def _split_internal_banks(self, source, row, piece, indices, keep_face):
        if "bit_sites_um" not in source:
            return
        banks = source["bit_sites_um"]
        if len(banks) != len(source["regs_um"]):
            raise SplitError(f"{self.tn} {source['conn']}: exact bit banks do not match existing stations")
        cell = source["bit_site_cell_um"]
        row["bit_sites_um"] = []
        for original in indices:
            row["bit_sites_um"].append(
                self._split_bank(banks[original], cell, piece, f"{source['conn']} stage {original}"))
        if keep_face and "face_bit_sites_um" in source:
            row["face_bit_sites_um"] = self._split_bank(
                source["face_bit_sites_um"], cell, piece, f"{source['conn']} face")
        else:
            row.pop("face_bit_sites_um", None)

    def _internal_stations(self):
        t, cut, T = self.t, self.cut, self.T
        self.legs = []
        for i in range(self.n):
            T[i]["internal_stations"] = []
        reach = float(self.ev.raw.get("budgets", {}).get("ft_station_max_um", 405.0))
        bw = {b["name"]: b for b in t.get("buses", [])}
        rows = self._netlist_rows([copy.deepcopy(r) for r in t.get("internal_stations", [])], bw, reach)
        for r in rows:
            if not r.get("conn", "").startswith("bus:"):
                raise SplitError(f"{self.tn}: internal station conn {r.get('conn')} is not bus:<name>")
            bus = r["conn"][4:]
            r = self._reanchor(r, bw, reach)
            regs = r["regs_um"]
            pts = [r["from_um"]] + regs + [r["to_um"]]
            seq = [cut.ppiece(p, f"{self.tn} {r['conn']} point") for p in pts]
            # an end exactly on the outline of a face normal to the axis belongs to the piece of its bus
            if len(set(seq)) == 1:
                rr = copy.deepcopy(r)
                s = seq[0]
                rr["from_um"], rr["to_um"] = cut.sh(r["from_um"], s), cut.sh(r["to_um"], s)
                rr["regs_um"] = [cut.sh(p, s) for p in regs]
                self._split_internal_banks(r, rr, s, range(len(regs)), keep_face=True)
                T[s]["internal_stations"].append(rr)
                continue
            out_row = bw[bus]["dir"] == "out"
            if self.bp(bus) != (seq[-1] if out_row else seq[0]):
                raise SplitError(f"{self.tn}: leg {r['conn']} ends in piece {seq[-1] if out_row else seq[0]}, its bus "
                                 f"in {self.bp(bus)}")
            runs = []
            for k, s in enumerate(seq):
                if not runs or runs[-1][0] != s:
                    runs.append([s, []])
                runs[-1][1].append(k)
            ps = [x[0] for x in runs]
            if len(set(ps)) != len(ps) or any(abs(a - b) != 1 for a, b in zip(ps, ps[1:])):
                raise SplitError(f"{self.tn}: leg {r['conn']} re-enters a piece {ps}")
            width = int(r.get("bits") or bw[bus]["width"])
            kind = bw[bus].get("kind", "data")
            # stem: the bus whose name affinity the cut lane must keep (bind._aff): a bus-to-bus forward keeps the
            # LAUNCH bus (its source pin matched that lane), a core leg keeps its own bus
            lm = re.match(r"^bus (\w+)$", r.get("launch", ""))
            stem_bus = lm.group(1) if lm else bus
            stem = re.sub(r"^[oi]_", "", stem_bus)
            cuts_here = []
            for j in range(len(runs) - 1):
                a, b = runs[j][0], runs[j + 1][0]
                c = cut.hi(a) if b > a else cut.lo(a)
                p0, p1 = pts[runs[j][1][-1]], pts[runs[j + 1][1][0]]
                cuts_here.append(dict(a=a, b=b, c=c, x=self._cross(p0, p1, c)))
            # point index sets per piece (regs only: index 1..len(regs))
            piece_regs = [[k for k in ks if 1 <= k <= len(regs)] for _, ks in runs]
            # dead cuts (spec dead_cuts {type: [[conn, a, b], ...]}): the bound / census bits of this row do not cross
            # cut a -> b on this row's leg (a bind shows them on another crossing lane).  No cut bus / lane is made
            # for it.  The runs between dead cuts form segments; a segment that holds the row's bus end or a live
            # cut is kept and ends / starts on the face of its dead cut; the stations of the other segments are
            # dropped (they carry no bit).
            dspec = [tuple(x) for x in (self.ev.spec.get("dead_cuts") or {}).get(self.tn, [])
                     if x[0] == r["conn"]]
            dead = {j for j, cc in enumerate(cuts_here) if (r["conn"], cc["a"], cc["b"]) in dspec}
            for x in dspec:
                if not any((cc["a"], cc["b"]) == (x[1], x[2]) for cc in cuts_here):
                    raise SplitError(f"{self.tn}: dead cut {list(x)} is not a cut of that row ({[(c['a'], c['b']) for c in cuts_here]})")
            # run segments between dead cuts; a segment is kept when it holds the row's bus end or a live cut
            bounds = [0] + [j + 1 for j in sorted(dead)]
            segs = [(b0, (bounds[i + 1] - 1) if i + 1 < len(bounds) else len(runs) - 1) for i, b0 in enumerate(bounds)]
            bus_run = len(runs) - 1 if out_row else 0
            seg_of = {}
            for (a0, e0) in segs:
                if a0 <= bus_run <= e0 or any(j not in dead for j in range(a0, e0)):
                    for j in range(a0, e0 + 1):
                        seg_of[j] = (a0, e0)
            if dead:
                for j in sorted(dead):
                    self.ev.rep.setdefault("dead_cuts", []).append(dict(type=self.tn, conn=r["conn"], a=cuts_here[j]["a"],
                                                                         b=cuts_here[j]["b"]))
                drop_runs = [j for j in range(len(runs)) if j not in seg_of]
                self.ev.rep.setdefault("dead_cut_stations_dropped", {})[f"{self.tn}:{r['conn']}"] = \
                    sum(len(piece_regs[j]) for j in drop_runs)
            dropped = []
            if self.ev.spec.get("fold_legs", True):
                for j, cc in enumerate(cuts_here):
                    if j in dead or j not in seg_of or j + 1 not in seg_of:
                        continue
                    # try to drop the last station before the cut or the first after it
                    for side in ("after", "before"):
                        if side == "after":
                            cand = piece_regs[j + 1][:1]
                            if not cand:
                                continue
                            k = cand[0]
                            prv = pts[piece_regs[j][-1]] if piece_regs[j] else pts[0]
                            nxt = pts[k + 1]
                        else:
                            cand = piece_regs[j][-1:]
                            if not cand:
                                continue
                            k = cand[0]
                            prv = pts[k - 1]
                            nxt = pts[piece_regs[j + 1][0]] if piece_regs[j + 1] else pts[-1]
                        x = self._fold_x(prv, nxt, cc["c"], cc["x"], reach)
                        if x is None:
                            continue
                        cc["x"] = x
                        (piece_regs[j + 1] if side == "after" else piece_regs[j]).remove(k)
                        dropped.append(dict(cut=j, station=list(pts[k]), side=side))
                        cc["folded"] = True
                        break
            names = []
            for j, cc in enumerate(cuts_here):
                if j in dead or j not in seg_of:
                    names.append(None)
                    continue
                on = self._new_bus_name(cc["a"], "o_" + stem)
                inn = self._new_bus_name(cc["b"], "i_" + stem)
                self.new_bus[cc["a"]].append(dict(name=on, dir="out", width=width, kind=kind))
                self.new_bus[cc["b"]].append(dict(name=inn, dir="in", width=width, kind=kind))
                names.append((on, inn))
            last = len(runs) - 1
            for j, (s, ks) in enumerate(runs):
                if j not in seg_of:
                    continue
                seg_s, seg_e = seg_of[j]
                rr = {k: copy.deepcopy(v) for k, v in r.items() if k not in ("from_um", "to_um", "regs_um", "launch",
                                                                               "capture", "conn", "note")}
                rr["regs_um"] = [cut.sh(pts[k], s) for k in piece_regs[j]]
                self._split_internal_banks(r, rr, s, (k - 1 for k in piece_regs[j]), keep_face=j == (last if out_row else 0))
                # every piece but the last forwards to its cut out bus (an OUT row: native_istations prices its
                # stations as the source stations of that cut lane); the last piece keeps the row's own form
                if j == seg_e and j < last:
                    # a segment cut short at a dead cut: it ends on the face toward that cut
                    cc = cuts_here[j]
                    tp = [0.0, 0.0]
                    tp[cut.ax] = cut.ext(s) if cc["b"] > s else 0.0
                    tp[1 - cut.ax] = cc["x"]
                    if j == 0:
                        if out_row:
                            raise SplitError(f"{self.tn}: {r['conn']}: kept OUT segment without its bus")
                        rr["from_um"] = cut.sh(r["from_um"], s)
                        rr["launch"] = r.get("launch")
                        rr["conn"] = "bus:" + bus
                    elif j == seg_s:
                        raise SplitError(f"{self.tn}: {r['conn']}: kept one-piece segment {s} without bus or live cut")
                    else:
                        pc = cuts_here[j - 1]
                        fp = [0.0, 0.0]
                        fp[cut.ax] = 0.0 if s > pc["a"] else cut.ext(s)
                        fp[1 - cut.ax] = pc["x"]
                        rr["from_um"] = fp
                        rr["launch"] = "bus " + names[j - 1][1]
                        rr["conn"] = "bus:" + names[j - 1][1]
                    rr["to_um"] = tp
                    rr["capture"] = "face:" + (cut.high_face() if cc["b"] > s else cut.low_face())
                    rr["note"] = (f"{self.ev.tag}: piece {s} of the row {r['conn']} cut short at the dead cut "
                                  f"{cc['a']} -> {cc['b']} ({len(rr['regs_um'])} of {len(regs)} stations) | " + r.get("note", ""))
                    if rr["launch"] is None:
                        del rr["launch"]
                    T[s]["internal_stations"].append(rr)
                    continue
                if j == seg_s and j > 0:
                    # a segment started past a dead cut: its kept segment launches from the face of that cut
                    pc = cuts_here[j - 1]
                    fp = [0.0, 0.0]
                    fp[cut.ax] = 0.0 if s > pc["a"] else cut.ext(s)
                    fp[1 - cut.ax] = pc["x"]
                    rr["from_um"] = fp
                    rr["launch"] = "face:" + (cut.low_face() if s > pc["a"] else cut.high_face())
                elif j == 0:
                    rr["from_um"] = cut.sh(r["from_um"], s)
                    rr["launch"] = r.get("launch") if out_row else "bus " + bus
                else:
                    cc = cuts_here[j - 1]
                    fp = [0.0, 0.0]
                    fp[cut.ax] = 0.0 if s > cc["a"] else cut.ext(s)
                    fp[1 - cut.ax] = cc["x"]
                    rr["from_um"] = fp
                    if j < last or out_row:
                        rr["launch"] = "bus " + names[j - 1][1]
                    else:
                        rr["launch"] = "face:" + (cut.low_face() if s > cc["a"] else cut.high_face())
                if j == last:
                    rr["to_um"] = cut.sh(r["to_um"], s)
                    rr["capture"] = r.get("capture")
                    rr["conn"] = "bus:" + (bus if out_row else names[j - 1][1])
                else:
                    cc = cuts_here[j]
                    tp = [0.0, 0.0]
                    tp[cut.ax] = cut.ext(s) if cc["b"] > s else 0.0
                    tp[1 - cut.ax] = cc["x"]
                    rr["to_um"] = tp
                    rr["capture"] = "face bus " + names[j][0]
                    rr["conn"] = "bus:" + names[j][0]
                rr["note"] = (f"{self.ev.tag}: piece {s} of the crossing leg {r['conn']} ({len(rr['regs_um'])} of "
                              f"{len(regs)} stations) | " + r.get("note", ""))
                if rr["launch"] is None:
                    del rr["launch"]
                if rr["capture"] is None:
                    del rr["capture"]
                T[s]["internal_stations"].append(rr)
            leg = dict(conn=r["conn"], dir="out" if out_row else "in", width=width, kind=kind,
                       pieces=[dict(piece=s, stations=len(piece_regs[j])) for j, (s, _) in enumerate(runs)
                               if j in seg_of],
                       cuts=[dict(a=cc["a"], b=cc["b"], x=cc["x"], oname=names[j][0], iname=names[j][1],
                                  folded=bool(cc.get("folded"))) for j, cc in enumerate(cuts_here) if names[j]],
                       old_stations=len(regs), dropped=dropped,
                       dead_cuts=[[cuts_here[j]["a"], cuts_here[j]["b"]] for j in sorted(dead)],
                       span=[runs[0][0], runs[-1][0]])
            self.legs.append(leg)
            for j, cc in enumerate(cuts_here):
                if names[j] is None:
                    continue
                self.bus_piece[names[j][0]] = cc["a"]
                self.bus_piece[names[j][1]] = cc["b"]
        self.rep["legs"] = self.legs

    # ------------------------------------------------------------- BASE-DEFECT: row core ends from the netlist
    @staticmethod
    def _top(name):
        return str(name).split(".", 1)[0]

    @staticmethod
    def _same_inst(a, b):
        return a == b or a.startswith(b + "__") or b.startswith(a + "__")

    def _core_end(self, r, out_row):
        """('core', top instance) | ('fwd', in bus) | None (face / unknown) for the row's core end"""
        v = str(r.get("launch" if out_row else "capture", ""))
        if v.startswith("face") or not v:
            return None
        m = re.match(r"^bus (\w+)$", v)
        if m:
            return ("fwd", m.group(1))
        return ("core", self._top(v))

    def _netlist_end(self, bus, out_row):
        """majority netlist end of the bus (census ends, from the base bind): ('core', local inst) | ('fwd', in bus)"""
        ends = (getattr(self.ev, "census", None) or {}).get("ends") or {}
        hubs = [p["name"] for p in self.ev.raw["partitions"] if p["type"] == self.tn]
        got, alls = set(), set()
        for h in hubs:
            rows = [e for e in ends.get(h, {}).get(bus, []) if e[0] in (("drv", "fwd") if out_row else ("sink",))]
            if rows:
                role, name, _piece, _n = max(rows, key=lambda e: e[3])
                got.add(("fwd", name) if role == "fwd" else ("core", self._top(name)))
                alls |= {("fwd", e[1]) if e[0] == "fwd" else ("core", self._top(e[1])) for e in rows}
        if len(got) > 1:
            raise SplitError(f"{self.tn}: bus {bus} has different netlist ends per instance {sorted(got)}")
        if not got:
            return None
        # an IN bus may fan out to several sinks (one row per capture): any netlist sink is a valid core end;
        # an OUT bus has one driver (the majority)
        return next(iter(got)), (alls if not out_row else set(got))

    def _matches(self, have, ends):
        return any(have[0] == w[0] and (have[1] == w[1] if have[0] == "fwd" else self._same_inst(have[1], w[1]))
                   for w in ends)

    def _lroute(self, A, B, n_min, reach):
        on_ew = min(A[0], self.W - A[0]) < 2.0
        corner = [B[0], A[1]] if on_ew else [A[0], B[1]]
        poly = [A, corner, B]
        segs = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(poly, poly[1:])]
        Ltot = sum(segs)
        n = max(n_min, math.ceil(Ltot / (reach - 8.64)) - 1)
        regs = []
        for k in range(1, n + 1):
            d = Ltot * k / (n + 1)
            for (a, b), sl in zip(zip(poly, poly[1:]), segs):
                if d <= sl + 1e-9:
                    f = d / sl if sl else 0.0
                    regs.append([rnd(a[0] + (b[0] - a[0]) * f, 3), rnd(a[1] + (b[1] - a[1]) * f, 3)])
                    break
                d -= sl
        return regs

    def _hops_ok(self, r, reach):
        pts = [r["from_um"]] + r["regs_um"] + [r["to_um"]]
        return all(abs(a[0] - b[0]) + abs(a[1] - b[1]) <= reach + 1e-6 for a, b in zip(pts, pts[1:]))

    def _netlist_rows(self, rows, bw, reach):
        """KV-SPLIT-1113 BASE-DEFECT (DIE-KV-100 option A): a row whose core end (IN capture / OUT launch) is not the
        bus's netlist end is corrected before the cut -- a swapped pair exchanges core end + stations (each keeps its
        own face end; an L route at reach only when a hop would exceed it); an OUT row the netlist drives by
        forwarding an input becomes a forward row of that input.  Anything else fails closed (spec base_defect_rows
        "off" skips the correction for a family whose buses have no single netlist end)."""
        self.defect = {}
        if not ((getattr(self.ev, "census", None) or {}).get("ends")):
            return rows
        if self.ev.spec.get("base_defect_rows") == "off":
            # spec opt-out (pv family): the bus's netlist ends are split between several drivers (vport_E / vport_W
            # each drive a share of one forward chain bus), so a single 'netlist end' is not defined; the base rows
            # bound clean in the base strict bind and are kept (cut stations only)
            self.ev.rep.setdefault("base_defect_off", []).append(self.tn)
            return rows
        bad = []
        for k, r in enumerate(rows):
            bus = r.get("conn", "")[4:]
            if bus not in bw:
                continue
            out_row = bw[bus]["dir"] == "out"
            have, ne = self._core_end(r, out_row), self._netlist_end(bus, out_row)
            if have is None or ne is None:
                continue
            want, ok = ne
            if self._matches(have, ok):
                continue
            bad.append((k, bus, out_row, have, want))
        done = set()
        for k, bus, out_row, have, want in bad:
            if k in done:
                continue
            r = rows[k]
            old = dict(from_um=r["from_um"], to_um=r["to_um"], n=len(r["regs_um"]),
                       end=r.get("launch" if out_row else "capture"))
            if want[0] == "core":
                mate = [(k2, b2) for k2, b2, o2, h2, w2 in bad if k2 != k and k2 not in done and o2 == out_row
                        and h2[0] == "core" and w2[0] == "core" and self._same_inst(h2[1], want[1])
                        and self._same_inst(w2[1], have[1])]
                if len(mate) > 1:
                    # several candidates: the one whose bus is the same signal (quadrant tokens dropped, bind._aff)
                    aff = lambda n: "".join(t for t in re.split(r"[_.]+", re.sub(r"^[oi]_", "", n))
                                            if t and not re.fullmatch(r"Q|N|p|[EW][NS]|[NS]|\d+", t)).lower()
                    mate = [m for m in mate if aff(m[1]) == aff(bus)]
                if not mate and out_row and self._soft_driver(r, bus, want, reach, old):
                    done.add(k)
                    continue
                if len(mate) != 1:
                    raise SplitError(f"{self.tn}: row {r['conn']} core end {have} != netlist {want} and no unique "
                                     f"swapped mate ({[b for _, b in mate]})")
                k2, b2 = mate[0]
                q = rows[k2]
                oldq = dict(from_um=q["from_um"], to_um=q["to_um"], n=len(q["regs_um"]),
                            end=q.get("launch" if out_row else "capture"))
                ce, ek = ("from_um", "launch") if out_row else ("to_um", "capture")
                for x, y in ((r, q),):
                    x[ce], y[ce] = y[ce], x[ce]
                    x[ek], y[ek] = y[ek], x[ek]
                    x["regs_um"], y["regs_um"] = y["regs_um"], x["regs_um"]
                for x, o, b in ((r, old, bus), (q, oldq, b2)):
                    how = "swap"
                    if not self._hops_ok(x, reach):
                        x["regs_um"] = self._lroute(x["from_um"], x["to_um"], 0, reach)
                        how = "swap+lroute"
                    x["note"] = (f"{self.ev.tag} BASE-DEFECT: core end {o['end']} -> {x.get(ek)} (netlist; {how}), "
                                 f"{o['n']} -> {len(x['regs_um'])} stations | " + x.get("note", ""))
                    self.defect[b] = (o["n"], len(x["regs_um"]))
                    self.rep.setdefault("base_defect_rows", []).append(
                        dict(conn=x["conn"], how=how, old=o, new=dict(from_um=x["from_um"], to_um=x["to_um"],
                                                                     n=len(x["regs_um"]), end=x.get(ek))))
                done |= {k, k2}
            elif want[0] == "fwd" and out_row:
                src = want[1]
                if src not in bw or bw[src]["dir"] != "in":
                    raise SplitError(f"{self.tn}: row {r['conn']} netlist forward source {src} is not an input bus")
                A = [rnd(v, 3) for v in self._face_point(src)]
                r["from_um"] = A
                r["regs_um"] = self._lroute(A, r["to_um"], 0, reach)
                r["launch"] = "bus " + src
                r["capture"] = "face bus " + bus
                r["note"] = (f"{self.ev.tag} BASE-DEFECT: launch {old['end']} -> forward of {src} (netlist), "
                             f"{old['n']} -> {len(r['regs_um'])} stations on an L route | " + r.get("note", ""))
                self.defect[bus] = (old["n"], len(r["regs_um"]))
                self.rep.setdefault("base_defect_rows", []).append(
                    dict(conn=r["conn"], how="forward", old=old, new=dict(from_um=A, to_um=r["to_um"],
                                                                          n=len(r["regs_um"]), end=r["launch"])))
                done.add(k)
            else:
                raise SplitError(f"{self.tn}: row {r['conn']} core end {have} != netlist {want} (not handled)")
        return rows

    def _soft_driver(self, r, bus, want, reach, old):
        """BASE-DEFECT (soft-driver, DIE-KV-100 approved): the netlist driver of an OUT row is a soft content instance
        (no plan position) in another piece than the row's core end.  The core end moves into the driver's piece at
        the cut face nearest the port, at the row's own crossing x; the launch is the netlist driver pin (base bind);
        stations re-derived at reach.  False when the rule does not apply (the caller fails closed)."""
        inst = want[1]
        if any(self._same_inst(inst, h["inst"]) for h in self.t.get("hard_cores", [])):
            return False
        try:
            dp = self._local_piece_of(inst)
        except SplitError:
            return False
        pp = self.bp(bus)
        if dp == pp:
            return False
        pins = []
        for h in [p["name"] for p in self.ev.raw["partitions"] if p["type"] == self.tn]:
            pins += [x for x in ((getattr(self.ev, "census", None) or {}).get("drv_pins", {}).get(h, {}).get(bus, []))
                     if self._same_inst(self._top(x[0]), inst)]
        if not pins:
            return False
        cell, port, _n = max(pins, key=lambda x: x[2])
        cut, ax = self.cut, self.cut.ax
        c = cut.lo(dp) if dp > pp else cut.hi(dp)          # the driver piece's cut face towards the port
        inward = 2.16 if dp > pp else -2.16
        A = [0.0, 0.0]
        A[ax] = rnd(c + inward, 3)
        A[1 - ax] = rnd(float(r["from_um"][1 - ax]), 3)
        r["from_um"] = A
        r["regs_um"] = self._lroute(A, r["to_um"], 0, reach)
        r["launch"] = f"{cell}.{port}"
        r["note"] = (f"{self.ev.tag} BASE-DEFECT (soft-driver): launch {old['end']} -> {r['launch']} (netlist driver, "
                     f"soft, piece {dp}); core end at its cut face {A}, {old['n']} -> {len(r['regs_um'])} stations | "
                     + r.get("note", ""))
        self.defect[bus] = (old["n"], len(r["regs_um"]))
        self.rep.setdefault("base_defect_rows", []).append(
            dict(conn=r["conn"], how="soft-driver", old=old, new=dict(from_um=A, to_um=r["to_um"],
                                                                     n=len(r["regs_um"]), end=r["launch"])))
        return True

    def _relay_keys(self):
        """D27-era relay keys (OPUS-FIX-KV-PV-R4 11-21): relay_depth rows follow their core instance (content rules);
        relay_polylines follow their group (content rules on group_re), shifted, dropped when a point leaves the piece;
        relay_sites follow their bus (u_bin_/u_bout_<bus>) else their position, shifted, dropped when off-piece;
        reset_replicate rows go to every piece with hard cores as driver_re (digits generalised) + optional."""
        t, cut, T = self.t, self.cut, self.T
        rep = self.rep.setdefault("relay_keys", dict(relay_depth=[0] * self.n, polylines=[0] * self.n, polylines_dropped=[],
                                                     sites=[0] * self.n, sites_dropped=0, reset_replicate=[]))
        for row in t.get("relay_depth") or []:
            i = self._local_piece_of(row["inst"])
            T[i].setdefault("relay_depth", []).append(copy.deepcopy(row))
            rep["relay_depth"][i] += 1
        for row in t.get("relay_polylines") or []:
            i = self._local_piece_of(row["group_re"])
            pts = row["polyline_um"]
            if not all(cut.lo(i) - EPS <= p[cut.ax] <= cut.hi(i) + EPS for p in pts):
                rep["polylines_dropped"].append(row["group_re"])
                continue
            rr = copy.deepcopy(row)
            rr["polyline_um"] = [cut.sh(p, i) for p in pts]
            T[i].setdefault("relay_polylines", []).append(rr)
            rep["polylines"][i] += 1
        for k, v in sorted((t.get("relay_sites") or {}).items()):
            head = k.split(".")[0]
            bus = head[len("u_bin_"):] if head.startswith("u_bin_") else head[len("u_bout_"):] if head.startswith("u_bout_") else None
            if bus is not None and bus in self.bus_piece:
                i = self.bus_piece[bus]
            else:
                i = cut.ppiece(v, f"{self.tn} relay site {k}")
            if not (cut.lo(i) - EPS <= v[cut.ax] <= cut.hi(i) + EPS):
                rep["sites_dropped"] += 1
                continue
            T[i].setdefault("relay_sites", {})[k] = cut.sh(v, i)
            rep["sites"][i] += 1
        # relay_split (KV-C17 reset legs: {flop: <inst>.<reg>, clones: [{name, sinks}]}): the row follows the instance of its
        # flop; a row whose flop or any sink lives in another piece (or in no known instance) is dropped and reported, and
        # the reset-leg solver re-derives it on the pieces (OPUS-FIX-KV-PV-SINKSPREAD-R2 11-23)
        rep.setdefault("relay_split", [0] * self.n); rep.setdefault("relay_split_dropped", [])
        def _pc(name):
            # a bound-netlist name: u_<content> (the bind prefix) or u_y_xd_<content>_<port>_<k>_<j> (a relay_depth
            # stage of that content's port); the row lives where its content lives
            base = name.split(".")[0]
            cands = [base]
            if base.startswith("u_y_xd_"):
                cands += [c for c in sorted(self.content_piece, key=len, reverse=True) if base[7:].startswith(c + "_")][:1]
            elif base.startswith("u_"):
                cands.append(base[2:])
            for c in cands:
                try:
                    return self._local_piece_of(c)
                except SplitError:
                    pass
            return None
        for row in t.get("relay_split") or []:
            i = _pc(row["flop"])
            ps = {_pc(sk) for c in row.get("clones") or [] for sk in c.get("sinks") or [] if not sk.startswith(row["flop"])}
            if i is None or ps - {i}:
                rep["relay_split_dropped"].append(row["flop"])
                continue
            T[i].setdefault("relay_split", []).append(copy.deepcopy(row))
            rep["relay_split"][i] += 1
        for row in t.get("reset_replicate") or []:
            for i in range(self.n):
                if not T[i].get("hard_cores"):
                    continue
                rr = copy.deepcopy(row)
                if "driver" in rr:
                    rr["driver_re"] = re.sub(r"\\d\+|[0-9]+", r"\\d+", re.escape(rr.pop("driver")))
                rr["optional"] = True
                T[i].setdefault("reset_replicate", []).append(rr)
                rep["reset_replicate"].append(dict(piece=i, driver_re=rr["driver_re"]))

    def _local_piece_of(self, inst):
        """piece of a type-local content instance (content rows, then the spec content rules)"""
        if inst in self.content_piece:
            return self.content_piece[inst]
        rules = [(re.compile(rx), int(i)) for rx, i in self.ev.spec.get("contents", {}).get(self.tn, [])]
        v = next((i for rx, i in rules if rx.fullmatch(inst)), None)
        if v is None:
            raise SplitError(f"{self.tn}: instance {inst} has no piece")
        return v

    def _reanchor(self, r, bw, reach):
        """a leg whose face end does not sit in its bus's port-window piece (stale row: the port window moved after
        the chain was drawn) is redrawn from the actual window point: L route (along the face first), the same
        station count evenly spaced, more stations only when a hop would exceed reach (reported)"""
        bus = r["conn"][4:]
        ends = []
        if str(r.get("launch", "")).startswith("face"):
            ends.append(("from_um", bus if bw[bus]["dir"] == "in" else None))
        m = re.match(r"^bus (\w+)$", str(r.get("launch", "")))
        if m:
            ends.append(("from_um", m.group(1)))
        if str(r.get("capture", "")).startswith("face"):
            ends.append(("to_um", bus))
        fix = []
        for k, b in ends:
            if b is None or b not in self.bus_piece:
                continue
            if self.cut.ppiece(r[k]) != self.bus_piece[b]:
                fix.append((k, self._face_point(b)))
        if not fix:
            return r
        r = copy.deepcopy(r)
        old = dict(from_um=r["from_um"], to_um=r["to_um"], n=len(r["regs_um"]))
        for k, p in fix:
            r[k] = [rnd(p[0], 3), rnd(p[1], 3)]
        A, B = r["from_um"], r["to_um"]
        on_ew = min(A[0], self.W - A[0]) < 2.0
        corner = [B[0], A[1]] if on_ew else [A[0], B[1]]
        poly = [A, corner, B]
        segs = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(poly, poly[1:])]
        Ltot = sum(segs)
        n = max(len(r["regs_um"]), math.ceil(Ltot / (reach - 8.64)) - 1)
        regs = []
        for k in range(1, n + 1):
            d = Ltot * k / (n + 1)
            for (a, b), sl in zip(zip(poly, poly[1:]), segs):
                if d <= sl or sl == segs[-1] and (a, b) == (poly[-2], poly[-1]):
                    f = d / sl if sl else 0.0
                    regs.append([rnd(a[0] + (b[0] - a[0]) * f, 3), rnd(a[1] + (b[1] - a[1]) * f, 3)])
                    break
                d -= sl
        r["regs_um"] = regs
        r["note"] = (f"{self.ev.tag}: face end re-anchored on the bus port window ({[k for k, _ in fix]}; stale "
                     f"{old['from_um']}->{old['to_um']}), {old['n']} -> {n} stations evenly on an L route | "
                     + r.get("note", ""))
        self.rep.setdefault("legs_reanchored", []).append(dict(conn=r["conn"], ends=[k for k, _ in fix], old=old,
                                                               new=dict(from_um=A, to_um=B, n=n)))
        return r

    def _fold_x(self, p, q, c, x0, reach):
        """x on the cut line c with |p -> (x, c)| and |(x, c) -> q| both <= reach (Manhattan), nearest x0; None if none"""
        ax = self.cut.ax
        r1 = reach - abs(c - float(p[ax]))
        r2 = reach - abs(float(q[ax]) - c)
        if r1 < 0 or r2 < 0:
            return None
        L = self.W if ax == 1 else self.H
        lo = max(float(p[1 - ax]) - r1, float(q[1 - ax]) - r2, 8.64)
        hi = min(float(p[1 - ax]) + r1, float(q[1 - ax]) + r2, L - 8.64)
        lo, hi = lo + 2 * G, hi - 2 * G           # room for the window grid snap
        if lo > hi:
            return None
        return rnd(round(min(hi, max(lo, x0)) / G) * G, 3)

    # -------------------------------------------------------------- clock
    def _clock(self):
        t, cut, T = self.t, self.cut, self.T
        ck = t.get("clock") or {}
        known = {"tap_um", "layer", "insertion_ps", "insertion_tol_ps", "tap_pitch_um", "tap_edge_y_um", "taps",
                 "tap_landing_seam", "tap_landing_seam_before_reset",
                 "core_taps", "edge_clocks", "landing_contract", "added_taps", "tap_mode", "sink_sites_um",
                 "reach_fix_sinks", "tap_radius_um", "tap_max_sinks", "tap_target_sinks", "die_islands_um",
                 "keepouts_um", "sink_bins_file", "landing_ring_wreg", "landing_local_resets"} | CLOCK_COPY_KEYS | \
                {"start_capture_um", "reserved_sites_um"}
        drop = set(self.ev.spec.get("drop_clock_keys") or [])
        unk = set(ck) - known - drop
        if unk:
            raise SplitError(f"{self.tn}: unhandled clock keys {sorted(unk)} (a START / raw transport key can only be "
                             f"dropped for re-derivation: spec drop_clock_keys)")
        if ck.get("tap_mode") not in (None, "grid", "grid+explicit", "density", "explicit"):
            raise SplitError(f"{self.tn}: clock.tap_mode {ck.get('tap_mode')} not handled")
        dropped_keys = sorted(drop & set(ck))
        if dropped_keys:
            self.rep["clock_keys_dropped"] = dropped_keys
        import schema as S
        P = S.Plan(self.ev.raw, None)
        grid = S._grid_taps(P, self.tn)
        added = ck.get("added_taps") or []
        self.tapmap = [dict() for _ in range(self.n)]
        for i in range(self.n):
            c = T[i]["clock"] = {k: copy.deepcopy(v) for k, v in ck.items()
                                 if k not in ("taps", "edge_clocks", "landing_contract", "added_taps", "sink_sites_um",
                                              "reach_fix_sinks", "tap_um", "tap_edge_y_um", "die_islands_um",
                                              "keepouts_um", "sink_bins_file", "landing_ring_wreg",
                                              "landing_local_resets", "start_capture_um", "reserved_sites_um")
                                 and k not in drop}
            for k in ("die_islands_um", "keepouts_um"):
                if k in ck:
                    # a reservation / keep-out rect is kept on every piece it touches (clipped: the part inside)
                    rr = []
                    for r in ck[k]:
                        q = cut.clip_rect(r, i)
                        if q is not None:
                            rr.append(cut.shr(q, i))
                            if q[cut.ax] > r[cut.ax] + EPS or q[cut.ax + 2] < r[cut.ax + 2] - EPS:
                                self.rep.setdefault("clock_rects_clipped", []).append(dict(key=k, rect=r, piece=i))
                    c[k] = rr
            if "sink_bins_file" in ck:
                self.sink_bins = getattr(self, "sink_bins", None) or self._load_sink_bins(ck["sink_bins_file"])
                c["sink_bins_file"] = ("__PIECE__", i)
            centre = [rnd(round(v / 2 / 8.64) * 8.64) for v in T[i]["outline_um"]]
            if "tap_um" in ck:
                c["tap_um"] = (cut.sh(ck["tap_um"], i) if cut.ppiece(ck["tap_um"]) == i else centre)
            self._clock_sites(ck, c, i)
            if "tap_edge_y_um" in ck and "tap_edge_y_um" not in drop:
                if cut.ax == 0:
                    c["tap_edge_y_um"] = list(ck["tap_edge_y_um"])
                else:
                    h = T[i]["outline_um"][1]
                    e = [rnd(y - cut.lo(i)) for y in ck["tap_edge_y_um"] if cut.lo(i) - EPS <= y <= cut.hi(i) + EPS]
                    c["tap_edge_y_um"] = e or [rnd(21.6 if i < self.n - 1 else h - 21.6)]
            c["taps"] = []
            for tp in ck.get("taps", []):
                s = self._core_tap_piece(tp) if tp.get("kind") == "core" else None
                if s is None:
                    s = cut.ppiece(tp["xy"], f"{self.tn} core tap {tp['name']}")
                if s == i:
                    c["taps"].append(copy.deepcopy(tp) | {"xy": cut.sh(tp["xy"], i)})
            for k in ("sink_sites_um", "reach_fix_sinks"):
                if k in ck:
                    c[k] = [cut.sh(p[:2], i) + list(p[2:]) for p in ck[k] if cut.ppiece(p, f"{self.tn} {k}") == i]
        if ck.get("tap_mode") == "explicit":
            self._explicit_taps(ck)
        else:
            self._grid_added_taps(ck, grid, added)
        # edge clocks by bus
        self._clock_rest(ck)

    def _clock_sites(self, ck, c, i):
        """clock.start_capture_um / clock.reserved_sites_um of piece i (FABLE-FIX-HEAD-LEP0N-R6 11-21, HEAD gen-mode
        types).  The START capture site keeps its offset from the type tap (c["tap_um"] is the piece tap: the base tap
        when inside, else the piece centre).  A reserved site row ({rect_um, kind, route_layers}: a die clock-tree cell
        site or a ring bank) goes to the piece that holds its rect, in the piece frame; a clock cell site cannot be
        clipped, so a rect across a cut fails closed (re-site it first: clksite_resite.py)."""
        cut = self.cut
        # spec drop_clock_keys also drops these two (KV pv x 1080: the die clock spine sites sit ON the cut, 15 to 35
        # rects per type straddle it; the D28 v3 row drops them for re-derivation by the die clock event)
        drop = set((getattr(self.ev, "spec", None) or {}).get("drop_clock_keys") or [])
        ck = {k: v for k, v in ck.items() if k not in drop}
        if "start_capture_um" in ck:
            if "tap_um" not in ck:
                raise SplitError(f"{self.tn}: clock.start_capture_um without clock.tap_um")
            c["start_capture_um"] = [rnd(float(c["tap_um"][k]) + float(ck["start_capture_um"][k]) - float(ck["tap_um"][k]))
                                     for k in (0, 1)]
        if "reserved_sites_um" in ck:
            c["reserved_sites_um"] = [
                copy.deepcopy(r) | {"rect_um": cut.shr(r["rect_um"], i)} for r in ck["reserved_sites_um"]
                if cut.rect_piece(r["rect_um"], f"{self.tn} clock.reserved_sites_um {r.get('kind')}") == i]

    def _id_straps(self):
        """type id_straps (FABLE-FIX-HEAD-LEP0N-R6 11-21, HEAD strap_rst_ph): an ID-only strap is tied at the parent
        per partition and read by the reset / START entry of the partition, so EVERY piece keeps the row (the piece
        partitions follow their base partition's id_straps values).  A site inside the piece moves to the piece frame;
        a site outside it is re-seated at the same distance from the nearer type edge along the cut axis (the cut is on
        the plan lattice, so the pin stays on its layer track), reported in rep["id_strap_sites_reseated"]."""
        rows = self.t.get("id_straps")
        if rows is None:
            return
        cut, L = self.cut, self.cut.L
        for i in range(self.n):
            out = []
            for r in rows:
                q = copy.deepcopy(r)
                sites = []
                for s in r.get("sites_um") or []:
                    a = float(s[cut.ax])
                    if cut.lo(i) - EPS <= a <= cut.hi(i) + EPS:
                        sites.append(cut.sh(s, i))
                        continue
                    o = list(s)
                    o[cut.ax] = rnd(a if a <= L - a else cut.ext(i) - (L - a))
                    if not EPS < o[cut.ax] < cut.ext(i) - EPS:
                        raise SplitError(f"{self.tn}: id strap {r['name']} site {s} does not fit piece {i}")
                    sites.append(o)
                    self.rep.setdefault("id_strap_sites_reseated", []).append(
                        dict(piece=self.tnames[i], strap=r["name"], base=list(s), site=o))
                if "sites_um" in r:
                    q["sites_um"] = sites
                out.append(q)
            self.T[i]["id_straps"] = out

    def _reset_start_exports(self):
        """type private_reset_start_exports / reset_start_raw_exports (HEAD-START prep, head_reset_exports.py): the flag
        goes to every piece.  The export rows name relay instances of the whole-type reset relay tree, which every piece
        builds anew, so they are never copied: they can only be dropped for re-derivation (spec drop_type_keys), like
        the clock START keys (spec drop_clock_keys)."""
        t = self.t
        drop = set(self.ev.spec.get("drop_type_keys") or [])
        bad = drop - {"reset_start_raw_exports"}
        if bad:
            raise SplitError(f"{self.tn}: spec drop_type_keys {sorted(bad)}: only reset_start_raw_exports can be dropped")
        if "reset_start_raw_exports" in t:
            if "reset_start_raw_exports" not in drop:
                raise SplitError(f"{self.tn}: reset_start_raw_exports names the whole-type reset relay tree: it can only "
                                 f"be dropped for re-derivation per piece (spec drop_type_keys)")
            self.rep["type_keys_dropped"] = ["reset_start_raw_exports"]
        if "private_reset_start_exports" in t:
            for i in range(self.n):
                self.T[i]["private_reset_start_exports"] = copy.deepcopy(t["private_reset_start_exports"])

    def _explicit_taps(self, ck):
        """clock.tap_mode explicit (FLOW-STRIPBODY-1121; S81 slice types): every table tap goes to the piece that holds
        it (shifted, slid clear_um inside a new cut edge), renamed clk, clk_t1, .. in the old order per piece (the
        names taps.explicit_tap_sites requires); a piece without a tap gets one 'clk' at its centre; core taps
        (kind core) keep their names.  Old names map to the renamed tap (or the nearest tap of the piece)."""
        import schema as S
        cut, T = self.cut, self.T
        for i in range(self.n):
            t2 = T[i]
            clear = S.type_tap_clear(dict(t2, clock=ck))
            w, h = t2["outline_um"]
            core = [tp for tp in t2["clock"]["taps"] if tp.get("kind") == "core"]
            mine = [tp for tp in t2["clock"]["taps"] if tp.get("kind") != "core"]
            out, slid = [], []
            for tp in mine:
                x, y = tp["xy"]
                x2, y2 = min(max(x, clear), w - clear), min(max(y, clear), h - clear)
                if (x2, y2) != (x, y):
                    slid.append(tp["name"])
                if any(abs(x2 - a) < clear - 1e-8 and abs(y2 - b) < clear - 1e-8 for a, b in
                       [q["xy"] for q in out]):
                    self.rep.setdefault("taps_dropped", {}).setdefault(self.tnames[i], []).append(tp["name"])
                    continue
                q = copy.deepcopy(tp)
                q["name"] = "clk" if not out else f"clk_t{len(out)}"
                q["xy"] = [rnd(x2), rnd(y2)]
                self.tapmap[i][tp["name"]] = q["name"]
                out.append(q)
            if not out:
                out = [dict(name="clk", xy=[rnd(round(w / 2 / 8.64) * 8.64), rnd(round(h / 2 / 8.64) * 8.64)])]
            t2["clock"]["taps"] = out + core
            for tp in ck.get("taps", []):
                if tp.get("kind") == "core" or tp["name"] in self.tapmap[i]:
                    continue
                pp = cut.sh(list(tp["xy"]), i) if cut.ppiece(tp["xy"]) == i else None
                ref = pp or [w / 2, h / 2]
                self.tapmap[i][tp["name"]] = min(out, key=lambda q: abs(q["xy"][0] - ref[0]) + abs(q["xy"][1] - ref[1]))["name"]
            if slid:
                self.rep.setdefault("taps_slid", {})[self.tnames[i]] = slid
            self.rep.setdefault("taps", {})[self.tnames[i]] = dict(explicit=len(out), core=len(core))
        self.rep["old_grid_taps"] = 0

    def _grid_added_taps(self, ck, grid, added):
        import schema as S
        cut, T = self.cut, self.T
        # grid taps of each piece, then the added taps in their old order, renamed after the piece grid
        sub = copy.deepcopy(self.ev.raw)
        for i in range(self.n):
            sub["partition_types"][self.tnames[i] + "__probe"] = dict(T[i], hard=False)
        P2 = S.Plan(sub, None)
        for i in range(self.n):
            g = S._grid_taps(P2, self.tnames[i] + "__probe")
            mine = [a for a in added if cut.ppiece(a["xy"], f"{self.tn} added tap {a['name']}") == i]
            # taps.grid_explicit_sites legality in the piece: clear of the (new) outline, of the piece grid taps and
            # of the placement boxes; an added tap at a cut slides inward, one on a grid tap is dropped (the grid tap
            # serves its sinks)
            from placement_obstacles import placement_boxes
            clear = S.TAP_CLEAR_UM
            w, h = T[i]["outline_um"]
            boxes = list(placement_boxes(T[i], halo=clear).values())
            taken = [(x, y) for _, x, y in g]
            kept, dropped = [], []
            for a in mine:
                x, y = cut.sh(a["xy"], i)
                x = min(max(x, clear), w - clear)
                y = min(max(y, clear), h - clear)
                if any(abs(x - p) < clear and abs(y - q) < clear for p, q in taken) or \
                        any(b0 < x < b2 and b1 < y < b3 for b0, b1, b2, b3 in boxes):
                    dropped.append(a["name"])
                    continue
                kept.append((a, [rnd(x), rnd(y)]))
                taken.append((x, y))
            mine = [a for a, _ in kept]
            T[i]["clock"]["added_taps"] = [dict(name=f"clk_t{len(g) + k}", xy=xy) for k, (a, xy) in enumerate(kept)]
            sites = [(n_, x, y) for n_, x, y in g] + [(f"clk_t{len(g) + k}", xy[0], xy[1]) for k, (a, xy) in enumerate(kept)]
            for k, (a, xy) in enumerate(kept):
                self.tapmap[i][a["name"]] = f"clk_t{len(g) + k}"
            # old grid taps and dropped added taps: the nearest tap of the piece (landing pins' source_clock_tap)
            for n_, x0, y0 in [(n_, x, y) for n_, x, y in grid] + [(a["name"], *a["xy"]) for a in added]:
                if n_ in self.tapmap[i]:
                    continue
                p = cut.sh([x0, y0], i)
                self.tapmap[i][n_] = min(sites, key=lambda s_: abs(s_[1] - p[0]) + abs(s_[2] - p[1]))[0]
            if dropped:
                self.rep.setdefault("taps_dropped", {})[self.tnames[i]] = dropped
            self.rep.setdefault("taps", {})[self.tnames[i]] = dict(grid=len(g), added=len(mine))
            if not added and "added_taps" in T[i]["clock"] and not ck.get("added_taps"):
                del T[i]["clock"]["added_taps"]
        old_grid = {n_: (x, y) for n_, x, y in grid}
        self.rep["old_grid_taps"] = len(old_grid)

    def _clock_rest(self, ck):
        cut, T = self.cut, self.T
        for i in range(self.n):
            T[i]["clock"]["edge_clocks"] = []
        for e in ck.get("edge_clocks", []):
            m = re.match(r"^fclk_in_(.*)$", e["port"])
            if m and COLL_PIN.match(e["port"]):
                s = cut.ppiece(e["tap_um"], f"{self.tn} edge clock {e['port']}")
            elif m:
                s = self.bp(m.group(1))
            else:
                raise SplitError(f"{self.tn}: edge clock {e['port']} not handled")
            T[s]["clock"]["edge_clocks"].append(copy.deepcopy(e) | {"tap_um": cut.sh(e["tap_um"], s)})
        if "edge_clocks" not in ck:
            for i in range(self.n):
                del T[i]["clock"]["edge_clocks"]
        if "landing_ring_wreg" in ck:
            wr = ck["landing_ring_wreg"]
            for i in range(self.n):
                bs = [b for b in wr.get("buses", []) if self.bp(b) == i]
                if bs:
                    import clock_landings as CL
                    T[i]["clock"]["landing_ring_wreg"] = CL.ring_wreg_subset(wr, bs)
        self._landing_contract(ck.get("landing_contract"))
        if "landing_local_resets" in ck:
            self._local_resets(ck["landing_local_resets"])

    def _local_resets(self, rows):
        """clock.landing_local_resets (DIE-HEAD-38 R1 copies; S81 J7 START forms, FLOW-STRIPBODY-R2): a copy whose site xy_um
        lies in the keep piece stays there (shifted to the piece frame) with its consumers; a consumer landing of a bus
        (u_cland_<kind>_<bus>) must sit in the bus's piece and the count origin (u_cland_origin) in the keep piece, else
        the copy would drive across a cut: fail closed.  A copy sited in another piece is DROPPED and reported: it tapped
        the deep whole-type reset tree (raw depth 9 on lepe_mu_C t1) to bring a same-cycle reset to far face flops, and a
        cut-off piece builds its own shallow tree (no relay of that depth: bind EMIT 'raw has no registered wavefront
        driver'); its landings take the piece's own reset, reach judged by G0 R-REACH-5.  The raw relay name of a kept copy
        is re-picked by the bind (LOCAL-RESET-RAW-1); clock.reset_tree_anchor is a spec drop_clock_keys re-derivation."""
        cut, T = self.cut, self.T
        buses = sorted(self.bus_piece, key=len, reverse=True)
        out = [[] for _ in range(self.n)]
        for r in rows:
            i = cut.ppiece(r["xy_um"], f"{self.tn} landing_local_resets {r.get('name')}")
            for c in r.get("consumers") or []:
                if c == "u_cland_origin":
                    want = self.keep
                else:
                    b = next((b for b in buses if c.endswith("_" + b) and c.startswith("u_cland_")), None)
                    want = self.bp(b) if b is not None else i
                if want != i:
                    raise SplitError(f"{self.tn}: landing_local_resets {r.get('name')} at {r['xy_um']} (piece {i}) has "
                                     f"consumer {c} in piece {want}")
            if i != self.keep:
                self.rep.setdefault("local_resets_dropped", {}).setdefault(self.tnames[i], []).append(r.get("name"))
                continue
            out[i].append(copy.deepcopy(r) | {"xy_um": cut.sh(r["xy_um"], i)})
        for i in range(self.n):
            if out[i]:
                T[i]["clock"]["landing_local_resets"] = out[i]
        self.rep["local_resets"] = {self.tnames[i]: [r["name"] for r in out[i]] for i in range(self.n) if out[i]}

    def _load_sink_bins(self, path):
        import taps
        d = json.loads(taps.input_path(path, self.ev.plan_dir).read_text())
        out = [dict(d, bins=[], note=f"{self.ev.tag}: piece {i} of {path} (bins by centre, piece frame)")
               for i in range(self.n)]
        for b in d["bins"]:
            i = self.cut.ppiece(b[:2], f"{self.tn} sink bin")
            out[i]["bins"].append(self.cut.sh(b[:2], i) + list(b[2:]))
        for i in range(self.n):
            out[i]["n"] = sum(int(b[2]) for b in out[i]["bins"]) if all(len(b) > 2 for b in out[i]["bins"]) else d.get("n")
            out[i]["type"] = self.tnames[i]
        return out

    def _landing_contract(self, lc):
        if lc is None:
            return
        cut, T = self.cut, self.T
        known = {"pins", "bands", "base_type", "registered_monitor", "physical_qualified", "collector_tree",
                 "collector_root_node", "collector_local_sources", "collector_children", "forwarded_clock_only_inputs", "collector_root_xy",
                 "native_stage_groups", "monitor"}
        unk = set(lc) - known
        if unk:
            raise SplitError(f"{self.tn}: unhandled landing_contract keys {sorted(unk)}")
        head = lc.get("monitor") == "region"
        if head and not self.ev.spec.get("landing_recompose"):
            # HEAD region-monitor form (per-bus sideband pins, clock_landing_plan.compose monitor="region"): pins, bands,
            # local sources and child rows of the EXISTING buses follow their bus; the rows of the new cut buses, the relay
            # pins and each piece's root node are derived data written by the landing compose after the split.
            raise SplitError(f"{self.tn}: region-monitor landing contract (HEAD): the cut-bus rows are derived by the "
                             f"landing compose; set spec landing_recompose and re-compose the pieces after the split")
        L = []
        for i in range(self.n):
            d = {k: copy.deepcopy(v) for k, v in lc.items() if k not in ("pins", "bands", "collector_tree",
                                                                       "collector_local_sources", "collector_children",
                                                                       "native_stage_groups")}
            d["base_type"] = self.tnames[i]
            d["pins"], d["bands"] = [], {}
            d["collector_local_sources"], d["collector_children"] = [], []
            d["collector_tree"] = copy.deepcopy(lc.get("collector_tree"))     # republished after the split
            if "collector_root_xy" in lc:      # the up-link site: kept (shifted) in the piece that holds it, else dropped
                if cut.ppiece(lc["collector_root_xy"]) == i:
                    d["collector_root_xy"] = cut.sh(lc["collector_root_xy"], i)
                else:
                    d.pop("collector_root_xy", None)
            T[i]["clock"]["landing_contract"] = d
            L.append(d)
        self._native_stage_groups(lc.get("native_stage_groups"), L)
        self.band_clip = []
        busnames = {b["name"] for b in (getattr(self, "t", None) or {}).get("buses", [])}
        for p in lc.get("pins", []):
            if head and p["name"].startswith("rst_start_raw_"):
                continue                # raw reset START exports are re-derived per piece (head_reset_exports.py)
            m = LAND_PIN.match(p["name"])
            cm = COLL_PIN.match(p["name"])
            if cm or p["name"] in START_PINS:
                s = cut.ppiece(p["xy_um"], f"{self.tn} pin {p['name']}")
            elif m:
                s = self.bp(m.group(2))
            elif HEAD_BUS_PIN.match(p["name"]) and HEAD_BUS_PIN.match(p["name"]).group(2) in busnames:
                s = self.bp(HEAD_BUS_PIN.match(p["name"]).group(2))      # HEAD per-bus sideband pin: follows its bus
            elif HEAD_BUS_PIN.match(p["name"]) and p["name"].startswith("rst_start_raw_"):
                s = cut.ppiece(p["xy_um"], f"{self.tn} pin {p['name']}")  # numbered raw reset START export: by position
            else:
                raise SplitError(f"{self.tn}: landing pin {p['name']} not handled")
            q = copy.deepcopy(p) | {"xy_um": cut.sh(p["xy_um"], s)}
            if "native_entry_reference_um" in q:
                q["native_entry_reference_um"] = cut.sh(q["native_entry_reference_um"], s)
            if p["name"] in START_PINS and s != self.keep:
                # the region origin (keep piece) holds the START pins: same in-piece offset, moved into the keep piece
                lim = T_ext = cut.ext(self.keep)
                for k in ("xy_um", "native_entry_reference_um"):
                    if k in q:
                        v = q[k][cut.ax]
                        q[k][cut.ax] = rnd(v if s < self.keep else T_ext - (cut.ext(s) - v))
                        if not 0 <= q[k][cut.ax] <= lim:
                            raise SplitError(f"{self.tn}: START pin {p['name']} does not fit the keep piece")
                q["note"] = (q.get("note", "") + f" | {self.ev.tag}: moved from piece {s} to the region origin piece "
                             f"{self.keep} (same in-piece offset)").lstrip(" |")
                self.rep.setdefault("start_pins_moved", []).append(dict(pin=p["name"], from_piece=s, xy=q["xy_um"]))
                s = self.keep
            if "source_clock_tap" in q:
                q["source_clock_tap"] = self.tapmap[s].get(q["source_clock_tap"], q["source_clock_tap"])
            if "source_clock_port" in q:        # HEAD forwarded-clock pins name their source tap port
                q["source_clock_port"] = self.tapmap[s].get(q["source_clock_port"], q["source_clock_port"])
            L[s]["pins"].append(q)
        # a pin that follows its bus into a piece but sat just across the cut (beside a window near the cut) is
        # nudged inward along the cut axis on a 0.96-um step, clear of the other landing pins of its layer
        for s in range(self.n):
            ext, pins = cut.ext(s), L[s]["pins"]
            for q in pins:
                v = q["xy_um"][cut.ax]
                if PIN_MARGIN - 1e-6 <= v <= ext - PIN_MARGIN + 1e-6:
                    continue
                if head and 0.0 <= v <= ext and ((s == 0 and v < PIN_MARGIN) or (s == self.n - 1 and v > ext - PIN_MARGIN)):
                    continue            # HEAD: a sideband pin on the type's OUTER face abuts its neighbour's pin: never moved
                used = {(x["layer"], round(x["xy_um"][1 - cut.ax], 3), round(x["xy_um"][cut.ax], 2))
                        for x in pins if x is not q}
                step = -PIN_STEP if v > ext / 2 else PIN_STEP
                w = v
                for _ in range(400):
                    w = rnd(w + step)
                    if PIN_MARGIN <= w <= ext - PIN_MARGIN and \
                            not any((q["layer"], round(q["xy_um"][1 - cut.ax], 3)) == u[:2] and abs(u[2] - w) < 0.5
                                    for u in used):
                        break
                else:
                    raise SplitError(f"{self.tn}: landing pin {q['name']} has no free site inside piece {s}")
                q["xy_um"][cut.ax] = w
                if "native_entry_reference_um" in q:
                    q["native_entry_reference_um"][cut.ax] = w
                q["note"] = (q.get("note", "") + f" | {self.ev.tag}: nudged {v:.3f} -> {w:.3f} into piece {s} "
                             f"(its bus sits in this piece)").lstrip(" |")
                self.rep.setdefault("pins_nudged", []).append(dict(pin=q["name"], piece=s, old=v, new=w))
        # seam child monitor rings (bands monitor_<index>) follow their child
        cidx, cnt = {}, [0] * self.n
        for ch in ([] if head else lc.get("collector_children", [])):
            s = cut.ppiece(ch["xy_um"], f"{self.tn} collector child {ch['part']}")
            cidx[int(ch["index"])] = (s, cnt[s])
            cnt[s] += 1
        for bus, b in (lc.get("bands") or {}).items():
            mm = re.match(r"^monitor_(\d+)$", bus)
            if mm:
                s, k = cidx[int(mm.group(1))]
                bb = copy.deepcopy(b)
                r = list(b["rect_um"])
                lo, hi = cut.lo(s), cut.hi(s)
                span = r[cut.ax + 2] - r[cut.ax]
                if self.ev.spec.get("band_reshape") and (r[cut.ax] < lo - EPS or r[cut.ax + 2] > hi + EPS) \
                        and span <= hi - lo + EPS:
                    # FLOW-STRIPBODY-1121: a monitor ring band across a strip cut slides (same size) into its child's piece
                    a0 = min(max(r[cut.ax], lo), hi - span)
                    r[cut.ax], r[cut.ax + 2] = rnd(a0, 4), rnd(a0 + span, 4)
                    self.band_clip.append(dict(bus=bus, how="moved", old=b["rect_um"], new=r))
                    bb["resize"] = (bb.get("resize", "") + f" | {self.ev.tag}: moved into piece {s}").lstrip(" |")
                    b = dict(b, rect_um=r)
                bb["rect_um"] = cut.shr(b["rect_um"], s)
                if cut.rect_piece(b["rect_um"], f"{self.tn} band {bus}") != s:
                    raise SplitError(f"{self.tn}: monitor band {bus} is not in its child's piece {s}")
                if "instance" in bb:
                    bb["instance"] = f"u_cland_monitor_{k}"
                L[s]["bands"][f"monitor_{k}"] = bb
                continue
            s = self.bp(bus)
            bb = copy.deepcopy(b)
            r = b["rect_um"]
            lo, hi = cut.lo(s), cut.hi(s)
            if r[cut.ax] < lo - EPS or r[cut.ax + 2] > hi + EPS:
                rr = list(r)
                rr[cut.ax], rr[cut.ax + 2] = max(r[cut.ax], lo), min(r[cut.ax + 2], hi)
                old_a = (r[2] - r[0]) * (r[3] - r[1])
                new_a = (rr[2] - rr[0]) * (rr[3] - rr[1])
                need = float(b.get("area_reserve_um2", 0.0))
                how = "clipped"
                if new_a < need - EPS:
                    # too little area left on the bus side: slide the whole band into the piece (same size)
                    span = r[cut.ax + 2] - r[cut.ax]
                    if span > hi - lo - 2 * 8.64 and self.ev.spec.get("band_reshape"):
                        # FLOW-STRIPBODY-1121 (spec band_reshape): a thin strip piece cannot take the band at its
                        # height: keep the part inside the piece and widen it along the cut until the reserve fits
                        rr = list(r)
                        rr[cut.ax], rr[cut.ax + 2] = max(r[cut.ax], lo), min(r[cut.ax + 2], hi)
                        alen = rr[cut.ax + 2] - rr[cut.ax]
                        if alen < 8.64:
                            rr[cut.ax], rr[cut.ax + 2] = lo, hi
                            alen = hi - lo
                        cx = 1 - cut.ax
                        CL = self.W if cx == 0 else self.H
                        width = max(r[cx + 2] - r[cx], need / alen)
                        if width > CL - EPS:
                            raise SplitError(f"{self.tn}: band {bus} reserve {need:.1f} um2 does not fit piece {s}")
                        c0 = 0.5 * (r[cx] + r[cx + 2]) - width / 2
                        c0 = min(max(c0, 0.0), CL - width)
                        rr[cx], rr[cx + 2] = rnd(c0, 4), rnd(c0 + width, 4)
                        new_a, how = alen * width, "reshaped"
                    elif span > hi - lo - 2 * 8.64:
                        raise SplitError(f"{self.tn}: band {bus} {r} neither clips ({new_a:.1f} < reserve {need:.1f} "
                                         f"um2) nor fits piece {s}")
                    if how == "reshaped":
                        pass
                    else:
                      rr = list(r)
                      a0 = min(max(r[cut.ax], lo + 8.64), hi - 8.64 - span)
                      a0 = round(a0 / 0.27) * 0.27 if a0 > lo + 8.64 else a0
                      rr[cut.ax], rr[cut.ax + 2] = rnd(a0, 4), rnd(a0 + span, 4)
                      new_a, how = old_a, "moved"
                self.band_clip.append(dict(bus=bus, how=how, old=r, new=rr, area=[rnd(old_a, 2), rnd(new_a, 2)],
                                           reserve=need))
                bb["rect_um"] = rr
                if how == "clipped" and new_a > 0 and "band_use" in bb:
                    bb["band_use"] = rnd(need / new_a, 4)
                bb["resize"] = (bb.get("resize", "") + f" | {self.ev.tag}: {how} into piece {s}").lstrip(" |")
            bb["rect_um"] = cut.shr(bb["rect_um"], s)
            if "rects_um" in bb:
                bb["rects_um"] = [cut.shr(x, s) for x in bb["rects_um"] if cut.rect_piece(x, f"{self.tn} band {bus}") == s]
            L[s]["bands"][bus] = bb
        self.rep["band_clip"] = self.band_clip

        def shift_status_pins(row, piece, label):
            if "status_pins_xy_um" in row:
                sites = row["status_pins_xy_um"]
                for site in sites:
                    if not cut.lo(piece) - EPS <= site[cut.ax] <= cut.hi(piece) + EPS:
                        raise SplitError(f"{self.tn}: collector {label} status pin {site} outside piece {piece}")
                row["status_pins_xy_um"] = [cut.sh(site, piece) for site in sites]

        for src in lc.get("collector_local_sources", []):
            s = self.bp(src["name"])
            q = copy.deepcopy(src)
            for k in ("xy_um", "pin_xy_um"):
                if k in q:
                    q[k] = cut.sh(q[k], s)
            shift_status_pins(q, s, src["name"])
            if "band" in q:
                q["band"] = copy.deepcopy(L[s]["bands"].get(src["name"], q["band"]))
            L[s]["collector_local_sources"].append(q)
        idx = [0] * self.n
        self.child_map = {}
        if head:
            for ch in lc.get("collector_children", []):
                s = self.bp(ch["bus"])                      # per-bus child row: follows its bus, keeps its names
                q = copy.deepcopy(ch)
                q["xy_um"] = cut.sh(ch["xy_um"], s)
                L[s]["collector_children"].append(q)
            root = lc.get("collector_root_node", "")
            hm = HEAD_BUS_PIN.match(root)
            rp = self.bp(hm.group(2)) if hm and hm.group(2) in busnames else self.keep
            for i in range(self.n):
                L[i]["status"] = "RAW_RECOMPOSE_REQUIRED"
                if i != rp:
                    L[i]["collector_root_node"] = "RAW_RECOMPOSE_REQUIRED"
            self.child_idx, self.croot, self.coll_links, self.relay_links = idx, self.keep, [], []
            self.head_recompose = True
            self.infra_x = rnd(round(((self.W if cut.ax == 1 else self.H) / 2) / 8.64) * 8.64)
            self.rep["landing_recompose"] = dict(root_piece=rp, pins=[len(x["pins"]) for x in L],
                                                 bands=[sorted(x["bands"]) for x in L])
            return
        for ch in lc.get("collector_children", []):
            s = cut.ppiece(ch["xy_um"], f"{self.tn} collector child {ch['part']}")
            q = copy.deepcopy(ch)
            q["xy_um"] = cut.sh(ch["xy_um"], s)
            shift_status_pins(q, s, ch["part"])
            old = int(ch["index"])
            q["index"] = idx[s]
            q["ready"], q["fault"] = f"cland_dn_ready_{idx[s]}", f"cland_dn_fault_{idx[s]}"
            self.child_map[old] = (s, idx[s])
            idx[s] += 1
            L[s]["collector_children"].append(q)
        # collector child pins renumbered with their child
        for i in range(self.n):
            for p in L[i]["pins"]:
                cm = COLL_PIN.match(p["name"])
                if cm and p["name"].startswith(("cland_dn_", "fclk_in_cland_dn_")):
                    old = int(re.search(r"(\d+)$", p["name"]).group(1))
                    s, k = self.child_map[old]
                    if s != i:
                        raise SplitError(f"{self.tn}: pin {p['name']} in piece {i}, its child in piece {s}")
                    p["name"] = re.sub(r"\d+$", str(k), p["name"])
            for e in T[i]["clock"].get("edge_clocks", []):
                if e["port"].startswith("fclk_in_cland_dn_"):
                    old = int(re.search(r"(\d+)$", e["port"]).group(1))
                    e["port"] = "fclk_in_cland_dn_%d" % self.child_map[old][1]
        self.child_idx = idx
        # up pins: on the keep piece only (it keeps the parent link)
        up = {cut.ppiece(p["xy_um"]) for p in lc.get("pins", []) if p["name"].startswith(("cland_up_", "fclk_out_cland_up"))}
        if len(up) > 1:
            raise SplitError(f"{self.tn}: collector up pins in pieces {sorted(up)}")
        # collector ROOT piece: the piece that physically holds the up pins (the parent link cannot move: its hop to
        # the parent is fixed).  Normally the keep piece; with the keep (count origin) piece in the middle of a 3-way
        # split the up pins may sit in an end piece (FABLE-FIX-KV-PV-CUT 11-16): the collector chain then runs
        # towards that piece while the START relay still fans out from the keep piece.
        self.croot = next(iter(up)) if up else self.keep
        # the other pieces: collector children across the cut (same region: no seam clock), each of its neighbour
        # towards the keep piece (a chain when a piece is not adjacent to the keep piece: the neighbour relays it)
        self.coll_links = []
        self.relay_links = []
        order = sorted((i for i in range(self.n) if i != self.croot), key=lambda i: abs(i - self.croot))
        for i in order:
            to_keep = self.croot > i
            nb = i + 1 if to_keep else i - 1
            k = idx[nb]
            idx[nb] += 1
            # pin sites: on the cut face shared with the neighbour towards the keep piece, mid-span
            mid = rnd(round(((self.W if cut.ax == 1 else self.H) / 2) / 8.64) * 8.64)
            up_xy = [0.0, 0.0]
            up_xy[cut.ax] = rnd(cut.ext(i) - 2.656) if to_keep else 2.656
            up_xy[1 - cut.ax] = mid
            dn_xy = [0.0, 0.0]
            dn_xy[cut.ax] = 2.656 if to_keep else rnd(cut.ext(nb) - 2.656)
            dn_xy[1 - cut.ax] = mid
            L[i]["pins"] += [dict(name="cland_up_ready", dir="out", kind="ctl", layer="M7", xy_um=list(up_xy), epoch=False),
                             dict(name="cland_up_fault", dir="out", kind="ctl", layer="M7",
                                  xy_um=[up_xy[0] + (2.496 if cut.ax == 1 else 0), up_xy[1] + (0 if cut.ax == 1 else 2.496)],
                                  epoch=False)]
            L[nb]["pins"] += [
                dict(name=f"cland_dn_ready_{k}", dir="in", kind="ctl", layer="M7", xy_um=list(dn_xy), epoch=False),
                dict(name=f"cland_dn_fault_{k}", dir="in", kind="ctl", layer="M7",
                     xy_um=[dn_xy[0] + (2.112 if cut.ax == 1 else 0), dn_xy[1] + (0 if cut.ax == 1 else 2.112)],
                     epoch=False)]
            L[nb]["collector_children"].append(dict(
                part=None, node=None, xy_um=list(dn_xy), seam=False, index=k, ready=f"cland_dn_ready_{k}",
                fault=f"cland_dn_fault_{k}", tap=None, _piece=i))
            # count-aligned intra-region START relay (clock_landings: origin tx flop -> relay rx flop, 2 counts)
            rx_xy = list(up_xy)
            rx_xy[1 - cut.ax] = rnd(mid - 4.32)
            if self.croot == self.keep:
                L[i]["pins"].append(dict(name="cland_rstart_in", dir="in", kind="ctl", layer="M7", xy_um=rx_xy,
                                         epoch=False))
                self.relay_links.append(dict(child_piece=i, rx_xy=rx_xy))
            self.coll_links.append(dict(child_piece=i, parent_piece=nb, index=k, up_xy=up_xy, dn_xy=dn_xy, rx_xy=rx_xy))
        if self.croot != self.keep:
            # START relay rx pins: every non-keep piece, on its cut face towards the keep piece
            mid = rnd(round(((self.W if cut.ax == 1 else self.H) / 2) / 8.64) * 8.64)
            for i in sorted((i for i in range(self.n) if i != self.keep), key=lambda i: abs(i - self.keep)):
                rx_xy = [0.0, 0.0]
                rx_xy[cut.ax] = rnd(cut.ext(i) - 2.656) if self.keep > i else 2.656
                rx_xy[1 - cut.ax] = rnd(mid - 4.32)
                L[i]["pins"].append(dict(name="cland_rstart_in", dir="in", kind="ctl", layer="M7", xy_um=rx_xy,
                                         epoch=False))
                self.relay_links.append(dict(child_piece=i, rx_xy=rx_xy))
        if self.relay_links:
            mid = rnd(round(((self.W if cut.ax == 1 else self.H) / 2) / 8.64) * 8.64)
            for name, tx, kids in relay_tx_sites(cut, self.keep, [c["child_piece"] for c in self.relay_links], mid, self.tn):
                L[self.keep]["pins"].append(dict(name=name, dir="out", kind="ctl", layer="M7", xy_um=tx,
                                                 epoch=False))
                if name == "cland_rstart_out":
                    self.tx_xy = tx
                else:
                    for c in self.relay_links:
                        if c["child_piece"] in kids:
                            c["tx"] = name
        self.infra_x = rnd(round(((self.W if cut.ax == 1 else self.H) / 2) / 8.64) * 8.64)

    # -------------------------------------------------------------- reset
    def _reset(self):
        t, cut, T = self.t, self.cut, self.T
        rs = t.get("reset")
        if rs is None:
            return
        unk = set(rs) - {"tap_um", "sync_stages", "start_role", "local_taps_um", "obstacle_model", "wavefront_min_depth",
                         "consumer_sites_um", "pin_entry_phase", "inst_taps"}     # pin_entry_phase (HEAD): each piece's own reset entry
        if unk:
            raise SplitError(f"{self.tn}: unhandled reset keys {sorted(unk)}")
        for i in range(self.n):
            r = T[i]["reset"] = copy.deepcopy(rs)
            centre = [rnd(round(v / 2 / 8.64) * 8.64) for v in T[i]["outline_um"]]
            if "tap_um" in rs:
                r["tap_um"] = cut.sh(rs["tap_um"], i) if cut.ppiece(rs["tap_um"]) == i else centre
            if "local_taps_um" in rs:
                r["local_taps_um"] = [cut.sh(p, i) for p in rs["local_taps_um"] if cut.ppiece(p) == i] or [[8.64, 8.64]]
            # consumer_sites_um = the base type's frozen consumer list [tap name, x, y] (reset_tree._taps); its names are the
            # base clock taps, which the split re-derives per piece, so the list is dropped and each piece's reset relays
            # follow its own taps (OPUS-FIX-KV-PV-R5 11-21: kv3_pv / kv3_pv_v8 in the D28 all-16 pv split)
            if r.pop("consumer_sites_um", None) is not None:
                self.rep.setdefault("reset_consumer_sites_dropped", []).append(self.tnames[i])
            # inst_taps (KV-C17 reset legs: {tap: index into local_taps_um, sinks: [inst]}) index the BASE local tap list,
            # which the split re-cuts per piece, so the indices are stale: dropped; the reset-leg solver (reset_leg_plan.py)
            # re-derives them on the pieces (OPUS-FIX-KV-PV-SINKSPREAD-R2 11-23; PV-R7 D28 v3/v3e pieces carry none)
            if r.pop("inst_taps", None) is not None:
                self.rep.setdefault("reset_inst_taps_dropped", []).append(self.tnames[i])

    def _reset_spine_pins(self):
        """reset_spine_pins (bound-only ri_*/rs_* wrapper pins of a reset net, one interior site per bit): the pin goes
        to the piece of the content / hard core its name names (ri_<inst with __ -> _>_rst_n), else to the piece of its
        sites.  A site outside that piece is re-sited by the pin's own rule (nearest the piece's reset tap on the 8.64
        lattice, clear of the piece's hard cores) and reported.
        SPINE-PIN-SPLIT 11-22 (kv3_pv_v3e D28 PORT_BIND extra ri_pv_u_g1_j_rst_n): after the split every piece that holds a
        hard core of the named core's module is its own sink partition of that spine, and the bind names the piece's
        wrapper port after its first such core (ri_<inst with __ -> _>_rst_n, sorted inst names).  A piece that holds such
        cores but did not get the parent pin gets that pin, one site by the same rule (a one-bit pin only)."""
        t, cut, T = self.t, self.cut, self.T
        sp = t.get("reset_spine_pins")
        if sp is None:
            return
        for i in range(self.n):
            T[i]["reset_spine_pins"] = []
        insts = sorted({c["inst"] for c in t.get("contents", [])} | {h["inst"] for h in t.get("hard_cores", [])},
                       key=len, reverse=True)
        for q in sp:
            who = next((c for c in insts if c.replace("__", "_") in q["name"]), None)
            if who is not None:
                i = self.ev._local_piece(self, who)
            else:
                ps = {cut.ppiece(x, f"{self.tn} reset spine pin {q['name']}") for x in q["sites_um"]}
                if len(ps) != 1:
                    raise SplitError(f"{self.tn}: reset spine pin {q['name']} sites in pieces {sorted(ps)}")
                i = ps.pop()
            qq = copy.deepcopy(q)
            sites = []
            for x in q["sites_um"]:
                if cut.ppiece(x) == i:
                    sites.append(cut.sh(x, i))
                    continue
                site = self._spine_site(i, q["name"], sites)
                sites.append(site)
                self.rep.setdefault("reset_spine_resited", []).append(dict(pin=q["name"], piece=i, old=x, new=site))
            qq["sites_um"] = sites
            if sites != [cut.sh(x, i) for x in q["sites_um"]]:
                qq["note"] = (qq.get("note", "") + f" | {self.ev.tag}: re-sited in piece {i} (its consumer's piece)")
            T[i]["reset_spine_pins"].append(qq)
            self._spine_piece_copies(q, who, i)
        for i in range(self.n):
            if not T[i]["reset_spine_pins"]:
                del T[i]["reset_spine_pins"]

    def _spine_piece_copies(self, q, who, own):
        """SPINE-PIN-SPLIT: the own spine pin of every other piece holding a core of the named core's module"""
        t, T = self.t, self.T
        core = next((h for h in t.get("hard_cores", []) if h["inst"] == who), None) if who else None
        if core is None or not core.get("module"):
            return
        flat = who.replace("__", "_")
        if q["name"].count(flat) != 1:
            return
        for j in range(self.n):
            if j == own:
                continue
            mates = sorted(h["inst"] for h in T[j].get("hard_cores", []) if h.get("module") == core["module"])
            if not mates:
                continue
            name = q["name"].replace(flat, mates[0].replace("__", "_"))
            if any(r["name"] == name for r in T[j]["reset_spine_pins"]):
                continue
            if len(q["sites_um"]) != 1:
                raise SplitError(f"{self.tn}: reset spine pin {q['name']}: {len(q['sites_um'])} bits; a piece copy "
                                 f"({name}, piece {j}) needs one site per bit")
            site = self._spine_site(j, name, [])
            qj = {k: copy.deepcopy(v) for k, v in q.items() if k not in ("sites_um", "note")}
            qj.update(name=name, sites_um=[site],
                      note=(q.get("note", "") + f" | {self.ev.tag}: piece {j} own spine port (the bind names it after "
                                                f"its first {core['module']} core {mates[0]})"))
            T[j]["reset_spine_pins"].append(qj)
            self.rep.setdefault("reset_spine_added", []).append(dict(pin=name, piece=j, site=site, of=q["name"]))

    def _spine_site(self, i, name, taken):
        """the reset-spine pin rule: nearest the piece's reset tap on the 8.64 lattice, clear of its hard cores (2.16 um)"""
        T = self.T
        tap = T[i].get("reset", {}).get("tap_um") or [v / 2 for v in T[i]["outline_um"]]
        boxes = [(h["origin_um"][0], h["origin_um"][1],
                  h["origin_um"][0] + h["outline_um"][h.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90")],
                  h["origin_um"][1] + h["outline_um"][h.get("orient", "R0") not in ("R90", "R270", "MXR90", "MYR90")])
                 for h in T[i].get("hard_cores", [])]
        g = 8.64
        cands = sorted(((abs(gx * g - tap[0]) + abs(gy * g - tap[1]), gx * g, gy * g)
                        for gx in range(1, int(T[i]["outline_um"][0] / g))
                        for gy in range(1, int(T[i]["outline_um"][1] / g))
                        if abs(gx * g - tap[0]) + abs(gy * g - tap[1]) < 400), key=lambda c: c[0])
        site = next(([rnd(a), rnd(b)] for _, a, b in cands
                     if not any(b0 - 2.16 <= a <= b2 + 2.16 and b1 - 2.16 <= b <= b3 + 2.16
                                for b0, b1, b2, b3 in boxes)
                     and [rnd(a), rnd(b)] not in taken), None)
        if site is None:
            raise SplitError(f"{self.tn}: reset spine pin {name}: no free site in piece {i}")
        return site

    def _pads(self):
        """pads (die IO pads a partition hosts): every pad goes to the keep piece unless spec pads_piece names it;
        a pad with a site goes by its site.  Shapes other than a list of dicts fail closed."""
        t, cut, T = self.t, self.cut, self.T
        pads = t["pads"]
        if not isinstance(pads, list) or not all(isinstance(p, dict) for p in pads):
            raise SplitError(f"{self.tn}: pads form {type(pads).__name__} not handled")
        want = (self.ev.spec.get("pads_piece") or {}).get(self.tn, {})
        for i in range(self.n):
            T[i]["pads"] = []
        for p in pads:
            pp = copy.deepcopy(p)
            xy = p.get("xy_um") or p.get("site_um")
            mp = (p.get("macro_pin") or {}).get("inst")
            if p.get("name") in want:
                i = int(want[p["name"]])
            elif mp:
                # the pad lands on a macro pin: the piece of that content (u_bound.<inst> -> content <inst>)
                segs = mp.split(".")
                i = None
                for k in range(len(segs)):
                    for cand in (".".join(segs[k:]), segs[-1].removeprefix("u_")):
                        try:
                            i = self.ev._local_piece(self, cand)
                            break
                        except SplitError:
                            continue
                    if i is not None:
                        break
                if i is None:
                    raise SplitError(f"{self.tn}: pad {p.get('name')} macro {mp} has no piece (spec pads_piece)")
            elif xy is not None:
                i = cut.ppiece(xy, f"{self.tn} pad {p.get('name')}")
            else:
                i = self.keep
            for k in ("xy_um", "site_um"):
                if k in pp:
                    if cut.ppiece(pp[k]) != i:
                        raise SplitError(f"{self.tn}: pad {p.get('name')} site is not in piece {i}")
                    pp[k] = cut.sh(pp[k], i)
            T[i]["pads"].append(pp)
        for i in range(self.n):
            if not T[i]["pads"]:
                del T[i]["pads"]

    # -------------------------------------------------------------- count straps
    def _count_straps(self):
        for i in range(self.n):
            self.T[i]["count_straps"] = []
        for st in self.t.get("count_straps", []):
            m = re.match(r"^strap_ca_k_(.*)$", st["name"])
            if m:
                self.T[self.bp(m.group(1))]["count_straps"].append(copy.deepcopy(st))
            else:
                for i in range(self.n):
                    self.T[i]["count_straps"].append(copy.deepcopy(st))


# --------------------------------------------------------------------------------------------------- cut-face windows
def _nearest(items, out, used, need, length, margin, gap):
    """place each item on the free spot nearest its preferred centre (inside its reach range if it has one)"""
    for it in items:
        k, b, x = it[:3]
        rng = it[3] if len(it) > 3 else None
        n = need(b)
        x = min(max(x, margin + n / 2), length - margin - n / 2)      # a preferred site on the edge slides inside
        # nearest free spot (either side) to the preferred centre
        free, cur = [], margin
        for u0, u1 in sorted(used):
            if u0 - gap > cur:
                free.append((cur, u0 - gap))
            cur = max(cur, u1 + gap)
        free.append((cur, length - margin))
        best = None
        for f0, f1 in free:
            if f1 - f0 < n:
                continue
            c = min(max(x - n / 2, f0), f1 - n)
            c = math.ceil(c / G - 1e-9) * G
            if c + n > f1 + 1e-9:
                c = math.floor((f1 - n) / G + 1e-9) * G
            if c < f0 - 1e-9:
                continue
            if rng is not None and not (rng[0] - 1e-9 <= c + n / 2 <= rng[1] + 1e-9):
                # nearest centre inside both the gap and the reach range
                lo_c, hi_c = max(f0 + n / 2, rng[0]), min(f1 - n / 2, rng[1])
                if lo_c > hi_c + 1e-9:
                    continue
                cc = min(max(x, lo_c), hi_c)
                c = math.ceil((cc - n / 2) / G - 1e-9) * G
                if c + n / 2 > hi_c + 1e-9:
                    c = math.floor((cc - n / 2) / G + 1e-9) * G
                if c < f0 - 1e-9 or c + n > f1 + 1e-9 or not (rng[0] - 1e-9 <= c + n / 2 <= rng[1] + 1e-9):
                    continue
            if best is None or abs(c + n / 2 - x) < abs(best + n / 2 - x):
                best = c
        if best is None:
            occ = sorted((round(u0, 1), round(u1, 1), kk) for kk, segs in out.items() for u0, u1, _ in segs
                         if rng and u1 > rng[0] and u0 < rng[1])
            raise SplitError(f"cut face: {k} ({b} pins, {n:.1f} um) does not fit near x {x}" +
                             (f" inside its reach range {rng}; taken there: {occ}" if rng else ""))
        lo = round(best, 6)
        out[k] = [(round(lo, 3), round(lo + n, 3), b)]
        used.append((lo, lo + n))


INSET_DIR = {'E': (-1, 0), 'W': (1, 0), 'N': (0, -1), 'S': (0, 1)}       # into the piece, as die_hop_scan.INSET


def cut_budget_cap(per_um, cap):
    """spec cut_pins_per_um_cap: the cut budget never exceeds it (None / absent = unchanged)."""
    if cap is None:
        return per_um
    cap = float(cap)
    if cap <= 0:
        raise SplitError(f"cut_pins_per_um_cap {cap} must be positive")
    return min(per_um, cap)


def reserve_spans(spans, length, tn=""):
    """spec cut_face_reserve_um spans [[lo_um, hi_um], ...] of one cut face -> sorted [(lo, hi)] for windows_for
    (reserved=): no cut window is placed on them."""
    out = []
    for lo, hi in spans or []:
        lo, hi = float(lo), float(hi)
        if not 0 <= lo < hi <= length:
            raise SplitError(f"{tn}: cut_face_reserve_um [{lo}, {hi}] is not a span of the {length:.1f} um cut face")
        out.append((lo, hi))
    return sorted(out)


def windows_for(items, length, per_um, margin=8.64, gap=2.16, reserved=()):
    """items [(key, pins, x_pref or None[, (cmin, cmax)])] -> {key: [(lo, hi, pins), ...]}: disjoint windows on
    [margin, L - margin].  reserved [(lo, hi)] spans are taken before any item (spec cut_face_reserve_um): a pinned
    window slides to the nearest free spot beside them, the others fill the gaps between them.  Fixed-position items first (one window centred on x_pref, shifted past the ones already
    placed); an optional (cmin, cmax) bounds the window centre (reach of the stations either side) -- those items are
    placed first, tightest first, and fail closed outside it; the others fill the free gaps left to right, split over
    several windows (port segments) where a gap is short."""
    def need(b):
        return max(2.16, math.ceil(b / per_um / G + 1) * G)

    def cap(Ln):
        return int(math.floor((Ln / G - 1) * G * per_um + 1e-9))
    reserved = [(float(lo), float(hi)) for lo, hi in reserved]
    out, used = {}, list(reserved)
    fixed = [i for i in items if i[2] is not None]
    # reach-bounded items first, least slack (range width - window width) first
    fixed.sort(key=lambda i: ((0, i[3][1] - i[3][0] - need(i[1])) if len(i) > 3 and i[3] else (1, 0), i[2], i[0]))
    ranged = [i for i in fixed if len(i) > 3 and i[3]]
    plain = [i for i in fixed if not (len(i) > 3 and i[3])]
    try:
        _nearest(ranged, out, used, need, length, margin, gap)
    except SplitError:
        # nearest-to-preference packs too loosely: earliest-deadline-first left packing of the reach-bounded windows
        out.clear()
        used.clear()
        used.extend(reserved)
        cur = margin
        for it in sorted(ranged, key=lambda i: (i[3][1] + need(i[1]) / 2, i[0])):
            k, b, x, rng = it[0], it[1], it[2], it[3]
            n = need(b)
            lo = max(cur, rng[0] - n / 2, margin)
            lo = math.ceil(lo / G - 1e-9) * G
            for r0, r1 in sorted(reserved):         # left packing steps over a reserved span
                if lo < r1 + gap and r0 - gap < lo + n:
                    lo = math.ceil((r1 + gap) / G - 1e-9) * G
            if lo + n / 2 > rng[1] + 1e-9 or lo + n > length - margin + 1e-9:
                occ = sorted((round(u0, 1), round(u1, 1), kk) for kk, segs in out.items() for u0, u1, _ in segs
                             if u1 > rng[0] and u0 < rng[1])
                raise SplitError(f"cut face: {k} ({b} pins, {n:.1f} um) does not fit inside its reach range {rng} "
                                 f"even packed left; taken there: {occ}")
            out[k] = [(round(lo, 3), round(lo + n, 3), b)]
            used.append((lo, lo + n))
            cur = lo + n + gap
    _nearest(plain, out, used, need, length, margin, gap)
    free, cur = [], margin
    for u0, u1 in sorted(used):
        if u0 - gap > cur:
            free.append([cur, u0 - gap])
        cur = max(cur, u1 + gap)
    if length - margin > cur:
        free.append([cur, length - margin])
    for k, b, x in [i[:3] for i in items if i[2] is None]:
        left, segs = b, []
        for f in free:
            if left <= 0:
                break
            Ln = f[1] - f[0]
            if Ln < 4.32:
                continue
            take = min(left, cap(Ln))
            if take <= 0:
                continue
            n = need(take) if take == left else Ln
            segs.append((round(f[0], 3), round(f[0] + n, 3), take))
            f[0] = f[0] + n + gap
            left -= take
        if left > 0:
            raise SplitError(f"cut face full: {k} has {left} of {b} pins without a window at {per_um}/um")
        out[k] = segs
    return out


# ================================================================================================ the plan-level event
CUT_LAYERS = ["M5", "M7"]          # N/S die faces carry the vertical port layers (plan convention: S/N ports M5+M7)
AXIS_LAYERS = {"y": ["M5", "M7"], "x": ["M4", "M6"]}


def _lane_num(raw):
    numbers = (re.fullmatch(r"L(\d+)", lane["id"]) for lane in raw["lanes"])
    return max((int(match.group(1)) for match in numbers if match), default=0)


def _lane_sort_key(lid):
    match = re.fullmatch(r"L(\d+)", lid)
    return (0, int(match.group(1))) if match else (1, lid)


class Event:
    """one split event over a family of types (all take the same cuts)"""

    def __init__(self, spec, spec_dir=None):
        self.spec = spec
        self.tag = spec.get("event", "TYPE-SPLIT")
        self.base_dir = Path(spec_dir) if spec_dir else ROOT
        self.plan_path = rpath(spec["plan"])
        self.raw = json.loads(self.plan_path.read_text())
        self.plan_dir = rpath(spec["plan_dir"]) if spec.get("plan_dir") else self.plan_path.parent
        self.side = json.loads(rpath(spec["sidecar"]).read_text()) if spec.get("sidecar") else None
        self.ab_path = rpath(spec["asbuilt"]) if spec.get("asbuilt") else None
        self.ab = json.loads(self.ab_path.read_text()) if self.ab_path else None
        self.census = json.loads(rpath(spec["census"]).read_text()) if spec.get("census") else None
        self.rep = dict(event=self.tag, base_plan=str(spec["plan"]),
                        base_md5=hashlib.md5(self.plan_path.read_bytes()).hexdigest(), types={}, lanes_added=[],
                        lanes_changed={}, ports_added=[], notes=[])
        fam = spec["family"]
        if len(set(fam)) != len(fam):
            raise SplitError("family lists a type twice")
        # OPUS-FIX-KV-PV-R5 11-21: base forwarded-clock pins name taps of the base plan AS WRITTEN; a core move changes the
        # density tap grid (split 11: 'clk_t171 is not a tap of the base type' after moving ring cl_i_vport_E_N_vo_d2)
        self.raw_premove = json.loads(json.dumps(self.raw))
        self._core_moves()
        lat = spec.get("lattice_um")
        if lat is None:
            import schema as S
            lat = S.Plan(self.raw, None).grid
        bad = [c for c in spec["cuts_um"] if abs(c / lat - round(c / lat)) > 1e-6]
        if bad:
            raise SplitError(f"cuts {bad} are not on the {lat:g}-um partition lattice (piece outlines / origins)")
        self.ts = {}
        for tn in fam:
            if tn not in self.raw["partition_types"]:
                raise SplitError(f"family type {tn} is not in the plan")
            self.ts[tn] = TypeSplit(self, tn)
        if spec.get("clip_windows"):
            self._clip_windows()

    # ---------------------------------------------------------------- window clips (before the split)
    def _clip_windows(self):
        """spec clip_windows (FLOW-STRIPBODY-1121, strip_body.py): a port window on a face PARALLEL to the axis that
        straddles a cut is clipped to the piece holding most of its length (kept clip_margin_um, default 4.32, off the
        cut), so its bus has one piece.  Both ends of the port share the window, so the neighbour's pins on that port
        compress inside their old window (no other window moves, no overlap).  Fail closed: a segmented port, a clipped
        window over clip_max_pins_per_um (default 8.0) or shorter than 2 x margin."""
        m = float(self.spec.get("clip_margin_um", 4.32))
        dmax = float(self.spec.get("clip_max_pins_per_um", 8.0))
        rec = []
        for tn, ts in self.ts.items():
            names = {p["name"]: p for p in ts.parts}
            for pr in self.raw["ports"]:
                for e in ("src", "dst"):
                    if pr[e]["part"] not in names:
                        continue
                    p = names[pr[e]["part"]]
                    f = port_face(self, pr)
                    df = f if (e == "src" or pr["src"]["part"] == "@die") else OPP[f]
                    lf = local_face(p.get("orient", "R0"), df)
                    if lf in ts.cut.axis_faces():
                        continue
                    if pr.get("window_um") is None:
                        # a type-frame window (HEAD gen-mode ports carry no die window): the pins of BOTH types follow their
                        # own bus window, so a clip here would also need the neighbour TYPE's window changed.  Fail closed
                        # when it straddles a cut; otherwise nothing to clip.
                        win = self._native_port_geometry.ports[pr["id"]].get("window_um")
                        o, org, L = p.get("orient", "R0"), float(p["origin_um"][ts.cut.ax]), ts.cut.L
                        flip = o in (("MX", "R180") if ts.cut.ax == 1 else ("MY", "R180"))
                        loc = sorted([(org + L - v) if flip else (v - org) for v in win]) if win else None
                        if loc and any(loc[0] + EPS < c < loc[1] - EPS for c in ts.cut.cuts):
                            raise SplitError(f"{tn} port {pr['id']} bus {pr[e]['bus']}: type-frame window "
                                             f"{loc[0]:.3f}..{loc[1]:.3f} straddles a cut; clip_windows cannot move it "
                                             f"(the neighbour type's window would have to change too)")
                        continue
                    o = p.get("orient", "R0")
                    org = float(p["origin_um"][ts.cut.ax])
                    flip = o in (("MX", "R180") if ts.cut.ax == 1 else ("MY", "R180"))
                    L = ts.cut.L
                    loc = sorted([(org + L - v) if flip else (v - org) for v in pr["window_um"]])
                    if not any(loc[0] + EPS < c < loc[1] - EPS for c in ts.cut.cuts):
                        continue
                    if pr.get("segments"):
                        raise SplitError(f"{tn} port {pr['id']}: segmented window straddles a cut (clip_windows)")
                    ov = [max(0.0, min(loc[1], ts.cut.hi(i)) - max(loc[0], ts.cut.lo(i))) for i in range(ts.n)]
                    i = max(range(ts.n), key=lambda k: ov[k])
                    lo = max(loc[0], ts.cut.lo(i) + (m if i > 0 else 0.0))
                    hi = min(loc[1], ts.cut.hi(i) - (m if i < ts.n - 1 else 0.0))
                    w = int(pr.get("width") or 1)
                    if hi - lo < 2 * m or w / (hi - lo) > dmax + EPS:
                        raise SplitError(f"{tn} port {pr['id']}: clipped window {lo:.3f}..{hi:.3f} too short for "
                                         f"{w} bits (max {dmax:g} pins/um)")
                    die = sorted(rnd((org + L - v) if flip else (v + org), 4) for v in (lo, hi))
                    rec.append(dict(type=tn, port=pr["id"], bus=pr[e]["bus"], face=lf, piece=i,
                                    old=list(pr["window_um"]), new=die, pins_per_um=round(w / (hi - lo), 3)))
                    pr["window_um"] = die
        self.rep["windows_clipped"] = rec

    # ---------------------------------------------------------------- core moves (before the split)
    def _core_moves(self):
        """spec core_moves {type: {inst: [x, y]}}: a hard core MOVES (never re-shaped) to a new origin on the plan
        lattice, track_offset_um kept, so its pins shift by (new - old) and must stay on their layer tracks; its clock
        taps (name '<inst>.<pin>') move with it.  spec station_moves {type: {slot: {reg index: [dx, dy]}}} moves an ft
        station reg and its bit sites (bit_sites_um[j] belongs to regs_um[j + 1]) out of a moved box.
        Fail closed: a box outside the outline or overlapping another core, a pin off its track, a moved ft hop over
        reach, or any plan point (ft reg / bit site, internal-station reg, tap, reset / collector site) that the moves
        newly put inside a moved core box."""
        moves = self.spec.get("core_moves") or {}
        smoves = self.spec.get("station_moves") or {}
        if not moves and not smoves:
            return
        import schema as S
        P = S.Plan(self.raw, None)
        grid = P.grid
        reach = float(self.raw.get("budgets", {}).get("ft_station_max_um", 405.0))
        rec = []
        for tn in sorted(set(moves) | set(smoves)):
            t = self.raw["partition_types"].get(tn)
            if t is None:
                raise SplitError(f"core_moves: type {tn} is not in the plan")
            cores = {h["inst"]: h for h in t.get("hard_cores", [])}
            W, H = t["outline_um"]

            def box(h, org=None):
                ox, oy = org or h["origin_um"]
                dx, dy = h.get("track_offset_um", [0.0, 0.0])
                cw, chh = h["outline_um"]
                if h.get("orient", "R0") in ("R90", "R270", "MXR90", "MYR90"):
                    cw, chh = chh, cw
                return (ox + dx, oy + dy, ox + dx + cw, oy + dy + chh)

            def inside(p, b):
                return b[0] + EPS < p[0] < b[2] - EPS and b[1] + EPS < p[1] < b[3] - EPS

            def points(tt):
                out = []
                for f in tt.get("ft_slots", []):
                    out += [(f"ft {f['name']} reg {j}", r) for j, r in enumerate(f["regs_um"])]
                    for j, st in enumerate(f.get("bit_sites_um") or []):
                        out += [(f"ft {f['name']} site {j}", p) for p in st]
                for r in tt.get("internal_stations", []):
                    out += [(f"istation {r['conn']} reg {j}", p) for j, p in enumerate(r["regs_um"])]
                ck = tt.get("clock") or {}
                out += [(f"tap {x['name']}", x["xy"]) for x in ck.get("taps", [])]
                ct = (ck.get("landing_contract") or {}).get("collector_tree") or {}
                out += [(f"collector relay {x['name']}", x["xy"]) for x in ct.get("relays", [])]
                rs = tt.get("reset") or {}
                if rs.get("tap_um"):
                    out.append(("reset tap", rs["tap_um"]))
                return out

            before = {nm for nm, p in points(t) if any(inside(p, box(h)) for h in cores.values())}
            mv = moves.get(tn, {})
            # Re-seat stations against the completed cut, including cores
            # moved later in this loop.
            final_boxes = [box(h, mv.get(inst)) for inst, h in cores.items()]
            moved_now = []
            respace = []            # (row, reg count, core): re-spaced once every core of the type is at its final place
            for inst, org in mv.items():
                h = cores.get(inst)
                if h is None:
                    raise SplitError(f"core_moves: {tn} has no hard core {inst}")
                old = list(h["origin_um"])
                d = [rnd(org[0] - old[0]), rnd(org[1] - old[1])]
                for v in org:
                    if abs(v / grid - round(v / grid)) > 1e-6:
                        raise SplitError(f"core_moves: {tn} {inst} origin {org} is not on the {grid:g}-um lattice")
                # pins keep their tracks: the shift is a whole pitch on every layer the core has pins on (V -> x)
                try:
                    from check import core_pins
                    layers = {ln for _, ln, _, _ in core_pins(h, self.plan_dir)}
                except Exception as e:  # noqa: BLE001  (fail closed below if we cannot prove the pins)
                    raise SplitError(f"core_moves: {tn} {inst}: cannot read the core pins ({e})")
                for ln in sorted(layers):
                    L = P.layers.get(ln)
                    if L is None or ln == "M1":
                        continue
                    sh = d[0] if L["dir"] == "V" else d[1]
                    k = sh / L["pitch_um"]
                    if abs(k - round(k)) > 1e-4:
                        raise SplitError(f"core_moves: {tn} {inst}: shift {d} moves the {ln} pins off track "
                                         f"(pitch {L['pitch_um']:g})")
                h["origin_um"] = [rnd(org[0]), rnd(org[1])]
                b = box(h)
                if b[0] < -EPS or b[1] < -EPS or b[2] > W + EPS or b[3] > H + EPS:
                    raise SplitError(f"core_moves: {tn} {inst} box {b} leaves the outline")
                moved_now.append(h)
                ntap = 0
                for tp in (t.get("clock") or {}).get("taps", []):
                    if tp["name"].startswith(inst + "."):
                        tp["xy"] = [rnd(tp["xy"][0] + d[0]), rnd(tp["xy"][1] + d[1])]
                        ntap += 1
                # an internal-station row launched / captured at this core ('core <inst>.<pin>') moves its end with the core;
                # its regs are re-spaced (same count = same cycles) on the x-then-y L path between the new ends
                # (OPUS-FIX-KV-PV-R5 11-21: kv3_pv_v3 g1<->g2 swap left o_pvw__u_sN_j_y_valid rows at the old g1_j side,
                # so the split cut an empty leg and the bind stopped in native stations)
                nrow = 0
                for r in t.get("internal_stations", []):
                    ends = [k for k, side in (("from_um", "launch"), ("to_um", "capture"))
                            if str(r.get(side, "")).startswith(f"core {inst}.")]
                    if not ends:
                        continue
                    for k in ends:
                        r[k] = [rnd(r[k][0] + d[0]), rnd(r[k][1] + d[1])]
                    n = len(r.get("regs_um") or [])
                    if n:
                        respace.append((r, n, inst))
                    r["note"] = (r.get("note", "") + f" | {self.tag}: end(s) {ends} moved with core {inst} by {d}"
                                 + (f", {n} regs re-spaced" if n else ""))
                    nrow += 1
                h["note"] = (h.get("note", "") + f" | {self.tag}: moved {old} -> {h['origin_um']} (no re-shape)")
                rec.append(dict(type=tn, core=inst, old=old, new=h["origin_um"], shift=d, taps_moved=ntap, istation_rows_moved=nrow,
                                pin_layers=sorted(layers)))
            for h in moved_now:          # overlap on the FINAL positions (a column swap moves through occupied boxes)
                b = box(h)
                for o in cores.values():
                    if o is not h:
                        ob = box(o)
                        if b[0] < ob[2] - EPS and ob[0] < b[2] - EPS and b[1] < ob[3] - EPS and ob[1] < b[3] - EPS:
                            raise SplitError(f"core_moves: {tn} {h['inst']} box overlaps core {o['inst']}")
            for r, n, inst in respace:
                        # same count (= cycles), evenly spaced on the first legal polyline between the new ends: x-then-y,
                        # y-then-x, then Z paths through a column / row every 21.6 um; no reg inside a hard-core box
                        a0, b0 = r["from_um"], r["to_um"]
                        cands = [[a0, [b0[0], a0[1]], b0], [a0, [a0[0], b0[1]], b0]]
                        for kk in range(int(max(W, H) / 21.6) + 1):
                            m = kk * 21.6
                            if m <= W:
                                cands.append([a0, [m, a0[1]], [m, b0[1]], b0])
                            if m <= H:
                                cands.append([a0, [a0[0], m], [b0[0], m], b0])
                        regs = None
                        for wp in sorted(cands, key=lambda w: sum(abs(u[0] - v[0]) + abs(u[1] - v[1]) for u, v in zip(w, w[1:]))):
                            segs = list(zip(wp, wp[1:]))
                            tot = sum(abs(u[0] - v[0]) + abs(u[1] - v[1]) for u, v in segs)
                            got = []
                            for j in range(1, n + 1):
                                u = tot * j / (n + 1)
                                for s0, s1 in segs:
                                    ln = abs(s1[0] - s0[0]) + abs(s1[1] - s0[1])
                                    if u <= ln + EPS:
                                        fr = u / ln if ln else 0.0
                                        got.append([rnd(s0[0] + (s1[0] - s0[0]) * fr), rnd(s0[1] + (s1[1] - s0[1]) * fr)])
                                        break
                                    u -= ln
                            if len(got) == n and not any(inside(q, b) for q in got for b in final_boxes):
                                regs = got
                                break
                        if regs is None:
                            raise SplitError(f"core_moves: {tn} {r['conn']}: no legal polyline for {n} regs after moving {inst}")
                        r["regs_um"] = regs
            slots = {f["name"]: f for f in t.get("ft_slots", [])}
            for sn, regs in (smoves.get(tn) or {}).items():
                f = slots.get(sn)
                if f is None:
                    raise SplitError(f"station_moves: {tn} has no ft slot {sn}")
                for j, dd in regs.items():
                    j = int(j)
                    old = list(f["regs_um"][j])
                    f["regs_um"][j] = [rnd(old[0] + dd[0]), rnd(old[1] + dd[1])]
                    if j >= 1 and f.get("bit_sites_um"):
                        f["bit_sites_um"][j - 1] = [[rnd(p[0] + dd[0]), rnd(p[1] + dd[1])] for p in f["bit_sites_um"][j - 1]]
                    for k in (j - 1, j + 1):
                        if 0 <= k < len(f["regs_um"]):
                            a, c = f["regs_um"][k], f["regs_um"][j]
                            hop = abs(a[0] - c[0]) + abs(a[1] - c[1])
                            if hop > reach + EPS:
                                raise SplitError(f"station_moves: {tn} {sn} reg {j} -> {k} hop {hop:.1f} > {reach:g}")
                    rec.append(dict(type=tn, slot=sn, reg=j, old=old, new=f["regs_um"][j], shift=dd))
            after = {nm for nm, p in points(t) if any(inside(p, box(h)) for h in cores.values())}
            new = sorted(after - before)
            if new:
                raise SplitError(f"core_moves: {tn}: {len(new)} plan points newly inside a core box: {new[:6]}")
        self.rep["core_moves"] = rec

    # ---------------------------------------------------------------- helpers
    def piece_origin(self, ts, p, i):
        o = p.get("orient", "R0")
        ox, oy = map(float, p["origin_um"])
        cut = ts.cut
        flip = o in (("MX", "R180") if cut.ax == 1 else ("MY", "R180"))
        org = [ox, oy]
        org[cut.ax] = rnd((org[cut.ax] + cut.L - cut.hi(i)) if flip else (org[cut.ax] + cut.lo(i)))
        return org

    def die_along(self, ts, p, i, v):
        """type-frame (piece frame) coordinate along the cut face -> die coordinate (x for a y cut)"""
        o = p.get("orient", "R0")
        org = float(p["origin_um"][1 - ts.cut.ax])
        flip = o in (("MY", "R180") if ts.cut.ax == 1 else ("MX", "R180"))
        L = ts.W if ts.cut.ax == 1 else ts.H
        return rnd(org + (L - v if flip else v)), flip

    def cut_face(self, ts, p, a, b):
        """die face of piece a toward piece b"""
        lf = ts.cut.high_face() if b > a else ts.cut.low_face()
        return die_face(p.get("orient", "R0"), lf)

    # ---------------------------------------------------------------- run
    def run(self):
        raw = copy.deepcopy(self.raw)
        self.out = raw
        spec = self.spec
        T = {}
        for tn, ts in self.ts.items():
            T[tn] = ts.split()
            self.rep["types"][tn] = ts.rep
        # piece sink bins: written now (the reset / tap models read them during the run) under the output folder,
        # absolute for the run; write() turns the path into the plan-relative one
        self.sink_abs = {}
        od = getattr(self, "out_dir", None)
        for tn, ts in self.ts.items():
            for i, t in enumerate(ts.T):
                ck = t.get("clock") or {}
                if ck.get("sink_bins_file") == ("__PIECE__", i):
                    if od is None:
                        raise SplitError(f"{ts.tnames[i]}: piece sink bins need the output folder before the run")
                    (Path(od) / "sink_bins").mkdir(parents=True, exist_ok=True)
                    f = Path(od) / "sink_bins" / f"{ts.tnames[i]}.json"
                    jdump(ts.sink_bins[i], f)
                    ck["sink_bins_file"] = str(f)
                    self.sink_abs[ts.tnames[i]] = str(f)
        # plan cells first: they add cut buses to the pieces
        self.pc_out = self._plan_cells(T) if self.ab else None
        # ---- partitions + types
        self.pmap = {}             # base partition -> [piece partitions]
        self.ppart = {}            # piece partition -> (base partition, piece index, type split)
        parts = []
        for p in raw["partitions"]:
            ts = self.ts.get(p["type"])
            if ts is None:
                parts.append(p)
                continue
            names = ts.pname[p["name"]]
            self.pmap[p["name"]] = names
            for i in range(ts.n):
                q = copy.deepcopy(p)
                q["name"], q["type"] = names[i], ts.tnames[i]
                q["origin_um"] = self.piece_origin(ts, p, i)
                parts.append(q)
                self.ppart[names[i]] = (p["name"], i, ts)
        raw["partitions"] = parts
        types = {}
        for tn, t in raw["partition_types"].items():
            if tn in self.ts:
                for i, nm in enumerate(self.ts[tn].tnames):
                    types[nm] = T[tn][i]
            else:
                types[tn] = t
        raw["partition_types"] = types
        self.T = T
        # ---- port ends
        ports = {pr["id"]: pr for pr in raw["ports"]}
        self.ports = ports
        moved = 0
        for pr in raw["ports"]:
            for e in ("src", "dst"):
                part = pr[e]["part"]
                if part in self.pmap:
                    ts = self.ts[self.raw_type(part)]
                    i = ts.bp(pr[e]["bus"])
                    pr[e]["part"] = self.pmap[part][i]
                    moved += i != ts.keep
        self.rep["port_ends_moved"] = moved
        # ---- cut crossings (collected first, windows per (partition, cut), then built)
        self.req = []
        self.lmax = _lane_num(raw)
        self._ft_cut_requests()
        self._leg_requests()
        self._census_requests()
        self._plancell_requests()
        self._net_requests()
        self._build_cut_ports()
        # ---- the rest of the plan
        self._landing_network()
        self._reset_budgets()
        self._collector_children()
        self._latency()
        self._sidecar()
        self._straps()
        self._tap_repair()
        self._forwarded_clock_sources()
        self._reset_trees()
        self._asbuilt()
        return raw

    def port_geometry_check(self):
        """COORD 11-21 (svc hi4: a mirrored second piece's windows shifted by the cut, cut ports whose type window /
        layer order disagreed with the plan port; bind and LATCHECK do not look at port geometry, generate did): the
        plan's own validator (schema.validate) on the output plan, every error about a port with an end on a split piece
        fails the split here.  Pre-existing errors of untouched ports are not this event's.  spec skip_port_check opts out."""
        if self.spec.get("skip_port_check"):
            return []
        import schema as S
        touched = {pr["id"] for pr in self.out["ports"]
                   if pr["src"]["part"] in self.ppart or pr["dst"]["part"] in self.ppart}
        bad = []
        for e in S.validate(self.out):
            m = re.match(r"port (\S+): ", e)
            if m and m.group(1) in touched:
                bad.append(e)
        self.rep["port_geometry_check"] = dict(ports=len(touched), errors=len(bad))
        if bad:
            raise SplitError(f"PORT-GEOMETRY {len(bad)} error(s) on split ports: " + "; ".join(bad[:5]))
        return bad

    def raw_type(self, part):
        return next(p["type"] for p in self.raw["partitions"] if p["name"] == part)

    # ---------------------------------------------------------------- crossing requests
    def _req(self, **k):
        k.setdefault("epoch", None)
        self.req.append(k)
        return k

    def _ft_cut_requests(self):
        """every lane through a crossing ft slot gets one port per cut the slot crosses"""
        raw = self.out
        for tn, ts in self.ts.items():
            for f in ts.ft_cut:
                for base, names in self.pmap.items():
                    if self.raw_type(base) != tn:
                        continue
                    pcs = f["pieces"]
                    for ln in raw["lanes"]:
                        ps = ln["ports"]
                        for k, q in enumerate(ps):
                            pr = self.ports[q]
                            if not (pr["dst"]["part"] in names and pr["dst"]["bus"] == f["slot"] + "_i"):
                                continue
                            nxt = self.ports[ps[k + 1]] if k + 1 < len(ps) else None
                            if nxt is None or nxt["src"]["bus"] != f["slot"] + "_o" or nxt["src"]["part"] not in names:
                                raise SplitError(f"lane {ln['id']}: {base}.{f['slot']}_i not followed by its _o")
                            ins = []
                            for j in range(len(pcs) - 1):
                                a, b = pcs[j]["piece"], pcs[j + 1]["piece"]
                                p = next(x for x in self.raw["partitions"] if x["name"] == base)
                                ins.append(self._req(kind_="ft", base=base, ts=ts, a=a, b=b, sbus=f["slot"] + "_o",
                                                     dbus=f["slot"] + "_i", width=int(pr["width"]),
                                                     kind=pr.get("kind", "data"), epoch=pr.get("epoch"),
                                                     xpref=pcs[j + 1]["xc"], key=f"ft:{f['slot']}:{ln['id']}:{j}",
                                                     slot=f["slot"],
                                                     lane=ln["id"], after=q, pid=f"{q}c{j}" if j else f"{q}c"))
                            break

    def _leg_requests(self):
        for tn, ts in self.ts.items():
            for leg in ts.legs:
                if len(leg["cuts"]) == 0:
                    continue
                for base in self.pmap:
                    if self.raw_type(base) != tn:
                        continue
                    for j, c in enumerate(leg["cuts"]):
                        self.lmax += 1
                        lid = f"L{self.lmax}"
                        self._req(kind_="leg", base=base, ts=ts, a=c["a"], b=c["b"], sbus=c["oname"], dbus=c["iname"],
                                  width=leg["width"], kind=leg["kind"],
                                  xpref=self._leg_window_pref(ts, c), key=f"leg:{c['a']}:{c['b']}:{c['oname']}",
                                  lane=lid, new_lane=True, pid=f"{lid}_0",
                                  note=f"{self.tag}: cut leg of {leg['conn']} piece {c['a']} -> {c['b']}"
                                       + (" (one station folded into the cut boundary)" if c["folded"] else ""))

    def _cut_bus_pair(self, ts, a, b, stem, width, kind):
        on = ts._new_bus_name(a, "o_" + stem)
        ts.new_bus[a].append(dict(name=on, dir="out", width=width, kind=kind))
        ts.T[a]["buses"].append(dict(name=on, dir="out", width=width, kind=kind))
        inn = ts._new_bus_name(b, "i_" + stem)
        ts.T[b]["buses"].append(dict(name=inn, dir="in", width=width, kind=kind))
        ts.bus_piece[on], ts.bus_piece[inn] = a, b
        return on, inn

    def _mid_slot(self, ts, piece, frm, to, width):
        """a new pass-through ft slot of `piece` from the face toward `frm` to the face toward `to`"""
        t = ts.T[piece]
        have = {f["name"] for x in ts.T for f in x.get("ft_slots", [])} | \
               {f["name"] for f in ts.t.get("ft_slots", [])}
        k = 0
        while f"ft{k}" in have:
            k += 1
        nm = f"ft{k}"
        lo_f, hi_f = ts.cut.low_face(), ts.cut.high_face()
        f = dict(name=nm, in_face=lo_f if frm < piece else hi_f, out_face=hi_f if to > piece else lo_f,
                 width=int(width), stations=1, regs_um=[], note=f"{self.tag}: pass-through slot piece {frm} -> {to}")
        t.setdefault("ft_slots", []).append(f)
        self.mid_slot_refs = getattr(self, "mid_slot_refs", []) + [(ts, piece, f)]
        ts.bus_piece[nm + "_i"] = ts.bus_piece[nm + "_o"] = piece
        return f

    def _canonical_transit_text(self, base, text):
        """Use declared instance-local identities when sharing one physical type across replicas."""
        if not hasattr(self, "_transit_local_maps"):
            maps = {}
            if self.ab and self.ab.get("map_file"):
                candidates = [self.ab_path.parent / self.ab["map_file"], self.plan_dir / self.ab["map_file"]]
                file = next((q for q in candidates if q.is_file()), None)
                if file is None:
                    raise SplitError("transit replica map_file is missing")
                maps.update(json.loads(file.read_text()).get("parts", {}))
            maps.update((self.ab or {}).get("map", {}).get("parts", {}))
            self._transit_local_maps = maps
        aliases = [(str(name), value[1]) for name, value in self._transit_local_maps.items()
                   if isinstance(value, list) and len(value) == 2 and value[0] == base]
        for name, local in sorted(aliases, key=lambda q: -len(q[0])):
            text = re.sub(r"(?<![A-Za-z0-9_$])" + re.escape(name) + r"(?![A-Za-z0-9_$])", lambda _m, local=local: local, text)
        return text

    def _transit(self, base, ts, frm, to, stem, width, kind, how, pc=None):
        """One lane per instance, with one shared physical bus/slot definition per replicated type route."""
        multi = len(ts.parts) > 1
        if multi:
            stem = self._canonical_transit_text(base, stem)
            how = self._canonical_transit_text(base, how)
        self.lmax += 1
        lid = f"L{self.lmax}"
        step = 1 if to > frm else -1
        path = list(range(frm, to + step, step))
        hops = list(zip(path, path[1:]))
        cache = self.__dict__.setdefault("shared_transits", {})
        key = (ts.tn, frm, to, stem, int(width), kind, how, bool(pc))
        entries = cache.setdefault(key, []) if multi else []
        shared = next((r for r in entries if base not in r["bases"]), None)
        if shared is None:
            sb = ts._new_bus_name(frm, "o_" + stem)
            ts.T[frm]["buses"].append(dict(name=sb, dir="out", width=width, kind=kind))
            db = ts._new_bus_name(to, "i_" + stem)
            ts.T[to]["buses"].append(dict(name=db, dir="in", width=width, kind=kind))
            ts.bus_piece[sb], ts.bus_piece[db] = frm, to
            slots = {m: self._mid_slot(ts, m, frm, to, width) for m in path[1:-1]}
            shared = dict(sb=sb, db=db, slots=slots, bases=set())
            if multi:
                entries.append(shared)
        else:
            sb, db, slots = shared["sb"], shared["db"], shared["slots"]
        shared["bases"].add(base)
        # spec cut_window_pref {type: [[regex, along_um], ...]} (OPUS-FIX-S81-SVC-R9, FABLE-PD-S81-2000 rank 1): a cut
        # route's window is centred near along_um on every cut face it crosses (first regex that fully matches
        # "<frm>><to>:<stem>", e.g. "1>0:u_rsv_09_Y"), so it can sit between its two endpoints instead of where the
        # left-to-right fill puts it.
        pref = None
        for rx, um in ((getattr(self, "spec", None) or {}).get("cut_window_pref") or {}).get(ts.tn, []):
            if re.fullmatch(rx, f"{frm}>{to}:{stem}"):
                pref = float(um)
                break
        if pref is not None:
            self.rep.setdefault("cut_window_pref", []).append(dict(type=ts.tn, route=f"{frm}>{to}:{stem}", bus=sb, along_um=pref))
        for k, (a, b) in enumerate(hops):
            sbus = sb if a == frm else slots[a]["name"] + "_o"
            dbus = db if b == to else slots[b]["name"] + "_i"
            self._req(kind_="transit", base=base, ts=ts, a=a, b=b, sbus=sbus, dbus=dbus, width=width, kind=kind, xpref=pref,
                      key=f"tr:{lid}:{k}", lane=lid, new_lane=k == 0, hop=k, pid=f"{lid}_{k}", slot_b=slots.get(b),
                      slot_a=slots.get(a), note=f"{self.tag}: cut route {how} piece {frm} -> {to}", plancell=pc)
        return sb, db, lid

    def _census_requests(self):
        """bits the base bind carried across what is now a cut and no crossing leg carries: one cut route each"""
        self.rep["census_routes"] = []
        if not self.census:
            return
        for tn, ts in self.ts.items():
            legs = defaultdict(list)
            for leg in ts.legs:
                if leg["cuts"] or leg.get("dead_cuts"):
                    # a row with dead cuts still covers its whole span: the bind carries its census bits on the
                    # crossing lanes it already uses (no new cut route for them)
                    bus = leg["conn"][4:]
                    legs[bus].append(tuple(leg["span"]) if leg.get("dead_cuts") else
                                     (leg["pieces"][0]["piece"], leg["pieces"][-1]["piece"]))
            for base in self.pmap:
                if self.raw_type(base) != tn:
                    continue
                for r in self.census.get("transit", []):
                    if r["hub"] != base:
                        continue
                    frm, to = int(r["frm"]), int(r["to"])
                    if (frm, to) in legs.get(r["bus"], []):
                        continue
                    stem = re.sub(r"^[oi]_", "", r["bus"])
                    sb, db, lid = self._transit(base, ts, frm, to, stem, int(r["bits"]), "data", f"{r['how']} {r['bus']}")
                    self.rep["census_routes"].append(dict(part=base, bus=r["bus"], how=r["how"], frm=frm, to=to,
                                                          bits=r["bits"], lane=lid, src_bus=sb, dst_bus=db))
                pin_rows = self.census.get("intra_pin_routes")
                intra_rows = ([r["hub"], r["src"], r["dst"], r["frm"], r["to"], r["bits"], r["port"]]
                              for r in pin_rows) if pin_rows is not None else (list(r) + [None] for r in self.census.get("intra", []))
                for h, sc, kc, frm, to, n, pin in intra_rows:
                    if h != base:
                        continue
                    skey = self._canonical_transit_text(base, sc) if len(ts.parts) > 1 else sc
                    dkey = self._canonical_transit_text(base, kc) if len(ts.parts) > 1 else kc
                    stem = re.sub(r"_\d+__", "_N__", skey) + ("_" + pin if pin else "")
                    sb, db, lid = self._transit(base, ts, int(frm), int(to), stem, int(n), "data", f"leaf {skey} -> {dkey}")
                    self.rep["census_routes"].append(dict(part=base, src=sc, dst=kc, frm=frm, to=to, bits=n, lane=lid,
                                                          src_bus=sb, dst_bus=db))

    def _plancell_requests(self):
        for (base, ts, frm, to, stem, width, kind, tag, cb) in getattr(self, "pc_routes", []):
            bases = base if isinstance(base, tuple) else (base,)
            endpoints = [self._transit(part, ts, frm, to, stem, width, kind, tag, pc=True)[:2] for part in bases]
            if len(set(endpoints)) != 1:
                raise SplitError(f"{ts.tn}: replica plan-cell route has inconsistent shared endpoints")
            cb(*endpoints[0])

    # ---------------------------------------------------------------- windows + ports + lanes
    def _net_requests(self):
        """type nets cut by the split (TypeSplit._type_nets): one cut route per net, shared by every partition of the
        type, then the driver / load content binds point at the cut buses (gen_rtl binds them by name)."""
        self.rep["net_routes"] = []
        for tn, ts in self.ts.items():
            cuts = getattr(ts, "net_cuts", [])
            if not cuts:
                continue
            bases = [b for b in self.pmap if self.raw_type(b) == tn]
            for nc in cuts:
                (a, dc, dp), (b, lc, lp) = nc["drv"], nc["load"]
                ends = [self._transit(part, ts, a, b, nc["net"], nc["width"], nc["kind"], f"type net {nc['net']}")
                        for part in bases]
                if len({e[:2] for e in ends}) != 1:
                    raise SplitError(f"{tn}: net {nc['net']} cut route has inconsistent shared endpoints")
                sb, db = ends[0][:2]
                dc["bind"][dp], lc["bind"][lp] = "bus:" + sb, "bus:" + db
                self.rep["net_routes"].append(dict(type=tn, net=nc["net"], width=nc["width"], frm=a, to=b, src_bus=sb,
                                                   dst_bus=db, driver=f"{dc['inst']}.{dp}", load=f"{lc['inst']}.{lp}",
                                                   lanes=[e[2] for e in ends]))

    def _ft_station_on_window(self, ts, r):
        """the kit places a slot's station 0 at its in-window pin (face_flops.tcl): move the new in-face cut station
        of the crossing slot onto the allocated window centre, then re-check both hops at reach (fail closed)"""
        g, prev, nxt = ts.ft_in[(r["slot"], r["b"])]
        cut, b = ts.cut, r["b"]
        x = rnd(round(r["x_local"] / G) * G, 3)
        old = g["regs_um"][0][1 - cut.ax]
        xs = self.__dict__.setdefault("ft_xset", {})
        k = (ts.tn, r["slot"], b)
        if k in xs and abs(xs[k] - x) > 1e-6:
            raise SplitError(f"{ts.tn}.{r['slot']}: two instances put the piece {b} cut station at {xs[k]} and {x}")
        xs[k] = x
        g["regs_um"][0][1 - cut.ax] = x
        st = list(g["regs_um"][0])
        st_t = cut.unsh(st, b)                 # type frame
        reach = float(self.raw.get("budgets", {}).get("ft_station_max_um", 405.0))
        h1 = abs(prev[0] - st_t[0]) + abs(prev[1] - st_t[1])
        h2 = abs(nxt[0] - st_t[0]) + abs(nxt[1] - st_t[1])
        if max(h1, h2) > reach + 1e-6:
            raise SplitError(f"{ts.tn}.{r['slot']}: cut station on its window x {x} gives hops {h1:.0f}/{h2:.0f} um > "
                             f"reach {reach:.0f}")
        if abs(old - x) > 1e-6:
            self.rep.setdefault("cut_stations_on_window", []).append(
                dict(type=ts.tn, slot=r["slot"], piece=b, x_from=old, x_to=x, hops=[rnd(h1, 1), rnd(h2, 1)]))

    def _leg_window_pref(self, ts, c):
        """spec cut_window_pref also places the cut window of an internal-station LEG (key "<a>><b>:<oname>", e.g.
        "0>1:o_coll_i0_p"): hd_lep0N's coll_i0 leg crosses in the 69 um N strip beside a pair that is flush on the cut, so its
        window must sit on the strip, not on the leg's own line."""
        for rx, um in ((getattr(self, "spec", None) or {}).get("cut_window_pref") or {}).get(ts.tn, []):
            if re.fullmatch(rx, f"{c['a']}>{c['b']}:{c['oname']}"):
                self.rep.setdefault("cut_window_pref", []).append(dict(type=ts.tn, route=f"{c['a']}>{c['b']}:{c['oname']}",
                                                                      along_um=float(um)))
                return float(um)
        return c["x"]

    def _set_ft_cut_geometry(self, ts, request, segs, layers):
        """The packed cut window is the geometry of both new FT ends."""
        window = [segs[0][0], segs[-1][1]]
        seen = self.__dict__.setdefault("ft_window_set", {})
        for stem, piece in (("out", request["a"]), ("in", request["b"])):
            slot = next(f for f in ts.T[piece]["ft_slots"] if f["name"] == request["slot"])
            key = (ts.tn, slot["name"], piece, stem)
            if key in seen and seen[key] != window:
                raise SplitError(f"{ts.tn}.{slot['name']}: inconsistent replica cut window for piece {piece}")
            seen[key] = window
            slot[f"{stem}_window_um"] = list(window)
            slot[f"{stem}_layers"] = list(layers)
            slot[f"{stem}_order"] = "lsb_low"

    def _build_cut_ports(self):
        raw = self.out
        import schema as S
        cpu = self.spec.get("cut_pins_per_um", 8.0)
        layers = AXIS_LAYERS[self.spec["axis"]]
        groups = defaultdict(list)
        for r in self.req:
            j = min(r["a"], r["b"])               # cut j is between pieces j and j + 1
            groups[(r["base"], j)].append(r)
        self.windows = {}
        for (base, j), rs in sorted(groups.items()):
            ts = rs[0]["ts"]
            # "type": the type's own (G2-proven) face budget, capped at schema.FACE_PINS_HARD_CAP; else the die budget
            per_um = float(cpu) if cpu != "type" else min(
                float(ts.t.get("face_pins_per_um") or self.raw["budgets"]["face_pins_per_um"]), S.FACE_PINS_HARD_CAP)
            # A cut spends only 90% of the inherited face budget: discrete two-layer pin snapping and
            # epoch/infrastructure boundaries otherwise exceeded the 10-um window limit (pv6: 231 errors).
            per_um *= 0.90
            # spec cut_pins_per_um_cap (FABLE-FIX-KV-PV-SINKSPREAD 11-22, KV pv D29): upper bound of the cut budget.  An x
            # cut carries its pins on M4/M6; at 0.6 pins per usable M6 track (G0 faces) that is 12 pins/um, while the type
            # budget is the one proven on the N/S faces (M5/M7): kv3_pv_v5 15.5 x 0.9 = 13.95/um gave "33 pins on 52 M6
            # tracks = 0.63 > 0.6" on two cut ports.
            per_um = cut_budget_cap(per_um, self.spec.get("cut_pins_per_um_cap"))
            p = next(x for x in self.raw["partitions"] if x["name"] == base)
            items = []
            # infrastructure pins (collector / relay) sit on the cut face around infra_x: keep that span clear
            items.append(("infra", int(per_um * 17.28), ts.infra_x - 4.32 + 8.64))
            reach = float(self.raw.get("budgets", {}).get("ft_station_max_um", 405.0)) - 2.16
            for r in rs:
                pins = int(r["width"]) + (0 if r.get("epoch") is False else 1)
                rng = None
                if r["kind_"] == "ft":
                    g, prev, nxt = ts.ft_in[(r["slot"], r["b"])]
                    ax = ts.cut.ax
                    cpos = ts.cut.unsh(g["regs_um"][0], r["b"])[ax]
                    d1, d2 = abs(prev[ax] - cpos), abs(nxt[ax] - cpos)
                    o = 1 - ax
                    rng = (max(prev[o] - (reach - d1), nxt[o] - (reach - d2)),
                           min(prev[o] + (reach - d1), nxt[o] + (reach - d2)))
                    if rng[0] > rng[1]:
                        raise SplitError(f"{ts.tn}.{r['slot']}: no cut-station site within reach of both neighbours")
                items.append((r["key"], pins, r["xpref"], rng))
            L = ts.W if ts.cut.ax == 1 else ts.H
            # spec cut_face_reserve_um {type: [[lo_um, hi_um], ...]} (FABLE-FIX-KV-PV-SINKSPREAD 11-22, KV pv D29): spans of
            # the cut face that take no window, because no legal clock tap can serve a register bank there (landing-ring
            # tap keep-outs at the cut corner of kv3_pv_v6n: 969 bank registers on one tap).  The spans are taken
            # before any window (windows_for reserved=).
            reserve = reserve_spans((self.spec.get("cut_face_reserve_um") or {}).get(ts.tn, []), L, ts.tn)
            if reserve:
                self.rep.setdefault("cut_face_reserve_um", {})[f"{base}:{j}"] = (self.spec.get("cut_face_reserve_um") or {}).get(ts.tn)
            try:
                # spec cut_face_margin_um (default 8.64): keep-out of the cut windows from the two ends of the cut face
                win = windows_for(items, L, per_um, margin=float(self.spec.get("cut_face_margin_um", 8.64)), reserved=reserve)
            except SplitError as e:
                dem = sum(i[1] for i in items)
                raise SplitError(f"{base} cut {j}: {e} (demand {dem} pins on a {L:.1f} um face at {per_um}/um = "
                                 f"{dem / per_um:.0f} um; {len(items)} items)") from None
            self.windows[f"{base}:{j}"] = {k: v for k, v in win.items()}
            for r in rs:
                segs = win[r["key"]]
                a, b = r["a"], r["b"]
                names = self.pmap[base]
                dws = []
                for lo, hi, n in segs:
                    d0, flip = self.die_along(ts, p, a, lo)
                    d1, _ = self.die_along(ts, p, a, hi)
                    dws.append((min(d0, d1), max(d0, d1), n))
                pr = dict(id=r["pid"], src=dict(part=names[a], bus=r["sbus"]), dst=dict(part=names[b], bus=r["dbus"]),
                          width=int(r["width"]), kind=r["kind"], face=self.cut_face(ts, p, a, b), layers=list(layers),
                          window_um=[min(x[0] for x in dws), max(x[1] for x in dws)],
                          order="lsb_high" if flip else "lsb_low")
                if r.get("epoch") is not None:
                    pr["epoch"] = r["epoch"]
                if len(segs) > 1:
                    import schema as S
                    extra = S.port_pins_count(pr) - sum(x[2] for x in dws)
                    pr["segments"] = [dict(pins=x[2] + (extra if k == len(dws) - 1 else 0), window_um=[x[0], x[1]])
                                      for k, x in enumerate(sorted(dws))]
                pr["note"] = r.get("note", f"{self.tag}: cut face {a} -> {b}")
                raw["ports"].append(pr)
                self.ports[pr["id"]] = pr
                self.rep["ports_added"].append(pr["id"])
                r["x_local"] = (segs[0][0] + segs[-1][1]) / 2
                if r["kind_"] == "ft":
                    self._set_ft_cut_geometry(ts, r, segs, layers)
                    self._ft_station_on_window(ts, r)
                # station sites of new pass-through slots: the in-face station sits on its window
                for sl, side in ((r.get("slot_b"), "in"), (r.get("slot_a"), "out")):
                    if sl is None:
                        continue
                    sl.setdefault("_x", {})[side] = r["x_local"]
        # lanes
        lanes = {l["id"]: l for l in raw["lanes"]}
        bylane = defaultdict(list)
        for r in self.req:
            bylane[r["lane"]].append(r)
        for lid, rs in bylane.items():
            if lid in lanes:
                for r in rs:          # ft cut: insert after its in port (in order of the cuts)
                    ps = lanes[lid]["ports"]
                    k = ps.index(r["after"])
                    while k + 1 < len(ps) and ps[k + 1].startswith(r["after"] + "c"):
                        k += 1
                    ps.insert(k + 1, r["pid"])
                self.rep["lanes_changed"].setdefault(lid, {})["ft_cut_ports"] = [r["pid"] for r in rs]
            else:
                rs = sorted(rs, key=lambda r: r.get("hop", 0))
                ln = dict(id=lid, ports=[r["pid"] for r in rs], note=rs[0]["note"])
                raw["lanes"].append(ln)
                lanes[lid] = ln
                self.rep["lanes_added"].append(lid)
        # pass-through slot geometry
        reach = float(self.raw.get("budgets", {}).get("ft_station_max_um", 405.0))
        for ts in self.ts.values():
            for i, t in enumerate(ts.T):
                for f in t.get("ft_slots", []):
                    if "_x" not in f:
                        continue
                    xi, xo = f["_x"]["in"], f["_x"]["out"]
                    ext = ts.cut.ext(i)
                    y_in = 0.0 if f["in_face"] == ts.cut.low_face() else ext
                    y_out = ext - y_in
                    st = [[xi, y_in]] if ts.cut.ax == 1 else [[y_in, xi]]
                    span = abs(y_out - y_in) + abs(xo - xi)
                    n_more = max(0, math.ceil(span / (reach - 8.64)) - 1)
                    for k in range(1, n_more + 1):
                        fr = k / (n_more + 1)
                        pt = [rnd(xi + (xo - xi) * fr), rnd(y_in + (y_out - y_in) * fr)]
                        st.append(pt if ts.cut.ax == 1 else pt[::-1])
                    f["regs_um"] = [[rnd(a), rnd(b)] for a, b in st]
                    f["stations"] = len(st)
                    del f["_x"]
        self._place_mid_slot_banks()
        self._inventory_cut_sinks()

    def _bank_insets(self):
        """spec cut_face_bank_inset_um -> {piece type: {face: um}}; writes budgets.face_flop_ew_types[piece].inset_um."""
        spec = (getattr(self, "spec", None) or {}).get("cut_face_bank_inset_um")
        if not spec:
            return {}
        out = {}
        for tn, ts in self.ts.items():
            u = float(spec.get(tn, 0) if isinstance(spec, dict) else spec)
            if u <= 0:
                continue
            if self.spec["axis"] != "x":
                raise SplitError(f"{tn}: cut_face_bank_inset_um supports cuts along x only (E/W cut faces)")
            if not 0 < u <= 200:
                raise SplitError(f"{tn}: cut_face_bank_inset_um {u} outside (0, 200]")
            for i, nm in enumerate(ts.tnames):
                faces = {}
                if i < len(ts.tnames) - 1:
                    faces["E"] = u
                if i > 0:
                    faces["W"] = u
                out[nm] = faces
        per = self.out.setdefault("budgets", {}).setdefault("face_flop_ew_types", {})
        for nm, faces in out.items():
            per[nm] = dict(per.get(nm) or {}, inset_um=dict(faces))
        self.rep["cut_face_bank_inset_um"] = {nm: dict(f) for nm, f in out.items()}
        return out

    def _inventory_cut_sinks(self):
        """Keep added FIRM flops visible even when old placed-netlist bins suppress planned_sinks."""
        import schema as S
        import gen_phys
        from die_hop_scan import input_site
        P = S.Plan(self.out, ROOT)
        types = {p["name"]: p["type"] for p in self.out["partitions"]}
        # spec cut_face_bank_inset_um (number, or {type: number}; FABLE-FIX-KV-PV-SINKSPREAD 11-22, KV pv D29): every new
        # cut-face register bank of the family (or of that type) sits this far inside its piece (25.92 = tap keep-out
        # 17.28 + one 8.64 tap step), so a legal clock tap fits between the cut face and the bank.  Same registers, no
        # cycles.  The kit does it by budgets.face_flop_ew_types[piece].inset_um on the piece's cut face(s), written
        # here, so the sink inventory below (the tap model input) and the placed bank agree.  Cuts along x only.
        bank_inset = self._bank_insets()
        added_ids = set(self.rep["ports_added"])
        buses = defaultdict(set)
        for port in self.out["ports"]:
            if port["id"] in added_ids:
                for side in ("src", "dst"):
                    endpoint = port[side]
                    buses[types[endpoint["part"]]].add(endpoint["bus"])
        sites = defaultdict(Counter)
        for tn, names in buses.items():
            typ = self.out["partition_types"][tn]
            slots = {f["name"] for f in typ.get("ft_slots", [])}
            for bus, _bit, _layer, x, y, face in gen_phys.type_pins(P, tn):
                if bus not in names or (bus.endswith("_o") and bus[:-2] in slots):
                    continue
                point = input_site((x, y, face))
                if tn in bank_inset and bank_inset[tn].get(face):
                    dx, dy = INSET_DIR[face]
                    point = (x + dx * bank_inset[tn][face], y + dy * bank_inset[tn][face])
                sites[tn][tuple(round(v, 6) for v in point)] += 1
        for ts, piece, slot in getattr(self, "mid_slot_refs", []):
            tn = ts.tnames[piece]
            cw, ch = slot["bit_site_cell_um"]
            for row in slot["bit_sites_um"]:
                for x, y in row:
                    sites[tn][(round(x + cw / 2, 6), round(y + ch / 2, 6))] += 1
        self.added_clock_cells = {}
        for tn, counts in sites.items():
            rows = [[x, y, n] for (x, y), n in sorted(counts.items())]
            clock = self.out["partition_types"][tn]["clock"]
            clock.setdefault("sink_sites_um", []).extend(rows)
            self.added_clock_cells[tn] = sum(counts.values())
        self.rep["added_cut_sink_inventory"] = dict(counts=self.added_clock_cells,
            basis="new cut faces (FT output faces have no FF) plus all explicit new mid-slot banks; old complete bins retained; boundary sharing may conservatively overcount, never omitted")

    def _place_mid_slot_banks(self):
        """New pass-through hops follow streets, with one distinct legal cell per bit and stage."""
        if not getattr(self, "mid_slot_refs", None):
            return
        import schema as S
        import gen_phys
        from die_hop_scan import input_site
        from split_station_paths import plan_slot, StationPathError, CELL_UM
        P = S.Plan(self.out, ROOT)
        grouped = defaultdict(list)
        for ts, piece, slot in self.mid_slot_refs:
            grouped[ts.tnames[piece]].append(slot)
        for tn, slots in grouped.items():
            typ = self.out["partition_types"][tn]
            obstacles = list(typ.get("hard_cores", []))
            obstacles += [part for content in typ.get("contents", []) for part in content.get("physical_parts", [])]
            pins = defaultdict(dict)
            for bus, bit, _layer, x, y, face in gen_phys.type_pins(P, tn):
                pins[bus][bit] = (x, y, face)
            used = set()
            new_names = {slot["name"] for slot in slots}
            # Existing explicitly anchored stations and real face flops keep their full cell envelopes.
            occupied_rects = []
            for old in typ.get("ft_slots", []):
                if old["name"] in new_names:
                    continue
                cw, ch = old.get("bit_site_cell_um", CELL_UM)
                for row in old.get("bit_sites_um", []):
                    occupied_rects.extend((x, y, cw, ch) for x, y in row)
            for bus_sites in pins.values():
                for site in bus_sites.values():
                    x, y = input_site(site)
                    occupied_rects.append((x, y, *CELL_UM))
            for slot in slots:
                name = slot["name"]
                bits = sorted(pins[name + "_i"])
                if bits != sorted(pins[name + "_o"]):
                    raise SplitError(f"{tn}.{name}: pass-through bit endpoints differ")
                start = [input_site(pins[name + "_i"][bit]) for bit in bits]
                end = [input_site(pins[name + "_o"][bit]) for bit in bits]
                previous = slot["stations"]
                try:
                    placed = plan_slot(typ["outline_um"], obstacles, start, end,
                                       reach=float(self.raw.get("budgets", {}).get("ft_station_max_um", 405.0)),
                                       occupied=used, occupied_rects=occupied_rects)
                except StationPathError as exc:
                    raise SplitError(f"{tn}.{name}: safe pass-through banks: {exc}") from exc
                report = placed.pop("station_path_report")
                slot.update(placed)
                slot["note"] += " | macro-clear explicit bit banks, +{} PIN cycles".format(slot["stations"] - previous)
                self.rep.setdefault("pass_through_paths", []).append(dict(type=tn, slot=name,
                    old_stations=previous, stations=slot["stations"], **report))

    # ---------------------------------------------------------------- plan cells
    def _plan_cells(self, T):
        """split asbuilt.plan_cells per piece.  Returns the new document; cut routes for cell drivers are queued."""
        if any(ts.t.get("landing_base_type") or len(ts.parts) > 1 for ts in self.ts.values()):
            import split_plan_cells
            return split_plan_cells.split(self, T)
        src = self.ab.get("plan_cells")
        if not src:
            return None
        path = rpath(src)
        doc = json.loads(path.read_text())
        self.pc_path = path
        self.pc_routes = []
        out = copy.deepcopy(doc)
        TT = out["types"]
        self.rep["plan_cells"] = {}
        for tn, ts in self.ts.items():
            if tn not in TT:
                continue
            base_parts = [b for b in self.ts_parts(tn)]
            if len(base_parts) != 1:
                raise SplitError(f"{tn}: plan-cell split handles one partition per type ({base_parts})")
            base = base_parts[0]
            d = TT.pop(tn)
            if d.get("leaf_binds") or d.get("rewired"):
                raise SplitError(f"{tn}: plan cells with leaf_binds / rewired are not handled")
            new = [dict(bus_drivers=[], cells={}, leaf_binds=[], rewired=[], replicas=[]) for _ in range(ts.n)]
            for i in range(ts.n):
                # replicas: partitions sharing these cells; a replica of a split family type takes its own piece name
                allp = {b: nm for t2 in self.ts.values() for b, nm in t2.pname.items()}
                new[i]["replicas"] = [allp[r][i] if r in allp else r for r in d.get("replicas", [])]
            rec = dict(cells={}, bus_drivers={})

            def leaf_piece(inst):
                cores = {h["inst"]: h for h in ts.t.get("hard_cores", [])}
                if inst in cores:
                    return ts.core_piece(cores[inst])
                if inst in ts.content_piece:
                    return ts.content_piece[inst]
                rules = [(re.compile(rx), int(i)) for rx, i in self.spec.get("contents", {}).get(tn, [])]
                v = next((i for rx, i in rules if rx.fullmatch(inst)), None)
                if v is None:
                    raise SplitError(f"{tn}: plan-cell driver leaf {inst} has no piece")
                return v

            def route(frm, to, stem, width, kind, on_done):
                self.pc_routes.append((base, ts, frm, to, stem, width, kind, f"plan cell {stem}", on_done))

            self._efault_rewire = []
            for inst, c in d["cells"].items():
                if c["module"] == "ot_dp_efault":
                    self._split_efault(ts, base, inst, c, new, rec, route, d["cells"])
                    continue
                if (tn, inst) in getattr(self, "_efault_done", set()):
                    continue                        # an efault consumer, placed with its efault
                refs = {ts.bp(e["bus"]) for es in c["conns"].values() for e in es if "bus" in e} | \
                       {ts.bp(e["epoch"]) for es in c["conns"].values() for e in es if "epoch" in e} | \
                       {leaf_piece(e["inst"]) for es in c["conns"].values() for e in es if "inst" in e}
                if len(refs) != 1:
                    raise SplitError(f"{tn}: plan cell {inst} spans pieces {sorted(refs)}")
                i = refs.pop()
                new[i]["cells"][inst] = copy.deepcopy(c)
                rec["cells"][inst] = i
            for pf, inst, last in self._efault_rewire:
                # the fault consumer cell (in the fault piece) reads the end of the OR chain instead of the efault
                for nm, cc in new[pf]["cells"].items():
                    if nm == inst or nm.startswith(inst + "_or"):
                        continue
                    for es in cc["conns"].values():
                        for e in es:
                            if e.get("cell") == inst and e.get("port") == "fault":
                                e["cell"], e["port"] = last, "q"
            for bd in d.get("bus_drivers", []):
                pb = ts.bp(bd["bus"])
                drv_p = set()
                for e in bd["drivers"]:
                    if "inst" in e:
                        drv_p.add(leaf_piece(e["inst"]))
                    elif "bus" in e:
                        drv_p.add(ts.bp(e["bus"]))
                    elif "cell" in e:
                        drv_p.add(rec["cells"].get(e["cell"], ts.keep))
                if len(drv_p) != 1:
                    raise SplitError(f"{tn}: bus driver {bd['bus']} reads pieces {sorted(drv_p)}")
                pd = drv_p.pop()
                if pd == pb:
                    new[pb]["bus_drivers"].append(copy.deepcopy(bd))
                    rec["bus_drivers"][bd["bus"]] = pb
                    continue
                w = sum(int(e["bits"][1]) - int(e["bits"][0]) + 1 if "bits" in e else 1 for e in bd["drivers"])

                def done(sb, db, bd=bd, pd=pd, pb=pb, w=w, new=new):
                    new[pd]["bus_drivers"].append(dict(bus=sb, drivers=copy.deepcopy(bd["drivers"])))
                    new[pb]["bus_drivers"].append(dict(bus=bd["bus"], drivers=[dict(bus=db, bits=[0, w - 1])]))
                route(pd, pb, re.sub(r"^o_", "", bd["bus"]), w, "data", done)
                rec["bus_drivers"][bd["bus"]] = [pd, pb]
            for i in range(ts.n):
                TT[ts.tnames[i]] = new[i]
            self.rep["plan_cells"][tn] = rec
        return out

    def ts_parts(self, tn):
        return [p["name"] for p in self.raw["partitions"] if p["type"] == tn]

    def _split_efault(self, ts, base, inst, c, new, rec, route, cells=None):
        """ot_dp_efault over the in-bus epochs: one cell per piece over its own buses; the faults of the pieces without
        the fault bus ride cut routes to it and are ORed there (qkd_hp_or2, registered).  A fault that feeds a plan
        cell (no fault conn: e.g. u_fch.a) goes to that cell's piece; the cell then reads the OR chain end."""
        eqs = defaultdict(list)
        for e in c["conns"]["eq"]:
            eqs[ts.bp(e["epoch"])].append(e)
        fb = c["conns"].get("fault")
        consumer = None
        if fb is None:
            cons = [(nm, cc) for nm, cc in (cells or {}).items() if any(
                e.get("cell") == inst and e.get("port") == "fault" for es in cc["conns"].values() for e in es)]
            if len(cons) != 1:
                raise SplitError(f"{ts.tn}: efault {inst} has no fault bus and {len(cons)} consumer cells")
            consumer = cons[0][0]
            bdir = {b["name"]: b["dir"] for b in ts.t["buses"]}
            outs = {ts.bp(e["bus"]) for es in cons[0][1]["conns"].values() for e in es
                    if "bus" in e and bdir.get(e["bus"]) == "out"}
            if len(outs) != 1:
                raise SplitError(f"{ts.tn}: efault {inst} consumer {consumer} drives pieces {sorted(outs)}")
            pf = outs.pop()
            # the consumer sits in its output bus's piece; an input bus of another piece rides a cut route to it
            cc = copy.deepcopy(cons[0][1])
            new[pf]["cells"][consumer] = cc
            rec["cells"][consumer] = pf
            self._efault_done = getattr(self, "_efault_done", set()) | {(ts.tn, consumer)}
            for es in cc["conns"].values():
                for e in es:
                    if "bus" not in e or bdir.get(e["bus"]) != "in" or ts.bp(e["bus"]) == pf:
                        continue
                    pi = ts.bp(e["bus"])
                    w = int(e["bits"][1]) - int(e["bits"][0]) + 1 if "bits" in e else 1

                    def done_in(sb, db, e=e, pi=pi, w=w, src=dict(e)):
                        new[pi]["bus_drivers"].append(dict(bus=sb, drivers=[copy.deepcopy(src)]))
                        e["bus"], e["bits"] = db, [0, w - 1]
                    route(pi, pf, re.sub(r"^i_", "", e["bus"]), w, "data", done_in)
                    self.rep["notes"].append(f"{ts.tn}: plan cell {consumer} input {e['bus']} piece {pi} -> {pf} "
                                             "(cut route)")
        else:
            if len(fb) != 1 or "bus" not in fb[0]:
                raise SplitError(f"{ts.tn}: efault {inst} fault is not one bus")
            pf = ts.bp(fb[0]["bus"])
        rec["cells"][inst] = dict(pieces=sorted(eqs), fault_piece=pf)
        others = sorted(i for i in eqs if i != pf)
        for i, es in eqs.items():
            cc = copy.deepcopy(c)
            cc["conns"]["eq"] = es
            cc["params"] = dict(cc["params"], N=len(es))
            cc["age_rule"] = c.get("age_rule", "") + f" | {self.tag}: piece {i} of {len(eqs)} (AGE kept: max over a subset)"
            if i != pf:
                cc["conns"]["fault"] = []           # set by the cut route (done)
            elif consumer is not None:
                cc["conns"].pop("fault", None)
            new[i]["cells"][inst] = cc
        if pf not in eqs:
            raise SplitError(f"{ts.tn}: efault fault bus piece {pf} has no in bus (not handled)")
        prev = dict(cell=inst, port="fault", bits=[0, 0])
        if not others:
            return
        # the OR chain in the fault piece: or_k = qkd_hp_or2(a = previous, b = piece fault k)
        if consumer is None:
            new[pf]["cells"][inst]["conns"]["fault"] = []      # the efault output feeds the first OR (cell ref)
        chain = []
        for k, i in enumerate(others, 1):
            nm = f"{inst}_or{k}"
            chain.append(nm)
            new[pf]["cells"][nm] = dict(module="qkd_hp_or2", params={}, conns=dict(
                ck=[dict(net="clk")], a=[copy.deepcopy(prev)], b=[], q=[]))
            prev = dict(cell=nm, port="q", bits=[0, 0])

            def done(sb, db, i=i, nm=nm):
                new[i]["cells"][inst]["conns"]["fault"] = [dict(bus=sb, bits=[0, 0])]
                new[pf]["cells"][nm]["conns"]["b"] = [dict(bus=db, bits=[0, 0])]
            stem = re.sub(r"^o_", "", fb[0]["bus"]) if fb else f"{inst.removeprefix('u_')}_fault"
            route(i, pf, stem, 1, "data", done)
        if consumer is None:
            new[pf]["cells"][chain[-1]]["conns"]["q"] = copy.deepcopy(fb)
        else:
            new[pf]["cells"][chain[-1]]["conns"].pop("q")
            self._efault_rewire.append((pf, inst, chain[-1]))
            rec["cells"][inst]["consumer"] = consumer
        rec["cells"][inst]["or_chain"] = chain
        self.rep["notes"].append(f"{ts.tn}: {inst} split into {len(eqs)} pieces; fault OR chain {chain} in piece {pf} "
                                 f"(+{len(chain)} registered fault cycles)")

    # ---------------------------------------------------------------- landing network
    def _piece_of_pin(self, base, name):
        ts = self.ts[self.raw_type(base)]
        m = LAND_PIN.match(name)
        if getattr(ts, "head_recompose", False):
            # HEAD region-monitor pins: per bus (the edge follows its bus; the compose rewrites the status edges)
            hm = HEAD_BUS_PIN.match(name)
            bus = m.group(2) if m else hm.group(2) if hm else None
            if bus in {b["name"] for b in ts.t.get("buses", [])}:
                return ts.bp(bus), name
            if name in START_PINS or (hm and name.startswith("rst_start_raw_")):
                return ts.keep, name
            raise SplitError(f"{base}: landing network pin {name} has no piece")
        if name.startswith(("cland_up_", "fclk_out_cland_up")):
            return getattr(ts, "croot", ts.keep), name
        if name in START_PINS:
            return ts.keep, name
        cm = re.match(r"^(cland_dn_ready_|cland_dn_fault_|fclk_in_cland_dn_)(\d+)$", name)
        if cm:
            s, k = ts.child_map[int(cm.group(2))]
            return s, f"{cm.group(1)}{k}"
        if m:
            return ts.bp(m.group(2)), name
        raise SplitError(f"{base}: landing network pin {name} has no piece")

    def _landing_network(self):
        net = self.out["clock"].get("landing_network")
        if not net:
            return
        n = 0
        for e in net.get("edges", []):
            for side in ("src", "dst"):
                part = e[side]["part"]
                if part in self.pmap:
                    s, nm = self._piece_of_pin(part, e[side]["bus"])
                    e[side]["part"], e[side]["bus"] = self.pmap[part][s], nm
                    n += 1
                    ts = self.ts[self.raw_type(part)]
                    if side == "src" and s != ts.keep and re.fullmatch(r"cland_mon_(ready|fault|clk)__" + re.escape(part),
                                                                       e.get("id", "")):
                        # the collector root is not the name-keeping piece: its up edges are named by their child
                        # (the root piece); the base-named piece gets its own cland_mon_ edges below
                        e["id"] = e["id"][:-len(part)] + self.pmap[part][s]
        st = net.get("start_tree") or {}
        for u in st.get("uses", []):
            if u["part"] in self.pmap:
                ts = self.ts[self.raw_type(u["part"])]
                u["part"] = self.pmap[u["part"]][ts.keep]
        for o in st.get("open", []):
            if o.get("part") in self.pmap:
                raise SplitError(f"start tree open pin on a split partition {o}")
        add = []
        for base, names in self.pmap.items():
            ts = self.ts[self.raw_type(base)]
            keep = names[ts.keep]
            relays = {c["child_piece"]: c for c in ts.relay_links}

            def relay_edge(c):
                ch = names[c["child_piece"]]
                return dict(id=f"cland_relay__{ch}", src=dict(part=keep, bus=c.get("tx", "cland_rstart_out")),
                            dst=dict(part=ch, bus="cland_rstart_in"), kind="ctl", width=1, epoch=False,
                            max_hop_um=405, source_registered=True, capture_registered=True)
            for c in ts.coll_links:
                ch = names[c["child_piece"]]
                for w in ("ready", "fault"):
                    add.append(dict(id=f"cland_mon_{w}__{ch}", src=dict(part=ch, bus=f"cland_up_{w}"),
                                    dst=dict(part=names[c["parent_piece"]], bus=f"cland_dn_{w}_{c['index']}"),
                                    kind="ctl", width=1,
                                    epoch=False, max_hop_um=405, source_registered=True, capture_registered=True))
                if c["child_piece"] in relays:
                    add.append(relay_edge(relays.pop(c["child_piece"])))
            add += [relay_edge(c) for c in relays.values()]     # the collector root piece when it is a relay piece
        net["edges"] += add
        self.rep["landing_edges"] = dict(moved_ends=n, added=[e["id"] for e in add])

    def _collector_children(self):
        for base, names in self.pmap.items():
            ts = self.ts[self.raw_type(base)]
            for i, t in enumerate(ts.T):
                lc = t.get("clock", {}).get("landing_contract")
                if not lc:
                    continue
                for ch in lc.get("collector_children", []):
                    if "_piece" in ch:
                        ch["part"] = names[ch.pop("_piece")]

    def _reset_budgets(self):
        raw = self.out
        ins = raw["reset"].setdefault("in_sites", {})
        b = raw.setdefault("budgets", {})
        tw = raw["clock"].get("tap_window", {}).get("per_type_ps", {})
        for tn, ts in self.ts.items():
            old = ins.pop(tn, None)
            for i, nm in enumerate(ts.tnames):
                if old is not None and ts.cut.ppiece(old) == i:
                    ins[nm] = ts.cut.sh(old, i)
                else:
                    # a relay piece takes its reset from the keep piece across the shared cut (the collector link)
                    xy = [0.0, 0.0]
                    xy[1 - ts.cut.ax] = rnd(ts.infra_x + 12.96)
                    xy[ts.cut.ax] = rnd(ts.cut.ext(i) - 8.672) if i < ts.croot else 8.672
                    ins[nm] = xy
            if tn in b.get("id_straps_in_type_types", []):
                b["id_straps_in_type_types"] += [x for x in ts.tnames if x != tn]
            if tn in tw:
                for x in ts.tnames:
                    tw[x] = tw[tn]
            ist = (self.ab or {}).get("internal_stations_types")
        for k in ("cland_fit_resize_off_types", "dpl_legalizer_types", "cland_pinslot_dense_types", "cland_pinslot_off_types",
                  "cland_face_home_types"):
            for tn, ts in self.ts.items():
                if tn in b.get(k, []):
                    b[k] += [x for x in ts.tnames if x != tn]

    # ---------------------------------------------------------------- latency
    def _rows(self, raw, tn, bus, d):
        t = raw["partition_types"][tn]
        rows = [r for r in t.get("internal_stations", []) if r.get("conn") == "bus:" + bus]
        if d == "out":
            return max((len(r["regs_um"]) for r in rows), default=0)
        return max((len(r["regs_um"]) for r in rows), default=0)

    def _latency(self):
        import schema as S
        raw, base = self.out, self.raw
        bports = {p["id"]: p for p in base["ports"]}
        btype = {p["name"]: p["type"] for p in base["partitions"]}
        ntype = {p["name"]: p["type"] for p in raw["partitions"]}
        bdir = {}
        for tn, t in raw["partition_types"].items():
            for x in t.get("buses", []):
                bdir[(tn, x["name"])] = x["dir"]
        lanes = {l["id"]: l for l in raw["lanes"]}
        blanes = {l["id"]: l for l in base["lanes"]}
        # fixed cycles = source OUT stations + destination IN stations (native_istations rule): carry the moved ones
        for lid, ln in lanes.items():
            a, z = self.ports[ln["ports"][0]], self.ports[ln["ports"][-1]]
            sp, dp = a["src"]["part"], z["dst"]["part"]
            if sp not in self.ppart and dp not in self.ppart:
                continue
            new = self._rows(raw, ntype[sp], a["src"]["bus"], "out") if sp != "@die" and sp in ntype else 0
            new += self._rows(raw, ntype[dp], z["dst"]["bus"], "in") if dp != "@die" and dp in ntype else 0
            if lid in blanes:
                ba, bz = bports[blanes[lid]["ports"][0]], bports[blanes[lid]["ports"][-1]]
                bsp, bdp = ba["src"]["part"], bz["dst"]["part"]
                old = self._rows(base, btype[bsp], ba["src"]["bus"], "out") if bsp in btype else 0
                old += self._rows(base, btype[bdp], bz["dst"]["bus"], "in") if bdp in btype else 0
                f0 = int(ln.get("fixed_cycles", 0))
                if new != old:
                    if f0 < old and self.spec.get("carry_short_fixed"):
                        # FLOW-STRIPBODY-1121 (spec carry_short_fixed): a base lane whose fixed_cycles is already
                        # below its station rows (shared / folded rows the base bind accepted) carries the delta
                        self.rep.setdefault("short_fixed_carried", []).append(dict(lane=lid, fixed=f0, rows=old, new_rows=new))
                    elif f0 < old:
                        raise SplitError(f"lane {lid}: fixed_cycles {f0} < its station rows {old}")
                    # FLOW-STRIPBODY-R2 11-22: a carried short base lane never falls below its new station rows: the
                    # folded row that made it short may have left with the cut (lepe_mu_C t1 up_s_7N_L0 / L2: 3 -> 0 with
                    # 1 row; strict bind delivered 5 vs table 4, UNPRICED_KIT_STATIONS)
                    ln["fixed_cycles"] = carried_fixed(f0, old, new)
                    ln["note"] = (ln.get("note", "") + f" | {self.tag}: fixed {f0} -> {ln['fixed_cycles']} (internal "
                                  f"stations {old} -> {new}: legs cut at the piece boundary)").lstrip(" |")
                    self.rep["lanes_changed"].setdefault(lid, {})["fixed"] = [f0, ln["fixed_cycles"]]
            elif new:
                ln["fixed_cycles"] = new
        P = S.Plan(json.loads(json.dumps(raw)), None)
        lat = raw["latency"]["lanes"]
        changed = {}
        for lid in lanes:
            d = P.lane_latency(lid)
            old = lat.get(lid)
            ent = dict(d)
            ent["param"] = old.get("param", f"LAT_{lid}") if old else f"LAT_{lid}"
            for k in list(ent):
                if old is not None and k not in old and k not in ("param",):
                    pass
            if old is not None and {k: v for k, v in old.items() if k != "param"} != \
                    {k: v for k, v in ent.items() if k != "param"}:
                changed[lid] = dict(old=old.get("cycles"), new=ent["cycles"])
            lat[lid] = ent
        if self.spec.get("align_groups"):        # BIND-EQDEPTH 11-23: the split row declares its equal-depth groups
            raw["latency"]["align_groups"] = {**(raw["latency"].get("align_groups") or {}), **self.spec["align_groups"]}
            self.rep["align_groups"] = sorted(self.spec["align_groups"])
        touched = set(self.rep["lanes_changed"]) | set(self.rep["lanes_added"])
        bad = {l: v for l, v in changed.items() if l not in touched}
        self.rep["latency_changed"] = changed
        if bad:
            raise SplitError(f"latency of {len(bad)} untouched lanes changed: {dict(list(bad.items())[:5])}")
        def defect(lid):
            """BASE-DEFECT station delta of a base lane: its source OUT row + destination IN row corrections"""
            if lid not in blanes:
                return 0
            ba, bz = bports[blanes[lid]["ports"][0]], bports[blanes[lid]["ports"][-1]]
            d = 0
            for e in (ba["src"], bz["dst"]):
                ts = self.ts.get(btype.get(e["part"]))
                if ts is not None and e["bus"] in getattr(ts, "defect", {}):
                    o, n = ts.defect[e["bus"]]
                    d += n - o
            return d
        rows = []
        for lid in sorted(changed, key=_lane_sort_key):
            c = changed[lid]
            dd = defect(lid)
            rel = f"{self.spec['plan']} md5 {self.rep['base_md5']} {lid} {c['old']} cycles"
            if dd:
                rows.append(dict(id=f"{self.tag}:BASE-DEFECT:{lid}", lane=lid, parameter=lat[lid]["param"],
                                 added_cycles=dd, clock="clk_core (833 ps)", relative_to=rel,
                                 cycles=[c["old"], c["old"] + dd], kind="BASE-DEFECT",
                                 why="internal-station row corrected to its netlist core end (report.base_defect_rows)"))
            rows.append(dict(id=f"{self.tag}:{lid}", lane=lid, parameter=lat[lid]["param"],
                             added_cycles=c["new"] - c["old"] - dd, clock="clk_core (833 ps)",
                             relative_to=rel + (f" + BASE-DEFECT {dd:+d}" if dd else ""),
                             cycles=[c["old"] + dd, c["new"]], kind="SPLIT",
                             why="cut boundary registers / split internal stations"))
        for lid in self.rep["lanes_added"]:
            rows.append(dict(id=f"{self.tag}:{lid}", lane=lid, parameter=lat[lid]["param"], kind="SPLIT",
                             added_cycles=lat[lid]["cycles"], clock="clk_core (833 ps)",
                             relative_to="new cut lane (absent in the base plan): its whole latency is added on the "
                                         "paths it carries", cycles=[0, lat[lid]["cycles"]],
                             why=lanes[lid].get("note", "")))
        self.latency_rows = rows

    # ---------------------------------------------------------------- sidecar
    FEED_SRC = "rtl/common/ot_dp_feed.sv"

    def _gen_leg_leaves(self):
        """gen-mode types (leaf binding = contents[].bind + bus.leaf, gen_rtl): the pieces of a cut internal-station leg.
        The piece that holds the leaf: its (cut) bus takes the leaf.  Every other piece on the leg has no leaf for its two
        buses: it gets a feed-through content (ot_dp_feed) binding them, so no bus is left open."""
        rec = []
        for ts in getattr(self, "ts", {}).values():
            for tn in ts.tnames:
                t = self.out["partition_types"][tn]
                conts = {c["inst"]: c for c in t.get("contents", [])}
                if not any("bind" in c for c in conts.values()):
                    continue
                buses = {b["name"]: b for b in t["buses"]}
                for r in t.get("internal_stations", []):
                    if "of the crossing leg" not in r.get("note", ""):
                        continue
                    bus = buses[r["conn"][4:]]
                    la, ca = r.get("launch") or "", r.get("capture") or ""
                    leaf = next((x for x in (la, ca) if "." in x and not x.startswith("face") and " " not in x), None)
                    if leaf:
                        if leaf.split(".", 1)[0] not in conts:
                            raise SplitError(f"{tn}: leg {r['conn']} leaf {leaf} is not a content of this piece")
                        bus["leaf"] = leaf
                        rec.append([tn, bus["name"], leaf])
                        continue
                    if la.startswith("bus ") and ca.startswith("face bus "):
                        d, q = la[4:], ca[9:]
                    elif la.startswith(("bus ", "face")) and r["conn"][4:] in buses and buses[r["conn"][4:]]["dir"] == "out":
                        d, q = (la[4:] if la.startswith("bus ") else None), r["conn"][4:]
                    else:
                        d = q = None
                    if not d or d not in buses or q not in buses:
                        raise SplitError(f"{tn}: leg {r['conn']} piece row has no leaf and no bus pair to feed through")
                    inst = "u_feed_" + re.sub(r"\W", "_", q)
                    w = int(buses[q]["width"])
                    if int(buses[d]["width"]) != w:
                        raise SplitError(f"{tn}: feed-through {d} -> {q}: widths differ")
                    t["contents"].append(dict(inst=inst, module="ot_dp_feed", status="new", params={"W": w},
                                              bind={"d": f"bus:{d}", "q": f"bus:{q}"},
                                              note=f"{self.tag}: feed-through of the cut leg {r['conn']} (leaf in another piece)"))
                    conts[inst] = t["contents"][-1]
                    for b in (buses[d], buses[q]):
                        if b.get("leaf") and b["leaf"].split(".", 1)[0] not in conts:
                            b.pop("leaf")
                    if self.FEED_SRC not in t.get("sources", []):
                        t.setdefault("sources", []).append(self.FEED_SRC)
                    rec.append([tn, f"{d} -> {q}", inst])
        if rec:
            self.rep["gen_leg_leaves"] = rec

    def _head_cut_bus_geometry(self):
        """HEAD types place pins from their own bus geometry (ports carry no window) and the landing compose reads a bus's
        site from it: every cut port between two pieces of a region-monitor type also writes face / window_um (type frame)
        / layers / order on both end buses."""
        pieces = {}
        for ts in getattr(self, "ts", {}).values():
            if getattr(ts, "head_recompose", False):
                for base, names in ts.pname.items():
                    pieces.update({nm: base for nm in names})
        if not pieces:
            return
        parts = {q["name"]: q for q in self.out["partitions"]}
        n = 0
        for pr in self.out["ports"]:
            a, b = pr["src"]["part"], pr["dst"]["part"]
            if a not in pieces or b not in pieces or pieces[a] != pieces[b] or not pr.get("window_um") or not pr.get("face"):
                continue
            ax = 1 if pr["face"] in ("E", "W") else 0           # the window runs along this die axis
            for end, face in (("src", pr["face"]), ("dst", OPP[pr["face"]])):
                q = parts[pr[end]["part"]]
                if q.get("orient", "R0") != "R0":
                    raise SplitError(f"HEAD cut bus geometry: partition {q['name']} is not R0")
                t = self.out["partition_types"][q["type"]]
                bus = next(x for x in t["buses"] if x["name"] == pr[end]["bus"])
                bus.update(face=face, window_um=[rnd(v - q["origin_um"][ax], 4) for v in pr["window_um"]],
                           layers=list(pr["layers"]), order=pr.get("order", "lsb_low"))
                n += 1
        self.rep["head_cut_bus_geometry"] = n

    def _sidecar_head(self, sd):
        """HEAD region table (opentallas.fallback_head_regions.v1: regions[].parts is a COUNT, membership = part centre in
        box_um): every piece stays in its base partition's region (the box grows to hold the piece centres), the port rows
        follow the plan ports.  count_aligned / collector are derived data: left for the landing compose."""
        parts = {p["name"]: p for p in self.out["partitions"]}
        ca = (sd.get("count_aligned") or {}).get("parts", {})
        rec = {}
        for base, names in self.pmap.items():
            if not getattr(self.ts[self.raw_type(base)], "head_recompose", False):
                raise SplitError(f"HEAD region table: {base} is not a region-monitor type")
            tag = (ca.get(base) or {}).get("region")
            rg = [r for r in sd["regions"] if r["tag"] == tag]
            if len(rg) != 1:
                raise SplitError(f"HEAD region table: partition {base} has no single region ({tag})")
            r = rg[0]
            r["parts"] = int(r["parts"]) + len(names) - 1
            box = list(r["box_um"])
            for nm in names:
                q = parts[nm]
                w, h = self.out["partition_types"][q["type"]]["outline_um"]
                if q.get("orient", "R0") in ("R90", "R270"):
                    w, h = h, w
                x0, y0 = q["origin_um"]
                box = [min(box[0], x0), min(box[1], y0), max(box[2], x0 + w), max(box[3], y0 + h)]
            # no other partition centre may fall into the grown box
            for nm, q in parts.items():
                if nm in names:
                    continue
                w, h = self.out["partition_types"][q["type"]]["outline_um"]
                if q.get("orient", "R0") in ("R90", "R270"):
                    w, h = h, w
                cx, cy = q["origin_um"][0] + w / 2, q["origin_um"][1] + h / 2
                inside = lambda b: b[0] < cx < b[2] and b[1] < cy < b[3]
                if inside(box) and not inside(r["box_um"]):
                    raise SplitError(f"HEAD region table: grown box of region {tag} would take partition {nm}")
            rec[tag] = dict(parts=r["parts"], old_box=r["box_um"], box=[rnd(v, 4) for v in box])
            r["box_um"] = [rnd(v, 4) for v in box]
        moved = 0
        for r in sd["ports"]:
            pr = self.ports.get(r["port"])
            if pr is None:
                raise SplitError(f"sidecar row {r['port']}: no plan port")
            for k in ("src", "dst"):
                if r[k] != pr[k]["part"]:
                    r[k] = pr[k]["part"]
                    moved += 1
        # count-aligned START: the keep piece stays the region origin, every other piece is an intra-region RELAY of it
        # (cland_rstart_out -> cland_rstart_in, RELAY_STAGES counts): the K of a relay piece's landed ports moves with it.
        # The compose (clock_landing_plan._ca_relay_pins / _ca_relay_ports) writes the relay pins and ports from these roles.
        kch, relay = [], {}
        cab = sd.get("count_aligned")
        if cab:
            from count_align_bind import RELAY_STAGES
            for base, names in self.pmap.items():
                ts = self.ts[self.raw_type(base)]
                for i, nm in enumerate(names):
                    if i != ts.keep:
                        relay[nm] = names[ts.keep]
            for nm, org in relay.items():
                cab["parts"][nm] = dict(region=cab["parts"][org]["region"], role="relay", src=org, stages=RELAY_STAGES)
            for r in sd["ports"]:
                c = cab["ports"].get(r["port"])
                if c is None:
                    continue
                dk = (-RELAY_STAGES if r["dst"] in relay else 0) + (RELAY_STAGES if r["src"] in relay else 0)
                if dk:
                    kch.append([r["port"], c["K"], c["K"] + dk])
                    c["K"] = c["K"] + dk
        sd["recompose_required"] = sorted(n for names in self.pmap.values() for n in names)
        self.rep["sidecar"] = dict(form="head_regions", regions=rec, rows_renamed=moved, relay_parts=relay,
                                   K_changed=len(kch), recompose_required=sd["recompose_required"])
        self.rep["K_changes"] = kch

    def _sidecar(self):
        if self.side is None:
            return
        sd = self.side = copy.deepcopy(self.side)
        if any(isinstance(r.get("parts"), int) for r in sd["regions"]):
            return self._sidecar_head(sd)
        for r in sd["regions"]:
            for p in list(r["parts"]):
                if p in self.pmap:
                    r["parts"] += [x for x in self.pmap[p] if x != p]
        # the declared part -> region table (ca_region_table.py; bind refuses a partition missing from it): every piece
        # sits in its base partition's region (OPUS-FIX-S81-SVC-R6 11-21: svc_9_att "not in the table part_region")
        decl = sd.get("part_region")
        if isinstance(decl, dict):
            for base, names in self.pmap.items():
                if base in decl:
                    for x in names:
                        decl.setdefault(x, decl[base])
        moved = 0
        relay = {}
        for base, names in self.pmap.items():
            ts = self.ts[self.raw_type(base)]
            for i, nm in enumerate(names):
                if i != ts.keep:
                    relay[nm] = names[ts.keep]
        for r in sd["ports"]:
            pr = self.ports.get(r["port"])
            if pr is None:
                raise SplitError(f"sidecar row {r['port']}: no plan port")
            for k in ("src", "dst"):
                if r[k] != pr[k]["part"]:
                    r[k] = pr[k]["part"]
                    moved += 1
        ca = sd.get("count_aligned")
        kch = []
        if ca:
            from count_align_bind import RELAY_STAGES
            for nm, org in relay.items():
                ca["parts"][nm] = dict(region=ca["parts"][org]["region"], role="relay", src=org, stages=RELAY_STAGES)
            for r in sd["ports"]:
                c = ca["ports"].get(r["port"])
                if c is None:
                    continue
                dk = (-RELAY_STAGES if r["dst"] in relay else 0) + (RELAY_STAGES if r["src"] in relay else 0)
                if dk:
                    k0 = c["K"]
                    c["K"] = k0 + dk
                    kch.append([r["port"], k0, c["K"]])
        self.rep["sidecar"] = dict(rows_renamed=moved, relay_parts=relay, K_changed=len(kch),
                                   K_range=[min((x[2] for x in kch), default=None), max((x[2] for x in kch), default=None)])
        self.rep["K_changes"] = kch
        co = sd.get("collector")
        if co:
            for base, names in self.pmap.items():
                ts = self.ts[self.raw_type(base)]
                keep = names[ts.keep]
                bt = self.raw_type(base)
                row0 = co["types"].pop(bt)
                if ts.croot != ts.keep:
                    # the collector root is not the name-keeping piece: its part row (parent link, up edge) moves to
                    # the root piece's name; the base-named piece becomes a collector child below
                    root = names[ts.croot]
                    co["parts"][root] = co["parts"].pop(base)
                    co.setdefault("base_type_by_part", {})[root] = ts.tnames[ts.croot]
                    for e in co["edges"]:
                        if e["src"] == base:
                            e["src"] = root
                    bb = co.get("boot_budget", {}).get("local_registered_depths")
                    if isinstance(bb, dict) and base in bb:
                        bb[root] = bb[base]
                for i, nm in enumerate(names):
                    t = self.out["partition_types"][ts.tnames[i]]
                    lc = t["clock"]["landing_contract"]
                    row = copy.deepcopy(row0)
                    row["base_type"] = ts.tnames[i]
                    m = row["mask"]
                    m["inputs"] = [b for b in m["inputs"] if ts.bus_piece.get(b) == i]
                    m["outputs"] = [b for b in m["outputs"] if ts.bus_piece.get(b) == i]
                    m["children"] = len(lc.get("collector_children", []))
                    if i != ts.croot:
                        m["up_seam"] = False
                        up = [p["xy_um"] for p in lc["pins"] if p["name"] == "cland_up_ready"]
                        m["up_xy"] = list(up[0])
                        par = next((c["parent_piece"] for c in ts.coll_links if c["child_piece"] == i), ts.croot)
                        row["up_parent"] = names[par]
                    else:
                        m["up_xy"] = ts.cut.sh(m["up_xy"], i)
                    row["reset_entry_um"] = self.out["reset"]["in_sites"][ts.tnames[i]]
                    row["bands"] = copy.deepcopy(lc.get("bands", {}))
                    bg = {}
                    for b, g in row0.get("bus_geometry", {}).items():
                        if ts.bus_piece.get(b) != i:
                            continue
                        g = copy.deepcopy(g)
                        if g["face"] in (("E", "W") if ts.cut.ax == 1 else ("N", "S")):
                            g["window_um"] = [rnd(v - ts.cut.lo(i)) for v in g["window_um"]]
                        bg[b] = g
                    row["bus_geometry"] = bg
                    row["tree"] = None              # filled by _reset_trees
                    row["local_sources"] = []
                    row["children"] = []
                    co["types"][ts.tnames[i]] = row
                    if i != ts.croot:
                        par = next((c["parent_piece"] for c in ts.coll_links if c["child_piece"] == i), ts.croot)
                        co["parts"][nm] = dict(type=ts.tnames[i], parent=names[par], active=True)
                        co.setdefault("base_type_by_part", {})[nm] = ts.tnames[i]
                        bb = co.get("boot_budget", {}).get("local_registered_depths")
                        if isinstance(bb, dict) and base in bb:
                            bb[nm] = bb[base]
                    else:
                        co["parts"][nm]["type"] = ts.tnames[i]
                for e in co["edges"]:
                    if e["dst"] == base:
                        s, k = ts.child_map[int(e["dst_index"])]
                        e["dst"], e["dst_index"] = names[s], k
                for pn, p in co["parts"].items():
                    if p.get("parent") == base and pn not in names:
                        e = next(x for x in co["edges"] if x["src"] == pn)
                        p["parent"] = e["dst"]
                for c in ts.coll_links:
                    ch = names[c["child_piece"]]
                    hop = abs(c["up_xy"][0] - c["dn_xy"][0]) + abs(c["up_xy"][1] - c["dn_xy"][1])
                    co["edges"].append(dict(src=ch, dst=names[c["parent_piece"]], dst_index=c["index"], seam=False,
                                            hop_um=rnd(hop + 5.312, 3),
                                            data_cycles_added=0, boot_transport_extra_cycles=1))
        sd["note_type_split"] = (f"{self.tag}: {', '.join(self.ts)} split into pieces {[ts.tnames for ts in self.ts.values()]}; "
                                 "one landing region per base partition (origin = keep piece, the others count-aligned "
                                 "relays, K of their landed crossings shifted by the relay stages); cut ports are "
                                 "same-region (no landing row)")

    def _straps(self):
        import count_align_bind as CAB
        st = CAB.strap_ties(self.side["count_aligned"], self.out)
        out, dead = {}, set()
        for tn, ts in self.ts.items():
            for nm in ts.tnames:
                info = st["types"].get(nm)
                if info is None and self.spec.get("strapless_pieces") and nm != tn:
                    # FLOW-STRIPBODY-1121: a piece with no count-aligned crossing lands nothing: no count straps
                    info = dict(straps={})
                    self.rep["notes"].append(f"strap ties: {nm} has no count-aligned crossing (no count straps)")
                if info is None:
                    raise SplitError(f"strap ties: no entry for {nm}")
                t = self.out["partition_types"][nm]
                want = [dict(name=sp, width=w, note="OWNER 12.15a count strap (tied at the parent)")
                        for sp, w in sorted(info["straps"].items())]
                if nm != tn and not info["straps"]:
                    dead.add(nm)                       # a piece with no count strap holds no count frame (no relay role)
                have = t.get("count_straps", [])
                if [(x["name"], x["width"]) for x in have] != [(x["name"], x["width"]) for x in want]:
                    out[nm] = dict(was=len(have), now=len(want))
                if want:
                    t["count_straps"] = want
                elif "count_straps" in t:
                    del t["count_straps"]
        for tn, info in st["types"].items():
            if tn in self.out["partition_types"] and not any(tn in ts.tnames for ts in self.ts.values()):
                have = [(x["name"], int(x["width"])) for x in self.out["partition_types"][tn].get("count_straps", [])]
                if sorted(have) != sorted(info["straps"].items()):
                    self.rep["notes"].append(f"strap ties of untouched type {tn} differ from its count_straps")
        self.rep["count_straps_rederived"] = out
        if dead:
            self._drop_dead_relay_starts(dead)

    def _drop_dead_relay_starts(self, dead):
        """FLOW-STRIPBODY-R2 11-22: a piece type with no count-aligned crossing holds no count frame (clock_landings CA-MIXED-1:
        no relay role, so bind emits no rx flop and no cland_rstart_in port).  Drop its START relay: the cland_rstart_in pin,
        its cland_relay__ landing edge, and a keep-piece tx pin (cland_rstart_out*) no remaining relay edge uses; else
        gen's port bind fails (plan pin, no netlist port).  -> rep relay_starts_dropped."""
        net = self.out["clock"].get("landing_network") or {}
        parts = {p["name"]: p["type"] for p in self.out["partitions"]}
        gone = [e for e in net.get("edges", []) if str(e.get("id", "")).startswith("cland_relay__")
                and parts.get(e["dst"]["part"]) in dead and e["dst"]["bus"] == "cland_rstart_in"]
        if not gone:
            return
        net["edges"] = [e for e in net["edges"] if e not in gone]
        for nm in dead:
            lc = self.out["partition_types"][nm].get("clock", {}).get("landing_contract")
            if lc:
                lc["pins"] = [q for q in lc.get("pins", []) if q["name"] != "cland_rstart_in"]
        used = {(parts.get(e["src"]["part"]), e["src"]["bus"]) for e in net["edges"]}
        tx = {}
        for e in gone:
            tt, bus = parts.get(e["src"]["part"]), e["src"]["bus"]
            if (tt, bus) not in used:
                lc = self.out["partition_types"][tt].get("clock", {}).get("landing_contract")
                if lc:
                    lc["pins"] = [q for q in lc.get("pins", []) if q["name"] != bus]
                tx.setdefault(tt, []).append(bus)
        self.rep["relay_starts_dropped"] = dict(edges=sorted(e["id"] for e in gone), rx_types=sorted(dead), tx_pins=tx)

    # ---------------------------------------------------------------- reset trees + collector attach
    def _tap_repair(self):
        """grid+explicit pieces: the inherited clock.added_taps were placed for the whole type's sinks; a piece keeps
        them where they still serve (taps.grid_explicit_taps passes) and gets ADDED light taps where a tap is now over
        tap_max_sinks or reaches past tap_radius_um (x ADDED_TAP_RADIUS_SLACK): one new tap at the weighted centre of
        the sinks it cannot serve (the far ones, or the farther half of an over-full tap), on a legal site (outline
        margin, tap spacing, off the macro halos), appended (clk_t<n>: names of the existing taps never change).
        Types: every piece of this event plus spec tap_repair_types (pieces of an earlier split).  Fails closed on an
        empty inherited tap or no convergence."""
        import schema as S
        import taps as TP
        import reset_tree as RT
        from placement_obstacles import placement_boxes
        want = {nm for ts in self.ts.values() for nm in ts.tnames} | set(self.spec.get("tap_repair_types", []))
        want = sorted(t for t in want if (self.out["partition_types"].get(t, {}).get("clock") or {}).get("tap_mode")
                      == "grid+explicit")
        if not want:
            return
        P = S.Plan(json.loads(json.dumps(self.out)), self.plan_path)
        rep = {}
        for tn in want:
            ck_o = self.out["partition_types"][tn]["clock"]
            ck = P.types[tn]["clock"]
            cap, radius = int(ck.get("tap_max_sinks", 1500)), float(ck.get("tap_radius_um", 200.))
            lim = radius * TP.ADDED_TAP_RADIUS_SLACK
            w, h = P.types[tn]["outline_um"]
            clear = S.TAP_CLEAR_UM
            boxes = list(placement_boxes(P.types[tn], halo=clear).values())
            added = []
            for it in range(60):
                try:
                    TP.grid_explicit_taps(P, tn)
                    break
                except ValueError as e:
                    msg = str(e)
                out = TP.grid_explicit_sites(P, tn)
                n_grid = len(S._grid_taps(P, tn))
                sinks = TP.sink_sites(P, tn) + [(float(r["xy"][0]), float(r["xy"][1]), 1.0)
                                                 for r in RT.for_type(P, tn).get("relays", [])]
                load, far, who = TP.assign(out, sinks, cap, radius, max_distance_um=radius)
                bad = [i for i in range(n_grid, len(out)) if load[i] > cap or far[i] > lim + 1e-6 or load[i] == 0]
                if not bad:
                    raise SplitError(f"{tn}: tap repair: {msg} but no added tap is out of rule")
                i = bad[0]
                if load[i] == 0:
                    raise SplitError(f"{tn}: tap repair: added tap {out[i][0]} is empty ({msg})")
                tx, ty = out[i][1], out[i][2]
                mine = [(abs(sx - tx) + abs(sy - ty), sx, sy, sw) for (sx, sy, sw), k in zip(sinks, who) if k == i]
                if far[i] > lim + 1e-6:
                    grp = [m for m in mine if m[0] > radius]
                else:
                    mine.sort(reverse=True)
                    grp, acc = [], 0.0
                    for m in mine:
                        if acc >= load[i] / 2:
                            break
                        grp.append(m)
                        acc += m[3]
                W = sum(m[3] for m in grp)
                cx, cy = sum(m[1] * m[3] for m in grp) / W, sum(m[2] * m[3] for m in grp) / W
                taken = [(x, y) for _, x, y in out]
                site = None
                for r in range(0, 120):
                    ring = sorted({(dx, dy) for dx in range(-r, r + 1) for dy in (-(r - abs(dx)), r - abs(dx))})
                    for dx, dy in ring:
                        x, y = round(cx + dx * 2.16, 3), round(cy + dy * 2.16, 3)
                        if (clear <= x <= w - clear and clear <= y <= h - clear
                                and not any(abs(x - a) < clear and abs(y - b) < clear for a, b in taken)
                                and not any(a < x < c and b < y < d for a, b, c, d in boxes)):
                            site = [x, y]
                            break
                    if site:
                        break
                if site is None:
                    raise SplitError(f"{tn}: tap repair: no legal site near {cx:.1f},{cy:.1f}")
                nm = f"clk_t{len(out)}"
                for c in (ck, ck_o):
                    c.setdefault("added_taps", []).append(dict(name=nm, xy=site))
                added.append(dict(name=nm, xy=site, for_tap=out[i][0], why=msg.split(": ", 1)[-1]))
                TP._CACHE.clear()
                TP._clear_density_cache()
                P.__dict__.pop("_reset_tree_cache", None)
            else:
                raise SplitError(f"{tn}: tap repair did not converge in 60 added taps")
            if added:
                rep[tn] = added
        # proof on a fresh plan object (no cached trees / taps): every repaired type passes the grid+explicit rule
        TP._CACHE.clear()
        TP._clear_density_cache()
        P2 = S.Plan(json.loads(json.dumps(self.out)), self.plan_path)
        for tn in want:
            try:
                TP.grid_explicit_taps(P2, tn)
            except ValueError as e:
                raise SplitError(f"{tn}: tap repair proof failed: {e}") from None
        self.rep["tap_repair"] = rep

    def _forwarded_clock_sources(self):
        """density-tap pieces: a forwarded clock pin's source_clock_port / source_clock_tap names a tap of the WHOLE
        type.  A piece's density taps are re-derived from its own sink bins (other names, other sites), so the old
        name is absent from the piece or names a far tap (bind EMIT '<type>: forwarded clock source clk_t<n> is not a
        planned physical tap input').  Each pin takes the piece tap nearest to its old source tap.  Other tap modes
        keep the tap map of _clock (unchanged)."""
        todo = [(tn, ts) for tn, ts in self.ts.items() if (ts.t.get("clock") or {}).get("tap_mode") == "density"]
        if not todo:
            return
        import schema as S
        import taps as TP
        TP._CACHE.clear()
        TP._clear_density_cache()
        Pb = S.Plan(json.loads(json.dumps(getattr(self, "raw_premove", self.raw))), self.plan_path)
        P = S.Plan(json.loads(json.dumps(self.out)), self.plan_path)
        self.rep["forwarded_clock_sources"] = self._remap_clock_sources(
            todo, lambda tn: S.tap_grid(Pb, tn), lambda tn: S.tap_grid(P, tn))
        TP._CACHE.clear()
        TP._clear_density_cache()

    def _remap_clock_sources(self, todo, old_taps, new_taps):
        rep = {}
        for tn, ts in todo:
            old = {n: (x, y) for n, x, y in old_taps(tn)}
            base = {p["name"]: p for p in ts.t["clock"].get("landing_contract", {}).get("pins", [])}
            for i, nm in enumerate(ts.tnames):
                new, moved = None, 0
                for q in self.out["partition_types"][nm]["clock"].get("landing_contract", {}).get("pins", []):
                    p0 = base.get(q["name"], {})
                    for k in ("source_clock_port", "source_clock_tap"):
                        if k not in q or k not in p0:
                            continue
                        if p0[k] not in old:
                            raise SplitError(f"{tn}: pin {q['name']} {k} {p0[k]} is not a tap of the base type")
                        new = new or new_taps(nm)
                        xy = ts.cut.sh(list(old[p0[k]]), i)
                        tap = min(new, key=lambda s_: (abs(s_[1] - xy[0]) + abs(s_[2] - xy[1]), s_[0]))[0]
                        moved += tap != q[k]
                        q[k] = tap
                rep[nm] = moved
        return rep

    def _reset_trees(self):
        import schema as S
        import reset_tree as RT
        raw = self.out
        P = S.Plan(json.loads(json.dumps(raw)), self.plan_path)
        Pb = S.Plan(json.loads(json.dumps(self.raw)), self.plan_path)
        reach = float(self.raw.get("budgets", {}).get("ft_station_max_um", 405.0))
        norm = lambda o: json.dumps(o, sort_keys=True)  # noqa: E731
        changed, new_types = [], []
        piece_types = {nm for ts in self.ts.values() for nm in ts.tnames}
        for tn, t in raw["partition_types"].items():
            lc = t.get("clock", {}).get("landing_contract")
            if not lc or lc.get("collector_tree") is None or t.get("hard") or lc["collector_tree"].get("hard"):
                continue
            tree = json.loads(json.dumps(RT.for_type(P, tn)))
            if tn in piece_types:
                lc["collector_tree"] = tree
                self._attach(tn, lc, tree, reach)
                new_types.append(tn)
                continue
            old = json.loads(json.dumps(RT.for_type(Pb, tn)))
            if norm(old) != norm(tree):
                changed.append(tn)
        if changed:
            import collector_reattach as CRA
            for tn in changed:
                t = raw["partition_types"][tn]
                t["clock"]["landing_contract"]["collector_tree"] = json.loads(json.dumps(RT.for_type(P, tn)))
            sub_b = {"partition_types": {tn: self.raw["partition_types"][tn] for tn in changed}}
            sub_n = {"partition_types": {tn: raw["partition_types"][tn] for tn in changed}}
            r = CRA.reattach_plan(sub_b, sub_n, reach)
            if r["over"]:
                raise SplitError(f"collector reattach over reach on untouched types: {r['over']}")
            self.rep["trees_republished_untouched"] = changed
        self.rep["piece_trees"] = {tn: dict(depth=raw["partition_types"][tn]["clock"]["landing_contract"]["collector_tree"]["depth"],
                                            relays=len(raw["partition_types"][tn]["clock"]["landing_contract"]["collector_tree"]["relays"]))
                                   for tn in new_types}
        # sidecar collector rows follow the plan
        if self.side and self.side.get("collector"):
            st = self.side["collector"]["types"]
            for tn in new_types + changed:
                lc = raw["partition_types"][tn]["clock"]["landing_contract"]
                if tn not in st:
                    continue
                st[tn]["tree"] = copy.deepcopy(lc["collector_tree"])
                st[tn]["local_sources"] = copy.deepcopy(lc.get("collector_local_sources", []))
                st[tn]["children"] = copy.deepcopy(lc.get("collector_children", []))
                st[tn]["collector_root_node"] = lc.get("collector_root_node", "rst_root_n")
                st[tn]["collector_root_xy"] = list(lc["collector_tree"]["root"])
        # wavefront parents of the pieces (die-wide solve)
        wf = RT.wf_solve(P)
        par = wf.get("parent") or {}
        self.rep["reset_parents"] = {nm: par.get(nm) for ts in self.ts.values() for b in self.pmap
                                     if self.raw_type(b) == ts.tn for nm in self.pmap[b]}

    def _attach(self, tn, lc, tree, reach):
        """collector sources / children of a piece type onto the piece's own reset tree: the nearest tap relay
        (rst_n_t<k>) within reach of the status pin (sources keep their tree-leaf form)"""
        nodes = [r for r in tree["relays"] if re.fullmatch(r"rst_n_t\d+", r["q"])]
        if not nodes:
            raise SplitError(f"{tn}: reset tree has no tap relays")
        for grp in ("collector_local_sources", "collector_children"):
            for s in lc.get(grp, []):
                pts = s.get("status_pins_xy_um") or [s["xy_um"]]
                d = lambda r: max(abs(p[0] - r["xy"][0]) + abs(p[1] - r["xy"][1]) for p in pts)  # noqa: E731
                best = min(nodes, key=lambda r: (d(r), r["q"]))
                if d(best) > reach + 1e-6:
                    raise SplitError(f"{tn}: collector source {s.get('name', s.get('part'))} has no tap relay within "
                                     f"{reach} um ({d(best):.1f})")
                s["node"] = best["q"]
                s["tap"] = int(best["q"][7:])
        lc["collector_root_node"] = "rst_root_n"

    # ---------------------------------------------------------------- as-built manifest
    def _asbuilt(self):
        if not self.ab:
            self.ab_out = None
            return
        ab = copy.deepcopy(self.ab)
        mf = {"parts": {}}
        if ab.get("map_file"):
            # the map file is relative to the asbuilt's folder, else to the plan folder (an event input outside it)
            cands = [self.ab_path.parent / ab["map_file"], self.plan_dir / ab["map_file"]]
            f = next((c for c in cands if c.exists()), None)
            if f is None:
                raise SplitError(f"asbuilt map_file {ab['map_file']} not found in {[str(c.parent) for c in cands]}")
            mf = json.loads(f.read_text())
            self.map_file_source = f.resolve()  # map_file is manifest-relative, unlike the repo-base paths
        inline = ab.setdefault("map", {}).setdefault("parts", {})
        moved = {}
        for src in (mf.get("parts", {}), dict(inline)):
            for k, v in src.items():
                if not isinstance(v, list) or v[0] not in self.pmap:
                    if isinstance(v, str) and v in self.pmap:
                        ts = self.ts[self.raw_type(v)]
                        whole_keep = (self.spec.get("whole_map_to_keep") and ts.pname[v][ts.keep] == v
                                      and set(ts.content_piece.values()) <= {ts.keep})
                        explicit_keep = (self.spec.get("whole_map_keep_paths") or {}).get(k) == v and ts.pname[v][ts.keep] == v
                        if not (whole_keep or explicit_keep):
                            raise SplitError(f"map {k}: whole split partition {v} (needs a piece)")
                        # FLOW-STRIPBODY-1121 (spec whole_map_to_keep): every as-built content of the type sits in
                        # the keep piece (strip pieces hold only plan-generated face infrastructure), so the whole
                        # as-built instance stays mapped to the keep piece, which keeps the partition name
                        self.rep.setdefault("map_whole_to_keep", []).append(dict(inst=k, part=v))
                    continue
                base, loc = v
                ts = self.ts[self.raw_type(base)]
                i = self._local_piece(ts, loc)
                inline[k] = [self.pmap[base][i], loc]
                moved[k] = inline[k]
        ist = ab.get("internal_stations_types", [])
        for tn, ts in self.ts.items():
            if tn in ist:
                ab["internal_stations_types"] = ist = ist + [x for x in ts.tnames if x != tn]
        # native_station_exclude {type: [OUT bus]}: those OUT station chains stay KIT stations (asbuilt
        # internal_stations_buses scope = the type's other OUT station buses); a forward row whose plan lane the bind
        # does not use as an outgoing link cannot be realised natively (native_istations.annotate)
        for tn, ex in (self.spec.get("native_station_exclude") or {}).items():
            t = self.out["partition_types"].get(tn)
            if t is None or tn not in ab.get("internal_stations_types", []):
                raise SplitError(f"native_station_exclude: {tn} is not a natively stationed type of the output plan")
            bd = {b["name"]: b["dir"] for b in t["buses"]}
            outs = sorted({r["conn"][4:] for r in t.get("internal_stations", [])
                           if r["conn"].startswith("bus:") and bd.get(r["conn"][4:]) == "out"})
            if set(ex) - set(outs):
                raise SplitError(f"native_station_exclude {tn}: {sorted(set(ex) - set(outs))} are not OUT station buses")
            ab.setdefault("internal_stations_buses", {})[tn] = [b for b in outs if b not in ex]
            self.rep.setdefault("native_station_exclude", {})[tn] = list(ex)
        ab["note"] = f"{self.tag}: type split of {list(self.ts)} | " + ab.get("note", "")
        self.ab_out = ab
        self.rep["map_entries"] = len(moved)
        self.rep["map_pieces"] = dict(Counter(v[0] for v in moved.values()))

    def _census_route_ends(self, mp):
        """Extend source-bound witnesses through the native cut lanes generated for their moved face buses."""
        witnesses = mp.get("forward_routes", [])
        if not witnesses:
            return
        lanes = {r["id"]: r for r in self.out["lanes"]}
        ports = {r["id"]: r for r in self.out["ports"]}
        pieces = {piece: base for base, names in self.pmap.items() for piece in names}
        for route in witnesses:
            if not isinstance(route, dict) or not all(k in route for k in ("src", "dst")):
                continue
            chain = route.get("lanes") or []
            if (not isinstance(chain, list) or not chain or not all(isinstance(lid, str) for lid in chain)
                    or chain[0] not in lanes or chain[-1] not in lanes):
                continue
            first, last = ports[lanes[chain[0]]["ports"][0]], ports[lanes[chain[-1]]["ports"][-1]]
            for which, endpoint, how in (("src", first["src"], "leaf"), ("dst", last["dst"], "sink")):
                logical = mp.get("parts", {}).get(route[which])
                physical = endpoint["part"]
                base = pieces.get(physical)
                if logical == physical or base is None or pieces.get(logical) != base:
                    continue
                names = self.pmap[base]
                a, b = (logical, physical) if which == "src" else (physical, logical)
                starts, ends = names.index(a), names.index(b)
                lane, width = (chain[0], first["width"]) if which == "src" else (chain[-1], last["width"])
                selectors = route.get("lane_bits", {})
                bits = len(selectors[lane]) if lane in selectors else width
                matching = [r["lane"] for r in self.rep.get("census_routes", [])
                            if r["part"] == base and r.get("bus") == endpoint["bus"] and r["how"] == how
                            and (r["frm"], r["to"], r["bits"]) == (starts, ends, bits)]
                if len(matching) != 1:
                    raise SplitError(f"forward witness {route[which]}.{endpoint['bus']}: expected one typed cut lane, "
                                     f"got {matching}")
                if which == "src":
                    route["lanes"] = matching + route["lanes"]
                else:
                    route["lanes"] = route["lanes"] + matching
                    # Original outgoing lane prefill already stages source-side cuts. A final sink-side
                    # cut has no original outgoing consumer, so reserve its frozen driver before generic packing.
                    reserved = self.__dict__.setdefault("_census_sink_cuts", {})
                    cut = matching[0]
                    payload = (base, lane, tuple(selectors.get(lane, range(width))))
                    if reserved.setdefault(cut, payload) != payload:
                        raise SplitError(f"forward witnesses cannot reserve different payloads on cut lane {cut}")

    def _census(self, out_dir):
        """G0 census coverage (census_cov): the as-built leaf -> partition map moves the split partitions' leaves to
        their pieces (longest as-built local instance that prefixes the leaf, else the spec content rules) and lets the
        pieces forward like the whole partition did.  The plan's census paths are re-based on the output dir."""
        import os
        spec = self.out.get("census")
        if not spec:
            return {}
        if isinstance(spec, dict) and set(spec) == {"none"}:
            return {}                   # a plan without an as-built census (HEAD top-down plan: census {"none": reason})
        base_dir = rpath(self.spec["census_base"]) if self.spec.get("census_base") else self.plan_dir
        locs = defaultdict(set)
        akey = defaultdict(dict)        # piece partition -> {as-built name: local inst} (census leaves use as-built names)
        for k, v in (self.ab_out or {}).get("map", {}).get("parts", {}).items():
            if isinstance(v, list):
                locs[v[0]].add(v[1])
                akey[v[0]][k] = v[1]
        md5, moved = {}, Counter()
        for k, src in enumerate(spec):
            if not (base_dir / src["map"]).is_file():
                raise SplitError(f"census map {src['map']} not found under {base_dir} (set spec census_base to the "
                                 f"dir the plan's census paths are relative to)")
            mp = json.loads((base_dir / src["map"]).read_text())
            parts = mp.get("parts", {})
            for leaf, part in list(parts.items()):
                if part not in self.pmap:
                    continue
                ts = self.ts[self.raw_type(part)]
                cand = [loc for names in [self.pmap[part]] for pn in names for loc in locs.get(pn, ())
                        if leaf == loc or leaf.startswith(loc + "__")]
                acand = [(k2, loc) for pn in self.pmap[part] for k2, loc in akey.get(pn, {}).items()
                         if leaf == k2 or leaf.startswith(k2 + "__")]
                if cand:
                    i = self._local_piece(ts, max(cand, key=len))
                else:
                    try:
                        i = self._census_leaf_piece(ts, leaf)
                    except SplitError:
                        if not acand:
                            raise
                        i = self._local_piece(ts, max(acand, key=lambda c: len(c[0]))[1])
                parts[leaf] = self.pmap[part][i]
                moved[parts[leaf]] += 1
            fv = mp.get("forward_via", [])
            for j, rx in enumerate(fv):
                for base in self.pmap:
                    if rx == f"^{base}$":
                        fv[j] = f"^{base}(" + "|".join(re.escape(s) for s in self._suffixes()) + ")?$"
            for key in ("forward_routes", "bit_rules", "exempt"):
                records = mp.get(key, [])
                if key == "exempt":
                    records = [{k: v for k, v in row.items() if k not in {"reason", "replaced_by", "note"}} for row in records]
                if any(base in json.dumps(records) for base in self.pmap):
                    raise SplitError(f"census map {src['map']}: {key} names a split partition (not handled)")
            if self.spec.get("lane_reference") and mp.get("forward_routes"):
                self._census_route_ends(mp)
                mp["route_lane_reference"] = "split_lane_reference.json"
            elif any(isinstance(route, dict) and route.get("lane_bits") for route in mp.get("forward_routes", [])):
                raise SplitError("census forward route bit selections require a frozen lane reference")
            mp["note"] = f"{self.tag}: leaves of {sorted(self.pmap)} moved to their pieces | " + mp.get("note", "")
            name = f"census_map_split_{k}.json"
            md5[name] = jdump(mp, Path(out_dir) / name)
            for f in ("rows", "bitcon"):
                if src.get(f):
                    src[f] = os.path.relpath((base_dir / src[f]).resolve(), Path(out_dir).resolve())
            src["map"] = name
        self.rep["census_map_moved"] = dict(moved)
        return md5

    def _census_leaf_piece(self, ts, leaf):
        """a census leaf with no as-built map instance: its own name, then u_<leaf> (plan cells drop the u_ in the
        census), then spec census_alias {type: {leaf: local inst}}; a split plan cell answers with its fault piece"""
        alias = (self.spec.get("census_alias") or {}).get(ts.tn, {})
        for loc in (leaf, "u_" + leaf, alias.get(leaf)):
            if loc is None:
                continue
            cell = (self.rep.get("plan_cells", {}).get(ts.tn, {}).get("cells", {}) or {}).get(loc)
            if isinstance(cell, dict) and "fault_piece" in cell:
                return int(cell["fault_piece"])
            try:
                return self._local_piece(ts, loc)
            except SplitError:
                continue
        raise SplitError(f"{ts.tn}: census leaf {leaf} has no piece (add spec census_alias)")

    def _suffixes(self):
        ps = list(self.spec["parts"]) + [p for v in (self.spec.get("parts_by_type") or {}).values() for p in v]
        return sorted({p.get("suffix", "") for p in ps if p.get("suffix")}, key=len, reverse=True)

    def _local_piece(self, ts, loc):
        cores = {h["inst"]: h for h in ts.t.get("hard_cores", [])}
        if loc in cores:
            return ts.core_piece(cores[loc])
        if loc in ts.content_piece:
            return ts.content_piece[loc]
        rules = [(re.compile(rx), int(i)) for rx, i in self.spec.get("contents", {}).get(ts.tn, [])]
        v = next((i for rx, i in rules if rx.fullmatch(loc)), None)
        if v is None:
            raise SplitError(f"{ts.tn}: map local {loc} has no piece")
        return v

    # ---------------------------------------------------------------- write
    def _stage_pin_tables(self, out):
        """Keep plan-relative hard-core pin tables usable when this output feeds another split."""
        refs = set()
        def visit(value):
            if isinstance(value, dict):
                for key, item in value.items():
                    if key == "pins_file" and isinstance(item, str):
                        refs.add(item)
                    else:
                        visit(item)
            elif isinstance(value, list):
                for item in value:
                    visit(item)
        visit(self.out)
        hashes = {}
        for name in sorted(refs):
            path = Path(name)
            if path.is_absolute():
                continue
            dest = out / path
            if not dest.resolve().is_relative_to(out.resolve()):
                raise SplitError(f"pins_file {name}: relative pin table escapes output folder")
            source = self.plan_dir / path
            if not source.is_file():
                raise SplitError(f"pins_file {name}: source table missing under {self.plan_dir}")
            payload = source.read_bytes()
            dest.parent.mkdir(parents=True, exist_ok=True)
            if dest.exists() or dest.is_symlink():
                dest.unlink()
            dest.write_bytes(payload)
            hashes[name] = hashlib.md5(payload).hexdigest()
        return hashes

    def _lane_reference(self, out):
        """publish the base bind's frozen lane payloads (spec lane_reference) for the split bind: every split base
        partition's group becomes its pieces. Preserve all base lanes, cells and source receipts, and reserve any
        new sink-side census cut for its existing incoming driver. The binder prefill honors that reservation."""
        ref = json.loads(rpath(self.spec["lane_reference"]).read_text())
        if ref.get("schema") != "opentallas.split_lane_reference.v1" or not isinstance(ref.get("part_groups"), dict):
            raise SplitError(f"lane_reference {self.spec['lane_reference']}: not a split lane reference")
        groups = ref["part_groups"]
        for base, names in self.pmap.items():
            if groups.get(base) != [base]:
                raise SplitError(f"lane_reference: base partition {base} has group {groups.get(base)} (the reference "
                                 f"must be exported from the bind of the unsplit base plan)")
            groups[base] = list(names)
        ids = {x["id"] for x in self.out.get("lanes", [])}
        gone = sorted(r["id"] for r in ref.get("lanes", []) if r["id"] not in ids)
        if gone:
            raise SplitError(f"lane_reference: {len(gone)} base lanes are not in the split plan, e.g. {gone[:5]}")
        reserved = getattr(self, "_census_sink_cuts", {})
        if reserved:
            from split_bind_routes import payload_sha256
            lanes = ref["lanes"]
            if payload_sha256(lanes) != ref.get("payload_sha256"):
                raise SplitError("cannot reserve a cut from a stale original lane payload digest")
            frozen = {r["id"]: r["drivers"] for r in lanes}
            for cut, (base, lane, indices) in sorted(reserved.items()):
                if cut in frozen or lane not in frozen or any(type(i) is not int or not 0 <= i < len(frozen[lane])
                                                               for i in indices):
                    raise SplitError(f"cut lane {cut}: cannot reserve payload of {lane} at bits {indices}")
                lanes.append(dict(id=cut, src=base, dst=base, drivers=[frozen[lane][i] for i in indices]))
            ref["payload_sha256"] = payload_sha256(lanes)
        self.rep["lane_reference"] = dict(lanes=len(ref["lanes"]), bits=sum(len(r["drivers"]) for r in ref["lanes"]),
                                          census_sink_cuts=sorted(reserved),
                                          payload_sha256=ref.get("payload_sha256"),
                                          groups={b: list(n) for b, n in self.pmap.items()})
        txt = json.dumps(ref, separators=(",", ":")) + "\n"
        p = out / "split_lane_reference.json"
        if p.exists() or p.is_symlink():
            p.unlink()
        p.write_text(txt)
        return hashlib.md5(txt.encode()).hexdigest()

    def write(self, out_dir, rel_dir):
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        md5 = self._census(out)
        md5.update(self._stage_pin_tables(out))
        cp = self.spec.get("cap_projection")
        if cp:
            # R-CAP per piece: placed movable cells ~= registers in the piece (sink bins by centre) x the anchor kit's
            # movable-per-register ratio x split overhead (hard cores excluded: the anchor's GPL movable count)
            rows = []
            for tn, ts in self.ts.items():
                for i, nm in enumerate(ts.tnames):
                    sb = getattr(ts, "sink_bins", None)
                    if not sb:
                        continue
                    old_regs = sum(int(b[2]) for b in sb[i]["bins"])
                    added_regs = getattr(self, "added_clock_cells", {}).get(nm, 0)
                    regs = old_regs + added_regs
                    proj = int(round(regs * float(cp["movable_per_register"]) * float(cp.get("overhead", 1.03))))
                    rows.append(dict(type=nm, base=tn, piece=i, registers=regs, source_registers=old_regs, added_cut_registers=added_regs, projected_movable=proj,
                                     verdict="OVER" if proj > 400_000 else "TARGET" if proj > 250_000 else "OK"))
            self.rep["cap_projection"] = dict(method=cp, rows=rows)
        for tn, ts in self.ts.items():
            for i, nm in enumerate(ts.tnames):
                ck = self.out["partition_types"][nm].get("clock") or {}
                if nm in getattr(self, "sink_abs", {}) and ck.get("sink_bins_file") == self.sink_abs[nm]:
                    (out / "sink_bins").mkdir(exist_ok=True)
                    md5[f"sink_bins/{nm}.json"] = jdump(ts.sink_bins[i], out / "sink_bins" / f"{nm}.json")
                    ck["sink_bins_file"] = f"{rel_dir}/sink_bins/{nm}.json"
        self._gen_leg_leaves()
        self._head_cut_bus_geometry()
        txt = json.dumps(self.out)
        p = out / "plan_c.json"
        if p.exists() or p.is_symlink():
            p.unlink()
        p.write_text(txt)
        md5["plan_c.json"] = hashlib.md5(txt.encode()).hexdigest()
        if self.side is not None:
            # only the split pieces' rows are re-filled (_reset_trees); base rows that have no tree in the base sidecar
            # (hard / tree-less types) are carried unchanged (OPUS-FIX-S81-SVC-R6 11-21: sidecar_svc_h8_1120 has 130 such
            # rows, so every split of it failed here)
            pieces = {nm for ts in self.ts.values() for nm in ts.tnames}
            bad = sorted(n for n, r in self.side.get("collector", {}).get("types", {}).items()
                         if n in pieces and r.get("tree") is None)
            if self.side.get("recompose_required"):
                bad = []                # HEAD region table: the collector rows are rewritten by the landing compose
            if bad:
                raise SplitError(f"sidecar collector row without a tree: {bad[:5]}")
            txt = json.dumps(self.side, separators=(",", ":"))
            p = out / "eW_sidecar.json"
            if p.exists() or p.is_symlink():
                p.unlink()
            p.write_text(txt)
            md5["eW_sidecar.json"] = hashlib.md5(txt.encode()).hexdigest()
        if self.ab_out is not None:
            if getattr(self, "map_file_source", None) is not None:
                map_rel = Path("inputs") / self.map_file_source.name
                (out / map_rel).parent.mkdir(parents=True, exist_ok=True)
                md5[str(map_rel)] = jdump(json.loads(self.map_file_source.read_text()), out / map_rel)
                self.ab_out["map_file"] = str(map_rel)
            if self.pc_out is not None:
                md5["plan_cells.json"] = jdump(self.pc_out, out / "plan_cells.json")
                self.ab_out["plan_cells"] = f"{rel_dir}/plan_cells.json"
            self.ab_out["clock_landing_table"] = f"{rel_dir}/eW_sidecar.json"
            if self.spec.get("lane_reference"):
                md5["split_lane_reference.json"] = self._lane_reference(out)
                self.ab_out["split_lane_reference"] = f"{rel_dir}/split_lane_reference.json"
            b = self.ab_out.get("base")
            if b:
                # the manifest base (repo root, relative to the plan folder): re-based on the output folder when it
                # sits at another depth (bind resolves it next to the --asbuilt file; manifest paths stay relative)
                import os
                want = Path(b).resolve() if Path(b).is_absolute() else (self.plan_dir / b).resolve()
                if Path(b).is_absolute() or (out / b).resolve() != want:
                    self.ab_out["base"] = os.path.relpath(want, out.resolve())
            md5["asbuilt_vN.json"] = jdump(self.ab_out, out / "asbuilt_vN.json")
        md5["latency_rows.json"] = jdump(dict(schema="opentallas.latency_rows.v1", rule="R-RTL-6", event=self.tag,
                                              rows=self.latency_rows), out / "latency_rows.json")
        self.rep["md5"] = md5
        jdump(self.rep, out / "report.json")
        return md5


def _ts_report_json(o):
    return json.loads(json.dumps(o, default=str))


def census(spec, bind_dir):
    """crossing bits of a base bind that the split cuts, per partition of the family (spec.census input):
      transit  [{hub: partition, bus, how: leaf | fwd:<in bus> | sink, frm, to, bits}]  bits whose bus window sits in
               another piece than their driver / sink
      intra    [[partition, src top, sink top, frm, to, bits]]  leaf -> leaf bits inside the partition across a cut
      ends     {partition: {bus: [[drv | fwd | sink, local inst or in bus, piece, bits]]}}  netlist ends of every bus
      drv_pins {partition: {bus: [[cell, port, bits]]}}  driver pins of the OUT buses
    A leaf's piece: the longest content / hard core that prefixes its as-built local instance, else the spec
    content rules on the local instance; '?<local>' when neither (reported, never routed)."""
    from bind_sink_sidecar import required_sink_sidecar
    try:
        sink_path = required_sink_sidecar(bind_dir)
    except (FileNotFoundError, ValueError) as exc:
        raise SplitError(str(exc)) from exc
    ev = Event({k: v for k, v in spec.items() if k != "census"})     # the census is this command's OUTPUT
    plan_dir = ev.plan_dir
    ab = ev.ab or {}
    mf = {}
    if ab.get("map_file"):
        # relative to the asbuilt folder, else to the plan folder (the lookup of Event._asbuilt; FLOW-STRIPBODY-1121)
        cands = [ev.ab_path.parent / ab["map_file"], plan_dir / ab["map_file"]]
        f = next((c for c in cands if c.exists()), None)
        if f is None:
            raise SplitError(f"asbuilt map_file {ab['map_file']} not found in {[str(c.parent) for c in cands]}")
        mf = json.loads(f.read_text())
    parts = {**mf.get("parts", {}), **ab.get("map", {}).get("parts", {})}
    rules = [(re.compile(a), b) for a, b in mf.get("rules", [])]
    TS, BP = {}, {}
    for tn, ts in ev.ts.items():
        ts.compute_bus_pieces()
        ts.content_pieces()
        for p in ev.raw["partitions"]:
            if p["type"] == tn:
                TS[p["name"]], BP[p["name"]] = ts, ts.bus_piece
    cache = {}

    def lookup(cell):
        if cell in cache:
            return cache[cell]
        p, res = cell, (None, None)
        while True:
            if p in parts:
                v = parts[p]
                res = (v[0], v[1]) if isinstance(v, list) else (v, None)
                break
            if "." not in p:
                break
            p = p.rsplit(".", 1)[0]
        if res[0] is None:
            res = next(((pt, None) for rx, pt in rules if rx.fullmatch(cell)), res)
        cache[cell] = res
        return res

    def piece(cell):
        pt, loc = lookup(cell)
        if pt not in TS:
            return pt, None
        nm = loc or cell
        segs = nm.split(".")
        for k in range(len(segs), 0, -1):
            try:
                return pt, ev._local_piece(TS[pt], ".".join(segs[:k]))
            except SplitError:
                continue
        return pt, "?" + nm

    lat = json.loads((Path(bind_dir) / "bind_latency.json").read_text())["buses"]
    byid = {L["lane"]: L for L in lat}
    T, ENDS, PINS, unk = defaultdict(Counter), defaultdict(Counter), defaultdict(Counter), Counter()
    for L in lat:
        for side in ("src", "dst"):
            h = L[side]
            if h not in TS or side != "src":
                continue
            bus = L["bus_out"]
            if bus not in BP[h]:
                unk[("src-bus-not-planned", h, bus)] += 1
                continue
            bp = BP[h][bus]
            for it in L["source_bits"]:
                if it[0] == "leaf":
                    pt, pc = piece(it[1])
                    if pt != h:
                        unk[("leafsrc-notin", h, it[1][:40])] += 1
                        continue
                    ENDS[(h, bus)][("drv", lookup(it[1])[1] or it[1], pc)] += 1
                    PINS[(h, bus)][(it[1], it[2])] += 1
                    if pc != bp:
                        T[(h, bus, "leaf")][(pc, bp)] += 1
                else:
                    Li = byid[it[1]]
                    if Li["dst"] != h:
                        unk[("fwd-notin", h)] += 1
                        continue
                    pi = BP[h].get(Li["bus_in"])
                    if pi is None:
                        unk[("fwd-bus-not-planned", h, Li["bus_in"])] += 1
                        continue
                    ENDS[(h, bus)][("fwd", Li["bus_in"], pi)] += 1
                    if pi != bp:
                        T[(h, bus, "fwd:" + Li["bus_in"])][(pi, bp)] += 1
    inbits = defaultdict(set)
    for L in lat:
        if L["dst"] not in TS:
            continue
        for it in L["source_bits"]:
            if it[0] == "leaf":
                inbits[(L["dst"], f"{it[1]}.{it[2]}[{it[3]}]")].add(L["bus_in"])
            else:
                sb, hops = it, 0
                while sb and sb[0] != "leaf" and hops < 64:     # a forwarded bit: follow the forward chain to its leaf
                    Li = byid[sb[1]]
                    sb = Li["source_bits"][sb[2]] if sb[2] < len(Li["source_bits"]) else None
                    hops += 1
                if sb and sb[0] == "leaf":
                    inbits[(L["dst"], f"{sb[1]}.{sb[2]}[{sb[3]}]")].add(L["bus_in"])
    sinks = json.loads(sink_path.read_text())
    intra, intra_pins, miss = Counter(), Counter(), Counter()
    direct_cuts, expression_cuts = defaultdict(set), defaultdict(set)
    for k, desc in sinks.items():
        if len(desc) < 2:
            continue
        expr = desc[0] in ("or", "and") and isinstance(desc[1], list)
        sources = desc[1] if expr else [desc[1]]
        kc = k.rsplit(".", 1)[0]
        kp, kpc = piece(kc)
        if kp not in TS:
            continue
        for source in dict.fromkeys(r for r in sources if isinstance(r, str)):
            # A generated hierarchy may contain indices before the terminal pin.
            sc, sep, source_pin = source.rpartition(".")
            if not sep:
                sc = source_pin
            sp, spc = piece(sc)
            if sp == kp:
                if spc != kpc:
                    a = (kp, sc.split(".")[0][:40], kc.split(".")[0][:40], spc, kpc)
                    pin = source_pin.split("[", 1)[0]
                    intra[a] += 1
                    intra_pins[(*a, pin)] += 1
                continue
            buses = inbits.get((kp, source))
            if not buses:
                miss[(kp, sp)] += 1
                continue
            for bus in buses:
                if bus not in BP[kp]:
                    unk[("sink-bus-not-planned", kp, bus)] += 1      # reset / strap nets bound outside the plan buses
                    continue
                bp = BP[kp][bus]
                ENDS[(kp, bus)][("sink", lookup(kc)[1] or kc, kpc)] += 1
                if bp == kpc:
                    continue
                key = (kp, bus, "sink"), (bp, kpc)
                if expr:
                    expression_cuts[key].add(source)
                else:
                    direct_cuts[key].add(source)
                    T[key[0]][key[1]] += 1
    # Many Boolean sinks can use the same existing face bit in one piece. Add that conductor once.
    for (key, edge), sources in expression_cuts.items():
        extra = len(sources - direct_cuts.get((key, edge), set()))
        if extra:
            T[key][edge] += extra
    transit = [dict(hub=h, bus=bus, how=how, frm=a, to=b, bits=n)
               for (h, bus, how), c in sorted(T.items()) for (a, b), n in sorted(c.items(), key=str)]
    ends, pins = defaultdict(dict), defaultdict(dict)
    for (h, bus), c in ENDS.items():
        ends[h][bus] = [[r, n, p, k] for (r, n, p), k in sorted(c.items(), key=str)]
    for (h, bus), c in PINS.items():
        pins[h][bus] = [[cell, port, n] for (cell, port), n in sorted(c.items(), key=str)]
    unplaced = sorted({x for r in transit for x in (r["frm"], r["to"]) if isinstance(x, str)} |
                      {x for k in intra for x in k[3:5] if isinstance(x, str)})
    return dict(ends=ends, drv_pins=pins, transit=transit, intra=[list(k) + [n] for k, n in intra.items()],
                intra_pin_routes=[dict(hub=h, src=sc, dst=kc, frm=a, to=b, port=pin, bits=n)
                                  for (h, sc, kc, a, b, pin), n in sorted(intra_pins.items())],
                unknown=[[*map(str, k), n] for k, n in unk.most_common()],
                missed_sinks=[[*map(str, k), n] for k, n in miss.most_common()], unplaced=unplaced)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("split")
    s.add_argument("spec")
    s.add_argument("--out", required=True, help="plan dir (cp -al of the base plan dir; changed files are replaced)")
    s.add_argument("--rel", help="repo-relative path of --out for the manifest (default: derived)")
    c = sub.add_parser("census")
    c.add_argument("spec")
    c.add_argument("--bind", required=True, help="base bind output dir (bind_latency.json, bind_sinks.json)")
    c.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    spec = json.loads(Path(a.spec).read_text())
    if a.cmd == "census":
        try:
            cen = census(spec, a.bind)
        except SplitError as e:
            print(f"type_split: FAIL {e}", file=sys.stderr)
            return 2
        jdump(cen, Path(a.out))
        print(json.dumps(dict(transit=len(cen["transit"]), intra=len(cen["intra"]), unplaced=cen["unplaced"][:20],
                              unknown=cen["unknown"][:5], missed_sinks=cen["missed_sinks"][:5])))
        return 1 if cen["unplaced"] else 0
    try:
        ev = Event(spec)
        ev.out_dir = Path(a.out).resolve()
        ev.run()
        ev.port_geometry_check()
        out = Path(a.out).resolve()
        rel = a.rel or str(out.relative_to(ROOT))
        md5 = ev.write(out, rel)
    except SplitError as e:
        print(f"type_split: FAIL {e}", file=sys.stderr)
        return 2
    r = ev.rep
    print(json.dumps(dict(types={tn: ts.tnames for tn, ts in ev.ts.items()}, ports_added=len(r["ports_added"]),
                          lanes_added=len(r["lanes_added"]), lanes_changed=len(r["lanes_changed"]),
                          latency_changed=len(r["latency_changed"]), md5=md5)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
