"""tree_refresh.py PLAN OUT --types FILE [--built TREES.json] [--report R.json]
tree_refresh.py PLAN --check --types FILE                                      : one reset tree per type, solved for the taps the row has now.

A type stores its soft reset tree (clock.landing_contract.collector_tree).  The status collectors and landing_place.tcl walk the STORED tree
(landing_collector.effective_tree), the relays in the bound RTL come from the tree the bind solves.  After a tap change the same relay name
means two places (S81 T28: 206 of 265 types).  Run this after the last change of taps, cores and reserved clock sites, before table and settle.

--types   the types still to be built, one per line: their tree is solved with reset_tree.for_type and stored, then
          collector_children / collector_local_sources / reset.bank_taps   the nearest clock tap (all taps release in the same cycle)
          collector_root_node (a tap)                                      the tap nearest to the old root's place
          a wire relay inside clock.reserved_sites_um (die_clock_tree)     a seat beside it (reset.relay_sites_um), same net, hop within reach
--built   {type: tree read from the counted database}, {type: {status, collector_tree}} or a folder of {type, collector_tree} files: stored as
          given, never solved; its nodes and clock ports are only checked, by place.  A type also named in --types is solved instead
Every other type stays byte-equal.  Stops (no OUT) on: a status pin over --reach um from every tap, taps of unequal depth,
a bank sink without a known place, a relay that cannot leave a reserved site.  Prints every type whose depth or own_depth changed: lanes and
settle time depend on them.

--check writes nothing: solves again and stops when a stored relay is not the solved one (net, driver, depth, 0.05 um) or a collector node is
over --reach um from its status pins on the solved tree.  Relay number i is reset tap i of the solver, NOT always clock tap clk_t<i> of the row:
with tap_reset_split or reset.local_taps_um the solver's list is another one (S81 kv512: 241 clock taps, 126 + 11 reset taps)."""
import argparse, json, math, os, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BODY = (1.0, 0.27)                 # half width, height of a register with margin, um


def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def soft_tree(t):
    lc = ((t.get("clock") or {}).get("landing_contract")) or {}
    tr = lc.get("collector_tree")
    return tr if isinstance(tr, dict) and tr.get("relays") and not tr.get("hard") else None


def tap_nodes(tree):
    """{tap number: place} of the terminal relays; all must release in the same cycle"""
    n = {int(m[1]): r for r in tree["relays"] if (m := re.fullmatch(r"rst_n_t(\d+)", r["q"]))}
    if len({r["depth"] for r in n.values()}) > 1:
        raise ValueError(f"taps of unequal depth {sorted({r['depth'] for r in n.values()})}")
    return {i: r["xy"] for i, r in n.items()}


def nearest(taps, pts):
    f = lambda i: max(dist(taps[i], p) for p in pts)
    i = min(sorted(taps), key=f)
    return i, f(i)


def status_pins(s):
    return s.get("status_pins_xy_um") or ([s["xy_um"]] if s.get("xy_um") else [])


def sink_place(t, sink, bus_xy):
    """place of a register bank named in reset.bank_taps, or None"""
    m = re.fullmatch(r"u_ist_(.+)_(\d+)", sink)
    if m:
        for r in t.get("internal_stations") or []:
            if r.get("conn") == "bus:" + m[1] and int(m[2]) < len(r.get("regs_um") or []):
                return r["regs_um"][int(m[2])]
    m = re.fullmatch(r"u_ft_(.+)_o_(\d+)", sink)
    if m:
        for i, r in enumerate(t.get("ft_slots") or []):
            if r.get("name", f"ft{i}") == m[1] and int(m[2]) < len(r.get("regs_um") or []):
                return r["regs_um"][int(m[2])]
    m = re.fullmatch(r"u_b(?:in|out)_(.+)", sink)
    return bus_xy(m[1]) if m else None


