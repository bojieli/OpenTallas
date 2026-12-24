#!/usr/bin/env python3
"""apply_hard_core_move_override.py PLAN_IN OUT --type T --move INST=DX,DY [--move ...] [--min-gap-um G] [--halo-um H] [--note N] --why W
                                   [--displace-riders DX,DY [--max-hop-um 405]] [--stable-tap-names [--tap-nearest-um R] [--max-tap-move-um 405]] [--defer-covered]

KV-PV-REBUILD 2026-12-15 (COORD-approved lever 2, arm a3): a narrow, private --plan override that moves named hard cores of ONE
partition type by an exact offset, in the same receipted style as apply_type_m9_grant_override.py.  Gen then derives macro_place.tcl,
the landing bands (landing_contract.json) and every other kit record from the moved plan consistently; nothing is hand-edited in a kit.

Writes a new plan identical to PLAN_IN except partition_types[T].hard_cores[i].origin_um of each named core.  Refuses (writes nothing):
  * OUT exists (never clobbers); INST missing or ambiguous in T.hard_cores; an offset not on the 0.054 x 0.27 site grid;
  * a moved footprint outside the type outline less --edge-um (default 4.32 = the kit core margin);
  * a moved footprint closer than --min-gap-um (default 10.8 = kit_contract.MIN_CHANNEL_UM) to any other hard core of T;
  * PLAN-LEVEL RIDER CHECK (macro_ride.py semantics at plan level): every [x, y] coordinate pair anywhere in the type record
    (clock taps, landing contract / reader records, relay_sites, internal_stations, relay_polylines, ft_slots regs, ...;
    hard_cores excluded) is classed.  ATTACHED = strictly inside a moved core's OLD footprint (its own taps / pins): it moves with
    the core by the same offset.  Every other point stays.  VERIFY on the final layout: no staying point inside a moved core's NEW
    footprint grown by --halo-um (default 0.5, as macro_ride.py), and no ridden point inside an unmoved hard core.  Staying points
    within the halo of an OLD footprint are listed (info), so their longer hop can be judged.
  * TAP-NAME CHECK: schema.tap_grid of the type before and after the move.  Density-mode taps are derived from free area and
    named by enumeration, so a move can re-derive them: any tap NAME that rebinds to another site (> --tap-tol-um, default 0.1)
    or vanishes refuses the move unless --tap-remap {old: new} covers every such name (rebinding pairs, added and removed taps
    are printed and recorded).  Without it, clock.tap_offset rows, forwarded-clock export sources and die clock landings keyed by
    tap name would silently point at other taps (found on kv3_pv_v4ne vports -97.2 um: clk_t113..t121 rebound, clk_t122 added).
  * --displace-riders DX,DY (KV-PV2NE 12-16, COORD go for the C5 kv3_pv_v1e cland move): a STAYING point of a rider class that
    the moved core's NEW footprint (+halo) would cover is not a refusal but is shifted by k x (DX, DY), k = 1, 2, ... to the nearest
    legal spot: inside the outline less --edge-um, outside every hard core of the final layout (+halo).  Rider classes only:
    clock.landing_contract.collector_tree.relays[i].xy, clock.landing_raw_branches[i].stages[j].xy_um,
    internal_stations[i].regs_um[j], relay_sites.<key>, reset.consumer_sites_um[i] (the relay sites the reset record mirrors);
    any other covered point still refuses.  Points that started on one site move together (a relay chain often stacks several
    pad relays on one site); any other displaced point never lands on a site already used by a staying or displaced point.  REACH: after the shift every hop
    that touches a displaced point -- a collector relay to its driver (q == d) and to the relays it drives, a raw-branch stage to its
    neighbours in the same list, a station register to its neighbours and the first / last register to the station's from_um /
    to_um -- must be <= --max-hop-um (default 405, the collector reach rule; Manhattan); otherwise refused.  The collector tree
    itself is judged by collector_reach.type_findings (the G0 / bind rule: every active edge incl. relays driven by rst_root_n
    against collector_tree.root, and every collector_local_sources / collector_children pin hop) on the type before and after
    the move: any finding that is new, or whose hop grew, refuses.  A displaced rider must also stay out of clock.keepouts_um.  A displaced point whose
    hops are not modelled here (relay_sites, a raw-branch end stage, a reset consumer site that does not mirror a displaced relay)
    may only shift by up to --max-unmodeled-shift-um (default 0: refused unless the caller states the bound, which is receipted).  No legal spot inside the outline also refuses.  Every displaced point (path, from, to, k) is in
    the receipt.  Without --displace-riders the tool behaves exactly as before.
  * --stable-tap-names (KV-PV2NE 12-16, COORD: tap names are type clock ports the die tree binds to; a 178-name renumber of a
    density type is an interface change): instead of letting density / added-tap enumeration re-derive the names, the type's
    PRE-move tap_grid (names, order, sites; added taps folded in) is frozen as clock.tap_mode "explicit" (clock.taps non-core
    rows, taps.explicit_tap_sites).  tap_mode explicit alone would change the kit's CTS recipe (gen_phys._density: no
    OT_TAP_REASSIGN_UM / post-GRT tap balance / density budget rows, tap cap 1500 -> 3000), so a frozen density type also gets
    clock.tap_recipe "density" and an explicit clock.tap_max_sinks (the cap it had), exactly as tap_cohort_assign.py freezes.  A frozen tap that a moved core's new footprint
    covers (+ schema.type_tap_clear) keeps its NAME and is shifted by k x the --displace-riders offset to the nearest site that passes
    the explicit_tap_sites tests (outline, placement boxes incl. track_offset, keepouts, spacing to every other tap and core tap;
    refused without that offset or with no legal site).  explicit_tap_sites must accept the frozen table.  Refused for a type whose
    tap_grid does not follow tap_mode (clock.view_taps, clock.child_root_taps, a bare single-tap hard macro).  The TAP-NAME CHECK
    then sees no renamed, added or removed name; the shifted taps are reported as name-kept site moves, not as rebinds, and need no
    --tap-remap.  The receipt records them (report.tap_freeze.site_moves: name, from, to); tap_rebind.py check reads them from the
    receipt chain and accepts exactly those moves (LIST TAPREBIND-SITEMOVE, a die clock obligation), any other rebind still FAILs.
  * DERIVEDNAME (KV-PV2NE 12-16, COORD: C5 kv3_pv_v1e P7 passed this tool and the tap gate, then plan_gate_pre refused the bind:
    the displaced riders re-solve the reset tree, reset relays are named by enumeration (rst_rl_626..629 -> 637..640), and 13
    landing_raw_branches chains still named the old relays): before OUT is written (also on --dry) the moved type is judged by
    plan_gate_pre's DERIVEDNAME check (derived_drop.findings, class DERIVEDNAME, base = PLAN_IN, scope = the type; --tree DIR is the
    tree plan-relative inputs resolve under, --sidecar FILE the landing sidecar plan_gate_pre passes for its RESETCHAIN part -- without
    it RESETCHAIN is not judged here and plan_gate_pre still is).  OT_DERIVED_TYPES is cleared for the call.  A FAIL that PLAN_IN
    does not already carry, any "not checked" line of the type, or a budget summary with types not checked refuses.
    --repair-rstnode runs the repair plan_gate_pre names (landing_remap.remap_plan(resets="rstnode"): rebuild the landing chains
    over the re-solved tree) inside the tool, then judges again; the repair is recorded in the receipt (report.derivedname).
  * --defer-covered (KV-PV-REBUILD 12-22, COORD GO; OWNER 11-28 "build tooling instead of hand-seating"; kv3_pv_v3 arms a1/a2/a3
    refused on taps 49/50/60/61/63/64, reader stages 5-7 and station 6 bit sites): a staying point of a DEFER_CLASSES class -- an
    explicit tap row (clock.taps / clock.added_taps [i].xy), a landing reader / writer START stage, an internal station's regs_um /
    bit_sites_um / face_bit_sites_um, or a station chain's from_um / to_um endpoint (class station_end, PR (b) 12-22) -- that a
    NEW footprint (+halo) covers no longer refuses: OUT is written with the point
    left where it was, and the point is listed PENDING (class, path, name, type, old xy, covering core) in the receipt and in
    OUT's top-level pending_covered record (schema.py; carries the PLAN_IN sha and an id the receipt repeats).  Every other
    refusal (outline, --min-gap-um, overlaps, ridden points, reach, TAP-NAME CHECK, FAIL DERIVEDNAME) still refuses.  With
    pending items, a TAP-NAME CHECK on a type whose tap rules raise on the covered taps judges the plan rows, and DERIVEDNAME
    "not checked" lines are recorded (report.derivedname.deferred_unchecked), not refusing.  plan_gate_pre FAILs
    PENDING-COVERED on such a plan (no skip); covered_pending_resolve.py runs the repair chain and clears the record only when
    the before-plan's tap binding, reset depth and relay count hold and no covered point is left under a new footprint.
    PLAN_IN that already carries pending_covered is refused.  Without the flag the tool behaves exactly as before.
Footprints: origin_um is the bounding-box lower-left in the type frame for every orient (matches place_macro -location); R90 / R270 /
MXR90 / MYR90 swap width and height.  Never touches PLAN_IN.  Writes OUT and OUT + ".receipt.json" (sha256 in / out, every move with
old / new rect, edge gaps, nearest-core clearance, rider census, --why, UTC).
This is not a publish / adopt step for the die plan of record and changes no other lane's kit."""
import argparse
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

