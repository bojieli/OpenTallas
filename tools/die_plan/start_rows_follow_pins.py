#!/usr/bin/env python3
"""start_rows_follow_pins.py PLAN OUT [--tol-um 0.001] [--plan-root DIR ...] [--receipt R.json]

The START provider rows (clock.landing_network.start_tree.provider.edges) hold the die-frame rectangle of every boundary pin
(src_rect_um for cland_tstart_out / raw reset, dst_rect_um for cland_tstart_in) and start_provider_plan.check compares it with the
plan's landing pin by EXACT equality.  A plan whose landing pins were taken from the counted views (view_taps / plan_pins_from_views:
centres rounded to 3 decimals) therefore fails "boundary pin geometry mismatch" (DIE-QC2 12-22: 64 of 313 rows, max 0.284 nm).

This tool sets the pin-side rectangle of a row to the pin's rectangle AS LOADED (schema.Plan, die frame) when they differ by at most
--tol-um (default 0.001 um = 1 nm, rounding of a view pin centre).  A row that differs by MORE is not rewritten: it is a real move of
the pin, the START tree was solved for another site; it is listed and the tool exits 1 writing nothing.  Stage-side rectangles are
never touched.  OUT is a new file (never the input)."""
import argparse
import hashlib
import json
import math
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

TOL_UM = 0.001


def follow(edges, pin_rect, tol_um=TOL_UM):
    """edges: provider edge rows (modified in place for rows within tol).  pin_rect(part, pin) -> [x0, y0, x1, y1].
    -> (changed rows [(part, pin, delta_um)], refused rows [(part, pin, delta_um)])"""
    changed, refused = [], []
    for e in edges:
        if "part" not in e:
            continue
        key = "dst_rect_um" if e["pin"] == "cland_tstart_in" else "src_rect_um"
        want = [float(v) for v in pin_rect(e["part"], e["pin"])]
        have = e[key]
        if list(have) == want:
            continue
        d = max(math.hypot(have[0] - want[0], have[1] - want[1]), math.hypot(have[2] - want[2], have[3] - want[3]))
        if d <= tol_um:
            e[key] = want
            changed.append((e["part"], e["pin"], d))
        else:
            refused.append((e["part"], e["pin"], d))
    return changed, refused


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("out")
    ap.add_argument("--tol-um", type=float, default=TOL_UM)
    ap.add_argument("--plan-root", action="append", default=[])
    ap.add_argument("--receipt")
    a = ap.parse_args(argv)
    if os.path.exists(a.out) or os.path.abspath(a.out) == os.path.abspath(a.plan):
        print("REFUSED: OUT must be a new file", file=sys.stderr)
        return 2
    import plan_inputs
    import schema
    import start_provider_plan as SP
    if a.plan_root:
        plan_inputs.set_roots(a.plan_root)
    P = schema.Plan(schema.load(a.plan), Path(a.plan))
    raw = json.loads(Path(a.plan).read_text())
    prov = raw["clock"]["landing_network"]["start_tree"]["provider"]
    changed, refused = follow(prov["edges"], lambda part, pin: SP.pin_rect(P, part, pin), a.tol_um)
    rec = dict(plan=a.plan, plan_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(), tol_um=a.tol_um,
               changed=len(changed), max_changed_um=max([c[2] for c in changed], default=0.0), refused=refused,
               rows_without_part=sum(1 for e in prov["edges"] if "part" not in e), edges=len(prov["edges"]),
               out_serialisation="whole plan re-serialised with json.dumps(indent=1): OUT differs from the input in bytes, not in content outside the followed rows")
    if refused:
        for r in refused:
            print("START_ROW_MOVED_TOO_FAR", *r, file=sys.stderr)
        print(f"start_rows_follow_pins: {len(refused)} rows differ by more than {a.tol_um} um, nothing written", file=sys.stderr)
        rc = 1
    else:
        text = json.dumps(raw, indent=1)
        Path(a.out).write_text(text)
        rec["out_sha256"] = hashlib.sha256(text.encode()).hexdigest()
        print(f"start_rows_follow_pins: {len(changed)} rows rewritten (max {rec['max_changed_um']:.6f} um); out sha256 {rec['out_sha256']}")
        rc = 0
    Path(a.receipt or a.out + ".start_rows.receipt.json").write_text(json.dumps(rec, indent=1))
    return rc


if __name__ == "__main__":
    sys.exit(main())
