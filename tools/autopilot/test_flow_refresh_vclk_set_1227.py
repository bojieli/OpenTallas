"""VCLK-SET 12-27: the two kit refreshers take the vclk helpers together with tt_setup_repair.tcl."""
import shutil
import subprocess
from pathlib import Path

import kit_flow_refresh as K
import kit_wave as W

ROOT = Path(__file__).resolve().parents[2]
SRC = {"tt_setup_repair.tcl": "tools/die_plan", "vclk_measured_hold.tcl": "tools/die_plan", "vclk_ref.py": "tools/die_plan",
       "hold_sdc_guard.tcl": "tools/die_plan", "clock_family.tcl": "physical/common_flow"}


def _kit(tmp_path, names):
    kit = tmp_path / "kit"
    kit.mkdir()
    for n in names:
        (kit / n).write_text("# old\n")
    return kit


def _current(kit):
    return {n for n, d in SRC.items() if (kit / n).is_file() and (kit / n).read_bytes() == (ROOT / d / n).read_bytes()}


def _always(kit):
    K.always_pass(str(kit), str(ROOT), {"replaced": []})


def _wave(kit):
    for ent in W.FLOW_REFRESH_FILES:     # as the launch does: one entry per command
        subprocess.run(["bash", "-c", W.flow_files_refresh_cmd(kit, None, [ent])], check=True)


def test_helpers_follow_the_script(tmp_path):
    for i, run in enumerate((_always, _wave)):
        (tmp_path / str(i)).mkdir()
        kit = _kit(tmp_path / str(i), ("tt_setup_repair.tcl", "vclk_measured_hold.tcl", "vclk_ref.py"))
        run(kit)
        assert _current(kit) == set(SRC), run.__name__


def test_kit_without_the_helper_gets_none(tmp_path):
    for i, run in enumerate((_always, _wave)):
        (tmp_path / str(i)).mkdir()
        kit = _kit(tmp_path / str(i), ("tt_setup_repair.tcl",))
        run(kit)
        assert not (kit / "vclk_measured_hold.tcl").exists() and not (kit / "vclk_ref.py").exists(), run.__name__


def test_fitting_edited_helper_is_kept(tmp_path):
    mine = "# edited\nproc ot_vclk_tt_bind {v} {}\n"
    for i, run in enumerate((_always, _wave)):
        (tmp_path / str(i)).mkdir()
        kit = _kit(tmp_path / str(i), ("tt_setup_repair.tcl",))
        (kit / "vclk_measured_hold.tcl").write_text(mine)
        (kit / "vclk_ref.py").write_text("# --tt\n")
        run(kit)
        assert (kit / "vclk_measured_hold.tcl").read_text() == mine, run.__name__
