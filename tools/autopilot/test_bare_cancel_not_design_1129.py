"""COORD 11-29 (S81 integrator): a bare `ot-run --cancel --reason design` is no design verdict; a measured cancel mark still is."""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402

BARE = ("cancelled: ot-run: interrupted (signal 15 from pid 38501 (/usr/bin/python3 /srv/x/rt/59deba30ed38/tools/fleet/ot-run --cancel "
        "oth-ubuntu-1197384-1795968387 --reason design; parent bash)")


def rec(q_reason, cls="QUEUE-CANCELLED", q_class=""):
    return {"item": "col_h10_r1__t1__cld01bb4ae", "attempt": 1, "status": "CANCELLED", "q_status": "CANCELLED", "class": cls, "q_class": q_class,
            "reason": "queue job c692cff30908 cancelled: " + q_reason, "q_reason": q_reason, "updated": time.time()}


def test_bare_design_cancel_is_not_design():
    assert KW._rec_design_class(rec(BARE)) == ""


def test_measured_cancel_marks_stay_design():
    for mark in ("CANCEL-UNSIGNABLE: >3 h, TT setup -812.4 ps", "CANCEL-DESIGN: GRT overflow 3.1%", "CANCEL-PLATEAU: TNS flat 4 h"):
        assert KW._rec_design_class(rec(mark + "; " + BARE)), mark
    assert KW._rec_design_class(rec(BARE, q_class="ROUTING")) == "ROUTING"
