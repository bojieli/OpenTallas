#!/usr/bin/env python3
"""softreach_stage.py (KV-LANDREACH 11-29, C-SOFTCELL-FANOUT-REACH fix generator): priced stations from a soft cell's site.

softseat_census.py finds REACH-FAIL soft-cell legs: a first register (u_ist_<B>_0 / u_bout_<B>) fed by a soft plan cell output
w_<inst>_<pin> whose seat is > hop um from the cell's best single site.  Two plan forms make them:
  RESPREAD  an internal_stations row conn bus:<B> exists but its stations were seeded away from the cell (KV-HG-OPUS 'R8 bundle
            mate' rows pile N FIRM stations within ~100 um of the exit face; 'estimated' vq rows start at a guessed logic site),
            so the leg cell -> station 0 is one unpriced cycle of up to 2.3 mm.
  NEWROW    no row: u_bout_<B> is the first register and the leg cell -> face window is one cycle.
The generator (no hand seats; routing, count and seeds are cutroute_stage.route + wire_pipe.stages_needed / seed_sites):
  site     = the cell's best single site: its relay seat if seated, else the L1 median of its legs' current destinations,
             moved to the nearest grid point clear of the hard cores (+halo) when it falls inside one
             (the same site softseat_census measures from; the cell is not seated - the stations pull the placer to it)
  per bus B with >= 1 REACH-FAIL leg (all launching cells of B taken together; the farthest launcher's route is the chain):
    route  = cutroute_stage.route(site -> row to_um | bus target window) round the hard cores (+halo)
    need   = max(wire_pipe.stages_needed(route), ceil(route / hop) - 1)   (the CBC hop floors the calibrated count: wire_pipe's
             651 ps / 0.72 ps/um x 1.15 reach is ~786 um, but pv_v1n CTS measured 2220 ps on the 2079 um leg, ~1.07 ps/um)
    RESPREAD (row exists, k stations):  need <= k -> the k stations re-seeded along the route (0 cycles);
                                        need >  k -> need stations along the route, +(need - k) cycles on B's outbound lanes
    NEWROW: row {capture 'face bus B', conn 'bus:B', launch 'cell u_<inst>.<pin>', from_um site, regs_um seeds, to_um}, +need
  native   with --asbuilt, a NEWROW on a native-source bus (bind native_istations) takes n = max(count, old fixed_cycles - destination
           stations - receiver soft) stations and sets fixed_cycles = n + destination + receiver soft (adv_ist_price FIXED-SPLIT):
           the old receiver pad becomes source stations, usually 0 added cycles
  lanes    fixed_cycles += added count (fwd side: max over rows of a lane), latency.lanes refreshed (cutroute_stage form)
  equal    --equal-bus RE (repeatable): every lane whose source bus fullmatches RE takes the largest cycle delta of the lanes of
           the SAME bus name, as a receiver pad (fixed_cycles += delta, no row).  A schedule term that is one RTL parameter over
           many frames needs it: KV ECTL RESPONSE_LAT = 8 + D(o_ectl_Q_N_rq) + D(o_slg_Q_N_krsp) must agree over all 32 hg frames
           (bind/kv_regen.py PARAM_REGEN 'K round trips differ per frame'); row S2n added +3 on the 4 kv3_pc frames' krsp only.
           A native-source lane cannot take a pad (fixed == source + destination + receiver soft): its delta becomes destination
           stations on the receiver type's row of that bus, re-seeded along the row's own path (the row must exist and every lane
           into it must take the same delta, else refused).  KV: the 7 non-zero hg frame types' i_slg_Q_N_krsp rows +3.
  every row edited carries a note naming this tool, the cell, the site, the route and the count.

  softreach_stage.py PLAN --rt RT --bound-dir RTLDIR --types RE --out-dir DIR --tag TAG [--hop 405] [--halo 4.32] [--grid 8.64]
                     [--asbuilt AB] [--equal-bus RE ...]
Outputs DIR/ops_TAG.json, rep_TAG.json, plan_TAG.json (only when nothing is refused and no untouched lane changes latency)."""
import argparse
import copy
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cutroute_stage as CR      # noqa: E402
import softseat_census as SC     # noqa: E402


