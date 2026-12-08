"""dpl_unstick kit hook.  Local, no OpenROAD.   python3 -m pytest -q tools/die_plan/test_dpl_unstick.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dpl_unstick as U  # noqa: E402


def kit(tmp_path, text):
    (tmp_path / "config.mk").write_text(text)
    return tmp_path


def test_diamond_kit_gets_the_hook_last_and_once(tmp_path):
    k = kit(tmp_path, "export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {856 2912}\n"
                      "export PRE_DETAIL_PLACE_TCL = /work/face_flops_release.tcl\n")
    assert U.install(k) and U.install(k)
    cfg = (k / "config.mk").read_text()
    assert cfg.count("PRE_DETAIL_PLACE_TCL = /work/dpl_unstick_chain.tcl") == 1
    chain = (k / U.CHAIN).read_text().split("\n")
    assert chain[1:3] == ["source /work/face_flops_release.tcl", "source /work/dpl_unstick.tcl"]
    assert "OT_DPL_UNSTICK" in (k / U.TCL).read_text()


def test_other_legalizer_kit_is_unchanged(tmp_path):
    k = kit(tmp_path, "export PRE_DETAIL_PLACE_TCL = /work/face_flops_release.tcl\n")
    assert not U.install(k) and not (k / U.TCL).exists()
    assert (k / "config.mk").read_text() == "export PRE_DETAIL_PLACE_TCL = /work/face_flops_release.tcl\n"
