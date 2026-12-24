#!/usr/bin/env python3
"""rows_qc_suc_arm4.py (QC-REBUILD-2 12-24, arm 4, DO_NOT_COUNT) -- row_gate SCRIPT row for slw_su_c__cl92142dac / slw_su_c__cl19bb38ef.

  rows_qc_suc_arm4.py IN_PLAN OUT_PLAN REPORT --type T [--bank BANK.txt] [--no-estation] [--no-bank] [--root DIR] [--hop 300]

A. E-STATION (only a type whose outline width exceeds the old east face 1226.88): internal_stations rows whose from_um / to_um sits at x = 1226.88
   (cl92142dac q2 plan: x_su_l0_o, x_su_l0_p1_o, x_su_l0_i, x_su_l0_p1_i) keep the OLD east face although the E pins are at x = outline W (grow.py did not move
   the station table).  The chain end moves to x = W and the SAME number of regs is re-seated at equal arclength along  [pin, old face, old regs, leaf]  (the old
   route appended with the new stretch along the pin's own y), so no stage and no cycle is added.  The per-bit seats of the *_o stage groups
   (relay_sites u_ist_<bus>_<k> and u_ist_<bus>_<k>.eq) move by the same (new reg k - old reg k) vector.
B. BANK BALANCE (rdc / vwa / vwb / vwc flops of u_suvm_u_vm8q): BANK.txt = lines from the read-only odb query of the arm 3 3_place.odb
   'BF <bank> <idx> <x> <y> | S <sx> <sy> [FF] | P <px> <py> <macro> {<pin>}'.  For a flop whose D hop (L1 source flop -> flop) or Q hop (flop -> macro pin) exceeds --hop
   the FIRM seat  u_u_suvm_u_vm8q_u_<bank>/q[<idx>]  is set to the free site (outside every hard core, inside the outline, 8.64 lattice) that minimises
   max(D hop, Q hop).  The flop is already a pipeline stage, so nothing is added.
Every seat this script writes gets its own site (a position another seat holds is moved to the nearest free lattice site, deterministic by key order).
Only these keys change: internal_stations[i] from_um / to_um / regs_um of the E rows, relay_sites of the E-row stage groups and of the bank flops.  Idempotent."""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_qc_suc_vwc_seat as R  # noqa: E402

OLD_E = 1226.88
OLD_N = 1399.68
BANKS = ("rdc", "vwa", "vwb", "vwc")
BF = re.compile(r"^BF (\w+) (\d+) ([\d.]+) ([\d.]+) \| S ([\d. ]*?)(?: (FF))? \| P ([\d.]+) ([\d.]+) (\S+)")


