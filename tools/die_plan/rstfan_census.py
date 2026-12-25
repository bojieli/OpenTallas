#!/usr/bin/env python3
"""C-RSTFAN-COPY-UNSEATED (HEAD-EAST-R5 11-29): report-only census of the RING-RSTFAN-1 same-cycle reset copies.

clock_landings._ring_reset_fan (RING-RSTFAN-1) gives the far loads of a ring reset relay u_cland_rst_<bus> a kept copy
u_cland_rfan_<bus>_<k> with the SAME D.  The copy gets a receipt site only: no plan relay_sites row and no landing_place
group seats it, so GPL puts it anywhere between its D relay and its loads.  One copy can also be asked to cover a D relay
and loads that no single site reaches within the reset hop cap (300 um).  Measured on HEAD W13s hd_lep0N_w: D u_rrl_271
(851, 1127.4) on the E edge, loads u_cland_fstart_coll_o1 (W face, y ~1150) and u_cland_fstart_coll_o2 (W face, y ~449);
the copy landed at (26, 1148): D leg ~844 um, load leg ~720 um, TT -116.96 / -56.21 ps (the type's two worst endpoints).
The plan census (rst_reach_construct census / derived_drop.rstreach_type) is plan-only and does not see the copy.

This census reads the BOUND type RTL (module body only; comments stripped) and the plan type and reports, per instance
u_cland_rfan_* (every instance, whatever its form):
  seat      the plan relay_sites['<copy>/q'] (or '<copy>.q') site; None = UNSEATED (no tool places it)
  d_site    the site of its D relay: the plan relay_sites 'u_rrl_N/q' seat when the type's reset.relay_sites_win is not false
            (reset_tree.py: such a seat wins over the tree site), else the reset-tree 'depth D @ (x, y)' comment of the RTL
  loads     the instances that take the copy (or a plain alias chain of it) on rst_n / rst_raw_n, with their plan sites
            (clock_landings.ring_reset_load_xy)
  bound_um  the smallest possible worst leg of ONE copy at ANY site = half the L1 diameter of {D} + resolved loads
  best_site_um  a site that attains bound_um, clamped to the outline (a seat candidate, not checked against macros / rows;
            'best_site_partial' when loads are unresolved)
  legs      with a seat: D leg and worst load leg from the seat
  status    PASS     PLAN-LEVEL only: seated inside the outline, every site resolved, both legs <= reach (not a placement
                     or timing result)
            FAIL     bound_um > reach (no single copy can close: split the loads onto same-depth local resets, e.g.
                     fstart_reset_leaves.py plan -> clock.landing_local_resets), or seated with a leg over reach
            UNKNOWN  unseated, copy form not recognised, malformed / outside seat, a D / load site or a read of the copy
                     net that the census cannot resolve (no false green: none of these is ever a PASS)
Reach: min(clock_landings.LOCAL_RESET_REACH_UM, the plan's reset hop cap (cbc_rules.plan_reset_hop_cap) else
cbc_rules.RESET_HOP_CAP_UM); the OT_RESET_HOP_CAP_UM env never loosens it; --reach overrides (recorded as the source).
Report-only: exit 0 whatever the findings (owner 10-31 fewer rules: no new blocking gate); --json writes the report.

    rstfan_census.py PLAN RTL_DIR [--types a,b] [--reach UM] [--json OUT]

RTL_DIR holds the bound wrappers (wave prep 'published/'); a type's RTL is the 'module <plan module> ... endmodule' body.
"""
import argparse
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

EPS = 1e-6
COPY_INST = re.compile(r"\b(u_cland_rfan_\w+)\s*\(")
TYPE_HEAD = re.compile(r"\s*(?:\(\*[^*]*\*\)\s*)*(\w+)\s*(#\s*\((?:[^()]|\([^()]*\))*\))?\s*(u_cland_rfan_\w+)\s*\(")
INST = re.compile(r"\s*(?:\(\*[^*]*\*\)\s*)*\w+\s*(?:#\s*\((?:[^()]|\([^()]*\))*\))?\s*(\w+)\s*\(")
COPY_TYPES = {"ot_dp_rrelay", "ot_dp_rrelay_nl"}
SEAT_KEY = re.compile(r"(u_[rs]rl_\d+)/q")


