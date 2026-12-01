#!/usr/bin/env python3
"""cutroute_stage.py (KV-LANDREACH 11-29, FABLE-KV-PV-CLKRST Row A PVCUT-FWD-STAGE): internal stations on cut-route forward buses.

type_split turns a two-leaf net across pieces into a cut route: an out bus o_<stem>_p of the source piece whose bound
register u_bout_o_<stem>_p is fed by WIRING ONLY from an in-bus face register u_bin_<in> of the same piece, and a lane
"cut route ... piece a -> b" with 0 fixed cycles.  No internal_stations row is written, so the leg u_bin_<in> ->
u_bout_<out> is one zero-logic cycle however long it is (kv3_pv ctl_cmd_p 2,399 um, -970 ps at CTS).
wire_pipe.py solve prices only EXISTING chains, so it cannot create these rows.  This generator does, then hands the
result to wire_pipe (solve must add 0 more; check must be LEGAL):

  for every type matching --types (used by a partition) and every bound `ot_dp_st u_bout_<B>` with B ending '_p',
  B outbound on a 'cut route' lane, and no internal_stations row conn 'bus:<B>':
    launch  = every u_bin_<in> whose q feeds .d of u_bout_<B> by wiring only (bound RTL); anything else -> unresolved
    route   = shortest Manhattan path (8.64 um grid, bend penalty) from the launch window to the B window
              (check._bus_targets) around the type's hard cores (+ halo); the longest launch route is the chain
    count   = wire_pipe.stages_needed(route length, wire_pipe calibration)   (0 -> no row)
    seeds   = wire_pipe.seed_sites(route, count) (in channels by construction; TOOL-STAGEBAL may move them)
  row     internal_stations += {bits, capture 'face bus B', conn 'bus:B', from_um, launch 'bus <in>', regs_um, to_um, note}
  latency every outbound lane of B: fixed_cycles += count; latency.lanes[lane] = schema.lane_latency (other lanes unchanged)

  --cell-launch  a .d ident driven by a soft instance output (net w_<inst>_<pin>, bind naming) launches at the centroid of
                 that instance's plan relay_sites seats (u_<inst>.<pin>* first, else u_<inst>.* as a proxy); unseated drivers
                 and seats inside a hard core (+halo) stay UNRESOLVED (row launch text 'cell u_<inst>.<pin>').
  --rcv-legs     receiver form (PVCUT-RCV-STAGE): a cut-route IN bus <X>_p whose readers (soft cells crossed, register
                 stages credited, rowb_measure.sinks_of) reach a hard core / u_bout face beyond reach gets an in-bus row
                 (stations after u_bin) and +n on the same inbound cut lane (added to any forward stations of that lane).
  --in-leg I:E   Row E form: IN bus I whose consumer is an unseated plan-cell chain ending on out bus E (in window -> E window).
  --only-in-legs / --only-rcv-legs  emit only that form (staged rows on top of an earlier delta).

  cutroute_stage.py PLAN --rt RT --bound-dir RTLDIR --types RE --out-dir DIR --tag TAG [--halo 4.32] [--grid 8.64]
                    [--cell-launch] [--rcv-legs [--only-rcv-legs]] [--in-leg I:E ... [--only-in-legs]]
Outputs DIR/ops_TAG.json (plan_ops add/replace), rep_TAG.json (per type rows / unresolved / skipped, lane before->after),
plan_TAG.json (written only when nothing is refused and no untouched lane changes latency)."""
import argparse
import copy
import heapq
import json
import re
import sys
from pathlib import Path

ST = re.compile(r"ot_dp_st\s*#\(\s*\.W\((\d+)\)\s*\)\s*u_bout_(\w+)\s*\((.*?)\);", re.S)


def ptr(*parts):
    return "/" + "/".join(str(p).replace("~", "~0").replace("/", "~1") for p in parts)



INST = re.compile(r"^\s*(?:\(\*[^*]*\*\)\s*)?([A-Za-z_]\w*)\s*(?:#\s*\((?:[^()]|\([^()]*\))*\))?\s+(u_\w+)\s*\((.*?)\);", re.S | re.M)
PIN = re.compile(r"\.(\w+)\s*\(\s*([A-Za-z_]\w*)\s*(?:\[[^\]]*\])?\s*\)")


