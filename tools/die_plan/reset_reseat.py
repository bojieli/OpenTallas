"""reset_reseat.py -- placed reset-tree re-seat from an async reach census (HEAD-RSTREC-R1 11-29, class C-RST-RELAY-REACH).

Why: a recovery (Path Group: asynchronous) check is a one-cycle hop from a reset-tree register to an async pin.  On the HEAD
LEP types the hops that fail it are not inside the plan reset tree (reset_tree.py relays) but inside the RTL fan / relay
trees (ot_rst_fan u_lfan / u_rfan, ot_rst_relay_tree3m u_ltree / u_rstr): their registers are left to GPL or carry stale
plan relay_sites, and tap_reset_split.tcl then copies their children onto every sink tap at the sinks' centroid, so ONE
uncopied register drives copies spread over the die (W13s probes: hd_lep0N_w u_rg1.u_lfan leaf[10] -> u_ltree root copies,
-245.84 ps; hd_lep0N u_rstr group[32] at its plan seat (868, 760) -> local[707] copy on clk_t109, -255.99 ps, the group's
own sinks centred 390 um away).  PRE RSTREACH / reset_reach.py see neither: they model the raw reset -> FSTART hop only.

What:
  report CENSUS.tsv [--reach UM]            report-only: async legs over reach, grouped by the driving register (no plan read)
  solve PLAN TYPE CENSUS.tsv [...] --out F  seats: every ORIGINAL (not a tap copy) tree register in an over-reach leg, plus
                                            its tree neighbours, is moved to the minimax-Manhattan point of {its sinks} U
                                            {its driver} (rotated-bbox centre), Gauss-Seidel over the tree until no seat moves
                                            more than 0.5 um; tap copies, consumers and non-tree drivers stay where the probe
                                            put them.  A seat inside a macro (census .macros) is moved to the nearest point
                                            outside it.  Hops use reset_reach.hop_um (the one reach metric).  Writes a row
                                            fragment {type, relay_sites, clock, before/after per register}.
  apply PLAN FRAG [FRAG ...] --out NEW      relay_sites.update + clock keys of each fragment; nothing else changes.

The census is async_reach_census.tcl on a placed / CTS odb of a probe of the SAME type.  Only registers whose name matches
--tree-re are seated; --deny-re keys are never written (other lanes' seats).  Physical only: no RTL, net, cycle or reset
depth change (relay_sites are FIRM seats of existing flops, kit_istations RELAY_TCL).
"""
import argparse
import collections
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reset_reach import hop_um  # noqa: E402  the one reach metric (Manhattan, um)

TREE_RE = r"(^|\.)(u_lfan|u_ltree|u_rstr|u_rfan)\.(.*\.)?(root_r|group_r|local_r|leaf_r|n[0-9]_r)$"
DENY_RE = r"(^|\.)(u_cland_|u_rst_in|u_run_in|rst_rl_|u_rrl_)"
COPY = "_rtap_"


def key_of(cell):
    """Yosys flop name -> plan relay_sites key: drop the escapes and the $_DFF... cell suffix (kit_istations RELAY_TCL)"""
    return re.sub(r"\$_[A-Za-z0-9_]*$", "", cell.replace("\\", ""))


def read_census(paths):
    rows = []
    for p in paths:
        with open(p) as fh:
            rows += [r for r in csv.DictReader(fh, delimiter="\t") if r.get("direct_um") not in (None, "", "-")]
    return rows


def read_loads(paths):
    """{src: [(load, kind, (x, y))]} from CENSUS.loads (every load of a reset register through buffers: async / other /
    macro / port); {} when the census has no loads table (then only the async sinks count)"""
    out = collections.defaultdict(list)
    for p in paths:
        q = Path(str(p) + ".loads")
        if not q.exists():
            continue
        with open(q) as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                out[r["src"]].append((r["load"], r["kind"], (float(r["x"]), float(r["y"]))))
    return dict(out)


def read_macros(paths):
    boxes, die = [], None
    for p in paths:
        q = Path(str(p) + ".macros")
        if not q.exists():
            continue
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


