"""reset_refresh.py -- ONE pass that regenerates every table derived from a type's reset tree (C-RST-DEPENDENT-STALE, TOOL-RESET 11-29).

A row that adds / moves taps (TOOL-TAPASSIGN KV q3..q6, hub a62582b541a5; the HEAD relay renumber before it) re-solves the reset
tree implicitly (reset_tree.for_type reads the tap table), but the tables DERIVED from that tree are plan data and stay as they
were.  KV pv_v2 / v6n took four hand passes and three binds to converge:
  q3  bind EMIT 'origin reset phase/equation differs: rst_n_t84 != rst_n_t12'   (origin node renumbered; finals still name t12)
  q4  raw_origin_sync renamed the finals -> bind EMIT 'original rst_n_t84 D=rst_rl_14 != literal predecessor rst_rl_119'
      (the branch chain above the renamed final is the OLD chain)
  q5  landing_remap --resets rstnode rebuilt the chains -> bind clean, but the raw corridors were laid on the old tree
  q6  kv_start_corridor_event raw re-derived the branches.
Each pass fixed one dependent table and exposed the next, because the order matters: the origin node must be re-picked BEFORE the
chains are rebuilt from the finals.  refresh() runs them in that order, in one call, every time:
  1. landing_remap (names: rule 1 finals renumbered since OLD, rule 2 chains over the NEW tree, START / local names by --resets)
  2. origin: every final on the old origin node, and clock.landing_origin_raw, <- the node the BIND picked (--bind-out: the
     'reset phase/equation differs: <emitted> != <planned>' errors of bind_report.json, as raw_origin_sync reads them, and
     reset_placements.<type>.count_origin.raw_reset of bind_clock_landings.json).  The plan cannot predict that node: the bind's
     ring candidates come from the collector bus geometry (KV pv: the plan-level origin_raw.plan_candidates list is EMPTY, and
     landing_remap --origin-raw falls back to the nearest tap, which the bind ignores as 'plan-unknown').  Recording the bind's own
     pick makes the next bind take it by rule ('plan'), independent of ring visit order.
  3. rule 2 again (landing_remap.rstnode_apply): the chains above the finals step 2 renamed are rebuilt over the NEW tree
  4. optional (--bind-rtl): landing_raw_branches corridors re-derived (kv_start_corridor_event raw, reset_reach model)
Loop: bind -> refresh -> bind (one refresh per bind; was bind -> raw_origin_sync -> bind -> landing_remap -> bind).
PRE checks the result through the same functions (derived_drop DERIVEDNAME: rstnode_stale = the step 1/3 dry run; origin_stale =
the finals end on the recorded clock.landing_origin_raw), so a plan that skipped steps 1-3 fails PRE, not the bind.

  python3 -I tools/die_plan/reset_refresh.py OLD_PLAN NEW_PLAN OUT [--types T1,T2] [--root DIR] [--receipt FILE]
                                             [--resets rstnode|resel|anchor|identity] [--bind-out DIR] [--bind-rtl DIR]
"""
import argparse
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_remap as LR  # noqa: E402

RSTNODE_PREFIX = "rst_n_t"


def origin_final(t):
    """final stage original of the type's origin raw branch, else None"""
    for b in ((t.get("clock") or {}).get("landing_raw_branches")) or []:
        if isinstance(b, dict) and "origin" in (b.get("consumers") or []) and b.get("stages"):
            return b["stages"][-1].get("original")
    return None


def bind_origin_picks(bind_out):
    """{type: origin reset node the bind picked} from a bind OUT dir: bind_clock_landings.json count_origin.raw_reset (a finished
    bind), overridden by the 'reset phase/equation differs: <emitted> != <planned>' errors of bind_report.json (a refused bind)"""
    import raw_origin_sync as ROS
    out, d = {}, Path(bind_out)
    if (d / "bind_clock_landings.json").exists():
        rp = (json.loads((d / "bind_clock_landings.json").read_text()) or {}).get("reset_placements") or {}
        for tn, r in rp.items():
            co = (r or {}).get("count_origin") if isinstance(r, dict) else None
            if isinstance(co, dict) and isinstance(co.get("raw_reset"), str):
                out[tn] = co["raw_reset"]
    if (d / "bind_report.json").exists():
        for tn, _role, emitted, _planned in ROS.parse_errors((json.loads((d / "bind_report.json").read_text()) or {}).get("errors")):
            out[tn] = emitted
    return out


