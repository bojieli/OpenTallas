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
  python3 -I view_eol_lint.py extend IN OUT     opt-in: own-wire OBS chains of any length move into their signal pin (M4/M5)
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


def extend(lef_in, lef_out, layers=("M4", "M5")):
    """PIN-EXTEND 11-29 (S81 col_h9_r2 DRT stall: 960+ constant M4/M5 Lef58EolKeepOut on ot_s81_cfg7_seq / dsfd_node_NNfu, own-wire OBS
    stubs 0.095-0.115 um long, i.e. longer than EOL_CLEAR so pin_eol_findings passes them): move into each signal pin the whole
    chain of same-layer OBS rects that continue it (touch along the track, overlap it in the narrow axis including 12 nm jogs, no wider than the pin).  Exact metal only:
    rects move from OBS to PIN, none is added or removed.  Opt-in (a view row); the lint predicate and the gates are unchanged.
    Measured with view_probe.py: cfg7_seq 155 EOL + 4 short -> 0..4, NNfu 249 EOL -> 0.  -> report"""
    lines = Path(lef_in).read_text().split("\n")
    _, obs_start, obs, _, (W, H) = AE.K._parse("\n".join(lines))
    big = W * H * 1e6 / 2
    pins, cur, sig, lay = [], None, False, None
    for i, ln in enumerate(lines[:obs_start]):
        s = ln.strip()
        if s.startswith("PIN "):
            cur, sig = s.split()[1], False
        elif s.startswith("USE "):
            sig = s.rstrip(" ;").split()[1] == "SIGNAL"
        elif s.startswith("LAYER "):
            lay = s.split()[1]
        m = AE._RECT.match(ln)
        if m and cur and sig and lay in layers:
            pins.append((cur, lay, tuple(AE._nm(v) for v in m.groups()), i))
    free = {L: {q for q in obs.get(L, []) if (q[2] - q[0]) * (q[3] - q[1]) <= big} for L in layers}
    moved, ins, owners = set(), {}, set()
    for pin, L, r, i in pins:
        horiz = (r[2] - r[0]) >= (r[3] - r[1])
        n0, n1 = (1, 3) if horiz else (0, 2)
        wire = [q for q in free[L] if q[n1] - q[n0] <= r[n1] - r[n0]]      # wire-like: no wider than the pin (blockage stays)
        chain = [r]
        for c in chain:                                  # grows while iterating: transitive closure
            for q in wire:
                if (L, q) not in moved and q[n0] < c[n1] and q[n1] > c[n0] and q[n0 ^ 1] <= c[n1 ^ 1] and q[n1 ^ 1] >= c[n0 ^ 1]:
                    moved.add((L, q))
                    owners.add(pin)
                    chain.append(q)
                    ins.setdefault(i, []).append(q)
    out, lay = [], None
    for j, ln in enumerate(lines):
        if j > obs_start:
            s = ln.strip()
            if s.startswith("LAYER "):
                lay = s.split()[1]
            m = AE._RECT.match(ln)
            if m and (lay, tuple(AE._nm(v) for v in m.groups())) in moved:
                continue
        out.append(ln)
        for q in ins.get(j, []):
            out.append("        RECT  %.3f %.3f %.3f %.3f ;" % tuple(v / 1000 for v in q))
    Path(lef_out).write_text("\n".join(out))
    return dict(moved=len(moved), pins=len(owners))


def main(argv):
    if len(argv) == 3 and argv[0] == "extend":
        print(json.dumps(dict(lef=argv[2], **extend(argv[1], argv[2]))))
        return 0
    if len(argv) < 2 or argv[0] not in ("check", "enforce"):
        print(__doc__)
        return 2
    rc = 0
    for f in argv[1:]:
        if argv[0] == "check":
            import kit_preflight as KP      # lazy: one implementation of the free-stub rule (kit_preflight is self contained)
            n = m5_count(f)
            bad, sig = KP.lef_free_stub_pins(Path(f).read_text(errors="replace"))
            print(json.dumps(dict(lef=f, m5_eol_pins=n, free_stub_pins=bad, signal_pins=sig, findings=lint(f))))
            rc |= 1 if n or KP.free_stub_refused(bad, sig) else 0
        else:
            r = enforce(f)
            print(json.dumps(dict(lef=f, **r)))
            rc |= 1 if r["verdict"] == "EOL-REMAINS" else 0
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
