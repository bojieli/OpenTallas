#!/usr/bin/env python3
"""rows_kv_hgiland.py PLAN_IN PLAN_OUT REPORT   (KV-AREA-HUB 12-08; script row for row_gate, run from the launch tree root)

OWNER 12-08 01:55 (verbatim): "the narrow channels and placement problems and register movements and KV die area increase should be
done immediately".  Opens the narrow channels / edge pin faces of the kv3_hgi* types by moving LANDING macros (cl_*) only, inside the
unchanged outline; head cores, outlines, buses, die pins and ft windows do not move.

Rule (PD-AUDIT / PD-LINT demand rule, pins counted inside the facing span): target = max(15, 1.25 x pins / T) um, T = 52 tracks/um for
a vertical channel (E/W faces), 33 for a horizontal one (N/S faces); a pin face keeps target + 4.32 (core-area inset) to the outline.
Only channels with a landing macro on one side are this row's to open; the smallest move on the 4.32-um lattice that clears every
flag of that macro, overlaps nothing and stays off the soft landing bands is taken.  Planned registers / reserved sites that the new
place covers are re-sited by the legalize pass of rows_kv_hubrepack.py (imported: stations, taps, reset re-select, G0 inputs).
Also (open_pinch) the cl_i_ectl corner: >= 60 um to the head core it faces.  NOT done here: CLUMP-AT-PINFACE (cell density; the plan has no partial-blockage key) and head-core faces against the outline.

  env KV_HGILAND_TYPES       regex of types (default ^kv3_hgi($|_))
      --plan-dir DIR (argument)  sidecar directory, passed on to rows_kv_hubrepack.py
      KV_HGILAND_SOLVE_ONLY  1 = positions only, no legalize (offline)
      KV_HUBREPACK_RESET_RESEL / KV_HUBREPACK_JOBS / OT_KVS_TOOLS as in rows_kv_hubrepack.py
"""
import json
import math
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_hubrepack as R  # noqa: E402

STEP = 4.32
SPAN = 30                      # search +-SPAN lattice steps (129.6 um) in each axis
CORE_INSET = 4.32
PREFER = 17.28
PINCH = "cl_i_ectl"            # the control landing macro whose E pin face (about 1,600 pins) meets a head corner at 16.4 um
PINCH_GAP = 60.0               # OWNER: >= 60 um where a loaded pin face looks in (measured: hgi_v5 M9 global route, 100 % of 2,524 overflow)
PINCH_STEP = 8.64
TYPES = r"^kv3_hgi($|_)"


def target(n, axis):
    """axis 0: faces E/W (the channel runs in y), 1: faces N/S"""
    return max(15, math.ceil(1.25 * n / (52.0 if axis == 0 else 33.0)))


def channel(a, b):
    """(ok, gap, pins, need) of two macros; pins under 64 ask nothing"""
    xg = max(b.x - a.x - a.w, a.x - b.x - b.w)
    yg = max(b.y - a.y - a.h, a.y - b.y - b.h)
    if xg < -0.05 and yg < -0.05:
        return False, -1.0, 0, 0
    if yg < -0.5:
        lo, hi = max(a.y, b.y), min(a.y + a.h, b.y + b.h)
        left, right = (a, b) if a.x <= b.x else (b, a)
        n, ax, g = left.count("E", lo, hi) + right.count("W", lo, hi), 0, xg
    elif xg < -0.5:
        lo, hi = max(a.x, b.x), min(a.x + a.w, b.x + b.w)
        low, high = (a, b) if a.y <= b.y else (b, a)
        n, ax, g = low.count("N", lo, hi) + high.count("S", lo, hi), 1, yg
    else:
        return True, None, 0, 0
    need = target(n, ax) if n >= 64 else 0
    return g >= need - 0.05, g, n, need


