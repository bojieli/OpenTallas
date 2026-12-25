#!/usr/bin/env python3
"""covered_pending_resolve.py -- resolve the PENDING-COVERED record of a --defer-covered hard-core move (DEFER-COVERED 12-22,
KV-PV-REBUILD / COORD GO; OWNER 11-28 "build/extend tooling instead of hand-seating").

apply_hard_core_move_override.py --defer-covered writes a moved plan whose new footprints still cover explicit fixed points (taps,
landing reader / writer START stages, internal-station sites) and marks it with a top-level pending_covered record; plan_gate_pre
FAILs PENDING-COVERED on it.  This tool is the sanctioned step that removes that record, and only after it has verified the
repair.  The record is a marker inside the plan, so a hand edit can still drop it: the receipt binding below and the gate's
sibling-receipt check (plan_gate_pre PENDING-COVERED) catch that on the move tool's own OUT, not on an arbitrary copy.

    covered_pending_resolve.py run    PLAN --before BEFORE.json --receipt MOVE_RECEIPT.json --out OUT.json [--station-ops OPS.json]
                                      [--work DIR] [--tree T] [--sidecar SC.json]
    covered_pending_resolve.py verify PLAN --before BEFORE.json --receipt MOVE_RECEIPT.json [--out OUT.json] [--tree T] [--sidecar SC.json]

BEFORE is the plan the move started from (its sha256 must equal pending_covered.before_sha256).  MOVE_RECEIPT is the
apply_hard_core_move_override receipt of the --defer-covered move (its OUT.receipt.json).  Not checked: plan edits that are not
covered points (the resolved plan is not tied byte-wise to "moved plan + chain output").

run: the repair chain, in this order, each step only when an item of its class is pending, each a subprocess of the tool beside
this file, every intermediate plan in --work (default PLAN's folder, named <OUT name>.<k>_<class>.json):
  1 taps         added_tap_recentre.py PLAN --out W1 --types T --covered-from BEFORE (COVERED-TAP-1129: re-site the covered
                 taps from the sinks they served on BEFORE); rc != 0 stops the chain;
  2 start stages kv_start_corridor_event.py start W1 W2 REPORT --types T --branches <the pending branches> (re-derive ONLY those
                 START branches on the MOVED macros; the full step re-derives every branch and refused on pristine kv3_pv_v3
                 writer branches nobody moved -- lane a3, P16, 12-22);
  3 stations     station_move.py W2 W3 --ops OPS.json (--station-ops: the caller states where each covered station goes; a
                 pending station with no --station-ops refuses -- a station target is a design choice, not derived here; an op
                 may carry "index" to address one of two same-conn rows);
  4 endpoints    station_move.py W3 W4 --ops <derived ops> (PR (b) 12-22): an "endpoint" op per pending station_end item (a
                 station's from_um / to_um under a new footprint).  OWNER RULE (#636 review B1): an endpoint ON the face of a
                 moved core -- inside its OLD footprint grown by the record's halo_um (0.5) -- is that core's own launch /
                 capture point and RIDES with it (same offset); a caller's op elsewhere refuses; on the faces of several moved
                 cores the caller's op must pick one riding position.  Any other endpoint (a soft relay-site / bin endpoint,
                 P16 kv3_pv_v3 stations 27 / 28): the caller's own endpoint op in --station-ops, else endpoint_target, the
                 nearest point stepped from the endpoint in whole placement sites along +-x / +-y that is outside EVERY hard core
                 of the type (+halo) and inside the outline less ENDPOINT_EDGE_UM; none -> refused.  Every site, derived or the
                 caller's, is judged (endpoint_judge) before the step.  The ops file is kept beside the step's plan, never
                 clobbered, and its sha is in the chain record.
  then verify on the chain's last plan.
verify (also run's last step): RECORD -- the plan carries the record, its id = sha256 of the record body, and the record equals
the one the move receipt holds (receipt pending_covered_id, report.pending_record, plan_in_sha256 = BEFORE's sha256): a record
edited and re-hashed, or a record dropped while the receipt says pending, refuses.  Then against BEFORE, for type T:
  CORES   every moved core sits at its recorded new_rect_um (BEFORE: old_rect_um): no further core edit slipped in;
  HALO    no point of the type record (every [x, y] apply_hard_core_move_override.pairs scans, hard_cores excluded) lies inside a
          moved core's new footprint grown by halo_um, except a point that rode with its core (a BEFORE point strictly inside
          the core's old footprint, shifted by the core offset) -- the same verify the override applies without --defer-covered;
  ITEMS   every pending item still exists after the repair (a deleted point is NOT resolved; a path index alone could point at
          another point after a deletion): a tap by NAME (clock.taps / added_taps row); a station site at its path with the
          station at that index keeping its conn; a START stage at its path with its branch keeping BEFORE's stage count, or --
          only when this run's chain ran kv_start_corridor_event start with rc 0 (a sanctioned re-derivation of the START
          records) -- its branch still existing with at least one stage (every stage is then judged by HALO);
  STATIONS internal-station registers are data-path registers but not clock sinks (taps.planned_sinks counts face registers and
          ft_slots only), so TAPS cannot see one that was lost.  Judged per station, in order against BEFORE (#614 review F1 and
          round 2; the receipt's report.stations_judged repeats it): names (conn, launch, capture), register count, bit sites per
          register, face bit sites; DISTINCT sites (no more pairs of registers, or of bit sites incl. face bit sites, of a
          station within one placement cell 0.054 x 0.27 um than BEFORE had: a register dropped and its neighbour duplicated
          keeps the count, not the sites); register ORDER (no register on the BEFORE site of another register of its station,
          within one cell -- main's #623 rule -- unless the whole station slid by one common vector, as a slide along the
          channel by its own pitch does).  A register moved to a new site passes;
  ENDPOINTS each pending station endpoint (station_end) on a moved core's face sits at its riding position (did it not
          ride: refused); and it lies inside the outline less ENDPOINT_EDGE_UM, outside EVERY hard core of the type (+halo)
          except the new footprint of the core it rode with, with a hop to its adjacent register <= ENDPOINT_MAX_HOP_UM 405
          (G0's internal_station hop rule).  Every endpoint that is NOT pending keeps its BEFORE value (or rode in the move
          tool).  A deleted one is ITEMS' refusal;
  TAPS    tap binding equal: schema.tap_grid names identical (same names, same order), and each tap bound to the same sink set.
          Binding = taps.assign (the Python mirror of the kit's clock_taps.tcl sink -> tap split that G0 / review use) with the
          type's tap_max_sinks / tap_radius_um, over the sinks added_tap_recentre.tap_sinks binds: taps.sink_sites (planned /
          binned data + control sinks) plus, for a type that is not hard and not tap_mode explicit, the reset relays of
          reset_tree.for_type.  One difference from tap_sinks: the tap list is schema.tap_grid (the bind's port list; tap_sinks'
          _sites exists only for explicit / grid+explicit types).  A data sink is identified by its index in sink_sites (record
          position: a sink that moved with a station keeps its identity; the count must be equal), a relay by its name.
          COORD ruling 12-22 (option c): the DATA-sink binding is strict (same tap names and order, same data-sink count, every
          tap bound to the same data sinks); reset relay sinks are not judged here but under RELAYS / DEPTH (a hard-core move
          re-solves the reset tree; a --stable-tap-names freeze to tap_mode explicit drops relays from the binding);
  RELAYS  the reset tree may re-solve: relay count (len(reset_tree.for_type(...)["relays"]), reset_tree.summary "relays") within
          [RELAY_COUNT_MIN_FRAC, RELAY_COUNT_MAX_FRAC] = [0.90, 1.15] x BEFORE's count; outside refuses, naming the first
          offending relay (the first removed / added name); every changed relay (added / removed / re-sited, before / after
          xy) is listed in the receipt (report.invariants.diff.relays_changed);
  DEPTH   reset-tree depth (reset_tree.for_type(...)["depth"]) <= BEFORE's (DEPTH_MAY_GROW False), the first relay deeper than
          BEFORE's depth named.  The three bounds are module constants with CLI overrides (receipted).  An override must be
          a finite number with 0 < min <= 1 <= max <= 2 (else refused); one looser than the constants needs --bounds-reason,
          prints BOUNDS LOOSENED, and OUT carries covered_resolve_loosened (plan_gate_pre FAILs it unless COORD allows the sha);
  DERIVEDNAME  plan_gate_pre's DERIVEDNAME (derived_drop.findings, scope T, base BEFORE, via apply_hard_core_move_override
          .derivedname_lines) re-run on the resolved plan: ANY FAIL DERIVEDNAME line, any "not checked" line and a budget summary
          with types not checked refuse (the move tool deferred its "not checked" lines to here).  Stricter than the move tool,
          which ignores FAILs PLAN_IN already carries.
Pass: OUT = the plan without pending_covered (never clobbers), plus OUT + ".resolve.json" (receipt: pending id, BEFORE / PLAN /
OUT sha256, every item resolved, invariants before / after, the chain steps).  Any failure: refuse, write no OUT, keep the
pending record, exit 1 (usage / unreadable input: 2).  An invariant that cannot be computed on either plan refuses."""
import argparse
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # -I drops the script dir
import apply_hard_core_move_override as HC  # noqa: E402

