#!/usr/bin/env python3
"""reanchor_grown.py (UNREVIEWED first version, COORD 12-23): re-anchor the reset relays a GROWN type's START transport / local resets reference.

On a grown outline the bind builds a different reset tree: the relays the plan names (clock.landing_reader_start / landing_writer_start /
landing_local_resets, recorded in clock.reset_tree_anchor with depth + site) may have no relay of the same depth within the 300 um site
tolerance (c1x t4: nearest 1056 um; c3x 1071 um), so reset_anchor.resolve refuses. Inside the block being rebuilt the relay may be chosen
freely (COORD ruling); the DEPTH may not change (the copy releases at depth D, the consumer's edge must not move). This tool:

  1. builds the reset tree of the grown type as the bind does (reset_tree.for_type);
  2. for every referenced relay: keeps it when a relay of that name has the same depth and site, else re-points the reference to the NON-PORTED
     relay of the SAME depth nearest to the old site, with no distance limit (the same pick as reset_anchor.resolve, tolerance lifted);
  3. records the new anchor set (reset_anchor.record) in the output plan; the old tolerance stays;
  4. prints the table (SHARED marks a relay now taken by two old references, which were two relays before): reference path, old relay (name, depth, site), new relay (name, depth, site), moved um;
  5. STOPS (exit 1, nothing written) when several landings collapse onto one relay or a landing moves more than the tolerance (COORD 12-23:
     a stand-in relay at the old site is the remedy, not built yet; --allow-shared=<landing paths> with --reason is the only override and is
     written into clock.reset_tree_anchor_notes), and when a referenced relay's depth has no relay in the new tree (the pick is per depth, so the depth
     of every reference is the old one by construction).

NOT DONE in this version: the table of landings in OTHER blocks that depend on a relay of this type, and stand-in relays for routed
neighbours (they need the plan field that names a relay of this type from another block, not yet identified). The output line
`CROSS-BLOCK NOT CHECKED` says so on every run: a row from this tool is not checked against routed neighbours.

    reanchor_grown.py PLAN TYPE OUT [--root=R] [--table=FILE] [--standins [--waypoints]] [--allow-depth[=N]] [--allow-shared=PATH,PATH --reason=TEXT]      exit 0 written, 1 stopped, 2 usage"""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def _man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


SITE_STEP = 1.08            # common multiple of the 0.054 x 0.27 site grid; the 50 um nudge search walks this lattice
NUDGE_UM = 50.0


def _set_path(t, path, val):
    """path spelled like reset_anchor.ref_paths ('clock/landing_local_resets/0/raw'), relative to the type dict t"""
    o = t
    parts = path.split("/")
    for k in parts[:-1]:
        o = o[int(k)] if isinstance(o, list) else o[k]
    o[int(parts[-1]) if isinstance(o, list) else parts[-1]] = val


def _legal(x, y, outline, clear, boxes):
    w, h = outline
    return clear <= x <= w - clear and clear <= y <= h - clear and not any(a < x < c and b < y < d for a, b, c, d in boxes)


SITE_X_UM, ROW_Y_UM = 0.054, 0.27


def _snap(want, ref):
    """want moved to the nearest point on the site grid (0.054 x 0.27 um) that passes through ref (a relay of the tree): an interpolated chain point
    keeps the residue the type already has, so the residue check sees no new class"""
    return (round(ref[0] + round((want[0] - ref[0]) / SITE_X_UM) * SITE_X_UM, 3), round(ref[1] + round((want[1] - ref[1]) / ROW_Y_UM) * ROW_Y_UM, 3))


def _site(x, y, outline, clear, boxes):
    """the old site itself, else the nearest legal point within NUDGE_UM on the site lattice; None when there is none"""
    if _legal(x, y, outline, clear, boxes):
        return [round(x, 3), round(y, 3)]
    n = int(NUDGE_UM / SITE_STEP)
    cand = sorted(((abs(i) + abs(j)) * SITE_STEP, i, j) for i in range(-n, n + 1) for j in range(-n, n + 1) if (abs(i) + abs(j)) * SITE_STEP <= NUDGE_UM)
    for _, i, j in cand:
        X, Y = x + i * SITE_STEP, y + j * SITE_STEP
        if _legal(X, Y, outline, clear, boxes):
            return [round(X, 3), round(Y, 3)]
    return None


WAYPOINT_MAX = 400          # candidate detours tried per (parent, j) when waypoints are on


