"""TT-VCLK-MEASURED 12-25: the TT setup repair times the ports against the measured clock arrival of the built tree, as sign-off does.
kv3_bb_pc_WS_4__3: plan value 250 ps, built tree 342 ps, +27 ps setup in the flow and -129 ps at sign-off.
    python3 -m pytest -q tools/die_plan/test_tt_vclk_measured.py"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import signoff  # noqa: E402
import vclk_ref  # noqa: E402

TCLSH = shutil.which("tclsh")
needs_tcl = pytest.mark.skipif(not TCLSH, reason="tclsh")


def _kit(kd, contract=None, ff=202.5):
    kd.mkdir(exist_ok=True)
    gen_phys.stage_tt_vclk(kd)
    (kd / "sdc_lint.json").write_text(json.dumps(dict(insertion_ps=250.0, insertion_ff_ps=ff, insertion_tol_ps=40.0)))
    (kd / "boundary_guard_context.json").write_text(json.dumps(dict(source_core_json="core.json")))
    (kd / "core.json").write_text(json.dumps(dict(clock_contract=contract) if contract else {}))
    return kd


def _tcl(kd, percl, body, bad=0, pins="ff1 ff2"):
    """the kit's real helper; only the netlist query and the STA command are stubs"""
    script = f"""
source {{{kd / 'vclk_measured_hold.tcl'}}}
proc ot_vmh_pinreg_mean {{}} {{ set ::ot_vmh_percl $::PERCL; set ::ot_vmh_bnd_pins $::PINS; return [list 0 0 $::BAD 0] }}
proc ot_vmt_hard_pin {{p}} {{ return [string match hard* $p] }}
set ::PINS {{{pins}}}
proc set_clock_latency {{args}} {{ puts "LATENCY $args" }}
set ::PERCL {{{percl}}}; set ::BAD {bad}; set ::env(OT_VCLK_TT) 250.0
{body}
"""
    f = kd / "t.tcl"; f.write_text(script)      # a file: tclsh on stdin prints an error and still exits 0
    return subprocess.run([TCLSH, str(f)], text=True, capture_output=True)


BRIDGE = "clk {3308 342.112} fclk_in_ft0_i {3125 385.0} fclk_in_ft10_i {133 390.0}"


@needs_tcl
def test_the_measured_value_is_bound_and_ring_clocks_stay_out(tmp_path):
    r = _tcl(_kit(tmp_path / "k"), BRIDGE, "puts USED=[ot_vclk_tt_bind vclk]")
    assert r.returncode == 0, r.stderr
    assert "LATENCY -source 342.112 vclk" in r.stdout and "250" not in r.stdout.split("LATENCY")[1].splitlines()[0]
    assert "USED=342.112" in r.stdout


@needs_tcl
def test_tap_clocks_are_pooled_by_samples_and_a_single_clock_stands_alone(tmp_path):
    kd = _kit(tmp_path / "k")
    r = _tcl(kd, "clk_clk_t1 {30 300.0} clk_clk_t2 {10 340.0} fclk_in_a {500 900.0}", "puts USED=[ot_vclk_tt_bind vclk]")
    assert "USED=310.0" in r.stdout, r.stderr
    r = _tcl(kd, "core_ck {7 123.5}", "puts USED=[ot_vclk_tt_bind vclk]")
    assert "USED=123.5" in r.stdout, r.stderr


@needs_tcl
@pytest.mark.parametrize("percl,bad", [("", 0), (BRIDGE, 1), ("fclk_in_a {5 300.0} fclk_in_b {5 310.0}", 0)])
def test_no_usable_measurement_is_a_loud_mark_and_never_an_error(tmp_path, percl, bad):
    r = _tcl(_kit(tmp_path / "k"), percl, "ot_vclk_tt_bind vclk", bad)
    assert r.returncode == 0, r.stderr
    assert "OT_TT_VCLK MARK NOT MEASURED, plan value used" in r.stdout and "LATENCY" not in r.stdout and "OT_TT_VCLK measured" not in r.stdout


