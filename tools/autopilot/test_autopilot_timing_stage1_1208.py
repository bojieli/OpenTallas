"""OWNER 12-08: a timing-only failure never fails stage 1 (38 S81 rows sat at routed-not-signed)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import autopilot as AP  # noqa: E402

T = ["setup_tt: FAIL WNS -173.36 ps < -42 (P_die 833 ps)", "hold_ff: FAIL WNS -97.87 ps < 0"]


def so(reasons, **kw):
    return dict(signoff=dict(dict(verdict="NOT SIGNED", reasons=reasons, fails=[r.split(":")[0] for r in reasons], tt_wns=-173.36, ff_wns=-97.87, drc=0), **kw))


def test_timing_only_is_stage1_routed():
    cls, kind, why = AP.classify(so(T), {})
    assert (cls, kind) == ("ROUTED", "stage1") and "stage 2" in why


def test_anything_else_still_fails():
    for extra in ("drc: FAIL 4", "short_scan: NOT RUN (ERROR: no readable scan report (rc 1))", "pg_connectivity: FAIL"):
        assert AP.classify(so(T + [extra]), {})[0] == "STRUCTURAL"
    assert AP.classify(so(["setup_tt: NOT RUN", "hold_ff: NOT RUN"]), {})[0] == "STRUCTURAL"
    assert AP.classify(so(T, drc=3), {})[0] != "ROUTED"
    assert AP.timing_only([]) is False
    # a route whose copy back failed is not at the kit path: not stage 1 yet
    assert AP.classify(so(T), {"publish_return": {"reason": "x"}})[0] != "ROUTED"
