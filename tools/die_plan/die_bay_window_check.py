#!/usr/bin/env python3
"""Die-bay site checker, window coverage + pin-face margin (COORD R34, the die lane's rule for KV rebuilds).

  WINDOW-FAIL   a 100 x 100 um window (grid from the type origin) that is not covered by macros holds no free die bay
  PINFACE-NEAR  a bay stands on a macro (footprint) or within the margin (default 4.0 um) in front of a pin-bearing macro face

Input: the kit's die_bays.tsv (x0_um y0_um x1_um y1_um top_layer kind, type frame) and the macros, either --macros-json
([{"name","x","y","w","h","faces":{"W":[y..],...}}]) or --plan PLAN.json --type T --root REPO (rows_kv_hubrepack.macros_of).
Exit 0 clean, 1 any failure (lines printed with coordinates and the worst gap), 2 usage / unreadable input.  The pin-face judgement is
rows_kv_hubrepack.rect_vs_macro (one function, not two).
"""
import argparse
import glob
import json
import math
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_sitecheck as KS  # noqa: E402
import rows_kv_hubrepack as HUB  # noqa: E402

BAY_KINDS = ("clock", "die_clock")


def load_bays(path, kinds=BAY_KINDS):
    out = []
    for i, ln in enumerate(Path(path).read_text().splitlines()):
        f = ln.split("\t")
        if i == 0 and f and f[0].startswith("x0"):
            continue
        if len(f) < 6 or f[5] not in kinds:
            continue
        out.append([float(v) for v in f[:4]])
    return out


def lef_signal_pins(K):
    """kit LEFs -> {master: (W, H, [(pin, x, y)])}: signal pins only, the centre of the pin's first RECT (as nearsite2.py read them)"""
    out = {}
    for f in set(glob.glob(f"{K}/macros/**/*.lef", recursive=True) + glob.glob(f"{K}/*.lef") + glob.glob(f"{K}/lef/*.lef")):
        t = open(f, errors="replace").read()
        for m in re.finditer(r"^\s*MACRO\s+(\S+)\s*\n(.*?)^\s*END\s+\1\s*$", t, re.S | re.M):
            z = re.search(r"\bSIZE\s+([\d.]+)\s+BY\s+([\d.]+)", m[2])
            if not z:
                continue
            pins = []
            for pm in re.finditer(r"\n\s*PIN\s+(\S+)(.*?)\n\s*END\s+\1\b", m[2], re.S):
                if re.search(r"USE\s+(POWER|GROUND)", pm[2]):
                    continue
                r = re.search(r"RECT\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)", pm[2])
                if r:
                    pins.append((pm[1], (float(r[1]) + float(r[3])) / 2, (float(r[2]) + float(r[4])) / 2))
            out.setdefault(m[1], (float(z[1]), float(z[2]), pins))
    return out


def to_die(o, W, H, x, y):
    """master-frame point -> point relative to the placed box corner for DEF/OpenROAD orientation o (box is W x H for R0/MX/MY/R180, H x W for the 90 forms)"""
    return {"R0": (x, y), "MY": (W - x, y), "MX": (x, H - y), "R180": (W - x, H - y), "R90": (H - y, x), "R270": (y, W - x),
            "MXR90": (y, x), "MYR90": (H - y, W - x)}[o]


def kit_macros(K):
    """-> (macros, source): boxes of every BLOCK instance (database dump, else macro_place.tcl + netlist + LEF: kit_sitecheck), pins from the kit LEFs"""
    boxes, src = KS.boxes_odb(K)
    if boxes is None:
        why = src
        boxes, src = KS.boxes_fallback(K)
        src += " [%s]" % why
    lefs = lef_signal_pins(K)
    out = []
    for n, x0, y0, x1, y1, master, orient in boxes:
        o = str(orient or "R0")
        W, H, pins = lefs.get(master, (None, None, None))
        pp = [(nm, *to_die(o, W, H, px, py)) for nm, px, py in pins] if pins and o in ("R0", "MY", "MX", "R180", "R90", "R270", "MXR90", "MYR90") else []
        out.append(HUB.Macro(n.split(".")[-1], x1 - x0, y1 - y0, x0, y0, "R0", pp))
    return out, src