SITE_X, SITE_Y = 0.054, 0.27
ROT = ("R90", "R270", "MXR90", "MYR90")


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def on_grid(v, q):
    k = round(v / q)
    return abs(k * q - v) < 1e-6


def rect(h, origin=None):
    x, y = origin if origin is not None else h["origin_um"]
    w, ht = h["outline_um"]
    if h.get("orient", "R0") in ROT:
        w, ht = ht, w
    return (float(x), float(y), float(x) + float(w), float(y) + float(ht))


def gap(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0.0)
    dy = max(b[1] - a[3], a[1] - b[3], 0.0)
    return (dx * dx + dy * dy) ** 0.5 if dx > 0 and dy > 0 else max(dx, dy)


def inside(p, r, halo=0.0):
    return r[0] - halo < p[0] < r[2] + halo and r[1] - halo < p[1] < r[3] + halo


# schema keys whose two-number lists are NOT (x, y) points: [lo, hi] windows / spans, [w, h] sizes, integer pairs and offsets.
# Their subtrees are skipped by the rider scan, so a range or a size is never shifted as if it were a point.
NOT_POINT = frozenset(("in_window_um", "out_window_um", "window_um", "span_um", "ivx", "ivy", "outline_um", "die_outline_um",
                       "old", "new", "bit_site_cell_um", "cell_wh_um", "bits", "counts", "buffer_corridor_stages",
                       "track_offset_um"))


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def pairs(o, path="", out=None):
    """every (x, y) point in a JSON tree -> [(path, (x, y), the list object itself, index of x in it)] (mutable in place).
    A point is a numeric [x, y] pair or a named [name, x, y] row (clock.view_taps); keys in NOT_POINT are skipped."""
    out = [] if out is None else out
    if isinstance(o, dict):
        for k, v in o.items():
            if k not in NOT_POINT:
                pairs(v, f"{path}.{k}" if path else str(k), out)
    elif isinstance(o, list):
        if len(o) == 2 and all(_num(v) for v in o):
            out.append((path, (float(o[0]), float(o[1])), o, 0))
        elif len(o) == 3 and isinstance(o[0], str) and _num(o[1]) and _num(o[2]):
            out.append((path, (float(o[1]), float(o[2])), o, 1))
        else:
            for i, v in enumerate(o):
                pairs(v, f"{path}[{i}]", out)
    return out


RIDER_CLASSES = (re.compile(r"^clock\.landing_contract\.collector_tree\.relays\[\d+\]\.xy$"),
                 re.compile(r"^clock\.landing_raw_branches\[\d+\]\.stages\[\d+\]\.xy_um$"),
                 re.compile(r"^internal_stations\[\d+\]\.regs_um\[\d+\]$"),
                 re.compile(r"^relay_sites\."),
                 # reset.consumer_sites_um mirror the collector relays' sites; the same start + offset gives the same new site
                 re.compile(r"^reset\.consumer_sites_um\[\d+\]$"))
DISPLACE_MAX_STEPS = 10000


def rider_class(path):
    return any(rx.search(path) for rx in RIDER_CLASSES)


# --defer-covered (KV-PV-REBUILD 12-22): explicit fixed points a NEW footprint may cover without a refusal; each is written as a
# pending_covered item and resolved by covered_pending_resolve.py (taps: added_tap_recentre --covered-from; start stages:
# kv_start_corridor_event start; stations: station_move).  Order = the resolve chain order.
DEFER_CLASSES = (("tap", re.compile(r"^clock\.(?:taps|added_taps)\[\d+\]\.xy$")),
                 ("start_stage", re.compile(r"^clock\.landing_(?:reader|writer)_start\.branches\..+\.stages\[\d+\]\.xy_um$")),
                 ("station", re.compile(r"^internal_stations\[\d+\]\.(?:regs_um\[\d+\]$|bit_sites_um\[\d+\]\[\d+\]$"
                                        r"|face_bit_sites_um\[\d+\]$)")),
                 # PR (b) 12-22 (COORD GO): a station chain's launch / capture endpoint; P16 kv3_pv_v3 pvg2_p3 covered
                 # internal_stations[27].from_um.  Re-derived by covered_pending_resolve's station_end step (station_move endpoint)
                 ("station_end", re.compile(r"^internal_stations\[\d+\]\.(?:from_um|to_um)$")))
PENDING_SCHEMA = "opentallas.pending_covered.v1"


def defer_class(path):
    """the --defer-covered class of a plan point path, or None (the point refuses as before)"""
    return next((c for c, rx in DEFER_CLASSES if rx.search(path)), None)


def pending_name(rec, cls, path):
    """a path-independent handle of a deferred point: tap name, '<branch>/<stage>' or the station conn"""
    try:
        if cls == "tap":
            m = re.match(r"^clock\.(taps|added_taps)\[(\d+)\]", path)
            return str(rec["clock"][m[1]][int(m[2])].get("name") or "")
        if cls == "start_stage":
            m = re.match(r"^clock\.landing_(?:reader|writer)_start\.branches\.(.+)\.stages\[(\d+)\]", path)
            return f"{m[1]}/{m[2]}"
        m = re.match(r"^internal_stations\[(\d+)\]", path)
        return str(rec["internal_stations"][int(m[1])].get("conn") or "")
    except (KeyError, IndexError, TypeError, AttributeError):
        return ""


def pending_id(rec):
    """sha256 of the pending record without its id: the plan and the receipt carry the same id (no circular out sha)"""
    body = {k: v for k, v in rec.items() if k != "id"}
    return hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def pending_record(plan_in_sha, tn, rep, halo, receipt_name):
    """the plan's top-level pending_covered record (schema.py) for the deferred items of one --defer-covered move"""
    rec = {"schema": PENDING_SCHEMA, "tool": "apply_hard_core_move_override.py --defer-covered", "type": tn,
           "before_sha256": plan_in_sha, "receipt": receipt_name, "halo_um": halo,
           "moves": [{"inst": m["inst"], "offset_um": list(m["offset_um"]), "old_rect_um": list(m["old_rect_um"]),
                      "new_rect_um": list(m["new_rect_um"])} for m in rep["moves"]],
           "items": [dict(i) for i in rep["pending_covered"]]}
    rec["id"] = pending_id(rec)
    return rec


def manhattan(a, b):
    return abs(float(a[0]) - float(b[0])) + abs(float(a[1]) - float(b[1]))


