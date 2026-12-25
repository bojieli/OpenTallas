"""relay_mid.tcl THIN (opt-in OT_RELAY_MID_FIT_THIN_FF=N; S81-STATION-R3 12-03): col_h9_r0_p3 u_y_es_p1_0 (2 flops) took a
20-um ring seat away from its line while the 20.5-um band on the line fit it at the 10-um margin (585-um next leg).  Here two
stacked macros on a source-sink line leave a 48-um slit (31 um between the 8.64-um halos): default FIT takes a 20-um ring seat beside them, THIN the slit.
Needs docker + openroad/orfs:asap7lock (skipped otherwise).   python3 -m pytest -q tools/die_plan/test_relay_mid_fit_thin.py"""
import test_relay_mid_fit as F

SLIT = (676.0, 724.0)


def _run(monkeypatch, env):
    monkeypatch.setattr(F, "LEF", F.LEF.replace("SIZE 100 BY 200", "SIZE 40 BY 136").replace("RECT 0 0 100 200", "RECT 0 0 40 136"))
    tcl = F.TCL.replace('if {$n eq "m1"} { $i setLocation [expr {600 * $u}] [expr {600 * $u}]',
                        'if {$n eq "m1"} { $i setLocation [expr {700 * $u}] [expr {540 * $u}]')
    tcl = tcl.replace('{ $i setLocation [expr {740 * $u}] [expr {600 * $u}]', '{ $i setLocation [expr {700 * $u}] [expr {712 * $u}]')
    assert tcl != F.TCL
    monkeypatch.setattr(F, "TCL", tcl)
    return F._run(env)


def test_default_takes_the_ring_seat(monkeypatch):
    out, pos, blk = _run(monkeypatch, {"OT_RELAY_MID_FIT": "1"})
    assert " ring " in out and " margin 20.0 um" in out, out[-2000:]
    assert not any(SLIT[0] <= y < SLIT[1] and 700 <= x <= 740 for x, y in pos)


def test_thin_takes_the_line_slit(monkeypatch):
    out, pos, blk = _run(monkeypatch, {"OT_RELAY_MID_FIT": "1", "OT_RELAY_MID_FIT_THIN_FF": "64"})
    assert " line " in out and (" margin 10.0 um" in out or " margin 5.0 um" in out), out[-2000:]
    assert all(SLIT[0] + 13.6 <= y <= SLIT[1] - 13.6 and abs(x - 720) <= 20 for x, y in pos), pos[:4]


def test_thin_leaves_larger_clusters(monkeypatch):
    out, pos, blk = _run(monkeypatch, {"OT_RELAY_MID_FIT": "1", "OT_RELAY_MID_FIT_THIN_FF": "63"})
    assert " ring " in out and " margin 20.0 um" in out, out[-2000:]