def kit_outline(K, tname=None):
    """(W, H) um of the kit's type: kit_plan.json partition_types[type].outline_um, type = --type or config.mk DESIGN_NAME"""
    plan = Path(K) / "kit_plan.json"
    if not tname:
        cfg = Path(K) / "config.mk"
        m = re.search(r"DESIGN_NAME\s*[:?]?=\s*(\S+)", cfg.read_text()) if cfg.is_file() else None
        tname = m[1] if m else None
    if plan.is_file() and tname:
        pt = json.loads(plan.read_text()).get("partition_types") or {}
        for cand in (tname, tname.split("__")[-1], re.sub(r"^ot_", "", tname)):
            if cand in pt and pt[cand].get("outline_um"):
                return tuple(pt[cand]["outline_um"])
    return None


def die_area_outline(K):
    """(W, H) um from the kit's config.mk DIE_AREA = x0 y0 x1 y1 (private kits have no kit_plan.json)"""
    cfg = Path(K) / "config.mk"
    if not cfg.is_file():
        return None
    m = re.search(r"DIE_AREA\s*[:?]?=\s*([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)", cfg.read_text())
    return (float(m[3]) - float(m[1]), float(m[4]) - float(m[2])) if m else None


def macros_from_json(rows):
    out = []
    for r in rows:
        m = HUB.Macro(r["name"], r["w"], r["h"], r["x"], r["y"])
        if r.get("faces"):
            m.faces = {k: sorted(r["faces"].get(k, [])) for k in "WESN"}
        out.append(m)
    return out


def free_area(win, macros):
    """area of the window not covered by any macro box (coordinate compression)"""
    xs = sorted({win[0], win[2]} | {min(max(v, win[0]), win[2]) for m in macros for v in (m.x, m.x + m.w)})
    ys = sorted({win[1], win[3]} | {min(max(v, win[1]), win[3]) for m in macros for v in (m.y, m.y + m.h)})
    a = 0.0
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            cx, cy = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
            if not any(m.x <= cx <= m.x + m.w and m.y <= cy <= m.y + m.h for m in macros):
                a += (xs[i + 1] - xs[i]) * (ys[j + 1] - ys[j])
    return a


def windows(W, H, step=100.0):
    n, m = math.ceil(W / step - 1e-9), math.ceil(H / step - 1e-9)
    return [[i * step, j * step, min((i + 1) * step, W), min((j + 1) * step, H)] for j in range(m) for i in range(n)]


def window_failures(W, H, bays, macros, step=100.0, bay_area=3.24 * 0.81):
    """-> [{window, free_um2, nearest_bay_um}], worst first: a window whose free (non-macro) area can hold a bay and that holds none"""
    bad = []
    for w in windows(W, H, step):
        fa = free_area(w, macros)
        if fa < bay_area - 1e-9:
            continue
        if any(w[0] <= (b[0] + b[2]) / 2 < w[2] and w[1] <= (b[1] + b[3]) / 2 < w[3] for b in bays):
            continue
        cx, cy = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
        gap = min((math.hypot((b[0] + b[2]) / 2 - cx, (b[1] + b[3]) / 2 - cy) for b in bays), default=float("inf"))
        bad.append(dict(window=[round(v, 3) for v in w], free_um2=round(fa, 2), nearest_bay_um=None if gap == float("inf") else round(gap, 2)))
    bad.sort(key=lambda r: -(r["nearest_bay_um"] if r["nearest_bay_um"] is not None else 1e18))
    return bad


def rect_gap(rc, m):
    dx = max(m.x - rc[2], rc[0] - (m.x + m.w), 0.0)
    dy = max(m.y - rc[3], rc[1] - (m.y + m.h), 0.0)
    return math.hypot(dx, dy)


def pinface_failures(bays, macros, margin=4.0):
    """-> [{bay, macro, why, gap_um}], closest first (gap 0 = on the macro)"""
    bad = []
    for b in bays:
        for m in macros:
            why = HUB.rect_vs_macro(b, m, margin)
            if why:
                bad.append(dict(bay=[round(v, 3) for v in b], macro=m.name, why=why, gap_um=round(rect_gap(b, m), 3)))
                break
    bad.sort(key=lambda r: r["gap_um"])
    return bad


