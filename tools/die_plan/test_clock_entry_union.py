"""stage_clock_entry_lefs: instances of one LEF whose clock-entry windows differ by a track offset are staged as a union; larger differences are refused.
    python3 -m pytest -q tools/die_plan/test_clock_entry_union.py"""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys as G  # noqa: E402

LEF = """VERSION 5.8 ;
MACRO m
  CLASS BLOCK ;
  SIZE 100 BY 100 ;
  PIN ck
    DIRECTION INPUT ;
    PORT
      LAYER M5 ;
        RECT 10 10 10.5 10.5 ;
    END
  END ck
  OBS
    LAYER M6 ;
      RECT 0 0 100 100 ;
    LAYER M7 ;
      RECT 0 0 100 100 ;
  END
END m
"""


def access(dx):
    return {"pin": "ck", "footprints_um": {"M6": [[50 + dx, 50, 50.2 + dx, 50.2]], "M7": [[50 + dx, 49.9, 50.2 + dx, 50.3]]}}


def plan(dxs):
    cores = [{"inst": f"u{i}", "orient": "R0", "origin_um": [0, 0], "clock_entry_access": access(dx)} for i, dx in enumerate(dxs)]
    return SimpleNamespace(types={"t": {"hard_cores": cores}}, layer_budget={"partition_signal_max": "M7"}, layers={})


def run(tmp_path, dxs):
    kd = tmp_path / "kit"
    (kd / "macros").mkdir(parents=True)
    lef = kd / "macros" / "m.lef"
    lef.write_text(LEF)
    macros = [(f"u{i}", "m", "m.lef", None, 0.0, 0.0, "R0") for i in range(len(dxs))]
    rows = G.stage_clock_entry_lefs(plan(dxs), "t", kd, macros, lambda q: kd / "macros" / Path(q).name)
    return rows, lef.read_text(), kd


def test_windows_one_track_offset_apart_are_staged_as_one_union(tmp_path):
    rows, text, kd = run(tmp_path, [0.0, 0.012])               # the cbf_q00_s2 case: 12 nm between two instances of one LEF
    assert len(rows) == 2 and rows[0]["window_union_of"] == ["u0", "u1"] and rows[0]["staged_lef_sha256"] == rows[1]["staged_lef_sha256"]
    one, _, _ = run(tmp_path / "x", [0.0])
    assert text != LEF and "RECT" in text
    import hashlib
    assert rows[0]["staged_lef_sha256"] == hashlib.sha256(text.encode()).hexdigest()
    assert json.loads((kd / "clock_entry_lef.json").read_text())["rows"][1]["window_union_of"] == ["u0", "u1"]


def test_windows_far_apart_are_still_refused(tmp_path):
    with pytest.raises(ValueError, match="different clock entry windows"):
        run(tmp_path, [0.0, 0.5])


def test_identical_windows_are_unchanged_behaviour(tmp_path):
    rows, text, _ = run(tmp_path, [0.0, 0.0])
    assert len(rows) == 2 and rows[0]["staged_lef_sha256"] == rows[1]["staged_lef_sha256"]