def reseat(t, tree, reach, limit=60.0):
    """moves wire relays out of reserved die clock sites -> {relay: place}; ValueError when one cannot leave"""
    box = [r["rect_um"] for r in (t.get("clock") or {}).get("reserved_sites_um") or [] if r.get("kind") == "die_clock_tree"]
    hit = lambda p: next((b for b in box if b[0] - BODY[0] < p[0] < b[2] + BODY[0] and b[1] - BODY[1] < p[1] < b[3] + BODY[1]), None)
    by, w, h, moved = {r["q"]: r for r in tree["relays"]}, *t["outline_um"], {}
    kids = {}
    for r in tree["relays"]:
        kids.setdefault(r["d"], []).append(r)
    for r in tree["relays"]:
        b = hit(r["xy"])
        if b is None:
            continue
        if r.get("kind") not in ("wire", "pad"):
            raise ValueError(f"{r['q']} ({r.get('kind')}) stands in a reserved clock site {b}")
        x, y = r["xy"]
        near = [by[r["d"]]["xy"] if r["d"] in by else tree["root"]] + [k["xy"] for k in kids.get(r["q"], [])]
        c = [(b[0] - 1.08, y), (b[2] + 1.08, y), (x, b[1] - 0.54), (x, b[3] + 0.54)]
        c = [p for p in c if 8 <= p[0] <= w - 8 and 8 <= p[1] <= h - 8 and hit(p) is None and dist(p, (x, y)) <= limit and max(dist(p, q) for q in near) <= reach]
        if not c:
            raise ValueError(f"{r['q']} cannot leave the reserved clock site {b} within {reach:g} um hops")
        r["xy"] = moved[r["q"]] = [round(v, 3) for v in min(c, key=lambda p: dist(p, (x, y)))]
    return moved


def stale(t, solved, reach_um):
    """problems of the stored tree against the solved one"""
    pub, key = soft_tree(t), lambda r: (r["d"], r["depth"])
    a, b, bad = {r["q"]: r for r in pub["relays"]}, {r["q"]: r for r in solved["relays"]}, []
    off = [q for q in a if q not in b or key(a[q]) != key(b[q]) or dist(a[q]["xy"], b[q]["xy"]) > 0.05]
    if off or len(a) != len(b):
        bad.append(f"STALE {len(off)} of {len(a)} stored relays are not the solved ones, solved {len(b)}")
    was, now = ([(float(o[-2]), float(o[-1])) for o in T.get("outs") or []] for T in (pub, solved))
    lost, new = ([p for p in A if all(dist(p, q) > 1 for q in B)] for A, B in ((was, now), (now, was)))
    if lost or new:                                              # not the row: the die asks for other reset outputs of this type
        bad.insert(0, f"RESET-OUTPUT stored tree has reset outputs at {lost or 'no other place'}, this plan asks for {new or 'none there'}: "
                      "the site numbers in reset.keep_outs, reset.parent_pins and reset.die_relays[].site belong to another outline "
                      "(run die_reset_solve.py on this plan first, then solve the tree)")
    lc = t["clock"]["landing_contract"]
    for s in (lc.get("collector_children") or []) + (lc.get("collector_local_sources") or []):
        n, p = s.get("node") or f"rst_n_t{s.get('tap', 0)}", status_pins(s)
        d = max(dist(b[n]["xy"], q) for q in p) if p and n in b else None
        if d is None or d > reach_um:
            bad.append(f"FAR {s.get('name') or s.get('part')} {n} " + ("no such relay or no pin" if d is None else f"{d:.0f} um"))
    return bad


def load_built(path):
    """-> ({type: tree}, {type: status}) from one {type: tree} file, one {type, collector_tree} file, a folder of those, or a
    {type: {status, collector_tree}} file: status OK = take the tree, SOLVE = not readable, solve it, any other = left as it is"""
    p, res, other = Path(path), {}, {}
    for f in sorted(p.glob("*.collector_tree.json")) if p.is_dir() else [p]:
        d = json.loads(f.read_text())
        for t, x in ({d["type"]: d} if "collector_tree" in d else d).items():
            if t in res or t in other:
                raise SystemExit(f"REFUSE: two built trees for {t}")
            if x.get("status", "OK") == "OK":
                res[t] = x.get("collector_tree", x)
            else:
                other[t] = x["status"]
    if not res:
        raise SystemExit(f"REFUSE: no built tree in {path}")
    return res, other


