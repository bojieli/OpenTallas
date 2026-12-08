"""PIN-SHORT 12-08: block pin shapes count as metal (full scan and --pins-only), on DEF text.  No container.
    python3 -m pytest -q tools/die_plan/test_odb_short_scan_pins.py"""
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import odb_short_scan as S  # noqa: E402

LEF = """LAYER M7
  TYPE ROUTING ;
  WIDTH 0.032 ;
END M7
"""
DEF = """VERSION 5.8 ;
DESIGN t ;
UNITS DISTANCE MICRONS 1000 ;
PINS 3 ;
- a + NET a + DIRECTION INPUT + USE SIGNAL
  + LAYER M7 ( -16 -50 ) ( 16 50 ) + FIXED ( 1000 1000 ) N ;
- b + NET b + DIRECTION INPUT + USE SIGNAL + PORT
  + LAYER M7 ( -50 -16 ) ( 50 16 ) + PLACED ( 1000 1000 ) W ;
- c + NET c + DIRECTION OUTPUT + USE SIGNAL + LAYER M7 ( -16 -50 ) ( 16 50 ) + FIXED ( 5000 1000 ) N ;
END PINS
NETS 2 ;
- d + ROUTED M7 ( 5000 500 ) ( 5000 1500 ) ;
- c + ROUTED M7 ( 5000 1020 ) ( 5000 1200 ) ;
END NETS
END DESIGN
"""


def run(tmp_path, *args):
    (tmp_path / "t.lef").write_text(LEF)
    (tmp_path / "t.def").write_text(DEF)
    import json
    rc = S.main(["--def", str(tmp_path / "t.def"), "--tech-lef", str(tmp_path / "t.lef"), "--out", str(tmp_path / "o.json")] + list(args))
    return rc, json.loads((tmp_path / "o.json").read_text())


def check(rep):
    pairs = {tuple(sorted((x["a"], x["b"]))) for x in rep["sites"]}
    assert pairs == {("a", "b"), ("c", "d")}, pairs          # pin over pin; another net's wire over a pin; own-net wire is not


def test_full_scan_sees_pin_shorts(tmp_path):
    rc, rep = run(tmp_path)
    assert rc == 0 and rep["stats"]["block_pin_shapes"] == 3
    check(rep)


def test_pins_only_finds_the_same(tmp_path):
    rc, rep = run(tmp_path, "--pins-only")
    assert rc == 0 and rep["mode"] == "pins-only" and rep["pin_shapes"] == 3
    check(rep)


def test_pins_only_without_pins_does_not_read_as_clean(tmp_path):
    (tmp_path / "t.lef").write_text(LEF)
    (tmp_path / "n.def").write_text(DEF[:DEF.index("PINS")] + DEF[DEF.index("NETS"):])
    assert S.main(["--def", str(tmp_path / "n.def"), "--tech-lef", str(tmp_path / "t.lef"), "--pins-only"]) == 2