def displaced_hops(rec, moved_paths):
    """-> [(path_a, path_b, hop_um)] for every chain hop of the type record that touches a displaced point"""
    out = []
    relays = (((rec.get("clock") or {}).get("landing_contract") or {}).get("collector_tree") or {}).get("relays") or []
    by_q = {}
    for i, r in enumerate(relays):
        if isinstance(r, dict) and r.get("q") is not None:
            by_q.setdefault(r["q"], []).append(i)
    for i, r in enumerate(relays):
        if not isinstance(r, dict) or "xy" not in r:
            continue
        for j in by_q.get(r.get("d"), []):          # relays[j] drives relays[i]
            if not isinstance(relays[j], dict) or not isinstance(relays[j].get("xy"), list):
                continue
            pa, pb = f"clock.landing_contract.collector_tree.relays[{j}].xy", f"clock.landing_contract.collector_tree.relays[{i}].xy"
            if pa in moved_paths or pb in moved_paths:
                out.append((pa, pb, manhattan(relays[j]["xy"], r["xy"])))
    for bi, b in enumerate((rec.get("clock") or {}).get("landing_raw_branches") or []):
        st = (b or {}).get("stages") or [] if isinstance(b, dict) else []
        for j in range(1, len(st)):
            pa, pb = f"clock.landing_raw_branches[{bi}].stages[{j - 1}].xy_um", f"clock.landing_raw_branches[{bi}].stages[{j}].xy_um"
            if ((pa in moved_paths or pb in moved_paths) and isinstance(st[j - 1], dict) and isinstance(st[j], dict)
                    and "xy_um" in st[j - 1] and "xy_um" in st[j]):
                out.append((pa, pb, manhattan(st[j - 1]["xy_um"], st[j]["xy_um"])))
    for si, e in enumerate(rec.get("internal_stations") or []):
        regs = (e or {}).get("regs_um") or [] if isinstance(e, dict) else []
        for j in range(1, len(regs)):
            pa, pb = f"internal_stations[{si}].regs_um[{j - 1}]", f"internal_stations[{si}].regs_um[{j}]"
            if pa in moved_paths or pb in moved_paths:
                out.append((pa, pb, manhattan(regs[j - 1], regs[j])))
        if regs:                                     # the station's own ends: launch (from_um) -> regs[0], regs[-1] -> capture (to_um)
            for j, end in ((0, "from_um"), (len(regs) - 1, "to_um")):
                p = f"internal_stations[{si}].regs_um[{j}]"
                if p in moved_paths and isinstance(e.get(end), list) and len(e[end]) == 2:
                    out.append((f"internal_stations[{si}].{end}", p, manhattan(e[end], regs[j])))
    return out


def collector_findings_new(t_before, rec_after, tn):
    """collector_reach.type_findings (the G0 / bind rule) on the type before and after: findings that are new, or whose hop grew"""
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import collector_reach as CRCH
    before = {(f["kind"], f["sid"], f["dst"]): f["hop_um"] for f in CRCH.type_findings(tn, t_before)}
    out = []
    for f in CRCH.type_findings(tn, rec_after):
        old = before.get((f["kind"], f["sid"], f["dst"]))
        if old is None or f["hop_um"] > old + 1e-6:
            out.append(dict(f, why="new" if old is None else f"was {old} um"))
    return out


def unmodeled(rec, path):
    """True when displaced_hops has no hop model for this displaced point (its reach cannot be judged here)"""
    if path.startswith("relay_sites."):
        return True
    m = re.match(r"^clock\.landing_raw_branches\[(\d+)\]\.stages\[(\d+)\]\.xy_um$", path)
    if m:
        st = (((rec.get("clock") or {}).get("landing_raw_branches") or [])[int(m[1])] or {}).get("stages") or []
        return int(m[2]) in (0, len(st) - 1)          # an end stage: its source / consumer hop is not in the record
    return False