SCHEMA = "opentallas.covered_pending_resolve.v1"
# COORD ruling 12-22 (option c, bounded): data-sink tap binding stays strict; the reset tree may re-solve within these bounds,
# judged against the ORIGINAL (BEFORE) plan.  The ONE place the bounds live; --relay-count-min-frac / --relay-count-max-frac /
# --depth-may-grow override them per run (defaults = these constants) and the receipt records the values used.
RELAY_COUNT_MIN_FRAC = 0.90      # relay count >= 90 % of BEFORE's (-10 %)
RELAY_COUNT_MAX_FRAC = 1.15      # relay count <= 115 % of BEFORE's (+15 %)
DEPTH_MAY_GROW = False           # reset-tree depth <= BEFORE's
BOUNDS = {"relay_count_min_frac": RELAY_COUNT_MIN_FRAC, "relay_count_max_frac": RELAY_COUNT_MAX_FRAC,
          "depth_may_grow": DEPTH_MAY_GROW, "accept_rebind": []}


def bounds_problems(bounds):
    """#614 review F2: an override must be a finite number with 0 < min <= 1 <= max <= 2 and a bool depth flag (NaN compares
    false everywhere and switched the relay bound off silently); -> [problem]"""
    bd = dict(BOUNDS, **(bounds or {}))
    lo, hi, dg = bd["relay_count_min_frac"], bd["relay_count_max_frac"], bd["depth_may_grow"]
    num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)   # noqa: E731
    if not (num(lo) and num(hi) and 0 < lo <= 1 <= hi <= 2):
        return [f"relay count bounds min {lo!r} / max {hi!r}: need finite numbers with 0 < min <= 1 <= max <= 2"]
    if not isinstance(dg, bool):
        return [f"depth_may_grow {dg!r}: need a bool"]
    ar = bd.get("accept_rebind")
    if not (isinstance(ar, list) and all(isinstance(n, str) and n for n in ar)):
        return [f"accept_rebind {ar!r}: need a list of tap names"]
    return []


def loosened(bounds):
    """the overrides that are LOOSER than the constants (COORD 12-22: never silently): [description]"""
    bd = dict(BOUNDS, **(bounds or {}))
    out = []
    if bd["relay_count_min_frac"] < RELAY_COUNT_MIN_FRAC:
        out.append(f"relay_count_min_frac {bd['relay_count_min_frac']:g} < {RELAY_COUNT_MIN_FRAC:g}")
    if bd["relay_count_max_frac"] > RELAY_COUNT_MAX_FRAC:
        out.append(f"relay_count_max_frac {bd['relay_count_max_frac']:g} > {RELAY_COUNT_MAX_FRAC:g}")
    if bd["depth_may_grow"] and not DEPTH_MAY_GROW:
        out.append("depth_may_grow True (constant False)")
    if bd.get("accept_rebind"):
        out.append("accept_rebind " + ",".join(sorted(bd["accept_rebind"])) + " (data sinks of these taps may re-bind; each needs a tap_remap record)")
    return out
CHAIN = (("tap", "added_tap_recentre.py"), ("start_stage", "kv_start_corridor_event.py"), ("station", "station_move.py"),
         ("station_end", "station_move.py"))
EPS = 1e-6


def sha256_file(p):
    return HC.sha256_file(p)


def _clear_caches():
    """taps / reset_tree memoise per type name: drop them so BEFORE and the resolved plan are each solved on their own"""
    for mod, attr in (("taps", "_CACHE"), ("reset_tree", "_TAPS")):
        m = sys.modules.get(mod)
        if m is not None and isinstance(getattr(m, attr, None), dict):
            getattr(m, attr).clear()


def tap_binding(raw, plan_path, tn):
    """-> dict(taps=[names in port order], binding={name: [sink indices]}, sinks=n): taps.assign of taps.sink_sites onto
    schema.tap_grid, cap / radius as added_tap_recentre.tap_sinks"""
    import schema as S
    import taps as TP
    P = S.Plan(raw, plan_path)
    grid = S.tap_grid(P, tn)
    sinks = TP.sink_sites(P, tn)
    ck = P.types[tn].get("clock", {}) or {}
    cap = int(ck.get("tap_max_sinks", 1500))
    radius = float(ck.get("tap_radius_um", 200.))
    names = [str(n) for n, _x, _y in grid]
    ids = [f"s{i}" for i in range(len(sinks))]
    relays = []
    if not P.types[tn].get("hard"):     # added_tap_recentre.tap_sinks: relays are sinks too; KV-PV-REBUILD 12-23: also with tap_mode explicit (C5: 1134 relay sinks, cap 1000, radius 305)
        import reset_tree as RT
        relays = list(RT.for_type(P, tn).get("relays", []))
        sinks = list(sinks) + [(float(r["xy"][0]), float(r["xy"][1]), 1.0) for r in relays]
        ids += [f"relay:{r['name']}" for r in relays]
    _load, _far, asg = TP.assign([(n, float(x), float(y)) for n, x, y in grid], sinks, cap, radius, max_distance_um=radius)
    binding = {n: [] for n in names}
    for i, j in enumerate(asg):
        binding[names[j]].append(ids[i])
    nd = len(ids) - len(relays)                      # relay sinks follow the data sinks: Manhattan distance of each relay to the tap it is bound to, and the tap loads
    relay_dist, relay_xy = {}, {}
    for k, r in enumerate(relays):
        _n, tx, ty = grid[asg[nd + k]]
        relay_dist[str(r["name"])] = round(abs(float(r["xy"][0]) - float(tx)) + abs(float(r["xy"][1]) - float(ty)), 3)
        relay_xy[str(r["name"])] = (round(float(r["xy"][0]), 3), round(float(r["xy"][1]), 3))
    far = sorted(((d, n) for n, d in relay_dist.items() if d > radius + 1e-6), reverse=True)
    data_far = []                                    # data sinks bound to a tap beyond the radius (by position: the sink index is not stable across plans)
    for i in range(nd):
        _n, tx, ty = grid[asg[i]]
        d = abs(float(sinks[i][0]) - float(tx)) + abs(float(sinks[i][1]) - float(ty))
        if d > radius + 1e-6:
            data_far.append((round(d, 3), (round(float(sinks[i][0]), 3), round(float(sinks[i][1]), 3))))
    data_far.sort(reverse=True)
    over = sorted(n for n, v in binding.items() if len(v) > cap)
    return {"taps": names, "binding": binding, "sinks": nd, "relay_sinks": len(relays),
            "cap": cap, "radius": radius, "relay_far": [(n, d) for d, n in far], "relay_far_xy": [relay_xy[n] for _d, n in far], "data_far": data_far,
            "data_far_max": data_far[0][0] if data_far else 0.0, "relay_max_dist": max(relay_dist.values(), default=0.0),
            "tap_max_load": max((len(v) for v in binding.values()), default=0), "taps_over_cap": over}


