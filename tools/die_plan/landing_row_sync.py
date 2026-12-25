#!/usr/bin/env python3
"""landing_row_sync.py -- STALE LANDING ROW: a stamped type whose sidecar row still describes the OLD collector tree.

A row stamp (new outline, moved reset entry, re-solved tree) writes the new collector into the PLAN's
partition_types[T].clock.landing_contract, but the landing sidecar it hands to the bind is a copy of an older one.  The bind
takes the plan's tree (landing_collector.effective_tree) and the sidecar's sources, children, bands and root, so the two
disagree without a word.  S81 svc_hi_dsdv_svc_rs__t5 12-25 (landing_rf_t5x.json 80be8195): plan root (1089.12, 1447.2) depth 12,
sidecar root (362.4, 1447.2) depth 7, old source nodes and bands, boot budget 17 cycles instead of 22.

  check:       landing_row_sync.py --plan P --sidecar S (--types A,B | --since OLDPLAN | --all)
               exit 1 and one STALE line per type and field when a selected row differs from the plan
  regenerate:  ... --out NEW.json [--asbuilt AB --asbuilt-out NEWAB --root TREE]
               selected rows are rebuilt from the plan; exit 1 (nothing written) when the plan does not state enough

               The row of a routed type is never rebuilt, that would change its RTL: --tally STAGE1-TALLY.tsv is required, and a
               stale type is only rebuilt when the tally says stage1 = no for it or --new-layout names it (a new layout of
               that type is being made).  A type the tally does not list is refused too: nobody has said it is unrouted.
  after bind:  landing_row_sync.py --bound BOUND_DIR (--types A,B | --all) [--max-hop UM]
               exit 1 when reset_placements[T].collector.max_hop_um of a type is above the limit (700 um, COORD's rule for S81
               rows 12-25) or is not stated: a stale row binds with 0 errors and puts collector stations at old tap numbers

--since selects the types whose landing contract or reset entry differs between OLDPLAN and P (= what the stamp changed),
plus types OLDPLAN does not have.  Rows that are not selected are never changed; how many of them differ is printed.

Taken from the plan: tree, local_sources, children, bands, collector_root_node (landing_contract); collector_root_xy (site of
the root node on that tree); reset_entry_um (reset.in_sites); mask.up_xy (the root xy when
the old row had it there, else pin cland_up_ready; only when the row changes).
Refused, because more than the row would have to change: another set of landing sources, other collector children, no
collector tree in the plan, a source on a node the new tree does not have, a start settle shorter than the new ready bound.

Boot budget: local_registered_depths of each part of the type and ready_at_glue_max_cycles are bounds, so they only ever rise:
the local depth by the growth of the tree or of the longest source-to-root chain, the ready bound by the largest sum of
those increases along one path to the collector root.
"""
import argparse
import copy
import hashlib
import json
import os
import sys

ROW = (("tree", "collector_tree"), ("local_sources", "collector_local_sources"), ("children", "collector_children"),
       ("bands", "bands"), ("collector_root_node", "collector_root_node"))
MAX_HOP_UM = 700.0


class SyncError(Exception):
    pass


def contract(plan, tn):
    return ((plan["partition_types"].get(tn) or {}).get("clock") or {}).get("landing_contract") or {}


def entry(plan, tn):
    return ((plan.get("reset") or {}).get("in_sites") or {}).get(tn)


def node_of(s):
    return s.get("node") or f"rst_n_t{s.get('tap', 0)}"


def chain_depth(tree, root, sources, children):
    """registered collector stages of the longest source / child -> root chain (clock_landing_plan's local depth)"""
    if tree.get("hard"):
        return len(tree["relays"]) + 1
    adj = {}
    for r in tree["relays"]:
        adj.setdefault(r["q"], []).append(r["d"])
        adj.setdefault(r["d"], []).append(r["q"])
    dist, todo = {root: 0}, [root]
    while todo:
        n = todo.pop()
        for q in adj.get(n, ()):
            if q not in dist:
                dist[q] = dist[n] + 1
                todo.append(q)
    need = [node_of(s) for s in list(sources) + list(children)]
    miss = sorted({n for n in need if n not in dist})
    if miss:
        raise SyncError(f"node(s) {miss[:4]} are not connected to root {root} on the tree")
    return max([dist[n] + 1 for n in need] or [0])


