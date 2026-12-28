"""TOOL-STAGEBAL 11-28: gen_phys.install_stage_balance (opt-in OT_STAGEBAL=report|move) and the stage_balance.tcl contract.
    python3 -m pytest -q tools/die_plan/test_stage_balance_hook.py"""
import shutil
import subprocess
from pathlib import Path

import pytest

import gen_phys as GP

HERE = Path(__file__).resolve().parent
TCL = (HERE / "stage_balance.tcl").read_text()


def _kit(tmp_path, hook=True):
    kd = tmp_path / "kit"
    kd.mkdir()
    mk = "export DESIGN_NAME = x\n"
    if hook:
        (kd / "gp_noconverge_gate.tcl").write_text("# gate\n")
        mk += "export PRE_RESIZE_TCL = /work/gp_noconverge_gate.tcl\n"
    (kd / "config.mk").write_text(mk)
    return kd


def test_off_is_byte_identical(tmp_path):
    kd = _kit(tmp_path)
    before = (kd / "config.mk").read_text()
    assert GP.install_stage_balance(kd, {}) is False
    assert GP.install_stage_balance(kd, {"OT_STAGEBAL": "0"}) is False
    assert (kd / "config.mk").read_text() == before
    assert not (kd / "stage_balance.tcl").exists()
    assert (kd / "gp_noconverge_gate.tcl").read_text() == "# gate\n"


def test_appends_to_existing_pre_resize(tmp_path):
    kd = _kit(tmp_path)
    assert GP.install_stage_balance(kd, {"OT_STAGEBAL": "move", "OT_STAGEBAL_PS_PER_UM": "0.6"}) is True
    mk = (kd / "config.mk").read_text()
    assert "export OT_STAGEBAL = move" in mk and "export OT_STAGEBAL_PS_PER_UM = 0.6" in mk
    assert mk.count("PRE_RESIZE_TCL") == 1
    gate = (kd / "gp_noconverge_gate.tcl").read_text()
    assert gate.startswith("# gate\n") and gate.rstrip().endswith("source /work/stage_balance.tcl")
    assert (kd / "stage_balance.tcl").is_file() and (kd / "stage_balance.py").is_file()


def test_span_knob_reaches_config_mk(tmp_path):
    kd = _kit(tmp_path)
    assert GP.install_stage_balance(kd, {"OT_STAGEBAL": "move", "OT_STAGEBAL_SPAN_UM": "100"})
    assert "export OT_STAGEBAL_SPAN_UM = 100" in (kd / "config.mk").read_text().splitlines()


def test_own_hook_when_none(tmp_path):
    kd = _kit(tmp_path, hook=False)
    assert GP.install_stage_balance(kd, {"OT_STAGEBAL": "report"})
    assert "export PRE_RESIZE_TCL = /work/stage_balance.tcl" in (kd / "config.mk").read_text()


def test_bad_mode_and_value_refused(tmp_path):
    kd = _kit(tmp_path)
    with pytest.raises(SystemExit):
        GP.install_stage_balance(kd, {"OT_STAGEBAL": "yes"})
    with pytest.raises(SystemExit):
        GP.install_stage_balance(kd, {"OT_STAGEBAL": "report", "OT_STAGEBAL_KIND_RE": "$(shell rm x)"})


def test_wired_into_write_type_kit():
    src = (HERE / "gen_phys.py").read_text()
    assert "    install_stage_balance(kd)   # TOOL-STAGEBAL" in src


def test_tcl_contract():
    # off unless report|move; report never moves; reset relays (rrl:) not in the default kinds (TOOL-RESET owns them)
    assert 'if {$mode ne "report" && $mode ne "move"} { return }' in TCL
    assert 'if {$mode ne "move"} { puts "STAGEBAL report-only: DB unchanged' in TCL
    m = [l for l in TCL.splitlines() if l.startswith("set ::sb_kind_re")][0]
    assert "rrl" not in m and "relay_mid" in m and "cst:" in m
    # auto / extra seeds are flops only, and auto takes only movable (PLACED) registers
    assert '[string match "*DFF*" [[$i getMaster] getName]]' in TCL
    assert '($auto && [$i getPlacementStatus] eq "PLACED")' in TCL


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")
def test_tcl_off_is_noop(tmp_path):
    # with OT_STAGEBAL unset the script returns before touching ord:: (which a plain tclsh does not have)
    r = subprocess.run(["tclsh", str(HERE / "stage_balance.tcl")], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    assert r.returncode == 0, r.stderr


def test_move_sets_placed_before_location():
    # ODB-0359: a FIRM origin cannot move; the status must change first
    t = (HERE / "stage_balance.tcl").read_text()
    i = t.index("$i setPlacementStatus PLACED\n      $i setLocation")
    assert i > 0