def built_taps(tree, pins, reach_um):
    """a built tree names clock ports (tap_name); its tap numbers are the kit's own.  Every port must be a clock pin of the row, at the
    place the database has it (tap_xy); without that place within reach of the relay (a built tap may clock registers far away)."""
    xy = {n: (x, y) for n, x, y in pins}
    far = {r["tap_name"] for r in tree["relays"] if r.get("tap_xy") and r["tap_name"] in xy and dist(r["tap_xy"], xy[r["tap_name"]]) > 2}
    if far:
        return [f"TAPS {len(far)} clock pins of the built block are not where the row has them: {sorted(far)[:4]}"]
    bad = [r["q"] for r in tree["relays"] if r.get("tap_name") and (r["tap_name"] not in xy or
                                                                       (not r.get("tap_xy") and dist(r["xy"], xy[r["tap_name"]]) > reach_um))]
    return [f"TAPS {len(bad)} built relays name a clock pin the row has not or has over {reach_um:g} um away, first {bad[0]}: "
            "the row's clock.view_taps are not this block's pins"] if bad else []


def tap_moves(t, pins, sites, tol_um=2.0):
    """clock pins the kit places against the taps the reset solver uses, by place.  schema.tap_grid returns clock.view_taps (the pins of an
    earlier database) when the row has them, the solver never does; the solver reads reset.consumer_sites_um, a frozen tap list, when the row has
    one.  A type that is built AGAIN must carry neither from the earlier build (S81 T28: leaf t6 up to 2,445 um)."""
    key = [k for k, v in (("clock.view_taps", t["clock"].get("view_taps")), ("reset.consumer_sites_um", (t.get("reset") or {}).get("consumer_sites_um"))) if v]
    s = {n: (x, y) for n, x, y in sites}
    far = sorted(((dist((x, y), s[n]), n) for n, x, y in pins if n in s and dist((x, y), s[n]) > tol_um), reverse=True)
    return [f"TAPS {len(far)} clock pins are not where the reset solver has them, worst {far[0][0]:.1f} um at {far[0][1]}: "
            + (f"the row carries {' and '.join(key)} of an earlier build" if key else "no frozen tap list in the row, cause unknown")] if far else []


def solve(schema, RT, P, t, tn):
    """(tree, dropped seats).  Seats of reset.relay_sites_um name relays of the tree they were chosen on: in a tree that is no longer the
    stored one they are dropped (the solver would move another relay, or refuse), reseat() picks the needed ones again."""
    seats = (t.get("reset") or {}).get("relay_sites_um")
    try:
        tree = json.loads(json.dumps(RT.for_type(P, tn)))
        if not seats or not any(x.startswith("STALE") for x in stale(t, tree, math.inf)):
            return tree, None
    except RT.ResetError:
        if not seats:
            raise
    del t["reset"]["relay_sites_um"]
    raw = json.loads(json.dumps(P.raw if hasattr(P, "raw") else P))
    raw["partition_types"][tn]["reset"].pop("relay_sites_um", None)
    return json.loads(json.dumps(RT.for_type(schema.Plan(raw, getattr(P, "path", None)), tn))), seats