def plan_row(plan, tn, row):
    """-> the row the plan asks for; SyncError when the plan alone cannot say it"""
    lc = contract(plan, tn)
    lack = [k for _, k in ROW if lc.get(k) is None]
    if lack:
        raise SyncError(f"the plan's landing_contract states no {', '.join(lack)}")
    names = lambda l: sorted(s["name"] for s in l or [])
    if names(row.get("local_sources")) != names(lc["collector_local_sources"]):
        raise SyncError(f"landing sources differ: sidecar {names(row.get('local_sources'))} plan "
                        f"{names(lc['collector_local_sources'])} (needs a new compose)")
    kids = lambda l: [(c.get("part"), c.get("ready"), c.get("fault"), bool(c.get("seam"))) for c in l or []]
    if kids(row.get("children")) != kids(lc["collector_children"]):
        raise SyncError(f"collector children differ: sidecar {kids(row.get('children'))} plan "
                        f"{kids(lc['collector_children'])} (needs a new compose)")
    new = copy.deepcopy(row)
    for a, b in ROW:
        new[a] = copy.deepcopy(lc[b])
    tree, root = lc["collector_tree"], lc["collector_root_node"]
    site = {"rst_root_n": tree.get("root"), **{r["q"]: r.get("xy") for r in tree.get("relays") or []}}.get(root)
    if not tree.get("hard"):
        if site is None:
            raise SyncError(f"collector root node {root} has no site on the plan's tree")
        old = row.get("collector_root_xy")
        otree = row.get("tree") or {}
        osite = {"rst_root_n": otree.get("root"), **{r["q"]: r.get("xy") for r in otree.get("relays") or []}}.get(
            row.get("collector_root_node"))
        # collector_reattach keeps a separate up-link site: only a root xy that WAS the node's site follows the node
        if old is None or old == osite or old == list(site):
            new["collector_root_xy"] = list(site)
        elif lc.get("collector_root_xy") is not None:
            new["collector_root_xy"] = list(lc["collector_root_xy"])
        elif site != osite:
            raise SyncError(f"collector_root_xy {old} is not the root node's site and the plan states none for the moved root")
    e = entry(plan, tn)
    if e is not None:
        new["reset_entry_um"] = list(e)
    mask = new.get("mask") or {}
    moved = bool(diff(row, new))
    if mask.get("up_xy") is None or not moved:
        pass                                  # nothing moved: the recorded point stands (some rows state the root, some the pin)
    elif mask["up_xy"] == row.get("collector_root_xy"):
        mask["up_xy"] = list(new["collector_root_xy"])
    else:
        up = [p["xy_um"] for p in lc.get("pins") or [] if p.get("name") == "cland_up_ready"]
        if len(up) != 1:
            raise SyncError(f"mask.up_xy: the plan's landing_contract has {len(up)} cland_up_ready pins")
        mask["up_xy"] = list(up[0])
    if isinstance(mask.get("children"), list):
        if len(mask["children"]) != len(new["children"]):
            raise SyncError("mask.children and collector children differ in number")
        dn = {p.get("name"): p["xy_um"] for p in lc.get("pins") or []}
        for i, (m, was, c) in enumerate(zip(mask["children"], row["children"], new["children"])):
            if moved and isinstance(m, dict) and "xy_um" in m:
                at = c["xy_um"] if m["xy_um"] == was.get("xy_um") else dn.get(f"fclk_in_cland_dn_{i}") or dn.get(f"cland_dn_ready_{i}")
                if at is None:
                    raise SyncError(f"mask.children[{i}]: the plan states no site and no cland_dn pin for it")
                m["xy_um"] = list(at)
    chain_depth(tree, root, new["local_sources"], new["children"])
    return new


