#!/usr/bin/env python3
"""clock_pulse: hard check of a die clock tree, the smallest HIGH and LOW phase of the clock over all taps at TT and FF against the library
minimum (PULSE-CHECK 12-25; COORD, from DIE-S81's pulsechk.py 46647f3bb1d3).  The buffer tree sn_v7 passed every other check with 93 ps of pulse
left at TT and none at FF.

  clock_pulse.py DIR [--block-ps N] [--noise-ps N] [--sram GLOB_TT,GLOB_FF [--plan PLAN.json]] [--margin-ps 50] [--libdir DIR] [--json OUT]

DIR holds arr_TT.txt / arr_FF.txt of die_clock.py: rows T (source rises) and F (source falls), <tap> late early slew, each counted from its own
source edge.  T = period:
  high = T/2 + min(fall_late - rise_late, fall_early - rise_early)       low = T/2 + the same with rise and fall exchanged
Both edges run through the same cells and wires, so late is compared with late and early with early: the late / early gap of these runs is not
variation (no derate).  Not contained: variation and supply noise between the two edges (--noise-ps), the block's own clock tree (--block-ps).

Limit of a corner = the larger of
  min_pulse_width tables of every DFFHQ* DFFLQ* DHL* DLL* cell of asap7sc7p5t_SEQ_RVT_<corner>, read at the worst tap slew
  min_pulse_width_high / _low of the macro libraries --sram names (with --plan only those whose name stands in the plan)
plus --margin-ps, --block-ps, --noise-ps.

FAIL (exit 1): a tap below the limit; a corner missing; rise and fall rows not one to one; a row that is no number; no library minimum found.
PASS (exit 0): all taps meet the limit and block, noise and macros were all given.
TAPS-ONLY (exit 2): all taps meet the limit, but one of these was not given; no number may be released from it."""
import argparse
import glob
import gzip
import json
import math
import os
import re
import sys
from pathlib import Path

CORNERS = ("TT", "FF")
PERIOD_PS = 833.0
MARGIN_PS = 50.0                       # COORD 12-25
SLEW_DEFAULT_PS = 320.0                # an arrival file without slews: the largest slew a tap may have
SEQ_LIB = "asap7sc7p5t_SEQ_RVT_{c}_nldm_220123.lib"
SEQ_CELL = re.compile(r"DFF[HL]Q|D[HL]L")
_CELL = re.compile(r"(?m)^\s*cell\s*\(\s*\"?([\w$]+)\"?\s*\)")


def _nums(s):
    return [float(x) for x in re.findall(r"-?\d+\.?\d*(?:[eE][+-]?\d+)?", s)]


def _text(f):
    return gzip.open(f, "rt", errors="replace").read() if str(f).endswith(".gz") else Path(f).read_text(errors="replace")


def cells(f):
    t = _text(f)
    m = list(_CELL.finditer(t))
    return [(x[1], t[x.end():(m[i + 1].start() if i + 1 < len(m) else len(t))]) for i, x in enumerate(m)]


def interp(x, xs, ys):
    """linear, on past the last point, constant before the first"""
    if x <= xs[0]:
        return ys[0]
    for i in range(1, len(xs)):
        if x <= xs[i] or i == len(xs) - 1:
            return ys[i - 1] + (ys[i] - ys[i - 1]) * (x - xs[i - 1]) / (xs[i] - xs[i - 1])


def seq_min(libdir, corner, slew):
    """-> (ps, where it comes from) of the flops and latches; (0, reason) when there is none"""
    p = Path(libdir or "/nonexistent") / SEQ_LIB.format(c=corner)
    f = next((q for q in (p, Path(f"{p}.gz")) if q.is_file()), None)
    if f is None:
        return 0.0, f"no {p}"
    best = (0.0, f"no min_pulse_width of a flop or latch in {f}")
    for n, body in cells(f):
        if not SEQ_CELL.match(n):
            continue
        for tg in re.split(r"timing\s*\(\s*\)\s*\{", body)[1:]:
            if not re.search(r"timing_type\s*:\s*\"?min_pulse_width\"?\s*;", tg):
                continue
            for e in re.finditer(r"(rise|fall)_constraint\s*\([^)]*\)\s*\{(.*?)\}", tg, re.S):
                xs = _nums(" ".join(re.findall(r"index_1\s*\((.*?)\)", e[2], re.S)))
                ys = _nums(" ".join(re.findall(r"values\s*\((.*?)\)\s*;", e[2], re.S)))
                if len(xs) > 1 and len(xs) == len(ys):
                    best = max(best, (interp(slew, xs, ys), f"{n} {e[1]}_constraint at slew {slew:.0f} ps, {f.name}"))
    return best


