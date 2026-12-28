"""C-FWDCLK-PHASE-BALANCE (QC-R3-SCCLK 11-29): fwdclk_balance.tcl pads early forwarded-clock export branches at the port.
Pure decision helpers under tclsh; wiring into cts_post.tcl (opt-in, after the tap balance, before PG connect), the kit file list
and the config.mk env pass-through."""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
TCL = HERE / "fwdclk_balance.tcl"


def tcl(body):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "t.tcl"
        p.write_text(f"set ::ot_fwb_lib_only 1\nsource {TCL}\n{body}\n")
        r = subprocess.run([tclsh, str(p)], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    assert r.returncode == 0, r.stderr
    return r.stdout.split()


def test_need_only_early_branches():
    # measured TT d-f max at the export pins (QC probes): 251.2 (st_b x_st_a_o near tap), 192.5 (coll_core out_data), 114.2, -496.6
    assert tcl("puts [ot_fwb_need 251.2 60]; puts [ot_fwb_need 60 60]; puts [ot_fwb_need 59.9 60]; puts [ot_fwb_need -496.6 60]; "
               "puts [ot_fwb_need {} 60]") == ["1", "0", "0", "0", "0"]


def test_keep_needs_gain_and_min_floor():
    out = tcl("puts [ot_fwb_keep {251.2 195.8} {230.0 175.0} -285 2]; "   # improves, min ok -> keep
              "puts [ot_fwb_keep {251.2 195.8} {250.0 195.0} -285 2]; "   # < gain -> drop
              "puts [ot_fwb_keep {-200.0 -280.0} {-230.0 -300.0} -285 2]; "  # would push min under the floor -> drop
              "puts [ot_fwb_keep {100 50} {{} 40} -285 2]")                  # lost a measurement -> drop
    assert out == ["1", "0", "0", "0"]


def test_bus_of_port_names():
    assert tcl("puts [ot_fwb_bus_of fclk_out_x_st_a_o]; puts [ot_fwb_bus_of {fclk_out_io_collective__out_data[0]}]; "
               "puts \"<[ot_fwb_bus_of clk_t3]>\"") == ["x_st_a_o", "io_collective__out_data", "<>"]


def test_knob_defaults_and_env():
    assert tcl("puts [ot_fwb_knob OT_FWB_HI 60]; set ::env(OT_FWB_HI) 40; puts [ot_fwb_knob OT_FWB_HI 60]; "
               "set ::env(OT_FWB_HI) {}; puts [ot_fwb_knob OT_FWB_HI 60]") == ["60", "40", "60"]


def test_only_delays_and_is_fail_soft():
    t = TCL.read_text()
    # the hook never removes or resizes existing cells, never writes SDC, and an error is a WARN line, not a CTS failure
    assert "set_clock_latency" not in t and "write_sdc" not in t and "set_output_delay" not in t
    assert re.search(r'catch \{ ot_fwb_run \} e\]\} \{', t) and "OT_FWB WARN: not applied (rolled back" in t
    assert "setDoNotTouch 1" in t and "setSigType CLOCK" in t


def test_wired_opt_in_into_cts_post_and_kit():
    post = (HERE / "cts_post.tcl").read_text()
    i = post.index("fwdclk_balance.tcl")
    assert post.index("tap_balance.tcl") < i < post.index("pg_connect.tcl")
    assert 'OT_FWDCLK_BALANCE) eq "1"' in post
    gp = (HERE / "gen_phys.py").read_text()
    assert '"tap_insertion.tcl", "fwdclk_balance.tcl"' in gp
    assert 'export OT_FWDCLK_BALANCE = 1' in gp


def test_window_against_stock_receiver_window():
    # cws3_o dry run at the 12-buffer cap: 77.5 / -70.0 is outside the internal target but inside the stock window
    assert tcl("puts [ot_fwb_window 77.5 -70.0 171.6 -385]; puts [ot_fwb_window 172.0 0 171.6 -385]; "
               "puts [ot_fwb_window 50 -390 171.6 -385]; puts [ot_fwb_window {} -1 171.6 -385]") == ["PASS", "FAIL", "FAIL", "NA"]


MOCK = r"""
namespace eval odb {}
set ::log {}
set ::cnt 0
proc mkobj {kind} { incr ::cnt; set o "o${::cnt}_$kind"; set ::st($o,net) ""; set ::st($o,dt) 0; set ::st($o,name) ""; set ::alive($o) 1
  proc $o {cmd args} "mockdo $o \$cmd \$args"; return $o }
proc mockdo {o cmd a} {
  switch -- $cmd {
    getNet { return $::st($o,net) }
    getName { return $::st($o,name) }
    rename {
      set new [lindex $a 0]
      if {$::st($o,dt) || [info exists ::names($new)]} { return 0 }
      set ::st($o,name) $new
      set ::names($new) 1
      return 1
    }
    connect { set ::st($o,net) [lindex $a 0] }
    disconnect { set ::st($o,net) "" }
    isDoNotTouch { return $::st($o,dt) }
    setDoNotTouch { set ::st($o,dt) [lindex $a 0] }
    findITerm { set it "${o}_[lindex $a 0]"; if {![info exists ::st($it,net)]} { set ::st($it,net) ""; proc $it {cmd args} "mockdo $it \$cmd \$args" }; return $it }
    findInst { return [expr {[info exists ::inst_names([lindex $a 0])] ? "X" : "NULL"}] }
    findNet { return [expr {[info exists ::names([lindex $a 0])] ? "X" : "NULL"}] }
    getNets { return [expr {[info exists ::net_objects] ? $::net_objects : {}}] }
    getBTerms { return [expr {[info exists ::port_objects] ? $::port_objects : {}}] }
    findBTerm { return [expr {[info exists ::port_names([lindex $a 0])] ? "X" : "NULL"}] }
    default { return "" }
  }
}
proc odb::dbInst_create {block bm name} { set ::names($name) 1; return [mkobj dbInst] }
proc odb::dbNet_create {block name} { set ::names($name) 1; return [mkobj dbNet] }
proc odb::dbInst_destroy {o} { unset ::alive($o) }
proc odb::dbNet_destroy {o} { unset ::alive($o) }
set blk [mkobj block]
set orig [mkobj dbNet]
set bt [mkobj bterm]
$bt connect $orig
$orig setDoNotTouch 1
set ::ot_fwb_orig {}; set ::ot_fwb_objs {}
set r [dict create port {fclk_out_x[0]} bt $bt tag fclk_out_x_0_ px 0 py 0 n 0 last {} made {}]
"""


def test_insert_remove_rollback_restore_port_net():
    out = tcl(MOCK + r"""
set r [ot_fwb_insert $blk BUF A Y $r]
set n1 [$bt getNet]
set r [ot_fwb_insert $blk BUF A Y $r]
set n2 [$bt getNet]
puts [expr {$n1 ne $orig && $n2 ne $n1}]
puts [expr {[[lindex [dict get $r made] 2]_A getNet] eq $n1}]
set r [ot_fwb_remove_last $r]
puts [expr {[$bt getNet] eq $n1}]
puts [llength $::ot_fwb_objs]
puts [ot_fwb_rollback $blk]
puts [expr {[$bt getNet] eq $orig}]
puts [$orig isDoNotTouch]
puts [llength [array names ::alive *_dbInst]]
""")
    # 2 inserts chain port <- b1 <- b2; drop restores b1; rollback destroys b1 and puts the port back on its own net, dont_touch kept
    assert out == ["1", "1", "1", "2", "1", "1", "1", "0"]


def test_padded_output_keeps_distinct_export_name_and_rollback():
    out = tcl(MOCK + r"""
set port [dict get $r port]
set ::st($orig,name) $port
set ::names(ot_fwb_src_fclk_out_x_0_) 1
set ::port_names(ot_fwb_src_fclk_out_x_0__1) 1
set ::inst_names(ot_fwb_src_fclk_out_x_0__2) 1
set vector_net [mkobj dbNet]
set ::st($vector_net,name) {ot_fwb_src_fclk_out_x_0__3[7]}
set vector_port [mkobj bterm]
set ::st($vector_port,name) {ot_fwb_src_fclk_out_x_0__4[1]}
set ::net_objects [list $vector_net]
set ::port_objects [list $vector_port]
ot_fwb_export_names $blk [list $r]
puts [expr {[$orig getName] eq $port}]
set r [ot_fwb_insert $blk BUF A Y $r]
set leaf [$bt getNet]
ot_fwb_export_names $blk [list $r]
puts [$orig getName]
puts [expr {[$bt getNet] eq $leaf && [[lindex [dict get $r made] 0]_A getNet] eq $orig}]
puts [$orig isDoNotTouch]
puts [ot_fwb_rollback $blk]
puts [expr {[$orig getName] eq $port && [$bt getNet] eq $orig && [$orig isDoNotTouch]}]
""")
    assert out == [
        "1", "OT_FWB", "EXPORT", "fclk_out_x[0]", "source", "net", "ot_fwb_src_fclk_out_x_0__5",
        "ot_fwb_src_fclk_out_x_0__5", "1", "1", "1", "1",
    ]


def test_rerun_names_are_unique():
    out = tcl(MOCK + r"""
set ::inst_names(ot_fwb_fclk_out_x_0__0) 1
set ::names(ot_fwb_n_fclk_out_x_0__1) 1
set r [ot_fwb_insert $blk BUF A Y $r]
puts [lsort [array names ::names ot_fwb_*_2]]
""")
    assert out == ["ot_fwb_fclk_out_x_0__2", "ot_fwb_n_fclk_out_x_0__2"]


def test_gen_phys_passes_every_knob():
    gp = (HERE / "gen_phys.py").read_text()
    for k in ("OT_FWB_HI", "OT_FWB_LO", "OT_FWB_GAIN", "OT_FWB_MAX", "OT_FWB_BUFS", "OT_FWB_CLOCK", "OT_FWB_WIN_HI", "OT_FWB_WIN_LO", "OT_FWB_SINGLE_START"):
        assert f'"{k}"' in gp, k


def test_default_on_with_opt_out():
    # DEFAULT ON 11-29 (OWNER tools-default-on-checks): gen_phys exports the flag unless the gen env says OT_FWDCLK_BALANCE=0
    gp = (HERE / "gen_phys.py").read_text()
    assert 'os.environ.get("OT_FWDCLK_BALANCE", "1").strip() != "0"' in gp
    assert 'os.environ.get("OT_FWDCLK_BALANCE", "").strip() == "1"' not in gp
    assert "set lim [ot_fwb_knob OT_FWB_MAX 16]" in TCL.read_text()


def test_rollback_after_padding_with_dont_touch_buffer_nets():
    """GRT-TOOLING: c3x t1 (ODB-0375).  After padding the inserted nets are dont_touch; the BTerm sits on the last one; rollback must still restore."""
    strict = MOCK.replace('disconnect { set ::st($o,net) "" }',
                          'disconnect { if {$::st($o,net) ne "" && $::st($::st($o,net),dt)} { error "ODB-0375 Attempt to disconnect bterm of dont_touch net" }; set ::st($o,net) "" }')
    assert strict != MOCK
    out = tcl(strict + r"""
set r [ot_fwb_insert $blk BUF A Y $r]
set r [ot_fwb_insert $blk BUF A Y $r]
foreach o [dict get $r made] { $o setDoNotTouch 1 }
puts [ot_fwb_rollback $blk]
puts [expr {[$bt getNet] eq $orig}]
puts [$orig isDoNotTouch]
""")
    assert out == ["2", "1", "1"]


PORTS = r"""
proc get_ports {quiet pats} {
  # like OpenSTA: "x[*]" finds the bits of x, any other name only itself
  set pat [lindex $pats 0]
  set out {}
  foreach q $::all {
    if {[string range $pat end-2 end] eq {[*]}} {
      set stem [string range $pat 0 end-2]
      if {[string range $q 0 [expr {[string length $stem] - 1}]] eq $stem} { lappend out $q }
    } elseif {$q eq $pat} { lappend out $q }
  }
  return $out
}
"""


def data_ports(ports, x, single):
    return tcl(PORTS + f"set ::all {{{' '.join(ports)}}}\nputs [join [ot_fwb_data_ports {x} {single}] \\n]")


def test_single_bit_start_port_only_with_the_switch():
    ports = ["fclk_out_grp", "grp[0]", "grp[1]", "cland_fstart_out_grp", "cland_fstart_out_grp2"]
    assert data_ports(ports, "grp", 0) == ["grp[0]", "grp[1]"]
    assert data_ports(ports, "grp", 1) == ["grp[0]", "grp[1]", "cland_fstart_out_grp"]


def test_single_bit_start_port_without_a_data_bus():
    assert data_ports(["cland_fstart_out_a"], "a", 0) == []
    assert data_ports(["cland_fstart_out_a"], "a", 1) == ["cland_fstart_out_a"]


def test_indexed_start_port_is_the_same_with_and_without_the_switch():
    ports = ["grp[0]", "cland_fstart_out_grp[0]", "cland_fstart_out_grp"]   # the plain name next to an index = the bus itself
    want = ["grp[0]", "cland_fstart_out_grp[0]"]
    assert data_ports(ports, "grp", 0) == want and data_ports(ports, "grp", 1) == want


def test_single_start_is_off_by_default_and_read_by_the_run():
    t = TCL.read_text()
    assert "[ot_fwb_knob OT_FWB_SINGLE_START 0]" in t and "[ot_fwb_data_ports $x $single]" in t
    gp = (HERE / "gen_phys.py").read_text()
    assert "export OT_FWB_SINGLE_START" not in gp                            # passed through only when the kit's env sets it