def out_of_macros(xy, pts, boxes, die, margin=2.0):
    """xy if it is in no macro (+margin), else the candidate just outside the hit box with the smallest max hop to pts"""
    x, y = xy
    for _ in range(4):
        hit = next((b for b in boxes if b[0] - margin < x < b[2] + margin and b[1] - margin < y < b[3] + margin), None)
        if hit is None:
            break
        cands = [(hit[0] - margin, y), (hit[2] + margin, y), (x, hit[1] - margin), (x, hit[3] + margin)]
        if die:
            cands = [c for c in cands if die[0] <= c[0] <= die[2] and die[1] <= c[1] <= die[3]] or cands
        x, y = min(cands, key=lambda c: max(hop_um(c, p) for p in pts))
    return (x, y)


def graph(rows, loads=None):
    """pos {cell: (x, y)}, sinks {src: [sink cells]}, driver {sink: src}, fixed {src: [(x, y)]} from census rows (async pins)
    and the loads table: a register's non-async loads (sync pins, macro pins, ports) are fixed points of its seat."""
    pos, sinks, driver, fixed = {}, collections.defaultdict(list), {}, collections.defaultdict(list)
    for r in rows:
        s, k = r["src"], r["sink"]
        pos.setdefault(s, (float(r["src_x"]), float(r["src_y"])))
        pos.setdefault(k, (float(r["sink_x"]), float(r["sink_y"])))
        sinks[s].append(k)
        driver.setdefault(k, s)
    for s, L in (loads or {}).items():
        fixed[s] = [xy for _ld, kind, xy in L if kind != "async"]
    return pos, sinks, driver, fixed


def neighbours(c, pos, sinks, driver, fixed):
    """every point c's seat must reach: its async sinks, its other loads (fixed), its driver"""
    return ([pos[k] for k in sinks.get(c, [])] + list(fixed.get(c, [])) + ([pos[driver[c]]] if c in driver else []))


def node_hop(c, pos, sinks, driver, fixed):
    """largest hop touching c (its leg from the driver and its legs to every load)"""
    return max((hop_um(pos[c], p) for p in neighbours(c, pos, sinks, driver, fixed)), default=0.0)


def solve(rows, reach=405.0, tree_re=TREE_RE, deny_re=DENY_RE, macros=((), None), iters=60, loads=None, neighbours_too=True):
    """-> (seats {cell: (x, y)}, report rows).  Seated: original tree registers in an over-reach leg (via or direct) and the
    original tree registers adjacent to them (so the whole local tree re-balances, not just one end of the leg)."""
    tre, dre = re.compile(tree_re), re.compile(deny_re)
    pos, sinks, driver, fixed = graph(rows, loads)
    # seatable: an original (not a tap copy) tree register, not denied, that drives at least one async pin (a register with
    # no async sink has nothing for this model to balance)
    ok = lambda c: (COPY not in c and c in sinks and tre.search(key_of(c))  # noqa: E731
                    and not dre.search(key_of(c)))
    bad = set()
    for r in rows:
        if max(float(r["via_um"]), float(r["direct_um"])) > reach:
            bad |= {c for c in (r["src"], r["sink"]) if ok(c)}
    seat = set(bad)
    for c in (list(bad) if neighbours_too else []):
        seat |= {n for n in sinks.get(c, []) + ([driver[c]] if c in driver else []) if ok(n) and n in sinks}
    before = {c: node_hop(c, pos, sinks, driver, fixed) for c in seat}
    boxes, die = macros
    cur = dict(pos)
    for _ in range(iters):
        moved = 0.0
        for c in sorted(seat):
            pts = neighbours(c, cur, sinks, driver, fixed)
            if not pts:
                continue
            xy, _r = minimax(pts)
            xy = out_of_macros(xy, pts, boxes, die)
            moved = max(moved, hop_um(xy, cur[c]))
            cur[c] = xy
        if moved < 0.5:
            break
    rep = []
    for c in sorted(seat):
        rep.append(dict(cell=c, key=key_of(c), old=[round(v, 2) for v in pos[c]], new=[round(v, 2) for v in cur[c]],
                        max_hop_before=round(before[c], 1), max_hop_after=round(node_hop(c, cur, sinks, driver, fixed), 1),
                        sinks=len(sinks.get(c, [])), other_loads=len(fixed.get(c, [])), driver=driver.get(c)))
    return {c: cur[c] for c in seat}, rep