def macro_min(pattern, plan=None):
    """-> ((ps, where), number of libraries) of the macro libraries"""
    names = {x.lower() for x in re.findall(r"[A-Za-z_]\w+", Path(plan).read_text())} if plan else None
    best, n = (0.0, "no macro minimum found"), 0
    for f in sorted(glob.glob(os.path.expanduser(pattern), recursive=True)):
        if names is not None and re.sub(r"_(tt|ff)\.lib(\.gz)?$", "", Path(f).name.lower()) not in names:
            continue
        n += 1
        for c, body in cells(f):
            for ph, v in re.findall(r"min_pulse_width_(high|low)\s*:\s*\"?([\d.]+)", body):
                best = max(best, (float(v), f"{c} min_pulse_width_{ph}, {Path(f).name}"))
    return best, n


def read_rows(f):
    """-> {"T": {tap: (late, early[, slew])}, "F": {...}}; a T or F row that is no number, or a tap twice, raises ValueError"""
    out = {"T": {}, "F": {}}
    for i, ln in enumerate(Path(f).read_text().splitlines(), 1):
        x = ln.split()
        if not x or x[0] not in out:
            continue
        v = tuple(float(z) for z in x[2:5])
        if len(v) < 2 or not all(map(math.isfinite, v)):
            raise ValueError(f"line {i} is no arrival: {ln[:80]}")
        if x[1] in out[x[0]]:
            raise ValueError(f"tap {x[1]} has two {x[0]} rows")
        out[x[0]][x[1]] = v
    return out


def check_corner(rows, corner, libdir, sram=None, plan=None, block_ps=None, noise_ps=None, margin_ps=MARGIN_PS, period_ps=PERIOD_PS):
    rise, fall = rows["T"], rows["F"]
    if not rise or set(rise) != set(fall):
        return dict(ok=False, why=f"{len(rise)} rise rows, {len(fall)} fall rows, {len(set(rise) ^ set(fall))} without a partner")
    slews = [v[2] for m in (rise, fall) for v in m.values() if len(v) > 2]
    slew = max(slews) if slews else SLEW_DEFAULT_PS
    seq = seq_min(libdir, corner, slew)
    mac, nlib = macro_min(sram, plan) if sram else ((0.0, "not given"), 0)
    if not seq[0]:
        return dict(ok=False, why=f"no library minimum: {seq[1]}")
    if sram and not mac[0]:
        return dict(ok=False, why=f"--sram given, but no macro minimum found ({nlib} libraries read)")
    half = period_ps / 2
    high = {k: half + min(fall[k][i] - rise[k][i] for i in (0, 1)) for k in rise}
    low = {k: half + min(rise[k][i] - fall[k][i] for i in (0, 1)) for k in rise}
    lib = max(seq, mac)
    need = lib[0] + margin_ps + (block_ps or 0.0) + (noise_ps or 0.0)
    hi, lo = min((v, k) for k, v in high.items()), min((v, k) for k, v in low.items())
    below = sum(high[k] < need or low[k] < need for k in rise)
    return dict(ok=not below, taps=len(rise), high_min_ps=round(hi[0], 3), high_min_tap=hi[1], low_min_ps=round(lo[0], 3), low_min_tap=lo[1],
                limit_ps=round(need, 3), library_ps=round(lib[0], 3), limit_from=lib[1], flops_ps=round(seq[0], 3), macros_ps=round(mac[0], 3), macro_libs=nlib,
                margin_ps=margin_ps, block_ps=block_ps, noise_ps=noise_ps, slew_ps=round(slew, 3), slew_measured=bool(slews), below=below,
                why=f"{below} tap(s) below the limit" if below else "")


