"""reset_reseat.py -- placed reset-tree re-seat from an async reach census (HEAD-RSTREC-R1 11-29, class C-RST-RELAY-REACH).

Why: a recovery (Path Group: asynchronous) check is a one-cycle hop from a reset-tree register to an async pin.  On the HEAD
LEP types the hops that fail it are not inside the plan reset tree (reset_tree.py relays) but inside the RTL fan / relay
trees (ot_rst_fan u_lfan / u_rfan, ot_rst_relay_tree3m u_ltree / u_rstr): their registers are left to GPL or carry stale
plan relay_sites, and tap_reset_split.tcl then copies their children onto every sink tap at the sinks' centroid, so ONE
uncopied register drives copies spread over the die (W13s probes: hd_lep0N_w u_rg1.u_lfan leaf[10] -> u_ltree root copies,
-245.84 ps; hd_lep0N u_rstr group[32] at its plan seat (868, 760) -> local[707] copy on clk_t109, -255.99 ps, the group's
own sinks centred 390 um away).  PRE RSTREACH / reset_reach.py see neither: they model the raw reset -> FSTART hop only.

What:
  report CENSUS.tsv [--reach UM]          report-only: async legs over reach, grouped by the driving register (no plan read)
  solve PLAN TYPE CENSUS.tsv --out F      seats (ONE probe = one placement frame):
      seat set   every ORIGINAL (not a tap copy) tree register (--tree-re, not --deny-re) in a leg over reach (via or direct),
                 plus (--with-neighbours) its tree neighbours, plus the driver of every tap copy that will follow a moved
                 register (closure);
      copies     a tap copy is NOT fixed: tap_reset_split.tcl re-places it at the centroid of its sinks, so in the model
                 every copy follows its sinks (nested copies too) before every seat update;
      seat       minimax-Manhattan point (rotated-bbox centre) of {async sinks} U {other loads, census .loads} U {driver},
                 Gauss-Seidel until no seat moves more than 0.5 um (not converged -> warning in the fragment); a seat in a
                 macro (+margin, census .macros) moves to the best point outside it, never outside the die;
      no-regress a seat whose register was already within reach and whose largest hop did not shrink is dropped (and the
                 solve repeated without it): fewer FIRM seats, nothing made worse;
      metric     reset_reach.hop_um (the one reach metric); leg statistics before / after over every census leg, copies at
                 their followed positions.  --eval CENSUS re-evaluates the same seats (by key) in another probe's frame.
      Writes a row fragment {type, relay_sites, clock, replaced, provenance, per-register before / after}.
  apply PLAN FRAG [FRAG ...] --out NEW    relay_sites.update + clock keys; refuses when a seat the fragment replaced has
                                          changed in PLAN since the solve, or a key matches the deny list.

The census is async_reach_census.tcl on a placed / CTS odb of a probe of the SAME type.  Physical only: no RTL, net, cycle or
reset depth change (relay_sites are FIRM seats of existing flops, kit_istations RELAY_TCL; face_flops ff_put_near legalises).
"""
import argparse
import collections
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reset_reach import hop_um  # noqa: E402  the one reach metric (Manhattan, um)

TREE_RE = r"(^|\.)(u_lfan|u_ltree|u_rstr|u_rfan)\.(.*\.)?(root_r|group_r|local_r|leaf_r|n[0-9]_r)$"
DENY_RE = r"(^|\.)(u_cland_|u_rst_in|u_run_in|rst_rl_|u_rrl_)"
COPY = "_rtap_"
MACRO_MARGIN_UM = 5.0


def key_of(cell):
    """Yosys flop name -> plan relay_sites key: drop the escapes and the $_DFF... cell suffix (kit_istations RELAY_TCL).
    A tap copy (..$_DFF_PN0__rtap_clk_t52) maps to its original's key: copies are never seated (COPY test on the raw name)."""
    return re.sub(r"\$_[A-Za-z0-9_]*$", "", cell.replace("\\", ""))


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:12] if Path(p).exists() else None


