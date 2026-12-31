#!/usr/bin/env python3
"""RSVPINFACE: a die_clock_tree reserved rect on a macro pin face FAILs the plan gate (planted red controls); other places pass."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_policy as GP  # noqa: E402
import plan_gate_pre as G  # noqa: E402

# 40 x 20 macro: one signal pin on the LEFT edge, a power strap reaching the right edge (not a pin face)
LEF = """MACRO mem
  SIZE 40.000 BY 20.000 ;
  PIN d
    DIRECTION INPUT ;
    PORT
      LAYER M4 ;
        RECT 0.000 5.000 0.200 5.100 ;
    END
  END d
  PIN VDD
    USE POWER ;
    PORT
      LAYER M5 ;
        RECT 1.000 1.000 40.000 1.200 ;
    END
  END VDD
END mem
"""


def _run(tmp_path, rect, orient="R0", lef=True, parts=True):
    macro = {"lef": "mem.lef", "origin_um": [100.0, 10.0], "outline_um": [40.0, 20.0], "orient": orient}
    contents = [{"inst": "g", "physical_parts": [dict(macro, physical_inst="u_rows")]}] if parts else [dict(macro, inst="u_mem")]
    t = {"outline_um": [300.0, 100.0], "contents": contents,
         "clock": {"reserved_sites_um": [{"rect_um": rect, "kind": "die_clock_tree"}]}}
    (tmp_path / "plan.json").write_text(json.dumps({"partition_types": {"tx": t}}))
    if lef:
        (tmp_path / "mem.lef").write_text(LEF)
    return G.check_rsvpinface(str(tmp_path), str(tmp_path / "plan.json"))


def test_rect_across_pin_face_fails_for_physical_part(tmp_path):    # red control: an SRAM only physical_parts names
    out = _run(tmp_path, [98.0, 14.0, 101.0, 16.0])
    assert len(out) == 1 and out[0].startswith("FAIL RSVPINFACE tx: 1 of 1") and "L face of u_rows" in out[0]


def test_touching_the_pin_face_fails_for_content_macro(tmp_path):
    assert "L face of u_mem" in _run(tmp_path, [98.0, 14.0, 100.0, 16.0], parts=False)[0]


def test_mirrored_macro_moves_the_face(tmp_path):
    assert _run(tmp_path, [98.0, 14.0, 101.0, 16.0], "MY") == []
    assert "R face" in _run(tmp_path, [139.0, 14.0, 142.0, 16.0], "MY")[0]


def test_clear_of_the_face_passes(tmp_path):
    assert _run(tmp_path, [97.0, 14.0, 99.9, 16.0]) == []          # short of the face
    assert _run(tmp_path, [139.0, 14.0, 142.0, 16.0]) == []        # across the edge without signal pins
    assert _run(tmp_path, [118.0, 14.0, 121.0, 16.0]) == []        # mid-macro is RESVMACRO's class, not this one


def test_missing_lef_fails_closed(tmp_path):
    assert "not checked" in _run(tmp_path, [98.0, 14.0, 101.0, 16.0], lef=False)[0]


def test_blocking_and_wired():
    assert "RSVPINFACE" in G.CLASSES and "RSVPINFACE" not in GP.REPORT_ONLY
    assert "findings += check_rsvpinface(tree, plan)" in Path(G.__file__).read_text()