def origin_step(raw, names, picks):
    """step 2: rename every final on the type's old origin node to the bind's pick and record it as clock.landing_origin_raw.
    -> {type: {origin_raw, was, finals}}; a type without a pick is left as is (origin_raw None)"""
    import origin_raw as OR
    out = {}
    for tn in names:
        t = raw["partition_types"][tn]
        was, net = origin_final(t), picks.get(tn)
        if not net:
            out[tn] = dict(origin_raw=None, was=was, finals=0)
            continue
        n = 0
        for b in (t.get("clock") or {}).get("landing_raw_branches") or []:
            st = b.get("stages") or []
            if was and was != net and st and st[-1].get("original") == was:
                st[-1]["original"] = net
                n += 1
        t["clock"][OR.KEY] = net
        out[tn] = dict(origin_raw=net, was=was, finals=n)
    return out


def origin_stale(tn, t):
    """FAIL lines when the plan records the origin node (clock.landing_origin_raw) and its origin raw branch ends on another tap
    reset node: the bind takes the recorded node and refuses 'origin reset phase/equation differs'"""
    import origin_raw as OR
    fin, net = origin_final(t), (t.get("clock") or {}).get(OR.KEY)
    if not (isinstance(fin, str) and fin.startswith(RSTNODE_PREFIX)) or not isinstance(net, str) or net == fin:
        return []
    n = sum(1 for b in (t.get("clock") or {}).get("landing_raw_branches") or []
            if isinstance(b, dict) and b.get("stages") and b["stages"][-1].get("original") == fin)
    return [f"FAIL DERIVEDNAME {tn}: stale origin reset node -- {n} landing_raw_branches final(s) end on {fin} but the plan records "
            f"landing_origin_raw {net} (bind EMIT 'origin reset phase/equation differs: {net} != {fin}'); fix: python3 -I "
            f"tools/die_plan/reset_refresh.py BASE PLAN OUT --bind-out BIND (C-RST-DEPENDENT-STALE)"]


def sidecar_geoms(sidecar):
    """{type: bus_geometry} of a landing sidecar (the as-built clock_landing_table: collector.types[type].bus_geometry); {} without one"""
    if not sidecar:
        return {}
    side = sidecar if isinstance(sidecar, dict) else json.loads(Path(sidecar).read_text())
    return {tn: (g or {}).get("bus_geometry") or {} for tn, g in (((side or {}).get("collector") or {}).get("types") or {}).items()}


