"""Serialize optional FT per-bit cell lower-left sites (internal j=1 by default).

Each stage has width+1 sites: payload bits then the epoch bit.  Cell footprints
are allocation envelopes, checked against each real master by face_flops.tcl.
"""
import math


def validate_slot(slot):
    sites = slot.get('bit_sites_um')
    if sites is None:
        if 'bit_site_cell_um' in slot:
            raise ValueError('bit_site_cell_um requires bit_sites_um')
        return
    cell = slot.get('bit_site_cell_um')
    if not cell or len(cell) != 2 or any(not math.isfinite(v) or v <= 0 for v in cell):
        raise ValueError('bit_sites_um requires positive bit_site_cell_um footprint')
    count = int(slot.get('stations', 1))
    if len(sites) != count - 1 and not (slot.get('explicit_stage0') is True and len(sites) == count):
        raise ValueError('bit_sites_um must contain stations-1 internal stages, or stations with explicit_stage0')
    for stage in sites:
        if len(stage) != slot['width'] + 1:
            raise ValueError('each bit_sites_um stage must contain width+1 payload/epoch sites')
        if any(len(xy) != 2 or any(not math.isfinite(v) for v in xy) for xy in stage):
            raise ValueError('bit_sites_um coordinates must be finite x/y pairs')


def snap_slots(slots, origin, site_w=0.054, row_h=0.27, core_box=None, blocks=(), radius_um=16.2, move_off_blocks=False):
    """FIX-S81-VPW 11-17 (FABLE-CLOSURE-STRATEGY lever 6.2): snap every explicit bit site (cell lower-left) to the
    nearest site column / row of the core grid starting at origin (kit core xMin/yMin, um).  A re-sited plan stage
    (S81 leaf t7 ft3 82.9376 176.8544, t53 ft0 9.3393 1032.3389) was off the grid, which face_flops.tcl refuses
    ("explicit FT site is not on a row/site").  A move is at most half a site in x and half a row in y.
    Without core_box two sites of the type that snap onto one grid point raise (the legacy contract).

    FT-SITE-SNAP / FT-SITE-OFFCORE (S81-OWN-LEAF 11-24, c8s leaf t8/t39/t41/t46 gen refusals 'snap to one site', and
    t24/t28/t40/t74/t75 place refusals 'explicit FT site is not on a row/site' for 2784 sites in the no-row core margin):
    with core_box (x0, y0, x1, y1, kit CORE_AREA um) every site is also CLAMPED into the core rows / site columns (the
    cell footprint bit_site_cell_um stays inside the box), and a site whose grid point is already taken goes to the
    nearest free grid point (x weighted 2:1 against y, as legalize_slots), inside the box and off every blocks box,
    within radius_um.  move_off_blocks=True (SITE-IN-MACRO 11-25, core_place bank re-site; default False = byte-identical): a site whose
    own grid point is free but lies on a blocks box moves to the nearest free site too.  Sites that were free and inside the core are untouched, so a kit that generated before gets the
    identical table.  Positions only, 0 cycles; raises when no free site exists within radius_um (then the station's
    bit block does not fit: move the station inward in the plan).
    -> (slots, moved count); slots without bit_sites_um unchanged."""
    x0, y0 = map(float, origin)
    out, moved, seen = [], 0, {}
    if core_box is not None:
        bx0, by0, bx1, by1 = map(float, core_box)
        nr, nc = int(radius_um / row_h), int(radius_um / site_w)
        offs = sorted(((2 * abs(dc) * site_w + abs(dr) * row_h, abs(dc), abs(dr), dc, dr)
                       for dr in range(-nr, nr + 1) for dc in range(-nc, nc + 1)
                       if abs(dc) * site_w + abs(dr) * row_h <= radius_um + 1e-9))
    for slot in slots:
        if not slot.get('bit_sites_um'):
            out.append(slot)
            continue
        if core_box is not None:
            w, h = slot.get('bit_site_cell_um') or (1.404, 0.27)
            cmin, rmin = math.ceil((bx0 - x0) / site_w - 1e-6), math.ceil((by0 - y0) / row_h - 1e-6)
            cmax, rmax = math.floor((bx1 - w - x0) / site_w + 1e-6), math.floor((by1 - h - y0) / row_h + 1e-6)

            def free(c, r, ignore_seen=False):
                if not (cmin <= c <= cmax and rmin <= r <= rmax) or ((c, r) in seen and not ignore_seen):
                    return False
                x, y = x0 + c * site_w, y0 + r * row_h
                return not any(x < b2 and a < x + w and y < d and b < y + h for a, b, b2, d in blocks)
        stages = []
        for j, stage in enumerate(slot['bit_sites_um']):
            st = []
            for bit, (x, y) in enumerate(stage):
                c, r = round((float(x) - x0) / site_w), round((float(y) - y0) / row_h)
                lab = f"{slot['name']},{j},{bit}"
                if core_box is not None:
                    c, r = min(max(c, cmin), cmax), min(max(r, rmin), rmax)          # off-core margin -> nearest core row/site
                    if (c, r) in seen or (move_off_blocks and not free(c, r, True)):
                        for _d, _ac, _ar, dc, dr in offs:
                            if free(c + dc, r + dr):
                                c, r = c + dc, r + dr
                                break
                        else:
                            raise ValueError(f"FT bit site {lab} at {[x, y]}: no free core grid site within {radius_um} um "
                                             f"(the station's bit block does not fit: move the station inward in the plan)")
                q = [round(x0 + c * site_w, 6), round(y0 + r * row_h, 6)]
                if abs(q[0] - x) > 5e-4 or abs(q[1] - y) > 5e-4:   # > half a dbu: a real move, not float noise
                    moved += 1
                if (c, r) in seen:
                    raise ValueError(f"FT bit sites {seen[(c, r)]} and {lab} snap to one site {q}")
                seen[(c, r)] = lab
                st.append(q)
            stages.append(st)
        out.append(dict(slot, bit_sites_um=stages))
    return out, moved


