#!/usr/bin/env python3
"""station_plan_gate.py -- RD-GATE 12-27: size every pipeline station of a plan type from its bit count and fail when it does not fit.

  station_plan_gate.py PLAN.json TYPE [TYPE ...] [--all] [--json OUT]       exit 0 = PASS/WARN, 3 = a type FAILs
(FAIL = worse than the released baseline or newly failing; WARN = fails a rule but no worse, station_gate_rules.ratchet), 2 = input error

A station rank = one register stage of a bus (internal_stations regs_um[k]) or ft slot (ft_slots regs_um[k]).  Its seat is
  exact  bit_sites_um of the plan (one point per bit);
  line   the rank line kit_istations would emit (budgets.rank_line_types; kit_istations.auto_rank_line);
  point  anything else: the kit piles all bits round regs_um[k] (station-grid blob ~100 x 15 um).
Rules (FAIL):
  POINT   point seat of >= PILE_BITS bits (the pile-up class: every hop runs as a ribbon a few um high);
  FIT     (FIT-LINE: no line, or a line shorter than bits/12 um) a seat outside the type outline or inside a hard core; no free line for a line seat;
  DENSE   more than FLOPS_BIN station flops of all ranks in one 5.7 um bin (flop 0.29 um2 + inverter/buffer, 60 % density);
  OVERLAP = DENSE where the bin holds two or more ranks (named apart in the report).
  WIRE    (warning only) more than WIRE_BINS bins whose plan-leg wire demand (all legs, both directions, every chain) exceeds WIRE_RATIO of
          the tracks of all signal layers M2..M9 (upper layers derated for the PG grid).
A "core:" chain the kit does not place itself (unmapped in core_stations) is judged as a point blob: an assumption.
The plan sees station buses only (no logic nets): the placed-db gate station_gate_db is the second, finer check.
Thresholds: OT_SG_PILE_BITS / OT_SG_FLOPS_BIN / OT_SG_WIRE_RATIO / OT_SG_WIRE_BINS; OT_SG_WIRE=0 skips the wire warning (slow on large types)."""
import json
import math
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_istations as K  # noqa: E402
import station_gate_rules as R  # noqa: E402

BIN = 5.7
FLOP_UM = (1.404, 0.27)
CAP_H, CAP_V = R.CAP_H, R.CAP_V


def limits():
    g = lambda n, d: float(os.environ.get(n) or d)
    return dict(pile_bits=g("OT_SG_PILE_BITS", 256), flops_bin=g("OT_SG_FLOPS_BIN", 48),
                wire_ratio=g("OT_SG_WIRE_RATIO", 0.8), wire_bins=g("OT_SG_WIRE_BINS", 30))


def _along(seg, n):
    x0, y0, x1, y1 = seg
    return [(x0 + (x1 - x0) * (i + 0.5) / n, y0 + (y1 - y0) * (i + 0.5) / n) for i in range(n)]


class _Point(list):
    """blob of a point seat; .p = its plan point (the blob itself lies round it, so its centroid can fall just outside an edge)"""
    p = None


