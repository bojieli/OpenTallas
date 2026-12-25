"""DRT-NOPATH-BOXES: OT_GRT_BLOCK_BOXES parsing / gcell rounding (tclsh, no OpenROAD) and the post-GRT macro-cross call."""
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent


def tcl(script):
    exe = shutil.which("tclsh")
    if not exe:
        pytest.skip("no tclsh")
    return subprocess.run([exe], input=f"source {HERE / 'obs_gcell_cap.tcl'}\n{script}\n", capture_output=True, text=True)


def test_box_grows_to_whole_gcells():
    p = tcl("puts [ot_obsgc_box_regions {278.16 701.1 282.15 705.09} 570 10 1000]")
    assert p.returncode == 0, p.stderr
    x0, y0, x1, y1 = map(int, p.stdout.replace("{", "").replace("}", "").split())
    assert (x0 + 10) % 570 == 0 and (y0 + 10) % 570 == 0 and (x1 - 10) % 570 == 0 and (y1 - 10) % 570 == 0
    assert x0 <= 278160 and y0 <= 701100 and x1 >= 282150 and y1 >= 705090
    assert x0 > 278160 - 580 and x1 < 282150 + 580


def test_two_boxes_and_bad_spec():
    assert tcl("puts [llength [ot_obsgc_box_regions {1 1 2 2; 3 3 4 4;} 570 10 1000]]").stdout.strip() == "2"
    for bad in ("{1 1 2}", "{2 2 1 1}"):
        assert tcl(f"ot_obsgc_box_regions {bad} 570 10 1000").stderr.count("OT_GRT_BLOCK_BOXES")


def test_add_applies_boxes_first_and_grt_post_checks_crossings():
    t = (HERE / "obs_gcell_cap.tcl").read_text()
    body = t[t.index("proc ot_obsgc_add {} {"):]
    assert body.index("ot_obsgc_block_boxes") < body.index("OT_OBS_GCELL_CAP 1")
    assert "macro_cross_check.tcl" in (HERE / "grt_post.tcl").read_text()


def test_box_knobs_are_exported_only_when_requested(monkeypatch):
    import gen_phys

    knobs = {
        "OT_GRT_BLOCK_BOXES": "162.880 646.912 165.120 648.320",
        "OT_GRT_BLOCK_LAYERS": "M2 M3 M4 M5 M6 M7",
    }
    for key in knobs:
        monkeypatch.delenv(key, raising=False)
    defaults = gen_phys.gen_knob_cfg([])
    assert not any(key in line for key in knobs for line in defaults)
    for key, value in knobs.items():
        monkeypatch.setenv(key, value)
    exports = gen_phys.gen_knob_cfg([])
    for key, value in knobs.items():
        assert f"export {key} = {value}" in exports