@needs_tcl
@pytest.mark.parametrize("used,ok", [(342.112, True), (323.0, True), (321.0, False), (250.0, False)])
def test_a_value_more_than_20_ps_off_the_built_tree_is_marked(tmp_path, used, ok):
    r = _tcl(_kit(tmp_path / "k"), BRIDGE, f"puts KEEP=[ot_vclk_tt_check {used}]")
    assert r.returncode == 0, r.stderr
    assert ("OT_TT_VCLK MARK MOVED" in r.stdout) is not ok and ("PASS" in r.stdout) is ok and f"KEEP={int(ok)}" in r.stdout


@needs_tcl
@pytest.mark.parametrize("pins,measured", [("hard1 hard2", False), ("hard1 ff1", True), ("ff1", True)])
def test_a_boundary_of_hard_macros_only_keeps_the_plan_value(tmp_path, pins, measured):
    """sign-off adds the clock tree inside the macros (S81 BF wing, about 297 ps); the bare pin arrival is no reference"""
    r = _tcl(_kit(tmp_path / "k"), BRIDGE, "ot_vclk_tt_bind vclk", pins=pins)
    assert r.returncode == 0, r.stderr
    assert ("LATENCY" in r.stdout) is measured and ("MARK NOT MEASURED, plan value used: the boundary has only hard macros" in r.stdout) is not measured


def _block(text, start, end):
    return text[text.index(start):text.index(end, text.index(start))]


@needs_tcl
@pytest.mark.parametrize("ms", [0, 1])
def test_the_two_scene_session_reads_the_tt_scene(tmp_path, ms):
    b = _block((HERE / "tt_setup_repair.tcl").read_text(), 'set ot_tt_vclk ""', "proc ot_tt_wns")
    (tmp_path / "vclk_measured_hold.tcl").write_text('proc ot_vclk_tt_bind {v} { return "scene=[expr {[info exists ::ot_ioref_scene] ? $::ot_ioref_scene : {}}]" }\n')
    f = tmp_path / "t.tcl"
    f.write_text(f"set ot_postplace 0; set ot_ms {ms}; set virt vclk\n{b}\nputs $ot_tt_vclk\n")
    r = subprocess.run([TCLSH, str(f)], text=True, capture_output=True)
    assert r.returncode == 0 and r.stdout.strip() == ("scene=TC" if ms else "scene="), r.stderr


@needs_tcl
@pytest.mark.parametrize("keep", [0, 1])
def test_a_moved_tree_hands_back_the_database_from_before_the_repair(tmp_path, keep):
    b = _block((HERE / "tt_setup_repair.tcl").read_text(), "set out $::env(ODB)", "write_db $out")
    for n, t in (("in.odb", "before"), ("guide", "new")):
        (tmp_path / n).write_text(t)
    f = tmp_path / "t.tcl"
    f.write_text(f"""set ::env(ODB) {tmp_path}/in.odb; set ::env(OUT) {tmp_path}/out.odb; set ::env(OT_TT_SETUP_GUIDE) {tmp_path}/guide
set ot_tt_vclk 342.0; proc ot_vclk_tt_check {{u}} {{ return {keep} }}
{b}
set f [open $out w]; puts -nonewline $f repaired; close $f
""")
    r = subprocess.run([TCLSH, str(f)], text=True, capture_output=True)
    assert r.returncode == 0, r.stderr
    assert (tmp_path / "out.odb").read_text() == ("repaired" if keep else "before") and (tmp_path / "guide").exists() is bool(keep)