def apply_moves(plan, tn, moves, min_gap, halo, edge, displace=None, max_hop=405.0, max_unmodeled=0.0, defer=False, ride_strip=False):
    """-> (new plan dict, report dict).  ValueError on any refusal.  displace = (dx, dy) of --displace-riders or None.
    defer (--defer-covered): a staying point of a DEFER_CLASSES class that a NEW footprint (+halo) covers is left in place and
    listed in rep["pending_covered"] instead of refusing (a rider class with --displace-riders is still displaced)."""
    if defer and plan.get("pending_covered"):
        raise ValueError(f"--defer-covered: PLAN_IN already carries pending_covered (id {plan['pending_covered'].get('id', '?')[:12]}); "
                         f"resolve it first (covered_pending_resolve.py)")
    pt = plan.get("partition_types") or {}
    if tn not in pt:
        raise ValueError(f"--type {tn}: not in partition_types")
    t = pt[tn]
    W, H = (float(v) for v in t["outline_um"])
    cores = t.get("hard_cores") or []
    by = {}
    for i, h in enumerate(cores):
        by.setdefault(h["inst"], []).append(i)
    rep = {"type": tn, "outline_um": [W, H], "moves": [], "riders_left_behind": [], "refusals": []}
    if displace is not None:
        if not (on_grid(displace[0], SITE_X) and on_grid(displace[1], SITE_Y)) or displace == (0.0, 0.0):
            raise ValueError(f"--displace-riders {displace}: not a non-zero offset on the {SITE_X} x {SITE_Y} site grid")
        rep["riders_displaced"] = []
    new_origin = {}
    for inst, (dx, dy) in moves.items():
        idx = by.get(inst) or []
        if len(idx) != 1:
            raise ValueError(f"--move {inst}: {len(idx)} hard cores of {tn} carry that inst (need exactly 1)")
        if not (on_grid(dx, SITE_X) and on_grid(dy, SITE_Y)):
            raise ValueError(f"--move {inst}: offset ({dx}, {dy}) is not on the {SITE_X} x {SITE_Y} site grid")
        x, y = cores[idx[0]]["origin_um"]
        new_origin[inst] = (round(float(x) + dx, 6), round(float(y) + dy, 6))
    final = {h["inst"]: rect(h, new_origin.get(h["inst"])) for h in cores}
    for inst in moves:
        h = cores[by[inst][0]]
        old, new = rect(h), final[inst]
        if new[0] < edge - 1e-6 or new[1] < edge - 1e-6 or new[2] > W - edge + 1e-6 or new[3] > H - edge + 1e-6:
            rep["refusals"].append(f"{inst}: new footprint {new} leaves the outline less the {edge} um core margin")
        near = sorted((gap(new, r), o) for o, r in final.items() if o != inst)
        for g, o in near:
            if g < min_gap - 1e-6:
                rep["refusals"].append(f"{inst}: new footprint is {g:.3f} um from hard core {o} (< --min-gap-um {min_gap})")
        rep["moves"].append({"inst": inst, "offset_um": list(moves[inst]), "old_rect_um": list(old), "new_rect_um": list(new),
                             "old_gaps_um": {"N": round(H - old[3], 3), "S": round(old[1], 3), "W": round(old[0], 3), "E": round(W - old[2], 3)},
                             "new_gaps_um": {"N": round(H - new[3], 3), "S": round(new[1], 3), "W": round(new[0], 3), "E": round(W - new[2], 3)},
                             "nearest_core": {"inst": near[0][1], "gap_um": round(near[0][0], 3)} if near else None})
    # Work on a copy: ATTACHED points (strictly inside a moved core's OLD footprint: its own taps / pins) ride with it, as
    # macro_ride.py does in a kit; every other point stays.  VERIFY on the final layout: no non-attached point inside any moved
    # core's NEW footprint (+halo), and no ridden point inside any OTHER hard core.
    out = json.loads(json.dumps(plan))
    tt = out["partition_types"][tn]
    rec = {k: v for k, v in tt.items() if k != "hard_cores"}
    pts = pairs(rec)
    olds = {inst: rect(cores[by[inst][0]]) for inst in moves}
    rode = []
    for p, xy, ref, i0 in pts:
        own = [inst for inst in moves if inside(xy, olds[inst], 0.0)]
        if ride_strip and not own:
            # --ride-strip (DIE-QC2 12-24, COORD: 'everything in the strip shifts by the same amount'): a point in the strip the core moves
            # INTO (new footprint + halo, inclusive edges, on the far side of the old footprint along the move) rides with the core, and so
            # does the core's own contents origin.  Default off: without it such a point refuses (or is displaced) as before.
            for inst in moves:
                dx_, dy_ = moves[inst]; nw = final[inst]; od = olds[inst]; e_ = 1e-6
                inc = nw[0] - halo - e_ <= xy[0] <= nw[2] + halo + e_ and nw[1] - halo - e_ <= xy[1] <= nw[3] + halo + e_
                if inc and ((dy_ < 0 and xy[1] < od[1] - e_) or (dy_ > 0 and xy[1] > od[3] + e_)):
                    own.append(inst)
                elif re.match(r"^contents\[\d+\]\.origin_um$", p) and abs(xy[0] - od[0]) < e_ and abs(xy[1] - od[1]) < e_:
                    own.append(inst)
        if len(own) > 1:
            rep["refusals"].append(f"plan point {p} = {xy} lies inside the old footprints of several moved cores {own}")
            continue
        if own:
            dx, dy = moves[own[0]]
            ref[i0], ref[i0 + 1] = round(xy[0] + dx, 6), round(xy[1] + dy, 6)
            rode.append({"core": own[0], "path": p, "from": list(xy), "to": [ref[i0], ref[i0 + 1]]})
    rode_by = {r["path"]: r["core"] for r in rode}
    rode_paths = set(rode_by)
    covered = {}
    deferred = {}
    for p, _xy, ref, i0 in pts:
        xy = (float(ref[i0]), float(ref[i0 + 1]))
        for inst in moves:
            if p in rode_paths:
                continue
            if inside(xy, final[inst], halo):
                if displace is not None and rider_class(p):
                    covered.setdefault(p, (inst, xy, ref, i0))
                elif defer and defer_class(p):
                    cls = defer_class(p)
                    deferred.setdefault(p, {"class": cls, "type": tn, "path": p, "name": pending_name(rec, cls, p),
                                            "xy_um": [xy[0], xy[1]], "core": inst})
                else:
                    rep["refusals"].append(f"{inst}: plan point {p} = {xy} lies inside the new footprint (+{halo} um halo)")
            elif inside(xy, olds[inst], halo):
                rep["riders_left_behind"].append({"core": inst, "path": p, "xy": list(xy)})
        if p in rode_paths:
            for o, r in final.items():
                if o == rode_by[p]:
                    continue
                if o not in moves and inside(xy, r, 0.0):
                    rep["refusals"].append(f"ridden point {p} = {xy} lands inside unmoved hard core {o}")
                elif o in moves and inside(xy, r, halo):
                    rep["refusals"].append(f"ridden point {p} = {xy} lands inside the new footprint of moved core {o} (+{halo} um halo)")
    if covered:
        boxes = list(final.values())
        key = lambda q: (round(q[0], 3), round(q[1], 3))
        # sites already used: every point that is not displaced (staying and ridden points, at their final coordinates)
        taken = {key((float(ref[i0]), float(ref[i0 + 1]))) for p, _xy, ref, i0 in pts if p not in covered}
        group = {}                                    # original site -> (k, new site): co-sited points move together
        for p, (inst, xy, ref, i0) in sorted(covered.items(), key=lambda kv: (kv[1][1], kv[0])):
            spot = group.get(key(xy))
            if spot is None:
                for k in range(1, DISPLACE_MAX_STEPS + 1):
                    q = (round(xy[0] + k * displace[0], 6), round(xy[1] + k * displace[1], 6))
                    if not (edge <= q[0] <= W - edge and edge <= q[1] <= H - edge):
                        break
                    if not any(inside(q, r, halo) for r in boxes) and key(q) not in taken:
                        spot = (k, q)
                        break
            if spot is None:
                rep["refusals"].append(f"{inst}: rider {p} = {xy} has no legal spot along k x {displace} inside the outline")
                continue
            group[key(xy)] = spot
            taken.add(key(spot[1]))
            ref[i0], ref[i0 + 1] = spot[1]
            rep["riders_displaced"].append({"core": inst, "path": p, "from": list(xy), "to": list(spot[1]), "k": spot[0]})
        moved_paths = {d["path"] for d in rep["riders_displaced"]}
        relay_sites_new = {key(d["to"]) for d in rep["riders_displaced"] if ".collector_tree.relays[" in d["path"]}
        for d in rep["riders_displaced"]:
            mirror = d["path"].startswith("reset.consumer_sites_um[") and key(d["to"]) in relay_sites_new
            if (unmodeled(rec, d["path"]) or (d["path"].startswith("reset.consumer_sites_um[") and not mirror)):
                shift = manhattan(d["from"], d["to"])
                d["unmodeled_shift_um"] = round(shift, 3)
                if shift > max_unmodeled + 1e-6:
                    rep["refusals"].append(f"REACH: {d['path']} has no hop model here and shifts {shift:.3f} um "
                                           f"(> --max-unmodeled-shift-um {max_unmodeled})")
        kos = [tuple(map(float, k)) for k in ((rec.get("clock") or {}).get("keepouts_um") or []) if isinstance(k, list) and len(k) == 4]
        for d in rep["riders_displaced"]:
            if any(inside(d["to"], k) for k in kos):
                rep["refusals"].append(f"{d['path']} lands in clock.keepouts_um at {d['to']}")
        cr = collector_findings_new(t, rec, tn)
        rep["collector_reach_new"] = cr
        for f in cr:
            rep["refusals"].append(f"REACH: collector_reach {f['kind']} {f['src']} -> {f['dst']} {f['hop_um']} um ({f.get('why')})")
        hops = displaced_hops(rec, moved_paths)
        rep["displaced_hops_max_um"] = round(max((h for _a, _b, h in hops), default=0.0), 3)
        for a, b, h in hops:
            if h > max_hop + 1e-6:
                rep["refusals"].append(f"REACH: hop {a} -> {b} is {h:.3f} um after displacement (> --max-hop-um {max_hop})")
    rep["riders_moved"] = rode
    rep["points_scanned"] = len(pts)
    if defer:
        order = {c: k for k, (c, _rx) in enumerate(DEFER_CLASSES)}
        rep["pending_covered"] = sorted(deferred.values(), key=lambda d: (order[d["class"]], d["path"]))
    if rep["refusals"]:
        raise ValueError("REFUSED:\n  " + "\n  ".join(rep["refusals"][:40]))
    for h in tt["hard_cores"]:
        if h["inst"] in new_origin:
            h["origin_um"] = list(new_origin[h["inst"]])
    return out, rep


def tap_rebinds(before, after, tol=0.1):
    """TAP-NAME CHECK (KV-PV-REBUILD a3, COORD 12-15): density-mode taps are derived from free area and NAMED BY ENUMERATION, so
    a hard-core move can re-derive them and silently rebind every name-keyed record (clock.tap_offset rows, forwarded-clock export
    sources, die clock landings) to a different physical tap.  before / after: {tap name: (x, y)}.  -> dict(rebound=[(name, old_xy,
    new_xy, dist)], added=[names], removed=[names]); a name rebinds when it exists on both sides and moved more than tol um."""
    rebound = []
    for n in sorted(set(before) & set(after)):
        (x0, y0), (x1, y1) = before[n], after[n]
        d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        if d > tol:
            rebound.append((n, (x0, y0), (x1, y1), round(d, 3)))
    return dict(rebound=rebound, added=sorted(set(after) - set(before)), removed=sorted(set(before) - set(after)))


HERE = Path(__file__).resolve().parent


