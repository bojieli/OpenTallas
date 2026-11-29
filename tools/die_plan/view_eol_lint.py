#!/usr/bin/env python3
"""view_eol_lint: view-publish-time abstract QA (TOOL-VIEWLINT, FABLE-TOOLING-R2 N1, COORD 11-28).

Commercial abstract / LEF QA runs when the abstract is WRITTEN: every signal pin shape must clear same-layer OBS by the line-end
keep-out (the DRT Lef58EolKeepOut class).  Here the same check used to run only at kit preflight (kit_preflight.col_view_eol), after
gen, so a bad view reached 60 plan types before a kit refused it (C-POROUS-VIEW-EOL-STALL).  This module is the one shared rule:

  PREDICATE (settled 11-29, S81-INT-R3-T31): `lint()` is abstract_exact.pin_eol_findings (own-wire OBS stub ending < EOL_CLEAR past the pin
  line end, or a separate same-layer OBS inside EOL_CLEAR beyond a line end; EOL_CLEAR M4/M5 0.048 um, M6/M7 0.064 um).  The ACCEPTANCE
  metric is the kit_preflight col_view_eol count = that predicate restricted to M5 (`m5_count`).  The two disagreed on 11 of 107 c085 views
  only because pin_eol_findings reports M4-M7 while the preflight counts M5; M5 counts are equal on every view (crs4 1179, ba0 217, ba1 134,
  xrt3 79, xrt1 35, capc5r 3, su_smc 2, seq_bfp 1).  M4/M6/M7 findings are reported, never gating (no DRT evidence yet).
  REPAIR: abstract_exact.pin_eol_fix (the stub is that pin's own metal: moved from OBS into the pin).  A separate-OBS finding is not
  touched (it may be real foreign metal) and keeps the view out: verdict EOL-REMAINS.

    lint(path)                  -> {layer: {pins, shapes, example}}
    m5_count(path)              -> int (acceptance metric)
    enforce(path, gate=("M5",)) -> {verdict OK|FIXED|EOL-REMAINS, before, after, moved, changed}; rewrites `path` in place only when a
                                   repair is needed and applied.  Never touches a view that is already clean (byte-identical).
  python3 -I view_eol_lint.py check LEF...      rc 1 when any LEF has gate-layer findings
  python3 -I view_eol_lint.py enforce LEF...    in place repair + verdict rows
"""
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_exact as AE  # noqa: E402

GATE = ("M5",)


def lint(path, layers=None):
    return AE.pin_eol_findings(path) if layers is None else AE.pin_eol_findings(path, layers)


def m5_count(path):
    return sum(v["pins"] for L, v in lint(path, ("M5",)).items())


def _gate_n(f, gate):
    return sum(v["pins"] for L, v in f.items() if L in gate)


def enforce(path, gate=GATE):
    """check `path`; repair own-wire stubs in place; -> report.  OT_VIEWEOL=off disables (verdict OK, nothing read)."""
    if os.environ.get("OT_VIEWEOL", "") == "off":
        return dict(verdict="OK", before={}, after={}, moved=0, changed=False, note="OT_VIEWEOL=off")
    path = Path(path)
    before = lint(path)
    if not _gate_n(before, gate):
        return dict(verdict="OK", before=before, after=before, moved=0, changed=False)
    fd, tmp = tempfile.mkstemp(prefix=path.name + ".", suffix=".viewlint", dir=str(path.parent))
    os.close(fd)
    try:
        rep = AE.pin_eol_fix(path, tmp, tuple(AE.STALE_LAYERS))
        after = rep["after"]
        changed = rep["moved"] > 0
        if changed:
            os.replace(tmp, path)
            tmp = None
    finally:
        if tmp and os.path.exists(tmp):
            os.unlink(tmp)
    verdict = "EOL-REMAINS" if _gate_n(after, gate) else "FIXED"
    return dict(verdict=verdict, before=before, after=after, moved=rep["moved"], changed=changed)


def main(argv):
    if len(argv) < 2 or argv[0] not in ("check", "enforce"):
        print(__doc__)
        return 2
    rc = 0
    for f in argv[1:]:
        if argv[0] == "check":
            n = m5_count(f)
            print(json.dumps(dict(lef=f, m5_eol_pins=n, findings=lint(f))))
            rc |= 1 if n else 0
        else:
            r = enforce(f)
            print(json.dumps(dict(lef=f, **r)))
            rc |= 1 if r["verdict"] == "EOL-REMAINS" else 0
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