def diff(row, new):
    out = []
    for k in [a for a, _ in ROW] + ["collector_root_xy", "reset_entry_um"]:
        if row.get(k) != new.get(k):
            if k == "tree":
                o, n = row.get(k) or {}, new[k]
                out.append((k, f"root {o.get('root')} depth {o.get('depth')} relays {len(o.get('relays') or [])} -> "
                               f"root {n.get('root')} depth {n.get('depth')} relays {len(n.get('relays') or [])}"))
            elif k in ("local_sources", "children", "bands"):
                out.append((k, "differs"))
            else:
                out.append((k, f"{row.get(k)} -> {new.get(k)}"))
    if row.get("mask") != new.get("mask"):
        ks = [k for k in new["mask"] if (row.get("mask") or {}).get(k) != new["mask"][k]]
        out.append(("mask", "; ".join(f"{k} {(row.get('mask') or {}).get(k)} -> {new['mask'][k]}" for k in ks)))
    return out


def new_depth(row, new, recorded):
    now = chain_depth(new["tree"], new["collector_root_node"], new["local_sources"], new["children"])
    grow = [0, int(new["tree"].get("depth") or 0) - int((row.get("tree") or {}).get("depth") or 0)]
    try:
        grow.append(now - chain_depth(row["tree"], row.get("collector_root_node"), row["local_sources"], row["children"]))
    except (SyncError, KeyError, TypeError):
        pass                                  # the old row was already inconsistent: the tree growth and `now` bound it
    return max(recorded + max(grow), now)


def path_increase(col, up):
    """largest sum of the increases `up` {part: cycles} along one path of the collector to its root"""
    parent = {p: r.get("parent") for p, r in col["parts"].items()}
    worst = 0
    for p in parent:
        s, seen = 0, set()
        while p is not None:
            if p in seen:
                raise SyncError(f"collector parents form a loop at {p}")
            seen.add(p)
            s += up.get(p, 0)
            p = parent.get(p)
        worst = max(worst, s)
    return worst


def sync(plan, side, types):
    """-> (new sidecar, {type: [(field, text)]}, [refusals]); `side` itself is not changed"""
    out = copy.deepcopy(side)
    col = out["collector"]
    stale, bad, up = {}, [], {}
    bud = col.get("boot_budget") or {}
    dep = bud.get("local_registered_depths")
    for tn in types:
        if tn not in plan["partition_types"]:
            bad.append(f"{tn}: not a type of the plan")
            continue
        row = col["types"].get(tn)
        if row is None:
            bad.append(f"{tn}: no collector.types row in the sidecar")
            continue
        if not (row.get("mask") or {}).get("active") and not contract(plan, tn):
            continue                          # plain seam type: no landing on either side
        try:
            new = plan_row(plan, tn, row)
            found = diff(row, new)
            parts = sorted(p for p, r in col["parts"].items() if r["type"] == tn and r.get("active", True))
            rise = {}
            for p in parts:
                if not isinstance(dep, dict) or p not in dep:
                    raise SyncError(f"boot budget has no local_registered_depths[{p}]")
                d = new_depth(row, new, dep[p])
                if d != dep[p]:
                    found.append((f"boot_budget.local_registered_depths[{p}]", f"{dep[p]} -> {d}"))
                    rise[p] = d - dep[p]
        except SyncError as e:
            bad.append(f"{tn}: {e}")
            continue
        up.update(rise)
        if found:
            stale[tn] = found
            col["types"][tn] = new
    if up:
        try:
            inc = path_increase(col, up)
            ready = bud.get("ready_at_glue_max_cycles")
            if ready is None:
                raise SyncError("boot budget has no ready_at_glue_max_cycles")
            for p, d in up.items():
                dep[p] += d
            bud["ready_at_glue_max_cycles"] = ready + inc
            settle = (out.get("count_aligned") or {}).get("root_settle_cycles")
            if settle is not None and settle < ready + inc:
                raise SyncError(f"count_aligned.root_settle_cycles {settle} < new ready bound {ready + inc}: raise the start "
                                f"settle in the plan and the sidecar first")
            first = next(t for t in stale if any(f.startswith("boot_budget") for f, _ in stale[t]))
            stale[first].append(("boot_budget.ready_at_glue_max_cycles", f"{ready} -> {ready + inc}"))
        except SyncError as e:
            bad.append(f"boot budget: {e}")
    return out, stale, bad