@needs_tcl
@pytest.mark.parametrize("plan,meas,stop", [(-60, -160, 0), (-160, -60, 0), (-160, -170, 1), (-10, -20, 0)])
def test_the_setup_stop_hits_no_type_only_because_of_the_new_reference(tmp_path, plan, meas, stop):
    g = (HERE / "postcts_gate.tcl").read_text()
    b = _block(g, "set ot_pg_stop -150.0", "set fh ")
    f = tmp_path / "t.tcl"
    f.write_text(f"set ot_pg_C TT; set n 5; set ws {meas}; set ot_pg_ws_plan {plan}; set v PASS; set ot_pg_triage 0\n{b}\nputs TRIAGE=$ot_pg_triage\n")
    r = subprocess.run([TCLSH, str(f)], text=True, capture_output=True)
    assert f"TRIAGE={stop}" in r.stdout, r.stdout + r.stderr


def test_the_reference_is_the_one_sign_off_takes(tmp_path):
    for i, contract in enumerate((None, dict(kind="hard_core_latency"), dict(kind="hard_core_latency", io_reference_ps=dict(kind="plan_declared", tt=100.0, ff=80.0, basis="plan", source="test")))):
        for ff in (202.5, None):
            kd = _kit(tmp_path / f"k{i}{ff}", contract, ff)
            ref = vclk_ref.ff_reference(kd)["ref"]
            want = "rebind" if ref == "rebind" else signoff.resolve_tt_vclk("auto", contract, ref)
            r = subprocess.run([sys.executable, "-I", str(kd / "vclk_ref.py"), "--tt", str(kd)], text=True, capture_output=True, check=True)
            assert r.stdout.strip() == want, (contract, ff, ref)


@needs_tcl
def test_a_kit_whose_sign_off_keeps_the_sdc_value_is_left_alone(tmp_path):
    r = _tcl(_kit(tmp_path / "k", ff=None), BRIDGE, "puts USED=<[ot_vclk_tt_bind vclk]>")
    assert r.returncode == 0 and "USED=<>" in r.stdout and "LATENCY" not in r.stdout


def test_every_step_that_times_ports_in_tt_uses_it():
    t = (HERE / "tt_setup_repair.tcl").read_text()
    assert t.index("ot_vclk_tt_bind $virt") > t.index("\not_tt_est\n") and t.index("ot_vclk_tt_check $ot_tt_vclk") < t.index("write_db $out")
    g = (HERE / "postcts_gate.tcl").read_text()
    assert g.index("ot_vclk_tt_bind $ot_pg_virtual") < g.index("set ws [expr") and '\\"port_vclk\\": \\"$ot_pg_port_vclk\\"' in g
    s = (HERE / "gen_phys.py").read_text()
    assert s.count("stage_tt_vclk(kd)") == s.count('kd / "tt_setup_repair.tcl")') + s.count('for _f in ("tt_setup_repair.tcl"') + 1


def _mark_shell(tmp_path, logs):
    """the kit runner's own mark lines, executed in a scratch folder"""
    s = (HERE / "gen_phys.py").read_text()
    i = s.index("rm -f /work/OT_TT_VCLK_MARK.txt")
    code = s[i:s.index("fi; fi; fi; fi; ", i)] + "fi"
    for n, txt in logs.items():
        (tmp_path / n).write_text(txt)
    return subprocess.run(["bash", "-c", "rc=0; " + code.replace("/work/", f"{tmp_path}/") + "; echo rc=$rc"], text=True, capture_output=True)


def test_the_runner_collects_marks_and_never_stops_on_one(tmp_path):
    f = tmp_path / "OT_TT_VCLK_MARK.txt"
    r = _mark_shell(tmp_path, {"tt_setup_repair.log": "x\nOT_TT_VCLK MARK MOVED: a\n", "tt_setup_measure_grt.log": "OT_TT_VCLK MARK NOT MEASURED b\n"})
    assert "rc=0" in r.stdout and f.read_text().splitlines() == ["OT_TT_VCLK MARK MOVED: a", "OT_TT_VCLK MARK NOT MEASURED b"]
    r = _mark_shell(tmp_path, {"tt_setup_repair.log": "OT_TT_VCLK measured 342\n", "tt_setup_measure_grt.log": ""})
    assert "rc=0" in r.stdout and not f.exists()          # a mark of an earlier run does not stay