def drivers(txt):
    """wire -> (inst, pin) of its driver: the bind names an instance output net w_<inst without u_>_<pin>"""
    out = {}
    for m in INST.finditer(txt):
        if m.group(1) in ("module", "assign", "wire", "input", "output"):
            continue
        for pin, w in PIN.findall(m.group(3)):
            if w == f"w_{m.group(2)[2:]}_{pin}":          # the bind names an instance output wire w_<inst>_<pin>
                out[w] = (m.group(2), pin)
    return out


def cell_site(rs, inst, pin):
    for pre in (f"{inst}.{pin}", f"{inst}."):
        pts = [v for k, v in rs.items() if k.startswith(pre) and isinstance(v, list) and len(v) == 2]
        if pts:
            return [round(sum(p[0] for p in pts) / len(pts), 3), round(sum(p[1] for p in pts) / len(pts), 3)], f"{pre}* x{len(pts)}"
    return None, None


def route(W, H, cores, a, b, grid, halo):
    """shortest rectilinear path a -> b on a grid, cells inside a core (+halo) blocked (end cells always free)"""
    nx, ny = int(W // grid) + 1, int(H // grid) + 1

    def cell(p):
        return (min(nx - 1, max(0, int(round(p[0] / grid)))), min(ny - 1, max(0, int(round(p[1] / grid)))))

    def blocked(i, j):
        x, y = i * grid, j * grid
        return any(r[0] - halo < x < r[2] + halo and r[1] - halo < y < r[3] + halo for r in cores)
    s, t = cell(a), cell(b)
    INF = float("inf")
    dist = {(s, -1): 0.0}
    prev = {}
    pq = [(0.0, s, -1)]
    best = None
    while pq:
        d, c, dr = heapq.heappop(pq)
        if d > dist.get((c, dr), INF):
            continue
        if c == t:
            best = (c, dr)
            break
        for k, (di, dj) in enumerate(((1, 0), (-1, 0), (0, 1), (0, -1))):
            n = (c[0] + di, c[1] + dj)
            if not (0 <= n[0] < nx and 0 <= n[1] < ny) or (n != t and blocked(*n)):
                continue
            nd = d + grid + (0.5 * grid if dr not in (-1, k) else 0.0)
            if nd < dist.get((n, k), INF):
                dist[(n, k)] = nd
                prev[(n, k)] = (c, dr)
                heapq.heappush(pq, (nd, n, k))
    if best is None:
        return None
    cells = [best[0]]
    st = best
    while st in prev:
        st = prev[st]
        cells.append(st[0])
    cells.reverse()
    pts = [list(a)] + [[c[0] * grid, c[1] * grid] for c in cells[1:-1]] + [list(b)]
    # collapse collinear points
    out = [pts[0]]
    for p in pts[1:]:
        if len(out) >= 2 and ((out[-2][0] == out[-1][0] == p[0]) or (out[-2][1] == out[-1][1] == p[1])):
            out[-1] = p
        else:
            out.append(p)
    return [[round(v, 4) for v in p] for p in out]


def core_route(W, H, cores, fr, box, grid, halo):
    """route from fr to a reader core: the core box (+ halo + grid) is entered at its point nearest fr; when that side faces a
    gap no route enters (another core), the other sides and corners are tried and the shortest route wins.  -> (pts|None, to)"""
    e = halo + grid
    bx = (box[0] - e, box[1] - e, box[2] + e, box[3] + e)
    cl = lambda q: [round(min(max(q[0], 0.0), W), 3), round(min(max(q[1], 0.0), H), 3)]
    px, py = min(max(fr[0], bx[0]), bx[2]), min(max(fr[1], bx[1]), bx[3])
    near = cl([px, py])
    pts = route(W, H, cores, fr, near, grid, halo)
    if pts is not None:
        return pts, near
    alts = [cl(q) for q in ([bx[0], py], [bx[2], py], [px, bx[1]], [px, bx[3]], [bx[0], bx[1]], [bx[0], bx[3]], [bx[2], bx[1]], [bx[2], bx[3]])]
    got = [(sum(abs(u[0] - v[0]) + abs(u[1] - v[1]) for u, v in zip(q, q[1:])), i, q, t) for i, t in enumerate(alts)
           for q in [route(W, H, cores, fr, t, grid, halo)] if q]
    if not got:
        return None, near
    _, _, q, t = min(got)
    return q, t


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for k in ("--rt", "--bound-dir", "--types", "--out-dir", "--tag"):
        ap.add_argument(k, required=True)
    ap.add_argument("plan")
    ap.add_argument("--halo", type=float, default=4.32)
    ap.add_argument("--grid", type=float, default=8.64)
    ap.add_argument("--in-leg", action="append", default=[], metavar="IN_BUS:END_BUS",
                    help="Row E form: a cut-route IN bus whose consumer is an unseated plan-cell chain that ends on END_BUS; the chain "
                         "from the IN window to the END_BUS window gets the wire_pipe count of stations (launch face, capture chain)")
    ap.add_argument("--only-in-legs", action="store_true", help="emit only the --in-leg rows")
    ap.add_argument("--rcv-legs", action="store_true",
                    help="receiver form (KV-LANDREACH PVCUT-RCV-STAGE): for a cut-route IN bus <X>_p, the readers of <X>_p_q are walked "
                         "(rowb_measure.sinks_of: soft cells crossed, register stages credited) to hard cores / u_bout faces; the leg to "
                         "the worst sink (routed, to the nearest free cell of the core box) gets max(0, wire_pipe count - credited regs) "
                         "stations after u_bin (in-bus row), +n on the inbound cut lane")
    ap.add_argument("--only-rcv-legs", action="store_true", help="emit only the --rcv-legs rows")
    ap.add_argument("--cell-launch", action="store_true",
                    help="resolve a u_bout .d ident driven by a soft instance output (wire on .<pin>(w)) at the centroid of that "
                         "instance's plan relay_sites seats (u_<inst>.<pin>* first, else u_<inst>.*); unseated drivers stay UNRESOLVED")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(a.rt) / "tools" / "die_plan"))
    import schema as S          # noqa: E402
    import check as C           # noqa: E402
    import wire_pipe as WP      # noqa: E402

    raw = json.loads(Path(a.plan).read_text())
    new = copy.deepcopy(raw)
    P = S.Plan(copy.deepcopy(raw))
    cal = WP.load_calib()
    used = {}
    for r in raw["partitions"]:
        used.setdefault(r["type"], []).append(r["name"])
    lane_of = {}
    lidx = {l["id"]: i for i, l in enumerate(raw["lanes"])}
    lane_in = {}
    for l in raw["lanes"]:
        p0, p1 = P.ports[l["ports"][0]], P.ports[l["ports"][-1]]
        lane_of.setdefault((p0["src"]["part"], p0["src"]["bus"]), []).append(l["id"])
        lane_in.setdefault((p1["dst"]["part"], p1["dst"]["bus"]), []).append(l["id"])
    ops, rep, bad = [], dict(plan=a.plan, types={}), []
    side_add = dict(fwd={}, rcv={}, inleg={})   # LANE-SIDE-SUM 11-29: source-side (fwd, max over rows) and destination-side (rcv, in-leg)
    #   stations of one lane are in SERIES: they add, independent of the type order (ACE5B: kv3_pv rcv +1 then kv3_pve fwd max(1,1) lost a cycle)
    rx = re.compile(a.types)
    for tn in sorted(t for t in raw["partition_types"] if rx.search(t) and t in used):
        T = new["partition_types"][tn]
        tr = dict(rows=[], skipped=[], unresolved=[])
        rep["types"][tn] = tr
        f = Path(a.bound_dir) / f"{tn}_part.sv"
        if not f.is_file():
            f = Path(a.bound_dir) / f"{tn}.sv"        # split / renamed types are emitted without the _part suffix
        if not f.is_file():
            tr["unresolved"].append(f"no bound module {f.name}")
            continue
        txt = f.read_text()
        tgt = C._bus_targets(P, tn)
        drv = drivers(txt) if a.cell_launch else {}
        rsites = T.get("relay_sites") or {}
        have = {r.get("conn") for r in T.get("internal_stations") or []}
        W_, H_ = T["outline_um"]
        cores = [[h["origin_um"][0], h["origin_um"][1], h["origin_um"][0] + h["outline_um"][0], h["origin_um"][1] + h["outline_um"][1]]
                 for h in T.get("hard_cores") or []]
        for m in ([] if (a.only_in_legs or a.only_rcv_legs) else ST.finditer(txt)):
            w, B, body = int(m.group(1)), m.group(2), m.group(3)
            if not B.endswith("_p"):
                continue
            lanes = sorted({lid for pn in used[tn] for lid in lane_of.get((pn, B), [])})
            cut = [lid for lid in lanes if "cut route" in str(raw["lanes"][lidx[lid]].get("note", ""))]
            if not cut:
                continue
            if f"bus:{B}" in have:
                tr["skipped"].append(dict(bus=B, why="internal_stations row exists"))
                continue
            dm = re.search(r"\.d\((.*?)\)\s*,\s*\.ea", body, re.S)
            ids = re.findall(r"[A-Za-z_]\w*", dm.group(1)) if dm else []
            launches = sorted({i[:-2] for i in ids if i.endswith("_q") and i[:-2] in tgt})
            other = sorted({i for i in ids if not (i.endswith("_q") and i[:-2] in tgt)})
            cells = {}
            if a.cell_launch and other:
                for net in list(other):
                    if net in drv:
                        xy, how = cell_site(rsites, *drv[net])
                        if xy is not None:
                            cells[f"cell {drv[net][0]}.{drv[net][1]}"] = (xy, how)
                            other.remove(net)
                        else:
                            other[other.index(net)] = f"{net}<-{drv[net][0]}.{drv[net][1]} (unseated)"
            if (not launches and not cells) or other or B not in tgt:
                tr["unresolved"].append(dict(bus=B, d=(dm.group(1)[:160] if dm else None), other=other[:6]))
                continue
            to = list(tgt[B][1])
            best = None
            src = [(ln, list(tgt[ln][1])) for ln in launches] + [(k, v[0]) for k, v in sorted(cells.items())]
            nocell = []
            for ln, fr in src:
                pts = route(W_, H_, cores, fr, to, a.grid, a.halo)
                if pts is None:
                    if ln.startswith("cell "):                  # a seat proxy inside a hard core (+halo): no launch, leg unresolved
                        nocell.append(f"{ln} seat {fr} has no route (inside a hard core)")
                        continue
                    bad.append(f"{tn}.{B}: no route from {ln}")
                    continue
                L = WP.chain_length(pts)
                if best is None or L > best[1]:
                    best = (ln, L, pts, fr)
            if nocell:
                tr["unresolved"].append(dict(bus=B, why=nocell))
                continue
            if best is None:
                continue
            ln, L, pts, fr = best
            n = WP.stages_needed(L, cal)
            if n == WP.LOGIC:
                bad.append(f"{tn}.{B}: LOGIC-bound leg")
                continue
            info = dict(bus=B, bits=w, launches=launches + sorted(cells), cell_sites={k: v[1] for k, v in cells.items()}, chain_launch=ln, route_um=round(L, 1), manhattan_um=round(abs(fr[0] - to[0]) + abs(fr[1] - to[1]), 1),
                        stations=n, lanes=cut, route=pts)
            tr["rows"].append(info)
            if n == 0:
                continue
            seeds = WP.seed_sites(pts, n)
            row = dict(bits=w, capture=f"face bus {B}", conn=f"bus:{B}", from_um=fr, launch=(ln if ln.startswith("cell ") else f"bus {ln}"),
                       note=(f"KV-LANDREACH cutroute_stage (FABLE-KV-PV-CLKRST Row A PVCUT-FWD-STAGE): cut-route forward leg "
                             f"{'+'.join(launches + sorted(cells))} -> {B}, routed {L:.0f} um round the hard cores; wire_pipe count {n} "
                             f"(budget {WP.budget_ps(cal):.0f} ps, {WP.k_ps_per_um(cal):.2f} ps/um x detour {cal.get('detour')}); seeds at equal arc "
                             f"length (TOOL-STAGEBAL may move them); +{n} cycle(s) on {','.join(cut)} (OWNER pre-approved)"),
                       regs_um=seeds, to_um=to)
            ops.append(dict(op="add", path=ptr("partition_types", tn, "internal_stations", "-"), value=row))
            T.setdefault("internal_stations", []).append(row)
            for lid in cut:
                side_add["fwd"][lid] = max(side_add["fwd"].get(lid, 0), n)
        if a.rcv_legs:
            import rowb_measure as RB          # noqa: E402  (same tools dir)
            rd = RB.netlist(txt)
            cbox = {("u_" + h["inst"]): [h["origin_um"][0], h["origin_um"][1], h["origin_um"][0] + h["outline_um"][0],
                                        h["origin_um"][1] + h["outline_um"][1]] for h in T.get("hard_cores") or []}
            for b in T.get("buses", []):
                ib = b["name"]
                if b.get("dir") != "in" or not ib.endswith("_p") or ib not in tgt:
                    continue
                lanes = sorted({lid for pn in used[tn] for lid in lane_in.get((pn, ib), [])})
                cut = [lid for lid in lanes if "cut route" in str(raw["lanes"][lidx[lid]].get("note", ""))]
                if not cut:
                    continue
                if f"bus:{ib}" in have:
                    tr["skipped"].append(dict(bus=ib, why="internal_stations row exists (rcv)"))
                    continue
                sk = RB.sinks_of(rd, f"{ib}_q", set(cbox), tgt)
                if not sk:
                    tr["unresolved"].append(dict(bus=ib, why="rcv: no reader resolved"))
                    continue
                fr = list(tgt[ib][1])
                worst = None
                for (kind, nm), rg in sorted(sk.items()):
                    if kind == "core":
                        pts, to = core_route(W_, H_, cores, fr, cbox[nm], a.grid, a.halo)
                    else:
                        to = list(tgt[nm][1])
                        pts = route(W_, H_, cores, fr, to, a.grid, a.halo)
                    if pts is None:
                        bad.append(f"{tn}.{ib}: rcv no route to {kind}:{nm}")
                        continue
                    L = WP.chain_length(pts)
                    need = max(0, WP.stages_needed(L, cal) - rg)
                    if worst is None or (need, L) > (worst[0], worst[1]):
                        worst = (need, L, pts, to, f"{kind}:{nm}", rg)
                if worst is None:
                    continue
                n, L, pts, to, snk, rg = worst
                mw = re.search(r"ot_dp_st\s*#\(\s*\.W\((\d+)\)\s*\)\s*u_bin_" + re.escape(ib) + r"\s*\(", txt)
                live = int(mw.group(1)) if mw else int(b.get("width", 1))      # bound face register width = live bits
                tr["rows"].append(dict(bus=ib, bits=live, launches=[f"face:{tgt[ib][0]}"], chain_launch=f"face:{tgt[ib][0]}",
                                       route_um=round(L, 1), manhattan_um=round(abs(fr[0] - to[0]) + abs(fr[1] - to[1]), 1), stations=n,
                                       lanes=cut, route=pts, sink=snk, credited_regs=rg, rcv=True))
                if n == 0:
                    continue
                row = dict(bits=live, conn=f"bus:{ib}", from_um=fr, launch=f"face:{tgt[ib][0]}",
                           note=(f"KV-LANDREACH cutroute_stage --rcv-legs (PVCUT-RCV-STAGE): cut-route receiver leg {ib} -> {snk}, routed "
                                 f"{L:.0f} um round the hard cores, {rg} register stage(s) credited on the least-registered reader path; "
                                 f"wire_pipe count -> +{n} station(s) after u_bin; seeds at equal arc length (TOOL-STAGEBAL may move them); "
                                 f"+{n} cycle(s) on {','.join(cut)} (OWNER pre-approved)"),
                           regs_um=WP.seed_sites(pts, n), to_um=to)
                ops.append(dict(op="add", path=ptr("partition_types", tn, "internal_stations", "-"), value=row))
                T.setdefault("internal_stations", []).append(row)
                for lid in cut:
                    side_add["rcv"][lid] = side_add["rcv"].get(lid, 0) + n
        for spec in a.in_leg:
            ib, eb = spec.split(":")
            if ib not in tgt or eb not in tgt:
                continue
            if f"bus:{ib}" in have:
                tr["skipped"].append(dict(bus=ib, why="internal_stations row exists"))
                continue
            lanes = sorted({lid for pn in used[tn] for lid in lane_in.get((pn, ib), [])})
            cut = [lid for lid in lanes if "cut route" in str(raw["lanes"][lidx[lid]].get("note", ""))]
            if not cut:
                tr["unresolved"].append(dict(bus=ib, why="no inbound cut-route lane"))
                continue
            if not re.search(r"\bu_bin_" + re.escape(ib) + r"\b", txt) or not re.search(r"\bassign\s+pb_" + re.escape(eb) + r"\b", txt):
                tr["unresolved"].append(dict(bus=ib, why=f"bound module has no u_bin_{ib} or plan-driven {eb}"))
                continue
            fr, to = list(tgt[ib][1]), list(tgt[eb][1])
            pts = route(W_, H_, cores, fr, to, a.grid, a.halo)
            if pts is None:
                bad.append(f"{tn}.{ib}: no route to {eb}")
                continue
            L = WP.chain_length(pts)
            n = WP.stages_needed(L, cal)
            tr["rows"].append(dict(bus=ib, bits=1, launches=[f"face:{tgt[ib][0]}"], chain_launch=f"face:{tgt[ib][0]}", route_um=round(L, 1),
                                   manhattan_um=round(abs(fr[0] - to[0]) + abs(fr[1] - to[1]), 1), stations=n, lanes=cut, route=pts, end=eb))
            if n == 0:
                continue
            row = dict(bits=int(next((b.get("width", 1) for b in T.get("buses", []) if b["name"] == ib), 1)), conn=f"bus:{ib}",
                       from_um=fr, launch=f"face:{tgt[ib][0]}",
                       note=(f"KV-LANDREACH cutroute_stage --in-leg (FABLE-KV-PV-CLKRST Row E EFAULT-OR-RELAY): cut-route in bus {ib} -> "
                             f"unseated plan-cell chain ending on {eb}, routed {L:.0f} um round the hard cores (in window -> {eb} window); "
                             f"wire_pipe count {n}; seeds at equal arc length (TOOL-STAGEBAL owns the plan-cell seats); +{n} cycle(s) on "
                             f"{','.join(cut)} (OWNER pre-approved)"),
                       regs_um=WP.seed_sites(pts, n), to_um=to)
            ops.append(dict(op="add", path=ptr("partition_types", tn, "internal_stations", "-"), value=row))
            T.setdefault("internal_stations", []).append(row)
            for lid in cut:
                side_add["inleg"][lid] = max(side_add["inleg"].get(lid, 0), n)
    add_fixed = {}
    for side in side_add.values():
        for lid, n in side.items():
            add_fixed[lid] = add_fixed.get(lid, 0) + n
    for lid, n in sorted(add_fixed.items()):
        i = lidx[lid]
        f0 = int(new["lanes"][i].get("fixed_cycles", 0))
        ops.append(dict(op="replace" if "fixed_cycles" in new["lanes"][i] else "add", path=ptr("lanes", i, "fixed_cycles"), value=f0 + n))
        new["lanes"][i]["fixed_cycles"] = f0 + n
    P1 = S.Plan(copy.deepcopy(new))
    lat = new.setdefault("latency", {}).setdefault("lanes", {})
    rep["lanes"] = {}
    for lid in sorted(add_fixed):
        d0, d1 = P.lane_latency(lid), P1.lane_latency(lid)
        row = dict(lat.get(lid) or {}, **{k: d1[k] for k in ("cycles", "natural", "fixed", "stations", "boundary", "faces", "pad") if k in d1})
        ops.append(dict(op="replace" if lid in lat else "add", path=ptr("latency", "lanes", lid), value=row))
        rep["lanes"][lid] = dict(before=d0["cycles"], after=d1["cycles"])
        lat[lid] = row
    moved = [lid for lid in P.lanes if lid not in add_fixed and P.lane_latency(lid) != P1.lane_latency(lid)]
    if moved:
        bad.append(f"{len(moved)} untouched lanes change latency: {moved[:5]}")
    rep.update(n_ops=len(ops), refused=bad)
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"ops_{a.tag}.json").write_text(json.dumps(ops, indent=1) + "\n")
    (out / f"rep_{a.tag}.json").write_text(json.dumps(rep, indent=1) + "\n")
    nrows = sum(1 for t in rep["types"].values() for r in t["rows"] if r["stations"])
    print(f"cutroute_stage {a.tag}: {len(rep['types'])} types, {nrows} rows, {len(add_fixed)} lanes, {len(ops)} ops, refused {len(bad)}")
    for tn, t in rep["types"].items():
        for r in t["rows"]:
            print(f"  {tn:28s} {r['bus'][:44]:44s} W{r['bits']:<5d} route {r['route_um']:7.1f} manh {r['manhattan_um']:7.1f} +{r['stations']} {r['lanes']} from {r['launches']}")
        for u in t["unresolved"]:
            print(f"  {tn:28s} UNRESOLVED {json.dumps(u)[:220]}")
        for s in t["skipped"]:
            print(f"  {tn:28s} skip {s}")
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