def _l1(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def one_site_bound(pts):
    """smallest possible max L1 distance from one point to all pts = half the L1 diameter (L1 balls are the rotated
    squares; in the u = x + y, v = x - y frame the L1 diameter is max(du, dv) and the minimax radius is half of it)"""
    if len(pts) < 2:
        return 0.0
    us = [p[0] + p[1] for p in pts]
    vs = [p[0] - p[1] for p in pts]
    return max(max(us) - min(us), max(vs) - min(vs)) / 2.0


def one_site_centre(pts):
    """a site that attains one_site_bound: the centre of the L1 bounding square in the u = x + y, v = x - y frame"""
    us = [p[0] + p[1] for p in pts]
    vs = [p[0] - p[1] for p in pts]
    u, v = (max(us) + min(us)) / 2.0, (max(vs) + min(vs)) / 2.0
    return [(u + v) / 2.0, (u - v) / 2.0]


def strip_block_comments(text):
    return re.sub(r"/\*.*?\*/", lambda m: " " * len(m.group(0)), text, flags=re.S)


def strip_comments(text):
    """block and line comments blanked, positions kept"""
    text = strip_block_comments(text)
    return re.sub(r"//[^\n]*", lambda m: " " * len(m.group(0)), text)


def module_bodies(text):
    """{module name: [text from 'module' to its 'endmodule']} (block comments stripped first)"""
    t = strip_block_comments(text)
    out = {}
    for m in re.finditer(r"^\s*module\s+(\w+)", t, re.M):
        e = re.search(r"\bendmodule\b", t[m.end():])
        out.setdefault(m.group(1), []).append(t[m.start(): m.end() + (e.end() if e else len(t) - m.end())])
    return out


def _statements(code):
    """[(start, end, stmt)] of the comment-stripped text"""
    return [(m.start(), m.end(), m.group(0)) for m in re.finditer(r"[^;]*;", code)]


def _seat(v):
    """[x, y] of a relay_sites value or None when it is not exactly two finite numbers"""
    if not isinstance(v, (list, tuple)) or len(v) != 2:
        return None
    if any(isinstance(c, bool) or not isinstance(c, (int, float)) or not math.isfinite(c) for c in v):
        return None
    return [float(v[0]), float(v[1])]


def parse_copy(stmt):
    """(type, d, q) of a copy instance statement, or None when its form is not a plain ot_dp_rrelay[_nl] with simple
    .d(net) / .q(net) (any order, any spacing, attributes and #(...) allowed)"""
    h = TYPE_HEAD.match(stmt)
    if h is None or h.group(1) not in COPY_TYPES:
        return None
    ports = dict(re.findall(r"\.(\w+)\s*\(\s*([^()\s]*)\s*\)", stmt))
    if set(re.findall(r"\.(\w+)\s*\(", stmt)) != set(ports):
        return None
    d, q = ports.get("d"), ports.get("q")
    if not d or not q or not re.fullmatch(r"\w+", d) or not re.fullmatch(r"\w+", q):
        return None
    return h.group(1), d, q


def copy_loads(code, net, own):
    """loads of net in the comment-stripped module code: [(inst, stmt)] on rst_n / rst_raw_n, following plain
    'assign a = <net>;' aliases (any depth).  own = (start, end) of the copy's own statement (the only driver skipped
    for the copy net); for an alias the only skipped driver is its own 'assign alias = parent;'.  -> (loads, unknown)"""
    stmts = _statements(code)
    todo, loads, unknown, seen = [(net, None)], [], 0, set()
    while todo:
        n, parent = todo.pop()
        if n in seen:
            continue
        seen.add(n)
        ref = re.compile(r"(?<![\w\\])" + re.escape(n) + r"(?!\w)")
        for s0, s1, s in stmts:
            if not ref.search(s):
                continue
            if parent is None and own is not None and s0 == own[0]:
                continue   # the copy's own statement (by position), nothing else
            if re.fullmatch(r"\s*(?:wire|logic)\s+[\w\s,]*;", s):
                continue
            if parent is not None and re.fullmatch(r"\s*assign\s+" + re.escape(n) + r"\s*=\s*" + re.escape(parent) + r"\s*;", s):
                continue   # this alias's own driver
            a = re.fullmatch(r"\s*assign\s+(\w+)\s*=\s*" + re.escape(n) + r"\s*;", s)
            if a:
                todo.append((a.group(1), n))
                continue
            h = INST.match(s)
            pins = re.findall(r"\.(\w+)\s*\(\s*" + re.escape(n) + r"\s*\)", s)
            if h and pins and set(pins) <= {"rst_n", "rst_raw_n"} and len(pins) == len(ref.findall(s)):
                loads.append((h.group(1), s))
            else:
                unknown += 1
    return loads, unknown


def _d_relay(code, d):
    """instance name of the relay whose .q drives d, or None"""
    for _s0, _s1, s in _statements(code):
        if re.search(r"\.q\s*\(\s*" + re.escape(d) + r"\s*\)", s):
            h = INST.match(s)
            return h.group(1) if h else None
    return None


def _plan_relay_seats(t):
    """{relay instance: [x, y]} of the plan relay_sites rows that win over the reset-tree site (reset_tree.py)"""
    if ((t.get("reset") or {}).get("relay_sites_win", True)) is False:
        return {}
    out = {}
    for k, v in (t.get("relay_sites") or {}).items():
        m = SEAT_KEY.fullmatch(str(k))
        s = _seat(v)
        if m and s is not None:
            out[m.group(1)] = s
    return out


def _inside(t, xy):
    o = t.get("outline_um")
    if not (isinstance(o, (list, tuple)) and len(o) == 2):
        return True
    return -EPS <= xy[0] <= o[0] + EPS and -EPS <= xy[1] <= o[1] + EPS


def _clamp(t, xy):
    o = t.get("outline_um")
    if not (isinstance(o, (list, tuple)) and len(o) == 2):
        return xy
    return [min(max(xy[0], 0.0), float(o[0])), min(max(xy[1], 0.0), float(o[1]))]


def _r(v):
    return None if v is None else round(v, 3)


def census_type(t, body, reach):
    """rows for every u_cland_rfan_* instance of the module body"""
    import clock_landings as CL
    sites = CL.bound_relay_sites(body)          # line comments kept: the reset-tree 'depth D @ (x, y)' notes
    code = strip_comments(body)
    seats = t.get("relay_sites") or {}
    rseats = _plan_relay_seats(t)
    rows, stmts = [], _statements(code)
    done = set()
    for m in COPY_INST.finditer(code):
        inst = m.group(1)
        st = next(((s0, s1, s) for s0, s1, s in stmts if s0 <= m.start() < s1), (m.start(), len(code), code[m.start():]))
        if st[0] in done:
            continue
        done.add(st[0])
        row = dict(instance=inst, reach_um=reach)
        h = TYPE_HEAD.match(st[2])
        p = parse_copy(st[2]) if h is not None and h.group(3) == inst else None
        if p is None:
            row.update(status="UNKNOWN", why="copy form not recognised")
            rows.append(row)
            continue
        _ty, d, q = p
        loads, unknown = copy_loads(code, q, (st[0], st[1]))
        lsites, unresolved = [], []
        for li, s in loads:
            xy = CL.ring_reset_load_xy(t, li, s)
            (lsites.append((li, [float(xy[0]), float(xy[1])])) if xy is not None else unresolved.append(li))
        drel = _d_relay(code, d)
        if drel in rseats:
            d_site, d_src = rseats[drel], "plan relay_sites (relay_sites_win)"
        elif d in sites:
            d_site, d_src = [float(sites[d][1][0]), float(sites[d][1][1])], "rtl reset-tree site"
        else:
            d_site, d_src = None, None
        pts = ([d_site] if d_site else []) + [xy for _li, xy in lsites]
        bound = one_site_bound(pts) if d_site and lsites else None
        raw_seat = seats.get(inst + "/q", seats.get(inst + ".q"))
        seat = _seat(raw_seat) if raw_seat is not None else None
        best = _clamp(t, one_site_centre(pts)) if bound is not None else None
        row.update(d=d, d_relay=drel, d_depth=sites[d][0] if d in sites else None, d_site=d_site, d_site_source=d_src,
                   loads=[dict(inst=li, xy_um=xy) for li, xy in lsites], unresolved_loads=unresolved,
                   unknown_reads=unknown, seat=seat if raw_seat is None or seat is not None else raw_seat,
                   bound_um=_r(bound), best_site_um=[_r(c) for c in best] if best else None,
                   best_site_partial=bool(unresolved or unknown))
        legs = None
        if seat is not None and d_site and lsites:
            legs = (_l1(seat, d_site), max(_l1(seat, xy) for _li, xy in lsites))
            row["d_leg_um"], row["load_leg_um"] = _r(legs[0]), _r(legs[1])
        part = f" ({len(unresolved)} unresolved load(s), {unknown} unknown read(s))" if (unresolved or unknown) else ""
        if bound is not None and bound > reach + EPS:
            row["status"], row["why"] = "FAIL", f"no single site within {reach:g} um of D and every load (bound {bound:.1f} um){part}"
        elif raw_seat is not None and seat is None:
            row["status"], row["why"] = "UNKNOWN", f"malformed seat {raw_seat!r}"
        elif d_site is None or unresolved or unknown or not lsites:
            row["status"], row["why"] = "UNKNOWN", "D or load site not resolvable from the plan / RTL" + part
        elif seat is None:
            row["status"], row["why"] = "UNKNOWN", "UNSEATED: no relay_sites row; GPL places the copy"
        elif not _inside(t, seat):
            row["status"], row["why"] = "UNKNOWN", "seat outside the type outline"
        elif max(legs) > reach + EPS:
            row["status"], row["why"] = "FAIL", "seated with a leg over reach"
        else:
            row["status"], row["why"] = "PASS", "plan-level: seat and plan sites within reach (not a placement result)"
        rows.append(row)
    return rows


def module_index(rtl_dir):
    """{module: [(file, body)]} over RTL_DIR/*.sv|*.v"""
    out = {}
    for f in sorted(Path(rtl_dir).glob("*.sv")) + sorted(Path(rtl_dir).glob("*.v")):
        for name, bodies in module_bodies(f.read_text(errors="replace")).items():
            out.setdefault(name, []).extend((f, b) for b in bodies)
    return out


def plan_reach(plan):
    """(reach um, source): the plan's reset hop cap (never loosened by OT_RESET_HOP_CAP_UM) capped by the local reach"""
    import clock_landings as CL
    import cbc_rules
    pc = cbc_rules.plan_reset_hop_cap(plan)
    cap, src = (float(pc), "plan reset hop cap") if pc is not None else (float(cbc_rules.RESET_HOP_CAP_UM), "cbc_rules.RESET_HOP_CAP_UM")
    if CL.LOCAL_RESET_REACH_UM < cap:
        return float(CL.LOCAL_RESET_REACH_UM), "clock_landings.LOCAL_RESET_REACH_UM"
    return cap, src


def census(plan, rtl_dir, types=None, reach=None):
    if reach is None:
        reach, rsrc = plan_reach(plan)
    else:
        reach, rsrc = float(reach), "--reach"
    idx = module_index(rtl_dir)
    pts_ = plan.get("partition_types") or {}
    rep = dict(schema="opentallas.rstfan_census.v2", reach_um=reach, reach_source=rsrc, scope="plan-level", types={},
               warnings=[f"--types {n}: not a plan type" for n in sorted(set(types or ()) - set(pts_))])
    for tn, t in sorted(pts_.items()):
        if types and tn not in types:
            continue
        mod = t.get("module")
        if mod:
            hits = idx.get(mod) or []
        else:
            hits = idx.get(tn + "_part") or idx.get(tn) or []
        if not hits:
            why = f"module {mod} not in the RTL dir" if mod else "no plan module and no <type>_part / <type> module in the RTL dir"
            rep["types"][tn] = dict(rtl=None, copies=[], status="UNKNOWN", why=why, n_copies=0, n_unseated=0, n_over_reach=0)
            continue
        f, body = hits[0]
        rows = census_type(t, body, reach)
        st = "FAIL" if any(r["status"] == "FAIL" for r in rows) else \
             "UNKNOWN" if any(r["status"] == "UNKNOWN" for r in rows) else "PASS"
        rep["types"][tn] = dict(rtl=str(f), copies=rows, status=st, n_copies=len(rows),
                                n_unseated=sum(r.get("seat") is None for r in rows),
                                n_over_reach=sum(r["status"] == "FAIL" for r in rows))
        if len(hits) > 1:
            rep["types"][tn]["duplicate_modules"] = sorted({str(x) for x, _b in hits})
            rep["warnings"].append(f"{tn}: module {mod or tn} defined {len(hits)} times; first used")
    tt = rep["types"].values()
    rep["summary"] = dict(types=len(rep["types"]), copies=sum(len(v["copies"]) for v in tt),
                          unseated=sum(v.get("n_unseated", 0) for v in tt),
                          over_reach=sum(v.get("n_over_reach", 0) for v in tt),
                          fail_types=sorted(k for k, v in rep["types"].items() if v["status"] == "FAIL"),
                          unknown_types=sorted(k for k, v in rep["types"].items() if v["status"] == "UNKNOWN"),
                          reach_um=reach, reach_source=rsrc)
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("rtl_dir")
    ap.add_argument("--types")
    ap.add_argument("--reach", type=float)
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    plan = json.loads(Path(a.plan).read_text())
    rep = census(plan, a.rtl_dir, set(filter(None, a.types.split(","))) if a.types else None, a.reach)
    for w in rep["warnings"]:
        print("RSTFAN WARN " + w)
    for tn, v in rep["types"].items():
        for r in v["copies"]:
            print(f"RSTFAN {r['status']:7s} {tn} {r['instance']} D {r.get('d')}@{r.get('d_site')} loads "
                  f"{[l['inst'] for l in r.get('loads', [])]} bound {r.get('bound_um')} seat {r.get('seat')} {r['why']}")
        if v["status"] == "UNKNOWN" and not v["copies"]:
            print(f"RSTFAN UNKNOWN {tn} {v['why']}")
    print("RSTFAN_CENSUS " + json.dumps(rep["summary"], sort_keys=True))
    if a.json:
        Path(a.json).write_text(json.dumps(rep, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
