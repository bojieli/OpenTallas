#!/usr/bin/env python3
"""ca_sidecar_skeleton.py  (W5SIDE 12-24 SKELETON, DO_NOT_COUNT; private copy, no repo commit)
plan json + kit clock/tree.json  ->  regions.json, start_xy.json (capture only), sidecar skeleton.

  ca_sidecar_skeleton.py --plan PLAN.json --tree KIT/clock/tree.json --out-dir NEW_DIR
                    [--plan-root DIR | --regions REGIONS.json] [--capture-xy START_XY.json] [--plan-sha PREFIX]

What it writes from the PLAN alone (consumer definitions: fallback_regions.py:154, landed_phase_ocv.py:147-153,
clock_landings.py:660-669):
  * regions.json {part_region, region_parts, source}: the region map the plan itself declares in
    plan.clock.spine.region_map {path, sha256 (hex prefix), regions}; read from --regions or <plan-root>/<path>; sha prefix and region
    count verified.  No map is invented.
  * sidecar.json: schema/granularity, ports[] = one row per plan port whose src/dst partitions are in DIFFERENT regions
    (row fields port, lane, src, dst, src_region, dst_region, width, kind from the plan); same-region ports get NO row.
    freg is derived from the plan (landing_ring_wreg.freg) and root_settle_cycles from plan.clock.landing_network.count_aligned_bind when present. Everything arrival-derived is the string "UNSOLVED", never a number: row.added_cycles, count_aligned.ports[*].{K,depth,sched_lat,tree,freg},
    count_aligned.regions[*].{parent,tree_port,edge_fall,pad,origin_part}.  count_aligned.parts / frame_clock_regions /
    start_ports / relay_stages are listed under "unknown_blocks" (rule not settled), not written.
  * start_xy.json: only the 'capture' map, and only when --capture-xy is given (checked: keys must be plan partitions that are
    ends of a landed crossing, points finite).  'launch' is NOT written: its source is unknown.
Checks (any failure exits 2 and writes nothing): region map covers every plan partition and names no other; region values are strings;
every region part has a tree tap (tree.json taps[].part); every landed crossing end has taps; lane clock_landing == sum of the plan's own count_aligned_cycles over the lane's rows (only when the plan carries them, else reported 'not testable'); if the plan declares
clock.landing_network cland_clk__<port> edges, the row set must equal them (reported both ways); refuses to overwrite OUT_DIR.
"""
import argparse, hashlib, json, math, os, sys

UNSOLVED = "UNSOLVED"
class GenError(ValueError): pass

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def region_map(plan, plan_root, regions_file):
    sp = (plan.get("clock") or {}).get("spine") or {}
    rm = sp.get("region_map")
    if not isinstance(rm, dict) or not all(k in rm for k in ("path", "sha256", "regions")):
        raise GenError("plan.clock.spine.region_map {path, sha256, regions} is not declared: the region map is UNKNOWN for this plan")
    f = regions_file or (os.path.join(plan_root, rm["path"]) if plan_root else None)
    if not f: raise GenError("give --regions or --plan-root (no path guessing)")
    if not os.path.isfile(f): raise GenError(f"region map file missing: {f}")
    if not sha(f).startswith(str(rm["sha256"])): raise GenError(f"region map {f}: sha256 does not start with the plan's {rm['sha256']}")
    d = json.load(open(f)); pr = d.get("part_region", d)
    if any(not isinstance(v, str) for v in pr.values()): raise GenError("part_region has non-string regions")
    if len(set(pr.values())) != int(rm["regions"]): raise GenError(f"region count {len(set(pr.values()))} != plan's {rm['regions']}")
    return pr, f, d

def plan_root_settle(net):
    """plan.clock.landing_network.count_aligned_bind.root_settle_cycles when the plan carries it (3d49b53e: 88), else UNSOLVED.
    count_align_bind --root-settle is only a floor (clock_landing_plan.settle_floor raises it to the collector ready bound)."""
    v = ((net or {}).get("count_aligned_bind") or {}).get("root_settle_cycles")
    return v if isinstance(v, int) and not isinstance(v, bool) else UNSOLVED