def tap_positions(raw, plan_path, tn):
    """{tap name: (x, y)} of type tn via schema.tap_grid (the schema.py beside this file); plan_path anchors plan-relative
    references (the plan's directory must hold its plan_of_record siblings: pins/, cores/, ...)."""
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import schema as S
    P = S.Plan(raw, plan_path)
    return {n: (round(float(x), 3), round(float(y), 3)) for n, x, y in S.tap_grid(P, tn)}


def tap_list(raw, plan_path, tn):
    """[(name, x, y)] of type tn via schema.tap_grid, in port order"""
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import schema as S
    return [(n, float(x), float(y)) for n, x, y in S.tap_grid(S.Plan(raw, plan_path), tn)]


def tap_rows(raw, tn):
    """{tap name: (x, y)} of the type's named plan tap rows (clock.taps non-core rows, clock.added_taps), unchecked"""
    ck = raw["partition_types"][tn].get("clock") or {}
    out = {}
    for key in ("taps", "added_taps"):
        for r in ck.get(key) or []:
            if isinstance(r, dict) and r.get("kind") != "core" and r.get("name") and isinstance(r.get("xy"), list):
                out[str(r["name"])] = (round(float(r["xy"][0]), 3), round(float(r["xy"][1]), 3))
    return out


def tap_site_legal(q, W, H, clear, boxes, taken, eps=1e-8):
    """taps.explicit_tap_sites' own test for one site: inside the outline by clear, outside every (clear-grown) box, and not within
    clear (per axis) of a taken tap site"""
    x, y = q
    return (clear - eps <= x <= W - clear + eps and clear - eps <= y <= H - clear + eps
            and not any(abs(x - a) < clear - eps and abs(y - b) < clear - eps for a, b in taken)
            and not any(a + eps < x < c - eps and b + eps < y < d - eps for a, b, c, d in boxes))


NEAREST_RING_UM = 4.32                      # nearest-site search: ring pitch (a multiple of SITE_X and SITE_Y; half the tap clearance)


def _grid(v, q):
    return round(round(v / q) * q, 6)


def nearest_sites(x, y, radius, boxes=(), ring=NEAREST_RING_UM):
    """candidate sites around (x, y), nearest first, every candidate offset from (x, y) by whole site columns (SITE_X) and rows (SITE_Y)
    so the tap keeps its own placement phase: first the points just past each edge of every box in `boxes` that holds (x, y), then
    Manhattan rings of pitch `ring` out to radius (bounded: about 2 x (radius / ring)^2 candidates)"""
    out = []
    for a, b, c, d in boxes:
        if a < x < c and b < y < d:
            for q in ((a - SITE_X, y), (c + SITE_X, y), (x, b - SITE_Y), (x, d + SITE_Y)):
                out.append((x + _grid(q[0] - x, SITE_X), y + _grid(q[1] - y, SITE_Y)))
    out.sort(key=lambda q: (abs(q[0] - x) + abs(q[1] - y), q))
    for q in out:
        if abs(q[0] - x) + abs(q[1] - y) <= radius:
            yield 0, (round(q[0], 4), round(q[1], 4))
    n = int(radius / ring)
    for k in range(1, n + 1):
        pts = []
        for i in range(-k, k + 1):
            j = k - abs(i)
            pts += [(i, j)] + ([(i, -j)] if j else [])
        for i, j in sorted(pts):
            yield k, (round(x + _grid(i * ring, SITE_X), 4), round(y + _grid(j * ring, SITE_Y), 4))


TAP_MAX_MOVE_UM = 405.0                      # --max-tap-move-um default: the longest a covered tap may be re-sited (Manhattan, um)


def freeze_taps(new, plan_path, tn, before, moved_boxes, displace, validate=True, nearest_um=None, resite_illegal=False,
                max_tap_move_um=TAP_MAX_MOVE_UM):
    """--stable-tap-names: write the PRE-move tap list `before` into `new` as clock.tap_mode explicit (in place).  A tap inside a
    moved core's new footprint grown by the tap clearance is shifted by k x displace (name kept) to the first site that passes
    explicit_tap_sites' tests; with displace None and nearest_um set (rows_kv_hubrepack: its legaliser has no single offset), to
    the nearest such site within nearest_um (nearest_sites: past the covering box edges, then bounded rings, in the tap's own site /
    row phase).  resite_illegal (rows_kv_hubrepack: its solver also widens pad_ram halos and adds stations / cores): every tap whose
    pre-move site fails explicit_tap_sites' tests in the FINAL layout is re-sited the same way, not only taps under a moved core.
    With displace AND nearest_um both given, the nearest-site search is used (the k x displace stepping can jump over a legal band
    that is narrower than the step and land far away: DIE-QC2 12-24, clk_t64..t67 of cbf_q00_s2 went 1229 um).  Whatever the mode,
    a tap re-sited by more than max_tap_move_um (Manhattan; None = no limit) is REFUSED, never silently placed.
    -> [site moves]; ValueError.  validate=False (unit tests without the placement helpers): boxes are the hard-core rects grown by
    clear, no final re-validation."""
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import schema as S
    t = new["partition_types"][tn]
    ck0 = t.get("clock") or {}
    if ck0.get("view_taps") or ck0.get("child_root_taps") is not None or (validate and S.bare_hard_single_tap(t)):
        raise ValueError(f"--stable-tap-names: {tn} takes its taps from clock.view_taps / child_root_taps / a bare single tap, not "
                         f"from tap_mode; a frozen explicit table would not take effect")
    W, H = (float(v) for v in t["outline_um"])
    clear = float(S.type_tap_clear(t))
    grown = [(a - clear, b - clear, c + clear, d + clear) for a, b, c, d in moved_boxes]
    if validate:
        from placement_obstacles import placement_boxes
        boxes = list(placement_boxes(t, halo=clear).values())
        boxes += [(a - clear, b - clear, c + clear, d + clear) for a, b, c, d in ck0.get("keepouts_um", [])]
        core_xy = [(x, y) for _, x, y, _ in S.core_taps(S.Plan(new, plan_path), tn)]
    else:
        boxes = [(a - clear, b - clear, c + clear, d + clear) for a, b, c, d in (rect(h) for h in t.get("hard_cores") or [])]
        core_xy = []
    covered = {n for n, x, y in before if any(inside((x, y), r) for r in grown)}
    if resite_illegal:
        others = {n: (x, y) for n, x, y in before}
        covered |= {n for n, x, y in before
                    if not tap_site_legal((x, y), W, H, clear, boxes, core_xy + [xy for m, xy in others.items() if m != n])}
    if resite_illegal:
        others = {n: (x, y) for n, x, y in before}
        covered |= {n for n, x, y in before
                    if not tap_site_legal((x, y), W, H, clear, boxes, core_xy + [xy for m, xy in others.items() if m != n])}
    final_xy = {n: (x, y) for n, x, y in before}
    rows, site_moves = [], []
    for n, x, y in before:
        if n in covered:
            if displace is None and not nearest_um:
                raise ValueError(f"--stable-tap-names: tap {n} = ({x}, {y}) lies under a moved core; give --displace-riders for its shift")
            placed = {s_["name"] for s_ in site_moves}           # covered taps already shifted (others are not on a site yet)
            taken = core_xy + [xy for m, xy in final_xy.items() if m != n and (m not in covered or m in placed)]
            spot = None
            if displace is not None and not nearest_um:
                for k in range(1, DISPLACE_MAX_STEPS + 1):
                    q = (round(x + k * displace[0], 4), round(y + k * displace[1], 4))
                    if not (clear <= q[0] <= W - clear and clear <= q[1] <= H - clear):
                        break
                    if tap_site_legal(q, W, H, clear, boxes, taken):
                        spot = (k, q)
                        break
            else:
                for k, q in nearest_sites(x, y, nearest_um, boxes=grown + boxes):
                    if tap_site_legal(q, W, H, clear, boxes, taken):
                        spot = (k, q)
                        break
            if spot is None:
                how = f"along k x {displace}" if displace is not None and not nearest_um else f"within {nearest_um} um"
                raise ValueError(f"--stable-tap-names: tap {n} = ({x}, {y}) has no legal site {how}")
            hop = abs(spot[1][0] - x) + abs(spot[1][1] - y)
            if max_tap_move_um is not None and hop > max_tap_move_um + 1e-6:
                raise ValueError(f"--stable-tap-names: tap {n} = ({x}, {y}) would move {hop:.3f} um to {list(spot[1])}, over the "
                                 f"{max_tap_move_um} um limit (--max-tap-move-um); the stepping jumped a legal band: try --tap-nearest-um")
            site_moves.append({"name": n, "from": [x, y], "to": list(spot[1]), "k": spot[0]})
            x, y = spot[1]
            final_xy[n] = (x, y)
        rows.append({"name": n, "xy": [round(x, 4), round(y, 4)]})
    ck = t.setdefault("clock", {})
    was_density = ck.get("tap_mode") == "density" or ck.get("tap_recipe") == "density"
    ck["taps"] = [p for p in ck.get("taps", []) if p.get("kind") == "core"] + rows
    ck["tap_mode"] = "explicit"
    ck.pop("added_taps", None)
    if was_density:
        # gen_phys._density / _tap_cap: keep the density KIT recipe and the cap the type had (as tap_cohort_assign.py:565-568)
        ck["tap_recipe"] = "density"
        ck["tap_max_sinks"] = int(ck.get("tap_max_sinks") or 1500)
    if validate:
        import taps as TP
        TP.explicit_tap_sites(S.Plan(new, plan_path), tn)        # ValueError when the frozen table is not legal
    return site_moves