def check(d, libdir, sram=None, **kw):
    """-> dict(verdict PASS | TAPS-ONLY | FAIL, corners, not_given).  sram: (glob at TT, glob at FF)"""
    if sram and len(sram) != len(CORNERS):
        raise ValueError("--sram needs two patterns: GLOB_TT,GLOB_FF")
    res = {}
    for i, c in enumerate(CORNERS):
        f = Path(d) / f"arr_{c}.txt"
        try:
            rows = read_rows(f)
        except (OSError, ValueError) as e:
            res[c] = dict(ok=False, why=f"{f.name}: {'missing' if isinstance(e, FileNotFoundError) else e}")
            continue
        res[c] = check_corner(rows, c, libdir, sram=sram[i] if sram else None, **kw)
    missing = [n for n, v in (("--block-ps", kw.get("block_ps")), ("--noise-ps", kw.get("noise_ps")), ("--sram", sram)) if v is None or v == ()]
    verdict = "FAIL" if not all(r["ok"] for r in res.values()) else "TAPS-ONLY" if missing else "PASS"
    return dict(schema="opentallas.clock_pulse.v1", verdict=verdict, not_given=missing, corners=res)


def lines(r):
    out = []
    say = lambda v: "NOT GIVEN" if v is None else f"{v:.0f}"          # noqa: E731
    for c, x in r["corners"].items():
        if "taps" not in x:
            out.append(f"CLOCK-PULSE {c} FAIL: {x['why']}")
            continue
        out.append(f"CLOCK-PULSE {c} {'ok' if x['ok'] else 'FAIL'}: {x['taps']} taps, smallest high {x['high_min_ps']:.0f} ps ({x['high_min_tap']}), smallest low "
                   f"{x['low_min_ps']:.0f} ps ({x['low_min_tap']}), limit {x['limit_ps']:.0f} ps, {x['below']} below; limit = library {x['library_ps']:.0f} "
                   f"({x['limit_from']}) + margin {x['margin_ps']:.0f} + block trees {say(x['block_ps'])} + noise {say(x['noise_ps'])}"
                   + ("" if x["slew_measured"] else f"; no slew in the file, {x['slew_ps']:.0f} ps taken"))
    out.append(f"CLOCK-PULSE {r['verdict']}" + (f": passes at the taps, but {', '.join(r['not_given'])} not given; no number may be released from this"
                                              if r["verdict"] == "TAPS-ONLY" else ""))
    return out


def add_args(ap):
    ap.add_argument("--block-ps", type=float, help="measured pulse loss in the blocks' own clock trees, clock pin to worst register")
    ap.add_argument("--noise-ps", type=float, help="allowance for supply noise and variation between the two edges")
    ap.add_argument("--sram", type=lambda s: tuple(s.split(",")), help="GLOB_TT,GLOB_FF of the macro libraries with a minimum pulse width")
    ap.add_argument("--margin-ps", type=float, default=MARGIN_PS, help="required above the library minimum")


def run(d, libdir, a, plan=None, period_ps=PERIOD_PS):
    r = check(d, libdir, sram=getattr(a, "sram", None), plan=plan, block_ps=getattr(a, "block_ps", None), noise_ps=getattr(a, "noise_ps", None),
              margin_ps=getattr(a, "margin_ps", MARGIN_PS), period_ps=period_ps)
    print("\n".join(lines(r)), flush=True)
    return r


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    add_args(ap)
    ap.add_argument("--plan", help="count only macro libraries whose name stands in this plan")
    ap.add_argument("--libdir", help="folder of the ASAP7 NLDM libraries (default: as die_clock.py)")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    if not a.libdir:
        from die_clock import find_libdir
        a.libdir = find_libdir()
    r = run(a.dir, a.libdir, a, plan=a.plan)
    if a.json:
        Path(a.json).write_text(json.dumps(r, indent=1) + "\n")
    return {"PASS": 0, "FAIL": 1, "TAPS-ONLY": 2}[r["verdict"]]


if __name__ == "__main__":
    sys.exit(main())
