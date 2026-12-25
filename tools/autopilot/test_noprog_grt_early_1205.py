"""P3-OVERFLOW 12-05: a GRT plateau before extra iteration 35 is not cancel evidence (converging S81 column runs fell only after iteration 25)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import noprog_watchdog as nw

P3 = [(5, 109967), (10, 2144), (15, 1817), (20, 1793)]          # col_h9_r0_p3 pv8d734760 at its cancel
LATE = [(25, 880), (30, 878), (35, 875), (40, 883)]


def row(rounds, **k):
    r = {"kind": "grt", "age_h": 9.0, "verdict": nw.GRT_LABEL, "why": "DESIGN-FAIL: overflow", "grt_ovf": rounds[-1][1], "grt_flat": "flat",
         "grt_early": nw.grt_early(rounds), "kit": "/s/kit-wave/s81/ev/items/col/attempt_1/gen/col", "type": "col", "ident": "dpkit-col", "prio": ""}
    r.update(k)
    return r


def test_grt_early_bounds():
    assert nw.grt_early(P3)
    assert not nw.grt_early(LATE)
    assert not nw.grt_early([(10, 49154), (15, 49154)])           # hopeless overflow keeps the old rule
    assert not nw.grt_early(P3, "[WARNING GRT-0273] x")
    assert not nw.grt_early([]) and not nw.grt_early([(10, 0)])


def test_no_cancel_evidence_before_round_35():
    r = row(P3)
    assert nw.grt_flat_candidate(r) == ""
    assert nw.grt_unsignable_evidence(r) is None
    assert nw.design_fail_evidence(r, {"first": 0.0, "ov0": 1793.0}, 1e6) == ""


def test_cancel_evidence_unchanged_after_round_35():
    r = row(LATE)
    assert nw.grt_flat_candidate(r) == "flat"
    assert nw.grt_unsignable_evidence(r)
    assert nw.design_fail_evidence(r, {"first": 0.0, "ov0": 883.0}, 1e6)