def reset_shape(raw, plan_path, tn):
    """-> dict(reset_depth, relays) of the type's solved reset tree (reset_tree.for_type, the fields reset_tree.summary reports)"""
    import schema as S
    import reset_tree as RT
    T = RT.for_type(S.Plan(raw, plan_path), tn)
    return {"reset_depth": T["depth"], "relays": len(T["relays"]),
            "relay_sites": {str(r["name"]): [round(float(v), 3) for v in r["xy"]] for r in T["relays"]},
            "relay_depth": {str(r["name"]): r.get("depth") for r in T["relays"]}}


def invariants(raw, plan_path, tn):
    _clear_caches()
    out = tap_binding(raw, plan_path, tn)
    _clear_caches()
    out.update(reset_shape(raw, plan_path, tn))
    return out


def _data(binding):
    """the data-sink part of a binding ({tap: sorted data sink ids}); reset relay sinks (relay:<name>) are judged by RELAYS"""
    return {n: sorted(s for s in v if not str(s).startswith("relay:")) for n, v in (binding or {}).items()}


def invariant_problems(b, a, bounds=None):
    """the TAPS / DEPTH / RELAYS lines of BEFORE invariants b vs resolved invariants a (COORD ruling 12-22, option c):
    TAPS   strict: same tap names in the same order, same data-sink count, every tap bound to the same DATA sinks.  Reset relay
           sinks are not judged here (a re-solved relay may re-bind; a tap_mode explicit freeze drops them from the binding);
    RELAYS relay count within [min_frac, max_frac] x BEFORE's count, the first offending relay named;
    DEPTH  reset-tree depth <= BEFORE's (unless depth_may_grow), the first relay deeper than BEFORE's depth named."""
    bd = dict(BOUNDS, **(bounds or {}))
    out = []
    if a["taps"] != b["taps"]:
        gone, new = sorted(set(b["taps"]) - set(a["taps"])), sorted(set(a["taps"]) - set(b["taps"]))
        out.append(f"TAPS tap names differ from BEFORE: removed {gone[:8]}, added {new[:8]}"
                   + ("" if gone or new else " (same names, other order)"))
    if a["sinks"] != b["sinks"]:
        out.append(f"TAPS data sink count {b['sinks']} -> {a['sinks']}: the binding cannot be compared sink by sink")
    else:
        db, da = _data(b["binding"]), _data(a["binding"])
        moved = sorted(n for n in set(db) & set(da) if db[n] != da[n])
        moved = [n for n in moved if n not in set(bd.get("accept_rebind") or [])]
        if moved:
            out.append(f"TAPS {len(moved)} tap(s) bound to another DATA sink set than on BEFORE: "
                       + ", ".join(f"{n} ({len(db[n])} -> {len(da[n])} data sinks)" for n in moved[:8]))
    # far relays (COORD 12-23, real kv3_pv_v3 radius 200: BEFORE 209 relays / 54 far / max 365.88 um; 27 um move of pvg0_p1 -> 226 / 60 / 365.88 is fine; matching
    # re-sited relays by position called 4 of them new): the alarm is the AGGREGATE getting worse, never which relay it is:
    #   the maximum far distance rises above BEFORE's.  The far COUNT is reported, not judged: the real-plan tests that move a hard core (pvg0_p3, slide)
    #   raise it 54 -> 69 (+8 relays) and 54 -> 84 (+16 relays) with the maximum at 365.88 um, so a count-vs-added rule refuses a legal move.
    fa, fb = [d for _n, d in a.get("relay_far") or []], [d for _n, d in b.get("relay_far") or []]
    added = max(0, a["relays"] - b["relays"])
    max_a, max_b = max(fa, default=0.0), max(fb, default=0.0)
    if max_a > max_b + 1e-6:
        worst = max(a.get("relay_far") or [("-", 0.0)], key=lambda x: x[1])
        out.append(f"TAPS reset relays beyond the tap radius {a.get('radius'):g} um got worse than on BEFORE: far count {len(fb)} -> {len(fa)} "
                   f"({added} relay(s) added), max far distance {max_b:g} -> {max_a:g} um; farthest {worst[0]} at {worst[1]:g} um; "
                   f"max relay distance {a.get('relay_max_dist'):g} um, tap max load {a.get('tap_max_load')} / cap {a.get('cap')}")
    dfar_b = {tuple(x) for _d, x in b.get("data_far") or []}
    dfar_new = [(d, x) for d, x in a.get("data_far") or [] if tuple(x) not in dfar_b]
    if dfar_new:
        out.append(f"TAPS {len(dfar_new)} data sink(s) bound to a tap beyond the tap radius {a.get('radius'):g} um (not so on BEFORE, by position); farthest {max(d for d, _ in dfar_new):g} um "
                   f"at {dfar_new[0][1]}; {len(a.get('data_far') or [])} in all")
    over_new = sorted(set(a.get("taps_over_cap") or []) - set(b.get("taps_over_cap") or []))
    if over_new:
        out.append(f"TAPS {len(over_new)} tap(s) loaded above the cap {a.get('cap')} (not so on BEFORE): {', '.join(over_new[:8])} (max load {a.get('tap_max_load')})")
    rb, ra = b.get("relay_sites") or {}, a.get("relay_sites") or {}
    n0, n1 = b["relays"], a["relays"]
    lo, hi = n0 * bd["relay_count_min_frac"], n0 * bd["relay_count_max_frac"]
    if n1 < lo - 1e-9 or n1 > hi + 1e-9:
        few = n1 < lo - 1e-9
        first = sorted(set(rb) - set(ra) if few else set(ra) - set(rb))
        out.append(f"RELAYS reset relay count {n0} -> {n1} ({(n1 - n0) / n0 * 100 if n0 else float('inf'):+.1f} %) outside "
                   f"[{bd['relay_count_min_frac']:g}, {bd['relay_count_max_frac']:g}] x BEFORE ({lo:g}..{hi:g}); first "
                   f"offending relay: {first[0] if first else '(names not available)'} ({'removed' if few else 'added'})")
    if a["reset_depth"] > b["reset_depth"] and not bd["depth_may_grow"]:
        deep = sorted(k for k, v in (a.get("relay_depth") or {}).items() if v is not None and v > b["reset_depth"])
        out.append(f"DEPTH reset tree depth {b['reset_depth']} -> {a['reset_depth']} (may not grow); first offending relay: "
                   f"{deep[0] if deep else '(no relay depth above ' + str(b['reset_depth']) + ' recorded)'}")
    return out


def invariant_diff(b, a, keep=24):
    """what changed between BEFORE and resolved invariants (receipt / refusal detail for a COORD ruling; judges nothing):
    rebound sinks (id, BEFORE tap -> tap), split data / relay, and relay names added / removed / re-sited"""
    tb = {s: n for n, v in (b.get("binding") or {}).items() for s in v}
    ta = {s: n for n, v in (a.get("binding") or {}).items() for s in v}
    rebound = sorted((s, tb[s], ta[s]) for s in set(tb) & set(ta) if tb[s] != ta[s])
    rb, ra = b.get("relay_sites") or {}, a.get("relay_sites") or {}
    changed = sorted([{"name": k, "kind": "added", "before_xy": None, "after_xy": ra[k]} for k in set(ra) - set(rb)]
                     + [{"name": k, "kind": "removed", "before_xy": rb[k], "after_xy": None} for k in set(rb) - set(ra)]
                     + [{"name": k, "kind": "re-sited", "before_xy": rb[k], "after_xy": ra[k]}
                        for k in set(ra) & set(rb) if ra[k] != rb[k]], key=lambda d: d["name"])
    return {"relays_changed": changed,                       # COORD 12-22: EVERY changed relay, before / after xy and kind
            "sinks_rebound": len(rebound), "relay_sinks_rebound": sum(1 for s, _x, _y in rebound if s.startswith("relay:")),
            "data_sinks_rebound": sum(1 for s, _x, _y in rebound if not s.startswith("relay:")),
            "sinks_only_before": len(set(tb) - set(ta)), "sinks_only_after": len(set(ta) - set(tb)),
            "rebound_sample": [list(x) for x in rebound[:keep]],
            "relays_added": sorted(set(ra) - set(rb))[:keep], "relays_removed": sorted(set(rb) - set(ra))[:keep],
            "relays_added_n": len(set(ra) - set(rb)), "relays_removed_n": len(set(rb) - set(ra)),
            "relays_resited_n": sum(1 for k in set(ra) & set(rb) if ra[k] != rb[k])}


