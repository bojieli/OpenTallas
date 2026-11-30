"""COORD 11-29 evening: an INFRA end (queue class INFRA / infra-stopped exit 143) never counts toward CAUSE-CAP; a design failure still caps."""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


def rec(item, q_class="INFRA", q_reason="infra-stopped: exit 143, no OOM line in the run logs: stopped from outside", cls="", block="b1"):
    return {"item": item, "attempt": 2, "status": "ENQUEUED", "q_status": "FAIL", "stage": "geom", "q_class": q_class, "class": cls,
            "reason": "", "q_reason": q_reason, "block_sha": block, "updated": time.time()}


def test_queue_infra_class_is_no_cause():
    assert KW.cause_key(rec("slw_hc1__cl3449ea95")) == ""
    assert KW.cause_key(rec("slw_hc1__cl3449ea95", q_class="")) == ""          # infra-<kind>: queue reason alone


def test_infra_stops_never_hold():
    cfg, st = {"dies": {"qwen_compute": {}}}, {}
    for it in ("slw_hc1__cl68f9248e__cle683a076", "slw_hc1__cl3449ea95", "slw_hc1__cl3449ea95"):
        assert KW.cause_cap_held(cfg, st, "qwen_compute", rec(it)) == ""
    assert not st.get("cause_retries")


def test_design_failure_still_caps():
    cfg, st = {"dies": {"qwen_compute": {}}}, {}
    r = lambda it: rec(it, q_class="FLOW", cls="FLOW", q_reason="kit_topology: ValueError: packed exact bank 7")
    assert KW.cause_cap_held(cfg, st, "qwen_compute", r("slw_hc1__cl3449ea95")) == ""
    assert KW.cause_cap_held(cfg, st, "qwen_compute", r("slw_hc1__cl68f9248e")).startswith("CAUSE-CAP")