def l1(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def along(poly, d):
    """point at L1 distance d along the piecewise-straight polyline"""
    for a, b in zip(poly, poly[1:]):
        s = l1(a, b)
        if d <= s or (a, b) == (poly[-2], poly[-1]):
            f = 0.0 if s == 0 else min(1.0, d / s)
            return [round(a[0] + (b[0] - a[0]) * f, 3), round(a[1] + (b[1] - a[1]) * f, 3)]
        d -= s
    return list(poly[-1])


def free_near(q, boxes, W, H, step=8.64, halo=2.0, busy=None):
    """q if it is outside every hard core, else the nearest lattice site that is (L1 search, inside the outline); None when no site is free."""
    if not any(R.inside(q, b, halo) for b in boxes.values()) and not (busy and busy(tuple(q))):
        return q
    for r in range(1, 200):
        for dx in range(-r, r + 1):
            for dy in (-(r - abs(dx)), r - abs(dx)):
                c = (round(q[0] + dx * step, 3), round(q[1] + dy * step, 3))
                if 0 <= c[0] <= W and 0 <= c[1] <= H and not any(R.inside(c, b, halo) for b in boxes.values()) and not (busy and busy(c)):
                    return list(c)
    return None


class Occ:
    """seat positions already taken (a deterministic one-seat-per-site rule for the seats this script writes)"""

    def __init__(self, rs, skip=()):
        self.n = {}
        for k, v in rs.items():
            if k not in skip:
                self.add(v)

    def add(self, v):
        t = (round(v[0], 3), round(v[1], 3))
        self.n[t] = self.n.get(t, 0) + 1

    def drop(self, v):
        t = (round(v[0], 3), round(v[1], 3))
        self.n[t] = self.n.get(t, 0) - 1

    def __call__(self, c):
        return self.n.get((round(c[0], 3), round(c[1], 3)), 0) > 0


def need_free(q, boxes, W, H, what, busy=None):
    c = free_near(q, boxes, W, H, busy=busy)
    if c is None:
        raise ValueError(f"{what}: no free site near {q} (every lattice site within 200 rings is inside a hard core or outside the outline)")
    return c


def estation(t, W, rep, boxes, hop=300.0):
    H = t["outline_um"][1]
    rows = t.get("internal_stations") or []
    moved = []
    for i, s in enumerate(rows):
        f, to = s.get("from_um"), s.get("to_um")
        regs = s.get("regs_um") or []
        if not regs:
            continue
        H = t["outline_um"][1]

        def stale(q):
            """the grown-face point for an end that still sits at the old east / north face, else None"""
            if q and abs(q[0] - OLD_E) < 0.01 and W > OLD_E + 1:
                return [W, q[1]]
            if q and abs(q[1] - OLD_N) < 0.01 and H > OLD_N + 1:
                return [q[0], H]
            return None
        e_from, e_to = stale(f), stale(to)
        pts0 = ([f] if f else []) + regs + ([to] if to else [])
        over = f and to and max(l1(a, b) for a, b in zip(pts0, pts0[1:])) > hop and any(abs(e[0] - W) < 0.01 or abs(e[1] - H) < 0.01 for e in (f, to))
        old = [list(r) for r in regs]
        if e_from:                       # input bus: grown-face pin -> old face -> regs -> leaf
            poly = [e_from, list(f)] + old + [list(to)]
        elif e_to:                       # output bus: source -> regs -> old face -> grown-face pin
            poly = [list(f)] + old + [list(to), e_to]
        elif over:                       # end already at the grown face: re-space the regs at equal arclength
            poly = [list(f)] + old + [list(to)]
        else:
            continue
        L = sum(l1(a, b) for a, b in zip(poly, poly[1:]))
        n = len(old)
        new = [need_free(along(poly, L * (k + 1) / (n + 1)), boxes, W, H, f"row {i} {s['conn']} reg {k}") for k in range(n)]
        if e_from:
            s["from_um"] = e_from
        if e_to:
            s["to_um"] = e_to
        s["regs_um"] = new
        moved.append((i, s["conn"], old, new, L))
    shifted = 0
    rs = t.get("relay_sites") or {}
    occ = Occ(rs)
    for i, conn, old, new, L in moved:
        if not conn.startswith("bus:") or not conn.endswith("_o"):
            continue
        bus = conn[4:]
        for k in range(len(old)):
            d = (new[k][0] - old[k][0], new[k][1] - old[k][1])
            pre = f"u_ist_{bus}_{k}"
            for key in list(rs):
                if key.startswith(pre) and key[len(pre):len(pre) + 1] in (".", "/"):
                    q = [min(max(rs[key][0] + d[0], 0.0), W), min(max(rs[key][1] + d[1], 0.0), H)]   # stay inside the outline
                    occ.drop(rs[key])
                    rs[key] = [round(v, 3) for v in need_free(q, boxes, W, H, f"seat {key}", occ)]   # out of every hard core, one seat per site
                    occ.add(rs[key])
                    shifted += 1
    rep["estation_rows"] = [dict(row=i, conn=c, regs=len(o), route_um=round(L, 1), hop_um=round(L / (len(o) + 1), 1)) for i, c, o, n_, L in moved]
    rep["estation_seats_moved"] = shifted


def parse_bank_lines(lines):
    out = []
    for ln in lines:
        m = BF.match(ln.replace("\\", ""))
        if not m:
            continue
        bank, idx, x, y, s, ff, px, py, mac = m.groups()
        sv = [float(v) for v in s.split()] if s.strip() else []
        out.append(dict(bank=bank, idx=int(idx), f=(float(x), float(y)), s=(sv[0], sv[1]) if len(sv) >= 2 and ff else None, p=(float(px), float(py)), mac=mac))
    return out


def parse_bank(path):
    return parse_bank_lines(Path(path).read_text().splitlines())


def free_grid(boxes, W, H, step=8.64, halo=2.0):
    pts = []
    for ix in range(int(W / step) + 1):
        x = round(ix * step, 3)
        for iy in range(int(H / step) + 1):
            y = round(iy * step, 3)
            if not any(R.inside((x, y), b, halo) for b in boxes.values()):
                pts.append((x, y))
    return pts


def bank_balance(t, rows, hop, rep, boxes):
    W, H = t["outline_um"]
    grid = free_grid(boxes, W, H)
    rs = t.setdefault("relay_sites", {})
    n_set = n_skip = 0
    occ = Occ(rs)
    worst = []
    for r in rows:
        if r["bank"] not in BANKS or r["s"] is None:
            n_skip += 1
            continue
        d0, q0 = l1(r["s"], r["f"]), l1(r["f"], r["p"])
        if max(d0, q0) <= hop:
            continue
        c = min((g for g in grid if not occ(g)), key=lambda g: (max(l1(r["s"], g), l1(g, r["p"])), l1(r["s"], g) + l1(g, r["p"])))
        d1, q1 = l1(r["s"], c), l1(c, r["p"])
        if max(d1, q1) >= max(d0, q0):
            n_skip += 1
            continue
        key = f"u_u_suvm_u_vm8q_u_{r['bank']}/q[{r['idx']}]"
        if key in rs:
            occ.drop(rs[key])
        rs[key] = [c[0], c[1]]
        occ.add(rs[key])
        n_set += 1
        worst.append((round(max(d0, q0)), round(max(d1, q1)), key))
    t["relay_sites"] = dict(sorted(rs.items()))
    worst.sort(reverse=True)
    rep["bank_seats_set"] = n_set
    rep["bank_skipped"] = n_skip
    rep["bank_worst_before_after_um"] = worst[:5]
    rep["bank_max_after_um"] = max((w[1] for w in worst), default=0)


def main(argv=None):
    ap = argparse.ArgumentParser()
    for a in ("inp", "out", "report"):
        ap.add_argument(a)
    ap.add_argument("--type", required=True)
    ap.add_argument("--bank")
    ap.add_argument("--no-estation", action="store_true")
    ap.add_argument("--no-bank", action="store_true")
    ap.add_argument("--root", default=".")
    ap.add_argument("--hop", type=float, default=300.0)
    A = ap.parse_args(argv)
    raw = json.loads(Path(A.inp).read_bytes())
    t = raw["partition_types"].get(A.type)
    if t is None:
        sys.exit(f"REFUSED {A.type}: not in the plan")
    boxes = R.boxes(t, A.root)
    rep = {"type": A.type, "outline_um": t["outline_um"], "DO_NOT_COUNT": True}
    if not A.no_estation:
        estation(t, t["outline_um"][0], rep, boxes, A.hop)
    if not A.no_bank:
        if not A.bank:
            sys.exit("REFUSED: --bank BANK.txt is required (or pass --no-bank)")
        bank_balance(t, parse_bank(A.bank), A.hop, rep, boxes)
    Path(A.out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(A.report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep))


if __name__ == "__main__":
    main()
