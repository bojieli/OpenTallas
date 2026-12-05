#!/usr/bin/env python3
"""plan_htree_event: adopt clock arm D (plan clock.htree) for named types of a die plan; one plan event, nothing else changes.

    python3 -I plan_htree_event.py --plan in.json --out out.json --types colA,colB [--trunk-tt 1137.5 --trunk-ff 895.5 --window 22]

OWNER 2026-12-04 ("yes, approve now"): the S81 column clock contract is one feed pin per region + H-tree trunk.  Only the listed
types get the knob (variant volume stays off: list the exact representative type names, never a pattern).  The event refuses a
type that is not in the plan, validates the structure, and records the vclk re-base (base + trunk per corner) in clock.htree.note
and in the printed summary.  Defaults = the measured arm D (col_h9_r1 pv0bab1162): TT trunk 1137.5, padded spread 21.7 -> window 22;
FF trunk is ASSUMED (895.5 = the 1260 ps vclk the REDESIGN-COL probe used) until a trunk-routed FF measurement replaces it.
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import schema  # noqa: E402


def apply(raw, types, trunk_tt, trunk_ff, window, ff_basis="assumed", feed_pin="clkr", note=None):
    missing = [t for t in types if t not in raw["partition_types"]]
    if missing:
        raise ValueError(f"types not in the plan: {missing}")
    if "htree" in raw["clock"]:
        raise ValueError("plan already has clock.htree (edit it by hand: one event per adoption)")
    h = dict(types=sorted(types), trunk_tt_ps=trunk_tt, trunk_ff_ps=trunk_ff, trunk_ff_basis=ff_basis, window_ps=window,
             feed_pin=feed_pin)
    out = json.loads(json.dumps(raw))
    out["clock"]["htree"] = h
    errs = schema.validate_structure(out)
    if errs:
        raise ValueError("plan invalid after the event: " + "; ".join(errs[:3]))
    import gen_phys
    P = schema.Plan(out)
    rows = []
    for t in sorted(types):
        ib = gen_phys.insertion_binding(P, t)
        rows.append(dict(type=t, base_tt=ib["tap_tt"], base_ff=ib["tap_ff"], vclk_tt=ib["tt"], vclk_ff=ib["ff"]))
    h["note"] = note or ("CLK-ARMD-ADOPT: clock arm D (OWNER 2026-12-04); vclk re-based "
                         + "; ".join(f"{r['type']}: TT {r['base_tt']:g}->{r['vclk_tt']:g}, FF {r['base_ff']:g}->{r['vclk_ff']:g}"
                                     for r in rows) + f"; FF trunk {ff_basis}")
    return out, rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--plan", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--types", required=True, help="comma list of EXACT type names")
    ap.add_argument("--trunk-tt", type=float, default=1137.5)
    ap.add_argument("--trunk-ff", type=float, default=895.5)
    ap.add_argument("--window", type=float, default=22.0)
    ap.add_argument("--ff-basis", choices=["assumed", "measured"], default="assumed")
    a = ap.parse_args(argv)
    raw = json.loads(Path(a.plan).read_text())
    out, rows = apply(raw, a.types.split(","), a.trunk_tt, a.trunk_ff, a.window, a.ff_basis)
    Path(a.out).write_text(json.dumps(out))
    print(json.dumps(dict(out=a.out, rebase=rows), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