def _type_points(raw, tn):
    return HC.pairs({k: v for k, v in raw["partition_types"][tn].items() if k != "hard_cores"})


def _key(xy):
    return (round(float(xy[0]), 3), round(float(xy[1]), 3))


def halo_problems(before, raw, pc):
    """HALO: points of the resolved type inside a moved core's new footprint (+halo) that did not ride with it"""
    tn, halo = pc["type"], float(pc["halo_um"])
    rode, rode_end = {}, {}
    for m in pc["moves"]:
        old, (dx, dy) = tuple(m["old_rect_um"]), m["offset_um"]
        rode[m["inst"]] = {_key((xy[0] + dx, xy[1] + dy)) for _p, xy, _r, _i in _type_points(before, tn) if HC.inside(xy, old, 0.0)}
        # #636 review B1: a station endpoint ON its core's face (inside the old footprint grown by the halo) rides with the core
        rode_end[m["inst"]] = {(p, _key((xy[0] + dx, xy[1] + dy))) for p, xy, _r, _i in _type_points(before, tn)
                               if HC.defer_class(p) == "station_end" and HC.inside(xy, old, halo)}
    out = []
    for p, xy, _r, _i in _type_points(raw, tn):
        for m in pc["moves"]:
            if (HC.inside(xy, tuple(m["new_rect_um"]), halo) and _key(xy) not in rode[m["inst"]]
                    and (p, _key(xy)) not in rode_end[m["inst"]]):
                out.append(f"HALO {p} = {list(xy)} ({HC.defer_class(p) or 'other'}) lies inside the new footprint of {m['inst']} "
                           f"(+{halo} um halo)")
    return out


def core_problems(before, raw, pc):
    """CORES: every moved core at its recorded new rect in the resolved plan, at its old rect in BEFORE"""
    tn = pc["type"]
    out = []
    for side, plan, want in (("BEFORE", before, "old_rect_um"), ("PLAN", raw, "new_rect_um")):
        cores = {h["inst"]: h for h in (plan["partition_types"].get(tn) or {}).get("hard_cores") or []}
        for m in pc["moves"]:
            h = cores.get(m["inst"])
            r = HC.rect(h) if h else None
            if r is None or any(abs(u - v) > EPS for u, v in zip(r, m[want])):
                out.append(f"CORES {side}: {tn} core {m['inst']} is at {list(r) if r else None}, the record says {want} {m[want]}")
    return out


def _at(raw, tn, path):
    """the [x, y] at a pairs() path of the type, or None when the path no longer exists"""
    for p, xy, _r, _i in _type_points(raw, tn):
        if p == path:
            return list(xy)
    return None


def record_problems(pc, receipt, before_sha):
    """RECORD: the plan's record against the move receipt (the receipt holds the record and its id; the plan cannot hold the
    receipt's sha, which names the plan)"""
    if not isinstance(receipt, dict) or not receipt.get("defer_covered"):
        return ["RECORD --receipt is not an apply_hard_core_move_override --defer-covered receipt"]
    pend = [d for d in receipt.get("pending") or [] if isinstance(d, dict)]
    if not isinstance(pc, dict):
        if pend:
            return [f"RECORD the plan carries no pending_covered record while the move receipt lists {len(pend)} pending "
                    f"item(s) (id {str(receipt.get('pending_covered_id'))[:12]}): the record was dropped"]
        return ["RECORD the plan carries no pending_covered record (nothing to resolve)"]
    out = []
    if pc.get("id") != HC.pending_id(pc):
        out.append(f"RECORD pending_covered id {str(pc.get('id'))[:12]} does not match its body (record altered)")
    if receipt.get("pending_covered_id") != pc.get("id") or ((receipt.get("report") or {}).get("pending_record") != pc):
        out.append(f"RECORD pending_covered (id {str(pc.get('id'))[:12]}) is not the record the move receipt holds "
                   f"(id {str(receipt.get('pending_covered_id'))[:12]}): record edited")
    if before_sha is not None and (before_sha != pc.get("before_sha256") or before_sha != receipt.get("plan_in_sha256")):
        out.append(f"RECORD --before sha256 {before_sha[:12]} is not the plan the move started from "
                   f"(record {str(pc.get('before_sha256'))[:12]}, receipt {str(receipt.get('plan_in_sha256'))[:12]})")
    return out


def _start_rederived(chain):
    return any(c.get("class") == "start_stage" and c.get("rc") == 0 and c.get("out_sha256") for c in chain or ())


def _stages(t, path):
    """the stage list of the START branch a stage path names, or None"""
    m = re.match(r"^clock\.(landing_(?:reader|writer)_start)\.branches\.(.+)\.stages\[\d+\]\.xy_um$", path)
    if not m:
        return None
    st = ((((t.get("clock") or {}).get(m[1]) or {}).get("branches") or {}).get(m[2]) or {}).get("stages")
    return st if isinstance(st, list) else None


def item_problems(clean, tn, items, chain=(), before=None):
    """ITEMS: -> (problems, [item report]).  A pending item whose point no longer exists is not resolved.  A path index can
    silently point at another point after a deletion, so: a tap is found by NAME; a station site needs the station at its index
    to keep its conn; a START stage needs its branch to keep BEFORE's stage count -- unless this chain ran kv_start_corridor_event
    start (rc 0: a sanctioned re-derivation of the START records), when the branch only has to exist with >= 1 stage (HALO judges
    every stage)."""
    t = clean["partition_types"][tn]
    ck = t.get("clock") or {}
    bt = ((before or {}).get("partition_types") or {}).get(tn) or {}
    probs, rep = [], []
    for d in items:
        now, how, why = _at(clean, tn, d["path"]), "at path", ""
        if d["class"] == "tap":
            rows = {str(r.get("name")): r for k in ("taps", "added_taps") for r in ck.get(k) or [] if isinstance(r, dict)}
            r = rows.get(d.get("name") or "")
            now = list(r["xy"]) if r and isinstance(r.get("xy"), list) else None
            how = "by name"
        elif d["class"] == "start_stage":
            st, st0 = _stages(t, d["path"]), _stages(bt, d["path"])
            if _start_rederived(chain):
                if st:
                    now, how = (now if now is not None else [s.get("xy_um") for s in st]), "re-derived branch (kv_start_corridor_event start)"
                else:
                    now, why = None, " (re-derived, but its branch has no stages)"
            elif st is None or st0 is None or len(st) != len(st0):
                now, why = None, (f" (branch stages {len(st0) if st0 is not None else None} -> {len(st) if st is not None else None} "
                                  f"without a kv_start_corridor_event start re-derivation)")
        else:
            m = re.match(r"^internal_stations\[(\d+)\]", d["path"])
            sts = t.get("internal_stations") or []
            k = int(m[1]) if m else -1
            if not (0 <= k < len(sts) and isinstance(sts[k], dict) and str(sts[k].get("conn") or "") == (d.get("name") or "")):
                now, why = None, f" (no station {d.get('name')!r} at index {k} any more)"
        if now is None:
            probs.append(f"ITEMS {d['class']} {d['path']} ({d.get('name', '')}) is gone after the repair{why}: a deleted point is "
                         f"not resolved")
        rep.append(dict(d, now_xy_um=now, found=how if now is not None else None, state="resolved"))
    return probs, rep


SIG_KEYS = ("conn", "launch", "capture", "registers", "bit sites per register", "face bit sites")
STATIONS_JUDGES = ("per station, in order against BEFORE: names (conn, launch, capture), register count, bit sites per register, "
                   "face bit sites; distinct sites (no more pairs of registers, or of bit sites incl. face bit sites, of one "
                   "station within one placement cell 0.054 x 0.27 um than BEFORE had); register order (no register on the "
                   "BEFORE site of another register of its station, within one cell, unless the whole station slid by one "
                   "common vector)")
