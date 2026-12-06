#!/usr/bin/env python3
"""Closed-loop die clock tap balance from MEASURED tap arrivals (lane DIECLK 12-06; die-agnostic: S81, HEAD, KV, QC).

A die_trial.py clock kit balances its region trees on a delay model; the routed tree then shows a residual per tap
(HEAD split die 12-05, region lep0N: R taps -90..+209 ps, W -50..+161 ps around the partition median, same stage
count, so wire RC / detours the model did not see).  This tool turns the measured arrivals into the existing
die_trial.py `--tap-pad` input: every EARLY tap of a balance group gets n delay cells in series on its last leg so it
arrives with the group's latest tap.  Padding only adds delay (the group's common latency rises to its latest tap).

    tap_pad_balance.py solve  --arr TT=tap_arrivals_TT.json --arr FF=tap_arrivals_FF.json
                              --group lep=lep0N,lep0N_h,lep0N_w [--group NAME=PART,...] | --by-part | --by-region
                              [--keep-offset 'clk_c\\d+$'] [--cell inv|buf] [--pad-ps TT=18.27 --pad-ps FF=14.18]
                              [--base tap_pad_prev.json] [--max-cells N] --out tap_pad.json [--report report.json]
    tap_pad_balance.py spread --arr TT=... --arr FF=... --group ... [--keep-offset RE]      # measured spread only

Inputs are trial_tap_arrivals.py files ({"taps": [{"port", "part", "late_ps", "early_ps", "fall_late_ps", ...}]}).
Group forms: --group NAME=PART[,PART...] (partition instance names; a trailing * is a prefix match), --by-part (one
group per partition instance), --by-region (one group per tree region = the tap's cppr_node).  Taps in no group are
left alone.

Pad cell (measured, OpenSTA 20-stage chain, nomcap NLDM libs, 3 fF load, 12-06):
    inv : CKINVDCx16 PAIR  18.27 ps TT / 14.18 ps FF per pair, rise-fall difference 0.03 ps per stage (default: the
          pad keeps polarity and adds no duty error; counts in the output are CELLS, always even)
    buf : BUFx24           23.12 ps TT / 17.53 ps FF per cell rise; fall is 2.65 / 1.01 ps per cell slower, so k pads
          move the falling edge k x 2.65 ps (TT) later than the rising edge: only for rising-edge-only sinks
One count per tap serves both corners: n minimises the larger of the TT and FF residuals to that corner's own target
(the group's latest measured arrival); the residual left by the cell quantum and by the TT/FF ratio of wire against
cell delay is reported per corner as PREDICTED, never as a result.  The result is the next measured arrival file.

--keep-offset RE: taps whose PORT matches keep their measured offset to the group median (core taps that are early
by contract): they are padded by the group's common shift only.
--base FILE: a previous tap_pad.json the arrivals were measured WITH; the new counts are base + delta (delta may be
negative, floor 0), so a second pass trims the first.
--cal-arr CORNER=FILE (per corner) + --cal-pad FILE: a measurement of the SAME tree with the pads of FILE.  The delay
one pad unit really delivered on each tap ((padded - unpadded arrival) / units) replaces the chain calibration for
that tap; taps without a pad in FILE take the group median.  HEAD split die 12-06: the routed pairs delivered 26.1 ps
TT (median; 20.6..64.1 where the packer spread a chain) against 18.27 ps of the unrouted chain, and pass 1 at 18.27
widened the group from 341 to 481 ps: the second pass must use the measured gain.  --arr stays the UNPADDED tree.
"""
import argparse
import json
import math
import re
import statistics
import sys
from pathlib import Path

PAD_CELLS = {
    # cell: (cells per unit, {corner: ps per unit, rising edge}, {corner: fall - rise ps per unit})
    "inv": (2, {"TT": 18.27, "FF": 14.18}, {"TT": 0.06, "FF": 0.06}),
    "buf": (1, {"TT": 23.12, "FF": 17.53}, {"TT": 2.65, "FF": 1.01}),
}


def load_arrivals(specs):
    """['TT=file', ...] -> {corner: {port: tap row}}"""
    out = {}
    for s in specs:
        if "=" not in s:
            raise ValueError(f"--arr {s!r}: CORNER=FILE")
        c, f = s.split("=", 1)
        rows = json.loads(Path(f).read_text())["taps"]
        out[c] = {r["port"]: r for r in rows}
        if len(out[c]) != len(rows):
            raise ValueError(f"{f}: duplicate tap ports")
    if not out:
        raise ValueError("no --arr given")
    ports = [set(v) for v in out.values()]
    if any(p != ports[0] for p in ports[1:]):
        raise ValueError("the corner files do not list the same tap ports")
    return out


