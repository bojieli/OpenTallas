"""GATE-HOLES / WING-HOLD 12-05: the vclk rebind of a hard-macro-only boundary includes the macro's internal clock tree.
PARENT-HOLD 12-05 (FABLE-REVIEW-R2 N1): the reference is the EARLIEST one (pin + minimum tree path), the record prints
the passing parent launch window, and the parent obligation stays on the record.  Negative controls: the midpoint
reference passed the armC wing (+11.01) although a parent matched to the minimum tree path fails."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import signoff  # noqa: E402
from test_signoff import record, session_text  # noqa: E402

LIB = """library (m) {
  time_unit : "1ps";
  cell ("core") {
    is_macro_cell : true;
    pin("clk") {
      timing() { timing_type : min_clock_tree_path; cell_rise(scalar) { values("296.0"); } cell_fall(scalar) { values("100.0"); } }
      timing() { timing_type : max_clock_tree_path; cell_rise(scalar) { values("358.0"); } cell_fall(scalar) { values("900.0"); } }
    }
    pin("clk2") {
      timing() { timing_type : min_clock_tree_path; cell_rise(t) { values("301.0, 290.5", "299.0, 305.0"); } }
      timing() { timing_type : max_clock_tree_path; cell_rise(t) { values("340.0, 361.5"); } }
    }
  }
  cell ("sram") { is_macro_cell : true; pin("clk") { } }
  cell ("std") { pin("clk") {
      timing() { timing_type : min_clock_tree_path; cell_rise(scalar) { values("5.0"); } }
      timing() { timing_type : max_clock_tree_path; cell_rise(scalar) { values("6.0"); } } } }
}
"""


def test_insertion_is_the_rise_extremes_and_only_for_macros_with_a_tree(tmp_path):
    f = tmp_path / "core_ff.lib"
    f.write_text(LIB)
    # smallest rise minimum and largest rise maximum over every clock pin and table entry; fall values never used
    assert signoff.hard_core_insertion([str(f)]) == {"core": (290.5, 361.5)}
    assert signoff.hard_core_insertion([str(tmp_path / "absent.lib")]) == {}
    g = tmp_path / "ns.lib"
    g.write_text(LIB.replace('"1ps"', '"1ns"'))
    assert signoff.hard_core_insertion([str(g)]) == {}


def test_session_text_unchanged_without_a_macro_tree():
    plain = signoff.ff_vclk_tcl(None)
    assert "@HARD" not in plain and "so_ff_h" not in plain
    base = signoff.session_tcl("ff", [], True, ff_vclk="rebind")
    assert signoff.session_tcl("ff", [], True, ff_vclk="rebind", hard_ins={}) == base
    assert "FF_VCLK_HARD" not in base
    with_core = signoff.session_tcl("ff", [], True, ff_vclk="rebind", hard_ins={"core": (296.0, 358.0)})
    assert "set so_ff_hmin {core 296.000000}" in with_core and "set so_ff_hmax {core 358.000000}" in with_core
    assert "@HARD" not in with_core and with_core.count("so FF_VCLK_HARD_WINDOW") == 1
    # the bound-ff and sdc references never take the hard block
    for mode, kw in (("bound-ff", dict(ff_bound_ps=202.5)), ("sdc", {})):
        assert signoff.session_tcl("ff", [], True, ff_vclk=mode, hard_ins={"core": (296.0, 358.0)}, **kw) == \
            signoff.session_tcl("ff", [], True, ff_vclk=mode, **kw)


STUBS = ["proc all_registers {args} { if {[lindex $args 0] eq {-clock_pins}} { return $::clk }; if {[lindex $args 0] eq {-async_pins}} { return {} }; return $::dat }",
         "proc get_full_name {o} { if {$o eq {V}} {return vclk}; if {$o eq {CK}} {return clk}; return $o }",
         "proc all_outputs {} { return {} }",
         "proc get_fanout {args} { return $::dat }",
         "proc get_property {o k} { if {$k eq {clocks}} {return CK}; if {$k eq {ref_name}} {return $::ref($o)}; return $::arr($o) }",
         "proc set_clock_latency {args} { puts \"LATENCY [lindex $args 1]\" }",
         "proc so {k args} { puts \"$k [join $args]\" }",
         "set so_din in; set so_vclk V; set so_reference_ok 1; set clk {}; set dat {}"]


def run_block(tmp_path, regs, hard):
    stubs = list(STUBS)
    for name, ref, arr in zip(regs[::3], regs[1::3], regs[2::3]):
        stubs.append(f"proc {name}/CLK {{m}} {{ return I{name} }}; set ref(I{name}) {ref}; set arr({name}/CLK) {arr}; "
                     f"lappend clk {name}/CLK; lappend dat {name}/D")
    f = tmp_path / "t.tcl"
    f.write_text("\n".join(stubs) + "\n" + signoff.ff_vclk_tcl(hard).replace("@CLOCK_FAMILY@", ""))
    return subprocess.run(["tclsh", str(f)], capture_output=True, text=True, check=True).stdout


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_all_macro_boundary_takes_the_earliest_reference(tmp_path):
    """run the real block with stub STA commands (armC wing numbers: pin -131.36, tree 296.7..358.6)"""
    out = run_block(tmp_path, ["c0", "core", "-131.36"], {"core": (296.7, 358.6)})
    assert "latency_ps 165.340000" in out, out                      # NOT the 196.28 midpoint reference
    assert ("FF_VCLK_HARD_INSERTION boundary_macros 1 reference min_tree used_ps 165.340000 latest_ps 227.240000 "
            "pin_mean_ps -131.360000 tree_min_ps 296.700000 tree_max_ps 358.600000") in out, out
    # two macros with different pins and trees: the earliest sample, never the mean
    out = run_block(tmp_path, ["c0", "core", "-131.0", "c1", "wide", "-100.0"], {"core": (296.0, 358.0), "wide": (200.0, 420.0)})
    assert "latency_ps 100.000000" in out and "used_ps 100.000000 latest_ps 320.000000" in out, out


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_mixed_boundary_keeps_the_pin_mean(tmp_path):
    """negative control: one std boundary flop beside the macro -> no insertion, no note, the old pin mean"""
    out = run_block(tmp_path, ["c0", "core", "-131.0", "f0", "DFF", "-131.0"], {"core": (296.0, 358.0)})
    assert "latency_ps -131.000000" in out and "FF_VCLK_HARD" not in out, out
    # and a macro whose library has no tree
    out = run_block(tmp_path, ["c0", "sram", "-131.0"], {"core": (296.0, 358.0)})
    assert "latency_ps -131.000000" in out and "FF_VCLK_HARD" not in out, out


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_unavailable_reference_prints_no_hard_note(tmp_path):
    """negative control (CODEX-AF 12-05: the first form printed FF_VCLK unavailable AND FF_VCLK_HARD_INSERTION when the
    kit has no virtual clock): no vclk -> unavailable, no hard note, and the window block is then skipped"""
    stubs = list(STUBS)
    stubs[-1] = stubs[-1].replace("set so_vclk V", "set so_vclk {}")
    stubs.append("proc c0/CLK {m} { return Ic0 }; set ref(Ic0) core; set arr(c0/CLK) -131.36; lappend clk c0/CLK; lappend dat c0/D")
    f = tmp_path / "t.tcl"
    f.write_text("\n".join(stubs) + "\n" + signoff.ff_vclk_tcl({"core": (296.7, 358.6)}).replace("@CLOCK_FAMILY@", "")
                 + "\nputs \"HARD $so_ff_hard OK $so_reference_ok\"\n")
    out = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, check=True).stdout
    assert "FF_VCLK unavailable" in out and "FF_VCLK_HARD" not in out and "HARD 0 OK 0" in out, out
    assert "LATENCY" not in out


def hard_rec(tmp_path, ff_hold, used=165.34, hold_in=None, hold_out=86.5, census=None, ports="d_i", tree=(296.7, 358.6)):
    """a rebind record whose FF (and TT) session applied the hard reference at `used`"""
    (tmp_path / "budget.json").write_text(json.dumps(dict(die="s81", type="ot_s81_bfwing", io_hold=dict(plan_sha256="p1"))))
    pin = used - tree[0]
    r = record(ff_hold=ff_hold, policy=dict(ff_vclk="rebind", insertion_bound=dict(tt=250.0, ff=202.5, tol=400.0)))
    for c in ("tt", "ff"):
        t = session_text(ff_hold=ff_hold)[c]
        t += (f"\nSO FF_VCLK applied mode pin_flop_mean clock vclk latency_ps {used:.6f} samples 1 missing 0 clocks 1 forwarded_excluded 0"
              f"\nSO FF_VCLK_HARD_INSERTION boundary_macros 1 reference min_tree used_ps {used:.6f} latest_ps {pin + tree[1]:.6f} "
              f"pin_mean_ps {pin:.6f} tree_min_ps {tree[0]:.6f} tree_max_ps {tree[1]:.6f}"
              f"\nSO FF_VCLK_HARD_WINDOW min_in {ff_hold if hold_in is None else hold_in} min_out {hold_out} max_in 301.63 max_out 420.0"
              "\nSO FF_VCLK_HARD_PORTS d_i rst_n_pin")
        if census is not None and c == "ff":
            t += f"\nSO STD_MIN_START {census}\nSO STD_MIN_START_PORTS {ports}"
        cr = signoff.corner_result(signoff.parse_session(t))
        cr.update(corner=c, macro_missing=[])
        r["corners"][c] = cr
    r["inputs"] = dict(kit=str(tmp_path))
    return r


def test_wing_at_the_minimum_tree_path_is_a_port_miss_with_the_window(tmp_path):
    """the armC wing: port paths +24.36 at vclk 202.5 (WING-HOLD table) -> -12.80 at the minimum tree reference 165.34"""
    hin = 24.36 - (202.5 - 165.34)
    r = signoff.evaluate(hard_rec(tmp_path, ff_hold=round(hin, 2), census="port 72 other 0 reg 0 trunc 0 err 0"))
    h = r["checks"]["hold_ff"]
    assert h["verdict"] == "PASS" and h["local_raw_verdict"] == "FAIL" and h["port_only_needs_parent"]
    assert h["hard_reference_needs_parent"] and h["wns_ps"] == pytest.approx(-12.8)
    ref = h["hard_macro_reference"]
    lo, hi = ref["hold"]["window_after_pin_ps"]
    assert lo == pytest.approx(309.5, abs=0.05) and hi == pytest.approx(383.2, abs=0.05)   # 296.7 + 12.8 ; 296.7 + 86.5
    assert ref["hold"]["window_vclk_ps"][0] == pytest.approx(178.14, abs=0.01)
    assert ref["hold"]["in_at_midpoint_ps"] == pytest.approx(-12.8 + 30.95, abs=0.01)     # the old reference passed
    assert ref["tree_min_ps"] == 296.7 and ref["tree_max_ps"] == 358.6 and not ref["hold"]["empty"]
    assert "309.5 to 383.2 ps after the macro clock pin" in h["hard_reference_note"]
    assert r["io_hold"]["input_ports"] == ["d_i"] and r["checks"]["io_hold_parent"]["verdict"] == "NOT RUN"
    assert r["parent_qualification"]["status"] == "CONTRACT"       # PARENT-HOLD-BUF (OWNER 12-06): the parent's mechanical job, never withholds SIGNED
    assert r["checks"]["setup_tt"]["hard_macro_reference"]["setup"]["window_after_pin_ps"][1] == pytest.approx(296.7 + 301.63)


def test_local_pass_keeps_the_parent_obligation_and_adds_no_failure(tmp_path):
    """a hard kit that passes even at the earliest reference: PASS stays PASS, the parent note and obligation stay"""
    r = signoff.evaluate(hard_rec(tmp_path, ff_hold=6.0))
    h = r["checks"]["hold_ff"]
    assert h["verdict"] == "PASS" and "port_only_needs_parent" not in h and "local_raw_verdict" not in h
    assert h["hard_reference_needs_parent"] and h["hard_macro_reference"]["hold"]["window_after_pin_ps"][0] == pytest.approx(290.7)
    assert r["io_hold"]["input_ports"] == ["d_i", "rst_n_pin"] and r["io_hold"]["hard_macro_reference"] is True
    assert r["checks"]["io_hold_parent"]["verdict"] == "NOT RUN" and r["local_verdict"] == "SIGNED"
    assert all(x.startswith("io_hold_parent") for x in r["reasons"])          # nothing but the advisory obligation
    # output hold that goes negative at the latest reference is reported, never a FAIL
    r = signoff.evaluate(hard_rec(tmp_path, ff_hold=6.0, hold_out=40.0))
    h = r["checks"]["hold_ff"]
    assert h["verdict"] == "PASS" and h["hard_macro_reference"]["hold"]["out_at_latest_ps"] == pytest.approx(40.0 - 61.9)
    assert "output hold at the latest reference -21.90 ps" in h["hard_reference_note"]
    again = signoff.evaluate(json.loads(json.dumps(r)))
    assert again["checks"]["hold_ff"]["hard_reference_note"] == h["hard_reference_note"] and again["verdict"] == r["verdict"]


def test_register_start_violator_still_fails_under_the_hard_reference(tmp_path):
    """negative control: the hard reference never turns an internal hold miss into a parent item"""
    r = signoff.evaluate(hard_rec(tmp_path, ff_hold=-12.8, census="port 72 other 0 reg 1 trunc 0 err 0"))
    assert r["checks"]["hold_ff"]["verdict"] == "FAIL" and "port_only_needs_parent" not in r["checks"]["hold_ff"]
    assert any(x.startswith("hold_ff: FAIL") for x in r["reasons"])


def test_plain_record_has_no_hard_fields():
    r = signoff.evaluate(record())
    assert "hard_macro_reference" not in r["checks"]["hold_ff"] and "io_hold" not in r
    assert signoff.hard_reference(r["corners"]["ff"]) is None
