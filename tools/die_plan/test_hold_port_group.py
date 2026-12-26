"""HOLD-PORT-GROUP 12-25: an FF hold margin of their own for named input ports (OT_PREGRT_HOLD_PORT_GROUP)."""
import shutil
import subprocess
from pathlib import Path

import pytest

import pregrt_ff_hold as PG

HERE = Path(__file__).resolve().parent
BEG, END = "  # HOLD-PORT-GROUP 12-25", "  # repair_timing seats a hold cell at its driver"
STUB = r"""
proc get_full_name {p} { return $p }
proc get_property {pe k} { dict get $pe $k }
proc find_timing_paths {args} { set ::ftp $args; return $::left }
proc ot_hold_pad {tag m budget dir} {
  puts "PAD $tag $m floor $::env(OT_HOLD_PAD_SETUP_FLOOR) [expr {[info exists ::ot_hp_to] ? "to $::ot_hp_to" : "from $::ot_hp_from"}]"
  if {[info exists ::env(OT_HOLD_PAD_CELL)]} { puts "CELL $::env(OT_HOLD_PAD_CELL) $::env(OT_HOLD_PAD_FF_PS) $::env(OT_HOLD_PAD_TT_PS)" }
  set n [lindex $::counts 0]; set ::counts [lrange $::counts 1 end]
  if {$n eq "boom"} { error "tool" }
  return $n
}
proc ot_hp_out_margin {word ports} { if {$word eq "9@bad"} { error "9@bad: no port bad" }; return [string map {80@fclk_out_a 301.5} $word] }
set pg_out {a_o[0] a_o[1] fclk_out_a rst_o}
set pg_in {lepk_i0[0] lepk_i0[1] cland_dn_ready_lepk_i0 coll_i3[0] start_i}
"""


