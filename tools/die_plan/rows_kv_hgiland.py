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
    for tn in types:
        moves, before, after = solve(plan["partition_types"][tn], root)
        rec[tn] = dict(moves=moves, flags_before=before, flags_after=after,
                       landing_flags_after=[f for f in after if f[0].startswith("cl_") or f[1].startswith("cl_")])
        if moves:
            targets[tn] = moves
        print("KV_HGILAND", tn, "moves", len(moves), "flags", len(before), "->", len(after),
              "with a landing macro", len(rec[tn]["landing_flags_after"]), flush=True)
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
        rc = R.main([pin, pout, report] + pdir_args)
    finally:
        os.environ.pop("KV_HUBREPACK_TARGETS", None)
        os.environ.pop("KV_HUBREPACK_SOLVE_ONLY", None) if os.environ.get("KV_HGILAND_SOLVE_ONLY") == "1" else None
    out = json.loads(Path(report).read_text())
    out["hgiland"] = rec
    Path(report).write_text(json.dumps(out))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