def read_census(path):
    with open(path) as fh:
        return [r for r in csv.DictReader(fh, delimiter="\t") if r.get("direct_um") not in (None, "", "-")]


def read_loads(path):
    """{src: [(load, kind, (x, y))]} from CENSUS.loads (every load of a reset register through buffers); None if absent"""
    q = Path(str(path) + ".loads")
    if not q.exists():
        return None
    out = collections.defaultdict(list)
    with open(q) as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            out[r["src"]].append((r["load"], r["kind"], (float(r["x"]), float(r["y"]))))
    return dict(out)


def read_macros(path):
    """(macro boxes, die box) from CENSUS.macros; ([], None) if absent"""
    q = Path(str(path) + ".macros")
    boxes, die = [], None
    if q.exists():
        with open(q) as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                b = tuple(float(r[k]) for k in ("x0", "y0", "x1", "y1"))
                if r["inst"] == "DIE":
                    die = b
                else:
                    boxes.append(b)
    return boxes, die


def minimax(pts):
    """the point minimising the largest Manhattan distance to pts, and that distance"""
    u = [x + y for x, y in pts]
    v = [x - y for x, y in pts]
    cu, cv = (max(u) + min(u)) / 2.0, (max(v) + min(v)) / 2.0
    return ((cu + cv) / 2.0, (cu - cv) / 2.0), max(max(u) - min(u), max(v) - min(v)) / 2.0


