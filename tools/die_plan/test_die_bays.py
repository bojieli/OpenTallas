import os
import shutil
import subprocess

import pytest

import die_bays as B


def test_patch_chains_after_the_kits_own_hooks(tmp_path):
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\nexport POST_PDN_TCL = /work/mine.tcl\n")
    assert B.patch(tmp_path)
    cfg = (tmp_path / "config.mk").read_text()
    assert cfg.count("export POST_PDN_TCL") == 1 and "post_pdn_bays_chain.tcl" in cfg and "POST_DETAIL_ROUTE_TCL" in cfg
    chain = (tmp_path / "post_pdn_bays_chain.tcl").read_text()
    assert chain.index("/work/mine.tcl") < chain.index("/work/die_bays.tcl")
    assert not B.patch(tmp_path)


def test_a_bay_with_metal_is_reported():
    bays = [(0, 0, 6480, 810), (69120, 0, 75600, 810)]
    shapes = [("wire", "M3", (100, 100, 200, 5000)), ("pg", "M7", (6480, 0, 6768, 810))]
    assert B.offending(bays, shapes) == {0: ("wire", "M3")}


MOCK = r"""
namespace eval ord {}
proc ord::get_db_block {} { return blk }
proc ord::get_db_tech {} { return tech }
proc blk {m args} {
  switch $m { getDbUnitsPerMicron { return 1000 } getCoreArea { return core } getRows { return $::mock_rows }
              getInsts { return {} } getNets { return {} } getObstructions { return {} } }
}
proc core {m} { return [dict get {xMin 0 yMin 0 xMax 216000 yMax 216000} $m] }
proc tech {m name} { return $name }
namespace eval odb {}
proc odb::dbBlockage_create {args} { incr ::blockages }
proc odb::dbObstruction_create {args} { incr ::obstructions }
set ::mock_rows {}
for {set k 0} {$k < 800} {incr k} {
  set y [expr {$k * 270}]
  proc row$k {m} "return box$k"
  proc box$k {m} "return $y"
  lappend ::mock_rows row$k
}
set ::blockages 0
set ::obstructions 0
# the flow: ORFS util.tcl sources a stage hook from inside two procs
proc log_cmd {cmd args} { uplevel 1 [list $cmd {*}$args] }
proc source_env_var_if_exists {v} { if {[info exists ::env($v)]} { log_cmd source $::env($v) } }
source_env_var_if_exists POST_PDN_TCL
puts "MOCK bays=$::blockages obstructions=$::obstructions"
source_env_var_if_exists POST_DETAIL_ROUTE_TCL
"""


def test_hooks_run_as_the_flow_sources_them(tmp_path):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    for chain in ("post_pdn_bays_chain.tcl", "post_drt_bays_chain.tcl"):          # /work is the kit in the flow
        p = tmp_path / chain
        p.write_text(p.read_text().replace("/work/", f"{tmp_path}/"))
    (tmp_path / "mock.tcl").write_text(MOCK)
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER="M9",
               POST_PDN_TCL=str(tmp_path / "post_pdn_bays_chain.tcl"),
               POST_DETAIL_ROUTE_TCL=str(tmp_path / "post_drt_bays_chain.tcl"))
    env.pop("DIE_BAYS_EXTRA", None)
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    assert "OT_DIE_BAYS bays=" in r.stdout and "MOCK bays=0 " not in r.stdout and "OT_DIE_BAYS_OFF" in r.stdout
    assert len((tmp_path / "die_bays.tsv").read_text().split("\n")) > 3
