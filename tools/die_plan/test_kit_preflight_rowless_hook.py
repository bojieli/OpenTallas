"""ROWLESS-OLD-HOOK 12-25: a hand copy of the row-less hook that leaves its fixed-cell blockages for the POST hook stops in kit_preflight."""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_preflight as KP  # noqa: E402

RELEASE = "rowless_block_release.tcl"
# the two lines of the hand copy "v2 18:50Z" (S81-DSDV-LIVE/b6L14/t7fp_cts) that make the blockages; it has no other mention of them
OLD = """# M11-SVC-HI 12-24 OT_ROWLESS_BLOCK (default off). v2 18:50Z: the hook finds its own blockages again
  # check_placement and ot_rowless_fixed are named in this comment only:  rename ::check_placement ::x
    if {[ot_rl_env OT_ROWLESS_FIXED 1] ne "0"} {
      foreach b $fb { odb::dbBlockage_create $gb [lindex $b 0] [lindex $b 1] [lindex $b 2] [lindex $b 3] }
    }
"""
MAIN = (HERE / (RELEASE + ".tmpl")).read_text()


def put(tmp, text, name=RELEASE):
    (tmp / name).write_text(text)
    return tmp


def test_the_hand_copy_is_refused(tmp_path):
    got = KP.rowless_hook(put(tmp_path, OLD))
    assert len(got) == 1 and "ot_rowless_fixed" in got[0] and "before check_placement" in got[0]


def test_mains_hook_and_the_repaired_hand_copy_pass(tmp_path):
    assert KP.rowless_hook(put(tmp_path, MAIN)) == []
    assert KP.rowless_hook(put(tmp_path, "# v3 12-25 (fixed-cell blockages by database id; v2 18:50Z)\n" + MAIN)) == []


@pytest.mark.parametrize("line", ["        rename ::check_placement ::ot_rl_real_check_placement\n", "ot_rowless_fixed"])
def test_each_half_of_the_repair_is_needed(tmp_path, line):
    assert MAIN.count(line)
    assert len(KP.rowless_hook(put(tmp_path, MAIN.replace(line, "none\n")))) == 1


def test_a_hook_without_fixed_cell_blockages_and_a_kit_without_hook_pass(tmp_path):
    assert KP.rowless_hook(tmp_path) == []
    assert KP.rowless_hook(put(tmp_path, OLD.replace("OT_ROWLESS_FIXED", "OT_ROWLESS_MINW"))) == []


def test_finished_placement_is_named_not_stopped_but_an_empty_result_does_not_count(tmp_path, capsys):
    base = put(tmp_path, OLD) / "run/results/asap7/dp_x/base"
    base.mkdir(parents=True)
    (base / "3_place.odb").write_bytes(b"")
    (base / "3_5_place_dp-failed.odb").write_bytes(b"x")
    assert len(KP.rowless_hook(tmp_path)) == 1
    (base / "3_place.odb").write_bytes(b"x")
    assert KP.rowless_hook(tmp_path) == [] and "NOTE rowless_hook" in capsys.readouterr().out


def test_the_check_stops_the_kit(tmp_path):
    (put(tmp_path, OLD) / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert KP.check(tmp_path)["checks"]["rowless_hook"]["verdict"] == "FAIL"
    put(tmp_path, MAIN)
    assert KP.check(tmp_path)["checks"]["rowless_hook"]["verdict"] == "PASS"
