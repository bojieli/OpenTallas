#!/usr/bin/env python3
"""ck arrival check of the one-clock capc5r (ot_s81sl_capc5r_1ck).

Its sign-off SDC times the block against vclk 498.0 TT / 395.77 FF with the ck pin at 8 / 6.27. That is only true if the
slice flops it talks to are clocked 490.0 TT / 389.5 FF AFTER the edge reaches the block's ck pin. STA of the block
cannot see the die: raising vclk makes the output checks pass whether that clock exists or not. So sign-off needs a
measured record of the built clocks; without one it FAILS.

The requirement is this difference, not a tap offset: the die ck tap it needs is (slice block insertion) - (difference),
e.g. -240 / -187 if slice flops sit 250 / 202.5 after an ordinary tap, -40 / -25 if they sit 450 / 364.5 after it.

No slice flop may be earlier than nominal: the listed slice input min delays (slice_obligations.json) are computed at
nominal, and an earlier launch costs block input hold ps for ps. So the record gives the earliest and the latest of the
slice flops that talk to the block.

Record <kit>/capc5r_ck_tap_record.json:
  {"slice_flop_clock_minus_ck_pin_ps": {"TT": {"earliest": <num>, "latest": <num>}, "FF": {...}},
   "die_clock_report": "<file beside the record>", "die_clock_report_sha256": "<sha256>"}

  capc5r_ck_tap.py KITDIR     exit 0 PASS, 2 FAIL
"""
import hashlib
import json
import math
import re
import sys
from pathlib import Path

RECORD = "capc5r_ck_tap_record.json"
KEY = "slice_flop_clock_minus_ck_pin_ps"
NOMINAL = {"TT": 490.0, "FF": 389.5}
# latest flop: smallest output hold slack at nominal (input setup allows more: 555.0 / 564.8 with the listed delays).
OVER_BY = {"TT": 491.7, "FF": 453.4}
MARK = "OT_CAPC5R_1CK_OBLIGATIONS"


def applies(design, sdc_texts=()):
    """the ECO database keeps the old design name, so a single-ck SDC marks the one-clock block too."""
    d = str(design or "")
    if not d.startswith("ot_s81sl_capc5r"):
        return False
    if d.endswith("_1ck"):
        return True
    return any(MARK in t or re.search(r"create_clock[^\n]*get_ports\s*\{?\s*ck\s*\}?\s*\]", t) for t in sdc_texts)


def check(kit):
    """-> dict(verdict PASS | FAIL, reason, ...)"""
    def fail(why):
        return dict(verdict="FAIL", reason=why, nominal_ps=NOMINAL)
    if not kit:
        return fail("ck clock NOT BUILT / not shown: no kit, so no die clock record")
    p = Path(kit) / RECORD
    if not p.is_file():
        return fail(f"ck clock NOT BUILT / not shown: no {RECORD} in the kit (needs slice flop clock - ck pin = TT "
                    f"{NOMINAL['TT']:g} / FF {NOMINAL['FF']:g} ps)")
    try:
        r = json.loads(p.read_text())
        vals = {c: {k: float(r[KEY][c][k]) for k in ("earliest", "latest")} for c in NOMINAL}
        rep = p.parent / r["die_clock_report"]
        if hashlib.sha256(rep.read_bytes()).hexdigest() != r["die_clock_report_sha256"]:
            return fail("die clock report does not match the record's sha256")
    except (OSError, KeyError, TypeError, ValueError) as e:
        return fail(f"unreadable {RECORD}: {e!r}")
    for c, v in vals.items():
        lo, hi = NOMINAL[c], NOMINAL[c] + OVER_BY[c]
        if not (math.isfinite(v["earliest"]) and math.isfinite(v["latest"])
                and lo - 1e-9 <= v["earliest"] <= v["latest"] <= hi + 1e-9):
            return fail(f"slice flop clock - ck pin {c} earliest {v['earliest']:g} / latest {v['latest']:g} ps "
                        f"not within [{lo:g}, {hi:g}]")
    return dict(verdict="PASS", nominal_ps=NOMINAL, measured_ps=vals)


if __name__ == "__main__":
    res = check(sys.argv[1] if len(sys.argv) > 1 else None)
    print("CAPC5R_CK_TAP " + json.dumps(res))
    sys.exit(0 if res["verdict"] == "PASS" else 2)
