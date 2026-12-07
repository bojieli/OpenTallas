"""AUTO-CLOSE 12-06: stage2_close.py (pure planner) + post_route_drv/clk_trim_insert.tcl (pure helpers) + the --insert-tcl runner hook."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_eco_internal_run as HR  # noqa: E402
import stage2_close as S2  # noqa: E402

TCL = HERE / "post_route_drv" / "clk_trim_insert.tcl"


def ffrow(end, start, ff, sk="reg", ek="reg"):
    return dict(end=end, start=start, sk=sk, ek=ek, ff=ff)


def test_classify_ports_are_the_parents():
    ff = [ffrow("a/D", "arst_n", -47.5, sk="port"), ffrow("b/D", "c/QN", -11.6), ffrow("o[1]", "d/Q", -3.0, ek="port"), ffrow("e/D", "f/Q", 4.0)]
    c = S2.classify(ff, {"a/D": 300.0, "b/D": 200.0, "z/D": -11.2})
    assert [r["end"] for r in c["hold_internal"]] == ["b/D"] and len(c["hold_port"]) == 2
    assert c["setup_fail"] == [] and c["hold_wns"] == -11.6 and not c["passed"]
    assert S2.classify([ff[0]], {"z/D": -41.9})["passed"]            # port-start hold never blocks; -41.9 is inside the -42 gate
    assert not S2.classify([], {"z/D": -42.1})["passed"]
    assert not S2.classify([], {})["passed"]                         # no setup table = not measured, never a pass


def test_pad_plan_is_cut_to_the_setup_room():
    hold = [ffrow("b/D", "c/Q", -11.6), ffrow("m/D", "n/Q", -100.0), ffrow("k/D", "l/Q", -5.0), ffrow("x/Y", "y/Q", -5.0)]
    rows, unpaid = S2.pad_plan(hold, {"b/D": 500.0, "m/D": 250.0, "k/D": -30.0}, target=10.0, hb4_ff=30.0, hb4_tt=133.0)
    assert ("b/D", 1) in rows                                       # need 21.6 ps -> one cell
    assert ("m/D", 2) in rows                                       # need 110 -> 4 cells, 292 ps of room pays 2
    assert [u["end"] for u in unpaid] == ["m/D", "k/D", "x/Y"]
    assert unpaid[1]["pay"] == 0 and "pays 0 of 1" in unpaid[1]["why"] and unpaid[2]["why"] == "not a data capture pin"
    rows2, unpaid2 = S2.pad_plan([ffrow("q/D", "r/Q", -400.0)], {}, hb4_ff=30.0)      # no TT path: any count, up to the cap
    assert rows2 == [("q/D", S2.PAD_CAP)] and "pad cap" in unpaid2[0]["why"]


def test_choose_clock_first_only_when_pads_cannot_pay():
    c = S2.classify([ffrow("b/D", "c/Q", -11.6)], {"b/D": 500.0})
    rows, unpaid = S2.pad_plan(c["hold_internal"], {"b/D": 500.0})
    assert S2.choose(c, rows, unpaid, set()) == "pads"
    assert S2.choose(c, rows, unpaid, set(), clock_first=True) == "clock" and S2.choose(c, rows, unpaid, {"clock"}, clock_first=True) == "pads"
    c2 = S2.classify([ffrow("b/D", "c/Q", -11.6)], {"b/D": 500.0, "s/D": -80.0})
    assert S2.choose(c2, rows, [], set()) == "clock" and S2.choose(c2, rows, [], {"clock"}) == "pads"
    assert S2.choose(c, rows, unpaid, {"pads"}) == "clock"          # a refused pad step falls through to the clock
    assert S2.choose(c2, [], [], {"clock", "pads"}) == "register" and S2.choose(c2, [], [], {"clock", "pads", "register"}) is None
    assert S2.choose(S2.classify([], {"b/D": 1.0}), [], [], set()) is None


def test_gain_keeps_only_real_gain():
    base = S2.classify([ffrow("b/D", "c/Q", -11.6), ffrow("e/D", "c/Q", -3.0)], {"b/D": -11.2})
    closed = S2.classify([], {"b/D": -30.0})
    assert S2.gain(base, closed)[0]
    broke_setup = S2.classify([], {"b/D": -50.0})
    assert not S2.gain(base, broke_setup)[0] and "setup gate passed before" in S2.gain(base, broke_setup)[1]
    fewer = S2.classify([ffrow("b/D", "c/Q", -11.0)], {"b/D": -11.2})
    assert S2.gain(base, fewer)[0]
    same = S2.classify([ffrow("b/D", "c/Q", -11.6), ffrow("e/D", "c/Q", -2.0)], {"b/D": -11.2})
    assert not S2.gain(base, same)[0]
    worse = S2.classify([ffrow("b/D", "c/Q", -40.0)], {"b/D": -11.2})
    assert not S2.gain(base, worse)[0]                               # fewer ends but the worst one 28 ps worse


def test_residual_names_every_open_end_with_a_reason():
    c = S2.classify([ffrow("k/D", "l/Q", -5.0)], {"k/D": -30.0, "s/D": -226.0})
    _rows, unpaid = S2.pad_plan(c["hold_internal"], {"k/D": -30.0})
    r = S2.residual(c, unpaid, {"margin_predicted": -180.0, "limit": "cycle"}, {"pads": "step failed: X"})
    assert all("pads: step failed: X" in x["why"] for x in r)
    assert {x["end"] for x in r} == {"k/D", "s/D"}
    assert "register stage" in [x for x in r if x["end"] == "s/D"][0]["why"] and "pays 0 of 1" in [x for x in r if x["end"] == "k/D"][0]["why"]


def test_clock_plan_solves_setup_and_hold_together(tmp_path):
    # u -> v fails hold by 20 with 300 of setup room (delay u's clock); v -> w fails setup by 60 below the gate and has hold room
    # (delay w's clock).  Ports are not in the solve.
    (tmp_path / "pairs_TT_max.tsv").write_text("u/Q\tv/D\t300.00\nv/Q\tw/D\t-102.00\nin1\tu/D\t-500.00\n")
    (tmp_path / "pairs_FF_min.tsv").write_text("u/Q\tv/D\t-20.00\nv/Q\tw/D\t200.00\nin1\tu/D\t-40.00\n")
    for c, k in (("TT", 1.3), ("FF", 1.0)):
        (tmp_path / ("sinks_%s.tsv" % c)).write_text("".join("%s/CLK\tleaf%d\troot\t%.1f\t%.1f\n" % (n, i, 100 * k, 100 * k) for i, n in enumerate("uvw")))
    rows, info = S2.clock_plan(tmp_path, amax=300.0, target=8.0)
    add = dict(rows)
    assert info["margin_before"] < 0 and info["margin_predicted"] == pytest.approx(8.0, abs=0.5)
    assert set(add) <= {"u/CLK", "v/CLK", "w/CLK"}
    dv, du, dw = add.get("v/CLK", 0.0), add.get("u/CLK", 0.0), add.get("w/CLK", 0.0)
    assert -20.0 - (dv - du) >= 8.0 - 0.6                              # hold of u -> v closed (FF frame)
    assert -102.0 + info["ratio_tt_over_ff"] * (dw - dv) >= -42.0 + 8.0 - 1.0      # setup of v -> w closed (TT frame)


def test_runner_custom_insert_swaps_only_the_insert():
    t = HR.custom_drv_tcl("clk_trim_insert.tcl")
    assert "source /ins_tcl/clk_trim_insert.tcl" in t and "hold_eco_internal_insert.tcl" not in t and "netcheck" not in t
    assert "set ::env(S2_SDC) /out/in.sdc" in t and "write_db /out/ins.odb" in t and "check_placement" in t
    assert "hold_eco_internal_insert.tcl" in HR.drv_tcl() and "netcheck" in HR.drv_tcl()          # default unchanged
    with pytest.raises(SystemExit):
        HR.main(["--base", "/x", "--kit", "/x", "--name", "n", "--out", "/x/o", "--insert-tcl", str(TCL)])


def tcl(script):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    r = subprocess.run(["tclsh"], input="set ::env(S2_TEST_ONLY) 1\nsource %s\n%s\n" % (TCL, script), capture_output=True, text=True)
    assert not r.stderr, r.stderr
    return r.stdout.split()


def test_tcl_pick_never_passes_the_target():
    menu = "[::s2::parse_menu {b2:10 h1:18 h2:26 h3:32 h4:38}]"
    out = tcl("puts [::s2::pick %s 95 6 6]; puts [::s2::pick %s 30 6 6]; puts [::s2::pick %s 12 6 6]; puts [::s2::pick %s 6 6 6]|" % ((menu,) * 4))
    assert out == ["h4", "h3", "h1", "|"]          # 30 left: h3 (32 <= 36), not h4; 12 left: h1 (18 <= 18); inside tol: nothing
    # a measured (load dependent) 166 ps HB4 is never picked for a 95 ps target
    assert tcl("puts [::s2::pick [::s2::parse_menu {b2:14 h4:166}] 95 6 6]") == ["b2"]


def test_tcl_verdict_and_driver():
    assert tcl("puts [::s2::verdict 101 95 6 6]; puts [::s2::verdict 101.1 95 6 6]; puts [::s2::verdict 88.9 95 6 6]") == ["OK", "OVER", "UNDER"]
    assert tcl("puts [::s2::driver_for 1]; puts [::s2::driver_for 16]; puts [::s2::driver_for 30]; puts [::s2::quantise 33 5]") == [
        "BUFx4_ASAP7_75t_R", "BUFx8_ASAP7_75t_R", "BUFx12_ASAP7_75t_R", "35"]


def test_tcl_plan_rows_fail_closed(tmp_path):
    p = tmp_path / "plan.tsv"
    p.write_text("# c\na/CLK\t35.0\nb/CLK\t-3\n")
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    r = subprocess.run(["tclsh"], input="set ::env(S2_TEST_ONLY) 1\nsource %s\n::s2::read_plan %s\n" % (TCL, p), capture_output=True, text=True)
    assert "S2_BAD_PLAN_ROW" in r.stderr              # tclsh on stdin exits 0 after an error: the message is the proof
    p.write_text("# c\na/CLK\t35.0\n")
    assert tcl("puts [llength [::s2::read_plan %s]]" % p) == ["1"]


def test_runner_input_db_is_linked_not_copied(tmp_path):
    src = tmp_path / "6_final.odb"
    src.write_bytes(b"x" * 10)
    src.chmod(0o444)
    dst = HR.link_readonly(src, tmp_path / "in.odb")
    assert dst.read_bytes() == b"x" * 10 and dst.stat().st_ino == src.stat().st_ino and (src.stat().st_mode & 0o777) == 0o444
    assert 'link_readonly(routed, out / "in" / "6_final.odb")' in Path(HR.__file__).read_text()
