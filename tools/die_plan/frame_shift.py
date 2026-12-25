"""FRAME-SHIFT (KV-DIEPLAN 12-04): a row that widens a partition type and moves its contents east inside the type frame (the KV hgi
landing strips) declares the shift in the plan:  plan["frame_shift_um"] = {type: [dx, dw]}  (contents move +dx in x, the outline
grows by dw).  NORMALIZE compares taps, relays, anchors and station sites against the BASE; a rigid in-type move of 100+ um then
reads as a tap move (retap / landing_remap / reset_anchor tolerance; KV-DIEPLAN gate3: 'nearest free tap is 207.7 um > tol 200').
shifted_base() returns the BASE seen in the shifted frame, so only real changes are compared.  The declaration lives in the plan: a
later row whose base already carries it shifts by the difference only (idempotent); a plan without it is unchanged (identity).

    shift_type(t, dx, dw)       in place: every coordinate-bearing record of one partition type, N/S bus and ft windows, outline
    shifted_base(braw, raw)     braw itself when no type's declaration differs, else a deep copy with those types shifted

RING-WINDOW (KV-PV-REBUILD 12-16, 213 bad landing bands over 64 types in the KV plan of record).  A clock-landing ring's band and
its recorded entry pin are not free coordinates: they are MEASURED FROM the type-local face window of the bus the ring lands, and
the contract's reach rule (cland_band_fit REACH = 405 - 2.16) is the hop from that window's centre to the band's far corner.  So a
ring takes ONE rigid displacement -- the displacement of its window -- and never the piecewise map of its own x:

  * An N/S face window is rigid.  Its width is the bus's bit count times the face pin pitch and it is a seam contract with the
    abutting partition, so a cut never stretches it: it moves by the map taken on its LOW edge and keeps its width, exactly as the
    die map does for plan["ports"] (rows_kv_xgrow: `[g(lo), g(lo) + (hi - lo)]`, with a width change a named violation).  A window
    that STRADDLES a cut therefore MOVES WITH THE CUT as one rigid span -- displacement 0 when its low edge is west of the cut --
    and the ring's band and pin move by that same 0.  Measured on the plan of record: kv3_pv_v4n i_vport_W_N_vo_d2, window
    518.7296-568.1856 on face S, straddles the cut at 540 and is unchanged across the row, while the band (630.72..719.28) and the
    pin (543.4576, the window's own centre) were each thrown +1080 by their own x -- a 543-bit bus left with no register for
    ~1,070 um along the die edge, with GRT overflow 23,209 (H 15,478 / V 7,731: 66.7 % horizontal, re-measured by KV-PV-REBUILD
    from the kit rather than quoted) and its worst hotspot on the south edge inside the displaced ring child's own footprint.
  * The other case, stretching a straddling span by mapping its two edges apart, is REFUSED, never silently picked: it would
    re-pitch a seam the abutting partition does not re-pitch.  A ring with no face window lands from a contract pin instead (the
    monitor rings, entry cland_dn_ready_<i>: cland_band_fit.pin_xy's own fallback, and a point has no straddle); with neither it
    keeps the per-x map only while that map is already one rigid translation over all of its records, and where the records
    straddle a cut shift_type raises.  Measured: kv3_hub_C monitor_3, an 8.64 x 25.92 um body at x 539.352-547.992 across the cut
    at 540, which the per-corner map blew out to 1,088.64 um wide.

A rigid ring translation leaves the recorded max_pin_to_band_hop_um correct by construction, which the per-x map did not.
"""
import copy
import re

KEY = "frame_shift_um"
SKIP_TOP = ("outline_um", "buses", "note", "module", "hard", "face_budget_g2", "face_pins_per_um")

NO_SHIFT_KEYS = {"outline_um", "track_offset_um", "bit_site_cell_um", "span_um", "tap_edge_y_um", "pitch_um", "size_um", "pad_um"}
POINT_KEYS = {"xy", "xy_um", "pin_xy_um", "tap_um", "pin_um", "origin_um", "from_um", "to_um", "leaf_um", "site_um", "collector_root_xy",
              "native_entry_reference_um", "root", "start_in", "root_um", "relay_um_xy"}
