"""Core source arrival must use the selected corner, in generated and FF-only sessions."""
import subprocess
from pathlib import Path
import gen_phys as G
import schema as S
from test_corelat import pair_with_core


def plan_with_core(*args, **kwargs):
    raw = pair_with_core(*args, **kwargs)
    raw["partition_types"]["fa"]["hard_cores"] = [{"inst": "u_c"}]
    return S.Plan(raw)


def test_generated_core_overlay_tracks_corner_and_fallback():
    p = plan_with_core(430, 350)
    assert G.core_tap_rows(p, "fa")[0][3:] == (180, 430)
    assert G.core_tap_rows(p, "fa", "FF")[0][3:] == (147.5, 350)
    text = G.core_tap_ff_sdc(p, "fa")
    assert "-147.5000 [get_ports clk_c0]" in text
    assert "-180.0000" not in text
    p = plan_with_core(520, None, die_ff=200)
    assert "-221.2000 [get_ports clk_c0]" in G.core_tap_ff_sdc(p, "fa")


def test_runtime_ff_binding_and_missing_overlay_fail_closed(tmp_path):
    helper = Path(G.__file__).with_name("vclk_corner.tcl")
    (tmp_path / "vclk_corner.tcl").write_text(helper.read_text())
    (tmp_path / "constraint.sdc").write_text(
        "# OT_CORE_TAP_CORNER_FILE core_taps_ff.sdc\n"
        "set_clock_latency -source -clock clk -180.0000 [get_ports clk_c0]\n")
    (tmp_path / "core_taps_ff.sdc").write_text(
        "set_clock_latency -source -clock clk -147.5000 [get_ports clk_c0]\n")
    fixture = r"""
proc get_ports {p} {return $p}
proc set_clock_latency {args} {puts "LATENCY [join $args { }]"}
proc read_sdc {p} {uplevel #0 [list source $p]}
source vclk_corner.tcl
ot_core_tap_bind ff
ot_core_tap_bind tt
file delete core_taps_ff.sdc
if {![catch {ot_core_tap_bind ff} msg]} {error "missing overlay accepted"}
puts "EXPECTED $msg"
"""
    result = subprocess.run(["tclsh"], input=fixture, text=True, cwd=tmp_path,
                            capture_output=True, check=True)
    assert "LATENCY -source -clock clk -147.5000 clk_c0" in result.stdout
    assert "LATENCY -source -clock clk -180.0000 clk_c0" in result.stdout
    assert "EXPECTED core tap corner: missing FF overlay" in result.stdout
    assert not result.stderr


def test_unmarked_kit_ignores_stale_overlay(tmp_path):
    helper = Path(G.__file__).with_name("vclk_corner.tcl")
    (tmp_path / "vclk_corner.tcl").write_text(helper.read_text())
    (tmp_path / "constraint.sdc").write_text("# historical kit\n")
    (tmp_path / "core_taps_ff.sdc").write_text("error stale_overlay_loaded\n")
    result = subprocess.run(["tclsh"], input="source vclk_corner.tcl\not_core_tap_bind ff\nputs OK\n",
                            text=True, cwd=tmp_path, capture_output=True, check=True)
    assert result.stdout.strip() == "OK"
    assert not result.stderr


def test_bare_hard_wrapper_core_tap_names_its_contents_instance():
    # DIE-KV-60/phy 11-01 variant C: a bare hard wrapper (no hard_cores[]) puts its macro clock pin on an early core
    # tap named by contents[].physical_inst; a name matching no instance still fails closed.
    raw = pair_with_core(430, 350)
    t = raw["partition_types"]["fa"]
    t["hard"] = True
    t.pop("hard_cores", None)
    t["contents"] = [{"inst": "phy", "physical_inst": "u_c"}]
    p = S.Plan(raw)
    assert S.bare_hard(p.types["fa"])
    assert [r[:3] for r in G.core_tap_rows(p, "fa")] == [("clk_c0", "u_c", "*")]
    t["contents"] = [{"inst": "phy", "physical_inst": "u_other"}]
    try:
        G.core_tap_rows(S.Plan(raw), "fa")
    except ValueError as e:
        assert "names no hard_cores[]" in str(e)
    else:
        raise AssertionError("unmatched core tap accepted")


# ---- SIGN-QC-REST 12-22: a comment-only core_taps_ff.sdc must never reach an FF run (cbn_q11__cl5cc92dfe) ----
import pytest  # noqa: E402
import signoff as SO  # noqa: E402