ENDPOINT_MAX_HOP_UM = 405.0      # a re-derived from_um / to_um: hop to its adjacent register (the move tool's --max-hop-um default)
ENDPOINT_EDGE_UM = 4.32          # and inside the outline less this (the move tool's --edge-um default, the kit core margin)


def _station_sig(e):
    """a station's register identity: names (conn, launch, capture), register count, bit sites per register, face bit sites"""
    e = e if isinstance(e, dict) else {}
    bits = e.get("bit_sites_um") or []
    return (str(e.get("conn") or ""), str(e.get("launch") or ""), str(e.get("capture") or ""), len(e.get("regs_um") or []),
            [len(b) if isinstance(b, list) else -1 for b in bits], len(e.get("face_bit_sites_um") or []))


def _site(p):
    return (float(p[0]), float(p[1])) if isinstance(p, (list, tuple)) and len(p) == 2 else None


def _near(p, q):
    """same site within ONE placement cell (#623 review: a 0.001 um key let 0.002 um offsets through): |dx| < 0.054 and
    |dy| < 0.27 (apply_hard_core_move_override.SITE_X / SITE_Y)"""
    return p is not None and q is not None and abs(p[0] - q[0]) < HC.SITE_X - 1e-9 and abs(p[1] - q[1]) < HC.SITE_Y - 1e-9


def _cell(p):
    return (math.floor(p[0] / HC.SITE_X), math.floor(p[1] / HC.SITE_Y))


def _coincident(points):
    """pairs of points on one site (_near), counted near-linearly (#636 review: 19 s on a 14,040-bit-site station): points are
    hashed by placement cell, and only the 3 x 3 neighbouring cells are compared"""
    pts = [p for p in (_site(x) for x in points) if p is not None]
    grid = {}
    for i, p in enumerate(pts):
        grid.setdefault(_cell(p), []).append(i)
    n = 0
    for i, p in enumerate(pts):
        cx, cy = _cell(p)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                n += sum(1 for j in grid.get((cx + dx, cy + dy), ()) if j > i and _near(p, pts[j]))
    return n


def _translation(r0, r1):
    """True when every register moved by one common vector (within one placement cell): the whole station slid"""
    if not r0 or len(r0) != len(r1) or any(p is None or q is None for p, q in zip(r0, r1)):
        return False
    d = (r1[0][0] - r0[0][0], r1[0][1] - r0[0][1])
    return all(_near((q[0] - p[0], q[1] - p[1]), d) for p, q in zip(r0, r1))


def _order_change(r0, r1):
    """a register order change: register j on the BEFORE site of another register i of its station (the BEFORE sites distinct)
    refuses -- main's #623 rule, with the one-cell tolerance -- EXCEPT a translation of the whole station (#623 review: a station
    slid by its own pitch lands each register on its neighbour's old site).  -> (j, i) or None"""
    if _translation(r0, r1):
        return None
    for j, q in enumerate(r1):
        own = r0[j] if j < len(r0) else None
        hit = [i for i, p in enumerate(r0) if i != j and _near(q, p) and not _near(p, own)]
        if q is not None and hit:
            return j, hit[0]
    return None


def station_problems(clean, before, tn):
    """STATIONS (#614 review F1 + round 2): internal-station registers are data-path registers but NOT clock sinks
    (taps.planned_sinks counts face registers and ft_slots), so TAPS cannot see a lost one, and a path index can point at the
    next register after a deletion.  Judged (STATIONS_JUDGES): every station, in order against BEFORE, keeps its names (conn,
    launch, capture), register count, bit sites per register and face bit sites; its registers (and its bit sites) stay on
    DISTINCT sites -- a register dropped and its neighbour duplicated keeps the count but not the sites; and no register sits on
    the BEFORE site of ANOTHER register of its station (a swapped order).  Moving a register to a new site keeps its identity.
    The first difference is named."""
    s0 = (((before or {}).get("partition_types") or {}).get(tn) or {}).get("internal_stations") or []
    s1 = (clean["partition_types"][tn]).get("internal_stations") or []
    if len(s0) != len(s1):
        return [f"STATIONS {tn}: {len(s0)} internal stations on BEFORE, {len(s1)} now: a station was deleted or added"]
    for k, (a, b) in enumerate(zip(s0, s1)):
        g0, g1 = _station_sig(a), _station_sig(b)
        if g0 != g1:
            diff = ", ".join(f"{n} {x!r} -> {y!r}" for n, x, y in zip(SIG_KEYS, g0, g1) if x != y)
            return [f"STATIONS {tn}: internal_stations[{k}] ({g0[0]}) changed identity: {diff} (a lost register is not resolved)"]
        r0, r1 = [_site(p) for p in a.get("regs_um") or []], [_site(p) for p in b.get("regs_um") or []]
        if _coincident(r1) > _coincident(r0):
            return [f"STATIONS {tn}: internal_stations[{k}] ({g0[0]}): {_coincident(r1)} pair(s) of registers share a site "
                    f"(BEFORE {_coincident(r0)}): two or more registers on one site"]
        b0 = [s for row in a.get("bit_sites_um") or [] for s in row] + list(a.get("face_bit_sites_um") or [])
        b1 = [s for row in b.get("bit_sites_um") or [] for s in row] + list(b.get("face_bit_sites_um") or [])
        if _coincident(b1) > _coincident(b0):
            return [f"STATIONS {tn}: internal_stations[{k}] ({g0[0]}): {_coincident(b1)} pair(s) of bit sites share a site "
                    f"(BEFORE {_coincident(b0)}): two or more bit sites on one site"]
        oc = _order_change(r0, r1)
        if oc:
            return [f"STATIONS {tn}: internal_stations[{k}] ({g0[0]}): regs_um[{oc[0]}] sits on the BEFORE site of regs_um[{oc[1]}] "
                    f"and the station did not slide as a whole: register order changed"]
    return []


def derivedname_problems(clean, plan_path, tn, before_path, tree=None, sidecar=None):
    """DERIVEDNAME on the resolved plan (written beside plan_path for plan-relative inputs, then removed): every refusing line"""
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".json", dir=str(Path(plan_path).resolve().parent), delete=False) as f:
        json.dump(clean, f)
        tmp = f.name
    try:
        lines = HC.derivedname_lines(clean, tmp, tn, tree, sidecar, base_path=before_path)
    finally:
        os.unlink(tmp)
    return [f"DERIVEDNAME {x}" for x in HC.derivedname_refusals(lines, ())]


def verify(before, before_path, raw, plan_path, before_sha=None, inv=invariants, receipt=None, chain=(), dn=derivedname_problems,
           tree=None, sidecar=None, bounds=None):
    """-> (problems, report).  raw: the plan carrying pending_covered (not changed); receipt: the move receipt (dict);
    bounds: overrides of BOUNDS (the reset re-solve bounds, COORD 12-22);
    chain: run's step records.  inv(raw, plan_path, tn) / dn(clean, plan_path, tn, before_path, tree, sidecar) are the
    invariant solver and the DERIVEDNAME judge (tests inject them)."""
    pc = raw.get("pending_covered")
    probs = record_problems(pc, receipt, before_sha)
    if probs:
        return probs, {}
    tn = pc.get("type")
    if tn not in (raw.get("partition_types") or {}) or tn not in (before.get("partition_types") or {}):
        return probs + [f"RECORD type {tn} is not in both plans"], {}
    probs += core_problems(before, raw, pc)
    probs += halo_problems(before, raw, pc)
    clean = {k: v for k, v in raw.items() if k != "pending_covered"}
    rep = {"type": tn, "pending_id": pc.get("id")}
    ip, rep["items"] = item_problems(clean, tn, pc.get("items") or [], chain, before)
    probs += ip
    probs += station_problems(clean, before, tn)
    rep["stations_judged"] = STATIONS_JUDGES
    probs += endpoint_problems(clean, pc, before)
    try:
        dl = dn(clean, plan_path, tn, before_path, tree, sidecar)
    except Exception as e:  # noqa: BLE001 - a judge that cannot run refuses
        dl = [f"DERIVEDNAME could not be checked: {type(e).__name__}: {str(e)[:200]}"]
    rep["derivedname"] = dl
    probs += dl
    try:
        b = inv(before, before_path, tn)
    except Exception as e:  # noqa: BLE001 - an invariant that cannot be computed refuses, never passes
        return probs + [f"INVARIANT BEFORE could not be computed: {type(e).__name__}: {str(e)[:200]}"], rep
    try:
        a = inv(clean, plan_path, tn)
    except Exception as e:  # noqa: BLE001
        return probs + [f"INVARIANT PLAN could not be computed (a covered point still breaks the tap / reset rules?): "
                        f"{type(e).__name__}: {str(e)[:200]}"], rep
    rep["invariants"] = {"bounds": dict(BOUNDS, **(bounds or {})),
                         "before": {k: v for k, v in b.items() if k not in ("binding", "relay_sites", "relay_depth")},
                         "after": {k: v for k, v in a.items() if k not in ("binding", "relay_sites", "relay_depth")},
                         "binding_sha256": [hashlib.sha256(json.dumps(x["binding"], sort_keys=True).encode()).hexdigest()
                                            for x in (b, a)],
                         "diff": invariant_diff(b, a)}
    ip = invariant_problems(b, a, bounds)
    if ip:
        dd = rep["invariants"]["diff"]
        ip.append(f"DETAIL (not a separate check) sinks rebound {dd['sinks_rebound']} (data {dd['data_sinks_rebound']}, relay "
                  f"{dd['relay_sinks_rebound']}), e.g. {dd['rebound_sample'][:4]}; relays +{dd['relays_added_n']} "
                  f"-{dd['relays_removed_n']} re-sited {dd['relays_resited_n']}, added {dd['relays_added'][:6]}")
    probs += ip
    if probs:
        for it in rep["items"]:
            it["state"] = "pending"
    return probs, rep


