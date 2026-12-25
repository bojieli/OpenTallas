#!/usr/bin/env python3
"""CLOCK-LEAF 12-19: credit a re-signed ECO only if it is not worse than the counted record.

    python3 -I signoff_compare.py COUNTED_signoff.json NEW_signoff.json     exit 0 PASS, 1 FAIL, 2 unreadable/incomplete

Four numbers, read from the sign-off records (checks.setup_tt.wns_ps, checks.hold_ff.wns_ps, checks.drc.count, internal_hold.wns_ps):
  TT setup  not worse than the counted record by more than 1.0 ps   (new - counted >= -1.0)
  FF hold   not worse                                                (new >= counted)
  DRC       0
  internal FF hold >= 0
A missing number is never a pass: the verdict is INCOMPLETE (exit 2)."""
import json
import sys
from pathlib import Path

TT_TOL_PS = 1.0


def numbers(rec):
    C = rec.get("checks") or {}
    g = lambda *k: _dig(C, k)          # noqa: E731
    return dict(tt_ps=g("setup_tt", "wns_ps"), hold_ps=g("hold_ff", "wns_ps"), drc=g("drc", "count"),
                internal_ff_ps=_dig(rec, ("internal_hold", "wns_ps")))


def _dig(d, keys):
    for k in keys:
        if not isinstance(d, dict):
            return None
        d = d.get(k)
    return d


def compare(counted, new):
    c, n = numbers(counted), numbers(new)
    ih = new.get("internal_hold")
    if isinstance(ih, dict) and ih.get("complete") is not True:          # an incomplete census with a positive number proves nothing
        return dict(verdict="INCOMPLETE", missing=["new.internal_hold.complete"], counted=c, new=n)
    miss = ["counted." + k for k in ("tt_ps", "hold_ps") if c[k] is None] + ["new." + k for k in n if n[k] is None]
    if miss:
        return dict(verdict="INCOMPLETE", missing=miss, counted=c, new=n)
    why = []
    if round(n["tt_ps"] - c["tt_ps"], 6) < -TT_TOL_PS:
        why.append("TT setup %.2f is worse than counted %.2f by more than %.1f ps" % (n["tt_ps"], c["tt_ps"], TT_TOL_PS))
    if n["hold_ps"] < c["hold_ps"]:
        why.append("FF hold %.2f is worse than counted %.2f" % (n["hold_ps"], c["hold_ps"]))
    if n["drc"] != 0:
        why.append("DRC %s is not 0" % n["drc"])
    if n["internal_ff_ps"] < 0:
        why.append("internal FF hold %.2f < 0" % n["internal_ff_ps"])
    return dict(verdict="FAIL" if why else "PASS", why=why, counted=c, new=n,
                tt_delta_ps=round(n["tt_ps"] - c["tt_ps"], 3), hold_delta_ps=round(n["hold_ps"] - c["hold_ps"], 3))


def main(argv=None):
    a = list(argv if argv is not None else sys.argv[1:])
    if len(a) != 2:
        print(__doc__)
        return 2
    try:
        r = compare(json.loads(Path(a[0]).read_text()), json.loads(Path(a[1]).read_text()))
    except (OSError, ValueError) as e:
        print(json.dumps(dict(verdict="INCOMPLETE", why=repr(e)[:160])))
        return 2
    print(json.dumps(r))
    return {"PASS": 0, "FAIL": 1}.get(r["verdict"], 2)


if __name__ == "__main__":
    sys.exit(main())
