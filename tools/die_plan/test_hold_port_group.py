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
  puts "PAD $tag $m floor $::env(OT_HOLD_PAD_SETUP_FLOOR) from $::ot_hp_from"
  set n [lindex $::counts 0]; set ::counts [lrange $::counts 1 end]
  if {$n eq "boom"} { error "tool" }
  return $n
}
set pg_in {lepk_i0[0] lepk_i0[1] cland_dn_ready_lepk_i0 coll_i3[0] start_i}
"""


def run(tmp_path, counts, env="", cfg="", left=""):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    s = PG.TAIL
    block = s[s.index(BEG):s.index(END)]
    (tmp_path / "config.mk").write_text(cfg)
    (tmp_path / "t.tcl").write_text(STUB + env + f"\nset counts {{{counts}}}; set left {{{left}}}\n" + block
                                    + "\nputs \"END [info exists ::ot_hp_from] [info exists ::env(OT_HOLD_PAD_SETUP_FLOOR)]\"\n")
    r = subprocess.run(["tclsh", str(tmp_path / "t.tcl")], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    assert r.returncode == 0, r.stdout + r.stderr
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


@pytest.mark.parametrize("cfg,counts", [("85 50 nosuch*", "1"), ("85 x lepk_i0*", "1"), ("85 50", "1"), ("85 50 lepk_i0*", "boom")])
def test_a_bad_setting_or_tool_error_keeps_the_base_build(tmp_path, cfg, counts):
    out = run(tmp_path, counts, env=f"set ::env(OT_PREGRT_HOLD_PORT_GROUP) {{{cfg}}}")
    assert any("port group 1 ERROR" in x and "keep the base build" in x for x in out) and out[-1] == "END 0 0"


def test_groups_run_in_order_and_one_bad_group_does_not_stop_the_next(tmp_path):
    cfg = "export OT_PREGRT_HOLD_PORT_GROUP = 85 50 lepk_i0* ; 85 50 nosuch* ; 35 40 *\n"
    out = run(tmp_path, "0 0", cfg=cfg, left="{slack 1 startpoint a endpoint b}")
    assert out[0].startswith("PAD port_group1_1 85 floor 50 from {lepk_i0[0]} {lepk_i0[1]}")
    assert any(x.startswith("OT_PREGRT_FF_HOLD port group 2 ERROR no input port matches") for x in out)
    assert any(x.startswith("PAD port_group3_1 35 floor 40") and x.endswith("start_i") for x in out)
    assert [x.split("\t")[0] for x in (tmp_path / "pregrt_hold_port_group.tsv").read_text().splitlines()] == ["85", "35"]


def test_the_pad_query_is_limited_to_the_group():
    s = (HERE / "hold_pad.tcl").read_text()
    assert "find_timing_paths -path_delay min {*}$hp_from " in s and "[list -from $::ot_hp_from] : {}" in s