def _leg_clear(a, b, boxes):
    """True when the axis-aligned leg a-b crosses no box interior"""
    (x0, y0), (x1, y1) = a, b
    lx, hx, ly, hy = min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1)
    return not any(lx < c and hx > p and ly < d and hy > q for p, q, c, d in boxes)


def _detours(pxy, target, outline, clear, boxes):
    """polylines (corner point lists, x-first legs) from pxy to target that cross no box: the L paths, then one, then two waypoints at box corners,
    the shortest first.  Corners sit 2 lattice steps outside the box, inside the outline minus `clear`."""
    off = 2 * SITE_STEP
    corners = []
    for a, b, c, d in boxes:
        for x, y in ((a - off, b - off), (a - off, d + off), (c + off, b - off), (c + off, d + off)):
            if _legal(x, y, outline, clear, boxes):
                corners.append((x, y))
    def pts(*mid, yfirst=False):
        out = [tuple(pxy)]
        for m in mid + (tuple(target),):
            if m[0] != out[-1][0] and m[1] != out[-1][1]:
                out.append((out[-1][0], m[1]) if yfirst else (m[0], out[-1][1]))      # an elbow, x first or y first
            out.append(tuple(m))
        return out
    def length(p):
        return sum(_man(p[i], p[i + 1]) for i in range(len(p) - 1))
    cands = [pts(yfirst=y) for y in (False, True)]
    cands += [pts(c, yfirst=y) for c in corners for y in (False, True)]
    near = sorted(corners, key=lambda c: _man(pxy, c) + _man(c, target))[:24]
    cands += [pts(c1, c2, yfirst=y) for c1 in near for c2 in near if c1 != c2 for y in (False, True)]
    good = [p for p in cands if all(_leg_clear(p[i], p[i + 1], boxes) and (p[i][0] == p[i + 1][0] or p[i][1] == p[i + 1][1]) for i in range(len(p) - 1))]
    good.sort(key=length)
    return good[:WAYPOINT_MAX]


def _along(poly, s):
    """the point at arc distance s along the polyline"""
    for i in range(len(poly) - 1):
        L = _man(poly[i], poly[i + 1])
        if s <= L + 1e-9:
            f = 0.0 if L == 0 else s / L
            return (poly[i][0] + (poly[i + 1][0] - poly[i][0]) * f, poly[i][1] + (poly[i + 1][1] - poly[i][1]) * f)
        s -= L
    return poly[-1]


def plan_standin(target, depth, relays, root_xy, root_net, ported, reach, outline, clear, boxes, next_n, why, waypoints=False):
    """rows [{name, xy, depth, parent, reason}] (parent chain first, the stand-in at `depth` last) for a relay at `target`, or (None, reason).
    The parent is the nearest non-ported relay of depth - j (j = 1 first, a short chain for larger j) within j hops of `reach`; a depth-0
    parent is the tree root. Every site is the target / chain point itself or the nearest legal point within 50 um."""
    best = None                                              # (per-hop um needed, j, parent q): the least a hop would have to be
    for j in range(1, depth + 1):
        pd = depth - j
        cands = [(r["xy"], r["q"]) for r in relays if int(r["depth"]) == pd and r["q"] not in ported] if pd > 0 else [(root_xy, root_net)]
        if not cands:
            continue
        pxy, pq = min(cands, key=lambda c: (_man(c[0], target), c[1]))
        need = _man(pxy, target) / j
        if best is None or need < best[0]:
            best = (need, j, pq)
        polys = [None] + (_detours(pxy, target, outline, clear, boxes) if waypoints else [])   # None = the straight line, always first
        for poly in polys:
            rows, prev_q, prev_xy = [], pq, pxy
            if poly is not None:
                tot = sum(_man(poly[k], poly[k + 1]) for k in range(len(poly) - 1))
                if tot > j * reach + 1e-9:
                    continue
            for i in range(1, j + 1):
                f = i / j
                if i == j:
                    want = target
                elif poly is None:
                    want = _snap((pxy[0] + (target[0] - pxy[0]) * f, pxy[1] + (target[1] - pxy[1]) * f), pxy)
                else:
                    want = _snap(_along(poly, tot * f), pxy)
                xy = _site(want[0], want[1], outline, clear, boxes)
                if xy is None or _man(prev_xy, xy) > reach + 1e-6:      # the 50 um nudge may have pushed a hop over the reach: try the next j
                    rows = None; break
                row = dict(name=f"rst_rl_{next_n + len(rows)}", xy=xy, depth=pd + i, parent=prev_q, reason=why)
                rows.append(row); prev_q, prev_xy = row["name"], xy
            if rows:
                return rows, None
    if best is not None and best[0] > reach + 1e-9:
        return None, (f"depth {depth} cannot be met at {list(target)}: even the best parent ({best[2]}, {best[1]} hop(s)) would need hops of "
                      f"{best[0]:.1f} um > reach {reach:g}; the site is too far from the tree for that depth")
    return None, f"no legal site chain for depth {depth} at {list(target)} within reach {reach:g} (blockages or outline)"