def check(W, H, bays, macros, step=100.0, margin=4.0, max_gap=None, report_only=False):
    """max_gap D: a window fails only when its nearest bay is farther than D um (the die lane's bound is the 405 um tree-edge reach, 100 um is a
    target); report_only: windows never fail the check (printed as WINDOW-INFO).  The pin-face margin always fails."""
    allw, pf = window_failures(W, H, bays, macros, step), pinface_failures(bays, macros, margin)
    inf = [r for r in allw if report_only or (max_gap is not None and (r["nearest_bay_um"] is not None and r["nearest_bay_um"] <= max_gap))]
    wf = [r for r in allw if r not in inf]
    lines = []
    for r in inf:
        lines.append("WINDOW-INFO window %s um free_um2 %s free bays 0 nearest_bay_um %s (within the allowed gap / report-only)" % (r["window"], r["free_um2"], r["nearest_bay_um"]))
    for r in wf:
        lines.append("WINDOW-FAIL window %s um free_um2 %s free bays 0 nearest_bay_um %s" % (r["window"], r["free_um2"], r["nearest_bay_um"]))
    for r in pf:
        lines.append("PINFACE-NEAR bay %s um macro %s %s gap_um %s (margin %g)" % (r["bay"], r["macro"], r["why"], r["gap_um"], margin))
    worst = {"windows": len(wf), "worst_window_gap_um": wf[0]["nearest_bay_um"] if wf else None,
             "pinface": len(pf), "worst_pinface_gap_um": pf[0]["gap_um"] if pf else None}
    lines.append("DIE-BAY-WINDOW-CHECK %s windows_failing %d (worst nearest bay %s um) windows_info %d pinface_near %d (closest gap %s um) bays %d macros %d"
                 % ("PASS" if not wf and not pf else "FAIL", len(wf), worst["worst_window_gap_um"], len(inf), len(pf), worst["worst_pinface_gap_um"], len(bays), len(macros)))
    return (0 if not wf and not pf else 1), lines, dict(worst, window_failures=wf, pinface_failures=pf)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bays")
    ap.add_argument("--kit", help="kit dir: macros from the stage database / macro_place.tcl + LEFs (kit_sitecheck), bays from run/results/asap7/*/base/die_bays.tsv")
    ap.add_argument("--macros-json")
    ap.add_argument("--plan"); ap.add_argument("--type"); ap.add_argument("--root", default=str(HERE.parent.parent))
    ap.add_argument("--outline", nargs=2, type=float, metavar=("W_UM", "H_UM"))
    ap.add_argument("--window", type=float, default=100.0)
    ap.add_argument("--margin", type=float, default=4.0)
    ap.add_argument("--window-max-gap", type=float, help="a window fails only if its nearest bay is farther than this many um (nearer ones print WINDOW-INFO)")
    ap.add_argument("--window-report-only", action="store_true", help="windows never fail the check (WINDOW-INFO lines)")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    try:
        if a.kit:
            K = os.path.abspath(a.kit)
            tsv = sorted(glob.glob(f"{K}/run/results/asap7/*/base/die_bays.tsv"))
            if not tsv and not a.bays:
                raise ValueError("no die_bays.tsv in the kit (the PDN stage has not run)")
            bays = load_bays(a.bays or tsv[-1])
            macros, src = kit_macros(K)
            print("DIE-BAY-WINDOW-CHECK macros from %s" % src, flush=True)
            W, H = a.outline or kit_outline(K, a.type) or die_area_outline(K) or (None, None)
        elif not a.bays:
            raise ValueError("give --bays (or --kit)")
        else:
            bays = load_bays(a.bays)
        if a.kit:
            pass
        elif a.macros_json:
            macros = macros_from_json(json.loads(Path(a.macros_json).read_text()))
            W, H = a.outline or (None, None)
        elif a.plan and a.type:
            plan = json.loads(Path(a.plan).read_text())
            t = next(x for x in (plan.get("types") or plan.get("partition_types") or {}).items() if x[0] == a.type)[1] if isinstance(plan.get("types") or plan.get("partition_types"), dict) else None
            if t is None:
                raise ValueError("type %s not in plan" % a.type)
            macros = HUB.macros_of(t, a.root)
            W, H = a.outline or tuple(t["outline_um"])
        else:
            raise ValueError("give --macros-json or --plan and --type")
        if not W or not H:
            raise ValueError("no outline: give --outline W H (um)")
    except (OSError, ValueError, KeyError, StopIteration, RuntimeError) as e:
        print("DIE-BAY-WINDOW-CHECK ERROR %s: %s" % (type(e).__name__, e), flush=True)
        return 2
    rc, lines, doc = check(W, H, bays, macros, a.window, a.margin, a.window_max_gap, a.window_report_only)
    print("\n".join(lines), flush=True)
    if a.json:
        Path(a.json).write_text(json.dumps(doc, indent=1) + "\n")
    return rc


if __name__ == "__main__":
    sys.exit(main())
