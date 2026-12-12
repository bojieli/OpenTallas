"""gate_halo.sh controls (PLACE-S81-LEAF 12-11, F031): config.mk missing -> GATE_NOT_RUN, exit 0 (not a halo failure);
config.mk present without the halo line -> the setter adds it (config.mk.pre_halo kept), POST_PDN reads the OT_DIE_BAYS_HALO line -> GATE_PDN_OK."""
import os
import subprocess
from pathlib import Path

GATE = Path(__file__).resolve().parent / "gate_halo.sh"
T = "ot_s81sl_leaf__tx"


def _run(arm, wait="2"):
    env = dict(os.environ, GATE_WAIT_S=wait)
    return subprocess.run(["bash", str(GATE), str(arm), T], env=env, capture_output=True, text=True, timeout=60)


def test_missing_config_mk_is_not_run_exit_zero(tmp_path):
    arm = tmp_path / "arm"
    arm.mkdir()
    r = _run(arm)
    assert r.returncode == 0
    assert (arm / "GATE.txt").read_text().startswith("GATE_NOT_RUN")


def test_halo_line_absent_is_set_and_pdn_ok(tmp_path):
    arm = tmp_path / "arm"
    k = arm / T / "kit" / "gen" / T
    (k / "run/logs/asap7/x/base").mkdir(parents=True)
    (k / "run/results/asap7/x/base").mkdir(parents=True)
    (k / "config.mk").write_text("export A = 1\n")
    (k / "run/logs/asap7/x/base/2_4_floorplan_pdn.log").write_text("OT_DIE_BAYS_HALO macro_halo_um=4.0 bays=3 bays_within_4um_of_macro=0\n")
    (k / "run/results/asap7/x/base/die_bays.tsv").write_text("a\nb\n")
    r = _run(arm)
    g = (arm / "GATE.txt").read_text()
    assert r.returncode == 0 and "GATE_SETTER_APPLIED" in g and "GATE_PDN_OK" in g
    assert "export DIE_BAYS_MACRO_HALO_UM = 4.0" in (k / "config.mk").read_text()
    assert (k / "config.mk.pre_halo").exists()


def test_halo_line_present_is_ok_without_setter(tmp_path):
    arm = tmp_path / "arm"
    k = arm / T / "kit" / "gen" / T
    (k / "run/logs/asap7/x/base").mkdir(parents=True)
    (k / "config.mk").write_text("export DIE_BAYS_MACRO_HALO_UM = 4.0\n")
    (k / "run/logs/asap7/x/base/2_4_floorplan_pdn.log").write_text("OT_DIE_BAYS_HALO macro_halo_um=4.0 bays=1\n")
    _run(arm)
    g = (arm / "GATE.txt").read_text()
    assert g.startswith("GATE_OK") and "GATE_PDN_OK" in g