def construct(new_raw, sidecar, plan_dir, types=None, tree_fn=None, nodes_fn=None):
    """C-RESETCHAIN (KV-INTEG 12-05, FABLE-REVIEW P10 / R2 N12): the reset-tree-derived landing tables of NEW by construction from
    NEW alone -- no OLD plan, no bind feedback -- as the LAST plan-phase step of a row gate (after retap / raw repick, which re-solve
    the tree and leave the chains behind it).  Per soft type with landing_raw_branches:
      1. origin: when the origin branch ends on a tap reset node rst_n_t<i>, the origin node is the ring reset node of the FIRST input
         ring band in name order (the node the bind visits first, clock_landings._origin_rtl legacy rule; equal to the bind's pick on
         16 of 16 KV binds: kv3_hgi_v3..v8 on base 5974a7f6a577 and m1 c4831ba76411, hub_Ei / hub_Wi / io_cor / io_cor_v1 on m1).
         Every final on the old origin node is renamed to it.  clock.landing_origin_raw is updated only when the plan already
         records it (the m1 runtime schema does not carry the key); without it the bind picks the same node by the same rule.
      2. chains: landing_remap.rstnode_apply over the NEW tree with the ring parents (landing_remap.ring_parents), so branches that end
         on cland_reset_<band> are literal D-chains too.
    sidecar = path / dict of the landing sidecar the bind will read.  -> {type: {origin_raw, was, finals, chains, [failed]}}; a type
    whose chain cannot be built is named ('failed'), never guessed."""
    if tree_fn is None:
        import reset_tree as RT
        import schema
        plans = {}

        def tree_fn(raw, tn):
            if id(raw) not in plans:
                plans[id(raw)] = schema.Plan(raw, Path(plan_dir) / "die_plan.json")
            return RT.for_type(plans[id(raw)], tn)
    geoms = sidecar_geoms(sidecar)
    nodes_fn = nodes_fn or LR.ring_nodes
    pt, out = new_raw["partition_types"], {}
    for tn in sorted(pt):
        t = pt[tn]
        if (types and tn not in types) or not isinstance(t, dict) or t.get("hard") or not ((t.get("clock") or {}).get("landing_raw_branches")):
            continue
        try:
            tree = tree_fn(new_raw, tn)
            nodes = nodes_fn(new_raw, tn, geoms.get(tn))
            was, rec = origin_final(t), dict(origin_raw=None, finals=0)
            if isinstance(was, str) and was.startswith(RSTNODE_PREFIX):
                if not nodes:
                    raise ValueError("no input ring band with face geometry (landing sidecar bus_geometry): origin node unknown")
                import origin_raw as OR
                band = sorted(nodes)[0]
                pick, n, ck = nodes[band], 0, t["clock"]
                for b in ck["landing_raw_branches"]:
                    st = b.get("stages") or []
                    if st and st[-1].get("original") == was and was != pick:
                        st[-1]["original"] = pick
                        n += 1
                if OR.KEY in ck:                 # only a plan that already records the node keeps it in step (older schemas lack the key)
                    ck[OR.KEY] = pick
                rec = dict(origin_raw=pick, finals=n, band=band, recorded=OR.KEY in ck)
            new = {r["q"]: r for r in tree.get("relays") or []}
            ring = {f"cland_reset_{b}": new[n]["d"] for b, n in nodes.items() if n in new and new[n].get("d")}
            ch, bad = LR.rstnode_apply(t, {}, tree, ring=ring)
            rec.update(was=was, chains=len(ch), changed=[dict(name=c["name"], was=c["was"], now=c["now"]) for c in ch])
            if bad:
                rec["failed"] = "reset chain not constructible: " + json.dumps(bad)[:600]
        except Exception as e:  # noqa: BLE001 - named, fails the gate (fail closed)
            rec = dict(failed=f"{type(e).__name__}: {str(e)[:400]}")
        out[tn] = rec
    return out