def make_groups(arr, group_specs, by_part=False, by_region=False):
    """-> {group name: [port]} (sorted, disjoint)"""
    any_corner = next(iter(arr.values()))
    groups = {}
    if by_part:
        for p, r in any_corner.items():
            groups.setdefault(r["part"], []).append(p)
    elif by_region:
        for p, r in any_corner.items():
            groups.setdefault(str(r.get("cppr_node") or r.get("region") or "?"), []).append(p)
    for s in group_specs or []:
        if "=" not in s:
            raise ValueError(f"--group {s!r}: NAME=PART[,PART...]")
        name, parts = s.split("=", 1)
        pats = [x for x in parts.split(",") if x]
        mem = [p for p, r in any_corner.items()
               if any(r["part"] == q or (q.endswith("*") and r["part"].startswith(q[:-1])) for q in pats)]
        if not mem:
            raise ValueError(f"--group {name}: no tap of {pats}")
        groups[name] = mem
    seen = {}
    for g, mem in groups.items():
        for p in mem:
            if p in seen:
                raise ValueError(f"tap {p} is in groups {seen[p]} and {g}")
            seen[p] = g
    return {g: sorted(m) for g, m in sorted(groups.items())}


def spread(arr, groups, keep_re=None, key="late_ps"):
    """measured spread per group and corner: offsets to the group median of the balanced (non keep-offset) taps"""
    keep = re.compile(keep_re) if keep_re else None
    out = {}
    for g, mem in groups.items():
        bal = [p for p in mem if not (keep and keep.search(p))]
        row = dict(taps=len(mem), balanced=len(bal), kept=len(mem) - len(bal))
        for c, a in arr.items():
            v = [a[p][key] for p in bal]
            if not v:
                continue
            med = statistics.median(v)
            f = [a[p].get("fall_late_ps") for p in bal]
            row[c] = dict(median_ps=round(med, 3), min_ps=round(min(v) - med, 3), max_ps=round(max(v) - med, 3),
                          spread_ps=round(max(v) - min(v), 3),
                          over_25ps=sum(1 for x in v if abs(x - med) > 25.0))
            if all(x is not None for x in f):
                d = [x - y for x, y in zip(f, v)]
                row[c]["fall_minus_rise_ps"] = [round(min(d), 3), round(max(d), 3)]
        out[g] = row
    return out