def plan_freg(plan, port):
    """freg of a row = 1 iff the receiving type's bus declares landing_ring_wreg.freg (clock_landings.ring_write_reg; FREG-DECL-1,
    clock_landings.check_ca_freg_declared).  Plan-derived, no arrivals needed.  UNSOLVED when the plan has no partition_types
    (toy plans) so a number is never invented.  The solved sched_lat of such a port must still be raised by 1 (die event)."""
    if not plan.get("partition_types"): return UNSOLVED
    import clock_landings as CL
    ptype = {p["name"]: p["type"] for p in plan["partitions"]}
    d = port["dst"]
    w = CL.ring_write_reg(plan, ptype[d["part"]], d["bus"])
    return 1 if (w and w.get("freg")) else 0


def lane_sum_check(plan, rows, net):
    """Without arrivals the generator cannot write sched_lat, so this tests the PLAN against itself (clock_landings.py:699-714):
    plan.clock.landing_network.count_aligned_cycles must have exactly the row ports as keys, and every lane's latency clock_landing
    must equal the sum of count_aligned_cycles over that lane's row ports (a lane without rows: 0).  Returns 'checked' or
    'not testable: <why>' (plan carries no count_aligned_cycles / no latency.lanes); a violation raises GenError."""
    cyc = (net or {}).get("count_aligned_cycles")
    lat = (plan.get("latency") or {}).get("lanes")
    if not isinstance(cyc, dict): return "not testable: plan has no landing_network.count_aligned_cycles"
    if not isinstance(lat, dict): return "not testable: plan has no latency.lanes"
    mine = {r["port"] for r in rows}
    if set(cyc) != mine:
        raise GenError(f"count_aligned_cycles keys != row ports: only cycles {sorted(set(cyc) - mine)[:5]} ({len(set(cyc) - mine)}), only rows {sorted(mine - set(cyc))[:5]} ({len(mine - set(cyc))})")
    sums = {}
    for r in rows:
        if not isinstance(cyc[r["port"]], int) or isinstance(cyc[r["port"]], bool): raise GenError(f"count_aligned_cycles[{r['port']}] is not an integer")
        sums[r["lane"]] = sums.get(r["lane"], 0) + cyc[r["port"]]
    bad = [(ln, int(v.get("clock_landing", 0)), sums.get(ln, 0)) for ln, v in lat.items() if int(v.get("clock_landing", 0)) != sums.get(ln, 0)]
    if bad: raise GenError(f"{len(bad)} lanes: clock_landing != sum of count_aligned_cycles of their rows (lane, clock_landing, sum): {bad[:5]}")
    unk = sorted(set(sums) - set(lat))
    if unk: raise GenError(f"rows on lanes with no latency entry: {unk[:5]}")
    return "checked"


