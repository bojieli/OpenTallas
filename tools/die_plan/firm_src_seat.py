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
FACE_KEEP = 27.0      # site bounds: core area (4.32) + the face-register pin-retention band (27 um) on every edge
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


def make_alloc(t, rs):
    """sites inside the core area less the face-register band (FACE_KEEP from every outline edge; review su_c A B1: the
    outline-bounded allocator put 1,132 FIRM sites on the E/W face pin windows), off every core + HALO, one flop per site,
    never on another planned relay / station site"""
    W, H = t["outline_um"]
    alloc = RowAllocator((FACE_KEEP, FACE_KEEP, W - FACE_KEEP, H - FACE_KEEP), blocked=core_boxes(t, HALO) + landing_boxes(t),
                         origin=(HALO, HALO))
    for v in rs.values():
        if isinstance(v, (list, tuple)) and len(v) == 2 and all(isinstance(z, (int, float)) for z in v):
            alloc.reserve_rectangle((v[0] - 0.54, v[1] - 0.135, v[0] + 0.54, v[1] + 0.135))
    # (review su_c r3 A B2) the exact bit-site banks (internal_stations bit_sites_um / face_bit_sites_um, ft_slots
    # bit_sites_um: cell origins) are planned flops too
    for x, y, cw, ch in bank_cells(t):
        alloc.reserve_rectangle((x, y, x + cw, y + ch))
    return alloc