def type_blocks(t, halo=1.08):
    """hard-core (+halo um) boxes (x0, y0, x1, y1) of one plan type: placement_obstacles.placement_boxes when it loads,
    else hard_cores origin_um / outline_um (ft_site_legalize uses the same boxes)."""
    try:
        from placement_obstacles import placement_boxes
        return list(placement_boxes(t, halo=halo).values())
    except Exception:
        out = []
        for h in t.get('hard_cores', []) or []:
            if h.get('origin_um') and h.get('outline_um'):
                (x, y), (w, hh) = h['origin_um'], h['outline_um']
                out.append((x - halo, y - halo, x + w + halo, y + hh + halo))
        return out


def site_findings(slots, core_box, site_w=0.054, row_h=0.27):
    """Report-only census (PRE FTSITE, S81-OWN-LEAF 11-24): explicit FT bit sites whose cell lies outside core_box
    (the no-row core margin) and grid points that two sites snap onto.  -> dict(offcore=n, collide=n, sample=[...])."""
    x0, y0, x1, y1 = map(float, core_box)
    seen, off, col, sample = {}, 0, 0, []
    for slot in slots:
        if not slot.get('bit_sites_um'):
            continue
        w, h = slot.get('bit_site_cell_um') or (1.404, 0.27)
        for j, stage in enumerate(slot['bit_sites_um']):
            for bit, (x, y) in enumerate(stage):
                lab = f"{slot['name']},{j},{bit}"
                if x < x0 - 1e-6 or y < y0 - 1e-6 or x + w > x1 + 1e-6 or y + h > y1 + 1e-6:
                    off += 1
                    if len(sample) < 3:
                        sample.append(f"offcore {lab} {x:g},{y:g}")
                k = (round((float(x) - x0) / site_w), round((float(y) - y0) / row_h))
                if k in seen:
                    col += 1
                    if len(sample) < 3:
                        sample.append(f"collide {seen[k]}|{lab}")
                seen[k] = lab
    return dict(offcore=off, collide=col, sample=sample)


