#!/usr/bin/env python3
"""Refuse an FF liberty that is not an FF liberty.

Found 12-23 (kp4_dchn): the kit's <mod>_BC.lib carried the TT-like header (nom 25 C / 0.70 V) and its clock-to-output arcs were only
3.6 ps below the module's own TT (a real FF is ~90 ps lower).  The die takes the MINIMUM clock-to-output for hold, so such a file makes hold
look ~85 ps better than it is.  59 of 2693 FF libs in the tree have the same signature (HEAD cores elemA/elemB/dchn, QC qfd_*, S81 cores, ...).

problem(tt_lib, ff_lib) -> None when the pair looks like TT + FF, else a one-line reason.  Two tests, either refuses:
  1. the FF header (nom_temperature, nom_voltage) equals the TT header;
  2. the median over the clock-to-output arcs (timing_type rising_edge / falling_edge) of  median(FF table) - median(TT table)  is above
     -GAP_MIN_PS (default 30; a real FF is about 90 ps lower), when at least MIN_ARCS arcs exist in both files.
Arcs are paired by their order in the file (both libs come from the same ETM writer, same module).  A pair whose arc counts differ is refused."""
import re
import statistics
import sys

GAP_MIN_PS = 30.0
MIN_ARCS = 8
_NUM = re.compile(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?")


def _read(path):
    """({nom_temperature, nom_voltage}, [median of the table values of each clock-to-output arc])"""
    head, arcs = {}, []
    in_c2o, in_vals, vals = False, False, []
    with open(path, errors="replace") as f:
        for line in f:
            s = line.strip()
            if len(head) < 2 and s.startswith(("nom_temperature", "nom_voltage")):
                k, _, v = s.partition(":")
                head[k.strip()] = float(v.strip().rstrip(";"))
            if s.startswith("timing()") or s.startswith("timing ()"):
                if vals:
                    arcs.append(statistics.median(vals))
                in_c2o, vals = False, []
            elif s.startswith("timing_type") and re.search(r":\s*(rising|falling)_edge", s):
                in_c2o = True
            elif in_c2o and re.match(r"cell_(rise|fall)\s*\(", s):
                in_vals = True
            elif in_vals and s.startswith("values"):
                vals += [float(x) for x in _NUM.findall(s.split("(", 1)[1])]
                in_vals = False
        if vals:
            arcs.append(statistics.median(vals))
    return head, arcs


def problem(tt_lib, ff_lib, gap_min=GAP_MIN_PS, min_arcs=MIN_ARCS):
    ht, at = _read(tt_lib)
    hf, af = _read(ff_lib)
    if ht and hf and ht == hf:
        return f"FF header equals TT header (nom {hf.get('nom_temperature')} C / {hf.get('nom_voltage')} V)"
    if len(at) != len(af):
        return f"clock-to-output arcs differ in count (TT {len(at)}, FF {len(af)})"
    if len(at) >= min_arcs:
        gap = statistics.median(f - t for f, t in zip(af, at))
        if gap > -gap_min:
            return f"clock-to-output median FF - TT = {gap:.1f} ps (a real FF is about -90 ps; refused above -{gap_min:g})"
    return None


if __name__ == "__main__":
    r = problem(sys.argv[1], sys.argv[2])
    print(r or "ok")
    sys.exit(1 if r else 0)