def reanchor(raw, tn, root, tree=None, ported_fn=None, allow_shared=(), reason=None, standins=False, reach=None, outline=None, clear=8.64, boxes=(), allow_depth=0, waypoints=False):
    """-> (new raw, table rows, error or None). tree: the grown type's reset tree (tests); default reset_tree.for_type."""
    sys.path.insert(0, HERE)
    import reset_anchor as RA
    out = copy.deepcopy(raw); t = out["partition_types"][tn]; ck = t.get("clock") or {}
    anc = ck.get(RA.KEY)
    if not anc:
        return None, [], f"{tn}: no clock.reset_tree_anchor, nothing to re-anchor"
    if tree is None:
        import reset_tree as RT, schema
        tree = RT.for_type(schema.Plan(copy.deepcopy(out)), tn)
    tol = float(anc.get("tol_um", 300.0))
    old = {p: n for p, n in RA.ref_paths(t).items()}
    rows_old = anc.get("relays") or {}
    by = {r["q"]: r for r in tree["relays"]}
    if standins:
        return _with_standins(out, tn, root, tree, ported_fn, reach, outline, clear, boxes, allow_depth, waypoints)
    anc["tol_um"] = 1e12                                      # lifted for the pick only
    kw = {} if ported_fn is None else dict(ported_fn=ported_fn)
    try:
        rc = RA.resolve(tn, t, tree, root, **kw)
    except RA.AnchorError as e:
        msg = str(e)
        if "no same-depth relay" in msg or "lacks referenced" in msg:
            return None, [], f"{tn}: cannot meet the depth: {msg}"
        raise
    new = RA.ref_paths(t); table = []
    for p, n0 in sorted(old.items()):
        n1 = new[p]; a = rows_old.get(n0, {})
        r1 = by.get(n1, {})
        table.append(dict(path=p, old=n0, old_depth=a.get("depth"), old_xy=a.get("xy"), new=n1, new_depth=int(r1["depth"]) if r1 else None,
                          new_xy=[round(float(v), 3) for v in r1["xy"]] if r1 else None, changed=n0 != n1))
    cnt = {}
    for r in table: cnt.setdefault(r["new"], set()).add(r["old"])
    for r in table:
        r["shared_with"] = sorted(cnt[r["new"]] - {r["old"]}) if r["changed"] else []       # two old relays now one
        r["moved_um"] = round(_man(r["old_xy"], r["new_xy"]), 3) if r["old_xy"] and r["new_xy"] else None
    far = [r for r in table if r["changed"] and r["moved_um"] is not None and r["moved_um"] > tol + 1e-6]
    shared = [r for r in table if r["shared_with"]]
    allowed = set(allow_shared)
    if allowed and not reason:
        return None, table, f"{tn}: --allow-shared needs --reason (it is written into the plan row)"
    shared = [r for r in shared if r["path"] not in allowed]
    if shared or far:
        why = []
        if shared: why.append(f"{len(shared)} landing(s) collapse onto a relay another landing already uses, e.g. {shared[0]['path']} -> {shared[0]['new']}")
        if far: why.append(f"{len(far)} landing(s) move more than {tol:g} um, e.g. {far[0]['path']} by {far[0]['moved_um']:.0f} um")
        return None, table, (f"{tn}: " + "; ".join(why) + ". Needs stand-in relays at the old sites (not built in this version), "
                             "or --allow-shared=<landing paths> --reason=<text> for the shared ones only")
    if allowed:
        out["partition_types"][tn]["clock"].setdefault("reset_tree_anchor_notes", {})["allow_shared"] = dict(paths=sorted(allowed), reason=reason)
    t["clock"][RA.KEY] = RA.record(t, tree, root, tol)        # the new anchor set, the old tolerance
    return out, table, None