def derivedname_lines(raw, plan_path, tn, tree=None, sidecar=None, base_path=None):
    """plan_gate_pre DERIVEDNAME (derived_drop.findings) on plan `raw` (whose plan-relative inputs resolve from plan_path), base =
    base_path, scope = {tn} -> lines.  OT_DERIVED_TYPES is cleared for the call (a lane's narrowing never skips the moved type).
    tree: the repository tree (default $OT_REPO_ROOT, else this tool checkout); sidecar: the landing sidecar (RESETCHAIN)."""
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import derived_drop as DD
    tree = tree or os.environ.get("OT_REPO_ROOT") or str(HERE.parents[1])
    kw = {"sidecar": sidecar} if sidecar else {}
    saved = os.environ.pop("OT_DERIVED_TYPES", None)
    try:
        return DD.findings(raw, str(Path(plan_path).resolve()), tree, ["DERIVEDNAME"],
                           base=str(Path(base_path).resolve()) if base_path else None, scope={tn}, **kw)
    finally:
        if saved is not None:
            os.environ["OT_DERIVED_TYPES"] = saved


def derivedname_refusals(lines, base_lines=()):
    """the lines that refuse: a DERIVEDNAME FAIL that the base (PLAN_IN) does not already carry, any DERIVEDNAME "not checked"
    line, or a derived_drop budget summary with types not checked (a crash or a timeout never passes silently)"""
    old = set(base_lines)
    out = []
    for x in lines:
        if x.startswith("FAIL DERIVEDNAME") and x not in old:
            out.append(x)
        elif "DERIVEDNAME" in x and "not checked" in x:
            out.append(x)
        elif x.startswith("WARN DERIVED summary"):
            m = re.search(r"(\d+) not checked", x)
            if m and int(m.group(1)) > 0:
                out.append(x)
    return out


def derivedname_judge(new, plan, plan_in, tn, tree=None, sidecar=None, repair=False):
    """-> (refusing lines, record).  The output `new` is judged; a FAIL is only weighed against PLAN_IN's own lines when there is
    one (a die-wide relay FAIL the move did not cause does not refuse).  repair: landing_remap rstnode pass on `new` (in place)
    and a second judgement.  Writes nothing."""
    import tempfile
    rec = {}

    def judge(raw):
        with tempfile.NamedTemporaryFile("w", suffix=".json", dir=str(Path(plan_in).resolve().parent), delete=False) as f:
            json.dump(raw, f)
            tmp = f.name
        try:
            return derivedname_lines(raw, tmp, tn, tree, sidecar, base_path=plan_in)
        finally:
            os.unlink(tmp)

    lines = judge(new)
    base_lines = []
    if any(x.startswith("FAIL DERIVEDNAME") for x in lines):
        base_lines = derivedname_lines(plan, plan_in, tn, tree, sidecar)
    bad = derivedname_refusals(lines, base_lines)
    rec.update(lines=lines[:40], base_fail=[x for x in base_lines if x.startswith("FAIL")][:20])
    if bad and repair:
        if str(HERE) not in sys.path:
            sys.path.insert(0, str(HERE))
        import landing_remap as LR
        root = tree or os.environ.get("OT_REPO_ROOT") or str(HERE.parents[1])
        rr = LR.remap_plan(plan, new, root, Path(plan_in).resolve().parent, {tn}, False, resets="rstnode")
        rec["repair"] = {"tool": "landing_remap.remap_plan(resets=rstnode)", "rstnodes": rr.get("rstnodes"),
                         "rstnode_unresolved": rr.get("rstnode_unresolved")}
        lines = judge(new)
        bad = derivedname_refusals(lines, base_lines)
        rec["lines_after_repair"] = lines[:40]
    rec["refused"] = bool(bad)
    return bad, rec


def judge_remap(plan, new, tn, before, after, remap, tol, skip=()):
    """tap_rebind.judge (the PR #42 / #50 gate rule) on the TAP-NAME CHECK sites with remap {OLD: NEW}; name-kept site moves of a
    --stable-tap-names freeze (skip) are not judged as rebinds.  -> judge's dict(rebound, vanished, rode, remapped, bad_remap)"""
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import tap_rebind as TR
    moves = TR.core_moves(new["partition_types"][tn], plan["partition_types"][tn])
    b = {n: xy for n, xy in before.items() if n not in skip}
    aft = {n: xy for n, xy in after.items() if n not in skip}
    return TR.judge(tn, b, aft, moves, {o: (w, None) for o, w in (remap or {}).items()}, tol)


def parse_offset(s):
    dx, comma, dy = s.partition(",")
    if not comma:
        raise argparse.ArgumentTypeError(f"--displace-riders {s!r}: DX,DY")
    return (float(dx), float(dy))