RECT_KEYS = {"rect_um", "origin_rect_um", "reseated_from_um", "resized_from_um", "resited_from_um", "die_islands_um", "keepouts_um",
             "stack_um", "keepout_um"}
POINTLIST_KEYS = {"regs_um", "sink_sites_um", "local_taps_um", "sites_um", "reset_sites_um", "start_sites_um", "polyline_um", "outs"}

# RING-WINDOW: the records of one landing ring, moved as one rigid span by the displacement of its window (never by their own x).
# Points and rects already in POINT_KEYS / RECT_KEYS, plus rects_um: a multi-rect band IS its rects (cland_band_fit, the reach
# census and rows_kv_pvbands all measure `rects_um or [rect_um]`), so leaving them behind would split the band in two.  Band keys
# that frame_shift has never moved (ff_rect_um, freg_rect_um, old_rect_um, old_ff_rect_um, halo_repaired_from_um,
# repaired_from_um, reset_sites_avoided_um, status_pins_xy_um) are left exactly as before: that is a separate omission.
RING_POINT_KEYS = {"xy_um", "pin_xy_um"}
RING_RECT_KEYS = {"rect_um", "resized_from_um", "resited_from_um", "reseated_from_um", "origin_rect_um"}
RING_RECTLIST_KEYS = {"rects_um"}
RING_SUB_KEYS = {"band"}