class PlacedMacroOverlap(ValueError):
    """an explicit FT site lies on a final place_macro box (a missing LEF size stays a plain ValueError)"""


def clear_placed_macros(slots, placed, core_box, blocks=(), fixed=(), halo=1.08, radius_um=16.2):
    """FT-SITE-FINAL-MACRO 12-25 (S81 svc_hi rs t6_rs): check_placed_macros, with one second attempt.

    The sites are snapped around the PLANNED core boxes; PINBAND-1 and the track snap move cores afterwards (t6_rs
    dsdv_svc_sx_hrow y +3.468 um), so 12 ft2 sites that cleared the planned box lay on the moved core and the kit stopped.
    First check passes: slots are returned as they are (same object, byte-identical kit).  It refuses: legalize_slots
    keeps every site whose footprint is free and moves the others to the nearest free grid site off the planned (blocks)
    and the final core boxes + halo, off each other and off fixed (internal-station sites), at most radius_um away
    (it raises when there is none).  The check then runs again and refuses as before.  Positions only, 0 cycles.
    -> (slots, moves), moves = [(slot,stage,bit as in ft_bit_sites.tcl, from, to, manhattan um)]."""
    try:
        check_placed_macros(slots, placed)
        return slots, []
    except PlacedMacroOverlap:
        pass
    import macro_grid_snap as grid
    final = []
    for p in placed:
        size = (*grid.lef_master(p['lef'], p['master'])[:2], ())
        a, b, c, d = grid._box(size, float(f"{p['x']:.4f}"), float(f"{p['y']:.4f}"), p['o'])
        final.append((a - halo, b - halo, c + halo, d + halo))
    out, moves = legalize_slots(slots, core_box[:2], core_box, blocks=[*blocks, *final], fixed=fixed, radius_um=radius_um)
    check_placed_macros(out, placed)
    first = {s['name']: 0 if len(s['bit_sites_um']) == int(s.get('stations', 1)) else 1 for s in out if s.get('bit_sites_um')}
    named = []
    for lab, frm, to, um in moves:
        name, j, bit = lab.rsplit(',', 2)
        named.append((f"{name},{int(j) + first[name]},{bit}", frm, to, um))
    return out, named


def check_placed_macros(slots, placed):
    """Reject explicit FT footprints inside final place_macro boxes, including epoch cells.

    The plan check precedes pinband moves, manual moves and track snapping. Use the
    same LEF dimensions and orientation as macro_grid_snap, with the precision of
    the emitted Tcl coordinates. Index by y so large kits avoid a full cross product.
    """
    if not placed or not any(s.get('bit_sites_um') for s in slots):
        return
    import macro_grid_snap as grid

    size = {}
    bands = {}
    band_um = 32.0

    def rows(bottom, top):
        return range(math.floor(bottom / band_um), math.floor(top / band_um) + 1)

    for p in placed:
        key = (p['lef'], p['master'])
        if key not in size:
            spec = grid.lef_master(*key) if p['lef'] else None
            if not spec:
                raise ValueError(f"FT sites: missing LEF dimensions for {p['inst']} ({p['master']})")
            size[key] = (*spec[:2], ())
        x, y = float(f"{p['x']:.4f}"), float(f"{p['y']:.4f}")
        box = grid._box(size[key], x, y, p['o'])
        for band in rows(box[1], box[3]):
            bands.setdefault(band, []).append((p['inst'], box))

    count, samples = 0, []
    for s in slots:
        if not s.get('bit_sites_um'):
            continue
        validate_slot(s)
        w, h = s['bit_site_cell_um']
        first = 0 if len(s['bit_sites_um']) == int(s.get('stations', 1)) else 1
        for j, stage in enumerate(s['bit_sites_um'], first):
            for bit, (x, y) in enumerate(stage):
                site = (x, y, x + w, y + h)
                for band in rows(y, y + h):
                    hit = next((n for n, b in bands.get(band, ()) if grid._overlap(site, b)), None)
                    if hit is not None:
                        count += 1
                        if len(samples) < 3:
                            samples.append(f"{s['name']},{j},{bit} at ({x:g},{y:g}) overlaps {hit}")
                        break
    if count:
        raise PlacedMacroOverlap(f"{count} explicit FT site(s) overlap final macro placement: " + "; ".join(samples))