def parse_move(s):
    inst, eq, d = s.partition("=")
    dx, comma, dy = d.partition(",")
    if not (inst and eq and comma):
        raise argparse.ArgumentTypeError(f"--move {s!r}: INST=DX,DY")
    return inst, (float(dx), float(dy))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in")
    ap.add_argument("out")
    ap.add_argument("--type", required=True)
    ap.add_argument("--move", action="append", type=parse_move, required=True)
    ap.add_argument("--min-gap-um", type=float, default=10.8)
    ap.add_argument("--halo-um", type=float, default=0.5)
    ap.add_argument("--edge-um", type=float, default=4.32)
    ap.add_argument("--note", default="")
    ap.add_argument("--why", required=True)
    ap.add_argument("--tap-tol-um", type=float, default=0.1, help="TAP-NAME CHECK: a tap name rebinds when it moves more than this")
    ap.add_argument("--tap-remap", help="path of a JSON file {old tap name: new tap name} covering EVERY rebinding / removed name; without it a "
                                        "rebind refuses (the remap is recorded in the receipt; applying it to name-keyed records is "
                                        "the caller's job: tap_offset_cover stale removal, fwdclk_repoint)")
    ap.add_argument("--dry", action="store_true", help="check and print the report; write nothing")
    ap.add_argument("--tree", help="repository tree plan-relative inputs resolve under, for every check here (TAP-NAME CHECK, "
                                   "DERIVEDNAME, the rstnode repair); exported as $OT_REPO_ROOT for this run "
                                   "(default $OT_REPO_ROOT, else this checkout); must be an existing directory")
    ap.add_argument("--sidecar", help="DERIVEDNAME: the landing sidecar plan_gate_pre passes (judges RESETCHAIN here too)")
    ap.add_argument("--repair-rstnode", action="store_true",
                    help="on a DERIVEDNAME FAIL, run landing_remap's rstnode pass on the output (receipted) and judge again")
    ap.add_argument("--displace-riders", type=parse_offset, default=None, metavar="DX,DY",
                    help="shift rider-class points the NEW footprint covers by k x (DX, DY) to the nearest legal spot (receipted)")
    ap.add_argument("--max-hop-um", type=float, default=405.0,
                    help="REACH limit for the hops this tool models around a displaced rider (station / raw-branch / collector "
                         "relay neighbours); the collector tree itself is judged by collector_reach at its fixed 405 um rule")
    ap.add_argument("--max-unmodeled-shift-um", type=float, default=0.0,
                    help="largest shift of a displaced rider whose hops are not modelled (relay_sites, raw-branch end stages); 0 = refuse")
    ap.add_argument("--stable-tap-names", action="store_true",
                    help="freeze the pre-move tap names / sites as tap_mode explicit; covered taps keep their name and shift (receipted)")
    ap.add_argument("--tap-nearest-um", type=float, default=None, metavar="R",
                    help="with --stable-tap-names --displace-riders: re-site a covered tap at the NEAREST legal site within R um "
                         "instead of the first k x offset step (which can jump a legal band narrower than the offset)")
    ap.add_argument("--max-tap-move-um", type=float, default=TAP_MAX_MOVE_UM,
                    help="refuse a covered tap that --stable-tap-names would re-site farther than this (Manhattan um)")
    ap.add_argument("--ride-strip", action="store_true",
                    help="points in the strip a core moves INTO (new footprint + halo, beyond the old footprint along the move) and the "
                         "core's own contents origin ride with it by the same offset (receipted as riders), instead of refusing")
    ap.add_argument("--defer-covered", action="store_true",
                    help="write the move although it covers explicit taps / start stages / station sites: each is a pending_covered "
                         "item in OUT and the receipt; plan_gate_pre FAILs until covered_pending_resolve.py clears them")
    a = ap.parse_args(argv)
    if not a.tree:
        return _main(a)
    if not Path(a.tree).is_dir():
        print(f"APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: --tree {a.tree} is not a directory", file=sys.stderr)
        return 2
    # one tree for every helper: taps / derived_drop / landing_remap code that reads $OT_REPO_ROOT itself sees --tree too;
    # the previous value comes back afterwards, so an in-process caller keeps its own
    a.tree = str(Path(a.tree).resolve())
    old = os.environ.get("OT_REPO_ROOT")
    os.environ["OT_REPO_ROOT"] = a.tree
    try:
        return _main(a)
    finally:
        if old is None:
            os.environ.pop("OT_REPO_ROOT", None)
        else:
            os.environ["OT_REPO_ROOT"] = old