def landing_boxes(t):
    """clock landing-band reserves (clock.landing_contract.bands[*].rect_um): ring flops own that area"""
    out = []
    for bd in (((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {}).values():
        r = bd.get("rect_um") if isinstance(bd, dict) else None
        if r and len(r) == 4:
            out.append(tuple(float(z) for z in r))
    return out


def bank_cells(t):
    out = []
    for e in list(t.get("internal_stations", []) or []) + list(t.get("ft_slots", []) or []):
        cw, ch = e.get("bit_site_cell_um") or (1.404, 0.27)
        for key in ("bit_sites_um", "face_bit_sites_um"):
            for st in e.get(key) or []:
                for p in st:
                    if isinstance(p, (list, tuple)) and len(p) >= 2:
                        out.append((float(p[0]), float(p[1]), float(cw), float(ch)))
    return out


def in_band(t, p):
    W, H = t["outline_um"]
    return not (FACE_KEEP <= p[0] <= W - FACE_KEEP and FACE_KEEP <= p[1] <= H - FACE_KEEP)


def s0_site(alloc, t, srcs, reach):
    """station 0: the legal site with the smallest worst distance to the cone sources.  The minimax centre is tried
    first; if its seated site is beyond reach, every free 2.16 x 1.08 grid point (core area less face band, off cores +
    HALO and landing bands) is scored and the best ones are seated (review su_c r3 A B1: the centre fell in a halo)"""
    S = seat_one(alloc, minimax_centre(srcs))
    far = lambda q: max(man(q, s) for s in srcs)
    if far(S) <= reach:
        return S, True
    W, H = t["outline_um"]
    xs = np.arange(FACE_KEEP, W - FACE_KEEP, 2.16)
    ys = np.arange(FACE_KEEP, H - FACE_KEEP, 1.08)
    gx, gy = np.meshgrid(xs, ys)
    gx, gy = gx.ravel(), gy.ravel()
    sp = np.asarray(srcs, float)
    d = np.max(np.abs(gx[:, None] - sp[None, :, 0]) + np.abs(gy[:, None] - sp[None, :, 1]), axis=1)
    ok = np.ones(len(gx), bool)
    for b in core_boxes(t, HALO) + landing_boxes(t):
        ok &= ~((b[0] <= gx) & (gx <= b[2]) & (b[1] <= gy) & (gy <= b[3]))
    idx = np.argsort(np.where(ok, d, np.inf))[:40]
    best = (far(S), S)
    for i in idx:
        if not ok[i]:
            break
        q = seat_one(alloc, (float(gx[i]), float(gy[i])))
        if far(q) < best[0]:
            best = (far(q), q)
        if best[0] <= reach:
            break
    return best[1], bool(ok.any() and float(np.min(np.where(ok, d, np.inf))) <= reach)


def seat_one(alloc, p):
    q = alloc.project(p, 0.5)
    return tuple(alloc.allocate(q, 1, max_radius_um=60.0)[0][0])


def medoid(pts):
    a = np.asarray(pts, float)
    c = a.mean(axis=0)
    return a[int(np.argmin(np.abs(a - c).sum(axis=1)))]


def reseat(t, pins, cone, buses, reach, src_reach=None, stations=None, fix_band=False, fix_hops=False):
    """-> (new relay_sites, ledger rows); t is not modified.  stations: {bus: N} re-seats EVERY bit of bus with N stations
    (N > the planned count adds stations: new keys u_ist_<bus>_<k>.q[b]; the caller updates regs_um and latency)"""
    W, H = t["outline_um"]
    rs = copy.deepcopy(t.get("relay_sites") or {})
    chains = collections.defaultdict(dict)
    for k, v in rs.items():
        m = KEY.match(k)
        if m and m["bus"] in buses:
            chains[(m["bus"], int(m["b"]))][int(m["k"])] = k
    # a truncated cone (cone_src node cap) is never trusted: those bits are skipped (fail closed)
    src = {(r["bus"], int(r["bit"])): [(s[1], s[2]) for s in r.get("srcs") or []] for r in cone if not r.get("truncated")}
    hard = core_boxes(t, HALO)
    alloc = make_alloc(t, rs)
    seat = lambda p: seat_one(alloc, p)
    rows = []
    for (bus, b), ks in sorted(chains.items()):
        srcs = src.get((bus, b))
        n = max(ks) + 1
        if not srcs or sorted(ks) != list(range(n)) or b not in pins:
            continue
        site0 = rs[ks[0]]
        far0 = max(man(site0, s) for s in srcs)
        want = (stations or {}).get(bus, n)
        olds = [rs[ks[k]] for k in range(n)]
        bad_band = fix_band and any(in_band(t, q) for q in olds[:-1] if q != list(pins[b][:2]))
        bad_hop = fix_hops and max([man(p, q) for p, q in zip(olds, olds[1:])] + [man(olds[-1], pins[b][:2])]) > reach
        if far0 <= reach and want == n and not bad_band and not bad_hop:
            continue
        if want != n:
            ks = {k: f"u_ist_{bus}_{k}.q[{b}]" for k in range(want)}
            n = want
        S, reachable = s0_site(alloc, t, srcs, reach)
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
        new = [new[0]] + new[1:]
        hops = [max(man(new[0], s) for s in srcs)] + [man(p, q) for p, q in zip(new, new[1:])] + [man(new[-1], pin)]
        row.update(route_um=round(float(L), 1), new_site0=[round(float(new[0][0]), 3), round(float(new[0][1]), 3)], worst_hop_um=round(float(max(hops)), 1))
        sr = reach if src_reach is None else src_reach
        if hops[0] > sr or max(hops[1:]) > reach:
            rows.append(dict(row, result="KEPT", why=f"re-seat cone hop {hops[0]:.1f} (limit {sr}) / station hop {max(hops[1:]):.1f} (limit {reach})"))
            continue
        new = [new[0]] + [seat(p) for p in new[1:]]
        hops = [max(man(new[0], s) for s in srcs)] + [man(p, q) for p, q in zip(new, new[1:])] + [man(new[-1], pin)]
        row["worst_hop_um"] = round(float(max(hops)), 1)
        if hops[0] > sr or max(hops[1:]) > reach:
            rows.append(dict(row, result="KEPT", why=f"after legal seating: cone hop {hops[0]:.1f} / station hop {max(hops[1:]):.1f}"))
            continue
        if hops[0] > reach and reachable:
            rows.append(dict(row, result="KEPT", why=f"cone hop {hops[0]:.1f} > {reach} although a legal site within reach exists (seat miss)"))
            continue
        for k in range(n):
            rs[ks[k]] = [round(float(new[k][0]), 3), round(float(new[k][1]), 3)]
        if hops[0] > reach:
            row["waiver"] = (f"CBC-405 cone-hop waiver: {hops[0]:.1f} um from the farthest of {len(srcs)} soft sources; a scan of every "
                             f"free grid site (core area less the {FACE_KEEP:g}-um face band, off cores + halo and landing bands) finds none within {reach}")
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
    ap.add_argument("--fix-band", action="store_true", help="also re-seat any chain of BUS with a non-last station inside the face band")
    ap.add_argument("--fix-hops", action="store_true", help="also re-seat any chain of BUS with a station / pin hop over --reach")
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
        rs, r = reseat(tt, pins, cone, {bus}, a.reach, a.src_reach, stn, a.fix_band, a.fix_hops)
        rows += r
    ops = []
    ist = copy.deepcopy(t.get("internal_stations") or [])
    for bus, n in stn.items():
        bad = [r for r in rows if r["bus"] == bus and r["result"] != "RESEATED"]
        if bad:
            raise SystemExit(f"--stations {bus}={n}: {len(bad)} bit(s) not re-seated ({bad[0]}); nothing written")
    # every bus with a re-seated chain: regs_um[k] = the medoid SITE of station k (never a centroid inside a core), the
    # station's eq relay re-seated legally next to it, the bus note says what changed (review su_c A A2-A4, B A5)
    eqa = make_alloc(t, rs)
    for bus in sorted({r["bus"] for r in rows if r["result"] == "RESEATED"}):
        n = max(int(KEY.match(kk)["k"]) for kk in rs if KEY.match(kk) and KEY.match(kk)["bus"] == bus) + 1
        meds = [medoid([v for kk, v in rs.items() if kk.startswith(f"u_ist_{bus}_{k}.q[")]) for k in range(n)]
        for k in range(n):
            key = f"u_ist_{bus}_{k}.eq"
            if key in rs or bus in stn:
                rs[key] = [round(float(z), 3) for z in seat_one(eqa, meds[k])]
        # (review su_c r4 B adv 1) the eq (epoch) chain keeps every hop within reach: eq_k -> eq_k+1 -> the epoch pin
        bp = {int(kk): v for kk, v in (allp.get(bus) or {}).items()}
        if bp and all(f"u_ist_{bus}_{k}.eq" in rs for k in range(n)):
            ep = tuple(bp[max(bp)][:2])
            for k in range(n - 1, -1, -1):
                key = f"u_ist_{bus}_{k}.eq"
                nxt = ep if k == n - 1 else tuple(rs[f"u_ist_{bus}_{k + 1}.eq"])
                cur = rs[key]
                d = man(cur, nxt)
                if d <= a.reach - 1.0:
                    continue
                need = d - (a.reach - 3.0)
                dx = max(-abs(nxt[0] - cur[0]), min(abs(nxt[0] - cur[0]), need)) * (1 if nxt[0] >= cur[0] else -1)
                rest = need - abs(dx)
                dy = min(abs(nxt[1] - cur[1]), max(0.0, rest)) * (1 if nxt[1] >= cur[1] else -1)
                q = seat_one(eqa, (cur[0] + dx, cur[1] + dy))
                prv = tuple(rs[f"u_ist_{bus}_{k - 1}.eq"]) if k else None
                if man(q, nxt) > a.reach or (prv and man(prv, q) > a.reach):
                    raise SystemExit(f"{bus} eq_{k}: no legal eq site within {a.reach} of both neighbours; nothing written")
                rs[key] = [round(float(q[0]), 3), round(float(q[1]), 3)]
                print(f"eq hop fix {bus} eq_{k}: {d:.1f} -> {man(q, nxt):.1f} um")
        for i, e in enumerate(ist):
            if e.get("conn") == f"bus:{bus}":
                old = list(e.get("regs_um") or [])
                e["regs_um"] = [[round(float(m[0]), 3), round(float(m[1]), 3)] for m in meds]
                nr = sum(1 for r in rows if r["bus"] == bus and r["result"] == "RESEATED")
                e["note"] = (e.get("note") or "") + (f" | P-PLAN-RELAY-SOURCE-MISATTRIB firm_src_seat 11-29: {nr} bit chains re-seated from "
                                                     f"the netlist driver cone, {len(old)} -> {n} stations ({n - len(old):+d} cycles"
                                                     + (", count-aligned with the sibling types" if n != len(old) else "")
                                                     + "), regs_um = per-station medoid sites")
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
    for r in rows:
        if r.get("waiver"):
            print(f"WAIVER {a.type} {r['bus']}[{r['bit']}]: {r['waiver']}")
    c = collections.Counter((r["bus"], r["result"]) for r in rows)
    for k, v in sorted(c.items()):
        print(f"{a.type} {k[0]}: {k[1]} {v}")
    for r in rows[:5]:
        print("   ", r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