def _kit(tmp_path, golden_extra, overlay):
    g = tmp_path / "constraint.sdc"
    g.write_text("# OT_CORE_TAP_CORNER_FILE core_taps_ff.sdc\n" + golden_extra)
    (tmp_path / "core_taps_ff.sdc").write_text(overlay)
    return g


EARLY = "# CP2 early core tap clk_c0 (u/CLK: internal 10 ps): the spine delivers it 568.1 ps early\nset_clock_latency -source -clock clk -568.1 [get_ports clk_c0]\n"


def test_comment_only_overlay_is_refused_at_sign_off(tmp_path):
    g = _kit(tmp_path, EARLY, "# CP2 FF core taps: none\n")
    with pytest.raises(ValueError, match="holds no command"):
        SO.copy_core_tap_overlay(g, tmp_path / "out")
    assert not (tmp_path / "out" / "core_taps_ff.sdc").exists()


def test_early_core_taps_with_an_overlay_that_sets_no_latency_are_refused(tmp_path):
    g = _kit(tmp_path, EARLY, "set_input_delay 5 -clock vclk [get_ports a]\n")
    with pytest.raises(ValueError, match="sets no clock latency"):
        SO.copy_core_tap_overlay(g, tmp_path / "out")


def test_overlay_with_the_ff_latency_is_copied(tmp_path):
    g = _kit(tmp_path, EARLY, "# CP2 FF core tap clk_c0\nset_clock_latency -source -clock clk -455.57 [get_ports clk_c0]\n")
    assert SO.copy_core_tap_overlay(g, tmp_path / "out") is True
    assert "-455.57" in (tmp_path / "out" / "core_taps_ff.sdc").read_text()


def test_unmarked_kit_is_untouched_by_the_new_refusal(tmp_path):
    g = tmp_path / "constraint.sdc"
    g.write_text(EARLY)
    (tmp_path / "core_taps_ff.sdc").write_text("# stale\n")
    assert SO.copy_core_tap_overlay(g, tmp_path / "out") is False


def test_generator_refuses_to_write_a_comment_only_overlay(monkeypatch):
    import gen_phys as G
    monkeypatch.setattr(G, "core_tap_rows", lambda P, tn, corner="TT", pending=None: [("clk_c0", "u", "CLK", 568.1, 10.0)])
    monkeypatch.setattr(G, "edge_clock_latency_tcl", lambda P, tn, c: "")
    monkeypatch.setattr(G, "core_tap_ff_sdc", lambda P, tn: "# CP2 FF core taps: none\n")
    with pytest.raises(ValueError, match="no clock latency"):
        G.ff_overlay_text(None, "t")
    monkeypatch.setattr(G, "core_tap_ff_sdc", lambda P, tn: "# CP2 FF core tap\nset_clock_latency -source -clock clk -455.57 [get_ports clk_c0]\n")
    assert "-455.57" in G.ff_overlay_text(None, "t")
    monkeypatch.setattr(G, "core_tap_rows", lambda P, tn, corner="TT", pending=None: [])           # edge clocks only: any command line is enough
    monkeypatch.setattr(G, "core_tap_ff_sdc", lambda P, tn: "")
    monkeypatch.setattr(G, "edge_clock_latency_tcl", lambda P, tn, c: "set_clock_latency -source -early 1 [get_clocks e]\n")
    assert G.ff_overlay_text(None, "t")


def test_generator_each_refusal_alone(monkeypatch):
    import gen_phys as G
    monkeypatch.setattr(G, "edge_clock_latency_tcl", lambda P, tn, c: "")
    # (a) no early core tap rows, overlay without any command line
    monkeypatch.setattr(G, "core_tap_rows", lambda P, tn, corner="TT", pending=None: [])
    monkeypatch.setattr(G, "core_tap_ff_sdc", lambda P, tn: "# only a comment\n")
    with pytest.raises(ValueError, match="no clock latency"):
        G.ff_overlay_text(None, "t")
    # (b) early core taps, the overlay has a command but none sets a source latency
    monkeypatch.setattr(G, "core_tap_rows", lambda P, tn, corner="TT", pending=None: [("clk_c0", "u", "CLK", 568.1, 10.0)])
    monkeypatch.setattr(G, "core_tap_ff_sdc", lambda P, tn: "set_input_delay 1 -clock vclk [get_ports a]\n")
    with pytest.raises(ValueError, match="no clock latency"):
        G.ff_overlay_text(None, "t")


def test_the_kit_writer_goes_through_the_checked_overlay():
    import inspect
    import gen_phys as G
    src = inspect.getsource(G.write_type_kit)
    assert "ff_overlay_text(P, tn)" in src and "core_tap_ff_sdc(P, tn) + edge_clock_latency_tcl" not in src
