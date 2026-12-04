"""FLEET-R3 12-03 (SIGNOFF-INTEG tool gap): hold ECO accepts hard-core input-pin captures end to end"""
import hold_eco_internal_run as H
import signoff

HDR = "endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\ttt_setup_slack_ps\n"


def test_three_column_macro_plan_rows_pass_the_limit_check(tmp_path):
    e, p = tmp_path / "e.tsv", tmp_path / "p.tsv"
    e.write_text(HDR + "u_bound.u_lane6/c_i[0]\tu_q/QN\treg\tmacro\t-1.700\t500.000\n")
    p.write_text("# hold_eco_internal plan: capture_pin\tn_hb4\nu_bound.u_lane6/c_i[0]\t1\tmacro\n")
    assert H.check_limits(e, p, hb4_tt_ps=132.8) == []


def test_both_endpoint_dumps_label_hard_core_pins_macro():
    for text in (H.FF_BLOCK, signoff.EP_FF_TCL):
        assert "isBlock" in text and "set ek macro" in text


def test_a_session_with_the_old_label_is_upgraded_and_not_reused(tmp_path):
    old = "set fh [open /out/ep_ff.tsv w]\n    " + H.OLD_EK + "\n" + H.MARK + "\n"
    new = H.patch_session(old, "ff")
    assert H.NEW_EK in new and H.patch_session(new, "ff") == new
    for c in ("ff", "tt"):
        d = tmp_path / c
        d.mkdir()
        (d / ("ep_%s.tsv" % c)).write_text("endpoint\n")
        (d / "sta.log").write_text("SO EP_DUMP %s 1\n" % c)
    (tmp_path / "ff" / "session.tcl").write_text(old)
    assert not H.native_tables(tmp_path)
    (tmp_path / "ff" / "session.tcl").write_text(new)
    assert H.native_tables(tmp_path)