# ------------------------------------------------------------------------------------------------------------------------ chain
def chain_steps(pc, plan, before, work, station_ops=None, stem="resolved"):
    """-> [(class, argv, out plan)] in CHAIN order, only for the classes with a pending item; the plans are work/<stem>.<k>_<class>.json
    (work defaults to PLAN's folder, so plan-relative inputs resolve as for PLAN).  ValueError: a pending station without
    --station-ops."""
    tn = pc["type"]
    classes = {d["class"] for d in pc.get("items") or []}
    steps, cur = [], str(plan)
    for k, (cls, tool) in enumerate(CHAIN, 1):
        if cls not in classes:
            continue
        nxt = str(Path(work) / f"{stem}.{k}_{cls}.json")
        rep = str(Path(work) / f"{stem}.{k}_{cls}.report.json")
        exe = [sys.executable, "-I", str(HERE / tool)]
        if cls == "tap":
            argv = exe + [cur, "--out", nxt, "--types", tn, "--covered-from", str(before), "--report", rep]
        elif cls == "start_stage":
            # only the pending branches: a full start step re-derives (and may refuse on) branches nobody moved
            br = sorted({re.sub(r"^clock\.(landing_(?:reader|writer)_start)\.branches\.(.+)\.stages\[\d+\]\.xy_um$", r"\1.\2", d["path"])
                         for d in pc.get("items") or [] if d["class"] == "start_stage"})
            argv = exe + ["start", cur, nxt, rep, "--types", tn, "--branches", ",".join(br)]
        elif cls == "station":
            if not station_ops:
                raise ValueError("a covered station is pending: give --station-ops OPS.json (station_move ops: where each "
                                 "covered station goes)")
            argv = exe + [cur, nxt, "--ops", str(station_ops), "--receipt", rep]
        else:                                          # station_end: endpoint ops, derived here unless the caller gave one
            ops_path = Path(work) / f"{stem}.{k}_{cls}.ops.json"
            if ops_path.exists() or Path(nxt).exists():          # #636 review: never clobber, checked BEFORE anything is written
                raise ValueError(f"{ops_path if ops_path.exists() else nxt} exists (never clobbers)")
            ops = endpoint_ops(json.loads(Path(plan).read_text()), pc, station_ops)
            ops_path.write_text(json.dumps(ops, indent=1) + "\n")
            argv = exe + [cur, nxt, "--ops", str(ops_path), "--receipt", rep]
        steps.append((cls, argv, nxt))
        cur = nxt
    return steps


def _end_of(path):
    m = re.match(r"^internal_stations\[(\d+)\]\.(from_um|to_um)$", path)
    return (int(m[1]), m[2]) if m else None


def endpoint_target(t, xy, halo, edge=ENDPOINT_EDGE_UM):
    """the re-derived site of a covered station endpoint: the nearest point, stepped from xy along +x / -x / +y / -y in whole
    placement sites (its own site phase), outside EVERY hard core of the type grown by halo and inside the outline less edge;
    None when no direction has one"""
    W, H = (float(v) for v in t["outline_um"])
    boxes = [(a - halo, b - halo, c + halo, d + halo) for a, b, c, d in (HC.rect(h) for h in t.get("hard_cores") or [])]
    best = None
    for ax, sg in ((0, 1), (0, -1), (1, 1), (1, -1)):
        q, step = [float(xy[0]), float(xy[1])], (HC.SITE_X, HC.SITE_Y)[ax]
        for _ in range(1000):
            hit = next((b for b in boxes if HC.inside(q, b, 0.0)), None)
            if hit is None:
                break
            lim = hit[2 + ax] if sg > 0 else hit[ax]          # past the box edge on this axis, in whole sites from xy
            n = math.floor(abs(lim - float(xy[ax])) / step + 1e-9) + 1
            q[ax] = round(float(xy[ax]) + sg * n * step, 4)
        else:
            continue
        if not (edge <= q[0] <= W - edge and edge <= q[1] <= H - edge) or any(HC.inside(q, b, 0.0) for b in boxes):
            continue
        d = abs(q[0] - float(xy[0])) + abs(q[1] - float(xy[1]))
        if best is None or d < best[0] - 1e-9:
            best = (d, q)
    return best[1] if best else None


def endpoint_owners(pc, xy):
    """#636 review B1: the moved cores whose OLD footprint, grown by the record's halo, holds the endpoint -- an endpoint ON a
    core's face (or within the halo outside it) is that core's own launch / capture point and must ride with it.  (Strictly
    inside the old footprint it already rode in the move tool and is not pending.)"""
    halo = float(pc.get("halo_um") or 0.0)
    return [m for m in pc.get("moves") or [] if HC.inside(xy, tuple(m["old_rect_um"]), halo)]


def _ride(xy, m):
    return [round(float(xy[0]) + float(m["offset_um"][0]), 4), round(float(xy[1]) + float(m["offset_um"][1]), 4)]


def _same_xy(a, b, tol=1e-3):
    return isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)) and abs(a[0] - b[0]) <= tol and abs(a[1] - b[1]) <= tol


def endpoint_judge(t, k, end, q, halo, owner=None, max_hop=ENDPOINT_MAX_HOP_UM, edge=ENDPOINT_EDGE_UM):
    """the site rules for an endpoint at q (a derived target, a caller's op, or the resolved plan's value): inside the outline
    less edge; outside every hard core grown by halo -- except the new footprint of the core it rode with (owner); hop to the
    adjacent register (from_um -> regs[0], regs[-1] -> to_um, no registers: the other endpoint) <= max_hop.  -> [problem]"""
    W, H = (float(v) for v in t["outline_um"])
    path = f"internal_stations[{k}].{end}"
    out = []
    if not (edge - 1e-9 <= q[0] <= W - edge + 1e-9 and edge - 1e-9 <= q[1] <= H - edge + 1e-9):
        out.append(f"ENDPOINTS {path} = {list(q)} is outside the outline less {edge:g} um")
    for h in t.get("hard_cores") or []:
        if h["inst"] != owner and HC.inside(q, HC.rect(h), halo):
            out.append(f"ENDPOINTS {path} = {list(q)} lies inside hard core {h['inst']} (+{halo} um halo)")
            break
    ist = t.get("internal_stations") or []
    e = ist[k] if 0 <= k < len(ist) and isinstance(ist[k], dict) else {}
    regs = e.get("regs_um") or []
    nb = (regs[0] if regs else e.get("to_um")) if end == "from_um" else (regs[-1] if regs else e.get("from_um"))
    if isinstance(nb, list) and len(nb) == 2 and HC.manhattan(q, nb) > max_hop + 1e-6:
        out.append(f"ENDPOINTS {path} = {list(q)}: hop to its adjacent register {nb} is {HC.manhattan(q, nb):.1f} um (> {max_hop:g})")
    return out


