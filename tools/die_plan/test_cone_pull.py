"""TOOL-CONEPULL (PLACE-F 12-01): gen_phys.install_cone_pull (default move for kit-wave kits, OT_CONEPULL=0|off opts out) and the
cone_pull.tcl contract.    python3 -m pytest -q tools/die_plan/test_cone_pull.py"""
import shutil
import subprocess
from pathlib import Path

import pytest

import gen_phys as G

HERE = Path(__file__).parent


def kit(tmp_path, where, extra=""):
    kd = tmp_path / where / "gen" / "t1"
    kd.mkdir(parents=True)
    (kd / "config.mk").write_text("export DESIGN_NAME = t1\n" + extra)
    return kd


def test_kit_wave_kit_move_when_asked(tmp_path):
    kd = kit(tmp_path, "runs/s81/kit-wave/s81/ev")
    assert G.install_cone_pull(kd, {"OT_CONEPULL": "move"}) is True
    mk = (kd / "config.mk").read_text()
    assert "export OT_CONEPULL = move" in mk and "export PRE_RESIZE_TCL = /work/pre_resize_conepull_chain.tcl" in mk
    assert (kd / "cone_pull.tcl").read_text() == (HERE / "cone_pull.tcl").read_text()
    assert (kd / "pre_resize_conepull_chain.tcl").read_text().rstrip().endswith("source /work/cone_pull.tcl")


@pytest.mark.parametrize("off", ["0", "off"])
def test_explicit_off_opts_out(tmp_path, off):
    kd = kit(tmp_path, "runs/s81/kit-wave/s81/ev")
    before = (kd / "config.mk").read_text()
    assert G.install_cone_pull(kd, {"OT_CONEPULL": off}) is False
    assert (kd / "config.mk").read_text() == before and not (kd / "cone_pull.tcl").exists()


def test_default_is_off(tmp_path):
    kd = kit(tmp_path, "runs/s81/kit-wave/s81/ev")
    before = (kd / "config.mk").read_text()
    assert G.install_cone_pull(kd, {}) is False
    assert (kd / "config.mk").read_text() == before


def test_chains_behind_existing_pre_resize_hook(tmp_path):
    kd = kit(tmp_path, "runs/qwen_kvsys/kit-wave/qwen_kvsys/ev", "export PRE_RESIZE_TCL = /work/gp_noconverge_gate.tcl\n")
    (kd / "gp_noconverge_gate.tcl").write_text("# gate\n")
    assert G.install_cone_pull(kd, {"OT_CONEPULL": "move"}) is True
    mk = (kd / "config.mk").read_text()
    assert mk.count("PRE_RESIZE_TCL") == 1 or "export PRE_RESIZE_TCL = /work/gp_noconverge_gate.tcl" not in mk
    chain = (kd / "pre_resize_conepull_chain.tcl").read_text()
    assert chain.index("gp_noconverge_gate.tcl") < chain.index("cone_pull.tcl")


def test_report_mode_and_knobs(tmp_path):
    kd = kit(tmp_path, "runs/s81/kit-wave/s81/ev")
    G.install_cone_pull(kd, {"OT_CONEPULL": "report", "OT_CONEPULL_ROUNDS": "2", "OT_CONEPULL_STEP": "0.4"})
    mk = (kd / "config.mk").read_text()
    assert "export OT_CONEPULL = report" in mk and "export OT_CONEPULL_ROUNDS = 2" in mk and "export OT_CONEPULL_STEP = 0.4" in mk
    with pytest.raises(SystemExit):
        G.install_cone_pull(kit(tmp_path, "runs/s81/kit-wave/s81/ev2"), {"OT_CONEPULL": "move", "OT_CONEPULL_STEP": "$(rm)"})
    with pytest.raises(SystemExit):
        G.install_cone_pull(kit(tmp_path, "runs/s81/kit-wave/s81/ev3"), {"OT_CONEPULL": "bogus"})


@pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh")
def test_tcl_parses_and_is_inert_without_env(tmp_path):
    f = tmp_path / "t.tcl"
    src = (HERE / "cone_pull.tcl").read_text()
    f.write_text("namespace eval ord {}\n" + src + "\nputs INERT-OK\n")
    r = subprocess.run(["tclsh", str(f)], capture_output=True, text=True, timeout=60, env={"PATH": "/usr/bin:/bin"})
    assert "INERT-OK" in r.stdout, r.stderr


@pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh")
def test_tcl_never_writes_netlist():
    src = (HERE / "cone_pull.tcl").read_text()
    for banned in ("dbInst_destroy", "dbNet_destroy", "disconnect", "connect $", "insert_buffer", "remove_buffers"):
        assert banned not in src