def refresh(t, tree, reach_um, relay_reach, bus_xy, own=False):
    """stores tree in row t and names every node again -> (changes [[what, was, now, um]], problems)"""
    lc, ch, bad = t["clock"]["landing_contract"], [], []
    old = {r["q"]: r["xy"] for r in (soft_tree(t) or tree)["relays"]}
    if own:                                                     # built block: names are what was built
        lc["collector_tree"] = tree
        xy = {r["q"]: r["xy"] for r in tree["relays"]}
        for s in (lc.get("collector_children") or []) + (lc.get("collector_local_sources") or []):
            n, p = s.get("node") or f"rst_n_t{s.get('tap', 0)}", status_pins(s)
            if p and n not in xy:                               # no distance here: the collector's own registers stand at the pin, not at this relay
                bad.append(f"{s.get('name') or s.get('part')}: {n} is no relay in the built tree")
        return ch, bad
    seats = reseat(t, tree, relay_reach)
    if seats:
        t.setdefault("reset", {}).setdefault("relay_sites_um", {}).update(seats)
        ch += [["relay_sites_um", q, xy, 0] for q, xy in seats.items()]
    taps = tap_nodes(tree)
    root = lc.get("collector_root_node")
    if root not in (None, "rst_root_n"):
        if root not in old:
            bad.append(f"collector_root_node {root} is not in the stored tree: its place is unknown")
        else:
            i, d = nearest(taps, [old[root]])
            ch.append(["collector_root_node", root, f"rst_n_t{i}", round(d, 1)])
            lc["collector_root_node"] = f"rst_n_t{i}"
            if d > reach_um:
                bad.append(f"collector_root_node: nearest tap {d:.0f} um from its old place")
    for g in ("collector_children", "collector_local_sources"):
        for s in lc.get(g) or []:
            p, was = status_pins(s), s.get("node") or f"rst_n_t{s.get('tap', 0)}"
            if not p:
                bad.append(f"{g} {s.get('name') or s.get('part')}: no status pin place")
                continue
            i, d = nearest(taps, p)
            if d > reach_um:
                bad.append(f"{g} {s.get('name') or s.get('part')}: nearest tap {i} at {d:.0f} um")
            if "node" in s:
                s["node"] = f"rst_n_t{i}"
            if "tap" in s or "node" not in s:
                s["tap"] = i
            if was != f"rst_n_t{i}":
                ch.append([f"{g} {s.get('name') or s.get('part')}", was, f"rst_n_t{i}", round(d, 1)])
    rows, new = (t.get("reset") or {}).get("bank_taps") or [], {}
    for r in rows:
        for k in r["sinks"]:
            p = sink_place(t, k, bus_xy)
            if p is None:
                bad.append(f"bank_taps {k}: place unknown")
                continue
            i, d = nearest(taps, [p])
            new.setdefault(i, []).append(k)
            if i != r["tap"]:
                ch.append([f"bank_taps {k}", r["tap"], i, round(d, 1)])
    if rows and not bad:
        t["reset"]["bank_taps"] = [dict(sinks=sorted(v), tap=i) for i, v in sorted(new.items())]
    lc["collector_tree"] = tree
    return ch, bad