def centroid(pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def _in(b, x, y, m):
    return b[0] - m < x < b[2] + m and b[1] - m < y < b[3] + m


def out_of_macros(xy, pts, boxes, die, margin=MACRO_MARGIN_UM):
    """xy if it is in no macro (+margin); else the candidate outside every box and inside the die with the smallest max hop to
    pts (edge projections of the hit box, then of the boxes they land in); xy itself if no such candidate exists"""
    x, y = xy
    hit = [b for b in boxes if _in(b, x, y, margin)]
    if not hit:
        return xy
    cands, seen = [], set()
    front = [(x, y)]
    for _ in range(6):
        nxt = []
        for (px, py) in front:
            for b in [b for b in boxes if _in(b, px, py, margin)]:
                for c in ((b[0] - margin, py), (b[2] + margin, py), (px, b[1] - margin), (px, b[3] + margin)):
                    c = (round(c[0], 3), round(c[1], 3))
                    if c in seen:
                        continue
                    seen.add(c)
                    if die and not (die[0] <= c[0] <= die[2] and die[1] <= c[1] <= die[3]):
                        continue
                    (cands if not any(_in(bb, c[0], c[1], margin - 1e-6) for bb in boxes) else nxt).append(c)
        front = nxt
        if not front:
            break
    if not cands:
        return xy
    return min(cands, key=lambda c: (max(hop_um(c, p) for p in pts), hop_um(c, xy)))


def graph(rows, loads=None):
    """pos {cell: (x, y)}, sinks {src: [sink cells]}, driver {sink: src}, fixed {src: [(x, y)]} from one census's rows (async
    pins) and its loads table: a register's non-async loads (sync pins, macro pins, ports) are fixed points of its seat."""
    pos, sinks, driver, fixed = {}, collections.defaultdict(list), {}, collections.defaultdict(list)
    for r in rows:
        s, k = r["src"], r["sink"]
        pos.setdefault(s, (float(r["src_x"]), float(r["src_y"])))
        pos.setdefault(k, (float(r["sink_x"]), float(r["sink_y"])))
        sinks[s].append(k)
        driver.setdefault(k, s)
    for s, L in (loads or {}).items():
        fixed[s] = [xy for _ld, kind, xy in L if kind != "async"]
    return pos, dict(sinks), driver, dict(fixed)


def neighbours(c, pos, sinks, driver, fixed):
    """every point c's seat must reach: its async sinks, its other loads (fixed), its driver"""
    return [pos[k] for k in sinks.get(c, [])] + list(fixed.get(c, [])) + ([pos[driver[c]]] if c in driver else [])


def node_hop(c, pos, sinks, driver, fixed):
    """largest hop touching c (its leg from the driver and its legs to every load)"""
    return max((hop_um(pos[c], p) for p in neighbours(c, pos, sinks, driver, fixed)), default=0.0)


def moving_copies(moved, copies, sinks):
    """the tap copies that follow a moved cell: a copy with a moving sink (transitively, nested copies)"""
    mv, out, grow = set(moved), [], True
    while grow:
        grow = False
        for c in copies:
            if c not in mv and any(k in mv for k in sinks[c]):
                mv.add(c)
                out.append(c)
                grow = True
    return out


def follow(cur, copies, sinks, rounds=4):
    """tap_reset_split model: a (moving) copy sits at the centroid of its async sinks (nested copies: repeat)"""
    for _ in range(rounds):
        for c in copies:
            cur[c] = centroid([cur[k] for k in sinks[c]])


def _solve_once(seat, pos, sinks, driver, fixed, copies, macros, iters):
    boxes, die = macros
    copies = moving_copies(seat, copies, sinks)
    mov = set(copies)
    cur = dict(pos)
    follow(cur, copies, sinks)
    conv = False
    for _ in range(iters):
        moved = 0.0
        for c in sorted(seat):
            follow(cur, copies, sinks, 1)
            pts = neighbours(c, cur, sinks, driver, fixed)
            d = driver.get(c)
            if d in mov and d in driver:                 # a following copy is no anchor (it moves with c): reach its driver
                pts = [cur[driver[d]] if p == cur[d] else p for p in pts]
            xy, _r = minimax(pts)
            xy = out_of_macros(xy, pts, boxes, die)
            moved = max(moved, hop_um(xy, cur[c]))
            cur[c] = xy
        follow(cur, copies, sinks)
        if moved < 0.5:
            conv = True
            break
    return cur, conv


def solve(rows, reach=405.0, tree_re=TREE_RE, deny_re=DENY_RE, macros=((), None), iters=60, loads=None,
          neighbours_too=False):
    """-> (cur positions of every cell after, seat set, report rows, converged)"""
    tre, dre = re.compile(tree_re), re.compile(deny_re)
    pos, sinks, driver, fixed = graph(rows, loads)
    copies = [c for c in sinks if COPY in c]
    ok = lambda c: (COPY not in c and c in sinks and tre.search(key_of(c))  # noqa: E731
                    and not dre.search(key_of(c)))
    bad = set()
    for r in rows:
        if max(float(r["via_um"]), float(r["direct_um"])) > reach:
            bad |= {c for c in (r["src"], r["sink"]) if ok(c)}
    seat = set(bad)
    for c in (list(bad) if neighbours_too else []):
        seat |= {n for n in sinks.get(c, []) + ([driver[c]] if c in driver else []) if ok(n)}

    def close(seat):
        """a copy with a moving sink moves (it follows); its driver must then be seated too"""
        moving = set(seat)
        grow = True
        while grow:
            grow = False
            for c in copies:
                if c not in moving and any(k in moving for k in sinks[c]):
                    moving.add(c)
                    grow = True
                    d = driver.get(c)
                    if d is not None and ok(d) and d not in seat:
                        seat.add(d)
                        moving.add(d)
        return seat

    seat = close(seat)
    before = {c: node_hop(c, dict(pos), sinks, driver, fixed) for c in seat}
    cur, conv = _solve_once(seat, pos, sinks, driver, fixed, copies, macros, iters)
    for _ in range(3):                                   # no-regress: drop seats that were in reach and did not improve
        drop = {c for c in seat if before[c] <= reach and node_hop(c, cur, sinks, driver, fixed) >= before[c] - 0.5}
        if not drop:
            break
        seat = close(seat - drop)
        before.update({c: node_hop(c, dict(pos), sinks, driver, fixed) for c in seat if c not in before})
        cur, conv = _solve_once(seat, pos, sinks, driver, fixed, copies, macros, iters)
    rep = [dict(cell=c, key=key_of(c), old=[round(v, 2) for v in pos[c]], new=[round(v, 2) for v in cur[c]],
                max_hop_before=round(before[c], 1), max_hop_after=round(node_hop(c, cur, sinks, driver, fixed), 1),
                sinks=len(sinks.get(c, [])), other_loads=len(fixed.get(c, [])), driver=driver.get(c))
           for c in sorted(seat)]
    return cur, seat, rep, conv


def leg_stats(rows, cur, reach=405.0):
    """every census leg, direct um, census positions vs cur (copies followed): count over reach and max, before / after"""
    b, a, vb = [], [], 0
    for r in rows:
        s, k = (float(r["src_x"]), float(r["src_y"])), (float(r["sink_x"]), float(r["sink_y"]))
        b.append(hop_um(s, k))
        a.append(hop_um(cur.get(r["src"], s), cur.get(r["sink"], k)))
        vb += float(r["via_um"]) > reach
    return dict(legs=len(rows), over_before=sum(v > reach for v in b), over_after=sum(v > reach for v in a),
                via_over_before=vb, max_before=round(max(b, default=0.0), 1), max_after=round(max(a, default=0.0), 1))


def evaluate(rows, relay_sites, loads=None):
    """the same seats (by key) in another probe's frame, copies followed -> cur positions"""
    pos, sinks, driver, fixed = graph(rows, loads)
    copies = [c for c in sinks if COPY in c]
    cur = dict(pos)
    moved = set()
    for c in pos:
        if COPY not in c and key_of(c) in relay_sites:
            cur[c] = tuple(relay_sites[key_of(c)])
            moved.add(c)
    follow(cur, moving_copies(moved, copies, sinks), sinks)
    return cur


def report(rows, reach=405.0):
    by = collections.defaultdict(list)
    for r in rows:
        if float(r["via_um"]) > reach:
            by[r["src"]].append(r)
    out = []
    for s, L in sorted(by.items(), key=lambda kv: -max(float(r["via_um"]) for r in kv[1])):
        w = max(L, key=lambda r: float(r["via_um"]))
        out.append(dict(src=key_of(s), copy=COPY in s, legs=len(L), max_via_um=float(w["via_um"]),
                        max_direct_um=float(w["direct_um"]), worst_sink=key_of(w["sink"]), nbuf=int(w["nbuf"])))
    return out


def cmd_report(a):
    rows = read_census(a.census)
    rep = report(rows, a.reach)
    n = sum(r["legs"] for r in rep)
    print(f"ASYNC_REACH legs {len(rows)} via_over_{a.reach:g}um {n} sources {len(rep)} (report-only)")
    for r in rep[:a.top]:
        print(f"  {r['max_via_um']:7.1f} via {r['max_direct_um']:7.1f} direct  legs {r['legs']:3d}  {'COPY-OF ' if r['copy'] else ''}"
              f"{r['src']} -> {r['worst_sink']}")
    if a.json:
        Path(a.json).write_text(json.dumps(dict(reach_um=a.reach, sources=rep), indent=1) + "\n")
    return 0


def cmd_solve(a):
    plan = json.loads(Path(a.plan).read_text())
    t = (plan.get("partition_types") or {}).get(a.type)
    if t is None:
        raise SystemExit(f"reset_reseat: type {a.type} not in {a.plan}")
    rows, loads, macros = read_census(a.census), read_loads(a.census), read_macros(a.census)
    if loads is None or macros[1] is None:
        raise SystemExit(f"reset_reseat: {a.census}: needs the .loads and .macros tables of async_reach_census.tcl")
    cur, seat, rep, conv = solve(rows, a.reach, a.tree_re, a.deny_re, macros, a.iters, loads, a.with_neighbours)
    rs = {key_of(c): [round(cur[c][0], 2), round(cur[c][1], 2)] for c in sorted(seat)}
    old = t.get("relay_sites") or {}
    ev = {}
    for e in a.eval or []:
        er = read_census(e)
        ev[str(e)] = dict(census_sha=_sha(e), legs_direct=leg_stats(er, evaluate(er, rs, read_loads(e)), a.reach))
    frag = dict(schema="reset_reseat.v2", type=a.type, reach_um=a.reach, relay_sites=rs, clock=dict(a.clock or []),
                replaced={k: old[k] for k in rs if k in old},
                provenance=dict(tool="tools/die_plan/reset_reseat.py", plan=str(a.plan), plan_sha=_sha(a.plan),
                                census=str(a.census), census_sha=_sha(a.census), loads_rows=sum(len(v) for v in loads.values()),
                                macros=len(macros[0]), with_neighbours=a.with_neighbours, tree_re=a.tree_re,
                                deny_re=a.deny_re, iters=a.iters, converged=conv),
                worst_before=max((r["max_hop_before"] for r in rep), default=0.0),
                worst_after=max((r["max_hop_after"] for r in rep), default=0.0),
                legs_direct=leg_stats(rows, cur, a.reach), eval=ev, registers=rep)
    Path(a.out).write_text(json.dumps(frag, indent=1) + "\n")
    print(f"RESET_RESEAT {a.type}: {len(rs)} seats ({len(frag['replaced'])} replace plan seats), register max hop "
          f"{frag['worst_before']:.1f} -> {frag['worst_after']:.1f} um (reach {a.reach:g}); all legs {frag['legs_direct']}"
          f"{'' if conv else ' NOT CONVERGED'} -> {a.out}")
    for e, v in ev.items():
        print(f"  eval {e}: {v['legs_direct']}")
    return 0


def apply_frag(plan, frag, deny_re=DENY_RE):
    t = plan["partition_types"][frag["type"]]
    rs = t.setdefault("relay_sites", {})
    for k, v in (frag.get("replaced") or {}).items():
        if rs.get(k) != v:
            raise SystemExit(f"reset_reseat apply: {frag['type']} relay_sites[{k}] is {rs.get(k)} in the plan, the fragment was "
                             f"solved against {v}: re-solve on this plan")
    stale_new = [k for k in frag["relay_sites"] if k in rs and k not in (frag.get("replaced") or {})]
    if stale_new:
        raise SystemExit(f"reset_reseat apply: {frag['type']}: {len(stale_new)} seat(s) now exist in the plan that the fragment did "
                         f"not see ({stale_new[:3]}): re-solve on this plan")
    bad = [k for k in frag["relay_sites"] if re.search(deny_re, k)]
    if bad:
        raise SystemExit(f"reset_reseat apply: denied keys {bad[:3]}")
    rs.update(frag["relay_sites"])
    for k, v in (frag.get("clock") or {}).items():
        t.setdefault("clock", {})[k] = v
    return plan


def cmd_apply(a):
    plan = json.loads(Path(a.plan).read_text())
    for f in a.frag:
        apply_frag(plan, json.loads(Path(f).read_text()))
    Path(a.out).write_text(json.dumps(plan, indent=1) + "\n")
    print(f"RESET_RESEAT apply {len(a.frag)} fragment(s) -> {a.out}")
    return 0


def _kv(s):
    k, _, v = s.partition("=")
    return k, json.loads(v)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("report")
    r.add_argument("census")
    r.add_argument("--reach", type=float, default=405.0)
    r.add_argument("--top", type=int, default=30)
    r.add_argument("--json")
    s = sub.add_parser("solve")
    s.add_argument("plan")
    s.add_argument("type")
    s.add_argument("census")
    s.add_argument("--out", required=True)
    s.add_argument("--reach", type=float, default=405.0)
    s.add_argument("--tree-re", default=TREE_RE)
    s.add_argument("--deny-re", default=DENY_RE)
    s.add_argument("--iters", type=int, default=60)
    s.add_argument("--with-neighbours", action="store_true", help="also seat the tree neighbours of over-reach registers")
    s.add_argument("--eval", action="append", help="another probe's census: report the same seats in its frame")
    s.add_argument("--clock", type=_kv, action="append", help="KEY=JSON clock key the fragment also sets")
    p = sub.add_parser("apply")
    p.add_argument("plan")
    p.add_argument("frag", nargs="+")
    p.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    return dict(report=cmd_report, solve=cmd_solve, apply=cmd_apply)[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