def main(argv):
    pos = [a for a in argv if not a.startswith("--")]
    bare = [a for a in argv if a.startswith("--") and "=" not in a and a not in ("--standins", "--allow-depth", "--waypoints")]
    opts = dict(a[2:].split("=", 1) for a in argv if a.startswith("--") and "=" in a)
    if "--standins" in argv: opts["standins"] = "1"
    if "--allow-depth" in argv: opts["allow-depth"] = "8"
    if "allow-depth" in opts: opts["standins"] = "1"
    if len(pos) != 3 or bare:
        print(__doc__, file=sys.stderr); return 2
    try:
        if int(opts.get("allow-depth", 0)) < 0: raise ValueError
    except ValueError:
        print("reanchor_grown: --allow-depth needs a whole number >= 0", file=sys.stderr); return 2
    plan, tn, out = pos
    root = opts.get("root") or os.path.abspath(os.path.join(HERE, "..", ".."))
    sys.path.insert(0, HERE)
    allow = [x for x in opts.get("allow-shared", "").split(",") if x]
    kw = {}
    raw = json.load(open(plan))
    if "standins" in opts:
        import reset_tree as RT, schema
        P = schema.Plan(json.loads(json.dumps(raw))); t = raw["partition_types"][tn]
        kw = dict(standins=True, reach=RT.relay_um(P, tn), outline=tuple(t["outline_um"]), clear=RT.CLEAR_UM, boxes=RT.blockages(P.types[tn]), allow_depth=int(opts.get("allow-depth", 0)), waypoints="--waypoints" in argv)
    new, table, err = reanchor(raw, tn, root, allow_shared=allow, reason=opts.get("reason"), **kw)
    for r in table:
        if r.get("kind") == "stop":
            print(f"STOP  {r['stop']}"); continue
        print(f"{'MOVED' if r['changed'] else 'KEPT '} {r['path']}: {r['old']} (depth {r['old_depth']} @ {r['old_xy']}) -> {r['new']} (depth {r['new_depth']} @ {r['new_xy']})" + (f"  SHARED with {r['shared_with']}" if r.get("shared_with") else ""))
    if opts.get("table"): json.dump(table, open(opts["table"], "w"), indent=1)
    deeper = [r for r in table if r.get("new_depth") is not None and int(r["old_depth"]) != r["new_depth"]]
    if deeper:                                   # not written into the plan (the clock schema is closed): the consumer side must follow
        print(f"DEPTH RAISED on {len(deeper)} landing(s); block start depth = {max(r['new_depth'] for r in table)} (starts that arrive together take the largest). "
              "The consumer's fstart depth and RTL latency must follow (fstart_depth_fix.py scan):")
        for r in deeper: print(f"  {r['path']}: depth {r['old_depth']} -> {r['new_depth']}")
        print("depth_raised is written into the plan: the bind and the pre-check refuse it until each row carries rtl_declared (the matching RTL/start-depth change)")
    print("CROSS-BLOCK NOT CHECKED: landings of other blocks that depend on a relay of this type are not tabled by this version")
    if err:
        print(f"reanchor_grown: STOP {err}. Nothing written.", file=sys.stderr); return 1
    json.dump(new, open(out, "w"), sort_keys=True, indent=1)
    print(f"reanchor_grown: {sum(r['changed'] for r in table)} of {len(table)} references re-pointed -> {out}"); return 0




