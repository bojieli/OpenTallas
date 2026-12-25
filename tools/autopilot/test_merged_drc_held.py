"""COORD 12-03: a database held as a known defect is dropped from the merged-DRC queue."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import merged_drc_queue as Q  # noqa: E402


def test_known_defect_holds_leave_the_queue_pending_checks_stay():
    text = ("h:/k/a/signoff/\tHOLD\tKNOWN-DEFECT[C-PG]: col_x unpowered\n"
            "h:/old/\tHOLD\tKNOWN-DEFECT[C-HOLD]: col_y exact ODB ba242379c679 fails\n"
            "h:/p/\tHOLD\tPENDING-CHECK: held until a merged DRC\n"
            "h:/c/\tCLEARED\tKNOWN-DEFECT[C-PG]: old\n")
    u = lambda where, sha="00000000aa", el="col_x": dict(where=where, odb_sha=sha, element=el)
    assert Q.held(u("h:/k/a/signoff"), text)
    assert Q.held(u("-", "ba242379c679", "col_y"), text)
    assert not Q.held(u("-", "ba242379c679", "col_z"), text)
    assert not Q.held(u("h:/k/ab/signoff"), text)
    assert not Q.held(u("h:/p"), text) and not Q.held(u("h:/c"), text)