HOP_MARGIN = 0.95


def free_site(W, H, cores, p, grid, halo):
    """p if it is clear of every hard core (+halo), else the nearest clear grid point (L1 rings): a median can fall inside a core"""
    def clear(x, y):
        return 0 <= x <= W and 0 <= y <= H and not any(r[0] - halo < x < r[2] + halo and r[1] - halo < y < r[3] + halo for r in cores)
    if clear(*p):
        return list(p)
    for k in range(1, int((W + H) / grid) + 1):
        cand = [(p[0] + i * grid, p[1] + (k - abs(i)) * sgn * grid) for i in range(-k, k + 1) for sgn in ((1, -1) if k - abs(i) else (1,))]
        ok = [c for c in cand if clear(*c)]
        if ok:
            c = min(ok, key=lambda c: (abs(c[0] - p[0]) + abs(c[1] - p[1]), c))
            return [round(c[0], 3), round(c[1], 3)]
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan"); ap.add_argument("--rt", required=True); ap.add_argument("--bound-dir", required=True)
    ap.add_argument("--types", required=True); ap.add_argument("--out-dir", required=True); ap.add_argument("--tag", required=True)
    ap.add_argument("--hop", type=float, default=405.0); ap.add_argument("--halo", type=float, default=4.32)
    ap.add_argument("--grid", type=float, default=8.64)
    ap.add_argument("--equal-bus", action="append", default=[], metavar="RE",
                    help="lanes whose source bus fullmatches RE get the largest cycle delta of their bus name (receiver pad): "
                    "one schedule parameter over many frames (KV: 'o_ectl_Q_N_rq|o_slg_Q_N_krsp')")
    ap.add_argument("--asbuilt", help="the bind as-built (asbuilt_*.json): native-source buses are priced as the strict bind prices "
                    "them (fixed_cycles == source stations + destination stations + receiver soft, adv_ist_price FIXED-SPLIT)")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(a.rt) / "tools" / "die_plan"))
    import schema as S          # noqa: E402
    import check as C           # noqa: E402
    import wire_pipe as WP      # noqa: E402

    raw = json.loads(Path(a.plan).read_text())
    new = copy.deepcopy(raw)
    P = S.Plan(copy.deepcopy(raw))
    cal = WP.load_calib()
    ab = json.loads(Path(a.asbuilt).read_text()) if a.asbuilt else None
    native = (lambda tn, B: False)
    if ab is not None:
        import adv_stn_conflict as SN   # noqa: E402

        def native(tn, B):
            sc = SN.native_scope(ab, tn)
            return sc is not None and (not sc or B in sc)
    parts_t = {r["name"]: r["type"] for r in raw["partitions"]}

    def dst_soft(lid):
        """(destination row stations, receiver soft cycles) of lane lid's last port (the bind's native fixed split)"""
        b = P.ports[raw["lanes"][lidx[lid]]["ports"][-1]].get("dst") or {}
        dt = raw["partition_types"].get(parts_t.get(b.get("part"))) or {}
        d = max((len(e.get("regs_um") or []) for e in dt.get("internal_stations") or [] if e.get("conn") == "bus:" + str(b.get("bus"))), default=0)
        s = int((((dt.get("soft_latency") or {}).get("in") or {}).get(b.get("bus"), 0)) or 0)
        return d, s
    fset = {}
    used = {}
    for r in raw["partitions"]:
        used.setdefault(r["type"], []).append(r["name"])
    lane_of = {}
    lidx = {l["id"]: i for i, l in enumerate(raw["lanes"])}
    for l in raw["lanes"]:
        p0 = P.ports[l["ports"][0]]
        lane_of.setdefault((p0["src"]["part"], p0["src"]["bus"]), []).append(l["id"])
    res = SC.census(raw, a.bound_dir, a.types)
    SC.reach(res, raw, lambda tn: C._bus_targets(P, tn), a.hop)
    ops, bad, rep = [], [], dict(plan=a.plan, hop_um=a.hop, types={})
    fwd = {}
    for tn in sorted(res):
        if tn not in used:
            continue
        legs = res[tn]
        fail_bus = sorted({l["bus"] for l in legs if l["reach_fail"]})
        if not fail_bus:
            continue
        T = new["partition_types"][tn]
        tgt = C._bus_targets(P, tn)
        W_, H_ = T["outline_um"]
        cores = [[h["origin_um"][0], h["origin_um"][1], h["origin_um"][0] + h["outline_um"][0], h["origin_um"][1] + h["outline_um"][1]]
                 for h in T.get("hard_cores") or []]
        tr = rep["types"][tn] = dict(rows=[], unresolved=[])
        for B in fail_bus:
            bl = [l for l in legs if l["bus"] == B]          # every launching cell of B (fail or not): one chain must serve all
            sites = {l["cell"]: free_site(W_, H_, cores, l["cell_site"], a.grid, a.halo) for l in bl if l.get("cell_site")}
            sites = {k: v for k, v in sites.items() if v}
            rows = [(i, r) for i, r in enumerate(T.get("internal_stations") or []) if r.get("conn") == f"bus:{B}"]
            to = rows[0][1]["to_um"] if rows else (list(tgt[B][1]) if B in tgt else None)
            if to is None or not sites:
                tr["unresolved"].append(dict(bus=B, why="no destination window" if to is None else "no cell site"))
                continue
            best = None
            for cell, st in sorted(sites.items()):
                pts = CR.route(W_, H_, cores, st, to, a.grid, a.halo)
                if pts is None:
                    tr["unresolved"].append(dict(bus=B, why=f"cell {cell} site {st} has no route (inside a hard core)"))
                    continue
                L = WP.chain_length(pts)
                if best is None or L > best[1]:
                    best = (cell, L, pts, st)
            if best is None:
                continue
            cell, L, pts, st = best
            need = WP.stages_needed(L, cal)
            if need == WP.LOGIC:
                bad.append(f"{tn}.{B}: LOGIC-bound leg")
                continue
            wp_need = need
            need = max(need, math.ceil(L / (a.hop * HOP_MARGIN)) - 1)   # 5 %: the census measures from the unsnapped median
            k = len(rows[0][1].get("regs_um") or []) if rows else 0
            n = max(need, k)
            lanes = sorted({lid for pn in used[tn] for lid in lane_of.get((pn, B), [])})
            nat = not rows and native(tn, B) and lanes
            if nat:   # NEWROW on a native-source bus: the old fixed_cycles (receiver pad) becomes source stations, 0 added cycles
                ds = {lid: dst_soft(lid) for lid in lanes}
                n = max([n] + [int(raw["lanes"][lidx[lid]].get("fixed_cycles", 0)) - sum(ds[lid]) for lid in lanes])
            add = n - k
            seeds = WP.seed_sites(pts, n) if n else []
            form = "RESPREAD" if rows else "NEWROW"
            note = (f"KV-LANDREACH softreach_stage (C-SOFTCELL-FANOUT-REACH): {form} soft-cell leg {'+'.join(sorted(sites))} -> {B}; "
                    f"chain from {cell} best single site {st} (L1 median of its destinations), routed {L:.0f} um round the hard cores; "
                    f"count {need} = max(wire_pipe {wp_need} (budget {WP.budget_ps(cal):.0f} ps), ceil(route/{a.hop:.0f})-1), {k} station(s) before"
                    + (f"; native-source bus: {n} station(s) = max(count, old fixed_cycles - destination - receiver soft), lane fixed_cycles = "
                       f"stations + destination + receiver soft (bind native split)" if nat else
                       f", +{add} cycle(s) on the outbound lanes of {B} (OWNER pre-approved)" if add else ", 0 cycles (re-seeded)"))
            info = dict(bus=B, form=form, cells=sorted(sites), chain_cell=cell, site=st, route_um=round(L, 1), wp_need=wp_need, need=need, before=k,
                        after=n, add=add)
            if rows:
                for i, r in rows:                            # duplicate rows of one conn are kept in step
                    r2 = dict(r, from_um=st, regs_um=seeds, launch=f"cell {cell}",
                              note=note + " | was: " + str(r.get("note", ""))[:240])
                    ops.append(dict(op="replace", path=CR.ptr("partition_types", tn, "internal_stations", i), value=r2))
                    T["internal_stations"][i] = r2
            elif n:
                bits = max(int(l.get("bits") or 1) for l in bl)
                row = dict(bits=bits, capture=f"face bus {B}", conn=f"bus:{B}", from_um=st, launch=f"cell {cell}", note=note,
                           regs_um=seeds, to_um=to)
                ops.append(dict(op="add", path=CR.ptr("partition_types", tn, "internal_stations", "-"), value=row))
                T.setdefault("internal_stations", []).append(row)
            info["lanes"] = lanes
            if nat:
                info["native"] = True
                for lid in lanes:
                    fset[lid] = max(fset.get(lid, 0), n + sum(ds[lid]))
                    fwd[lid] = max(fwd.get(lid, 0), fset[lid] - int(raw["lanes"][lidx[lid]].get("fixed_cycles", 0)))
            elif add:
                if not lanes:
                    bad.append(f"{tn}.{B}: +{add} cycles but no outbound lane")
                for lid in lanes:
                    fwd[lid] = max(fwd.get(lid, 0), add)
            tr["rows"].append(info)
    if a.equal_bus:
        import re as _re
        bus_lanes = {}
        for (pn, B), lids in lane_of.items():
            if any(_re.fullmatch(rx, B) for rx in a.equal_bus):
                bus_lanes.setdefault(B, set()).update(lids)
        rep["equal"] = {}
        for B, lids in sorted(bus_lanes.items()):
            d = {lid: (fset[lid] - int(raw["lanes"][lidx[lid]].get("fixed_cycles", 0))) if lid in fset else fwd.get(lid, 0) for lid in lids}
            top = max(d.values())
            low = sorted(lid for lid, v in d.items() if v < top)
            if not top or not low:
                continue
            dst_add = {}                                  # (dst type, dst bus) -> {lane: extra stations}
            for lid in low:
                src = P.ports[raw["lanes"][lidx[lid]]["ports"][0]]["src"]["part"]
                if native(parts_t.get(src), B):
                    db = P.ports[raw["lanes"][lidx[lid]]["ports"][-1]].get("dst") or {}
                    dst_add.setdefault((parts_t.get(db.get("part")), db.get("bus")), {})[lid] = top - d[lid]
                    continue
                if lid in fset:
                    fset[lid] += top - d[lid]
                fwd[lid] = top
            # a native-source lane cannot take a pad (fixed == source + destination + receiver soft): the delta becomes
            # destination stations, re-seeded along the destination row's own path; every lane into that row must take it
            for (dtn, dbus), want in sorted(dst_add.items(), key=lambda t: str(t[0])):
                into = {lid for (pn, b), ls in lane_of.items() for lid in ls
                        if (P.ports[raw["lanes"][lidx[lid]]["ports"][-1]].get("dst") or {}).get("bus") == dbus
                        and parts_t.get((P.ports[raw["lanes"][lidx[lid]]["ports"][-1]].get("dst") or {}).get("part")) == dtn}
                DT = new["partition_types"].get(dtn) or {}
                drows = [(i, r) for i, r in enumerate(DT.get("internal_stations") or []) if r.get("conn") == f"bus:{dbus}"]
                dv = set(want.values())
                if not drows or len(dv) != 1 or into - set(want):
                    bad.append(f"equal-bus {B}: native lanes {sorted(want)} into {dtn}.{dbus}: no destination row, unequal deltas "
                               f"{sorted(dv)} or other lanes {sorted(into - set(want))[:4]} share the row (needs a source station row)")
                    continue
                dd = dv.pop()
                for i, r in drows:
                    pts = [r.get("from_um")] + list(r.get("regs_um") or []) + [r.get("to_um")]
                    pts = [q for q in pts if q]
                    k = len(r.get("regs_um") or [])
                    seeds = WP.seed_sites(pts, k + dd)
                    r2 = dict(r, regs_um=seeds, note=(f"KV-LANDREACH softreach_stage --equal-bus {B}: +{dd} destination station(s) "
                              f"({k} -> {k + dd}) re-seeded along the row's own path, so the native lanes keep fixed == source + "
                              f"destination + soft while matching the frame delta | was: " + str(r.get("note", ""))[:200]))
                    ops.append(dict(op="replace", path=CR.ptr("partition_types", dtn, "internal_stations", i), value=r2))
                    DT["internal_stations"][i] = r2
                for lid in want:
                    if lid in fset:
                        fset[lid] += dd
                    fwd[lid] = top
                rep.setdefault("equal_dst", []).append(dict(bus=B, type=dtn, dst_bus=dbus, add=dd, rows=len(drows), lanes=sorted(want)))
                print(f"  equal-bus {B}: {dtn}.{dbus} +{dd} destination station(s) on {len(drows)} row(s), lanes {sorted(want)}")
            rep["equal"][B] = dict(delta=top, padded=low, lanes=len(lids))
            print(f"  equal-bus {B}: +{top} on all {len(lids)} lanes ({len(low)} padded)")
    for lid, n in sorted(fwd.items()):
        i = lidx[lid]
        f0 = int(new["lanes"][i].get("fixed_cycles", 0))
        v = fset.get(lid, f0 + n)
        ops.append(dict(op="replace" if "fixed_cycles" in new["lanes"][i] else "add", path=CR.ptr("lanes", i, "fixed_cycles"), value=v))
        new["lanes"][i]["fixed_cycles"] = v
    P1 = S.Plan(copy.deepcopy(new))
    lat = new.setdefault("latency", {}).setdefault("lanes", {})
    rep["lanes"] = {}
    for lid in sorted(fwd):
        d0, d1 = P.lane_latency(lid), P1.lane_latency(lid)
        row = dict(lat.get(lid) or {}, **{k: d1[k] for k in ("cycles", "natural", "fixed", "stations", "boundary", "faces", "pad") if k in d1})
        ops.append(dict(op="replace" if lid in lat else "add", path=CR.ptr("latency", "lanes", lid), value=row))
        rep["lanes"][lid] = dict(before=d0["cycles"], after=d1["cycles"])
        lat[lid] = row
    moved = [lid for lid in P.lanes if lid not in fwd and P.lane_latency(lid) != P1.lane_latency(lid)]
    if moved:
        bad.append(f"{len(moved)} untouched lanes change latency: {moved[:5]}")
    rep.update(n_ops=len(ops), refused=bad)
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"ops_{a.tag}.json").write_text(json.dumps(ops, indent=1) + "\n")
    (out / f"rep_{a.tag}.json").write_text(json.dumps(rep, indent=1) + "\n")
    nrow = sum(len(t["rows"]) for t in rep["types"].values())
    print(f"softreach_stage {a.tag}: {len(rep['types'])} types, {nrow} buses, {len(fwd)} lanes +cycles, {len(ops)} ops, refused {len(bad)}")
    for tn, t in rep["types"].items():
        for r in t["rows"]:
            print(f"  {tn:24s} {r['form']:8s} {r['bus'][:40]:40s} route {r['route_um']:7.1f} need {r['need']} {r['before']}->{r['after']} "
                  f"+{r['add']} {r['lanes']} from {r['chain_cell']}")
        for u in t["unresolved"]:
            print(f"  {tn:24s} UNRESOLVED {json.dumps(u)[:200]}")
    for lid, v in rep["lanes"].items():
        print("   lane", lid, v["before"], "->", v["after"])
    for b in bad:
        print("   REFUSE", b)
    if bad:
        return 2
    (out / f"plan_{a.tag}.json").write_text(json.dumps(new, indent=1) + "\n")
    print("wrote", out / f"plan_{a.tag}.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