def edge_flags(m, macros, W, H):
    """[(edge_<side>, gap to the core area, pins, need)] of the pin faces of m that look at the outline too closely"""
    out = []
    for side, g, ax in (("W", m.x, 0), ("E", W - m.x - m.w, 0), ("S", m.y, 1), ("N", H - m.y - m.h, 1)):
        n = len(m.faces[side])
        if n < 64 or g - CORE_INSET >= target(n, ax) - 0.05:
            continue
        blocked = any(o is not m and (
            (side == "N" and o.y >= m.y + m.h - .05 and o.x < m.x + m.w and m.x < o.x + o.w) or
            (side == "S" and o.y + o.h <= m.y + .05 and o.x < m.x + m.w and m.x < o.x + o.w) or
            (side == "E" and o.x >= m.x + m.w - .05 and o.y < m.y + m.h and m.y < o.y + o.h) or
            (side == "W" and o.x + o.w <= m.x + .05 and o.y < m.y + m.h and m.y < o.y + o.h)) for o in macros)
        if not blocked:
            out.append(("edge_" + side, round(g - CORE_INSET, 2), n, target(n, ax)))
    return out


def flags(m, macros, W, H):
    out = []
    for o in macros:
        if o is not m:
            ok, g, n, need = channel(m, o)
            if not ok:
                out.append((o.name, round(g, 2), n, need))
    return out + edge_flags(m, macros, W, H)


def landing(m):
    return m.name.startswith("cl_")


def all_flags(macros, W, H):
    """every finding of the type once: (a, b, gap, pins, need)"""
    out = []
    for i, a in enumerate(macros):
        for b in macros[i + 1:]:
            ok, g, n, need = channel(a, b)
            if not ok:
                out.append((a.name, b.name, round(g, 2), n, need))
        out += [(a.name,) + e for e in edge_flags(a, macros, W, H)]
    return out


def open_pinch(macros, W, H):
    """the demand rule does not see it (only 20 um of the two faces overlap, 101 pins in span), the router does: the control landing
    macro moves west until every macro it overlaps in y to its east is >= PINCH_GAP away"""
    for m in macros:
        if not m.name.startswith(PINCH):
            continue
        gaps = [o.x - (m.x + m.w) for o in macros if o is not m and o.x >= m.x + m.w - 0.05
                and min(m.y + m.h, o.y + o.h) - max(m.y, o.y) > 0.5]
        if gaps and min(gaps) < PINCH_GAP:
            dx = math.ceil((PINCH_GAP - min(gaps)) / PINCH_STEP) * PINCH_STEP
            m.x = round(m.x - min(dx, math.floor((m.x - CORE_INSET) / PINCH_STEP) * PINCH_STEP), 4)


# ------------------------------------------------------------------------------------------------ PLACE-KV-HGI seat banks
# Per-type PARAMETERS (PLACE-KV-HGI, early global route: v5 781 -> 0, v1 40,627-82,054 -> 31): a station / delay bank of 1,560 bits is a
# RECTANGLE of per-bit seats, never one point; the seats follow the flow; no reserved site sits under a moved macro.
# A bank is {origin: [x, y], cols, dx, dy} (bit b at origin + (b % cols * dx, b // cols * dy)) or {rect: [x0, y0, x1, y1], pitch} (columns at
# `pitch`, rows spread over the rectangle).  Keys are type regexes; every number is a PLACE-KV measurement, not a rule of the row.
BANK_MIN_BITS = 200            # a station / bank above this many bits must be a rectangle
FLOW_TOL = 1.0                 # um a seat may lie back against the flow
PARAMS = {
    r"^kv3_hgi_v5$": dict(
        drop_sites_under_moved=True,       # PLACE-KV-HGI: keep the ft17 move, DROP the reserved site (and its stack / PG-cut window) it covers
        relay_banks=[dict(match=r"^u_pd1_i_ectl_Q_N_tN_(\d+)\.q$", origin=[205.0, 962.0], cols=156, dx=1.35, dy=2.43)],
        stations=[dict(conn="bus:i_ectl_Q_N_tN", stages=[dict(origin=[137.0, 1014.0], cols=40, dx=1.35, dy=4.59)])],
        flow_sink=r"^u_hst2_g\.u_reg\.ti_b\[\d+\]$"),
    r"^kv3_hgi_v1__cl(141fc26e|42bc8b12)$": dict(
        stations=[dict(conn="bus:i_ectl_Q_N_tN", stages=[
            dict(rect=[180.0, 1228.0, 300.0, 1288.0], pitch=1.35), dict(rect=[412.0, 1040.0, 495.0, 1180.0], pitch=1.35),
            dict(rect=[340.0, 968.0, 570.0, 986.0], pitch=1.35), dict(rect=[340.0, 946.0, 570.0, 964.0], pitch=1.35),
            dict(rect=[340.0, 926.0, 570.0, 944.0], pitch=1.35)])]),
}


