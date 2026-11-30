#!/usr/bin/env python3
"""view_eol_lint: view-publish-time abstract QA (TOOL-VIEWLINT, FABLE-TOOLING-R2 N1, COORD 11-28).
Commercial abstract / LEF QA runs when the abstract is WRITTEN.  The predicate and the repair are view_eol_rule's (the same rule kit_preflight col_view_eol
applies to every staged macro view), on M4 and M5.
    lint(path)                  -> {layer: {pins}}
    m5_count(path)              -> int
    enforce(path)               -> {verdict OK|FIXED|EOL-REMAINS, before, after, moved (rects added), changed}; rewrites `path` only when the repair clears it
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
import view_eol_rule as VR  # noqa: E402

GATE = ("M4", "M5")


def lint(path, layers=None):
    """view_eol_rule per layer: {layer: {pins: n}}"""
    got = VR.summary(Path(path).read_text(errors="replace"))
    return {L: dict(pins=n) for L, n in got.items() if layers is None or L in layers}


def m5_count(path):
    return sum(v["pins"] for v in lint(path, ("M5",)).values())


def _gate_n(f, gate):
    return sum(v["pins"] for L, v in f.items() if L in gate)


def enforce(path, gate=GATE):
    """check `path`; repair it in place with view_eol_rule.fix_text (obstruction rects added, no pin or existing rect touched); -> report.
    OT_VIEWEOL=off disables (verdict OK, nothing read).  A view that still fails after the repair is left byte-identical (EOL-REMAINS)."""
    if os.environ.get("OT_VIEWEOL", "") == "off":
        return dict(verdict="OK", before={}, after={}, moved=0, changed=False, note="OT_VIEWEOL=off")
    path = Path(path)
    before = lint(path)
    if not _gate_n(before, gate):
        return dict(verdict="OK", before=before, after=before, moved=0, changed=False)
    new, rep = VR.fix_text(path.read_text())
    after = {L: dict(pins=n) for L, n in rep["after"].items()}
    if _gate_n(after, gate):
        return dict(verdict="EOL-REMAINS", before=before, after=after, moved=0, changed=False)
    path.write_text(new)
    return dict(verdict="FIXED", before=before, after=after, moved=rep["added"], changed=True)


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
            got = lint(f)
            print(json.dumps(dict(lef=f, findings=got)))
            rc |= 1 if got else 0
        else:
            r = enforce(f)
            print(json.dumps(dict(lef=f, **r)))
            rc |= 1 if r["verdict"] == "EOL-REMAINS" else 0
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
