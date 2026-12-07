"""FRAME-SHIFT (KV-DIEPLAN 12-04): a row that widens a partition type and moves its contents east inside the type frame (the KV hgi
landing strips) declares the shift in the plan:  plan["frame_shift_um"] = {type: [dx, dw]}  (contents move +dx in x, the outline
grows by dw).  NORMALIZE compares taps, relays, anchors and station sites against the BASE; a rigid in-type move of 100+ um then
reads as a tap move (retap / landing_remap / reset_anchor tolerance; KV-DIEPLAN gate3: 'nearest free tap is 207.7 um > tol 200').
shifted_base() returns the BASE seen in the shifted frame, so only real changes are compared.  The declaration lives in the plan: a
later row whose base already carries it shifts by the difference only (idempotent); a plan without it is unchanged (identity).

    shift_type(t, dx, dw)       in place: every coordinate-bearing record of one partition type, N/S bus and ft windows, outline
    shifted_base(braw, raw)     braw itself when no type's declaration differs, else a deep copy with those types shifted
"""
import copy

KEY = "frame_shift_um"
SKIP_TOP = ("outline_um", "buses", "note", "module", "hard", "face_budget_g2", "face_pins_per_um")

NO_SHIFT_KEYS = {"outline_um", "track_offset_um", "bit_site_cell_um", "span_um", "tap_edge_y_um", "pitch_um", "size_um", "pad_um"}
POINT_KEYS = {"xy", "xy_um", "pin_xy_um", "tap_um", "pin_um", "origin_um", "from_um", "to_um", "leaf_um", "site_um", "collector_root_xy",
              "native_entry_reference_um", "root", "start_in", "root_um", "relay_um_xy"}
RECT_KEYS = {"rect_um", "origin_rect_um", "reseated_from_um", "resized_from_um", "resited_from_um", "die_islands_um", "keepouts_um",
             "stack_um", "keepout_um"}
POINTLIST_KEYS = {"regs_um", "sink_sites_um", "local_taps_um", "sites_um", "reset_sites_um", "start_sites_um", "polyline_um", "outs"}


def isnum(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def numlist(v, n=None):
    return isinstance(v, list) and v and all(isnum(x) for x in v) and (n is None or len(v) in n)


def r6(v):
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


def shift_type(t, dx, dw, stat=None, cuts=None):
    """move the contents of partition type t by dx um east in its frame and grow its outline by dw (in place).
    cuts [[x_cut, gap]] (CUTS form): dw includes sum(gap); after the uniform part every record moves through cut_fn(cuts)"""
    cuts = [list(c) for c in (cuts or [])]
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
                    sl[wk] = [f(sl[wk][0]), f(sl[wk][1])]
        for b in t.get("buses", []):
            if "window_um" in b and b.get("face") in ("N", "S"):
                b["window_um"] = [f(b["window_um"][0]), f(b["window_um"][1])]
        t["outline_um"] = [r6(t["outline_um"][0] + gap), t["outline_um"][1]]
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
                sl[wk] = [r6(_mv(sl[wk][0], dx)), r6(_mv(sl[wk][1], dx))]
    for b in t.get("buses", []):
        if "window_um" in b and b.get("face") in ("N", "S"):
            b["window_um"] = [r6(_mv(b["window_um"][0], dx)), r6(_mv(b["window_um"][1], dx))]
    t["outline_um"] = [r6(w + dw), h]
    return st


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
    for tn, d in delta.items():
        dx, dw, cuts = d[0], d[1], (d[2] if len(d) > 2 else None)
        t = copy.deepcopy(braw["partition_types"][tn])
        shift_type(t, dx, dw, cuts=cuts)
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
