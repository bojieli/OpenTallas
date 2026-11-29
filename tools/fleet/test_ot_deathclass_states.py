import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_deathclass as dc
import ot_status as st


def rec(rc, cmd, log, lane="L"):
    return dict(kind="run", lane=lane, unit="u1", name="n", host="h", rc=rc, t_start=0, t_end=5, cmd=cmd, log=log)


def test_row_gate_not_ready_is_a_state(tmp_path):
    lg = tmp_path / "g.log"
    lg.write_text("ROW-GATE NOT-READY lane=X die=qc plan=abc seconds=3 why=bind -> /x/ROW-READY.json\n")
    t = st.post_text(rec(1, "python3 row_gate.py", str(lg)))
    assert t.startswith("STATE NOT-READY [L]") and not t.startswith("DIED")


def test_wait_plan_visual_is_a_state(tmp_path):
    lg = tmp_path / "g.log"
    lg.write_text("WAIT-PLAN-VISUAL die qc\n")
    assert st.post_text(rec(1, "x", str(lg))).startswith("STATE WAIT-PLAN-VISUAL [L]")


def test_expected_fail_arm_is_a_state(tmp_path):
    lg = tmp_path / "l.log"
    lg.write_text("lec.py NOT EQUIVALENT mismatch\n")
    t = st.post_text(rec(1, "OT_EXPECT_FAIL=1 bash lec_async.sh arm_mut", str(lg)))
    assert t.startswith("STATE EXPECTED-FAIL [L]") and "class=EXPECTED-FAIL" in t
    t = st.post_text(rec(1, "bash run_negative_control.sh", str(lg)))
    assert t.startswith("STATE EXPECTED-FAIL")
    lg.write_text("EXPECTED-FAIL arm failed as designed\n")
    assert dc.classify(1, "bash x.sh", lg.read_text(), 9)[0] == "EXPECTED-FAIL"
    # an unmarked LEC failure stays a death; a crash of an expected-fail arm stays a death
    lg.write_text("lec.py NOT EQUIVALENT mismatch\n")
    assert st.post_text(rec(1, "bash lec_async.sh arm", str(lg))).startswith("DIED")
    assert dc.classify(137, "OT_EXPECT_FAIL=1 bash x.sh", "Killed", 9)[0] == "OOM"


def test_push_every_nonzero_exit_has_class_and_cause():
    c = lambda rc, tail: dc.classify(rc, "ot-push-main", tail, 30)
    assert c(3, "ot-push-main: rc 3: rebase conflict in a.py b.py")[0] == "PUSH-CONFLICT"
    k = c(4, "FAILED tools/x/test_a.py::t - assert 1\not-push-main: rc 4: tests failed (1 file)")
    assert k[0] == "PUSH-GATE-TEST" and "tests failed" in k[1]
    for rc in (1, 2, 6):
        r = c(rc, "remote: refused\not-push-main: rc %d: push refused by origin" % rc)
        assert r[0] == "PUSH-REFUSED" and "refused" in r[1]
    r = c(1, "something odd\n")                    # a crash with no rc line still posts class + the last meaningful log line
    assert r[0] == "PUSH-REFUSED" and "something odd" in r[1]
    assert c(0, "")[0] != "PUSH-REFUSED"


def test_no_log_names_the_path_searched(tmp_path):
    r = dc.classify_log(1, "bash eco.sh", "/srv/x/eco.log", 300)
    assert r[0] == "NO-LOG" and "/srv/x/eco.log" in r[1]
    r = dc.classify_log(1, "bash eco.sh", "none", 300)
    assert r[0] == "NO-LOG" and "none" in r[1]


def test_no_log_uses_the_log_the_command_names(tmp_path):
    own = tmp_path / "eco_run.log"
    own.write_text("Traceback (most recent call last):\nValueError: bad eco\n")
    r = dc.classify_log(1, "bash eco.sh > %s" % own, "none", 300)
    assert r[0] == "TOOL-TRACEBACK" and "bad eco" in r[1]
