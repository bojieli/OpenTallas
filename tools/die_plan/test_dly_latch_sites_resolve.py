"""DLY-SITE-LEAD / DLY-SITE-DRIVE (FRK-DPL 12-03): dly_latch_sites.tcl resolves a table name whose RAM lead index drifted
and restores a resized latch master.  Mock odb objects in tclsh.
    python3 -m pytest -q tools/die_plan/test_dly_latch_sites_resolve.py"""
import shutil
import subprocess
from pathlib import Path

import pytest

TCL = Path(__file__).with_name("dly_latch_sites.tcl")

MOCK = r"""
proc mkm {n} { proc ::m_$n {op} [list return $n]; return ::m_$n }
proc mki {id name master} {
  set ::nm($id) $name; set ::ms($id) $master
  proc ::$id {op args} [string map [list @ID $id] {
    switch $op { getName {return $::nm(@ID)} getMaster {return [mkm $::ms(@ID)]} swapMaster {set ::ms(@ID) [string range [lindex $args 0] 4 end]; return 1} }
  }]
}
mki i1 {u_bound.u_fl_pd2_ram_pdram_3_107_sg1/q$_DLATCH_N_} DLLx2_ASAP7_75t_R
mki i2 {u_bound.u_pd2_ram_pdram_3_107_sg0.q$_DFF_P_} DFFHQNx1_ASAP7_75t_R
mki i3 {u_bound.u_fl_pd2_ram_pdram_3_9_sg1/q$_DLATCH_N_} DFFLQx4_ASAP7_75t_R
mki i4 {u_bound.u_pd2_ram_pdram_4_1_sg0.q$_DFF_P_} DFFHQNx1_ASAP7_75t_R
mki i5 {u_bound.u_pd5_ram_pdram_4_1_sg0.q$_DFF_P_} DFFHQNx1_ASAP7_75t_R
mki i6 {u_bound.u_fl_pd2_i_astk_E_u_strip_data_p_2_624_pvg2_p3_50_sg1/q$_DLATCH_N_} DLLx1_ASAP7_75t_R
mki i7 {u_bound.u_pd2_i_astk_E_u_strip_data_p_2_624_pvg2_p3_50_sg0.q$_DFF_P_} DFFHQNx1_ASAP7_75t_R
mki i8 {u_bound.u_pd2_chn_q_7_sg0.q$_DFF_P_} DFFHQNx1_ASAP7_75t_R
mki i9 {u_bound.u_pd4_chn_q_7_sg0.q$_DFF_P_} DFFHQNx1_ASAP7_75t_R
proc blk {op args} {
  if {$op eq "getInsts"} {return {i1 i2 i3 i4 i5 i6 i7 i8 i9}}
  foreach i {i1 i2 i3 i4 i5 i6 i7 i8 i9} { if {$::nm($i) eq [lindex $args 0]} {return $i} }
  return NULL
}
namespace eval ord { proc get_db {} {return ::thedb} }
proc ::thedb {op n} { return [mkm $n] }
"""


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_resolve_and_restore(tmp_path):
    t = tmp_path / "t.tcl"
    t.write_text(MOCK + f"source {{{TCL}}}\n" + r"""
puts [ot_dly_site::resolve blk {u_bound.u_fl_pd3_ram_pdram_3_107_sg1/q$_DLATCH_N_}]
puts [ot_dly_site::resolve blk {u_bound.u_pd3_ram_pdram_3_107_sg0.q$_DFF_P_}]
puts [ot_dly_site::resolve blk {u_bound.u_pd3_ram_pdram_4_1_sg0.q$_DFF_P_}]
puts [ot_dly_site::resolve blk {u_bound.u_pd3_ram_pdram_8_1_sg0.q$_DFF_P_}]
puts [ot_dly_site::resolve blk {u_bound.u_fl_pd3_i_astk_E_u_strip_data_p_2_624_pvg2_p3_50_sg1/q$_DLATCH_N_}]
puts [ot_dly_site::resolve blk {u_bound.u_pd3_i_astk_E_u_strip_data_p_2_624_pvg2_p3_50_sg0.q$_DFF_P_}]
puts [ot_dly_site::resolve blk {u_bound.u_pd3_chn_q_7_sg0.q$_DFF_P_}]
puts [ot_dly_site::resolve blk {u_bound.u_pd3_i_astk_W_u_strip_data_p_2_624_pvg2_p3_50_sg1/q$_DLATCH_N_}]
puts [ot_dly_site::restore_master i1 DLLx1_ASAP7_75t_R]
puts $::ms(i1)
puts [ot_dly_site::restore_master i3 DLLx1_ASAP7_75t_R]
puts $::ms(i3)
""")
    out = subprocess.run(["tclsh", str(t)], capture_output=True, text=True, check=True).stdout.split("\n")
    assert out[0] == "u_bound.u_fl_pd2_ram_pdram_3_107_sg1/q$_DLATCH_N_"
    assert out[1] == "u_bound.u_pd2_ram_pdram_3_107_sg0.q$_DFF_P_"
    assert out[2] == "u_bound.u_pd3_ram_pdram_4_1_sg0.q$_DFF_P_"      # two candidates: unresolved
    assert out[3] == "u_bound.u_pd3_ram_pdram_8_1_sg0.q$_DFF_P_"      # none: unresolved
    # astk station-chain names (no _ram_): resolved on L only; two candidates / other chain: unresolved
    assert out[4] == "u_bound.u_fl_pd2_i_astk_E_u_strip_data_p_2_624_pvg2_p3_50_sg1/q$_DLATCH_N_"
    assert out[5] == "u_bound.u_pd2_i_astk_E_u_strip_data_p_2_624_pvg2_p3_50_sg0.q$_DFF_P_"
    assert out[6] == "u_bound.u_pd3_chn_q_7_sg0.q$_DFF_P_"
    assert out[7] == "u_bound.u_pd3_i_astk_W_u_strip_data_p_2_624_pvg2_p3_50_sg1/q$_DLATCH_N_"
    assert out[8:10] == ["1", "DLLx1_ASAP7_75t_R"]
    assert out[10:12] == ["0", "DFFLQx4_ASAP7_75t_R"]                   # a flop swap is not a drive change


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_resolve_astk_depth_drift(tmp_path):
    """DLY-SITE-DEPTH: pd count AND the chain depth (_50 in the table, _67 in the netlist) drift; resolved only when unique."""
    mock = MOCK.replace("proc blk", """mki i10 {u_bound.u_fl_pd3_i_astk_E_u_strip_data_p_2_700_pvg2_p3_67_sg1/q$_DLATCH_N_} DLLx1_ASAP7_75t_R
mki i11 {u_bound.u_fl_pd3_i_astk_E_u_strip_data_p_2_701_pvg2_p3_67_sg1/q$_DLATCH_N_} DLLx1_ASAP7_75t_R
mki i12 {u_bound.u_fl_pd3_i_astk_E_u_strip_data_p_2_701_pvg2_p3_79_sg1/q$_DLATCH_N_} DLLx1_ASAP7_75t_R
proc blk""").replace("{i1 i2 i3 i4 i5 i6 i7 i8 i9}", "{i1 i2 i3 i4 i5 i6 i7 i8 i9 i10 i11 i12}")
    t = tmp_path / "t.tcl"
    t.write_text(mock + f"source {{{TCL}}}\n" + r"""
puts [ot_dly_site::resolve blk {u_bound.u_fl_pd2_i_astk_E_u_strip_data_p_2_700_pvg2_p3_50_sg1/q$_DLATCH_N_}]
puts [ot_dly_site::resolve blk {u_bound.u_fl_pd2_i_astk_E_u_strip_data_p_2_701_pvg2_p3_50_sg1/q$_DLATCH_N_}]
puts [ot_dly_site::resolve blk {u_bound.u_fl_pd3_i_astk_E_u_strip_data_p_2_702_pvg2_p3_50_sg1/q$_DLATCH_N_}]
""")
    out = subprocess.run(["tclsh", str(t)], capture_output=True, text=True, check=True).stdout.split("\n")
    assert out[0] == "u_bound.u_fl_pd3_i_astk_E_u_strip_data_p_2_700_pvg2_p3_67_sg1/q$_DLATCH_N_"
    assert out[1] == "u_bound.u_fl_pd2_i_astk_E_u_strip_data_p_2_701_pvg2_p3_50_sg1/q$_DLATCH_N_"   # two depths: unresolved
    assert out[2] == "u_bound.u_fl_pd3_i_astk_E_u_strip_data_p_2_702_pvg2_p3_50_sg1/q$_DLATCH_N_"   # none: unresolved


