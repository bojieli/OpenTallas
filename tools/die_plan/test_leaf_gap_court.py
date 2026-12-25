"""leaf_gap_court: static min lane-to-macro gap, and the patched court source treats a lane closer than OBS_GAP to a macro as an intruder."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_gap_court as G  # noqa: E402


def _type(gap):
    return {"outline_um": [1000.0, 1000.0],
            "hard_cores": [{"inst": "u_lf.u_vp.g_ln[0].u_l", "origin_um": [100.0, 100.0], "outline_um": [100.0, 100.0]},
                           {"inst": "u_lf.u_vn.u_a", "origin_um": [200.0 + gap, 100.0], "outline_um": [100.0, 100.0]}]}


def test_min_lane_gap_is_measured_from_the_boxes():
    g, who = G.min_lane_gap(_type(20.0))
    assert abs(g - 20.0) < 1e-6 and who[1].endswith("u_a")


def test_patch_applies_to_the_current_leaf_resite():
    src = (Path(__file__).resolve().parent / "leaf_resite.py").read_text()
    assert "LR.OBS_GAP - 1e-6) for o in _oth" in G.patched_source(src)


def test_gap_cli_fails_under_the_arm_gap(tmp_path):
    import json
    p = tmp_path / "plan.json"
    p.write_text(json.dumps({"partition_types": {"ot_s81sl_leaf__tx": _type(14.0)}}))
    assert G.main(["gap", str(p), "leaf__tx", "--min", "23.76"]) == 1
    assert G.main(["gap", str(p), "leaf__tx", "--min", "12.96"]) == 0