def isnum(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def numlist(v, n=None):
    return isinstance(v, list) and v and all(isnum(x) for x in v) and (n is None or len(v) in n)


def r6(v):
    return round(v, 6)


def exact6(v):
    """plain 6-digit round.  rows_kv_xgrow monkey-patches the module's r6 into a per-cut threshold map, so the RING-WINDOW
    arithmetic (which must stay a true rigid translation) rounds through this one instead."""
    return round(v, 6)


def _mv(x, dx):
    """x moved by dx: a number (uniform shift) or a callable (piecewise-x map, CUTS form)"""
    return dx(x) if callable(dx) else x + dx


def decl_cuts(v):
    """[[x_cut, gap_um], ...] of a frame_shift_um declaration [dx, dw] or [dx, dw, cuts] (positions in the frame AFTER dx), sorted"""
    return sorted([float(c), float(g)] for c, g in (v[2] if len(v) > 2 and v[2] else []))


def cut_fn(cuts):
    """piecewise map y -> y + sum(gap of every cut with x_cut <= y): gaps open at full-height x cut lines inside a type"""
    cs = [(float(c), float(g)) for c, g in cuts]
    return lambda y: r6(y + sum(g for c, g in cs if c <= y + 1e-9))


def point_fn(v):
    """x of the BASE frame -> x of the declared frame for interior points: cut_fn(cuts)(x + dx)  (x + dx without cuts)"""
    f = cut_fn(decl_cuts(v))
    return lambda x: f(x + float(v[0]))


def xshift(o, dx, key=None, depth=0, stat=None):
    """translate type-frame x by dx in every coordinate-bearing record (known key names); counts what moved in stat"""
    if depth > 16 or not dx:
        return
    st = stat if stat is not None else {}
    if isinstance(o, dict):
        for k, v in o.items():
            if k in NO_SHIFT_KEYS:
                continue
            if k == "relay_sites" and isinstance(v, dict):
                for kk, p in v.items():
                    if numlist(p, (2,)):
                        v[kk] = [r6(_mv(p[0], dx)), p[1]]
                        st["relay_sites"] = st.get("relay_sites", 0) + 1
                continue
            if k == "consumer_sites_um" and isinstance(v, list):
                for row in v:
                    if isinstance(row, list) and len(row) == 3 and isnum(row[1]):
                        row[1] = r6(_mv(row[1], dx))
                        st[k] = st.get(k, 0) + 1
                continue
            if k == "bit_sites_um" and isinstance(v, list):
                for stn in v:
                    for q in stn:
                        q[0] = r6(_mv(q[0], dx))
                        st[k] = st.get(k, 0) + 1
                continue
            if k == "reach_fix_sinks" and isinstance(v, list):
                for q in v:
                    if numlist(q, (3,)):
                        q[0] = r6(_mv(q[0], dx))
                        st[k] = st.get(k, 0) + 1
                continue
            if numlist(v, (2,)) and k in POINT_KEYS:
                o[k] = [r6(_mv(v[0], dx)), v[1]]
                st[k] = st.get(k, 0) + 1
            elif numlist(v, (4,)) and k in RECT_KEYS:
                o[k] = [r6(_mv(v[0], dx)), v[1], r6(_mv(v[2], dx)), v[3]]
                st[k] = st.get(k, 0) + 1
            elif isinstance(v, list) and k in RECT_KEYS | POINTLIST_KEYS | POINT_KEYS and v and all(isinstance(q, list) and q for q in v):
                for q in v:
                    if numlist(q, (2,)) and k not in RECT_KEYS:
                        q[0] = r6(_mv(q[0], dx))
                        if len(q) > 2:
                            pass
                    elif numlist(q, (4,)):
                        q[0], q[2] = r6(_mv(q[0], dx)), r6(_mv(q[2], dx))
                    elif isinstance(q, list) and len(q) >= 2 and isnum(q[0]) and isnum(q[1]):    # [x, y, extra...]
                        q[0] = r6(_mv(q[0], dx))
                    elif isinstance(q, list):
                        xshift({k: [q]}, dx, None, depth + 1, st)
                st[k] = st.get(k, 0) + len(v)
            else:
                xshift(v, dx, k, depth + 1, st)
    elif isinstance(o, list):
        for v in o:
            xshift(v, dx, key, depth + 1, st)


def rigid_window(win, mv):
    """an N/S face window under the point map mv: anchored on its LOW edge, width kept (RING-WINDOW).  Never stretched."""
    lo = mv(win[0])
    return [lo, exact6(lo + (win[1] - win[0]))]


def window_anchor(geom, w0):
    """the type-frame x a ring is measured from (clock_landing_plan._bus_xy): the window's low edge on an N/S face, the face
    itself on an E/W one (an E/W window is a y range; w0 is the outline width the map reads)."""
    if geom.get("face") in ("N", "S"):
        win = geom.get("window_um")
        return float(win[0]) if numlist(win, (2,)) else None
    if geom.get("face") == "W":
        return 0.0
    if geom.get("face") == "E":
        return float(w0)
    return None


def _ring_walk(o, fn, depth=0):
    """apply fn to every type-frame x of one ring record (a landing_contract band or collector_local_sources entry)"""
    if depth > 4 or not isinstance(o, dict):
        return
    for k, v in o.items():
        if k in RING_POINT_KEYS and numlist(v, (2,)):
            v[0] = fn(v[0])
        elif k in RING_RECT_KEYS and numlist(v, (4,)):
            v[0], v[2] = fn(v[0]), fn(v[2])
        elif k in RING_RECTLIST_KEYS and isinstance(v, list):
            for q in v:
                if numlist(q, (4,)):
                    q[0], q[2] = fn(q[0]), fn(q[2])
        elif k in RING_SUB_KEYS:
            _ring_walk(v, fn, depth + 1)


def _ring_hold(t):
    """take the ring records out of the type so the per-x map never sees them, and snapshot the contract pins while they are
    still in the INPUT frame (the walker moves them before the rings go back, and under two cuts a pin read afterwards reports
    the wrong displacement) -> (landing_contract, {key: records}, pins, key order) or (None, None, None, None).
    The key order is carried so _ring_release can put the contract back exactly as it found it: popping and re-appending moves
    bands and collector_local_sources to the end, which rewrites the JSON of every shifted contract for no reason."""
    lc = ((t.get("clock") or {}).get("landing_contract")) or {}
    held, order = {}, list(lc.keys())
    if isinstance(lc.get("bands"), dict):
        held["bands"] = lc.pop("bands")
    if isinstance(lc.get("collector_local_sources"), list):
        held["collector_local_sources"] = lc.pop("collector_local_sources")
    if not held:
        return None, None, None, None
    pins = [dict(p, xy_um=list(p["xy_um"])) for p in (lc.get("pins") or [])
            if isinstance(p, dict) and numlist(p.get("xy_um"), (2,))]
    return lc, held, pins, order


def _ring_pin_anchor(bus, pins):
    """a ring with no face window lands from a contract pin instead: the monitor rings, whose entry is cland_dn_ready_<i>
    (cland_band_fit.pin_xy's own fallback).  A pin is a single point, so its displacement is never in doubt."""
    m = re.match(r"monitor_(\d+)$", bus)
    names = {bus} | ({f"cland_dn_ready_{m.group(1)}"} if m else set())
    for p in pins or []:
        if isinstance(p, dict) and p.get("name") in names and numlist(p.get("xy_um"), (2,)):
            return float(p["xy_um"][0])
    return None


def _ring_dx(bus, recs, mv, windows, w0, tname, pins=None):
    """the one rigid displacement the ring takes: that of the window it lands from, else that of its contract pin, else the per-x
    map when that map is already a single translation over all of the ring's records.  Anything else is a stretch and is refused."""
    g = (windows or {}).get(bus)
    if g:
        a = window_anchor(g, w0)
        if a is not None:
            return exact6(mv(a) - a), "window"
    a = _ring_pin_anchor(bus, pins)
    if a is not None:
        return exact6(mv(a) - a), "pin"
    xs = set()
    for rec in recs:
        _ring_walk(rec, lambda x: xs.add(float(x)) or x)
    ds = {exact6(mv(x) - x) for x in xs}
    if len(ds) == 1:
        return ds.pop(), "uniform"
    if not ds:
        return 0.0, "empty"
    raise ValueError(
        f"frame_shift_um.{tname or '?'}: landing ring {bus} has neither a resolvable face window nor a contract pin, and its "
        f"records straddle a cut (displacements {sorted(ds)} over x {sorted(xs)}); refusing to stretch the band -- pass windows= "
        f"(frame_shift.bus_windows) or keep the cut clear of the window (RING-WINDOW)")


def _ring_release(lc, held, pins, mv, windows, w0, st, tname, order=None):
    """put the ring records back in their original key positions, each ring translated rigidly by its window's displacement"""
    rings = {}
    for bn, b in (held.get("bands") or {}).items():
        rings.setdefault(bn, []).append(b)
    for q in held.get("collector_local_sources") or []:
        if isinstance(q, dict) and q.get("name"):
            rings.setdefault(q["name"], []).append(q)
    for bn in sorted(rings):
        d, how = _ring_dx(bn, rings[bn], mv, windows, w0, tname, pins)
        if d:
            for rec in rings[bn]:
                _ring_walk(rec, lambda x, d=d: exact6(x + d))
        st["ring_from_" + how] = st.get("ring_from_" + how, 0) + 1
    lc.update(held)
    if order:                                   # restore the contract's own key order, byte-for-byte as it came in
        rest = [k for k in lc if k not in order]
        for k in list(order) + rest:
            if k in lc:
                lc[k] = lc.pop(k)
    st["rings_moved"] = st.get("rings_moved", 0) + len(rings)


def shift_type(t, dx, dw, stat=None, cuts=None, windows=None, tname=None):
    """move the contents of partition type t by dx um east in its frame and grow its outline by dw (in place).
    cuts [[x_cut, gap]] (CUTS form): dw includes sum(gap); after the uniform part every record moves through cut_fn(cuts).
    windows {bus: {face, window_um}} (frame_shift.bus_windows): the type-local face geometry every landing ring is measured
    from -- its band and recorded entry pin take that window's rigid displacement, not the map of their own x (RING-WINDOW)."""
    cuts = [list(c) for c in (cuts or [])]
    w0 = float(t["outline_um"][0])
    lc, held, pins, order = _ring_hold(t)          # the recursive uniform call below then sees no ring record either
    if cuts:
        gap = sum(float(g) for _, g in cuts)
        st = shift_type(t, dx, dw - gap, stat)
        f = cut_fn(cuts)
        for k in list(t):
            if k not in SKIP_TOP:
                box = {k: t[k]}
                xshift(box, f, None, 0, st)
                t[k] = box[k]
        for sl in t.get("ft_slots") or []:
            for fk, wk in (("in_face", "in_window_um"), ("out_face", "out_window_um")):
                if wk in sl and sl.get(fk) in ("N", "S"):
                    sl[wk] = rigid_window(sl[wk], f)
        for b in t.get("buses", []):
            if "window_um" in b and b.get("face") in ("N", "S"):
                b["window_um"] = rigid_window(b["window_um"], f)
        t["outline_um"] = [r6(t["outline_um"][0] + gap), t["outline_um"][1]]
        if held:
            _ring_release(lc, held, pins, lambda x: f(x + float(dx)), windows, w0, st, tname, order)
        return st
    w, h = t["outline_um"]
    st = stat if stat is not None else {}
    for k in list(t):
        if k not in SKIP_TOP:
            box = {k: t[k]}                        # the key rules apply to a top-level key too (relay_sites): wrap, then take back
            xshift(box, dx, None, 0, st)
            t[k] = box[k]
    for sl in t.get("ft_slots") or []:
        for fk, wk in (("in_face", "in_window_um"), ("out_face", "out_window_um")):
            if wk in sl and sl.get(fk) in ("N", "S"):
                sl[wk] = rigid_window(sl[wk], lambda x: r6(_mv(x, dx)))
    for b in t.get("buses", []):
        if "window_um" in b and b.get("face") in ("N", "S"):
            b["window_um"] = rigid_window(b["window_um"], lambda x: r6(_mv(x, dx)))
    t["outline_um"] = [r6(w + dw), h]
    if held:
        _ring_release(lc, held, pins, lambda x: r6(_mv(x, dx)), windows, w0, st, tname, order)
    return st


DIE_PART = "@die"
OPP = {"N": "S", "S": "N", "E": "W", "W": "E"}


def type_face(p, die_face):
    """die-frame face of a placed partition -> face in its type frame (schema.Plan.type_face, an involution)"""
    o = p.get("orient") or "R0"
    if o in ("MX", "R180") and die_face in "NS":
        return OPP[die_face]
    if o in ("MY", "R180") and die_face in "EW":
        return OPP[die_face]
    return die_face


def to_type(p, wh, pt):
    """die-frame point -> type frame (schema.Plan.to_type; any other orient raises, and the caller skips that endpoint)"""
    w, h = wh
    x, y = pt[0] - p["origin_um"][0], pt[1] - p["origin_um"][1]
    return {"R0": (x, y), "MX": (x, h - y), "MY": (w - x, y), "R180": (w - x, h - y)}[p.get("orient") or "R0"]


def bus_windows(raw):
    """{type: {bus: {"face": f, "window_um": [lo, hi]}}}: the type-local face geometry every landing ring is measured from,
    resolved the way clock_landing_plan._bus_geom does -- the in-memory helper key _cland_geom, then buses[] / ft_slots[] that
    carry their own window, then the DIE PORT window mapped back into the type frame (the KV form, where buses[] carries only
    dir/kind/name/width and the geometry lives on the port; mirrored/rotated replicas are mapped through the orient).
    A bus whose replicas disagree is LEFT OUT, not guessed: the RING-WINDOW rule then refuses rather than picking a side."""
    out, conflict, own = {}, set(), set()
    for tn, t in (raw.get("partition_types") or {}).items():
        d = {}
        for b in t.get("buses") or []:
            if isinstance(b, dict) and b.get("face") and numlist(b.get("window_um"), (2,)):
                d[b["name"]] = dict(face=b["face"], window_um=[float(v) for v in b["window_um"]])
        for sl in t.get("ft_slots") or []:
            for suffix, fk, wk in (("_i", "in_face", "in_window_um"), ("_o", "out_face", "out_window_um")):
                if sl.get(fk) and numlist(sl.get(wk), (2,)):
                    d[sl["name"] + suffix] = dict(face=sl[fk], window_um=[float(v) for v in sl[wk]])
        for bus, g in (t.get("_cland_geom") or {}).items():         # already resolved in memory: authoritative
            if isinstance(g, dict) and g.get("face") and numlist(g.get("window_um"), (2,)):
                d[bus] = dict(face=g["face"], window_um=[float(v) for v in g["window_um"]])
        if d:
            out[tn] = d
            own |= {(tn, bus) for bus in d}
    parts = {p["name"]: p for p in (raw.get("partitions") or []) if isinstance(p, dict) and p.get("name")}
    if not raw.get("ports") or not parts:
        return out
    for pr in raw["ports"]:
        if not (isinstance(pr, dict) and pr.get("face") and numlist(pr.get("window_um"), (2,))):
            continue
        for side in ("src", "dst"):
            pn = (pr.get(side) or {}).get("part")
            bus = (pr.get(side) or {}).get("bus")
            if not bus or pn not in parts:
                continue
            tn = parts[pn].get("type")
            if tn not in (raw.get("partition_types") or {}) or (tn, bus) in own or (tn, bus) in conflict:
                continue        # type geometry wins over the port (as _bus_geom); a conflicting bus stays out for good
            try:
                df = pr["face"] if side == "src" or (pr.get("src") or {}).get("part") == DIE_PART else OPP[pr["face"]]
                tf = type_face(parts[pn], df)
                x0, y0 = parts[pn]["origin_um"][:2]
                w, h = raw["partition_types"][tn]["outline_um"][:2]
                lo, hi = pr["window_um"]
                pts = ([(x0 if df == "W" else x0 + w, v) for v in (lo, hi)] if df in "EW"
                       else [(v, y0 if df == "S" else y0 + h) for v in (lo, hi)])
                axis = 1 if tf in "EW" else 0
                win = sorted(round(to_type(parts[pn], (w, h), xy)[axis], 6) for xy in pts)
            except Exception:                                       # noqa: BLE001  an unplaceable endpoint tells us nothing
                continue
            have = (out.setdefault(tn, {})).get(bus)
            if have is None:
                out[tn][bus] = dict(face=tf, window_um=win)
            elif have["face"] != tf or max(abs(a - b) for a, b in zip(have["window_um"], win)) > 1e-4:
                out[tn].pop(bus)                                    # replicas disagree: no window for this bus
                conflict.add((tn, bus))
    return {tn: d for tn, d in out.items() if d}


_ORIGIN = {}     # id(shifted base) -> (unshifted base, {type: [dx, dw]}, shifted base): identities are read in the OLD frame, then moved by dx


def origin_of(sb):
    """(unshifted base, {type: [dx, dw]}) when sb came out of shifted_base, else None"""
    rec = _ORIGIN.get(id(sb))
    return (rec[0], rec[1]) if rec and rec[2] is sb else None


def shifted_base(braw, raw, path=None):
    """the base in the frame the row declared: types whose frame_shift_um differs between raw and braw are shifted by the difference"""
    new, old = raw.get(KEY) or {}, braw.get(KEY) or {}
    delta = {}
    for tn, v in new.items():
        o = old.get(tn) or [0.0, 0.0]
        d = [r6(v[0] - o[0]), r6(v[1] - o[1])]
        if decl_cuts(o):
            if list(o) != list(v):
                raise ValueError(f"frame_shift_um.{tn}: the base already declares cuts; a second cut row is not defined")
            continue
        if decl_cuts(v):
            d.append(decl_cuts(v))
        if (d[0] or d[1]) and tn in (braw.get("partition_types") or {}):
            delta[tn] = d
    if not delta:
        return braw
    out = dict(braw)
    out["partition_types"] = dict(braw["partition_types"])
    ins = copy.deepcopy((braw.get("reset") or {}).get("in_sites") or {})
    wins = bus_windows(braw) if any(len(d) > 2 for d in delta.values()) else {}
    for tn, d in delta.items():
        dx, dw, cuts = d[0], d[1], (d[2] if len(d) > 2 else None)
        t = copy.deepcopy(braw["partition_types"][tn])
        shift_type(t, dx, dw, cuts=cuts, windows=wins.get(tn), tname=tn)
        out["partition_types"][tn] = t
        clock = t.get("clock") or {}
        mode = clock.get("tap_mode", "grid")
        # Plain translation rows historically kept their names. A widening row
        # can instead re-key its explicit taps to follow the regenerated grid.
        # Compare only existing tap sites that survived the candidate row.
        common_names = []
        if not cuts and dw and mode == "grid+explicit":
            candidate_clock = raw["partition_types"].get(tn, {}).get("clock") or {}
            candidate_sites = {tuple(map(r6, tap["xy"])): tap["name"] for tap in candidate_clock.get("added_taps") or []}
            for tap in clock.get("added_taps") or []:
                site = tuple(map(r6, tap["xy"]))
                if site in candidate_sites:
                    common_names.append((tap["name"], candidate_sites[site]))
        cut_rekey = cuts and mode in ("grid", "grid+sinks", "grid+explicit")
        if cut_rekey or any(old != new for old, new in common_names):
            try:
                import rigid_refloor as R
                context = {"old_raw": braw, "plan_path": path} if clock.get("tap_recentre") else {}
                ren = R.tap_renames(braw["partition_types"], out["partition_types"], out, tn, (dx, 0.0), **context)
                uniform_rekey = all(ren.get(old, old) == new for old, new in common_names)
                if ren and (cut_rekey or uniform_rekey):
                    fn = lambda x, ren=ren: R.TAP_REF_RE.sub(lambda mm: ren.get(mm.group(0), mm.group(0)), x)  # noqa: E731
                    t = out["partition_types"][tn] = R._rename(t, fn)
            except ImportError:
                pass
        relegalize_density_added(out, tn, path)
        if isinstance(ins.get(tn), list) and len(ins[tn]) == 2:
            ix = ins[tn][0] + dx
            if cuts:
                ix = cut_fn(cuts)(ix)
            ins[tn] = [r6(min(max(ix, 0.0), t["outline_um"][0])), ins[tn][1]]
    if ins:
        out["reset"] = dict(braw["reset"], in_sites=ins)
    _ORIGIN[id(out)] = (braw, delta, out)
    return out


def relegalize_density_added(full, tn, path=None):
    """density / grid+explicit types: a wider outline regenerates the sink-density base taps, so a rigidly moved clock.added_taps site can land
    within the tap clearance of a new base tap (taps.density_taps refuses the type).  Move each such added tap to the nearest legal
    site (schema.tap_clear, strict) and return the moved names.  full = the plan dict holding type tn (edited in place)."""
    t = full["partition_types"][tn]
    ck = t.get("clock") or {}
    mode = ck.get("tap_mode")
    if mode not in ("density", "grid+explicit") or not ck.get("added_taps"):
        return []
    import schema
    import taps
    P = schema.Plan(copy.deepcopy(full), str(path) if path else None)
    base = ([(n, x, y, 0, 0) for n, x, y in schema._grid_taps(P, tn)] if mode == "grid+explicit"
            else taps._density_base(P, tn, True))
    clear = schema.type_tap_clear(t)
    from placement_obstacles import placement_boxes
    boxes = list(placement_boxes(t, halo=clear).values())
    boxes += [(a - clear, b - clear, c + clear, d + clear) for a, b, c, d in ck.get("keepouts_um", [])]
    taken = ([] if mode == "grid+explicit" else [(x, y) for _, x, y, _ in schema.core_taps(P, tn)]) + [(r[1], r[2]) for r in base]
    w, h = t["outline_um"]
    eps = 1e-8
    moved = []
    for p in ck["added_taps"]:
        x, y = map(float, p["xy"])
        ok = (clear - eps <= x <= w - clear + eps and clear - eps <= y <= h - clear + eps
              and not any(abs(x - a) < clear - eps and abs(y - b) < clear - eps for a, b in taken)
              and not any(a + eps < x < c - eps and b + eps < y < d - eps for a, b, c, d in boxes))
        if not ok:
            nx, ny = schema.tap_clear(t, x, y, taken=taken, strict=True)
            p["xy"] = [r6(nx), r6(ny)]
            moved.append(p["name"])
            x, y = nx, ny
        taken.append((x, y))
    return moved