def table(slots):
    lines = ['# Generated explicit FT cell lower-left sites (um); stage j starts at 1.',
             'set ff_bit_sites {}', 'set ff_bit_site_cells {}']
    for slot in slots:
        validate_slot(slot)
        if 'bit_sites_um' not in slot:
            continue
        name = slot['name']
        w, h = slot['bit_site_cell_um']
        lines.append(f'dict set ff_bit_site_cells {{{name}}} {{{w:.9g} {h:.9g}}}')
        # A complete stage0 table is accepted only through the existing opt-in.
        first = 0 if len(slot['bit_sites_um']) == int(slot.get('stations', 1)) else 1
        for j, stage in enumerate(slot['bit_sites_um'], first):
            for bit, (x, y) in enumerate(stage):
                lines.append(f'dict set ff_bit_sites {{{name},{j},{bit}}} {{{x:.9g} {y:.9g}}}')
    return '\n'.join(lines) + '\n'


def _cells(w, h, site_w, row_h):
    """footprint (um) -> (site columns, rows) it covers on the core grid."""
    return max(1, math.ceil(w / site_w - 1e-6)), max(1, math.ceil(h / row_h - 1e-6))


def footprint_conflicts(slots, origin, site_w=0.054, row_h=0.27, fixed=()):
    """QC-SUC-FTSITE 11-24: census of explicit FT bit footprints (bit_site_cell_um) that overlap once snapped to the
    core grid, across every slot and stage of one type.  snap_slots only refuses two sites on ONE grid point; a 0.084 um
    y pitch (su_c cws1/cws2 stage 0, a y-compression row map) or a 0.054 um x step overlaps cells that land on different
    grid points.  fixed = extra (label, x, y, w, h) footprints (internal-station sites) that count as occupied.
    -> list of (label_a, label_b) pairs, label = 'slot,stage,bit'."""
    x0, y0 = map(float, origin)
    occ, out = {}, []
    items = [(lab, x, y, w, h) for lab, x, y, w, h in fixed]
    for slot in slots:
        if not slot.get('bit_sites_um'):
            continue
        w, h = slot.get('bit_site_cell_um') or (1.404, 0.27)
        for j, stage in enumerate(slot['bit_sites_um']):
            for bit, (x, y) in enumerate(stage):
                items.append((f"{slot['name']},{j},{bit}", x, y, w, h))
    for lab, x, y, w, h in items:
        c, r = round((float(x) - x0) / site_w), round((float(y) - y0) / row_h)
        cw, rh = _cells(w, h, site_w, row_h)
        hit = None
        for rr in range(r, r + rh):
            for cc in range(c, c + cw):
                if (cc, rr) in occ:
                    hit = occ[(cc, rr)]
                    break
            if hit:
                break
        if hit:
            out.append((hit, lab))
            continue
        for rr in range(r, r + rh):
            for cc in range(c, c + cw):
                occ[(cc, rr)] = lab
    return out


