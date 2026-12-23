#!/usr/bin/env python3
"""Refuse an FF liberty that is not an FF liberty.

Found 12-23 (kp4_dchn): the kit's <mod>_BC.lib carried the TT-like header (nom 25 C / 0.70 V) and its clock-to-output arcs were only
3.6 ps below the module's own TT (a real FF is ~90 ps lower).  The die takes the MINIMUM clock-to-output for hold, so such a file makes hold
look ~85 ps better than it is.  59 of 2693 FF libs in the tree have the same signature (HEAD cores elemA/elemB, QC qfd_*, S81 cores, ...).

check(tt_lib, ff_lib) -> dict(status, reason, gap_ps, arcs)   status:
  REFUSED    the pair is not TT + FF:  (1, the main test) the FF header (nom_temperature, nom_voltage) equals the TT header;  (2) the clock-to-output
             arc counts differ;  (3) at least MIN_ARCS arcs exist in both and the median of  median(FF table) - median(TT table)  is above -GAP_MIN_PS
             (a real FF is about 90 ps lower; the 30 ps is an estimate, the header test is the criterion, the gap the second one)
  ALLOWED    refused by (3) only, and the FF library's full sha256 is in the allowance file with a reason and the measured gap
             (lib_corner_allowances.json; each row needs independent evidence -- FF header 0 C / 0.77 V and setup/hold tables that differ from TT --
             and is approved by COORD; keyed by sha256, never by name, no general override).  The row is echoed in the result and recorded by the caller.
  UNCHECKED  fewer than MIN_ARCS clock-to-output arcs (0..7) in both: the header test still applied and passed, the gap was NOT looked at.  Not "ok".
  OK         header differs, arc counts equal, gap at or below -GAP_MIN_PS (exactly -30.0 passes).
Arcs are paired by their order in the file (both libs come from the same ETM writer, same module).  A table's values may span lines
(`values("a,b", \\ "c,d")`): the lines up to the closing parenthesis are all read.  The per-arc figure is the median of the table's values."""
import hashlib
import json
import re
import statistics
import sys
from pathlib import Path

GAP_MIN_PS = 30.0
MIN_ARCS = 8
ALLOW_FILE = Path(__file__).resolve().parent / "lib_corner_allowances.json"
_NUM = re.compile(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?")
_EDGE = re.compile(r":\s*(rising|falling)_edge\b")


def _read(path):
    """({nom_temperature, nom_voltage}, [median of the table values of each clock-to-output arc])"""
    head, arcs = {}, []
    in_c2o, want, cont, vals = False, False, False, []
    with open(path, errors="replace") as f:
        for line in f:
            s = line.strip()
            if cont:                                      # the continuation lines of a multi-line values(...)
                vals += [float(x) for x in _NUM.findall(s)]
                cont = ")" not in s
                continue
            if len(head) < 2 and s.startswith(("nom_temperature", "nom_voltage")):
                k, _, v = s.partition(":")
                head[k.strip()] = float(v.strip().rstrip(";"))
            if s.startswith("timing()") or s.startswith("timing ()"):
                if vals:
                    arcs.append(statistics.median(vals))
                in_c2o, vals = False, []
            elif s.startswith("timing_type") and _EDGE.search(s):
                in_c2o = True
            elif in_c2o and re.match(r"cell_(rise|fall)\s*\(", s):
                want = True
            elif want and s.startswith("values"):
                body = s.split("(", 1)[1]
                vals += [float(x) for x in _NUM.findall(body)]
                want, cont = False, ")" not in body
        if vals:
            arcs.append(statistics.median(vals))
    return head, arcs


class AllowanceError(Exception):
    pass


def load_allowances(path=None):
    p = Path(path or ALLOW_FILE)
    if not p.exists():
        return {}
    try:
        d = json.loads(p.read_text())
        rows = d.get("allow", [])
        if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
            raise ValueError("'allow' is not a list of rows")
        for r in rows:
            if "ff_sha256" in r and not isinstance(r["ff_sha256"], str):
                raise ValueError("ff_sha256 is not a string")
    except (OSError, ValueError, AttributeError) as e:
        raise AllowanceError(f"{p}: {type(e).__name__}: {str(e)[:120]}")
    d = {"allow": rows}
    return {r["ff_sha256"]: r for r in d.get("allow", []) if r.get("ff_sha256") and r.get("reason") and r.get("measured_gap_ps") is not None}


def check(tt_lib, ff_lib, gap_min=GAP_MIN_PS, min_arcs=MIN_ARCS, allow_file=None):
    ht, at = _read(tt_lib)
    hf, af = _read(ff_lib)
    if ht and hf and ht == hf:
        return dict(status="REFUSED", reason=f"FF header equals TT header (nom {hf.get('nom_temperature')} C / {hf.get('nom_voltage')} V)", arcs=len(af))
    if len(at) != len(af):
        return dict(status="REFUSED", reason=f"clock-to-output arcs differ in count (TT {len(at)}, FF {len(af)})", arcs=len(af))
    if len(at) < min_arcs:
        return dict(status="UNCHECKED", reason=f"{len(at)} clock-to-output arcs (< {min_arcs}): header test passed, gap not looked at", arcs=len(at))
    gap = statistics.median(f - t for f, t in zip(af, at))
    if gap > -gap_min:
        sha = hashlib.sha256(Path(ff_lib).read_bytes()).hexdigest()
        try:
            row = load_allowances(allow_file).get(sha)
        except AllowanceError as e:
            return dict(status="REFUSED", reason=f"allowance file unreadable, no allowance applied ({e}); gap {gap:.1f} ps above -{gap_min:g}",
                        gap_ps=round(gap, 2), arcs=len(at))
        if row:
            return dict(status="ALLOWED", reason=f"gap {gap:.2f} ps allowed by sha256 {sha[:12]}: {row['reason']}", gap_ps=round(gap, 2), arcs=len(at), allowance=row)
        return dict(status="REFUSED", reason=f"clock-to-output median FF - TT = {gap:.1f} ps (a real FF is about -90 ps; refused above -{gap_min:g})",
                    gap_ps=round(gap, 2), arcs=len(at))
    return dict(status="OK", reason="", gap_ps=round(gap, 2), arcs=len(at))


def problem(tt_lib, ff_lib, **kw):
    """None unless REFUSED, then the reason (the form real_views and older callers use)"""
    r = check(tt_lib, ff_lib, **kw)
    return r["reason"] if r["status"] == "REFUSED" else None


if __name__ == "__main__":
    r = check(sys.argv[1], sys.argv[2])
    print(json.dumps({k: v for k, v in r.items() if k != "allowance"}))
    sys.exit(1 if r["status"] == "REFUSED" else 0)