def build(plan, tree, pr, capture=None):
    parts = {p["name"] for p in plan["partitions"]}
    lost = sorted(parts - set(pr)); extra = sorted(set(pr) - parts)
    if lost: raise GenError(f"{len(lost)} partitions have no region: {lost[:5]}")
    if extra: raise GenError(f"region map names {len(extra)} partitions not in the plan: {extra[:5]}")
    taps = {}
    for t in tree["taps"]: taps.setdefault(t["part"], 0); taps[t["part"]] += 1
    notap = sorted(p for p in parts if p not in taps)
    if notap: raise GenError(f"{len(notap)} region parts have no tree tap: {notap[:5]}")
    lane_of = {q: l["id"] for l in plan["lanes"] for q in l["ports"]}
    rows = []
    for p in sorted(plan["ports"], key=lambda x: x["id"]):
        s, d = p["src"]["part"], p["dst"]["part"]
        if s not in parts or d not in parts: raise GenError(f"port {p['id']}: endpoint partition unknown ({s}, {d})")
        if pr[s] == pr[d]: continue                      # same region: not a crossing (landed_phase_ocv.py:151)
        rows.append(dict(port=p["id"], lane=lane_of.get(p["id"]), src=s, dst=d, src_region=pr[s], dst_region=pr[d],
                         width=p["width"], kind=p.get("kind"), added_cycles=UNSOLVED))
    net = (plan.get("clock") or {}).get("landing_network") or {}
    edges = {e["id"][len("cland_clk__"):] for e in net.get("edges", []) if e.get("id", "").startswith("cland_clk__")}
    if edges:
        mine = {r["port"] for r in rows}
        if mine != edges:
            raise GenError(f"row set != plan cland_clk__ edges: only rows {sorted(mine - edges)[:5]} ({len(mine - edges)}), only plan {sorted(edges - mine)[:5]} ({len(edges - mine)})")
    lane_sum = lane_sum_check(plan, rows, net)
    p_by_id = {p["id"]: p for p in plan["ports"]}
    ends = {r[k] for r in rows for k in ("src", "dst")}
    cap = None
    if capture is not None:
        c = capture.get("capture")
        if set(capture) != {"capture"} or not isinstance(c, dict): raise GenError("start_xy: only a 'capture' map is accepted (launch source unknown)")
        bad = sorted(set(c) - ends)
        if bad: raise GenError(f"capture keys that are not landed-crossing ends: {bad[:5]}")
        for k, v in c.items():
            if len(v) != 2 or not all(math.isfinite(float(x)) for x in v): raise GenError(f"capture {k}: not a finite point")
        cap = dict(capture=c)
        missing_xy = sorted(ends - set(c))
    else:
        missing_xy = None
    regs = sorted({r["src_region"] for r in rows} | {r["dst_region"] for r in rows})
    sidecar = dict(schema="opentallas.fallback_landed.v1", granularity="plan region_map", generator="ca_sidecar_skeleton.py SKELETON (UNSOLVED)",
                   added_cycles_per_crossing="count_aligned", crossings=len(rows), ports=rows,
                   count_aligned=dict(schema="opentallas.count_align_bind.v2", root=UNSOLVED, pad=UNSOLVED, root_settle_cycles=plan_root_settle(net),
                                      ports={r["port"]: dict(K=UNSOLVED, depth=UNSOLVED, sched_lat=UNSOLVED, tree=UNSOLVED, freg=plan_freg(plan, p_by_id[r["port"]])) for r in rows},
                                      regions={x: dict(parent=UNSOLVED, tree_port=UNSOLVED, edge_fall=UNSOLVED, pad=UNSOLVED, origin_part=UNSOLVED) for x in regs},
                                      unknown_blocks=["parts", "frame_clock_regions", "start_ports", "relay_stages", "frame", "strap_form"]))
    return sidecar, dict(part_region=pr, region_parts={}), cap, dict(lane_sum=lane_sum, ends=len(ends), regions=len(regs), same_region_ports=len(plan["ports"]) - len(rows), capture_missing=missing_xy)

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", required=True); ap.add_argument("--tree", required=True); ap.add_argument("--out-dir", required=True)
    ap.add_argument("--plan-root"); ap.add_argument("--regions"); ap.add_argument("--capture-xy"); ap.add_argument("--plan-sha")
    a = ap.parse_args(argv)
    try:
        if os.path.exists(a.out_dir): raise GenError(f"refusing to overwrite {a.out_dir}")
        if a.plan_sha and not sha(a.plan).startswith(a.plan_sha): raise GenError("plan sha differs from --plan-sha")
        plan = json.load(open(a.plan)); tree = json.load(open(a.tree))
        pr, rf, rd = region_map(plan, a.plan_root, a.regions)
        sc, rj, cap, info = build(plan, tree, pr, json.load(open(a.capture_xy)) if a.capture_xy else None)
    except GenError as e:
        print("GEN FAIL:", e, file=sys.stderr); return 2
    cnt = {}
    for v in pr.values(): cnt[v] = cnt.get(v, 0) + 1
    rj["region_parts"] = dict(sorted(cnt.items())); rj["source"] = dict(file=rf, sha256=sha(rf), plan_sha256=sha(a.plan))
    sc["source"] = dict(plan_sha256=sha(a.plan), tree_sha256=sha(a.tree), regions_sha256=sha(rf))
    os.makedirs(a.out_dir)
    for n, d in (("regions.json", rj), ("sidecar_UNSOLVED.json", sc), ("start_xy.json", cap)):
        if d is not None: json.dump(d, open(os.path.join(a.out_dir, n), "x"), indent=1)
    print("GEN OK", json.dumps(info)); return 0

if __name__ == "__main__": sys.exit(main())