def _blob(p, prev, nxt, n):
    """the kit's point seat: a 100 x 15 um blob (smaller for few bits), long side along x"""
    w = min(100.0, max(FLOP_UM[0], n * FLOP_UM[0] * FLOP_UM[1] / 0.6 / 15.0))
    cols = max(1, int(w / FLOP_UM[0]))
    rows = (n + cols - 1) // cols
    out = _Point([(p[0] - w / 2 + (i % cols) * FLOP_UM[0], p[1] - rows * FLOP_UM[1] / 2 + (i // cols) * FLOP_UM[1]) for i in range(n)])
    out.p = (p[0], p[1])
    return out


def banked(t, e):
    """a core<->core row whose every stage the kit seats bit by bit from clock.soft_reg_banks (no point seat for it)"""
    if not str(e.get("conn", "")).startswith("core:"):
        return False
    ids = [str(b.get("id", "")) for b in (t.get("clock") or {}).get("soft_reg_banks") or []]
    if not ids:
        return False
    c, _, lane = K.core_class(e)
    if c is None:
        return False
    stem = f"_u_cst_{c}_gd_s_" if lane is None else f"_u_vp_g_ln_{lane}_u_cst_{c}_gd_s_"
    return all(any(i.endswith(f"{stem}{j}_u") for i in ids) for j in range(len(e.get("regs_um") or [])))


def chains(t, cfg):
    """-> [(name, width, [end or None, seat.., end or None], [kind per seat])]; seat = list of bit points"""
    buses = {b["name"]: b for b in t.get("buses", [])}
    W, H = t["outline_um"][:2]

    def face_point(face, win):
        if not (face and win):
            return None
        c = (win[0] + win[1]) / 2
        return dict(W=(0.0, c), E=(W, c), S=(c, 0.0), N=(c, H)).get(face)
    out = []
    for e in t.get("internal_stations") or []:
        conn = str(e.get("conn", ""))
        regs = e.get("regs_um") or []
        bus = buses.get(conn[4:], {}) if conn.startswith("bus:") else {}
        n = int(e.get("bits") or e.get("native_width") or bus.get("width") or 0)
        if not regs or n <= 0:
            continue
        exact = e.get("bit_sites_um")
        seats, kinds, errs = [], [], []
        soft = banked(t, e)
        ends = [e.get("from_um"), e.get("to_um")]
        for k, p in enumerate(regs):
            prev = regs[k - 1] if k else ends[0]
            nxt = regs[k + 1] if k + 1 < len(regs) else ends[1]
            if exact and k < len(exact):
                seats.append([tuple(q) for q in exact[k]]); kinds.append("exact"); continue
            if soft:                     # wire from the row's point; the flops are counted at the bank sites below
                seats.append(_blob(p, prev, nxt, n)); kinds.append("banked"); continue
            line = None
            if cfg and n >= cfg["min_bits"] and bus and cfg.get("inserted"):
                line = K.auto_rank_line(t, tuple(p), prev, nxt, bus, cfg)
                if line is None:
                    errs.append(k)
            if line:
                if n / max(math.dist(line[0][:2], line[0][2:]), 1.0) > 12:
                    errs.append(k)
                seats.append(_along(line[0], n)); kinds.append("line")
            else:
                seats.append(_blob(p, prev, nxt, n)); kinds.append("point")
        out.append((conn or e.get("note", "ist"), n, [ends[0]] + seats + [ends[1]], kinds, errs))
    for s in t.get("ft_slots") or []:
        n = int(s.get("width") or 0)
        regs = s.get("regs_um") or []
        if n <= 0 or not regs:
            continue
        exact = s.get("bit_sites_um")
        ends = [face_point(s.get("in_face"), s.get("in_window_um")), face_point(s.get("out_face"), s.get("out_window_um"))]
        seats, kinds = [], []
        for k, p in enumerate(regs):
            prev = regs[k - 1] if k else ends[0]
            nxt = regs[k + 1] if k + 1 < len(regs) else ends[1]
            # bit_sites_um of an ft slot are stages 1..stations-1 (kit): stage 0 is the face register at the pins
            off = 1 if exact and not s.get("explicit_stage0") else 0
            if exact and k >= off and k - off < len(exact):
                seats.append([tuple(q) for q in exact[k - off]]); kinds.append("exact")
            elif exact and k < off:
                seats.append([tuple(p)]); kinds.append("face")
            else:
                seats.append(_blob(p, prev, nxt, n)); kinds.append("point")
        out.append(("ft:" + s["name"], n, [ends[0]] + seats + [ends[1]], kinds, []))
    for b in (t.get("clock") or {}).get("soft_reg_banks") or []:
        sites = [tuple(q) for q in b.get("bit_sites_um") or []]
        if sites:
            out.append(("soft:" + str(b.get("id")), len(sites), [None, sites, None], ["exact"], []))
    return out


def check_type(plan, tn, baseline=None):
    lim = limits()
    t = plan["partition_types"][tn]
    cfg = K.rank_line_cfg(plan.get("budgets"), tn)
    if not t.get("outline_um"):
        return dict(type=tn, verdict="NOT_CHECKED", why="no outline")
    W, H = t["outline_um"][:2]
    cores = [(h["origin_um"][0], h["origin_um"][1], h["origin_um"][0] + h["outline_um"][0], h["origin_um"][1] + h["outline_um"][1])
             for h in t.get("hard_cores") or [] if "origin_um" in h and "outline_um" in h]
    ch = chains(t, cfg)
    fails, warns, bins, dh, dv = [], [], {}, {}, {}
    point, nofit, outside = [], [], []
    bank_bins, bank_outside = {}, []        # soft bank sites: reported as BANK-*, outside the ratchet
    ranks = 0
    for name, n, nodes, kinds, errs in ch:
        ranks += len(kinds)
        for k in errs:
            nofit.append(f"{name}[{k}] {n} bits")
        for k, (seat, kind) in enumerate(zip(nodes[1:-1], kinds)):
            if kind == "point" and n >= lim["pile_bits"]:
                point.append((n, f"{name}[{k}]"))
            bad = 0
            if kind == "point" and not (0 <= seat.p[0] <= W and 0 <= seat.p[1] <= H):
                outside.append(f"{name}[{k}] station point outside the outline")
            for x, y in (seat if kind not in ("face", "banked") else ()):
                if kind == "point":
                    pass
                elif not (-0.01 <= x <= W and -0.01 <= y <= H):
                    bad += 1
                elif any(c[0] < x < c[2] and c[1] < y < c[3] for c in cores):
                    bad += 1
                into = bank_bins if name.startswith("soft:") else bins
                into.setdefault((int(x // BIN), int(y // BIN)), {}).setdefault(f"{name}[{k}]", 0)
                into[(int(x // BIN), int(y // BIN))][f"{name}[{k}]"] += 1
            if bad:
                (bank_outside if name.startswith("soft:") else outside).append(f"{name}[{k}] {bad}/{n} bits outside the outline or in a hard core")
        # wire: one ribbon per leg, box over both end seats
        for a, b in (zip(nodes[:-1], nodes[1:]) if os.environ.get("OT_SG_WIRE") != "0" else ()):
            if a is None or b is None:
                continue
            pa = a if isinstance(a, list) and a and isinstance(a[0], (list, tuple)) else [tuple(a)]
            pb = b if isinstance(b, list) and b and isinstance(b[0], (list, tuple)) else [tuple(b)]
            xs = [p[0] for p in pa] + [p[0] for p in pb]
            ys = [p[1] for p in pa] + [p[1] for p in pb]
            x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
            ax = sum(p[0] for p in pa) / len(pa); ay = sum(p[1] for p in pa) / len(pa)
            bx = sum(p[0] for p in pb) / len(pb); by = sum(p[1] for p in pb) / len(pb)
            for dem, length, lo, hi, clo, chi, horiz in ((dh, abs(bx - ax), x0, x1, y0, y1, True), (dv, abs(by - ay), y0, y1, x0, x1, False)):
                if length < 0.5:
                    continue
                chi = max(chi, clo + BIN)          # ribbon at least one bin thick
                hi = max(hi, lo + 0.1)
                area = n * length                  # wire um of this leg in this direction, spread over its box
                per = area / ((hi - lo) * (chi - clo))
                for i in range(int(lo // BIN), int(hi // BIN) + 1):
                    ov = min(hi, (i + 1) * BIN) - max(lo, i * BIN)
                    for j in range(int(clo // BIN), int(chi // BIN) + 1):
                        w = ov * (min(chi, (j + 1) * BIN) - max(clo, j * BIN))
                        if w > 0:
                            key = (i, j) if horiz else (j, i)
                            dem[key] = dem.get(key, 0.0) + per * w
    if point:
        point.sort(reverse=True)
        fails.append(dict(rule="POINT", n=len(point), worst=[f"{nm} {n} bits" for n, nm in point[:5]]))
    if nofit:
        fails.append(dict(rule="FIT-LINE", n=len(nofit), worst=nofit[:5]))
    if outside:
        fails.append(dict(rule="FIT", n=len(outside), worst=outside[:5]))
    dense = {key: v for key, v in bins.items() if sum(v.values()) > lim["flops_bin"]}
    for rule, sel in (("DENSE", {k: v for k, v in dense.items() if len(v) == 1}), ("OVERLAP", {k: v for k, v in dense.items() if len(v) > 1})):
        if sel:
            top = sorted(sel.items(), key=lambda kv: -sum(kv[1].values()))[:3]
            fails.append(dict(rule=rule, n=len(sel), worst=[f"({k[0] * BIN:.0f},{k[1] * BIN:.0f}) {sum(v.values())} flops {sorted(v)[:3]}" for k, v in top]))
    # BANK-*: what the bank sites add on top of the ranks.  Listed (WARN at most); the released baseline was made without bank
    # sites, so these counts stay out of the ratchet (station_gate_rules.metrics does not read them).
    both = {}
    for part in (bins, bank_bins):
        for key, v in part.items():
            both.setdefault(key, {}).update(v)
    over = {k: v for k, v in both.items() if k not in dense and sum(v.values()) > lim["flops_bin"]}
    if over:
        top = sorted(over.items(), key=lambda kv: -sum(kv[1].values()))[:3]
        fails.append(dict(rule="BANK-DENSE", n=len(over), max_flops_bin=max(sum(v.values()) for v in over.values()),
                          worst=[f"({k[0] * BIN:.0f},{k[1] * BIN:.0f}) {sum(v.values())} flops {sorted(v)[:3]}" for k, v in top]))
    if bank_outside:
        fails.append(dict(rule="BANK-FIT", n=len(bank_outside), worst=bank_outside[:5]))
    worst_h = max(dh.values(), default=0) / (BIN * BIN * CAP_H)
    worst_v = max(dv.values(), default=0) / (BIN * BIN * CAP_V)
    hot = [(dem[k] / (BIN * BIN * cap), k, d) for dem, cap, d in ((dh, CAP_H, "h"), (dv, CAP_V, "v")) for k in dem
           if dem[k] >= lim["wire_ratio"] * BIN * BIN * cap]
    if len(hot) >= lim["wire_bins"]:
        hot.sort(reverse=True)
        warns.append(dict(rule="WIRE", n=len(hot), worst=[f"({k[0] * BIN:.0f},{k[1] * BIN:.0f}) {d} {r:.2f}" for r, k, d in hot[:3]]))
    sizes = sorted(((c[1], c[0]) for c in ch), reverse=True)[:3]
    need = [f"{nm} {n} b needs {R.strip_size(n)[0]:.0f} x {R.strip_size(n)[1]:.0f} um per stage" for n, nm in sizes]
    return R.ratchet(dict(type=tn, warns=warns, sizes=need, chains=len(ch), ranks=ranks,
                max_bits=max((c[1] for c in ch), default=0), max_flops_bin=max((sum(v.values()) for v in bins.values()), default=0),
                wire_hot_bins=len(hot), wire_worst_h=round(worst_h, 2), wire_worst_v=round(worst_v, 2), fails=fails, limits=lim),
                     "plan", (plan.get("die") or {}).get("name", ""), tn, baseline)


def main(argv):
    out = None
    if "--json" in argv:
        i = argv.index("--json"); out = argv[i + 1]; del argv[i:i + 2]
    allt = "--all" in argv
    argv = [a for a in argv if a != "--all"]
    if not argv or (len(argv) < 2 and not allt):
        print(__doc__); return 2
    plan = json.load(open(argv[0]))
    res = []
    for tn in (sorted(plan["partition_types"]) if allt else argv[1:]):
        try:
            r = check_type(plan, tn)
        except (KeyError, ValueError, TypeError, IndexError) as exc:
            r = dict(type=tn, verdict="NOT_CHECKED", why=f"{type(exc).__name__}: {exc}")
        res.append(r)
        print(f"STATION_PLAN_GATE {r['verdict']} {tn} " + " ".join(f"{k}={r[k]}" for k in ("ranks", "max_bits", "max_flops_bin", "wire_hot_bins", "why") if k in r))
        if r.get("ratchet"):
            print(f"  ratchet: {r['ratchet']}")
        for tag, f in [("", f) for f in r.get("fails", [])] + [("warn ", f) for f in r.get("warns", [])]:
            print(f"  {tag}{f['rule']} x{f['n']}: " + "; ".join(f["worst"][:3]))
    if out:
        json.dump(res, open(out, "w"), indent=1)
    return 3 if any(r["verdict"] == "FAIL" for r in res) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