def run(tmp_path, counts, env="", cfg="", left="", rc=0):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    s = PG.TAIL
    block = s[s.index("proc ot_hp_group_cfg"):s.index("set pg_auto ")] + s[s.index(BEG):s.index(END)]
    (tmp_path / "config.mk").write_text(cfg)
    (tmp_path / "t.tcl").write_text(STUB + env + f"\nset counts {{{counts}}}; set left {{{left}}}\n" + block
                                    + "\nputs \"END [expr {[info exists ::ot_hp_from] || [info exists ::ot_hp_to]}] [info exists ::env(OT_HOLD_PAD_SETUP_FLOOR)]\"\n")
    r = subprocess.run(["tclsh", str(tmp_path / "t.tcl")], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    assert r.returncode == rc, r.stdout + r.stderr
    return r.stdout.splitlines()


GROUP = "export OT_PREGRT_HOLD_PORT_GROUP = 85 50 lepk_i0* cland_*_lepk_i0\n"


def test_off_by_default(tmp_path):
    assert run(tmp_path, "5") == ["END 0 0"]


def test_only_the_named_ports_get_the_margin_and_floor(tmp_path):
    out = run(tmp_path, "7 2 0", cfg=GROUP, left="{slack 12.5 startpoint lepk_i0[0] endpoint u/q/D}")
    assert out[0] == "PAD port_group1_1 85 floor 50 from {lepk_i0[0]} {lepk_i0[1]} cland_dn_ready_lepk_i0"
    assert sum(x.startswith("PAD") for x in out) == 3
    assert "OT_PREGRT_FF_HOLD port group 1 ends below 85 after the build: 1" in out
    assert (tmp_path / "pregrt_hold_port_group.tsv").read_text() == "85\t12.50\tlepk_i0[0]\tu/q/D\n"
    assert out[-1] == "END 0 0"                       # nothing leaks into the later passes


@pytest.mark.parametrize("cfg,counts", [("85 50 nosuch*", "1"), ("85 x lepk_i0*", "1"), ("85 50", "1"), ("85 50 lepk_i0*", "boom"), (";", "1")])
@pytest.mark.parametrize("var", ["PORT", "OUT"])
def test_a_bad_setting_or_tool_error_stops_the_kit(tmp_path, var, cfg, counts):
    cfg = cfg.replace("lepk_i0*", "a_o*") if var == "OUT" else cfg
    out = run(tmp_path, counts, env=f"set ::env(OT_PREGRT_HOLD_{var}_GROUP) {{{cfg}}}", rc=200)   # run_kit.sh: step rc >= 128 = no 4_cts.odb to GRT
    assert out[-1].startswith("OT_PREGRT_FF_HOLD PORT-GROUP STOP group")


@pytest.mark.parametrize("line", ["export OT_PREGRT_HOLD_OUT_GROUP := 12 60 rst_o", "OT_PREGRT_HOLD_OUT_GROUP = 12 60 rst_o", "export OT_PREGRT_HOLD_OUT_GROUP ="])
def test_a_setting_the_hook_cannot_read_stops_the_kit(tmp_path, line):
    out = run(tmp_path, "0", cfg="A = 1\n" + line + "\n", rc=200)
    assert out == [f"OT_PREGRT_FF_HOLD PORT-GROUP STOP OT_PREGRT_HOLD_OUT_GROUP is in config.mk but not as a line "
                   "'export OT_PREGRT_HOLD_OUT_GROUP = <groups>': 4_cts.odb unchanged, no route without the ordered port margins"]


def test_a_comment_is_no_setting(tmp_path):
    assert run(tmp_path, "0", cfg="# OT_PREGRT_HOLD_OUT_GROUP is not used here\n") == ["END 0 0"]


def test_every_way_out_without_the_groups_is_guarded():
    s = PG.TAIL
    for way in ("OT_PREGRT_FF_HOLD AUTO skip", "OT_PREGRT_FF_HOLD SKIP setup", "OT_PREGRT_FF_HOLD FALLBACK $pg_fail"):
        i = s.index('puts "' + way)
        assert "ot_hp_group_guard" in s[i:i + 420], way


def test_groups_run_in_order_and_a_bad_one_is_reported_with_the_rest(tmp_path):
    cfg = "export OT_PREGRT_HOLD_PORT_GROUP = 85 50 lepk_i0* ; 85 50 nosuch* ; 35 40 *\n"
    out = run(tmp_path, "0 0", cfg=cfg, left="{slack 1 startpoint a endpoint b}", rc=200)
    assert out[0].startswith("PAD port_group1_1 85 floor 50 from {lepk_i0[0]} {lepk_i0[1]}")
    assert any(x.startswith("OT_PREGRT_FF_HOLD port group 2 ERROR no input port matches") for x in out)
    assert any(x.startswith("PAD port_group3_1 35 floor 40") and x.endswith("start_i") for x in out)
    assert [x.split("\t")[0] for x in (tmp_path / "pregrt_hold_port_group.tsv").read_text().splitlines()] == ["85", "35"]
    assert out[-1].startswith("OT_PREGRT_FF_HOLD PORT-GROUP STOP group 2 failed")


def test_the_pad_query_is_limited_to_the_group():
    s = (HERE / "hold_pad.tcl").read_text()
    assert "find_timing_paths -path_delay min {*}$hp_from " in s and "[list -from $::ot_hp_from] : {}" in s


def test_output_ports_follow_the_input_groups_with_a_clock_relative_margin(tmp_path):
    cfg = GROUP + "export OT_PREGRT_HOLD_OUT_GROUP = 80@fclk_out_a 50 a_o* ; 9@bad 50 a_o* ; 5@vclk 50 nosuch ; 12 60 rst_o\n"
    out = run(tmp_path, "0 3 0 0", cfg=cfg, rc=200)
    pads = [x for x in out if x.startswith("PAD")]
    assert pads[0].startswith("PAD port_group1_1 85 floor 50 from ")
    assert pads[1:] == ["PAD port_group2_1 301.5 floor 50 to {a_o[0]} {a_o[1]}", "PAD port_group2_2 301.5 floor 50 to {a_o[0]} {a_o[1]}",
                        "PAD port_group5_1 12 floor 60 to rst_o"]
    assert any(x.startswith("OT_PREGRT_FF_HOLD port group 3 ERROR 9@bad: no port bad") for x in out)
    assert any(x.startswith("OT_PREGRT_FF_HOLD port group 4 ERROR no output port matches") for x in out)
    assert out[-1].startswith("OT_PREGRT_FF_HOLD PORT-GROUP STOP group 3, 4 failed")


def test_an_input_group_takes_no_clock_relative_margin(tmp_path):
    out = run(tmp_path, "1", cfg="export OT_PREGRT_HOLD_PORT_GROUP = 80@vclk 50 lepk_i0*\n", rc=200)
    assert any("port group 1 ERROR want: margin" in x for x in out)


@pytest.mark.parametrize("word,paths,slack2,want", [
    ("40", "pe", "0", "40"), ("102@vclk", "pe", "0", "291.2"), ("80@fclk_out_a", "pe", "0", "289.2"), ("80@gone", "pe", "0", "ERR"), ("80@vclk", "", "0", "ERR"),
    ("102@vclk", "pe pf", "239.2", "291.2"),                                  # two ports, 40 ps apart in arrival, same required time: one margin fits both
    ("102@vclk", "pe pf", "209.2", "ERR"), ("102@vclk", "pf pe", "209.2", "ERR")])   # required times 30 ps apart: one of them would miss its order
def test_out_margin_uses_the_sessions_own_contract(tmp_path, word, paths, slack2, want):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    s = (HERE / "hold_pad.tcl").read_text()
    body = s[s.index("proc ot_hp_out_margin"):s.index("proc ot_hold_pad ")]
    stub = r"""
namespace eval ord { proc get_db_block {} { return blk } }
proc blk {m n} { expr {$n eq "gone" ? "NULL" : "bt"} }
proc bt {m} { return net }; proc net {m} { return it }
proc it {m} { switch $m isOutputSignal { return 1 } getInst { return inst } getMTerm { return mt } }
proc inst {m} { return ot_fwb_0 }; proc mt {m} { return Y }; proc get_pins {n} { return $n }
proc get_full_name {p} { return $p }
proc pe {k} { return 390e-12 }; proc pf {k} { return 430e-12 }
proc find_timing_paths {args} { return {PATHS} }
proc get_property {o k} { switch $k { endpoint { return port_$o } slack { return [expr {$o eq "pe" ? 199.2 : SLACK2}] } default { return [expr {$o eq "ot_fwb_0/Y" ? 400.0 : "x"}] } } }
set ::env(OT_VCLK_FF) 380
""".replace("PATHS", paths).replace("SLACK2", slack2)
    (tmp_path / "m.tcl").write_text(stub + body + "\nputs [expr {[catch {ot_hp_out_margin %s p} m] ? \"ERR\" : $m}]\n" % word)
    r = subprocess.run(["tclsh", str(tmp_path / "m.tcl")], capture_output=True, text=True)
    assert r.stdout.splitlines()[-1:] == [want], r.stdout + r.stderr


def test_a_group_can_name_a_finer_pad_cell_and_the_next_group_is_back_on_the_default(tmp_path):
    cfg = "export OT_PREGRT_HOLD_OUT_GROUP = 88 370 cell=HB2,18,34 rst_o ; 12 60 rst_o\n"
    out = run(tmp_path, "0 0", cfg=cfg)
    assert [x for x in out if x.startswith(("PAD", "CELL"))] == ["PAD port_group1_1 88 floor 370 to rst_o", "CELL HB2 18 34",
                                                                 "PAD port_group2_1 12 floor 60 to rst_o"]


@pytest.mark.parametrize("box,want", [("0 50 1 51", "6.0 0"), ("99 50 100 51", "-6.0 0"), ("50 0 51 1", "0 6.0"), ("50 199 51 200", "0 -6.0")])
def test_output_pads_step_away_from_the_ports_own_edge(tmp_path, box, want):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    s = (HERE / "hold_pad.tcl").read_text()
    body = s[s.index("proc ot_hp_inward"):s.index("# HOLD-OUT-GROUP margin word")]
    stub = r"""
proc ot_hp_env {k d} { return $d }
proc rect {l m} { lindex $l [lsearch {xMin yMin xMax yMax} $m] }
proc die {m} { rect {0 0 100 200} $m }; proc box {m} { rect {BOX} $m }
proc blk {m args} { expr {$m eq "getDieArea" ? "die" : "bt"} }; proc bt {m} { return box }
""".replace("BOX", box)
    (tmp_path / "i.tcl").write_text(stub + body + "puts [ot_hp_inward blk p]\n")
    r = subprocess.run(["tclsh", str(tmp_path / "i.tcl")], capture_output=True, text=True)
    assert r.stdout.strip() == want, r.stdout + r.stderr


# a register r* or a buffer b* drives output port p*; both sit 2 um inside the left die edge of a 100 x 200 um block
NETLIST = r"""
namespace eval ord { proc get_db_block {} { return blk }; proc dbu_to_microns {v} { expr {$v / 1000.0} } }
proc get_full_name {p} { return $p }; proc get_pins {n} { return $n }; proc get_lib_cells {args} { return lc }; proc unset_dont_use {l} {}
proc all_registers {args} { return {} }; proc get_property {pe k} { dict get $pe $k }
proc insert_buffer {args} { puts "INSERT $args" }
proc find_timing_paths {args} {
  if {![dict exists $args -to] || [dict exists $args -from]} { return {} }
  set r {}; foreach p [dict get $args -to] { lappend r [dict create slack [expr {[dict get $args -path_delay] eq "min" ? 0.0 : 900.0}] endpoint $p] }; return $r
}
proc rect {l m} { lindex $l [lsearch {xMin yMin xMax yMax} $m] }
proc die {m} { rect {0 0 100 200} $m }; proc box {m} { rect {0 50 1 51} $m }
proc mk {name map} { proc $name {m args} [list apply {{map m args} { if {![dict exists $map $m]} { error "stub: no $m" }; return [dict get $map $m] }} $map]\ \$m }
proc blk {m args} { switch $m getDieArea { return die } getInsts { return {b0 r1 b2} } findBTerm { set n [lindex $args 0]; return [expr {[info commands T_$n] eq "" ? "NULL" : "T_$n"}] } }
foreach {port inst seq extra} {p0 b0 0 {} r1 r1 1 {} p2 b2 0 T_p3} {
  mk T_$port [list getIoType OUTPUT getNet NO_$port getBBox box]
  mk NO_$port [list getSigType SIGNAL getBTerms [concat T_$port $extra] getITerms Y_$inst isDoNotTouch 0]
  mk NI_$port [list getSigType SIGNAL getBTerms {} isDoNotTouch 0]
  mk $inst [list getMaster M_$inst isDoNotTouch 0 getITerms [list Y_$inst A_$inst C_$inst] getName $inst getLocation {2000 50000}]
  mk M_$inst [list isBlock 0 isSequential $seq]
  mk Y_$inst [list isOutputSignal 1 getInst $inst getMTerm MY getNet NO_$port]
  mk A_$inst [list isOutputSignal 0 getInst $inst getMTerm MA getNet NI_$port]
  mk C_$inst [list isOutputSignal 0 getInst $inst getMTerm MC getNet NULL]
}
mk MY {getIoType OUTPUT getSigType SIGNAL getName Y}; mk MA {getIoType INPUT getSigType SIGNAL getName A}; mk MC {getIoType INPUT getSigType CLOCK getName CLK}
"""


def pad_outputs(tmp_path, ports, src=None):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    s = src or (HERE / "hold_pad.tcl").read_text()
    (tmp_path / "p.tcl").write_text(NETLIST + s[s.index("proc ot_hp_untouchable"):]
                                    + f"\nset ::ot_hp_to {{{ports}}}\nputs \"CELLS [ot_hold_pad g 100 0 {tmp_path}]\"\n")
    r = subprocess.run(["tclsh", str(tmp_path / "p.tcl")], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    assert r.returncode == 0, r.stdout + r.stderr
    return r.stdout.splitlines()


def test_output_pads_sit_at_the_output_buffers_input_and_step_inwards(tmp_path):
    out = pad_outputs(tmp_path, "p0")                  # 100 ps / 37 ps = 3 cells; the last one at the buffer, the first one 12 um further inside
    assert [x for x in out if x.startswith("INSERT")] == [
        f"INSERT -buffer_cell HB4xp67_ASAP7_75t_R -load_pins b0/A -location {{{x} 50.0}} -buffer_name hold_pad_g_0_{j}" for j, x in enumerate(("14.0", "8.0", "2.0"))]
    assert out[-1] == "CELLS 3"


@pytest.mark.parametrize("port", ["r1", "p2"])          # driven by a register; on a net with a second output port
def test_an_output_without_its_own_buffer_is_not_padded(tmp_path, port):
    out = pad_outputs(tmp_path, port)
    assert not any(x.startswith("INSERT") for x in out) and out[-1] == "CELLS 0"
    assert any("skipped_nonreg 1 " in x for x in out)
