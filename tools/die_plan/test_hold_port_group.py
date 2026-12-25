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


@pytest.mark.parametrize("word,want", [("40", "40"), ("102@vclk", "291.2"), ("80@fclk_out_a", "289.2"), ("80@gone", "ERR")])
def test_out_margin_uses_the_sessions_own_contract(tmp_path, word, want):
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
proc pe {k} { return 390e-12 }
proc find_timing_paths {args} { return pe }
proc get_property {o k} { expr {$k eq "slack" ? 199.2 : ($o eq "ot_fwb_0/Y" ? 400.0 : "x")} }
set ::env(OT_VCLK_FF) 380
"""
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