def leg_stats(rows, seats, reach=405.0):
    """every census leg (direct, um) before / after the seats: (count over reach, max) each"""
    def at(c, xy):
        return seats.get(c, xy)
    b, a = [], []
    for r in rows:
        s, k = (float(r["src_x"]), float(r["src_y"])), (float(r["sink_x"]), float(r["sink_y"]))
        b.append(hop_um(s, k))
        a.append(hop_um(at(r["src"], s), at(r["sink"], k)))
    return dict(legs=len(rows), over_before=sum(v > reach for v in b), over_after=sum(v > reach for v in a),
                max_before=round(max(b, default=0.0), 1), max_after=round(max(a, default=0.0), 1))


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
    print(f"ASYNC_REACH legs {len(rows)} over_{a.reach:g}um {n} sources {len(rep)} (report-only)")
    for r in rep[:a.top]:
        print(f"  {r['max_via_um']:7.1f} via {r['max_direct_um']:7.1f} direct  legs {r['legs']:3d}  {'COPY ' if r['copy'] else ''}"
              f"{r['src']} -> {r['worst_sink']}")
    if a.json:
        Path(a.json).write_text(json.dumps(dict(reach_um=a.reach, sources=rep), indent=1) + "\n")
    return 0


def cmd_solve(a):
    plan = json.loads(Path(a.plan).read_text())
    t = (plan.get("partition_types") or {}).get(a.type)
    if t is None:
        raise SystemExit(f"reset_reseat: type {a.type} not in {a.plan}")
    rows = read_census(a.census)
    seats, rep = solve(rows, a.reach, a.tree_re, a.deny_re, read_macros(a.census), a.iters, read_loads(a.census),
                       not a.legs_only)
    rs = {key_of(c): [round(x, 2), round(y, 2)] for c, (x, y) in sorted(seats.items())}
    old = t.get("relay_sites") or {}
    frag = dict(schema="reset_reseat.v1", type=a.type, reach_um=a.reach, census=[str(p) for p in a.census],
                relay_sites=rs, clock=dict(a.clock or []), replaced={k: old[k] for k in rs if k in old},
                worst_before=max((r["max_hop_before"] for r in rep), default=0.0),
                worst_after=max((r["max_hop_after"] for r in rep), default=0.0),
                legs_direct=leg_stats(rows, seats, a.reach), registers=rep)
    Path(a.out).write_text(json.dumps(frag, indent=1) + "\n")
    print(f"RESET_RESEAT {a.type}: {len(rs)} seats ({len(frag['replaced'])} replace plan seats), max hop "
          f"{frag['worst_before']:.1f} -> {frag['worst_after']:.1f} um (reach {a.reach:g}); all legs {frag['legs_direct']} -> {a.out}")
    return 0


def apply_frag(plan, frag):
    t = plan["partition_types"][frag["type"]]
    t.setdefault("relay_sites", {}).update(frag["relay_sites"])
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
    r.add_argument("census", nargs="+")
    r.add_argument("--reach", type=float, default=405.0)
    r.add_argument("--top", type=int, default=30)
    r.add_argument("--json")
    s = sub.add_parser("solve")
    s.add_argument("plan")
    s.add_argument("type")
    s.add_argument("census", nargs="+")
    s.add_argument("--out", required=True)
    s.add_argument("--reach", type=float, default=405.0)
    s.add_argument("--tree-re", default=TREE_RE)
    s.add_argument("--deny-re", default=DENY_RE)
    s.add_argument("--iters", type=int, default=60)
    s.add_argument("--legs-only", action="store_true", help="seat only the registers of over-reach legs, not their tree neighbours")
    s.add_argument("--clock", type=_kv, action="append", help="KEY=JSON clock key the fragment also sets")
    p = sub.add_parser("apply")
    p.add_argument("plan")
    p.add_argument("frag", nargs="+")
    p.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    return dict(report=cmd_report, solve=cmd_solve, apply=cmd_apply)[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
