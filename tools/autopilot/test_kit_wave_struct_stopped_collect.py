"""COL-CREDIT 12-07: a unit killed by a structural stop placed during its run is CANCELLED, not a failure; a real failure or an older stop is not hidden."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_wave as K


def st(ts):
    return {"struct_stops": {"k": {"die": "s81", "item": "col_a", "carry": True, "ts": ts, "verdict": "STRUCTURAL", "owner": "L", "why": "w"}}}


REC = dict(die="s81", item="col_a", started=100.0, block_sha="abc")
KILLED = dict(stage="src_manifest", tail="x\nrun-item ended while RUNNING at stage src_manifest (driver killed or lost)")


def test_killed_by_a_stop_placed_during_the_run():
    assert K.stopped_by_struct(st(150.0), REC, KILLED)["owner"] == "L"
    assert K.stopped_by_struct(st(150.0), REC, dict(stage="place", tail="make: *** Error 143"))


def test_real_failures_older_stops_and_unstopped_rows_stay_failures():
    assert K.stopped_by_struct(st(150.0), REC, dict(stage="gen", tail="ValueError: bad pin")) is None
    assert K.stopped_by_struct(st(50.0), REC, KILLED) is None          # stop older than the attempt (a forced launch that died)
    assert K.stopped_by_struct({"struct_stops": {}}, REC, KILLED) is None
    assert K.stopped_by_struct(st(150.0), dict(REC, item="col_b"), KILLED) is None