def legalize_slots(slots, origin, core_box, blocks=(), fixed=(), site_w=0.054, row_h=0.27, radius_um=16.2):
    """QC-SUC-FTSITE 11-24: put every explicit FT bit site on the core grid with NO footprint overlap (positions only,
    0 cycles: stations, stage count, bit order, windows and pins unchanged).

    Pass 1 keeps each site unchanged when its snapped footprint (gen's snap_slots rounding) is free (slot, stage, bit order);
    pass 2 moves each conflicting bit to the nearest free grid site, x distance weighted 2:1 against y so a column
    grows into more rows before it spills sideways (ties: fewest site columns), inside core_box (x0, y0, x1, y1), off every block box (hard cores +
    halo) and off fixed footprints.  A column that holds more bits than its band rows therefore spreads to the
    adjacent rows / columns instead of packing below a row pitch.
    -> (slots, moves) where moves = [(label, [x, y] from, [x, y] to, manhattan um)]; raises if a bit has no free site
    within radius_um."""
    x0, y0 = map(float, origin)
    bx0, by0, bx1, by1 = map(float, core_box)
    occ = set()

    def cells_of(c, r, cw, rh):
        return [(cc, rr) for rr in range(r, r + rh) for cc in range(c, c + cw)]

    def clear(x, y, w, h):
        if x < bx0 - 1e-6 or y < by0 - 1e-6 or x + w > bx1 + 1e-6 or y + h > by1 + 1e-6:
            return False
        return not any(x < right and left < x + w and y < top and bottom < y + h
                       for left, bottom, right, top in blocks)

    def legal(c, r, cw, rh, w, h):
        return (clear(x0 + c * site_w, y0 + r * row_h, w, h)
                and not any(k in occ for k in cells_of(c, r, cw, rh)))

    for _, x, y, w, h in fixed:
        cw, rh = _cells(w, h, site_w, row_h)
        occ.update(cells_of(round((float(x) - x0) / site_w), round((float(y) - y0) / row_h), cw, rh))
    out = [dict(s, bit_sites_um=[[list(xy) for xy in st] for st in s['bit_sites_um']]) if s.get('bit_sites_um') else s
           for s in slots]
    pending = []
    for slot in out:
        if not slot.get('bit_sites_um'):
            continue
        w, h = slot.get('bit_site_cell_um') or (1.404, 0.27)
        cw, rh = _cells(w, h, site_w, row_h)
        for j, stage in enumerate(slot['bit_sites_um']):
            for bit, (x, y) in enumerate(stage):
                c, r = round((float(x) - x0) / site_w), round((float(y) - y0) / row_h)
                ks = cells_of(c, r, cw, rh)
                if not clear(x, y, w, h) or not legal(c, r, cw, rh, w, h):
                    pending.append((slot, j, bit, c, r, cw, rh, w, h))
                    continue
                occ.update(ks)              # kept exactly as planned (gen snap_slots puts it on the grid point)
    nr, nc = int(radius_um / row_h), int(radius_um / site_w)
    offs = sorted(((2 * abs(dc) * site_w + abs(dr) * row_h, abs(dc), abs(dr), dc, dr)
                   for dr in range(-nr, nr + 1) for dc in range(-nc, nc + 1)
                   if abs(dc) * site_w + abs(dr) * row_h <= radius_um + 1e-9))
    moves = []
    for slot, j, bit, c, r, cw, rh, w, h in pending:
        frm = list(slot['bit_sites_um'][j][bit])
        for d, _, _, dc, dr in offs:
            if legal(c + dc, r + dr, cw, rh, w, h):
                occ.update(cells_of(c + dc, r + dr, cw, rh))
                to = [round(x0 + (c + dc) * site_w, 6), round(y0 + (r + dr) * row_h, 6)]
                slot['bit_sites_um'][j][bit] = to
                moves.append((f"{slot['name']},{j},{bit}", frm, to, round(abs(to[0] - frm[0]) + abs(to[1] - frm[1]), 4)))
                break
        else:
            raise ValueError(f"FT bit site {slot['name']},{j},{bit} at {frm}: no free grid site within {radius_um} um")
    return out, moves