def findings(plan, tools, types, reach_um=300.0, raw=None):
    """{type: [finding, ...]} of the trees stored in the COMPLETE plan file, [] = right, None = the type stores no soft tree.  Solves each named
    type once.  Only the plan that is bound counts: a row put into another plan meets that plan's reset numbers."""
    if str(tools) not in sys.path:
        sys.path.insert(0, str(tools))
    import reset_tree as RT, schema
    raw = raw if raw is not None else json.loads(Path(plan).read_bytes())
    P, PT = schema.Plan(raw, str(plan)), json.loads(json.dumps({t: raw["partition_types"][t] for t in types}))
    todo = [t for t in types if soft_tree(PT[t])]
    if hasattr(RT, "prewarm") and len(todo) > 1:
        RT.prewarm(P, todo)
    return {t: None if t not in todo else tap_moves(PT[t], schema.tap_grid(P, t), RT._taps(P, t)) + stale(PT[t], json.loads(json.dumps(RT.for_type(P, t))), reach_um)
            for t in types}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"); ap.add_argument("out", nargs="?")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--types", required=True)
    ap.add_argument("--built")
    ap.add_argument("--report")
    ap.add_argument("--reach", type=float, default=300.0)
    ap.add_argument("--tools", default=str(HERE))
    a = ap.parse_args(argv)
    sys.path.insert(0, a.tools)
    import gen_phys, reset_tree as RT, schema
    if a.check == bool(a.out):
        sys.exit("give OUT or --check")
    if a.out and os.path.exists(a.out):
        sys.exit("REFUSE: OUT exists")
    b = open(a.plan, "rb").read()
    d = json.loads(b)
    want = [x.strip() for x in open(a.types) if x.strip()]
    built, other = load_built(a.built) if a.built else ({}, {})
    PT = d["partition_types"]
    miss = [t for t in list(want) + list(built) if t not in PT]
    if miss:
        sys.exit(f"REFUSE: not in the plan {miss}")
    print("built tree not used, the type is built again:", sorted(set(want) & set(built)))
    built = {t: x for t, x in built.items() if t not in want}
    late = [t for t in sorted(other) if other[t] == "SOLVE" and t in PT and t not in want]
    print("solved, not built (no readable tree):", late)
    print("OPEN, stored tree unchanged:", {t: v for t, v in other.items() if v != "SOLVE" and t not in want})
    none = [t for t in built if not (PT[t].get("clock") or {}).get("landing_contract")]
    print("built tree, but the row stores none (nothing to refresh):", none)
    built = {t: x for t, x in built.items() if t not in none}
    want += late
    if a.check:
        res = findings(a.plan, a.tools, want, a.reach, d)
        print("types without a stored soft tree (nothing to check):", [t for t in want if res[t] is None])
        for t in want:
            if res[t] is not None:
                print("STOP" if res[t] else "OK", t, "; ".join(res[t]))
        n = sum(bool(x) for x in res.values())
        print("TREE-CHECK types", sum(x is not None for x in res.values()), "bad", n)
        sys.exit(1 if n else 0)
    P = schema.Plan(json.loads(b), a.plan)
    todo, rep, stop = [t for t in want if soft_tree(PT[t])], {}, []
    print("types without a stored soft tree (nothing to refresh):", [t for t in want if t not in todo], flush=True)
    if hasattr(RT, "prewarm"):
        RT.prewarm(P, todo)
    for t in todo + list(built):
        own, was = t in built, soft_tree(PT[t]) or {}

        def bus_xy(name, t=t):
            q = [(x, y) for bus, _, _, x, y, _ in gen_phys.type_pins(P, t) if bus == name]
            return (sum(x for x, _ in q) / len(q), sum(y for _, y in q) / len(q)) if q else None
        try:
            tree, kept, seats = built[t] if own else None, [], None
            if own:                                             # fields the database does not give
                kept = [k for k in was if k not in tree]
                tree = {**{k: was[k] for k in kept}, "own_depth": tree["depth"], **tree}
            else:
                tree, seats = solve(schema, RT, P, PT[t], t)
            ch, bad = refresh(PT[t], tree, a.reach, RT.relay_um(P, t), bus_xy, own)
            bad += built_taps(tree, schema.tap_grid(P, t), 405) if own else [] if t in late else tap_moves(PT[t], schema.tap_grid(P, t), RT._taps(P, t))
        except Exception as e:  # noqa: BLE001 - every type is reported before the run stops
            kept, seats = [], None
            ch, tree, bad = [], was, [f"{type(e).__name__}: {e}"]
        rep[t] = dict(built=own, depth=[was.get("depth"), tree.get("depth")], own_depth=[was.get("own_depth"), tree.get("own_depth")],
                      relays=[len(was.get("relays", [])), len(tree.get("relays", []))], taps=[was.get("n_clock_taps"), tree.get("n_clock_taps")], changes=ch, problems=bad,
                      fields_from_plan=kept, old_seats_dropped=seats)
        stop += [f"{t}: {x}" for x in bad]
        print("BUILT" if own else "SOLVED", t, *(f"{k} {v[0]}->{v[1]}" for k, v in rep[t].items() if k in ("taps", "relays", "depth", "own_depth")), "names changed", len(ch), flush=True)
    dc = {t: r for t, r in rep.items() if r["depth"][0] != r["depth"][1] or r["own_depth"][0] != r["own_depth"][1]}
    print("DEPTH CHANGED", len(dc))
    for t, r in dc.items():
        print("  DEPTH", t, "depth %s->%s own_depth %s->%s" % (*r["depth"], *r["own_depth"]))
    for x in stop:
        print("STOP", x)
    if a.report:
        Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    if stop:
        sys.exit(f"REFUSE: {len(stop)} problems, OUT not written")
    Path(a.out + ".part").write_text(json.dumps(d, indent=1 if b[:3] == b"{\n " else None) + ("\n" if b.endswith(b"\n") else ""))
    os.rename(a.out + ".part", a.out)
    print("TREE-REFRESH types", len(rep), "written", a.out)


if __name__ == "__main__":
    main()