def _with_standins(out, tn, root, tree, ported_fn, reach, outline, clear, boxes, allow_depth=0, waypoints=False):
    """COORD 12-23: a landing keeps its relay when it still stands at its site; takes the nearest same-depth relay within the tolerance when
    that relay is free; every other landing gets its own declared stand-in relay (reset.extra_relays) at the old site. -> as reanchor()"""
    import reset_anchor as RA
    if int(allow_depth) < 0: raise ValueError("allow_depth must be >= 0")
    t = out["partition_types"][tn]; ck = t["clock"]; anc = ck[RA.KEY]
    tol = float(anc.get("tol_um", 300.0)); rows_old = anc.get("relays") or {}
    by = {r["q"]: r for r in tree["relays"]}
    port = (ported_fn or RA.ported)(tree)
    refs = RA.ref_paths(t)
    cand = {}
    for r in tree["relays"]:
        if RA.NAME.match(r["q"]) and r["q"] not in port:
            cand.setdefault(int(r["depth"]), []).append(r)
    taken, table, new_rows, plan, stops = set(), [], [], {}, {}
    top = max([int(r["q"].rsplit("_", 1)[1]) for r in tree["relays"] if RA.NAME.match(r["q"])] + [-1])
    root_xy, root_net = tree["root"], tree["relays"][0]["d"]
    for p, n0 in sorted(refs.items()):                       # pass 1: relays that still stand where they were
        a = rows_old[n0]
        r = by.get(n0)
        if r and int(r["depth"]) == int(a["depth"]) and _man(r["xy"], a["xy"]) <= RA.SITE_EPS_UM:
            plan[p] = ("kept", n0); taken.add(n0)
    for p, n0 in sorted(refs.items()):                       # pass 2: a free relay of the same depth within the tolerance, else a stand-in
        if p in plan: continue
        a = rows_old[n0]; D = int(a["depth"])
        c = [r for r in cand.get(D, []) if r["q"] not in taken and _man(r["xy"], a["xy"]) <= tol + 1e-6]
        if c:
            b = min(c, key=lambda r: (_man(r["xy"], a["xy"]), r["q"])); plan[p] = ("moved", b["q"]); taken.add(b["q"]); continue
        for D2 in range(D, D + int(allow_depth) + 1):          # --allow-depth=N: the smallest depth D..D+N that reaches the site (COORD 12-23: latency is free)
            got, err = plan_standin(tuple(a["xy"]), D2, tree["relays"] + [dict(q=x["name"], xy=x["xy"], depth=x["depth"]) for x in new_rows], root_xy, root_net,
                                    port, float(reach), outline, clear, boxes, top + 1 + len(new_rows),
                                    f"stand-in for {n0} ({p}) at its old site (depth {D}" + (f" -> {D2}" if D2 != D else "") + "), grown outline",
                                    **({"waypoints": True} if waypoints else {}))
            if got is not None:
                break
            if D2 == D: err0 = err
        if got is None and allow_depth: err = f"{err0}; no depth up to {D + int(allow_depth)} reaches it either ({err})"
        if got is None:                                       # keep going: the table lists EVERY landing, stops included
            plan[p] = ("stop", None); stops[p] = f"{p} ({n0}, depth {D} @ {a['xy']}): {err}"; continue
        new_rows += got; plan[p] = ("standin", got[-1]["name"])
    for p, n0 in sorted(refs.items()):
        kind, n1 = plan[p]; a = rows_old[n0]
        r1 = by.get(n1) or next((x for x in new_rows if x["name"] == n1), None)
        xy1 = [round(float(v), 3) for v in r1["xy"]] if r1 else None
        table.append(dict(path=p, old=n0, old_depth=a["depth"], old_xy=a["xy"], new=n1, new_depth=int(r1["depth"]) if r1 else None, new_xy=xy1,
                          changed=n1 != n0, kind=kind, shared_with=[], moved_um=round(_man(a["xy"], xy1), 3) if xy1 else None,
                          stop=stops.get(p)))
        if n1 and n1 != n0: _set_path(t, p, n1)
    if stops:
        return None, table, f"{tn}: {len(stops)} of {len(refs)} landing(s) cannot keep their depth: " + " | ".join(stops[p] for p in sorted(stops))
    if new_rows:
        import reset_tree as RT
        tree2 = RT.apply_extra_relays(tree, new_rows, float(reach), outline, clear)
        t.setdefault("reset", {})["extra_relays"] = list(t.get("reset", {}).get("extra_relays") or []) + new_rows
    else:
        tree2 = tree
    ck[RA.KEY] = RA.record(t, tree2, root, tol)
    prev = {r["path"]: r for r in ck.get("depth_raised") or []}          # rows of an earlier run: the anchor is now AT the raised depth, so this run's table sees no raise
    raised = []
    for r in table:
        nd = r.get("new_depth")
        if nd is None: continue
        p0 = prev.pop(r["path"], None)
        old, oldr = (p0["old"], p0.get("old_relay")) if p0 else (int(r["old_depth"]), r["old"])
        if nd == old: continue                                           # back at the depth the consumer expects: nothing raised any more
        row = dict(path=r["path"], old=old, new=int(nd), old_relay=oldr, new_relay=r["new"])
        if p0 and p0.get("rtl_declared") and int(p0["new"]) == int(nd): row["rtl_declared"] = p0["rtl_declared"]      # a declaration is for the depth it names
        raised.append(row)
    raised += list(prev.values())                                        # rows of landings this run does not table stay
    if raised:                      # the bind and the pre-check refuse the plan until each row carries rtl_declared (reset_anchor.resolve)
        ck["depth_raised"] = raised
    else:
        ck.pop("depth_raised", None)
    return out, table, None


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
