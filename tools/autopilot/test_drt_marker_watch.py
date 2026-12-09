"""drt_marker_watch.py (R5 rules) + noprog_watchdog.marker_box_pass: positive and negative controls built from the measured t60 A2R numbers"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import drt_marker_watch as M  # noqa: E402
import noprog_watchdog as W  # noqa: E402


def rpt(boxes):
    """boxes = [(x, y, n)]: n markers at (x, y)"""
    out = []
    for x, y, n in boxes:
        for k in range(n):
            out.append("violation type: Metal Spacing\n    srcs: net:a net:b\n    bbox = ( %.3f, %.3f ) - ( %.3f, %.3f ) on Layer M4\n"
                       % (x + (k % 20) * .1, y + (k // 20 % 20) * .1, x + (k % 20) * .1 + .02, y + (k // 20 % 20) * .1 + .02))
    return "".join(out)


def log(totals):
    return "".join("[INFO DRT-0199]   Number of violations = %d.\n" % v for v in totals)


def test_box_peak_counts_a_cluster_across_a_grid_line():
    pts = M.marker_points(rpt([(99.5, 99.5, 600), (100.5, 100.5, 600)]))
    n, org = M.box_peak(pts)
    assert n == 1200 and org[0] <= 99.5 and org[1] <= 99.5


def test_t60_corner_stalls_at_iteration_5_when_totals_do_not_fall():
    tot = [90000, 20000, 9000, 6000, 5200, 4800]
    reps = [(5, 4800, 4429, (10.0, 1150.0))]
    cls, why, rec = M.decide(tot, reps, None, 5.0, 3.0)
    assert cls == "DRT-BOX-STALL" and "4429" in why


def test_box_not_stalled_when_totals_are_collapsing_or_box_small_or_job_young():
    reps = [(5, 4800, 4429, (10.0, 1150.0))]
    assert M.decide([90000, 20000, 9000, 6000, 9500, 4800], reps, None, 5.0, 3.0)[0] is None     # fell 49 % in the last iteration
    assert M.decide([90000, 20000, 9000, 6000, 5200, 4800], [(5, 4800, 900, (0.0, 0.0))], None, 5.0, 3.0)[0] is None
    assert M.decide([90000, 20000, 9000, 6000, 5200, 4800], reps, None, 2.0, 3.0)[0] is None
    assert M.decide([90000, 20000, 9000, 6000, 5200, 4800], [(2, 4800, 4429, (0.0, 0.0))], None, 5.0, 3.0)[0] is None   # before iteration 3


def test_two_reports_same_box_stall_and_cleared_box_does_not():
    tot = [90000] + [5000] * 14
    assert M.decide(tot, [(5, 4800, 4429, (10.0, 1150.0)), (10, 3148, 3095, (20.0, 1160.0))], None, 9.0, 3.0)[0] == "DRT-BOX-STALL"
    assert M.decide(tot, [(5, 4800, 4429, (10.0, 1150.0)), (10, 3148, 90, (20.0, 1160.0))], None, 9.0, 3.0)[0] is None
    assert M.decide(tot, [(5, 4800, 4429, (10.0, 1150.0)), (10, 3148, 3095, (900.0, 60.0))], None, 9.0, 3.0)[0] is None     # moved elsewhere


def test_flat_ten_iterations_needs_setup_outside_the_gate():
    tot = [5000, 800, 300, 120, 40, 28] + [28, 28, 29, 28, 28, 28, 28, 28, 28, 28]
    assert M.decide(tot, [], -80.0, 9.0, 3.0)[0] == "DRT-FLAT-STALL"
    assert M.decide(tot, [], -10.0, 9.0, 3.0)[0] is None                    # setup passes the gate: never cancelled
    assert M.decide(tot, [], None, 9.0, 3.0)[0] is None                     # unmeasured setup
    assert M.decide([5000, 800, 300, 120, 40, 30] + [4, 4, 4, 4, 4, 4, 4, 4, 4, 4], [], -80.0, 9.0, 3.0)[0] is None     # <= 5 markers: ECO territory
    assert M.decide([5000, 800, 300, 120, 40, 30] + [28, 20, 14, 10, 9, 8, 7, 7, 7, 7], [], -80.0, 9.0, 3.0)[0] is None   # still gaining


def _kit(tmp, name, tot, reports):
    lg = os.path.join(tmp, name, "run/logs/asap7/d/base")
    rp = os.path.join(tmp, name, "run/reports/asap7/d/base")
    os.makedirs(lg)
    os.makedirs(rp)
    with open(os.path.join(lg, "5_2_route.tmp.log"), "w") as f:
        f.write(log(tot))
    for it, boxes in reports.items():
        with open(os.path.join(rp, "5_route_drc.rpt-%d.rpt" % it), "w") as f:
            f.write(rpt(boxes))
    return os.path.join(lg, "5_2_route.tmp.log")


def test_pass_sets_verdict_and_spares_exempt_rows(tmp_path):
    tot = [90000, 20000, 9000, 6000, 5200, 4800]
    lg = _kit(str(tmp_path), "k1", tot, {5: [(10, 1150, 1500), (400, 200, 40)]})
    base = dict(stage="5_2_route", log=lg, verdict="PROGRESS", why="", age_h=6.0, kit=str(tmp_path / "k1"), work=str(tmp_path / "k1"), container="x", type="t60", prio="")
    rows = [dict(base), dict(base, prio="plan"), dict(base, age_h=1.0), dict(base, verdict="KEEP"), dict(base, stage="4_1_cts")]
    W.marker_box_pass(rows, 1e9, off=str(tmp_path / "none"))
    assert [r["verdict"] for r in rows] == ["DRT-BOX-STALL", "PROGRESS", "PROGRESS", "KEEP", "PROGRESS"]
    assert rows[0]["verdict"] in W.BAD_VERDICTS
    off = tmp_path / "off"
    off.write_text("")
    rows = [dict(base)]
    W.marker_box_pass(rows, 1e9, off=str(off))
    assert rows[0]["verdict"] == "PROGRESS"


def test_decide_cancels_a_stalled_unit_only_after_an_earlier_report(monkeypatch):
    monkeypatch.setenv("OT_NOPROG_BOX_CANCEL", "1")
    r = dict(unit="u1", key="c|k", verdict="DRT-BOX-STALL", kit="/srv/opentallas-scratch2/claude/x/kit", container="c", why="w")
    assert W.decide([dict(r)], {}, 1e9, True) == []                                   # first pass only lists it
    assert W.decide([dict(r)], {"c|k": 1e9 - 3 * W.MIN_REPORT_AGE_S}, 1e9, True) == ["u1"]


def test_box_stall_is_report_only_by_default(monkeypatch):
    monkeypatch.delenv("OT_NOPROG_BOX_CANCEL", raising=False)
    r = dict(verdict="DRT-BOX-STALL", unit="u1", key="c|k", container="c", kit="/x", stage="5_2_route")
    assert W.decide([dict(r)], {"c|k": 1.0}, 1e9, True) == []
