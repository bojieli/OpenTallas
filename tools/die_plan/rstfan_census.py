#!/usr/bin/env python3
"""C-RSTFAN-COPY-UNSEATED (HEAD-EAST-R5 11-29): report-only census of the RING-RSTFAN-1 same-cycle reset copies.

clock_landings._ring_reset_fan (RING-RSTFAN-1) gives the far loads of a ring reset relay u_cland_rst_<bus> a kept copy
u_cland_rfan_<bus>_<k> with the SAME D.  The copy gets a receipt site only: no plan relay_sites row and no landing_place
group seats it, so GPL puts it anywhere between its D relay and its loads.  One copy can also be asked to cover a D relay
and loads that no single site reaches within the reset hop cap (300 um).  Measured on HEAD W13s hd_lep0N_w: D u_rrl_271
(851, 1127.4) on the E edge, loads u_cland_fstart_coll_o1 (W face, y ~1150) and u_cland_fstart_coll_o2 (W face, y ~449);
the copy landed at (26, 1148): D leg ~844 um, load leg ~720 um, TT -116.96 / -56.21 ps (the type's two worst endpoints).
The plan census (rst_reach_construct census / derived_drop.rstreach_type) is plan-only and does not see the copy.

This census reads the BOUND type RTL (the copies and the reset-tree 'depth D @ (x, y)' comments) and the plan type and
reports, per copy:
  seat      the plan relay_sites['<copy>/q'] site, or None (UNSEATED: no tool places it)
  d_site    the plan site of its D relay; loads + their plan sites (clock_landings.ring_reset_load_xy, aliases followed)
  bound_um  the smallest possible worst leg of ONE copy at ANY site = half the largest L1 distance among {D} + loads
  best_site_um  a site that attains bound_um (unchecked against macros / rows: a seat candidate, not a seat)
  legs      with a seat: D leg and worst load leg from the seat
  status    PASS     seated and both legs <= reach
            FAIL     bound_um > reach (no single copy can close: split the loads onto same-depth local resets, e.g.
                     fstart_reset_leaves.py plan -> clock.landing_local_resets), or seated with a leg over reach
            UNKNOWN  unseated (no false green: an unplaced copy is never a PASS), or a load / D site the census cannot
                     resolve
Report-only: exit 0 whatever the findings (owner 10-31 fewer rules: no new blocking gate); --json writes the report.

    rstfan_census.py PLAN RTL_DIR [--types a,b] [--reach UM] [--json OUT]

RTL_DIR holds the bound wrappers (wave prep 'published/'); a type's file is the one that defines its plan 'module'.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

COPY = re.compile(r"ot_dp_rrelay\s+(u_cland_rfan_\w+)\s*\(\s*\.clk\(\s*\w+\s*\)\s*,\s*\.d\(\s*(\w+)\s*\)\s*,\s*"
                  r"\.q\(\s*(\w+)\s*\)\s*\)\s*;[^\n]*RING-RSTFAN-1")
INST = re.compile(r"\s*(?:\(\*[^*]*\*\)\s*)?\w+\s*(?:#\s*\((?:[^()]|\([^()]*\))*\))?\s+(\w+)\s*\(")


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
    return [round((u + v) / 2.0, 3), round((u - v) / 2.0, 3)]


def _statements(text):
    for m in re.finditer(r"[^;]*;", text):
        yield m.group(0)


def copy_loads(text, net):
    """[(inst, stmt)] that take net (or a plain 'assign a = net;' alias of it, followed) on rst_n / rst_raw_n;
    -> (loads, unknown) where unknown counts statements that read the net some other way"""
    nets, loads, unknown, seen = [net], [], 0, set()
    while nets:
        n = nets.pop()
        if n in seen:
            continue
        seen.add(n)
        ref = re.compile(r"\b" + re.escape(n) + r"\b")
        for s in _statements(text):
            if not ref.search(s):
                continue
            code = re.sub(r"^(?:\s*//[^\n]*\n)*", "", s)
            if re.fullmatch(r"\s*wire\s+[\w\s,]*;", code):
                continue
            a = re.fullmatch(r"\s*assign\s+(\w+)\s*=\s*" + re.escape(n) + r"\s*;", code)
            if a:
                nets.append(a.group(1))
                continue
            if re.search(r"\.q\(\s*" + re.escape(n) + r"\s*\)", code) or \
                    re.fullmatch(r"\s*assign\s+" + re.escape(n) + r"\s*=\s*\w+\s*;", code):
                continue   # the driver (the copy itself, or the alias assign that drives n)
            h = INST.match(code)
            pins = re.findall(r"\.(\w+)\(\s*" + re.escape(n) + r"\s*\)", code)
            if h and pins and set(pins) <= {"rst_n", "rst_raw_n"} and len(pins) == len(ref.findall(code)):
                loads.append((h.group(1), code))
            else:
                unknown += 1
    return loads, unknown


def census_type(t, text, reach):
    import clock_landings as CL
    sites = CL.bound_relay_sites(text)
    seats = t.get("relay_sites") or {}
    rows = []
    for m in COPY.finditer(text):
        inst, d, q = m.group(1), m.group(2), m.group(3)
        loads, unknown = copy_loads(text, q)
        lsites, unresolved = [], []
        for li, code in loads:
            xy = CL.ring_reset_load_xy(t, li, code)
            (lsites.append((li, [round(xy[0], 3), round(xy[1], 3)])) if xy is not None else unresolved.append(li))
        d_site = list(sites[d][1]) if d in sites else None
        pts = ([d_site] if d_site else []) + [xy for _li, xy in lsites]
        bound = round(one_site_bound(pts), 1) if d_site and lsites else None
        seat = seats.get(inst + "/q")
        row = dict(instance=inst, d=d, d_depth=sites[d][0] if d in sites else None, d_site=d_site,
                   loads=[dict(inst=li, xy_um=xy) for li, xy in lsites], unresolved_loads=unresolved,
                   unknown_reads=unknown, seat=seat, bound_um=bound, reach_um=reach,
                   best_site_um=one_site_centre(pts) if bound is not None else None)
        if seat is not None and d_site and lsites:
            row["d_leg_um"] = round(_l1(seat, d_site), 1)
            row["load_leg_um"] = round(max(_l1(seat, xy) for _li, xy in lsites), 1)
        if bound is not None and bound > reach + 1e-6:
            row["status"], row["why"] = "FAIL", f"no single site within {reach:g} um of D and every load (bound {bound} um)"
        elif d_site is None or unresolved or unknown or not lsites:
            row["status"], row["why"] = "UNKNOWN", "D or load site not resolvable from the plan / RTL"
        elif seat is None:
            row["status"], row["why"] = "UNKNOWN", "UNSEATED: no relay_sites row; GPL places the copy"
        elif max(row["d_leg_um"], row["load_leg_um"]) > reach + 1e-6:
            row["status"], row["why"] = "FAIL", "seated with a leg over reach"
        else:
            row["status"], row["why"] = "PASS", ""
        rows.append(row)
    return rows


def module_files(rtl_dir):
    out = {}
    for f in sorted(Path(rtl_dir).glob("*.sv")) + sorted(Path(rtl_dir).glob("*.v")):
        for m in re.finditer(r"^\s*module\s+(\w+)", f.read_text(errors="replace"), re.M):
            out.setdefault(m.group(1), f)
    return out


def census(plan, rtl_dir, types=None, reach=None):
    import clock_landings as CL
    reach = CL.ring_reset_fan_um() if reach is None else float(reach)
    files = module_files(rtl_dir)
    rep = dict(schema="opentallas.rstfan_census.v1", reach_um=reach, types={})
    for tn, t in sorted(plan["partition_types"].items()):
        if types and tn not in types:
            continue
        f = files.get(t.get("module") or "") or files.get(tn + "_part") or files.get(tn)
        if f is None:
            rep["types"][tn] = dict(rtl=None, copies=[], status="UNKNOWN", why="no bound RTL for the type module")
            continue
        rows = census_type(t, f.read_text(errors="replace"), reach)
        st = "FAIL" if any(r["status"] == "FAIL" for r in rows) else \
             "UNKNOWN" if any(r["status"] == "UNKNOWN" for r in rows) else "PASS"
        rep["types"][tn] = dict(rtl=str(f), copies=rows, status=st,
                                n_copies=len(rows), n_unseated=sum(r["seat"] is None for r in rows),
                                n_over_reach=sum(r["status"] == "FAIL" for r in rows))
    tt = rep["types"].values()
    rep["summary"] = dict(types=len(rep["types"]), copies=sum(len(v["copies"]) for v in tt),
                          unseated=sum(v.get("n_unseated", 0) for v in tt),
                          over_reach=sum(v.get("n_over_reach", 0) for v in tt),
                          fail_types=sorted(k for k, v in rep["types"].items() if v["status"] == "FAIL"),
                          unknown_types=sorted(k for k, v in rep["types"].items() if v["status"] == "UNKNOWN"))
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
    rep = census(plan, a.rtl_dir, set(a.types.split(",")) if a.types else None, a.reach)
    for tn, v in rep["types"].items():
        for r in v["copies"]:
            print(f"RSTFAN {r['status']:7s} {tn} {r['instance']} D {r['d']}@{r['d_site']} loads "
                  f"{[l['inst'] for l in r['loads']]} bound {r['bound_um']} seat {r['seat']} {r['why']}")
        if v["status"] == "UNKNOWN" and not v["copies"]:
            print(f"RSTFAN UNKNOWN {tn} {v['why']}")
    print("RSTFAN_CENSUS " + json.dumps(rep["summary"], sort_keys=True))
    if a.json:
        Path(a.json).write_text(json.dumps(rep, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
