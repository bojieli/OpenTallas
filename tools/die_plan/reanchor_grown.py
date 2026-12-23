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

    reanchor_grown.py PLAN TYPE OUT [--root=R] [--table=FILE] [--allow-shared=PATH,PATH --reason=TEXT]      exit 0 written, 1 stopped, 2 usage"""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def _man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def reanchor(raw, tn, root, tree=None, ported_fn=None, allow_shared=(), reason=None):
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
    bare = [a for a in argv if a.startswith("--") and "=" not in a]
    opts = dict(a[2:].split("=", 1) for a in argv if a.startswith("--") and "=" in a)
    if len(pos) != 3 or bare:
        print(__doc__, file=sys.stderr); return 2
    plan, tn, out = pos
    root = opts.get("root") or os.path.abspath(os.path.join(HERE, "..", ".."))
    sys.path.insert(0, HERE)
    allow = [x for x in opts.get("allow-shared", "").split(",") if x]
    new, table, err = reanchor(json.load(open(plan)), tn, root, allow_shared=allow, reason=opts.get("reason"))
    for r in table:
        print(f"{'MOVED' if r['changed'] else 'KEPT '} {r['path']}: {r['old']} (depth {r['old_depth']} @ {r['old_xy']}) -> {r['new']} (depth {r['new_depth']} @ {r['new_xy']})" + (f"  SHARED with {r['shared_with']}" if r.get("shared_with") else ""))
    if opts.get("table"): json.dump(table, open(opts["table"], "w"), indent=1)
    print("CROSS-BLOCK NOT CHECKED: landings of other blocks that depend on a relay of this type are not tabled by this version")
    if err:
        print(f"reanchor_grown: STOP {err}. Nothing written.", file=sys.stderr); return 1
    json.dump(new, open(out, "w"), sort_keys=True, indent=1)
    print(f"reanchor_grown: {sum(r['changed'] for r in table)} of {len(table)} references re-pointed -> {out}"); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