def changed_types(old, plan):
    return sorted(t for t in plan["partition_types"]
                  if t not in old["partition_types"] or contract(old, t) != contract(plan, t) or entry(old, t) != entry(plan, t))


def routed_state(path, types):
    """{type: 'yes' | 'no' | None (not listed)} from STAGE1-TALLY.tsv; any row that is not plainly 'no' counts as routed"""
    with open(path) as f:
        rows = [l.rstrip("\n").split("\t") for l in f if l.strip() and not l.startswith("#")]
    if not rows or not {"unit", "stage1"} <= set(rows[0]):
        raise SyncError(f"{path} is not a STAGE1-TALLY table (no unit / stage1 column)")
    iu, i1 = rows[0].index("unit"), rows[0].index("stage1")
    out = dict.fromkeys(types)
    for c in rows[1:]:
        if len(c) > iu and c[iu] in out:
            no = len(c) > i1 and c[i1] == "no" and out[c[iu]] != "yes"
            out[c[iu]] = "no" if no else "yes"
    return out


def bound_hops(clock, types, limit):
    """-> ([(type, max hop)], [errors]) of the collectors in a bind_clock_landings.json"""
    got, bad = [], []
    rp = clock.get("reset_placements") or {}
    for tn in types:
        c = (rp.get(tn) or {}).get("collector")
        if not isinstance(c, dict) or not isinstance(c.get("max_hop_um"), (int, float)):
            bad.append(f"{tn}: the bind states no collector.max_hop_um (not bound, or no collector)")
            continue
        got.append((tn, c["max_hop_um"]))
        if not c["max_hop_um"] <= limit:
            bad.append(f"{tn}: collector max hop {c['max_hop_um']:.1f} um > {limit:g} um")
    return got, bad