def endpoint_ops(raw, pc, station_ops=None):
    """station_move endpoint ops for every pending station_end item (#636 review B1):
    - on the face of ONE moved core (endpoint_owners): it RIDES with that core (same offset); a caller's op elsewhere refuses;
    - on the faces of SEVERAL moved cores: the caller's op is required and must be the riding position of one of them;
    - otherwise (a soft relay-site / bin endpoint, P16 kv3_pv_v3 stations 27 / 28): the caller's op when --station-ops has one,
      judged by endpoint_judge, else endpoint_target, the nearest legal site.
    ValueError on any refusal."""
    tn = pc["type"]
    t = raw["partition_types"][tn]
    halo = float(pc.get("halo_um") or 0.0)
    given = {}
    if station_ops:
        for o in json.loads(Path(station_ops).read_text()):
            if o.get("op") == "endpoint" and o.get("type") == tn:
                given[(int(o["station"]), o["end"])] = o
    out = []
    for d in pc.get("items") or []:
        if d["class"] != "station_end":
            continue
        k, end = _end_of(d["path"])
        mine = given.get((k, end))
        owners = endpoint_owners(pc, d["xy_um"])
        rides = {m["inst"]: _ride(d["xy_um"], m) for m in owners}
        if len(owners) == 1:
            (inst, q), = rides.items()
            if mine is not None and not _same_xy(list(map(float, mine["to"])), q):
                raise ValueError(f"{tn} {d['path']}: on the face of moved core {inst}, it rides to {q}; the caller's op to "
                                 f"{mine['to']} is refused")
        elif owners:
            hit = [i for i, q in rides.items() if mine is not None and _same_xy(list(map(float, mine["to"])), q)]
            if not hit:
                raise ValueError(f"{tn} {d['path']}: on the faces of moved cores {sorted(rides)}; give an endpoint op to the riding "
                                 f"position of one of them: {rides}")
            inst, q = hit[0], rides[hit[0]]
        elif mine is not None:
            inst, q = None, [float(v) for v in mine["to"]]
        else:
            inst, q = None, endpoint_target(t, d["xy_um"], halo)
            if q is None:
                raise ValueError(f"{tn} {d['path']} ({d.get('name')}): no legal endpoint site outside every hard core + halo "
                                 f"inside the outline; give an endpoint op in --station-ops")
        bad = endpoint_judge(t, k, end, q, halo, owner=inst)
        if bad:
            raise ValueError(f"{tn} {d['path']}: the {'riding' if inst else ('caller' if mine is not None else 'derived')} "
                             f"site is not legal: {'; '.join(bad)}")
        out.append({"op": "endpoint", "type": tn, "station": k, "end": end, "to": q, "conn": d.get("name") or None})
    return out


def endpoint_problems(clean, pc, before=None):
    """ENDPOINTS (PR (b) 12-22, #636 review): every pending station endpoint, at its path in the resolved plan,
    - on the face of a moved core (endpoint_owners): must sit at its riding position (endpoint + that core's offset); an endpoint
      of a moved core's face that did not ride refuses;
    - passes endpoint_judge (outline less margin, outside every core + halo but its owner's new footprint, hop <= 405).
    And every endpoint that is NOT pending keeps its BEFORE value, or rode in the move tool (strictly inside a moved core's old
    footprint, shifted by its offset): a caller's op cannot move it.  A missing pending endpoint is ITEMS' refusal."""
    tn = pc["type"]
    t = clean["partition_types"][tn]
    halo = float(pc.get("halo_um") or 0.0)
    ist = t.get("internal_stations") or []
    out, pending = [], set()
    for d in pc.get("items") or []:
        if d["class"] != "station_end":
            continue
        k, end = _end_of(d["path"])
        pending.add((k, end))
        q = ist[k].get(end) if 0 <= k < len(ist) and isinstance(ist[k], dict) else None
        if not isinstance(q, list) or len(q) != 2:
            continue
        owners = endpoint_owners(pc, d["xy_um"])
        inst = None
        if owners:
            hit = [m["inst"] for m in owners if _same_xy(q, _ride(d["xy_um"], m))]
            if not hit:
                out.append(f"ENDPOINTS {d['path']} = {q}: on the face of moved core {owners[0]['inst']} (within the {halo} um halo of "
                           f"its old footprint) and did not ride with it to {_ride(d['xy_um'], owners[0])}")
                continue
            inst = hit[0]
        out += endpoint_judge(t, k, end, q, halo, owner=inst)
    s0 = ((((before or {}).get("partition_types") or {}).get(tn) or {}).get("internal_stations") or []) if before else []
    for k, (a, b) in enumerate(zip(s0, ist)):
        for end in ("from_um", "to_um"):
            if (k, end) in pending or not isinstance(a, dict) or not isinstance(b, dict):
                continue
            p0, p1 = a.get(end), b.get(end)
            if p0 == p1 or not (isinstance(p0, list) and isinstance(p1, list)):
                continue
            if any(HC.inside(p0, tuple(m["old_rect_um"]), 0.0) and _same_xy(p1, _ride(p0, m)) for m in pc.get("moves") or []):
                continue
            out.append(f"ENDPOINTS internal_stations[{k}].{end} is not pending and changed {p0} -> {p1}")
    return out


def run_chain(steps, runner=subprocess.run, env=None):
    """-> (last plan path or None, [step records]); stops at the first step with rc != 0 or no output plan"""
    recs, last = [], None
    for cls, argv, nxt in steps:
        r = runner(argv, capture_output=True, text=True, env=env)
        rec = {"class": cls, "argv": [str(x) for x in argv], "rc": r.returncode, "out": nxt,
               "stdout_tail": (r.stdout or "")[-600:], "stderr_tail": (r.stderr or "")[-600:]}
        if "--ops" in argv and Path(argv[argv.index("--ops") + 1]).is_file():     # the ops the step ran, receipted
            rec["ops_sha256"] = sha256_file(argv[argv.index("--ops") + 1])
        if r.returncode == 0 and Path(nxt).is_file():
            rec["out_sha256"] = sha256_file(nxt)
            recs.append(rec)
            last = nxt
            continue
        recs.append(rec)
        return None, recs
    return last, recs


def _load(p):
    return json.loads(Path(p).read_text())


