#!/usr/bin/env python3
"""firm_src_seat.py (P-PLAN-RELAY-SOURCE-MISATTRIB, QC-R3-SUL1ST 11-29): re-seat per-bit FIRM station chains of an out bus
from the bit's TRUE driver cone (netlist), not from a bus note.

Measured cause (slw_su_c__cl19bb38ef, REVIEW-NOW-QC 1129003813, 4_1_cts.odb backward cone trace): the per-bit FIRM sites
relay_sites[u_ist_<bus>_<k>.q[b]] of x_ctl_o / x_su_l0_o / x_su_l0_p1_o / x_su_l1_p1_o were seated (FABLE-FIX-QC-SLE-R3
11-21 hand row) on routes from the source the bus note names ("su8 bits up the pg|su8 gap"); 858 station-0 sites sit
> 405 um from the cone of the bit they register.  x_ctl_o q[57] (an OR5 status reduction of u_vm8q ofbt / ofc ... in the
south strip) is seated at (316.5, 638) next to su8: post-CTS WNS -219 ps on two 250-um wires.

Rule: for every bit of BUS whose station-0 site is farther than --reach (405 um) from any of its cone sources, the bit's
chain (same station count, 0 added cycles) is re-routed: source point S = the Manhattan minimax centre of the cone sources,
sink = the bus out pin of the bit; the route is the shortest rectilinear core-free path (grid BFS, hard cores + HALO
blocked); station 0 sits at S (it captures the cone), station k >= 1 at arclength L * k / n; each site is projected off the cores (legal_sites
RowAllocator.project, clearance HALO) and kept off the other planned sites.  A bit whose re-seat leaves any hop > reach
is reported, not written.

Cone input: JSON list [{bus, bit, srcs: [[name, x, y], ...], centroid, far}] (cone_src.py: OpenROAD python backward trace
from the station-0 flop D pin through combinational cells to flops / macro pins / input ports of a placed odb).

usage: firm_src_seat.py PLAN --type T --cone CONE.json [--bus B ...] [--reach 405] --ops OUT.json [--out-plan P] [--ledger L]
"""
import argparse
import collections
import copy
import json
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent))
from tools.die_trial.legal_sites import RowAllocator  # noqa: E402

HALO = 4.32
GRID = 5.4
KEY = re.compile(r"^u_ist_(?P<bus>.+)_(?P<k>\d+)\.q\[(?P<b>\d+)\]$")


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def minimax_centre(pts):
    """Manhattan minimax centre: centre of the bounding box in the rotated (u = x + y, v = x - y) frame"""
    p = np.asarray(pts, float)
    u, v = p[:, 0] + p[:, 1], p[:, 0] - p[:, 1]
    uc, vc = (u.min() + u.max()) / 2, (v.min() + v.max()) / 2
    return ((uc + vc) / 2, (uc - vc) / 2)


def core_boxes(t, halo=0.0):
    out = []
    for c in t.get("hard_cores", []) or []:
        (x, y), (w, h) = c["origin_um"], c["outline_um"]
        out.append((x - halo, y - halo, x + w + halo, y + h + halo))
    return out