# COLUMN CHANNEL (KV-HGI-WIDE 12-22, COORD order): the head columns of the hgi types sit at a fixed street (86.4 / 95.04 um); the PLACE-KV
# measurement (cl141 / cl42 M9 global route 39,333 over, hot channel x406-501) needs about 140 um.  OPT-IN: only with env KV_HGILAND_CHANNEL_UM=<um>
# AND a `column_channel` key in the type's PARAMS; without it the row is byte-identical to before.  Every hard core whose origin x lies at or
# beyond the right edge of the first head column moves east by one multiple of the 4.32 um lattice (>= the missing width); nothing moves
# in y, the outline and every pin face stay where the die plan has them.  The legalize pass (rows_kv_hubrepack) re-sites what the moved
# place covers, as for any landing move.
COLUMN_CHANNEL = {r"^kv3_hgi_v1__cl(141fc26e|42bc8b12)$": dict(first_column=r"^head\d+_e\d+$"),
                  r"^kv3_hgi_v8$": dict(first_column=r"^head\d+_e\d+$")}     # kept apart from PARAMS: a PARAMS hit switches the strict bank checks on


def channel_params_of(tn):
    return next((p for rx, p in COLUMN_CHANNEL.items() if re.search(rx, tn)), None)


def column_channel_um():
    v = os.environ.get("KV_HGILAND_CHANNEL_UM")
    return float(v) if v else None


def column_channel_moves(t, want_um, first_column=r"^head\d+_e\d+$"):
    """({inst: [dx, 0]}, record).  The street is the gap between the first head column (smallest origin x) and the next head column."""
    hc = t.get("hard_cores") or []
    heads = sorted((h for h in hc if re.match(first_column, h["inst"])), key=lambda h: h["origin_um"][0])
    xs = sorted({round(h["origin_um"][0], 4) for h in heads})
    if len(xs) < 2:
        raise SystemExit("KV_HGILAND: column channel: fewer than two head columns")
    w0 = next(h for h in heads if round(h["origin_um"][0], 4) == xs[0])["outline_um"][0]
    edge = xs[0] + w0
    gap = round(xs[1] - edge, 4)
    steps = max(0, math.ceil((want_um - gap) / STEP - 1e-9))
    d = round(steps * STEP, 4)
    if not d:
        return {}, dict(gap_um=gap, widen_um=0.0, new_gap_um=gap)
    moves = {h["inst"]: [d, 0.0] for h in hc if h["origin_um"][0] >= edge - 1e-6}
    W = t["outline_um"][0]
    xend = max(h["origin_um"][0] + d * (h["inst"] in moves) + h["outline_um"][0] for h in hc)
    if xend > W - CORE_INSET + 1e-6:
        raise SystemExit("KV_HGILAND: column channel %.2f um: last macro ends at %.2f, beyond the core (%.2f)" % (want_um, xend, W - CORE_INSET))
    return moves, dict(gap_um=gap, widen_um=d, new_gap_um=round(gap + d, 4), moved=len(moves), last_xend_um=round(xend, 4), outline_w_um=W,
                       reset_cut_x_um=xs[1])