def resolve(plan_path, before_path, out, chain=(), inv=invariants, receipt_path=None, dn=derivedname_problems, tree=None,
            sidecar=None, bounds=None, bounds_reason=None):
    """verify plan_path against before_path and the move receipt; on a pass write OUT (pending_covered removed) and its
    receipt.  -> rc.  Bounds looser than the constants need a bounds_reason (else rc 2), print BOUNDS LOOSENED and are
    receipted (loosened true); plan_gate_pre FAILs PENDING-COVERED-LOOSENED on such an OUT unless COORD lists its sha256 in
    the hub allow file (then WARN naming the COORD ref)."""
    bad = bounds_problems(bounds)
    if bad:
        print(f"COVERED-PENDING-RESOLVE REFUSED: {'; '.join(bad)}", file=sys.stderr)
        return 2
    loose = loosened(bounds)
    if loose and not (bounds_reason or "").strip():
        print(f"COVERED-PENDING-RESOLVE REFUSED: bounds looser than the COORD 12-22 constants ({'; '.join(loose)}) need "
              f"--bounds-reason \"<text>\"", file=sys.stderr)
        return 2
    if loose:
        msg = f"BOUNDS LOOSENED: {'; '.join(loose)} -- reason: {bounds_reason.strip()}"
        print(msg)
        print(msg, file=sys.stderr)
    raw, before = _load(plan_path), _load(before_path)
    acc = list((bounds or {}).get("accept_rebind") or [])
    if acc:                         # #689 review: "each needs a tap_remap record" is enforced, not just said
        tn_ = (raw.get("pending_covered") or {}).get("type")
        have = ((raw.get("tap_remap") or {}).get(tn_) or {}) if tn_ else {}
        miss = [n for n in acc if not (isinstance(have.get(n), dict) and isinstance(have[n].get("to"), str) and isinstance(have[n].get("from_um"), list))]
        if miss:
            print(f"COVERED-PENDING-RESOLVE REFUSED: --accept-rebind {','.join(miss)} has no tap_remap record "
                  f"(plan tap_remap[{tn_}][<tap>] = {{to, from_um}}) in the plan being resolved: nothing written", file=sys.stderr)
            return 2
    try:
        receipt = _load(receipt_path) if receipt_path else None
    except (OSError, ValueError) as e:
        print(f"COVERED-PENDING-RESOLVE REFUSED: cannot read --receipt: {e}", file=sys.stderr)
        return 2
    probs, rep = verify(before, before_path, raw, plan_path, before_sha=sha256_file(before_path), inv=inv, receipt=receipt,
                        chain=chain, dn=dn, tree=tree, sidecar=sidecar, bounds=bounds)
    for x in probs:
        print(f"   {x}", file=sys.stderr)
    if probs:
        print(f"COVERED-PENDING-RESOLVE REFUSED: {len(probs)} problem(s); pending_covered kept, nothing written", file=sys.stderr)
        return 1
    if out is None:
        print(f"COVERED-PENDING-RESOLVE VERIFY OK type={rep['type']} items={len(rep['items'])} (no --out: nothing written)")
        return 0
    pc = raw.pop("pending_covered")
    if loose:
        # #614 review F3: the mark travels WITH the plan (a copy without its receipt still carries it); plan_gate_pre FAILs
        # PENDING-COVERED-LOOSENED on it unless COORD lists the plan sha in the allow file
        raw["covered_resolve_loosened"] = {"pending_id": pc["id"], "type": pc["type"], "loosened": loose,
                                           "bounds": dict(BOUNDS, **(bounds or {})), "reason": bounds_reason.strip()}
    Path(out).write_text(json.dumps(raw, indent=1) + "\n")
    receipt = {"schema": SCHEMA, "tool": "covered_pending_resolve.py", "utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
               "pending_id": pc["id"], "pending_record": pc, "move_receipt": str(Path(receipt_path).resolve()),
               "move_receipt_sha256": sha256_file(receipt_path), "before": str(Path(before_path).resolve()),
               "before_sha256": sha256_file(before_path), "plan": str(Path(plan_path).resolve()),
               "plan_sha256": sha256_file(plan_path), "out": str(Path(out).resolve()), "out_sha256": sha256_file(out),
               "chain": list(chain), "bounds": dict(BOUNDS, **(bounds or {})), "loosened": bool(loose),
               "loosened_what": loose, "bounds_reason": (bounds_reason or "").strip() or None, "report": rep}
    Path(str(out) + ".resolve.json").write_text(json.dumps(receipt, indent=1) + "\n")
    dd = rep["invariants"]["diff"]
    print(f"COVERED-PENDING-RESOLVE OK type={rep['type']} items={len(rep['items'])} id={pc['id'][:12]} out={out} "
          f"out_sha256={receipt['out_sha256'][:12]} relays {rep['invariants']['before']['relays']} -> "
          f"{rep['invariants']['after']['relays']} (+{dd['relays_added_n']} -{dd['relays_removed_n']} re-sited "
          f"{dd['relays_resited_n']}, all in report.invariants.diff.relays_changed)")
    return 0


def main(argv=None, runner=subprocess.run, inv=invariants, dn=derivedname_problems):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("run", "verify"))
    ap.add_argument("plan")
    ap.add_argument("--before", required=True)
    ap.add_argument("--receipt", required=True, help="the --defer-covered move receipt (apply_hard_core_move_override OUT.receipt.json)")
    ap.add_argument("--sidecar", help="DERIVEDNAME: the landing sidecar plan_gate_pre passes (judges RESETCHAIN too)")
    ap.add_argument("--relay-count-min-frac", type=float, default=RELAY_COUNT_MIN_FRAC,
                    help=f"RELAYS: least relay count as a fraction of BEFORE's (default {RELAY_COUNT_MIN_FRAC}, COORD 12-22)")
    ap.add_argument("--relay-count-max-frac", type=float, default=RELAY_COUNT_MAX_FRAC,
                    help=f"RELAYS: largest relay count as a fraction of BEFORE's (default {RELAY_COUNT_MAX_FRAC}, COORD 12-22)")
    ap.add_argument("--depth-may-grow", action="store_true", default=DEPTH_MAY_GROW,
                    help=f"DEPTH: allow a reset-tree depth above BEFORE's (default {DEPTH_MAY_GROW}, COORD 12-22)")
    ap.add_argument("--accept-rebind", default="", help="comma list of tap names whose DATA sinks may re-bind (loosening: needs --bounds-reason, receipted)")
    ap.add_argument("--bounds-reason", help="required when an override is looser than the constants (receipted, loosened true)")
    ap.add_argument("--out")
    ap.add_argument("--station-ops", help="run: station_move ops for the pending stations")
    ap.add_argument("--work", help="run: folder of the intermediate plans (default PLAN's folder: plan-relative inputs resolve "
                                   "as for PLAN); names OUT-name.<k>_<class>.json")
    ap.add_argument("--tree", help="repository tree plan-relative inputs resolve under (exported as $OT_REPO_ROOT)")
    a = ap.parse_args(argv)
    if a.cmd == "run" and not a.out:
        ap.error("run needs --out")
    if a.out and Path(a.out).exists():
        print(f"COVERED-PENDING-RESOLVE REFUSED: {a.out} exists (never clobbers)", file=sys.stderr)
        return 2
    if a.tree:
        os.environ["OT_REPO_ROOT"] = str(Path(a.tree).resolve())
    try:
        raw = _load(a.plan)
        _load(a.before)
    except (OSError, ValueError) as e:
        print(f"COVERED-PENDING-RESOLVE REFUSED: cannot read input: {e}", file=sys.stderr)
        return 2
    kw = dict(inv=inv, receipt_path=a.receipt, dn=dn, tree=a.tree, sidecar=a.sidecar,
              bounds={"relay_count_min_frac": a.relay_count_min_frac, "relay_count_max_frac": a.relay_count_max_frac,
                      "depth_may_grow": a.depth_may_grow,
                      "accept_rebind": [n for n in a.accept_rebind.split(",") if n]}, bounds_reason=a.bounds_reason)
    if bounds_problems(kw["bounds"]) or (loosened(kw["bounds"]) and not (a.bounds_reason or "").strip()):   # refuse before a chain runs
        return resolve(a.plan, a.before, None, **kw)
    if a.cmd == "verify":
        return resolve(a.plan, a.before, a.out, **kw)
    pc = raw.get("pending_covered")
    if not isinstance(pc, dict):
        print("COVERED-PENDING-RESOLVE REFUSED: the plan carries no pending_covered record", file=sys.stderr)
        return 1
    work = Path(a.work) if a.work else Path(a.plan).resolve().parent
    work.mkdir(parents=True, exist_ok=True)
    try:
        steps = chain_steps(pc, a.plan, a.before, work, a.station_ops, stem=Path(a.out).name)
        clash = [n for _c, _a, n in steps if Path(n).exists()]
        if clash:
            raise ValueError(f"intermediate plan {clash[0]} exists (never clobbers)")
    except ValueError as e:
        print(f"COVERED-PENDING-RESOLVE REFUSED: {e}", file=sys.stderr)
        return 1
    last, recs = run_chain(steps, runner=runner)
    for r in recs:
        print(f"CHAIN {r['class']}: rc {r['rc']} -> {r['out']}")
    if steps and last is None:
        print(f"COVERED-PENDING-RESOLVE REFUSED: chain step {recs[-1]['class']} failed (rc {recs[-1]['rc']}):\n"
              f"{recs[-1]['stderr_tail']}", file=sys.stderr)
        return 1
    return resolve(last or a.plan, a.before, a.out, chain=recs, **kw)


if __name__ == "__main__":
    sys.exit(main())
