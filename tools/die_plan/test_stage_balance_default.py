"""COORD ruling 506f8ff (11-29): the stage balancer is the default for kit-wave kits (types not signed off) on all dies, and it
skips itself, with a log line, when the design is at the 400k OpenROAD cell cap."""
import shutil
import subprocess
from pathlib import Path

import pytest

import gen_phys as G

HERE = Path(__file__).parent


def kit(tmp_path, where):
    kd = tmp_path / where / "gen" / "t1"
    kd.mkdir(parents=True)
    (kd / "config.mk").write_text("export DESIGN_NAME = t1\n")
    return kd


def test_kit_wave_kit_defaults_to_move(tmp_path):
    kd = kit(tmp_path, "runs/s81/kit-wave/s81/ev")
    assert G.install_stage_balance(kd, {}) is True
    mk = (kd / "config.mk").read_text()
    assert "export OT_STAGEBAL = move" in mk and "export OT_STAGEBAL_AUTO = 1" in mk and "export OT_STAGEBAL_PS_PER_UM = 0.62" in mk
    assert "export PRE_RESIZE_TCL = /work/stage_balance.tcl" in mk


@pytest.mark.parametrize("off", ["0", "off"])
def test_explicit_off_opts_out(tmp_path, off):
    kd = kit(tmp_path, "runs/s81/kit-wave/s81/ev")
    before = (kd / "config.mk").read_text()
    assert G.install_stage_balance(kd, {"OT_STAGEBAL": off}) is False
    assert (kd / "config.mk").read_text() == before


def test_explicit_knob_wins(tmp_path):
    kd = kit(tmp_path, "runs/qwen_kvsys/kit-wave/qwen_kvsys/ev")
    G.install_stage_balance(kd, {"OT_STAGEBAL_PS_PER_UM": "0.5"})
    mk = (kd / "config.mk").read_text()
    assert "export OT_STAGEBAL_PS_PER_UM = 0.5" in mk and "0.62" not in mk


def test_non_kit_wave_kit_unchanged(tmp_path):
    kd = kit(tmp_path, "closure/s81")
    before = (kd / "config.mk").read_text()
    assert G.install_stage_balance(kd, {}) is False
    assert (kd / "config.mk").read_text() == before


def test_cap_knobs_copied():
    assert {"OT_STAGEBAL_CELL_CAP", "OT_STAGEBAL_CELL_HEADROOM", "OT_STAGEBAL_CELLS_PER_GB"} <= set(G.STAGE_BALANCE_KNOBS)


TCL = r"""
namespace eval ord { proc get_db_block {} { return blk }; proc get_db_tech {} { return tech } }
proc blk {m args} { if {$m eq "getInsts"} { return [lrepeat $::n x] }; error "unexpected $m" }
proc tech {m args} { return 1000 }
set ::env(OT_STAGEBAL) [lindex $argv 1]
set ::env(RESULTS_DIR) /nonexistent
set ::env(OT_STAGEBAL_CELL_CAP) 100
{SRC}
set ::n [lindex $argv 0]
if {[catch {stage_balance_run} e]} { puts [expr {[string match "STAGEBAL STOP*" $e] ? "STOPPED" : "RAN-PAST-GUARD"}] }
"""


@pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh")
@pytest.mark.parametrize("n,mode,want", [(99, "move", "STOPPED"), (99, "report", "STAGEBAL SKIP cell-cap"), (98, "move", "RAN-PAST-GUARD"), (50, "report", "RAN-PAST-GUARD")])
def test_cell_cap_guard(tmp_path, n, mode, want):
    f = tmp_path / "t.tcl"
    src = (HERE / "stage_balance.tcl").read_text()
    procs = src[src.index("proc sb_env "):src.index("proc sb_is_buf ")] + src[src.index("proc stage_balance_run "):src.index("if {![info exists ::sb_no_run]}")]
    f.write_text(TCL.replace("{SRC}", procs))
    out = subprocess.run(["tclsh", str(f), str(n), mode], capture_output=True, text=True, timeout=60).stdout
    assert [w for w in ("STOPPED", "STAGEBAL SKIP cell-cap", "RAN-PAST-GUARD") if w in out] == [want]


@pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh")
@pytest.mark.parametrize("gb,cells,fits", [(80, 2015611, True), (48, 795313, True), (48, 617914, True), (10, 2015611, False)])
def test_default_cap_takes_the_measured_placements(tmp_path, gb, cells, fits):
    src = (HERE / "stage_balance.tcl").read_text()
    procs = src[src.index("proc sb_env "):src.index("proc sb_is_buf ")]
    f = tmp_path / "m.tcl"
    f.write_text(procs + "\nproc sb_mem_gb {} { return %s.0 }\nputs CAP=[sb_default_cap]\n" % gb)
    out = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, timeout=60).stdout
    assert (cells <= 0.98 * int(out.split("CAP=")[1].split()[0])) is fits


@pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh")
def test_default_cap_scales_with_memory(tmp_path):
    src = (HERE / "stage_balance.tcl").read_text()
    procs = src[src.index("proc sb_env "):src.index("proc sb_is_buf ")]
    f = tmp_path / "c.tcl"
    f.write_text(procs + "\nputs CAP=[sb_default_cap]\nset ::env(OT_STAGEBAL_CELLS_PER_GB) 1000000000\nputs BIG=[sb_default_cap]\n")
    out = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, timeout=60).stdout
    cap = int(out.split("CAP=")[1].split()[0]); big = int(out.split("BIG=")[1].split()[0])
    assert cap >= 400000 and big > cap


@pytest.mark.parametrize("env", [{"OT_KIT_WAVE": "1"}, {"OT_WAVE_PROFILE": "1"}])
def test_private_kit_outside_kit_wave_gets_the_wave_profile(tmp_path, env):
    """WAVEPROFILE_1202: a kit built by run-item / private-spec (OT_KIT_WAVE=1) or flagged OT_WAVE_PROFILE=1 gets the balancer from any work dir"""
    kd = kit(tmp_path, "row1-place-1202/t4")
    assert G.install_stage_balance(kd, dict(env)) is True
    mk = (kd / "config.mk").read_text()
    assert "export OT_STAGEBAL = move" in mk and "export OT_STAGEBAL_AUTO = 1" in mk and "export OT_STAGEBAL_PS_PER_UM = 0.62" in mk


def test_wave_profile_off_switch_and_unflagged_stay_unchanged(tmp_path):
    kd = kit(tmp_path, "runs/s81/kit-wave/s81/ev")
    assert G.install_stage_balance(kd, {"OT_WAVE_PROFILE": "0"}) is False       # explicit off beats the path
    kd2 = kit(tmp_path, "closure/s81b")
    assert G.install_stage_balance(kd2, {"OT_LANE": "S10"}) is False             # a lane name alone is not a profile
    assert G.wave_profile(kd2, {}) is False and G.wave_profile(kd2, {"OT_KIT_WAVE": "1"}) is True