def refresh(old_raw, new_raw, root, plan_dir, types=None, resets="rstnode", tree_fn=None, picks=None, raw_fn=None, **kw):
    """regenerate new_raw's reset-tree-derived tables in place (steps 1-4 of the module doc).  picks = {type: bind origin node}
    (bind_origin_picks), tree_fn(raw, tn) -> reset tree, raw_fn(raw, tn) -> raw-branch report: injectable.
    -> receipt {remap, origin, chains, raw, unresolved}"""
    if tree_fn is None:
        import reset_tree as RT
        import schema
        plans = {}

        def tree_fn(raw, tn):
            if id(raw) not in plans:
                plans[id(raw)] = schema.Plan(raw, Path(plan_dir) / "die_plan.json")
            return RT.for_type(plans[id(raw)], tn)
    rec = dict(remap=LR.remap_plan(old_raw, new_raw, root, plan_dir, types, resets=resets, tree_fn=tree_fn, **kw))
    pt = new_raw["partition_types"]
    names = [tn for tn in pt if (not types or tn in types) and isinstance(pt[tn], dict) and not pt[tn].get("hard")
             and ((pt[tn].get("clock") or {}).get("landing_raw_branches"))]
    rec["origin"] = origin_step(new_raw, names, picks or {})
    rec["chains"], rec["unresolved"] = [], []
    for tn in names:
        # step 2 renamed finals -> the chains above them are the OLD chains: rule 2 over the NEW tree (the q4 -> q5 hand pass)
        tree = tree_fn(new_raw, tn)
        ch, bad = LR.rstnode_apply(pt[tn], {}, tree)
        rec["chains"] += [dict(type=tn, **c) for c in ch]
        rec["unresolved"] += [dict(type=tn, **x) for x in bad]
    rec["raw"] = {tn: raw_fn(new_raw, tn) for tn in names} if raw_fn else {}
    # a rule-1 final with no node at its OLD site is resolved when step 2 moved that origin node to the bind's pick (KV q3: t12 ->
    # t84 is a NEW node, not a renumber): listed as 'resolved_by_origin', not unresolved
    rm = rec["remap"]
    moved = {(tn, o["was"]) for tn, o in rec["origin"].items() if o.get("origin_raw") and o.get("finals")}
    rm["resolved_by_origin"] = [x for x in rm.get("rstnode_unresolved") or [] if (x.get("type"), x.get("name")) in moved]
    rm["rstnode_unresolved"] = [x for x in rm.get("rstnode_unresolved") or [] if x not in rm["resolved_by_origin"]]
    return rec


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("out")
    ap.add_argument("--types", default="")
    ap.add_argument("--root", default=None)
    ap.add_argument("--receipt")
    ap.add_argument("--resets", choices=["rstnode", "resel", "anchor", "identity"], default="rstnode",
                    help="landing_remap name pass of step 1 (default rstnode: tap reset nodes + raw branch chains; resel / anchor "
                         "also rewrite START / local reset names after a tree renumber)")
    ap.add_argument("--bind-out", help="OUT dir of a bind of NEW (finished or refused): the origin node it picked (step 2)")
    ap.add_argument("--bind-rtl", help="rtl/ of a bind of NEW: step 4 re-derives the landing_raw_branches corridors (KV pv types)")
    a = ap.parse_args(argv)
    import os
    if a.root:
        os.environ["OT_REPO_ROOT"] = str(Path(a.root).resolve())
    root = a.root or os.environ.get("OT_REPO_ROOT") or str(Path(__file__).resolve().parents[2])
    old = json.loads(Path(a.old).read_text())
    new = json.loads(Path(a.new).read_text())
    types = set(filter(None, a.types.split(","))) or None
    raw_fn = None
    if a.bind_rtl:
        import kv_start_corridor_event as KS
        import schema

        def raw_fn(raw, tn):
            if not (raw["partition_types"][tn].get("clock") or {}).get("landing_contract"):
                return None
            P = schema.Plan(copy.deepcopy(raw), Path(a.new).resolve())
            return KS.raw_type(P, tn, raw["partition_types"][tn], a.bind_rtl, 4.32, 10.8)
    picks = bind_origin_picks(a.bind_out) if a.bind_out else {}
    rec = refresh(old, new, root, Path(a.new).parent, types, resets=a.resets, picks=picks, raw_fn=raw_fn)
    Path(a.out).write_text(json.dumps(new, indent=1, ensure_ascii=False) + "\n")
    if a.receipt:
        Path(a.receipt).write_text(json.dumps(rec, indent=1, default=str) + "\n")
    rm = rec["remap"]
    print(f"reset_refresh: finals renamed {sum(r['finals_renamed'] for r in rm.get('rstnodes') or [])}, chains rebuilt "
          f"{sum(len(r['chains']) for r in rm.get('rstnodes') or [])} + {len(rec['chains'])} after origin, origin "
          f"{json.dumps({k: (v.get('was'), v.get('origin_raw')) for k, v in rec['origin'].items()})}, raw re-derived {len(rec['raw'])}, "
          f"unresolved {len(rm.get('rstnode_unresolved') or []) + len(rec['unresolved'])} (rule-1 finals resolved by the origin step "
          f"{len(rm.get('resolved_by_origin') or [])})")
    for x in (rm.get("rstnode_unresolved") or []) + rec["unresolved"]:
        print("  UNRESOLVED " + json.dumps(x, default=str))
    return 1 if rec["unresolved"] or rm.get("rstnode_unresolved") else 0


if __name__ == "__main__":
    sys.exit(main())