def route(W, H, boxes, a, b, grid=GRID):
    """shortest rectilinear core-free polyline a -> b on a grid (start / end cells always free); None if unreachable"""
    nx, ny = int(W // grid) + 1, int(H // grid) + 1
    free = np.ones((nx, ny), bool)
    xs, ys = np.arange(nx) * grid, np.arange(ny) * grid
    for (x0, y0, x1, y1) in boxes:
        i0, i1 = np.searchsorted(xs, x0), np.searchsorted(xs, x1, "right")
        j0, j1 = np.searchsorted(ys, y0), np.searchsorted(ys, y1, "right")
        free[i0:i1, j0:j1] = False
    cell = lambda p: (min(nx - 1, max(0, int(round(p[0] / grid)))), min(ny - 1, max(0, int(round(p[1] / grid)))))
    s, e = cell(a), cell(b)
    free[s] = free[e] = True
    prev = {s: None}
    dq = collections.deque([s])
    while dq:
        c = dq.popleft()
        if c == e:
            break
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (c[0] + d[0], c[1] + d[1])
            if 0 <= n[0] < nx and 0 <= n[1] < ny and free[n] and n not in prev:
                prev[n] = c
                dq.append(n)
    if e not in prev:
        return None
    path, c = [], e
    while c is not None:
        path.append((c[0] * grid, c[1] * grid))
        c = prev[c]
    path = [tuple(a)] + path[::-1][1:-1] + [tuple(b)]
    # drop collinear points
    out = [path[0]]
    for p, q in zip(path[1:], path[2:] + [None]):
        if q is not None and ((out[-1][0] == p[0] == q[0]) or (out[-1][1] == p[1] == q[1])):
            continue
        out.append(p)
    return out


def point_at(poly, d):
    for p, q in zip(poly, poly[1:]):
        L = man(p, q)
        if d <= L or q is poly[-1]:
            f = 0.0 if L == 0 else min(1.0, d / L)
            return (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
        d -= L
    return poly[-1]


def plength(poly):
    return sum(man(p, q) for p, q in zip(poly, poly[1:]))


def bus_pins(P, tn, bus):
    import street_lanes as SL
    return SL.pins_by_bus(P, tn).get(bus, {})


def reseat(t, pins, cone, buses, reach, src_reach=None, stations=None):
    """-> (new relay_sites, ledger rows); t is not modified.  stations: {bus: N} re-seats EVERY bit of bus with N stations
    (N > the planned count adds stations: new keys u_ist_<bus>_<k>.q[b]; the caller updates regs_um and latency)"""
    W, H = t["outline_um"]
    rs = copy.deepcopy(t.get("relay_sites") or {})
    chains = collections.defaultdict(dict)
    for k, v in rs.items():
        m = KEY.match(k)
        if m and m["bus"] in buses:
            chains[(m["bus"], int(m["b"]))][int(m["k"])] = k
    src = {(r["bus"], int(r["bit"])): [(s[1], s[2]) for s in r.get("srcs") or []] for r in cone}
    hard = core_boxes(t, HALO)
    # sites: off every core + HALO, one flop per site, never on another planned relay / station site
    alloc = RowAllocator((0, 0, W, H), blocked=hard, origin=(HALO, HALO))
    for v in rs.values():
        if isinstance(v, (list, tuple)) and len(v) == 2 and all(isinstance(z, (int, float)) for z in v):
            alloc.reserve_rectangle((v[0] - 0.54, v[1] - 0.135, v[0] + 0.54, v[1] + 0.135))

    def seat(p):
        q = alloc.project(p, 0.5)
        return tuple(alloc.allocate(q, 1, max_radius_um=60.0)[0][0])
    rows = []
    for (bus, b), ks in sorted(chains.items()):
        srcs = src.get((bus, b))
        n = max(ks) + 1
        if not srcs or sorted(ks) != list(range(n)) or b not in pins:
            continue
        site0 = rs[ks[0]]
        far0 = max(man(site0, s) for s in srcs)
        want = (stations or {}).get(bus, n)
        if far0 <= reach and want == n:
            continue
        if want != n:
            ks = {k: f"u_ist_{bus}_{k}.q[{b}]" for k in range(want)}
            n = want
        S = minimax_centre(srcs)
        S = alloc.project(S, 0.5)
        pin = tuple(pins[b][:2])
        poly = route(W, H, hard, S, pin)
        row = dict(bus=bus, bit=b, stations=n, old_site0=site0, old_far_src_um=round(far0, 1), src_centre=[round(float(S[0]), 2), round(float(S[1]), 2)], src_radius_um=round(float(max(man(S, s) for s in srcs)), 1))
        if poly is None:
            rows.append(dict(row, result="NO-ROUTE"))
            continue
        L = plength(poly)
        # station 0 captures the cone: at its minimax centre; stations 1..n-1 at equal arclength on the rest of the route
        new = [S]
        for k in range(1, n):
            new.append(alloc.project(point_at(poly, L * k / n), 0.5))
        hops = [max(man(new[0], s) for s in srcs)] + [man(p, q) for p, q in zip(new, new[1:])] + [man(new[-1], pin)]
        row.update(route_um=round(float(L), 1), new_site0=[round(float(new[0][0]), 3), round(float(new[0][1]), 3)], worst_hop_um=round(float(max(hops)), 1))
        sr = reach if src_reach is None else src_reach
        if hops[0] > sr or max(hops[1:]) > reach:
            rows.append(dict(row, result="KEPT", why=f"re-seat cone hop {hops[0]:.1f} (limit {sr}) / station hop {max(hops[1:]):.1f} (limit {reach})"))
            continue
        new = [seat(p) for p in new]
        hops = [max(man(new[0], s) for s in srcs)] + [man(p, q) for p, q in zip(new, new[1:])] + [man(new[-1], pin)]
        row["worst_hop_um"] = round(float(max(hops)), 1)
        if hops[0] > sr or max(hops[1:]) > reach:
            rows.append(dict(row, result="KEPT", why=f"after legal seating: cone hop {hops[0]:.1f} / station hop {max(hops[1:]):.1f}"))
            continue
        for k in range(n):
            rs[ks[k]] = [round(float(new[k][0]), 3), round(float(new[k][1]), 3)]
        rows.append(dict(row, result="RESEATED"))
    return rs, rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--type", required=True)
    ap.add_argument("--cone", required=True)
    ap.add_argument("--bus", action="append", help="buses to re-seat (default: every bus in the cone file)")
    ap.add_argument("--reach", type=float, default=405.0, help="station-to-station / last-station-to-pin hop limit")
    ap.add_argument("--src-reach", type=float, help="cone-source -> station 0 limit (default --reach); soft flop sources are "
                    "placed by the tool and move toward their single load, so a cone of soft flag flops may take a margin")
    ap.add_argument("--stations", action="append", default=[], help="BUS=N: re-seat every bit of BUS with N stations "
                    "(adds stations: regs_um re-derived, one eq site per new station; pair with --lat-lane)")
    ap.add_argument("--lat-lane", action="append", default=[], help="LANE=+D: latency.lanes[LANE] cycles / natural / fixed += D "
                    "(the die latency table entry of the bus whose station count changed)")
    ap.add_argument("--ops", required=True)
    ap.add_argument("--out-plan")
    ap.add_argument("--ledger")
    a = ap.parse_args(argv)
    import street_lanes as SL
    raw, P = SL.load(a.plan)
    t = P.types[a.type]
    cone = json.loads(Path(a.cone).read_text())
    buses = set(a.bus or {r["bus"] for r in cone})
    allp = SL.pins_by_bus(P, a.type)
    stn = {k: int(v) for k, v in (x.split("=", 1) for x in a.stations)}
    rows, rs = [], copy.deepcopy(t.get("relay_sites") or {})
    for bus in sorted(buses):
        pins = {int(k): v for k, v in (allp.get(bus) or {}).items()}
        tt = dict(t, relay_sites=rs)
        rs, r = reseat(tt, pins, cone, {bus}, a.reach, a.src_reach, stn)
        rows += r
    ops = []
    ist = copy.deepcopy(t.get("internal_stations") or [])
    for bus, n in stn.items():
        bad = [r for r in rows if r["bus"] == bus and r["result"] != "RESEATED"]
        if bad:
            raise SystemExit(f"--stations {bus}={n}: {len(bad)} bit(s) not re-seated ({bad[0]}); nothing written")
        for k in range(n):
            pts = [v for kk, v in rs.items() if kk.startswith(f"u_ist_{bus}_{k}.q[")]
            c = [round(float(np.mean([p[0] for p in pts])), 3), round(float(np.mean([p[1] for p in pts])), 3)]
            rs.setdefault(f"u_ist_{bus}_{k}.eq", c)          # the station's enable / eq relay at its centroid (new stations)
        for i, e in enumerate(ist):
            if e.get("conn") == f"bus:{bus}":
                old = list(e.get("regs_um") or [])
                e["regs_um"] = [[round(float(np.mean([v[0] for kk, v in rs.items() if kk.startswith(f"u_ist_{bus}_{k}.q[")])), 3),
                                 round(float(np.mean([v[1] for kk, v in rs.items() if kk.startswith(f"u_ist_{bus}_{k}.q[")])), 3)] for k in range(n)]
                e["note"] = (e.get("note") or "") + (f" | P-PLAN-RELAY-SOURCE-MISATTRIB firm_src_seat 11-29: {len(old)} -> {n} stations "
                                                     f"(+{n - len(old)} cycles, count-aligned with the sibling types), per-bit sites from the netlist cone")
                ops.append(dict(op="replace", path=f"/partition_types/{a.type}/internal_stations/{i}", old=t["internal_stations"][i], value=e))
    if rs != (t.get("relay_sites") or {}):
        ops.append(dict(op="replace", path=f"/partition_types/{a.type}/relay_sites", old=t.get("relay_sites"), value=rs))
    for x in a.lat_lane:
        lane, d = x.split("=", 1)
        old = raw["latency"]["lanes"][lane]
        new = dict(old, **{k: old[k] + int(d) for k in ("cycles", "natural", "fixed")})
        ops.append(dict(op="replace", path=f"/latency/lanes/{lane}", old=old, value=new))
        raw["latency"]["lanes"][lane] = new
        for i, ln in enumerate(raw.get("lanes") or []):      # ADV-DEPTH-VS-RTL: lanes[].fixed_cycles == latency.fixed
            if isinstance(ln, dict) and ln.get("id") == lane and ln.get("fixed_cycles") is not None:
                ops.append(dict(op="replace", path=f"/lanes/{i}/fixed_cycles", old=ln["fixed_cycles"], value=ln["fixed_cycles"] + int(d)))
                ln["fixed_cycles"] += int(d)
        print(f"latency {lane} ({old['param']}): cycles {old['cycles']} -> {new['cycles']}")
    Path(a.ops).write_text(json.dumps(dict(schema="plan_ops.v1", tool="firm_src_seat.py", ops=ops)) + "\n")
    if a.out_plan:
        raw["partition_types"][a.type]["relay_sites"] = rs
        raw["partition_types"][a.type]["internal_stations"] = ist
        Path(a.out_plan).write_text(json.dumps(raw) + "\n")
    if a.ledger:
        Path(a.ledger).write_text(json.dumps(rows, indent=1) + "\n")
    c = collections.Counter((r["bus"], r["result"]) for r in rows)
    for k, v in sorted(c.items()):
        print(f"{a.type} {k[0]}: {k[1]} {v}")
    for r in rows[:5]:
        print("   ", r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