def shift_reset_points(t, cut_x, d):
    """the reset rows ride with the columns: every local tap / consumer site at or east of the first moved HEAD column's origin x moves east by d
    (a tap in the street west of that column keeps its place: the street only got wider).  Returns the number of points moved."""
    r = t.get("reset") or {}
    n = 0
    for key in ("local_taps_um", "consumer_sites_um"):
        rows = r.get(key)
        if not rows:
            continue
        for row in rows:
            xi = 1 if isinstance(row[0], str) else 0
            if row[xi] >= cut_x - 1e-6:
                row[xi] = round(row[xi] + d, 4)
                n += 1
    return n


def params_of(tn):
    for rx, p in PARAMS.items():
        if re.search(rx, tn):
            return p
    return None


def bank_points(n, spec):
    """n per-bit seats of a bank spec -> [[x, y]]"""
    if "rect" in spec:
        x0, y0, x1, y1 = spec["rect"]
        cols = int((x1 - x0) / spec["pitch"] + 1e-9) + 1
        rows = -(-n // cols)
        dx, dy = spec["pitch"], ((y1 - y0) / (rows - 1) if rows > 1 else 0.0)
        ox, oy = x0, y0
    else:
        (ox, oy), cols, dx, dy = spec["origin"], spec["cols"], spec["dx"], spec["dy"]
    return [[round(ox + (b % cols) * dx, 4), round(oy + (b // cols) * dy, 4)] for b in range(n)]


def centre(pts):
    return [round(sum(p[0] for p in pts) / len(pts), 3), round(sum(p[1] for p in pts) / len(pts), 3)]


def station_of(t, conn):
    st = [s for s in t.get("internal_stations") or [] if s.get("conn") == conn]
    if len(st) != 1:
        raise SystemExit("KV_HGILAND: expected one internal station %s, found %d" % (conn, len(st)))
    return st[0]


def apply_banks(t, tn, p):
    """write the bank seats of type t (after the legalize pass) -> record"""
    rec = {}
    for sp in p.get("stations") or []:
        s = station_of(t, sp["conn"])
        n, stages = int(s["bits"]), sp["stages"]
        if len(stages) != len(s.get("regs_um") or []):
            raise SystemExit("KV_HGILAND: %s station %s has %d stages, the parameters %d" % (tn, sp["conn"], len(s.get("regs_um") or []), len(stages)))
        rows = [bank_points(n, st) for st in stages]
        s["bit_sites_um"] = rows
        s["regs_um"] = [centre(r) for r in rows]
        rec["station_" + sp["conn"]] = dict(bits=n, stages=len(rows), centres=s["regs_um"])
    rs = t.get("relay_sites") or {}
    for sp in p.get("relay_banks") or []:
        rx = re.compile(sp["match"])
        keys = {k: int(rx.match(k).group(1)) for k in rs if rx.match(k)}
        if not keys:
            raise SystemExit("KV_HGILAND: %s has no relay_sites matching %s" % (tn, sp["match"]))
        pts = bank_points(max(keys.values()) + 1, sp)
        for k, b in keys.items():
            rs[k] = pts[b] + list(rs[k][2:])
        rec["relay_bank_" + sp["match"][:24]] = dict(seats=len(keys), centre=centre([rs[k][:2] for k in keys]))
    return rec


def check_type(t, tn, root, moved, strict):
    """findings (list of str) of the self-checks on the OUTPUT type record.  strict: judge banks / flow too (parameterised types)"""
    out = []
    macros = R.macros_of(t, root)
    boxes = [(m.name, m.box()) for m in macros]
    mv = {m.name: m.box() for m in macros if m.name in moved}
    for row in (t.get("clock") or {}).get("reserved_sites_um") or []:
        rc = row.get("rect_um") if isinstance(row, dict) else row
        for nm in mv:
            if rc and R.rect_vs_macro(rc, next(m for m in macros if m.name == nm)):
                out.append("reserved site (%.3f, %.3f)-(%.3f, %.3f) lies under the moved macro %s" % (rc[0], rc[1], rc[2], rc[3], nm))
    for s in t.get("internal_stations") or []:
        n = int(s.get("bits") or 0)
        if n <= BANK_MIN_BITS:
            continue
        rows = s.get("bit_sites_um") or []
        one = (not rows) or any(len({tuple(p[:2]) for p in r}) < max(2, n // 2) for r in rows)
        if one and strict:
            out.append("station %s of %d bits is not a rectangle of per-bit seats (stage rows %d, regs %d)" % (s.get("conn"), n, len(rows), len(s.get("regs_um") or [])))
        elif one:
            out.append("INFO station %s of %d bits is one point / bit sites missing: no parameters for %s" % (s.get("conn"), n, tn))
        if strict:
            for i, r in enumerate(rows):
                bad = [p for p in r if any(a < p[0] < c and b < p[1] < d for _n, (a, b, c, d) in boxes)]
                if bad:
                    out.append("station %s stage %d: %d seat(s) inside a macro, first %s" % (s.get("conn"), i, len(bad), bad[0][:2]))
    return out


def check_flow(t, tn, p):
    """a stage seat never goes back against the flow: station stage centres, then the relay bank, each no farther from the sink than the last"""
    out = []
    rs = t.get("relay_sites") or {}
    sink = [rs[k][:2] for k in rs if p.get("flow_sink") and re.match(p["flow_sink"], k)]
    for sp in p.get("stations") or []:
        s = station_of(t, sp["conn"])
        target = centre(sink) if sink else s.get("to_um")
        if not target:
            continue
        chain = [s["from_um"]] + [list(c) for c in s["regs_um"]]
        for rx in [r["match"] for r in p.get("relay_banks") or []]:
            chain.append(centre([rs[k][:2] for k in rs if re.match(rx, k)]))
        dist = [((c[0] - target[0]) ** 2 + (c[1] - target[1]) ** 2) ** 0.5 for c in chain]
        for i in range(1, len(dist)):
            if dist[i] > dist[i - 1] + FLOW_TOL:
                out.append("station %s: stage %d (%.1f, %.1f) is %.1f um farther from the sink than the stage before (%.1f -> %.1f)" % (
                    sp["conn"], i - 1, chain[i][0], chain[i][1], dist[i] - dist[i - 1], dist[i - 1], dist[i]))
    return out


def solve(t, root, rounds=3):
    """{landing inst: [dx, dy]}, flags before, flags after"""
    W, H = t["outline_um"]
    macros = R.macros_of(t, root)
    obs = R.Obstacles(t, macros)
    before = all_flags(macros, W, H)
    open_pinch(macros, W, H)
    offsets = sorted(((abs(i) + abs(j), abs(i), i, j) for i in range(-SPAN, SPAN + 1) for j in range(-SPAN, SPAN + 1)))
    for _ in range(rounds):
        changed = False
        todo = [m for m in macros if landing(m) and flags(m, macros, W, H)]
        for m in sorted(todo, key=lambda m: -max(f[2] for f in flags(m, macros, W, H))):
            if not flags(m, macros, W, H):
                continue
            ox, oy = m.x, m.y
            found = False
            # the smallest legal move; a position that covers no planned seat is preferred only within PREFER um of it
            def legal(i, j, strict):
                m.x, m.y = round(ox + i * STEP, 4), round(oy + j * STEP, 4)
                if m.x < 0 or m.y < 0 or m.x + m.w > W or m.y + m.h > H:
                    return False
                obs.strict_seats = strict
                if flags(m, macros, W, H) or not obs.free(m, None):
                    return False
                return not any(channel(m, o)[1] is not None and channel(m, o)[1] < -0.05 for o in macros if o is not m)
            first = next(((d, i, j) for d, _a, i, j in offsets if legal(i, j, False)), None)
            found = first is not None
            if found:
                pick = next(((i, j) for d, _a, i, j in offsets
                             if d <= first[0] + PREFER / STEP and legal(i, j, True)), (first[1], first[2]))
                m.x, m.y = round(ox + pick[0] * STEP, 4), round(oy + pick[1] * STEP, 4)
            obs.strict_seats = True
            if found:
                changed = True
            else:
                m.x, m.y = ox, oy
        if not changed:
            break
    moves = {m.name: [round(m.x - m.x0, 4), round(m.y - m.y0, 4)] for m in macros
             if abs(m.x - m.x0) > 1e-6 or abs(m.y - m.y0) > 1e-6}
    return moves, before, all_flags(macros, W, H)


def main(argv):
    pin, pout, report = R.parse_args(argv)               # PLAN_IN PLAN_OUT REPORT [--plan-dir DIR]
    pdir_args = ["--plan-dir", R.PLAN_DIR[0]] if R.PLAN_DIR else []
    root = Path.cwd()
    R.EXTRA_ROOTS[:] = [str(R.plan_dir_of(pin, root))]
    plan = json.loads(Path(pin).read_text())
    rx = re.compile(os.environ.get("KV_HGILAND_TYPES") or TYPES)
    types = sorted(t for t, v in plan["partition_types"].items() if rx.search(t) and v.get("hard_cores"))
    if not types:
        raise SystemExit("KV_HGILAND: no type matches %s" % rx.pattern)
    R.check_refs(plan, types, root)
    targets, rec = {}, {}
    pre = pin
    dropped = {}
    want, widen = column_channel_um(), {}
    for tn in types:
        tt = plan["partition_types"][tn]
        pc = channel_params_of(tn)
        shift = {}
        if want and pc:
            shift, widen[tn] = column_channel_moves(tt, want, pc["first_column"])
            tt = json.loads(json.dumps(tt))
            for h in tt["hard_cores"]:
                if h["inst"] in shift:
                    h["origin_um"] = [round(h["origin_um"][0] + shift[h["inst"]][0], 4), h["origin_um"][1]]
        moves, before, after = solve(tt, root)
        for k, v in shift.items():
            moves[k] = [round(v[0] + (moves.get(k) or [0.0, 0.0])[0], 4), (moves.get(k) or [0.0, 0.0])[1]]
        rec[tn] = dict(moves=moves, flags_before=before, flags_after=after, **({"column_channel": widen[tn]} if tn in widen else {}),
                       landing_flags_after=[f for f in after if f[0].startswith("cl_") or f[1].startswith("cl_")])
        if moves:
            targets[tn] = moves
        print("KV_HGILAND", tn, "moves", len(moves), "flags", len(before), "->", len(after),
              "with a landing macro", len(rec[tn]["landing_flags_after"]), flush=True)
    if widen:
        # the reset taps / consumer sites of the widened types ride with their columns (v8: a tap in the street east of column 2 sat 0.54 um
        # from the moved column and was refused as blocked): written into the legalizer's input copy, the original plan file stays as it is
        for tn, rec_w in widen.items():
            if rec_w.get("widen_um"):
                rec_w["reset_points_moved"] = shift_reset_points(plan["partition_types"][tn], rec_w["reset_cut_x_um"], rec_w["widen_um"])
        pre = str(R.plan_dir_of(pin, root) / (Path(pin).stem + "_hgichan_pre.json"))
        Path(pre).write_text(json.dumps(plan))
    for tn in types:
        p = params_of(tn)
        if p and p.get("drop_sites_under_moved") and targets.get(tn):
            t = plan["partition_types"][tn]
            new = {m.name: (m.x0 + targets[tn][m.name][0], m.y0 + targets[tn][m.name][1], m.x0 + targets[tn][m.name][0] + m.w,
                            m.y0 + targets[tn][m.name][1] + m.h) for m in R.macros_of(t, root) if m.name in targets[tn]}
            ck = t.get("clock") or {}
            keep, gone = [], []
            for row in ck.get("reserved_sites_um") or []:
                rc = row.get("rect_um") if isinstance(row, dict) else None
                hit = [n for n, (a, b, c, d) in new.items() if rc and a < rc[2] and rc[0] < c and b < rc[3] and rc[1] < d]
                (gone if hit else keep).append((row, hit[0] if hit else None))
            if gone:
                ck["reserved_sites_um"] = [r for r, _ in keep]
                dropped[tn] = [dict(rect_um=r.get("rect_um"), stack_um=r.get("stack_um"), under=h) for r, h in gone]
                print("KV_HGILAND", tn, "reserved sites dropped (under a moved macro):", [(g["rect_um"], g["under"]) for g in dropped[tn]], flush=True)
    if dropped:
        pre = str(R.plan_dir_of(pin, root) / (Path(pin).stem + "_hgiland_pre.json"))
        Path(pre).write_text(json.dumps(plan))
    left = {t: r["landing_flags_after"] for t, r in rec.items() if r["landing_flags_after"]}
    if left:
        raise SystemExit("KV_HGILAND: landing macros still flagged: %s" % left)
    if not targets:
        raise SystemExit("KV_HGILAND: nothing to move (already applied?)")
    Path(str(report) + ".hgiland.json").write_text(json.dumps(rec, indent=1))
    mv = Path(pout).resolve().parent / (Path(pout).stem + "_hgiland_moves.json")
    mv.write_text(json.dumps(targets))
    if os.environ.get("KV_HGILAND_SOLVE_ONLY") == "1":
        os.environ["KV_HUBREPACK_SOLVE_ONLY"] = "1"
    os.environ["KV_HUBREPACK_TARGETS"] = str(mv)
    try:
        rc = R.main([pre, pout, report] + pdir_args)
    finally:
        os.environ.pop("KV_HUBREPACK_TARGETS", None)
        os.environ.pop("KV_HUBREPACK_SOLVE_ONLY", None) if os.environ.get("KV_HGILAND_SOLVE_ONLY") == "1" else None
    done = json.loads(Path(pout).read_text())
    banks, findings, info = {}, {}, {}
    for tn in types:
        t = done["partition_types"][tn]
        p = params_of(tn)
        if p:
            banks[tn] = apply_banks(t, tn, p)
    if banks:
        Path(pout).write_text(json.dumps(done, indent=1) + "\n")
    for tn in types:
        t, p = done["partition_types"][tn], params_of(tn)
        f = check_type(t, tn, root, set(targets.get(tn) or {}), strict=bool(p)) + (check_flow(t, tn, p) if p else [])
        hard = [x for x in f if not x.startswith("INFO ")]
        if hard:
            findings[tn] = hard
        if len(f) > len(hard):
            info[tn] = [x for x in f if x.startswith("INFO ")]
    out = json.loads(Path(report).read_text())
    out["hgiland"] = rec
    out["hgiland_banks"], out["hgiland_dropped_sites"] = banks, dropped
    out["hgiland_self_check"], out["hgiland_self_check_info"] = findings, info
    Path(report).write_text(json.dumps(out))
    for tn, rows in findings.items():
        for line in rows:
            print("KV_HGILAND SELF-CHECK FAIL", tn, line, flush=True)
    print("KV_HGILAND self-check: %d failing finding(s) on %d type(s); %d type(s) without bank parameters with a one-point station" % (
        sum(map(len, findings.values())), len(findings), len(info)), flush=True)
    if findings:
        raise SystemExit("KV_HGILAND self-check failed: %s" % {t: "%d finding(s), first: %s" % (len(v), v[0]) for t, v in findings.items()})
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
