"""GATE-HOLES / WING-HOLD 12-05: the vclk rebind of a hard-macro-only boundary includes the macro's internal clock tree."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import signoff  # noqa: E402

LIB = """library (m) {
  time_unit : "1ps";
  cell ("core") {
    is_macro_cell : true;
    pin("clk") {
      timing() { timing_type : min_clock_tree_path; cell_rise(scalar) { values("296.0"); } cell_fall(scalar) { values("900.0"); } }
      timing() { timing_type : max_clock_tree_path; cell_rise(scalar) { values("358.0"); } cell_fall(scalar) { values("900.0"); } }
    }
  }
  cell ("sram") { is_macro_cell : true; pin("clk") { } }
}
"""


def test_insertion_is_the_rise_midpoint_and_only_for_macros_with_a_tree(tmp_path):
    f = tmp_path / "core_ff.lib"
    f.write_text(LIB)
    assert signoff.hard_core_insertion([str(f)]) == {"core": 327.0}
    assert signoff.hard_core_insertion([str(tmp_path / "absent.lib")]) == {}


def test_session_text_unchanged_without_a_macro_tree():
    plain = signoff.ff_vclk_tcl(None)
    assert "@HARD" not in plain and "so_ff_hins" not in plain
    base = signoff.session_tcl("ff", [], True, ff_vclk="rebind")
    assert signoff.session_tcl("ff", [], True, ff_vclk="rebind", hard_ins={}) == base
    with_core = signoff.session_tcl("ff", [], True, ff_vclk="rebind", hard_ins={"core": 327.0})
    assert "set so_ff_hins {core 327.000000}" in with_core and "@HARD" not in with_core


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
@pytest.mark.parametrize("regs,mean", [("c0 core", 196.0), ("c0 core f0 DFF", -131.0), ("c0 core", None)])
def test_only_an_all_macro_boundary_adds_the_insertion(tmp_path, regs, mean):
    """run the real block with stub STA commands: pin arrival -131; a mixed boundary keeps the pin mean"""
    pairs = regs.split()
    stubs = ["proc all_registers {args} { if {[lindex $args 0] eq {-clock_pins}} { return $::clk }; if {[lindex $args 0] eq {-async_pins}} { return {} }; return $::dat }",
             "proc get_full_name {o} { if {$o eq {V}} {return vclk}; if {$o eq {CK}} {return clk}; return $o }",
             "proc all_outputs {} { return {} }",
             "proc get_fanout {args} { return $::dat }",
             "proc get_property {o k} { if {$k eq {clocks}} {return CK}; if {$k eq {ref_name}} {return $::ref($o)}; return -131.0 }",
             "proc set_clock_latency {args} {}",
             "proc so {k args} { puts \"$k [join $args]\" }",
             "set so_din in; set so_vclk V; set so_reference_ok 1; set clk {}; set dat {}"]
    for name, ref in zip(pairs[::2], pairs[1::2]):
        stubs.append(f"proc {name}/CLK {{m}} {{ return I{name} }}; set ref(I{name}) {ref}; lappend clk {name}/CLK; lappend dat {name}/D")
    if mean is None:
        stubs.append("set so_vclk {}")
    block = signoff.ff_vclk_tcl({"core": 327.0}).replace("@CLOCK_FAMILY@", "")
    f = tmp_path / "t.tcl"
    f.write_text("\n".join(stubs) + "\n" + block)
    out = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, check=True).stdout
    if mean is None:
        assert "FF_VCLK unavailable" in out
        assert "FF_VCLK_HARD_INSERTION" not in out
        return
    assert f"latency_ps {mean:.6f}" in out, out
    assert ("FF_VCLK_HARD_INSERTION" in out) == (mean > 0)

def test_hard_reference_is_visible_in_corner_receipt():
    applied = "applied mode pin_flop_mean clock vclk latency_ps 196 samples 1"
    marker = "boundary_macros 1 insertion_sum_ps 327"
    for ref, expected in ((applied, True), ("unavailable mode pin_flop_mean", False)):
        parsed = signoff.parse_session(f"SO FF_VCLK {ref}\nSO FF_VCLK_HARD_INSERTION {marker}\n")
        corner = signoff.corner_result(parsed)
        assert ("hard_macro_io_reference" in corner) == expected
        if expected:
            assert corner["hard_macro_io_reference"] == dict(
                needs_parent_launch_check=True, boundary_macros=1, insertion_sum_ps=327.0)


def test_truncated_marker_preserves_parent_note():
    parsed = signoff.parse_session(
        "SO FF_VCLK applied mode pin_flop_mean clock vclk latency_ps 196 samples 1\n"
        "SO FF_VCLK_HARD_INSERTION boundary_macros 1\n")
    note = signoff.corner_result(parsed)["hard_macro_io_reference"]
    assert note["needs_parent_launch_check"] and note["insertion_sum_ps"] is None
