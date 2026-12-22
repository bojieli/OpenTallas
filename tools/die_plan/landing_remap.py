"""LANDING-REMAP (HEAD-REMAP-1 11-14): old -> new rewrite of every generated-name reference a plan event renumbers.

A plan event that moves hard cores / taps re-solves the generated structures and renumbers them, while the plan names
generated objects literally:
  * reset relays 'rst_rl_<k>'  (clock.landing_reader_start / landing_writer_start stages raw_reset, landing_local_resets
    raw)  -> "reader START raw reset rst_rl_60 has no registered wavefront driver" after the hd_mesh SRAM pair move;
  * density taps 'clk_t<i>' (numbered in (y, x) order of the solved tap table) in clock.landing_contract.pins[]
    source_clock_port -> "forwarded source clk_t218" invalid after the hd_lep0N tx-row / tap move.
Identity, not index:
  * relay  = (depth, site): reset_anchor.record on the OLD tree, reset_anchor.resolve on the NEW tree (nearest
    non-ported relay of the same depth within tol_um, fail closed).
  * tap    = (sink group, site): the registers the tap serves (taps.assign split, sink coordinates), the old tap whose
    group overlaps most with a new tap's group is its successor (injective, greedy by overlap); no overlap -> nearest
    new tap by Manhattan distance within tap_radius_um; none -> fail closed.
Only density-mode types carry generated tap names (explicit taps are named by the plan).  A type whose references
still resolve to the same relay / tap is left byte-identical.  A reference that is not a relay of the OLD tree (e.g. a
landing_raw_branches stage on the landing-side relay cland_reset_<bus>) is never rewritten; the receipt lists it under
resets[].kept.  Output: the new plan with every reference rewritten
plus a receipt (old -> new, moved um, overlap).
IDENTITY pass (PORTPAD-1122, FLOW-OPS-R2; OPUS-FIX-KV-HGI-R6 padremap.py): after the reset step, every landing reset reference
(plan_gate_pre.landing_reset_refs: clock sections, collector_tree excluded) that still names at the SAME plan path the same
rst_rl_<k> as OLD while that name is another relay of the NEW tree is rewritten to the unique NEW relay with the same identity
(depth, site, kind) -- the exact rule of plan_gate_pre LANDREMAP, so a plan this pass leaves clean passes that check.  It covers
the port-pad relay chain at a reset port (kind 'pad'), which reset_resel skips ("chain ends") or refuses ("tree relay after a
non-tree stage"): a type whose reset_resel step errors is restored and taken by the identity pass alone.  No unique same-identity
relay -> RemapError (fail closed; the landing branch needs a plan row, not a rename).

BOUND-TREE (FABLE-FIX-S81-J8-TAPROWS 11-22): in anchor mode the OLD identity of a name is where the OLD plan was BOUND, never a
rebuild of the OLD plan with today's tools: the bound type body (--bound-rtl DIR, reset_anchor.bound_tree) when it carries every
referenced name, else the OLD plan's own clock.reset_tree_anchor (recorded on the bound tree), and only then the rebuilt tree.
S81 J8 tap rows: the rebuilt J7 tree reused 53 types' landing names at other depths (leaf__t1 rst_rl_674 bound depth 17, rebuilt
12), so the names were "kept" and the strict bind failed 53 EMIT "release edge would move" + 37 LF_CS_DEPTH.

RESET NODES (LANDREMAP-RSTNODE 11-23, FABLE-RC-KV; was the hand row ROWS_KV-RSTNAME-REMAP a84045c95c5c after the KV A3 +112.32 um
grow: kv3_hroot 27 finals rst_n_t11 -> rst_n_t12, kv3_io_ft_v1 5 chains): the passes above rewrite rst_rl_<k> and clk_t<i> but a
landing_raw_branches FINAL names a tap reset node rst_n_t<i>, which the grow renumbers too.  Every mode now ends with the
reset-node pass: (1) a final naming at the same branch the same rst_n_t<i> as OLD whose NEW site is not its OLD site (+ the
type's outline growth) -> the unique NEW node of that class + kind at the OLD site (reset_resel walks up from it); (2) every
all-tree branch is rebuilt from its final over the NEW D links (literal-predecessor rule).  No unique node / a chain that
reaches the root -> receipt rstnode_unresolved (listed, not fatal).  --resets rstnode runs this pass alone (a plan whose
other names an earlier landing_remap already took).

  python3 landing_remap.py OLD_PLAN NEW_PLAN OUT [--types T1,T2] [--root DIR] [--receipt FILE] [--keep-anchor] [--bound-rtl DIR]
                           [--resets resel|anchor|identity|rstnode]
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anchor_tol_allow as AT  # ANCHOR-TOL-ALLOW 12-22
import reset_anchor as RA  # noqa: E402

TAP = re.compile(r"^clk_t\d+$")
SKIP_KEYS = ("taps", "added_taps")  # declarations, not tap references


class RemapError(ValueError):
    pass


def _d(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def tap_refs(t):
    """[(container, key)] of every generated density tap name 'clk_t<i>' the type's clock section references
    (landing_contract source_clock_port etc.); clock.taps[] and clock.added_taps[] define taps."""
    out = []

    def walk(o):
        items = o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else ()
        for k, v in items:
            if isinstance(k, str) and k in SKIP_KEYS:
                continue
            if isinstance(v, str) and TAP.match(v):
                out.append((o, k))
            else:
                walk(v)
    walk((t.get("clock") or {}))
    return out


def match_taps(old, new, tol_um, need=None):
    """old / new: {name: (xy, frozenset(sink keys))}.  -> {old name: (new name, moved_um, overlap)} for every old
    name (or every name in `need`: unreferenced taps may vanish); injective; same-name identical group = identity.  Raises RemapError (fail closed) when a name has no
    successor within tol_um."""
    cand = []
    for on, (oxy, og) in old.items():
        if need is not None and on not in need:
            continue
        for nn, (nxy, ng) in new.items():
            ov = len(og & ng)
            cand.append((-ov, _d(oxy, nxy), on, nn, ov))
    cand.sort()
    out, used = {}, set()
    for _, dist, on, nn, ov in cand:
        if on in out or nn in used or ov <= 0:
            continue
        out[on] = (nn, dist, ov)
        used.add(nn)
    bad = []
    for on in sorted(old):
        if on in out or (need is not None and on not in need):
            continue
        free = [(_d(old[on][0], v[0]), nn) for nn, v in new.items() if nn not in used]
        if not free or min(free)[0] > tol_um:
            bad.append(f"{on} @ {old[on][0]}: " + (f"nearest free tap {min(free)[1]} is {min(free)[0]:.1f} um > tol {tol_um:g}"
                                                    if free else "no free tap"))
            continue
        dist, nn = min(free)
        out[on] = (nn, dist, 0)
        used.add(nn)
    if bad:
        raise RemapError(f"{len(bad)} tap name(s) have no successor: " + "; ".join(bad[:5]))
    return out


def follow_core_moves(groups, t_old, t_new, new_groups=None, halo=6.0):
    """KV-AREA-PVTILE 12-08, opt-in clock.tap_follow_cores (a row that re-arranges the hard cores of a type): the OLD tap table seen
    after the type's own core moves.  A sink on (within halo of) a core moves rigidly with it (mirrors included); a tap moves by the
    mean move of its core-borne sinks when they are at least half of them.  tap_radius_um is a sink-to-tap radius, so a moved tap is
    then measured from whichever of its moved position or moved sinks is closest to a NEW tap (new_groups).  A sink the new plan
    still has at its old point did not ride a core (die-face register seats a few um from a core's old place: kv3_pv_v4ne)."""
    new = {h.get("inst"): h for h in t_new.get("hard_cores") or []}
    moves = []
    for h in t_old.get("hard_cores") or []:
        q = new.get(h.get("inst"))
        if q is None:
            continue
        (x, y), (w, hh) = h["origin_um"], h["outline_um"]
        o0, o1 = h.get("orient", "R0"), q.get("orient", "R0")
        fx = (o0 in ("MY", "R180")) != (o1 in ("MY", "R180"))
        fy = (o0 in ("MX", "R180")) != (o1 in ("MX", "R180"))
        moves.append((x, y, w, hh, q["origin_um"][0], q["origin_um"][1], fx, fy))

    def image(p):
        best = None
        for x, y, w, h, nx, ny, fx, fy in moves:
            d = max(x - p[0], p[0] - x - w, 0.0) + max(y - p[1], p[1] - y - h, 0.0)
            if d <= halo and (best is None or d < best[0]):
                u, v = p[0] - x, p[1] - y
                best = (d, (round(nx + (w - u if fx else u), 2), round(ny + (h - v if fy else v), 2)))
        return best[1] if best else None
    stayed = {p for _xy, s_ in (new_groups or {}).values() for p in s_}
    out = {}
    for name, (xy, sinks) in groups.items():
        img, shift, borne = [], [], []
        for p in sinks:
            q = None if p in stayed else image(p)
            img.append(q or p)
            if q:
                shift.append((q[0] - p[0], q[1] - p[1]))
                borne.append(q)
        if shift and 2 * len(shift) >= len(sinks) and any(abs(a) + abs(b) > 0.05 for a, b in shift):
            xy = (xy[0] + sum(v[0] for v in shift) / len(shift), xy[1] + sum(v[1] for v in shift) / len(shift))
            if new_groups:
                xy = min([xy] + sorted(borne), key=lambda c: min(_d(c, v[0]) for v in new_groups.values()))
        out[name] = (xy, frozenset(img))
    return out


def export_pins(t):
    """forwarded-clock OUTPUT pins of the landing contract that name a density tap"""
    lc = (t.get("clock") or {}).get("landing_contract") or {}
    return [q for q in lc.get("pins") or [] if q.get("kind") == "clock" and q.get("dir") == "out"
            and any(TAP.match(str(q.get(k))) for k in ("source_clock_port", "source_clock_tap"))]


def other_refs(t):
    """tap_refs of t that are not a forwarded-clock output's source"""
    own = {id(q) for q in export_pins(t)}
    return [(c, k) for c, k in tap_refs(t) if id(c) not in own]


def export_taps(P, tn):
    """{name: xy} of every die clock tap of the type, the density taps AND the added ones (tap_groups holds the density taps only):
    the candidate set clock_landing_plan picks a forwarded clock output's source from"""
    import gen_phys
    return {n: (x, y) for n, x, y in gen_phys.die_normal_clock_pins(P, tn) if n != "clk"}


def repoint_exports(t_new, g_new, taps_xy=None):
    """KV-AREA-PVTILE, stated rule for a forwarded-clock output: its source is the tap nearest its own pin (Manhattan, ties by name),
    the rule clock_landing_plan composes it with (fwdclk_repoint's unmeasured form).  Never matched by the old name.
    -> [{pin, was, to, hop_um}]"""
    at = taps_xy if taps_xy is not None else {n: v[0] for n, v in g_new.items() if n != "clk"}
    taps = sorted(at)
    rows = []
    for q in export_pins(t_new):
        xy = q["xy_um"]
        near = min(taps, key=lambda n: (_d(at[n], xy), n))
        was = None
        for k in ("source_clock_port", "source_clock_tap"):
            if TAP.match(str(q.get(k))):
                was, q[k] = q[k], near
        rows.append(dict(pin=q["name"], was=was, to=near, hop_um=round(_d(at[near], xy), 1)))
    return rows


def follow_remap(tn, t_old, t_new, g_old, g_new, taps_xy=None):
    """the whole tap re-map of a type with clock.tap_follow_cores, every reference by a stated rule, never by nearest old site:
    (1) forwarded-clock outputs: repoint_exports; (2) any other reference: the NEW tap sharing sinks with the old one after the
    core moves, or a tap the NEW plan adds itself under that name.  Anything else raises.  -> (rename rows, export rows)"""
    refs = other_refs(t_new)
    added = {a.get("name") for a in (t_new.get("clock") or {}).get("added_taps") or [] if isinstance(a, dict)}
    need = {c[k] for c, k in refs}
    fresh = {n for n in need if n not in g_old and n in g_new and n in added}
    unknown = sorted(need - fresh - set(g_old))
    if unknown:
        raise RemapError(f"{tn}: tap reference(s) {unknown[:8]} are not in the old plan's tap table")
    moved = follow_core_moves(g_old, t_old, t_new, g_new)
    m = match_taps(moved, g_new, float((t_new.get("clock") or {}).get("tap_radius_um", 200.0)), need=need - fresh)
    luck = sorted(n for n in need - fresh if not m[n][2])
    if luck:
        raise RemapError(f"{tn}: {len(luck)} tap reference(s) match by nearest site only (no shared sink): {luck[:8]}")
    for n in fresh:
        m.setdefault(n, (n, 0.0, 0))
    rows = remap_type_taps(tn, t_new, m, refs)
    return rows, repoint_exports(t_new, g_new, taps_xy)


def remap_type_taps(tn, t_new, mapping, refs=None):
    """rewrite the tap references of t_new (or the given refs) through mapping (old name -> (new, ..)); -> receipt rows"""
    rows = []
    refs = tap_refs(t_new) if refs is None else refs
    missing = sorted({c[k] for c, k in refs} - set(mapping))
    if missing:
        raise RemapError(f"{tn}: tap reference(s) {missing[:8]} are not in the old plan's tap table")
    for n in sorted({c[k] for c, k in refs}):
        nn, dist, ov = mapping[n]
        if nn != n:
            rows.append(dict(name=n, to=nn, moved_um=round(dist, 3), shared_sinks=ov))
    for c, k in refs:
        c[k] = mapping[c[k]][0]
    return rows


def tap_groups(P, tn):
    """{tap name: (xy, frozenset of (x, y) sink keys)} of the density tap table of type tn under plan P"""
    import taps
    tbl = taps.density_taps(P, tn)
    ck = P.types[tn].get("clock", {})
    cap = int(ck.get("tap_max_sinks", 1500))
    radius = float(ck.get("tap_radius_um", 200.0))
    pts = taps.sink_sites(P, tn, True)
    _, _, asg = taps.assign([(None, x, y) for _, x, y, _, _ in tbl], pts, cap, radius, max_distance_um=radius)
    g = [set() for _ in tbl]
    for p, j in zip(pts, asg):
        g[j].add((round(p[0], 2), round(p[1], 2)))
    return {n: ((x, y), frozenset(g[i])) for i, (n, x, y, _, _) in enumerate(tbl)}


def adopt_by_key(old_t, new_t):
    """names the NEW plan inherited from its compose (stale against OLD's solved tree: OLD's prepare fix-ups such as
    HEAD-99 remap19.py renamed them) are taken from OLD by stable KEY: export row = port, landing pin = name, START
    stage = (section, bus, index), local reset = name.  -> list of [key, was, now]."""
    out = []
    oe = {e.get("port"): e for e in old_t.get("reset_start_raw_exports") or []}
    for e in new_t.get("reset_start_raw_exports") or []:
        o = oe.get(e.get("port"))
        for f in ("instance", "net"):
            if o is not None and f in o and e.get(f) != o[f]:
                out.append([f"export {e.get('port')}.{f}", e.get(f), o[f]])
                e[f] = o[f]
    ock, nck = old_t.get("clock") or {}, new_t.get("clock") or {}
    op = {p.get("name"): p for p in (ock.get("landing_contract") or {}).get("pins") or []}
    for p in (nck.get("landing_contract") or {}).get("pins") or []:
        o = op.get(p.get("name"))
        for f in ("source_instance", "source_copy_from_net"):
            if o is not None and f in o and p.get(f) != o[f]:
                out.append([f"pin {p.get('name')}.{f}", p.get(f), o[f]])
                p[f] = o[f]
    for sec in ("landing_reader_start", "landing_writer_start"):
        ob = (ock.get(sec) or {}).get("branches") or {}
        for bus, br in ((nck.get(sec) or {}).get("branches") or {}).items():
            for i, st in enumerate(br.get("stages") or []):
                os_ = ((ob.get(bus) or {}).get("stages") or [])
                if i < len(os_) and os_[i].get("raw_reset") and st.get("raw_reset") != os_[i]["raw_reset"]:
                    out.append([f"{sec}.{bus}.{i}", st.get("raw_reset"), os_[i]["raw_reset"]])
                    st["raw_reset"] = os_[i]["raw_reset"]
    ol = {x.get("name"): x for x in ock.get("landing_local_resets") or []}
    for x in nck.get("landing_local_resets") or []:
        o = ol.get(x.get("name"))
        if o is not None and o.get("raw") and x.get("raw") != o["raw"]:
            out.append([f"local_reset {x.get('name')}", x.get("raw"), o["raw"]])
            x["raw"] = o["raw"]
    return out


def _xy_snapshot(t):
    ck = t.get("clock") or {}
    return dict(exports={e.get("port"): list(e["xy_um"]) for e in t.get("reset_start_raw_exports") or [] if e.get("xy_um")},
                pins={p.get("name"): list(p["xy_um"]) for p in (ck.get("landing_contract") or {}).get("pins") or [] if p.get("xy_um")})


def _xy_restore(t, snap, max_um):
    """reset_resel moves an export row and its landing pin onto the re-selected relay; HEAD pins are fixed interface sites
    (face / core pins): put the recorded PIN xy back and return the rows whose relay is farther than max_um.  The export
    row xy_um is the relay site and stays at the rebuilt tree position."""
    far = []
    for e in t.get("reset_start_raw_exports") or []:
        o = snap["exports"].get(e.get("port"))
        if o is not None and e.get("xy_um"):
            d = _d(o, e["xy_um"])
            if d > max_um:
                far.append(f"{e['port']} relay {e.get('instance')} {d:.0f} um")
            # HEAD-99 11-15: the export row xy_um IS the registered raw relay site (landing_contract._typed_raw_reset_output
            # compares it with the rebuilt reset tree to 1e-6): keep the xy reset_resel wrote.  Only the landing PIN (a fixed
            # interface site) is restored below.  Restoring the row left 41 stale xy rows when the relays moved (G0 rp21z20).
    for p in ((t.get("clock") or {}).get("landing_contract") or {}).get("pins") or []:
        o = snap["pins"].get(p.get("name"))
        if o is not None:
            p["xy_um"] = o
    return far


def relay_identity_map(tree):
    """{relay name: (depth, (x, y) rounded 0.01, kind)} of a reset tree (plan_gate_pre LANDREMAP identity)"""
    return {x["q"]: (x.get("depth"), tuple(round(float(c), 2) for c in x.get("xy") or ()), x.get("kind")) for x in tree["relays"]}


def _get(node, path):
    for k in path:
        node = node[int(k)] if isinstance(node, list) else node[k]
    return node


def _set(node, path, v):
    node = _get(node, path[:-1])
    if isinstance(node, list):
        node[int(path[-1])] = v
    else:
        node[path[-1]] = v


def _frame_dx(old_raw, tn):
    """x shift (um) the plan declared for type tn when old_raw is a frame-shifted base (frame_shift.shifted_base), else 0"""
    try:
        import frame_shift as FS
    except ImportError:
        return 0.0
    fo = FS.origin_of(old_raw)
    return float((fo[1].get(tn) or [0.0])[0]) if fo else 0.0


def _frame_cuts(old_raw, tn):
    """CUTS form of the declaration (frame_shift.py): [[x_cut, gap]] of type tn when old_raw is a frame-shifted base, else []"""
    try:
        import frame_shift as FS
    except ImportError:
        return []
    fo = FS.origin_of(old_raw)
    return (FS.decl_cuts(fo[1].get(tn) or [0.0, 0.0])) if fo else []


def frame_depth_delta(tb, tw):
    """FRAME-SHIFT: depth change of the re-solved tree = deepest relay/tap of NEW minus OLD (every tap of a tree sits at the same
    depth, so the max depth is the tap depth; a widened type usually solves a SHALLOWER tree: delta < 0)"""
    try:
        return max(int(d) for d, _, _ in tw.values()) - max(int(d) for d, _, _ in tb.values())
    except (ValueError, TypeError):
        return 0


def frame_successor(ident, tw, depth_delta, tol_um=None):
    """FRAME-SHIFT: the unique NEW relay that succeeds OLD relay identity (depth, xy moved into the shifted frame, kind): the nearest
    same-kind one within tol_um at the type's depth delta (depth_delta[0], updated on a hit), else delta 0, then -3..+3 by distance
    from the established delta.  None when none within tol or the nearest two are within 1 um (ambiguous)."""
    d0, xy0, k0 = ident
    base = depth_delta[0]
    order = list(dict.fromkeys([base, 0] + sorted(range(-3, 4), key=lambda x: (abs(x - base), x))))
    for dd in order:
        near = sorted(((abs(xy[0] - xy0[0]) + abs(xy[1] - xy0[1]), n) for n, (d, xy, k) in tw.items()
                       if d == d0 + dd and k == k0 and xy))
        if near and near[0][0] <= float(tol_um or 405.0) and (len(near) == 1 or near[1][0] - near[0][0] > 1.0):
            depth_delta[0] = dd
            return near[0][1]
    return None


def frame_ident(tb0, fo, tn, dx):
    """FRAME-SHIFT: identities read on the UNSHIFTED base moved into the shifted frame (+dx; the old east face +dw)"""
    w0 = float(fo[0]["partition_types"][tn]["outline_um"][0])
    dw = float(fo[1][tn][1])
    import frame_shift as FS
    cf = FS.cut_fn(FS.decl_cuts(fo[1][tn]))          # CUTS form: interior points also cross every cut at or west of them
    return {n: (d, (round(xy[0] + dw if xy[0] >= w0 - 5.0 else cf(xy[0] + dx), 2), xy[1]) if xy else xy, k) for n, (d, xy, k) in tb0.items()}


def identity_remap(old_raw, new_raw, names, ident_fn, strict=True, skipped=None, preserve_paths=None, tol_um=None):
    """PORTPAD-1122: rewrite stale same-path references by relay identity.  ident_fn(raw, tn) -> {name: identity}.
    -> [{type, path, old, new, identity}].  strict (identity mode, or a type reset_resel refused): a stale reference without a
    unique same-identity NEW relay, or a tree that does not build, raises RemapError; not strict (after a reset_resel that
    succeeded): such references are left as reset_resel chose them and listed in `skipped`."""
    import plan_gate_pre as G
    out = []
    skipped = [] if skipped is None else skipped
    preserve_paths = preserve_paths or {}
    for tn in names:
        rn = G.landing_reset_refs(new_raw["partition_types"][tn])
        rb = G.landing_reset_refs(old_raw["partition_types"][tn])
        preserve = preserve_paths.get(tn, ())
        same = {pth: v for pth, v in rn.items() if rb.get(pth) == v and pth not in preserve}
        if not same:
            continue
        try:
            tb, tw = ident_fn(old_raw, tn), ident_fn(new_raw, tn)
        except Exception as e:  # noqa: BLE001
            if strict:
                raise RemapError(f"{tn}: identity remap: reset tree not built: {type(e).__name__}: {str(e)[:200]}") from e
            skipped.append(f"{tn}: identity pass skipped (reset tree not built: {type(e).__name__})")
            continue
        dx = _frame_dx(old_raw, tn)
        fcut = bool(_frame_cuts(old_raw, tn))
        if dx or fcut:
            # FRAME-SHIFT: OLD is the base seen in the frame a row declared (frame_shift.py).  The shifted base re-solves its taps and
            # relays on a wider outline, which is not the tree the plan names were bound to: read the identity on the UNSHIFTED base
            # (the bound geometry) and move it by dx; the NEW relay is then the nearest same-depth, same-kind one within tol_um.
            import frame_shift as FS
            fo = FS.origin_of(old_raw)
            try:
                tb0 = ident_fn(FS.origin_of(old_raw)[0], tn)
            except Exception as e:  # noqa: BLE001
                tb0 = None
                skipped.append(f"{tn}: frame identity not built ({type(e).__name__}); rebuilt shifted base used")
            if tb0:
                tb = frame_ident(tb0, fo, tn, dx)
        depth_delta = [frame_depth_delta(tb, tw) if (dx or fcut) else 0]
        stale = {pth: v for pth, v in same.items() if tb.get(v) != tw.get(v)}
        if not stale:
            continue
        inv = {}
        for n, idt in tw.items():
            inv.setdefault(idt, []).append(n)
        bad = []
        for pth, v in sorted(stale.items()):
            cand = inv.get(tb.get(v), [])
            if not cand and (dx or fcut) and tb.get(v):
                got = frame_successor(tb[v], tw, depth_delta, tol_um)
                if got:
                    cand = [got]
            if len(cand) != 1:
                bad.append(f"{pth} = {v} {tb.get(v)}: {len(cand)} NEW relay(s) of that identity")
                continue
            keys = pth.split("/")
            _set(new_raw["partition_types"][tn], keys, cand[0])
            out.append(dict(type=tn, path=pth, old=v, new=cand[0], identity=[str(x) for x in tb.get(v) or ()]))
        if bad and not strict:
            skipped.append(f"{tn}: identity pass left {len(bad)} reference(s) as reset_resel chose them: " + "; ".join(bad[:3]))
        elif bad:
            raise RemapError(f"{tn}: identity remap cannot place {len(bad)} reference(s) (needs a plan row): " + "; ".join(bad[:4]))
    return out


def bound_old_tree(tn, t_old, bound_rtl=None):
    """BOUND-TREE: the reset relays type dict t_old was BOUND with, as far as the plan references them.  -> (source, tree) or
    None.  source 'bound_rtl': the bound body <bound_rtl>/s81p_<tn>.sv | <tn>.sv holds every referenced name (the tree the bind
    of record emitted); 'anchor': clock.reset_tree_anchor holds every referenced name (recorded on the bound tree: depth + site
    of the referenced relays only, which is all the anchor step reads).  A partial source is never used (fail over, not mix)."""
    names = {c[k] for c, k in RA.refs(t_old)}
    if not names:
        return None
    if bound_rtl:
        for fn in (f"s81p_{tn}.sv", f"{tn}.sv"):
            f = Path(bound_rtl) / fn
            if f.is_file():
                bt = RA.bound_tree(f.read_text())
                if bt and names <= {r["q"] for r in bt["relays"]}:
                    return "bound_rtl", bt
                break
    rows = ((t_old.get("clock") or {}).get(RA.KEY) or {}).get("relays") or {}
    if names <= set(rows):
        return "anchor", {"relays": [dict(q=q, depth=int(v["depth"]), xy=list(v["xy"])) for q, v in sorted(rows.items())]}
    return None


RSTNODE = re.compile(r"^(rst_n_t\d+|rst_rl_\d+)$")


def _rn_cls(n):
    return "rst_n_t" if n.startswith("rst_n_t") else "rst_rl"


def _rn_finals(t):
    """{branch index: final stage original} of the type's landing_raw_branches whose final is a tap reset node rst_n_t<i>"""
    out = {}
    for i, b in enumerate(((t.get("clock") or {}).get("landing_raw_branches")) or []):
        st = b.get("stages") or []
        if st and isinstance(st[-1].get("original"), str) and st[-1]["original"].startswith("rst_n_t"):
            out[i] = st[-1]["original"]
    return out


def rstnode_old_key(old_raw, new_raw, tn):
    """the OLD plan type a NEW type's reset nodes are compared with: the same name, else its base_type, else the name with
    R8 / clone suffixes stripped (R8SPLIT clones); None when OLD has none"""
    ot, nt = old_raw["partition_types"], new_raw["partition_types"]
    if tn in ot:
        return tn
    for b in ((nt[tn] or {}).get("base_type"), re.sub(r"(__r8[0-9a-f]{8}|__cl[0-9a-f]{8})+$", "", tn)):
        if b and b in ot:
            return b
    return None


def rstnode_map(t_old, t_new, old_tree, new_tree, tol_um=1.0):
    """LANDREMAP-RSTNODE (11-23, FABLE-RC-KV; rule of ROWS_KV-RSTNAME-REMAP a84045c95c5c): a die grow / re-floor renumbers
    the tap reset nodes rst_n_t<i> of the re-solved reset tree, while a landing_raw_branches FINAL names one literally (the
    consumer's reset equation; bind-fatal 'origin reset phase/equation differs').  Identity = site + kind: a final that names
    at the same branch index the same rst_n_t<i> as OLD and whose NEW site is not its OLD site (OLD xy, or OLD xy + the
    type's outline growth dx / dy) is renamed to the unique NEW node of the same class and kind at the OLD site (tol_um).
    Names already renamed since OLD are kept.  old_tree / new_tree: reset trees {relays: [{q, d, xy, kind}]}.
    -> ({branch index: (old name, new name)}, [unresolved rows])"""
    of, nf = _rn_finals(t_old), _rn_finals(t_new)
    old = {r["q"]: r for r in old_tree.get("relays") or []}
    new = {r["q"]: r for r in new_tree.get("relays") or []}
    ow, nw = t_old.get("outline_um") or [0, 0], t_new.get("outline_um") or [0, 0]
    dx, dy = float(nw[0]) - float(ow[0]), float(nw[1]) - float(ow[1])
    shifts = sorted({(0.0, 0.0), (dx, 0.0), (0.0, dy), (dx, dy)})

    def at(r, xy):
        return abs(float(r["xy"][0]) - xy[0]) + abs(float(r["xy"][1]) - xy[1]) <= tol_um
    mp, bad, memo = {}, [], {}
    for i, n in sorted(nf.items()):
        if of.get(i) != n or n not in old:
            continue
        if n in memo:
            if memo[n]:
                mp[i] = (n, memo[n])
            continue
        memo[n] = None
        o = old[n]
        sites = [(float(o["xy"][0]) + a, float(o["xy"][1]) + b) for a, b in shifts]
        if n in new and new[n].get("kind") == o.get("kind") and any(at(new[n], s) for s in sites):
            continue
        cand = sorted({m for m, r in new.items() if _rn_cls(m) == _rn_cls(n) and r.get("kind") == o.get("kind")
                       and any(at(r, s) for s in sites)})
        if len(cand) != 1:
            bad.append(dict(branch=i, name=n, old_xy=list(o["xy"]), candidates=cand[:4]))
            continue
        memo[n] = cand[0]
        mp[i] = (n, cand[0])
    return mp, bad


RINGFIN = re.compile(r"^cland_reset_\w+$")


def ring_nodes(raw, tn, geom=None):
    """{input ring band: rst_n_t<i>} of type tn, by the bind's own rule (clock_landings ring relay: the band's receiver face centre
    -> origin_raw.band_face_xy, geom = the landing sidecar's collector.types[tn].bus_geometry -> the nearest ring tap of
    clock_landings.ring_taps).  Bands without face geometry (monitor_<k>) are absent.  raw = the plan dict."""
    import clock_landings as CL
    import origin_raw as OR
    t = raw["partition_types"][tn]
    taps = CL.ring_taps(raw, tn)
    out = {}
    for b in sorted(((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {}):
        r = OR.band_reset_site(t, b, taps, geom)
        if r is not None:
            out[b] = f"rst_n_t{r[0]}"
    return out


def ring_parents(raw, tn, tree, geom=None):
    """C-RESETCHAIN (KV-INTEG 12-05): {cland_reset_<band>: tree relay Q on its D}.  The landing ring reset relay u_cland_rst_<band>
    is emitted by the bind with .d = the D of the START-gated tap relay rst_n_t<i> of the band's nearest ring tap (clock_landings
    'Copy the nearest tap's raw reset relay at the SAME parent/depth'), so the literal predecessor of a landing_raw_branches stage
    'cland_reset_<band>' is that tree relay.  Measured on KV m1 c4831ba76411 (bind: kv3_hgi rst_rl_197, kv3_hgi_v1__cl141fc26e
    rst_rl_101) and on the bound base plan 5974a7f6a577 (5 of 5 kv3_hgi* ring-final types)."""
    new = {r["q"]: r for r in tree.get("relays") or []}
    return {f"cland_reset_{b}": new[n]["d"] for b, n in ring_nodes(raw, tn, geom).items() if n in new and new[n].get("d")}


def rstnode_apply(t_new, mp, new_tree, ring=None):
    """rename the landing_raw_branches finals through mp {branch index: (old, new)}, then rebuild each branch whose final is a node of new_tree from
    that final by walking the NEW D links back over the same number of stages (base = the next D): every stage then meets
    the bind's literal-predecessor rule on the solved tree.  Stage sites are kept; a branch on a landing-side relay
    (cland_reset_<bus>) or another non-tree name is never touched, unless ring = {cland_reset_<band>: tree Q on its D}
    (ring_parents) names its final: then the chain is walked back from that D the same way (C-RESETCHAIN: the row-side
    geometric walks left KV kv3_hgi* ring-final branches on a sibling subtree, strict bind EMIT 'D != literal predecessor').
    -> (changes, unresolved)"""
    new = {r["q"]: r for r in new_tree.get("relays") or []}
    ring = ring or {}
    ch, bad = [], []
    for i, b in enumerate(((t_new.get("clock") or {}).get("landing_raw_branches")) or []):
        stg = b.get("stages") or []
        if not stg:
            continue
        fin = stg[-1].get("original")
        if i in mp and fin == mp[i][0]:
            stg[-1]["original"] = fin = mp[i][1]
        ringfin = isinstance(fin, str) and fin in ring and bool(RINGFIN.match(fin))
        if not isinstance(fin, str) or not (RSTNODE.match(fin) or ringfin) or any(
                not (isinstance(s.get("original"), str) and RSTNODE.match(s["original"])) for s in stg[:-1]):
            continue
        if not ringfin and fin not in new:
            bad.append(dict(branch=i, name=b.get("name"), final=fin, why="final not in the NEW tree"))
            continue
        chain, q = [fin], fin
        for k in range(len(stg)):
            q = ring[fin] if (ringfin and k == 0) else (new[q].get("d") if q in new else None)
            if q is None:
                break
            chain.append(q)
        if len(chain) != len(stg) + 1:
            bad.append(dict(branch=i, name=b.get("name"), final=fin, why="chain reaches the root"))
            continue
        chain.reverse()
        was = [b.get("base")] + [s.get("original") for s in stg]
        if was != chain:
            b["base"] = chain[0]
            for s, q in zip(stg, chain[1:]):
                s["original"] = q
            ch.append(dict(branch=i, name=b.get("name"), was=was, now=chain))
    return ch, bad


def rstnode_old_tree(t_old, tn_old, old_raw, tree_fn, need):
    """the OLD reset tree: the OLD type's stored landing_contract.collector_tree (the tree it was published / bound with)
    when it carries every needed name, else tree_fn(old_raw, tn_old)"""
    st = ((t_old.get("clock") or {}).get("landing_contract") or {}).get("collector_tree") or {}
    if need <= {r.get("q") for r in st.get("relays") or [] if r.get("xy") is not None}:
        return st
    return tree_fn(old_raw, tn_old)


def rstnode_plan(old_raw, new_raw, names, tree_fn, tol_um=1.0):
    """rule 1 maps of every type (see rstnode_map).  -> ({type: {branch: (old, new)}}, {type: new tree}, unresolved, skipped)"""
    maps, trees, bad, skipped = {}, {}, [], []
    for tn in names:
        t_new = new_raw["partition_types"][tn]
        if not isinstance(t_new, dict) or t_new.get("hard") or not ((t_new.get("clock") or {}).get("landing_raw_branches")):
            continue
        ok = rstnode_old_key(old_raw, new_raw, tn)
        try:
            trees[tn] = tree_fn(new_raw, tn)
        except Exception as e:  # noqa: BLE001
            skipped.append(f"{tn}: reset-node pass skipped (NEW reset tree not built: {type(e).__name__})")
            continue
        if ok is None:
            continue
        t_old = old_raw["partition_types"][ok]
        nf, of = _rn_finals(t_new), _rn_finals(t_old)
        need = {n for i, n in nf.items() if of.get(i) == n}
        if not need:
            continue
        try:
            otree = rstnode_old_tree(t_old, ok, old_raw, tree_fn, need)
        except Exception as e:  # noqa: BLE001
            skipped.append(f"{tn}: reset-node rule 1 skipped (OLD reset tree not built: {type(e).__name__})")
            continue
        mp, b = rstnode_map(t_old, t_new, otree, trees[tn], tol_um)
        if mp:
            maps[tn] = mp
        bad += [dict(type=tn, **x) for x in b]
    return maps, trees, bad, skipped


def rstnode_old_view(old_raw, maps):
    """OLD plan view whose landing_raw_branches finals carry the rule-1 names (reset_resel walks UP from the OLD final):
    only the touched types are copied"""
    if not maps:
        return old_raw
    import copy as _copy
    v = dict(old_raw)
    v["partition_types"] = dict(old_raw["partition_types"])
    for tn, mp in maps.items():
        if tn not in v["partition_types"]:
            continue
        t = v["partition_types"][tn] = _copy.deepcopy(old_raw["partition_types"][tn])
        for i, b in enumerate(((t.get("clock") or {}).get("landing_raw_branches")) or []):
            st = b.get("stages") or []
            if st and i in mp and st[-1].get("original") == mp[i][0]:
                st[-1]["original"] = mp[i][1]
    return v


def rstnode_finish(new_raw, maps, trees, rec):
    """apply rule 1 + rule 2 on every type of trees; fill rec['rstnodes'] / rec['rstnode_unresolved']"""
    for tn in sorted(trees):
        ch, bad = rstnode_apply(new_raw["partition_types"][tn], maps.get(tn, {}), trees[tn])
        mp = maps.get(tn, {})
        if ch or mp:
            rec["rstnodes"].append(dict(type=tn, renames=dict(sorted({a: b for a, b in mp.values()}.items())),
                                        finals_renamed=len(mp), chains=ch))
        rec["rstnode_unresolved"] += [dict(type=tn, **x) for x in bad]


def resel_resets(old_raw, new_raw, names, plan_dir):
    """default reset step: street_rule.reset_resel (exports, pin sources, START stages, local resets by role + depth +
    nearest old site).  -> {type: record}; mutates new_raw."""
    import street_rule
    return street_rule.reset_resel(old_raw, new_raw, names, Path(plan_dir) / "die_plan.json")


def rerecord_anchors(old_raw, new_raw, names, root, tree_fn, relay_um_fn):
    """RESET-ANCHOR-REMAP (TAP-GRID-R5 11-22): a type that carries clock.reset_tree_anchor and whose relay references this
    pass rewrote (or that references a name its anchor does not carry) gets its anchor re-recorded on the NEW reset tree,
    in the same pass as the names.  Otherwise the bind's reset_anchor.resolve fails closed on every remapped name
    ("reset_tree_anchor lacks referenced relay(s) rst_rl_N: re-record the anchor": 99 QC types after the V3 tap rows).
    A type whose names are unchanged and all anchored keeps its anchor byte-identical.  -> [type]"""
    out = []
    for tn in names:
        t_old, t_new = old_raw["partition_types"][tn], new_raw["partition_types"][tn]
        a = (t_new.get("clock") or {}).get(RA.KEY)
        if not a or not RA.refs(t_new):
            continue
        now = [c[k] for c, k in RA.refs(t_new)]
        was = [c[k] for c, k in RA.refs(t_old)]
        if now == was and set(now) <= set((a.get("relays") or {})):
            continue
        tol = float(a.get("tol_um") or 0) or relay_um_fn()
        t_new["clock"][RA.KEY] = RA.record(t_new, tree_fn(new_raw, tn), root, tol)
        out.append(tn)
    return out


def write_origin_raw(new_raw, names, plan_dir=None):
    """KV-SINKBINS 11-25: record clock.landing_origin_raw for each type with landing_raw_branches, from the SAME function the bind uses
    (origin_raw.pick_origin_raw over origin_raw.plan_candidates = band_face_xy / nearest_tap extracted from clock_landings), and point
    the branch finals that ended on the type's old origin node at it.  -> {type: {"origin_raw", "how", "was", "finals"}}"""
    import clock_landings as CL
    import origin_raw as OR
    out = {}
    for tn in names:
        t = new_raw["partition_types"][tn]
        ck = t.get("clock") or {}
        brs = ck.get("landing_raw_branches") or []
        if not brs or not t.get("outline_um"):
            continue
        taps = CL.ring_taps(new_raw, tn)
        cands = OR.plan_candidates(t, taps)
        raw, how = OR.pick_origin_raw(cands, CL.plan_origin_xy(t), None,
                                      fallback=[(f"rst_n_t{i}", tuple(xy)) for i, xy in enumerate(taps)])
        if raw is None:
            out[tn] = dict(origin_raw=None, how=how)
            continue
        old = next((b["stages"][-1].get("original") for b in brs if "origin" in (b.get("consumers") or []) and b.get("stages")), None)
        n = 0
        for b in brs:
            st = b.get("stages") or []
            if old and st and st[-1].get("original") == old and old != raw:
                st[-1]["original"] = raw
                n += 1
        ck[OR.KEY] = raw
        out[tn] = dict(origin_raw=raw, how=how, was=old, finals=n)
    return out


def _remap_plan(old_raw, new_raw, root, plan_dir, types=None, keep_anchor=False, tree_fn=None, groups_fn=None, tol_um=None,
               ported_fn=RA.ported, resets="resel", resel_fn=None, adopt=True, keep_xy=True, max_um=405.0, ident_fn=None,
               bound_rtl=None, bound_old=True, tol_allow=None, plan_sha12=None):
    """rewrite new_raw in place.  resets: 'resel' (street_rule.reset_resel: raw exports, pin sources, START stages, local
    resets) or 'anchor' (reset_anchor record on the OLD tree + resolve on the NEW tree: START stages / local resets only).
    tree_fn(raw, tn) -> reset tree (anchor mode), groups_fn(raw, tn) -> tap groups, resel_fn(old, new, names, dir):
    injectable for tests.  bound_old (default): anchor mode takes the OLD identity from bound_old_tree (bound_rtl DIR / the OLD
    plan's reset_tree_anchor) before tree_fn(old_raw, tn); receipt old_tree = {type: source}.
    ANCHOR-TOL-ALLOW 12-22 (COORD A1): anchor mode takes the tolerance from the BASE plan; the CANDIDATE plan's own anchor tol_um counts ONLY for a
    (type, tol, plan sha12) triple of tol_allow (the parsed hub list, anchor_tol_allow.parse / load_hub; plan_sha12 = the candidate plan FILE's) -- see anchor_tol_allow.  -> receipt dict."""
    import schema
    plans = {}

    def plan(raw):
        if id(raw) not in plans:
            plans[id(raw)] = schema.Plan(raw, Path(plan_dir) / "die_plan.json")
        return plans[id(raw)]
    if groups_fn is None:
        groups_fn = lambda raw, tn: tap_groups(plan(raw), tn)  # noqa: E731
    rec = dict(resets=[], taps=[], skipped=[], adopted={}, anchors=[], identity=[], resel_fallback={}, old_tree={},
               rstnodes=[], rstnode_unresolved=[])

    def _tree_fn():
        if tree_fn is not None:
            return tree_fn
        import reset_tree as RT
        return lambda raw, tn: RT.for_type(plan(raw), tn)

    def _relay_um():
        import reset_tree as RT
        return RT.relay_um(plan(new_raw))
    names = [tn for tn in new_raw["partition_types"] if (not types or tn in types) and tn in old_raw["partition_types"]]
    # LANDREMAP-RSTNODE: the reset-node pass also covers NEW-only types (R8 / clone splits) through their OLD base type
    rn_names = names + [tn for tn in new_raw["partition_types"] if (not types or tn in types) and tn not in old_raw["partition_types"]
                        and rstnode_old_key(old_raw, new_raw, tn) is not None]

    def _rstnode_plan():
        maps, trees, bad, sk = rstnode_plan(old_raw, new_raw, rn_names, _tree_fn())
        rec["rstnode_unresolved"] += bad
        rec["skipped"] += sk
        return maps, trees
    if resets == "rstnode":                             # LANDREMAP-RSTNODE: the reset-node pass alone
        maps, trees = _rstnode_plan()
        rstnode_finish(new_raw, maps, trees, rec)
        rec["anchors"] = rerecord_anchors(old_raw, new_raw, names, root, _tree_fn(), _relay_um)
        return rec
    if adopt:
        for tn in names:
            ad = adopt_by_key(old_raw["partition_types"][tn], new_raw["partition_types"][tn])
            if ad:
                rec["adopted"][tn] = ad
    # taps first: the reset tree of the NEW plan reads the tap table, not the names, so the order is free; the tap
    # rewrite must precede reset_resel only in that its trees must build (landing source ports are validated at gen)
    for tn in names:
        t_new = new_raw["partition_types"][tn]
        if not tap_refs(t_new):
            continue
        ck = t_new.get("clock") or {}
        if ck.get("tap_mode") != "density":
            rec["skipped"].append(f"{tn}: tap_mode {ck.get('tap_mode')!r} (names are plan-defined)")
            continue
        g_old, g_new = groups_fn(old_raw, tn), groups_fn(new_raw, tn)
        need = {c[k] for c, k in tap_refs(t_new)}
        if ck.get("tap_follow_cores"):
            at = export_taps(plan(new_raw), tn) if export_pins(t_new) else None
            rows, exports = follow_remap(tn, old_raw["partition_types"][tn], t_new, g_old, g_new, at)
            rec.setdefault("tap_follow_cores", []).append(tn)
            rec.setdefault("export_sources", []).append(dict(type=tn, pins=exports))
            if rows:
                rec["taps"].append(dict(type=tn, remaps=rows))
            continue
        # LANDREMAP-FRESHTAP-1125 (KV A5t8 normalize rc 3, kv3_sys_SD clk_t11): a reference to a tap that the NEW plan adds
        # itself (clock.added_taps, a name absent from the OLD tap table, present in the NEW one) was written by the row
        # against the new tap: keep it as is.  Any other unknown name still fails closed (remap_type_taps).
        added = {a.get("name") for a in ck.get("added_taps") or [] if isinstance(a, dict)}
        fresh = sorted(n for n in need if n not in g_old and n in g_new and n in added)
        try:  # KVC1-NAME: name the type
            m = match_taps(g_old, g_new, float(ck.get("tap_radius_um", 200.0)), need=need - set(fresh))
        except RemapError as e:
            raise RemapError(f"{tn}: {e}") from e
        for n in fresh:
            m.setdefault(n, (n, 0.0, 0))
        if fresh:
            rec.setdefault("fresh_taps", []).append(dict(type=tn, names=fresh))
        rows = remap_type_taps(tn, t_new, m)
        if rows:
            rec["taps"].append(dict(type=tn, remaps=rows))
    if ident_fn is None:
        ident_fn = lambda raw, tn: relay_identity_map(_tree_fn()(raw, tn))  # noqa: E731
    rn_maps, rn_trees = _rstnode_plan()
    if resets == "identity":                            # PORTPAD-1122: identity pass only
        rec["identity"] = identity_remap(old_raw, new_raw, names, ident_fn, tol_um=tol_um)
        rstnode_finish(new_raw, rn_maps, rn_trees, rec)
        rec["anchors"] = rerecord_anchors(old_raw, new_raw, names, root, _tree_fn(), _relay_um)
        return rec
    if resets == "resel":
        import copy as _copy
        fn = resel_fn or resel_resets
        keep = {tn: _xy_snapshot(new_raw["partition_types"][tn]) for tn in names} if keep_xy else {}
        pre = {tn: _copy.deepcopy(new_raw["partition_types"][tn]) for tn in names}
        # LANDREMAP-RSTNODE: reset_resel walks UP from the OLD final; hand it the rule-1 names
        out = fn(rstnode_old_view(old_raw, rn_maps), new_raw, [tn for tn in names], plan_dir)
        for tn, r in list(out.items()):                 # PORTPAD-1122: a type reset_resel refuses goes to the identity pass alone
            if r.get("error") and tn in pre and "non-tree stage" in str(r["error"]):
                new_raw["partition_types"][tn] = pre[tn]
                rec["resel_fallback"][tn] = str(r["error"])[:300]
                del out[tn]
        for tn in names:
            if keep_xy:
                far = _xy_restore(new_raw["partition_types"][tn], keep[tn], max_um)
                if far:
                    raise RemapError(f"{tn}: kept pin site is farther than {max_um:g} um from its re-selected relay: " + "; ".join(far[:5]))
        for tn, r in sorted(out.items()):
            if r.get("error"):
                raise RemapError(f"{tn}: reset_resel: {r['error']}")
            rec["resets"].append(dict(type=tn, **r))
        try:
            rec["identity"] = identity_remap(old_raw, new_raw, [tn for tn in names if tn in rec["resel_fallback"]], ident_fn, tol_um=tol_um)
            # A successful anchored START/local pick is authoritative even if
            # its generated name also happens to survive the tree edit.
            preserve = {tn: set(r.get("anchored_paths", ())) for tn, r in out.items()}
            rec["identity"] += identity_remap(old_raw, new_raw, [tn for tn in names if tn not in rec["resel_fallback"]], ident_fn,
                                              strict=False, skipped=rec["skipped"], preserve_paths=preserve, tol_um=tol_um)
        except RemapError as e:
            fb = "; ".join(f"{k}: reset_resel {v}" for k, v in rec["resel_fallback"].items())
            raise RemapError(str(e) + (f" (after {fb})" if fb else "")) from e
        rstnode_finish(new_raw, rn_maps, rn_trees, rec)
        rec["anchors"] = rerecord_anchors(old_raw, new_raw, names, root, _tree_fn(), _relay_um)
        return rec
    tree_fn = _tree_fn()
    for tn in names:
        t_old, t_new = old_raw["partition_types"][tn], new_raw["partition_types"][tn]
        if not RA.refs(t_new):
            continue
        if [c[k] for c, k in RA.refs(t_old)] != [c[k] for c, k in RA.refs(t_new)]:
            raise RemapError(f"{tn}: OLD and NEW plans reference different relay names; remap needs the same event base")
        tol = tol_um or float(((t_old.get("clock") or {}).get(RA.KEY) or {}).get("tol_um") or 0) or None
        if tol is None:
            import reset_tree as RT
            tol = RT.relay_um(plan(old_raw))
        cand_tol = ((t_new.get("clock") or {}).get(RA.KEY) or {}).get("tol_um")       # the candidate's own anchor tolerance, read BEFORE the record below overwrites that anchor
        base_tol = tol
        tol, note = AT.effective_tol(tn, base_tol, cand_tol, plan_sha12, tol_allow)
        if note:
            rec.setdefault("anchor_tol_allow", []).append(dict(type=tn, was=base_tol, now=tol, note=note))
        src = bound_old_tree(tn, t_old, bound_rtl) if bound_old else None
        rec["old_tree"][tn] = src[0] if src else "rebuilt"
        t_new["clock"][RA.KEY] = RA.record(t_new, src[1] if src else tree_fn(old_raw, tn), root, tol)
        r = RA.resolve(tn, t_new, tree_fn(new_raw, tn), root, ported_fn)
        if r and r["remaps"]:
            rec["resets"].append(r)
        if not keep_anchor:
            del t_new["clock"][RA.KEY]
            if (t_old.get("clock") or {}).get(RA.KEY):
                # an allowlisted raise stays on the written anchor: the bind reads THIS key (reset_anchor.resolve), so gate and bind judge the same tolerance
                t_new["clock"][RA.KEY] = dict(t_old["clock"][RA.KEY], tol_um=tol) if note else t_old["clock"][RA.KEY]
    rstnode_finish(new_raw, rn_maps, rn_trees, rec)
    rec["anchors"] = rerecord_anchors(old_raw, new_raw, names, root, tree_fn, _relay_um)
    return rec


RELAY = re.compile(r"^rst_rl_(\d+)$")


def retarget_tap_group(new_raw, rec):
    """C-CA-FARSTRAP-UNSEEN / P-TAPGROUP-RELAYNAME (HEAD-INT-R3 11-27): clock.tap_group names relay instances by substring
    (re / follow_re regex alternatives, fixed_taps keys: u_rrl_<k>).  A relay renamed rst_rl_<a> -> rst_rl_<b> (receipt resets[].remaps
    and identity[]) moves its u_rrl_<a> instance to u_rrl_<b>; the group followed by hand twice (host_w 139 -> 179).  Rewritten in one
    simultaneous pass per type (a swap a<->b cannot chain).  -> [{type, field, old, new}] under rec[tap_group]"""
    ren = {}
    for r in rec.get("resets") or []:
        for m in r.get("remaps") or []:
            ren.setdefault(r["type"], {})[m["name"]] = m["to"]
    for r in rec.get("identity") or []:
        ren.setdefault(r["type"], {})[r["old"]] = r["new"]
    out = []
    for tn, mp in sorted(ren.items()):
        tg = ((new_raw["partition_types"].get(tn) or {}).get("clock") or {}).get("tap_group")
        mp = {RELAY.match(a).group(1): RELAY.match(b).group(1) for a, b in mp.items() if RELAY.match(a) and RELAY.match(b) and a != b}
        if not tg or not mp:
            continue
        pat = re.compile(r"\bu_rrl_(%s)(?!\d)" % "|".join(sorted(mp, key=len, reverse=True)))
        sub = lambda x: pat.sub(lambda m: "u_rrl_" + mp[m.group(1)], x)  # noqa: E731
        for f in ("re", "follow_re"):
            if isinstance(tg.get(f), str) and sub(tg[f]) != tg[f]:
                out.append(dict(type=tn, field=f, old=tg[f], new=sub(tg[f])))
                tg[f] = sub(tg[f])
        if isinstance(tg.get("fixed_taps"), dict):
            new_ft = {sub(k): v for k, v in tg["fixed_taps"].items()}
            if list(new_ft) != list(tg["fixed_taps"]):
                out.append(dict(type=tn, field="fixed_taps", old=list(tg["fixed_taps"]), new=list(new_ft)))
                tg["fixed_taps"] = new_ft
    return out


def remap_plan(old_raw, new_raw, root, plan_dir, types=None, *a, origin_raw=False, **kw):
    """_remap_plan, then (origin_raw=True, CLI --origin-raw) record clock.landing_origin_raw (write_origin_raw) -> receipt with receipt['origin_raw']"""
    rec = _remap_plan(old_raw, new_raw, root, plan_dir, types, *a, **kw)
    rec["tap_group"] = retarget_tap_group(new_raw, rec)
    if origin_raw:
        names = [tn for tn in new_raw["partition_types"] if (not types or tn in types) and tn in old_raw["partition_types"]]
        rec["origin_raw"] = write_origin_raw(new_raw, names, plan_dir)
    return rec


def cli_tol_allow(new_path):
    """-> (rows, plan_sha12) for the CLI: the hub's ANCHOR-TOL-ALLOW list (a fixed hub path, empty on every other host; no flag, no environment variable) and the sha12 of the CANDIDATE plan file"""
    import hashlib
    import time
    return AT.load_hub(time.time()), hashlib.sha256(Path(new_path).read_bytes()).hexdigest()[:12]


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("out")
    ap.add_argument("--types", default="")
    ap.add_argument("--root", default=None, help="repository tree of the plans (default $OT_REPO_ROOT, else the tool checkout); "
                                              "repository-relative plan inputs (sink bins ...) resolve there (REPO-ROOT-1123)")
    ap.add_argument("--receipt")
    ap.add_argument("--keep-anchor", action="store_true")
    ap.add_argument("--move-pins", action="store_true", help="let reset_resel move export rows / landing pins onto the relay (default: rename only, pin sites kept)")
    ap.add_argument("--no-adopt", action="store_true", help="do not take stale compose names from OLD by key first")
    ap.add_argument("--resets", choices=["resel", "anchor", "identity", "rstnode"], default="resel",
                    help="resel (default; then the identity pass), anchor, identity = the PORTPAD-1122 identity pass alone, or "
                         "rstnode = the LANDREMAP-RSTNODE tap reset node pass alone (every mode runs it last)")
    ap.add_argument("--bound-rtl", help="rtl/ of the bind of record of OLD_PLAN: anchor mode reads the OLD relay depth + site there "
                                        "(then from OLD_PLAN's reset_tree_anchor; the rebuilt OLD tree is the last resort)")
    ap.add_argument("--origin-raw", action="store_true", help="record clock.landing_origin_raw (origin_raw.pick_origin_raw, the bind's own rule) and re-point the raw branch finals")
    ap.add_argument("--rebuilt-old", action="store_true", help="anchor mode: ignore the bound tree, rebuild the OLD tree (pre 11-22 behaviour)")
    a = ap.parse_args(argv[1:])
    import os
    if a.root:                       # REPO-ROOT-1123: rt tools on a plan tree -- every repo-relative input resolves under --root
        os.environ["OT_REPO_ROOT"] = str(Path(a.root).resolve())
    a.root = a.root or os.environ.get("OT_REPO_ROOT") or str(Path(__file__).resolve().parents[2])
    old = json.loads(Path(a.old).read_text())
    new = json.loads(Path(a.new).read_text())
    tol_allow, plan_sha12 = cli_tol_allow(a.new)
    rec = remap_plan(old, new, a.root, Path(a.new).parent, set(filter(None, a.types.split(","))), a.keep_anchor,
                     resets=a.resets, adopt=not a.no_adopt, keep_xy=not a.move_pins, bound_rtl=a.bound_rtl, bound_old=not a.rebuilt_old, origin_raw=a.origin_raw,
                     tol_allow=tol_allow, plan_sha12=plan_sha12)
    Path(a.out).write_text(json.dumps(new, indent=1, ensure_ascii=False) + "\n")
    if a.receipt:
        Path(a.receipt).write_text(json.dumps(rec, indent=1) + "\n")
    nr = sum(len(r.get("remaps", r.get("exports", []))) + len(r.get("raw", [])) for r in rec["resets"])
    nt = sum(len(r["remaps"]) for r in rec["taps"])
    for tn, ad in rec["adopted"].items():
        print(f"  adopted by key {tn}: {len(ad)} name(s)")
    nr += len(rec.get("identity") or [])
    print(f"landing_remap: {nr} relay name(s), {nt} tap name(s) rewritten; skipped {len(rec['skipped'])}; "
          f"reset anchors re-recorded {len(rec.get('anchors') or [])}; tap reset nodes: "
          f"{sum(r['finals_renamed'] for r in rec.get('rstnodes') or [])} final(s) renamed, "
          f"{sum(len(r['chains']) for r in rec.get('rstnodes') or [])} raw-branch chain(s) rebuilt, "
          f"{len(rec.get('rstnode_unresolved') or [])} unresolved")
    for tn_, r_ in (rec.get("origin_raw") or {}).items():
        print(f"  origin_raw {tn_}: {json.dumps(r_)}")
    for r in rec["resets"]:
        print(f"  reset {r['type']}: " + json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in r.items() if k != 'type'}))
        for where, name in (r["kept"] if isinstance(r.get("kept"), list) else []):   # anchor-mode receipts carry kept = a count
            print(f"  kept {r['type']}: {where} = {name} (not a relay of the OLD tree)")
    for r in rec.get("anchor_tol_allow") or []:
        print(f"  ANCHOR-TOL-ALLOW {r['type']}: {r['note']}")
    if rec.get("old_tree"):
        import collections
        print("  old tree source (anchor mode): " + json.dumps(dict(collections.Counter(rec["old_tree"].values()))))
    for tn, e in rec.get("resel_fallback", {}).items():
        print(f"  reset {tn}: reset_resel refused ({e[:160]}); identity pass only")
    for r in rec.get("identity") or []:
        print(f"  identity {r['type']}: {r['path']} {r['old']} -> {r['new']} {tuple(r['identity'])}")
    for r in rec.get("rstnodes") or []:
        print(f"  rstnode {r['type']}: finals renamed {r['finals_renamed']} {json.dumps(r['renames'])}, raw-branch chains rebuilt {len(r['chains'])}")
    for r in rec.get("rstnode_unresolved") or []:
        print(f"  rstnode UNRESOLVED {r['type']}: " + json.dumps({k: v for k, v in r.items() if k != 'type'}))
    for r in rec["taps"]:
        for m in r["remaps"]:
            print(f"  tap {r['type']}: {m['name']} -> {m['to']} ({m['moved_um']} um, {m['shared_sinks']} shared sinks)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