def measured_units(arr, cal_arr, cal_pad, cell, key="late_ps", floor_ps=1.0):
    """{corner: {port: ps one pad unit delivered}} from a padded measurement of the same tree"""
    q = PAD_CELLS[cell][0]
    out = {}
    for c in arr:
        if c not in cal_arr:
            raise ValueError(f"--cal-arr: no file for corner {c}")
        u = {}
        for p, n in cal_pad.items():
            if int(n) >= q and p in arr[c] and p in cal_arr[c]:
                d = (cal_arr[c][p][key] - arr[c][p][key]) / (int(n) // q)
                if d >= floor_ps:
                    u[p] = d
        out[c] = u
    return out


def solve(arr, groups, cell="inv", pad_ps=None, keep_re=None, base=None, max_cells=None, key="late_ps", units=None):
    """-> (pad {port: cells}, report).  units {corner: {port: ps}}: measured per-tap pad unit (measured_units)."""
    if cell not in PAD_CELLS:
        raise ValueError(f"--cell {cell!r}: {sorted(PAD_CELLS)}")
    q, unit, _ = PAD_CELLS[cell]
    unit = dict(unit, **(pad_ps or {}))
    corners = sorted(arr)
    for c in corners:
        if c not in unit or unit[c] <= 0:
            raise ValueError(f"no pad delay for corner {c}: give --pad-ps {c}=PS")
    base = {k: int(v) for k, v in (base or {}).items()}
    for p, n in base.items():
        if n % q:
            raise ValueError(f"--base {p}: {n} cells is not a multiple of {q} ({cell})")
    keep = re.compile(keep_re) if keep_re else None
    pad = dict(base)
    rep = {}
    for g, mem in groups.items():
        bal = [p for p in mem if not (keep and keep.search(p))]
        if not bal:
            continue
        ut = {}
        for c in corners:
            got = [units[c][p] for p in mem if units and p in units.get(c, {})]
            gmed = statistics.median(got) if got else unit[c]
            ut[c] = {p: (units[c].get(p, gmed) if units else unit[c]) for p in mem}
        # the arrivals with the base pads removed (model), per corner
        raw = {c: {p: arr[c][p][key] - base.get(p, 0) // q * ut[c][p] for p in mem} for c in corners}
        tgt = {c: max(arr[c][p][key] for p in bal) for c in corners}
        med0 = {c: statistics.median(arr[c][p][key] for p in bal) for c in corners}
        res = {c: [] for c in corners}
        for p in bal:
            best = None
            n_hi = max(int(math.ceil((tgt[c] - raw[c][p]) / ut[c][p])) for c in corners) + 1
            for n in range(0, max(n_hi, 0) + 1):
                e = max(abs(raw[c][p] + n * ut[c][p] - tgt[c]) for c in corners)
                if best is None or e < best[0] - 1e-9:
                    best = (e, n)
            n = best[1]
            if max_cells is not None:
                n = min(n, max_cells // q)
            pad[p] = n * q
            for c in corners:
                res[c].append(raw[c][p] + n * ut[c][p] - tgt[c])
        med1 = {c: tgt[c] + statistics.median(res[c]) for c in corners}
        for p in mem:
            if p in bal:
                continue
            # keep-offset taps ride the common shift (the median tap's own pad count keeps both corners consistent)
            shift_units = [(med1[c] - med0[c]) / ut[c][p] for c in corners]
            n = max(0, int(round(sum(shift_units) / len(shift_units)))) + base.get(p, 0) // q
            if max_cells is not None:
                n = min(n, max_cells // q)
            pad[p] = n * q
        rep[g] = dict(taps=len(mem), balanced=len(bal), kept=len(mem) - len(bal),
                      cells=sum(pad[p] for p in mem), max_cells_per_tap=max(pad[p] for p in mem),
                      corners={c: dict(target_ps=round(tgt[c], 3), common_shift_ps=round(med1[c] - med0[c], 3),
                                       measured_min_ps=round(min(arr[c][p][key] for p in bal) - med0[c], 3),
                                       measured_max_ps=round(tgt[c] - med0[c], 3),
                                       predicted_min_ps=round(min(res[c]) - statistics.median(res[c]), 3),
                                       predicted_max_ps=round(max(res[c]) - statistics.median(res[c]), 3))
                               for c in corners})
    pad = {p: n for p, n in sorted(pad.items()) if n > 0}
    report = dict(tool="tap_pad_balance.py", cell=cell, cells_per_unit=q, unit_ps={c: unit[c] for c in corners},
                  measured_unit_ps={c: dict(taps=len(units[c]), median=round(statistics.median(units[c].values()), 3),
                                            min=round(min(units[c].values()), 3), max=round(max(units[c].values()), 3))
                                    for c in corners if units and units.get(c)},
                  note="predicted_* is the pad model on the measured arrivals (STATIC); the result is the next "
                       "measured arrival file", groups=rep, taps_padded=len(pad), cells=sum(pad.values()))
    return pad, report


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("solve", "spread"):
        s = sub.add_parser(name)
        s.add_argument("--arr", action="append", required=True, metavar="CORNER=FILE")
        s.add_argument("--group", action="append", metavar="NAME=PART,...")
        s.add_argument("--by-part", action="store_true")
        s.add_argument("--by-region", action="store_true")
        s.add_argument("--keep-offset", metavar="RE")
        if name == "solve":
            s.add_argument("--cell", choices=sorted(PAD_CELLS), default="inv")
            s.add_argument("--pad-ps", action="append", metavar="CORNER=PS", help="delay of one pad unit (override)")
            s.add_argument("--base", help="tap_pad.json the arrivals were measured with")
            s.add_argument("--max-cells", type=int)
            s.add_argument("--cal-arr", action="append", metavar="CORNER=FILE", help="the same tree measured WITH --cal-pad")
            s.add_argument("--cal-pad", help="tap_pad.json of the --cal-arr measurement")
            s.add_argument("--out", required=True)
            s.add_argument("--report")
    a = ap.parse_args(argv)
    arr = load_arrivals(a.arr)
    groups = make_groups(arr, a.group, a.by_part, a.by_region)
    if not groups:
        ap.error("no group: --group, --by-part or --by-region")
    if a.cmd == "spread":
        print(json.dumps(spread(arr, groups, a.keep_offset), indent=1))
        return 0
    base = None
    if a.base:
        raw = json.loads(Path(a.base).read_text())
        if raw.get("cell", "buf") != a.cell:
            ap.error(f"--base was built with cell {raw.get('cell', 'buf')!r}, not {a.cell!r}")
        base = raw.get("pad", raw)
        base = {k: v for k, v in base.items() if k not in ("sites", "cell")}
    pad_ps = {}
    for s in a.pad_ps or []:
        c, v = s.split("=", 1)
        pad_ps[c] = float(v)
    units = None
    if a.cal_arr or a.cal_pad:
        if not (a.cal_arr and a.cal_pad):
            ap.error("--cal-arr and --cal-pad go together")
        rawc = json.loads(Path(a.cal_pad).read_text())
        if rawc.get("cell", "buf") != a.cell:
            ap.error(f"--cal-pad was built with cell {rawc.get('cell', 'buf')!r}, not {a.cell!r}")
        calp = {k: v for k, v in rawc.get("pad", rawc).items() if k not in ("sites", "cell")}
        units = measured_units(arr, load_arrivals(a.cal_arr), calp, a.cell)
    pad, report = solve(arr, groups, a.cell, pad_ps, a.keep_offset, base, a.max_cells, units=units)
    report["measured"] = spread(arr, groups, a.keep_offset)
    doc = {"pad": pad}
    if a.cell != "buf":
        doc["cell"] = a.cell
    Path(a.out).write_text(json.dumps(doc, indent=1) + "\n")
    if a.report:
        Path(a.report).write_text(json.dumps(report, indent=1) + "\n")
    print(json.dumps(report["groups"], indent=1))
    print(f"TAP-PAD-BALANCE {len(pad)} taps, {sum(pad.values())} {a.cell} cells -> {a.out}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