def replace_strings(o, table):
    if isinstance(o, dict):
        return {k: replace_strings(v, table) for k, v in o.items()}
    if isinstance(o, list):
        return [replace_strings(v, table) for v in o]
    return table.get(o, o) if isinstance(o, str) else o


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan")
    ap.add_argument("--sidecar")
    ap.add_argument("--bound", help="bound directory (or its bind_clock_landings.json): check the collector hops of a bind")
    ap.add_argument("--max-hop", type=float, default=MAX_HOP_UM)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--types")
    g.add_argument("--since", metavar="OLDPLAN")
    g.add_argument("--all", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--tally", help="STAGE1-TALLY.tsv, required with --out")
    ap.add_argument("--new-layout", default="", metavar="A,B", help="routed types of which a new layout is being made")
    ap.add_argument("--asbuilt")
    ap.add_argument("--asbuilt-out")
    ap.add_argument("--root", help="tree the as-built's clock_landing_table path is relative to")
    a = ap.parse_args(argv)
    if a.bound:
        if a.plan or a.sidecar or a.since or a.out:
            ap.error("--bound goes with --types or --all only")
        f = os.path.join(a.bound, "bind_clock_landings.json") if os.path.isdir(a.bound) else a.bound
        clock = json.load(open(f))
        types = [t for t in a.types.split(",") if t] if a.types else sorted(
            t for t, r in (clock.get("reset_placements") or {}).items() if isinstance(r, dict) and r.get("collector"))
        got, bad = bound_hops(clock, types, a.max_hop)
        for tn, h in got:
            print(f"COLLECTOR-HOP {tn} {h:.1f} um")
        for b in bad or ([] if types else ["no type with a collector: nothing was checked"]):
            print(f"LANDING-ROW-SYNC ERROR {b}", file=sys.stderr)
        return 1 if bad or not types else 0
    if not (a.plan and a.sidecar):
        ap.error("--plan and --sidecar are required")
    if bool(a.asbuilt) != bool(a.asbuilt_out) or (a.asbuilt and not (a.out and a.root)):
        ap.error("--asbuilt, --asbuilt-out, --root and --out go together")
    if a.out and not a.tally:
        ap.error("--out needs --tally STAGE1-TALLY.tsv (the row of a routed type is never rebuilt)")
    plan = json.load(open(a.plan))
    raw = open(a.sidecar, "rb").read()
    side = json.loads(raw)
    every = sorted(t for t in side["collector"]["types"] if t in plan["partition_types"])
    if a.all:
        types = every
    elif a.since:
        types = changed_types(json.load(open(a.since)), plan)
    else:
        types = [t for t in a.types.split(",") if t]
    if not types:
        print("LANDING-ROW-SYNC ERROR: no type selected, nothing was checked", file=sys.stderr)
        return 1
    new, stale, bad = sync(plan, side, types)
    for tn, fs in stale.items():
        for f, txt in fs:
            print(f"STALE {tn} {f}: {txt}")
    if a.out:
        redo = {t for t in a.new_layout.split(",") if t}
        try:
            state = routed_state(a.tally, stale)
        except (OSError, SyncError) as e:
            print(f"LANDING-ROW-SYNC ERROR {e}", file=sys.stderr)
            return 1
        for tn in stale:
            if state[tn] != "no" and tn not in redo:
                bad.append(f"{tn}: " + ("is routed" if state[tn] else "is not in the tally, so it is not known to be unrouted")
                           + "; its row is not rebuilt (--new-layout only when a new layout of it is being made)")
    rest = [t for t in every if t not in types and contract(plan, t).get("collector_tree")
            and contract(plan, t)["collector_tree"] != side["collector"]["types"][t].get("tree")]
    for b in bad:
        print(f"LANDING-ROW-SYNC ERROR {b}", file=sys.stderr)
    if rest:
        print(f"NOTE {len(rest)} type(s) that were not selected also carry another tree than the plan: {rest[:3]}")
    print(f"LANDING-ROW-SYNC selected {len(types)} stale {len(stale)} errors {len(bad)}")
    if bad:
        return 1
    if not a.out:
        return 1 if stale else 0
    for o in (a.out, a.asbuilt_out):
        if o and os.path.exists(o):
            print(f"LANDING-ROW-SYNC ERROR {o} exists (never overwritten)", file=sys.stderr)
            return 1
    data = json.dumps(new, indent=1).encode() if stale else raw
    if a.asbuilt:
        root, dst = os.path.realpath(a.root), os.path.realpath(a.out)
        ab = json.load(open(a.asbuilt))
        if os.path.commonpath([root, dst]) != root:
            print(f"LANDING-ROW-SYNC ERROR {dst} is outside --root {root}", file=sys.stderr)
            return 1
        if os.path.realpath(os.path.join(root, ab.get("clock_landing_table") or "")) != os.path.realpath(a.sidecar):
            print(f"LANDING-ROW-SYNC ERROR {a.asbuilt} names clock_landing_table {ab.get('clock_landing_table')}, not {a.sidecar}",
                  file=sys.stderr)
            return 1
        ab = replace_strings(ab, {hashlib.sha256(raw).hexdigest(): hashlib.sha256(data).hexdigest()})
        ab["clock_landing_table"] = os.path.relpath(dst, root)
        with open(a.asbuilt_out, "x") as f:
            json.dump(ab, f, indent=1)
        print("ASBUILT", os.path.realpath(a.asbuilt_out))
    with open(a.out, "xb") as f:
        f.write(data)
    print("SIDECAR", os.path.realpath(a.out), hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())