SPELL_MOCK = r"""
mki r1 {u_bound.u_pd3_x_sg0.q$_DFF_P_} DFFHQNx1_ASAP7_75t_R
mki r2 {u_bound.u_pd3_y_sg0.r\[0\]$_DFF_P_} DFFHQNx1_ASAP7_75t_R
mki r3 {u_bound.u_pd3_z_sg0.q$_DFF_P_} DFFHQNx1_ASAP7_75t_R
mki r4 {u_bound.u_pd3_z_sg0.r\[0\]$_DFF_P_} DFFHQNx1_ASAP7_75t_R
mki r5 {u_bound.u_pd4_w_sg0.r\[0\]$_DFF_P_} DFFHQNx1_ASAP7_75t_R
mki r6 {u_bound.u_fl_pd3_x_sg1/q$_DLATCH_N_} DLLx1_ASAP7_75t_R
proc blk {op args} {
  if {$op eq "getInsts"} {return {r1 r2 r3 r4 r5 r6}}
  foreach i {r1 r2 r3 r4 r5 r6} { if {$::nm($i) eq [lindex $args 0]} {return $i} }
  return NULL
}
"""


def _run(tmp_path, body):
    mock = MOCK.split("proc blk")[0] + SPELL_MOCK + MOCK[MOCK.index("namespace eval ord"):]
    t = tmp_path / "t.tcl"
    t.write_text(mock + f"source {{{TCL}}}\n" + body)
    return subprocess.run(["tclsh", str(t)], capture_output=True, text=True)


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_resolve_flop_spelling(tmp_path):
    """KV-PV6: table says r[0] (12-13 canary) or q, the ot6 netlist says the other; exact match wins; both-present is loud."""
    r = _run(tmp_path, r"""
puts [ot_dly_site::resolve blk {u_bound.u_pd3_x_sg0.r[0]$_DFF_P_}]
puts [ot_dly_site::resolve blk {u_bound.u_pd3_x_sg0.r\[0\]$_DFF_P_}]
puts [ot_dly_site::resolve blk {u_bound.u_pd3_y_sg0.q$_DFF_P_}]
puts [ot_dly_site::resolve blk {u_bound.u_pd3_z_sg0.q$_DFF_P_}]
puts [ot_dly_site::resolve blk {u_bound.u_pd3_z_sg0.r\[0\]$_DFF_P_}]
puts [ot_dly_site::resolve blk {u_bound.u_pd3_nope_sg0.q$_DFF_P_}]
puts [ot_dly_site::resolve blk {u_bound.u_pd2_w_sg0.q$_DFF_P_}]
puts [ot_dly_site::resolve blk {u_bound.u_fl_pd3_x_sg1/q$_DLATCH_N_}]
""")
    assert r.returncode == 0, r.stderr
    out = r.stdout.split("\n")
    assert out[0] == "u_bound.u_pd3_x_sg0.q$_DFF_P_"
    assert out[1] == "u_bound.u_pd3_x_sg0.q$_DFF_P_"
    assert out[2] == r"u_bound.u_pd3_y_sg0.r\[0\]$_DFF_P_"
    assert out[3] == "u_bound.u_pd3_z_sg0.q$_DFF_P_"                # exact preferred although the other spelling exists
    assert out[4] == r"u_bound.u_pd3_z_sg0.r\[0\]$_DFF_P_"
    assert out[5] == "u_bound.u_pd3_nope_sg0.q$_DFF_P_"             # neither: unresolved, cell() dies loudly
    assert out[6] == r"u_bound.u_pd4_w_sg0.r\[0\]$_DFF_P_"          # lead drift and spelling drift together
    assert out[7] == "u_bound.u_fl_pd3_x_sg1/q$_DLATCH_N_"          # latches are not flops: untouched


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_resolve_both_spellings_distinct_is_fatal(tmp_path):
    r = _run(tmp_path, r"""
mki r7 {u_bound.u_pd3_v_sg0.r\[0\]$_DFF_P_} DFFHQNx1_ASAP7_75t_R
mki r8 {u_bound.u_pd3_v_sg0.r[0]$_DFF_P_} DFFHQNx1_ASAP7_75t_R
proc blk {op args} {
  foreach i {r7 r8} { if {$::nm($i) eq [lindex $args 0]} {return $i} }
  return NULL
}
puts [ot_dly_site::resolve blk {u_bound.u_pd3_v_sg0.q$_DFF_P_}]
""")
    assert r.returncode != 0 and "OT_DLY_LATCH_SITE ambiguous flop spelling" in r.stderr