def _main(a):
    out = Path(a.out)
    if out.exists() and not a.dry:
        print(f"REFUSED: {out} exists (never clobbers)", file=sys.stderr)
        return 2
    moves = dict(a.move)
    if len(moves) != len(a.move):
        print("REFUSED: an inst is named twice", file=sys.stderr)
        return 2
    plan = json.load(open(a.plan_in))
    try:
        new, rep = apply_moves(plan, a.type, moves, a.min_gap_um, a.halo_um, a.edge_um, displace=a.displace_riders, max_hop=a.max_hop_um,
                               max_unmodeled=a.max_unmodeled_shift_um, defer=a.defer_covered, ride_strip=a.ride_strip)
    except (ValueError, KeyError, TypeError) as e:
        print(f"APPLY-HARD-CORE-MOVE-OVERRIDE {e}", file=sys.stderr)
        return 2
    pending = rep.get("pending_covered") or []
    if a.defer_covered:
        print(f"DEFER-COVERED {len(pending)} covered fixed point(s) left PENDING (resolve: covered_pending_resolve.py)")
        for d in pending:
            print(f"   PENDING {d['class']} {d['path']} ({d['name']}) {d['xy_um']} under {d['core']}")
    for m in rep["moves"]:
        print(f"MOVE {m['inst']}: {m['old_rect_um']} -> {m['new_rect_um']}  N-gap {m['old_gaps_um']['N']} -> {m['new_gaps_um']['N']}  "
              f"nearest {m['nearest_core']}")
    print(f"RIDER-CHECK points scanned {rep['points_scanned']}; inside new footprints: 0; attached riders moved: {len(rep['riders_moved'])}; "
          f"near the old footprint and left in place: {len(rep['riders_left_behind'])}")
    for r in rep["riders_moved"]:
        print(f"   rode: {r['core']} {r['path']} {r['from']} -> {r['to']}")
    for r in rep["riders_left_behind"][:12]:
        print(f"   left in place: {r['core']} {r['path']} {r['xy']}")
    if "riders_displaced" in rep:
        print(f"DISPLACE-RIDERS {len(rep['riders_displaced'])} rider(s) shifted, max touching hop {rep.get('displaced_hops_max_um')} um "
              f"(limit {a.max_hop_um})")
        for d in rep["riders_displaced"]:
            print(f"   displaced: {d['core']} {d['path']} {d['from']} -> {d['to']} (k {d['k']})")
    # TAP-NAME CHECK: refuse a silent rebind of density-mode tap names
    site_moves = []
    if a.stable_tap_names:
        try:
            before = tap_list(plan, a.plan_in, a.type)
            moved_boxes = [tuple(m["new_rect_um"]) for m in rep["moves"]]
            site_moves = freeze_taps(new, a.plan_in, a.type, before, moved_boxes, a.displace_riders,
                                     nearest_um=a.tap_nearest_um, max_tap_move_um=a.max_tap_move_um)
        except (ValueError, ImportError, KeyError, TypeError) as e:
            print(f"APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: --stable-tap-names: {e!r}", file=sys.stderr)
            return 2
        rep["tap_freeze"] = {"mode": "explicit", "taps": len(before), "site_moves": site_moves}
        print(f"STABLE-TAP-NAMES {a.type}: {len(before)} taps frozen as tap_mode explicit; {len(site_moves)} name-kept site move(s)")
        for m in site_moves:
            print(f"   SITE-MOVE {m['name']}: {m['from']} -> {m['to']} (k {m['k']})")
    pending_taps = [d for d in pending if d["class"] == "tap"]
    try:
        tb = tap_positions(plan, a.plan_in, a.type)
        try:
            ta = tap_positions(new, a.plan_in, a.type)
        except ValueError as e:
            if not pending_taps:
                raise
            # a deferred explicit tap under a moved core makes the explicit tap rules raise for the whole type: judge the plan
            # rows instead (a tap with no plan row -- a grid tap -- keeps its derived site); the resolve step re-judges
            ta = dict(tb)
            ta.update(tap_rows(new, a.type))
            rep["tap_check_rows"] = f"tap_grid raised on the covered taps ({str(e)[:160]}): plan rows judged"
            print(f"TAP-NAME CHECK {a.type}: {len(pending_taps)} deferred tap(s) make tap_grid raise; judged on the plan rows")
    except ImportError as e:
        print(f"APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: TAP-NAME CHECK needs schema.py beside this tool: {e}", file=sys.stderr)
        return 2
    tr = tap_rebinds(tb, ta, a.tap_tol_um)
    rep["tap_check"] = {"before": len(tb), "after": len(ta), "tol_um": a.tap_tol_um, "rebound": [list(r) for r in tr["rebound"]],
                        "added": tr["added"], "removed": tr["removed"]}
    print(f"TAP-NAME CHECK {a.type}: taps {len(tb)} -> {len(ta)}; rebound {len(tr['rebound'])}; added {len(tr['added'])} "
          f"{tr['added'][:6]}; removed {len(tr['removed'])} {tr['removed'][:6]}")
    sm = {m["name"] for m in site_moves}
    if sm:
        tr["rebound"] = [r for r in tr["rebound"] if r[0] not in sm]              # name-kept site moves of a frozen table
        rep["tap_check"]["rebound"] = [list(r) for r in tr["rebound"]]
        rep["tap_check"]["site_moves"] = sorted(sm)
        print(f"   ({len(sm)} name-kept site move(s) are not rebinds: {', '.join(sorted(sm))}; rebound now {len(tr['rebound'])})")
    for n, o, w, d in tr["rebound"]:
        print(f"   REBIND {n}: {o} -> {w}  ({d} um)")
    if tr["rebound"] or tr["removed"]:
        remap = json.load(open(a.tap_remap)) if a.tap_remap else None
        need = [r[0] for r in tr["rebound"]] + tr["removed"]
        missing = [n for n in need if not remap or n not in remap]
        if missing:
            print(f"APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: TAP-NAME CHECK: {len(need)} tap name(s) rebind or vanish "
                  f"({', '.join(need[:12])}); name-keyed records would point at other taps. Supply --tap-remap covering "
                  f"{', '.join(missing[:12])}", file=sys.stderr)
            return 2
        bad = sorted(n for n in need if remap[n] not in ta)
        if bad:
            print(f"APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: --tap-remap maps {', '.join(bad[:12])} to tap names that do not exist "
                  f"after the move", file=sys.stderr)
            return 2
        # KV-PV2NE 12-16 (PR #60 follow-up 1): the remap must also satisfy the PR #42 / #50 gate's own judge, not just name a tap
        # that exists: a self-remap (OLD: OLD) of a rebound name, or a target that is not the tap nearest OLD's old site (or OLD's
        # site ridden with its moved core), would pass the name check and FAIL tap_rebind.py check later.
        try:
            judged = judge_remap(plan, new, a.type, tb, ta, remap, a.tap_tol_um, skip=sm)
        except (ImportError, KeyError, TypeError, ValueError) as e:
            print(f"APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: --tap-remap could not be judged ({e!r})", file=sys.stderr)
            return 2
        if judged["rebound"] or judged["vanished"] or judged["bad_remap"]:
            why = ([f"{n} still rebound" for n, *_ in judged["rebound"]] + [f"{n} vanished" for n in judged["vanished"]]
                   + [f"{n} -> {w}: {r}" for n, w, r in judged["bad_remap"]])
            print(f"APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: --tap-remap does not satisfy tap_rebind.judge: {'; '.join(why[:12])}",
                  file=sys.stderr)
            return 2
        rep["tap_check"]["remap"] = remap
        rep["tap_check"]["judged"] = {"remapped": len(judged["remapped"]), "rode": len(judged["rode"])}
    # DERIVEDNAME (plan_gate_pre's check): stale generated reset / tap names in the moved type refuse here, not at the bind
    try:
        bad, dnrec = derivedname_judge(new, plan, a.plan_in, a.type, a.tree, a.sidecar, a.repair_rstnode)
    except Exception as e:  # noqa: BLE001 - as plan_gate_pre: a checker crash names itself and refuses, never passes silently
        print(f"APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: DERIVEDNAME could not be checked ({e!r})", file=sys.stderr)
        return 2
    rep["derivedname"] = dnrec
    if pending:
        # --defer-covered: a covered explicit tap / stage makes the reset-tree solve raise, so DERIVEDNAME cannot judge the type
        # yet.  Its "not checked" lines are recorded, not refusing: the plan is marked pending, PRE FAILs PENDING-COVERED and
        # runs DERIVEDNAME itself on the resolved plan.  A real FAIL DERIVEDNAME still refuses.
        dnrec["deferred_unchecked"] = [x for x in bad if not x.startswith("FAIL DERIVEDNAME")]
        bad = [x for x in bad if x.startswith("FAIL DERIVEDNAME")]
    print(f"DERIVEDNAME {a.type}: {len(dnrec['lines'])} line(s), {len(bad)} refusing"
          + (f"; rstnode repair: {len((dnrec['repair'].get('rstnodes') or []))} type record(s)" if "repair" in dnrec else ""))
    if "repair" in dnrec:
        # the repair rewrites the plan after the TAP-NAME CHECK: the receipt's tap_check / tap_freeze must still describe the
        # final bytes, so a repair that moves, adds or drops any tap refuses
        try:
            if "tap_check_rows" in rep:                      # --defer-covered: judged on the plan rows above, judged so again
                tr2 = tap_rebinds(ta, {**tb, **tap_rows(new, a.type)}, a.tap_tol_um)
            else:
                tr2 = tap_rebinds(ta, tap_positions(new, a.plan_in, a.type), a.tap_tol_um)
        except Exception as e:  # noqa: BLE001 - a re-check that cannot run refuses, never passes silently
            print(f"APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: TAP-NAME CHECK after the rstnode repair could not run ({e!r})",
                  file=sys.stderr)
            return 2
        if tr2["rebound"] or tr2["added"] or tr2["removed"]:
            print(f"APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: the rstnode repair changed taps the TAP-NAME CHECK had judged: "
                  f"moved {[r[0] for r in tr2['rebound']][:12]}, added {tr2['added'][:12]}, removed {tr2['removed'][:12]}",
                  file=sys.stderr)
            return 2
        rep["tap_check"]["after_repair"] = "unchanged"
    if bad:
        hint = ("" if a.repair_rstnode else "\n  (the moved type re-solves its reset tree: re-run with --repair-rstnode to rebuild the "
                "landing chains over the re-solved tree -- landing_remap.py --resets rstnode -- or change the move)")
        print("APPLY-HARD-CORE-MOVE-OVERRIDE REFUSED: plan_gate_pre DERIVEDNAME on the output:\n  " + "\n  ".join(bad[:12]) + hint,
              file=sys.stderr)
        return 2
    if a.dry:
        print("DRY: nothing written")
        return 0
    if pending:
        # the plan itself says it is not done: top-level pending_covered (schema.py); plan_gate_pre FAILs PENDING-COVERED on it
        rep["pending_record"] = new["pending_covered"] = pending_record(sha256_file(a.plan_in), a.type, rep, a.halo_um,
                                                                       Path(str(out) + ".receipt.json").name)
    # the plan schema has additionalProperties false on die (schema.py): no note goes into the plan; --note lives in the receipt
    out.write_text(json.dumps(new, indent=1) + "\n")
    receipt = {"schema": "opentallas.apply_hard_core_move_override.v1", "tool": "apply_hard_core_move_override.py",
               "utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()), "plan_in": str(Path(a.plan_in).resolve()),
               "plan_in_sha256": sha256_file(a.plan_in), "out": str(out.resolve()), "out_sha256": sha256_file(out),
               "type": a.type, "min_gap_um": a.min_gap_um, "halo_um": a.halo_um, "edge_um": a.edge_um,
               "displace_riders": list(a.displace_riders) if a.displace_riders else None, "max_hop_um": a.max_hop_um,
               "max_unmodeled_shift_um": a.max_unmodeled_shift_um,
               "note": a.note, "why": a.why, "report": rep}
    if a.defer_covered:
        receipt.update(defer_covered=True, pending_covered_id=new["pending_covered"]["id"] if pending else None,
                       pending=[dict(d, state="pending") for d in pending])
    Path(str(out) + ".receipt.json").write_text(json.dumps(receipt, indent=1) + "\n")
    print(f"APPLY-HARD-CORE-MOVE-OVERRIDE OK type={a.type} moves={len(moves)} plan_in_sha256={receipt['plan_in_sha256'][:12]} "
          f"out={out} out_sha256={receipt['out_sha256'][:12]}"
          + (f" PENDING={len(pending)} id={receipt['pending_covered_id'][:12]} (plan_gate_pre FAILs until "
             f"covered_pending_resolve.py clears it)" if pending else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
