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


def test_pin_count_printed_and_matched(tmp_path, capsys):
    rc, rep = run(tmp_path, "--pins-only", "--expect-pins", "3")
    assert rc == 0 and rep["stats"]["block_pins"] == 3
    assert "pins expected 3 / inspected 3" in capsys.readouterr().out


def test_wrong_pin_list_fails_count_mismatch(tmp_path, capsys):
    import json
    (tmp_path / "pins.json").write_text(json.dumps([{"bus": "p", "bit": i} for i in range(199)]))        # a different (longer) list than the child has
    rc, _ = run(tmp_path, "--pins-only", "--pins-json", str(tmp_path / "pins.json"))
    out = capsys.readouterr().out
    assert rc == 3 and "pins expected 199 / inspected 3" in out and "MISSING 199" in out and "FAIL COUNT-MISMATCH" in out
    rc, _ = run(tmp_path, "--expect-pins", "7")                       # full scan too
    assert rc == 3


def test_wrong_child_without_wires_is_vacuous(tmp_path, capsys):
    (tmp_path / "t.lef").write_text(LEF)
    (tmp_path / "abs.def").write_text(DEF[:DEF.index("NETS")] + "END DESIGN\n")     # abstract view: pins, no nets / wires
    rc = S.main(["--def", str(tmp_path / "abs.def"), "--tech-lef", str(tmp_path / "t.lef"), "--pins-only"])
    assert rc in (2, 3)
    assert "FAIL" in capsys.readouterr().out or rc == 2


def test_pin_count_verdict_pure():
    assert S.pin_count_verdict({"block_pins": 0}, 5)[1] == "VACUOUS"
    assert S.pin_count_verdict({"block_pins": 4}, 5)[1] == "COUNT-MISMATCH"
    assert S.pin_count_verdict({"block_pins": 5}, 5) == ("pins expected 5 / inspected 5", None)
    assert S.pin_count_verdict({"block_pins": 5}, None)[1] is None
    line, why = S.pin_count_verdict({"block_pins": 1152}, 1132)     # real hd_spn_wshim_rx: 20 clock / reset / control pins are not in pins.json
    assert why is None and "extra 20" in line


def _rows(*names):
    out = []
    for n in names:
        b, _, bit = n.partition("[")
        out.append(dict(bus=b, bit=int(bit[:-1]) if bit else None))
    return out


def test_named_check_missing_data_pin_fails_extra_clock_passes():
    plan = _rows("d[0]", "d[1]", "d[2]")
    good = dict(block_pins=4, block_pin_names=["d[0]", "d[1]", "d[2]", "clk"])          # one extra clock pin: passes, listed by class
    line, why = S.pin_count_verdict(good, plan)
    assert why is None and "extra 1: clock 1" in line
    bad = dict(block_pins=3, block_pin_names=["d[0]", "d[2]", "clk"])                   # d[1] removed + clock added: same count class, must fail
    line, why = S.pin_count_verdict(bad, plan)
    assert why == "COUNT-MISMATCH" and "MISSING 1: d[1]" in line
    same_count = dict(block_pins=3, block_pin_names=["d[0]", "d[2]", "x_extra[0]"])     # count equals the plan, a name is missing
    assert S.pin_count_verdict(same_count, plan)[1] == "COUNT-MISMATCH"


def test_named_check_classes_and_unexpected_data_pin_visible():
    plan = _rows("d[0]")
    st = dict(block_pins=7, block_pin_names=["d[0]", "clk_t1", "arst_n", "start_i", "vdd", "ft_ck_i", "mystery[3]"])
    line, why = S.pin_count_verdict(st, plan)
    assert why is None
    assert "clock 2" in line and "reset 1" in line and "control 1" in line and "power 1" in line and "other 1" in line
    assert "UNEXPECTED-NAMES mystery[3]" in line


def test_named_check_scalar_alias_and_json_wiring(tmp_path):
    assert S.named_pin_check(["a[0]"], _rows("a"))["missing"] == []                     # bare scalar vs single-bit vector
    assert S.named_pin_check(["a"], _rows("a[0]"))["missing"] == []
    import json
    (tmp_path / "pins.json").write_text(json.dumps(_rows("a[0]", "b[0]")))
    assert len(S.expected_pins(None, str(tmp_path / "pins.json"))) == 2
    assert S.expected_pins(5, None) == 5


def test_def_scan_with_pins_json_names(tmp_path, capsys):
    import json
    (tmp_path / "pj.json").write_text(json.dumps(_rows("a", "b", "c")))
    rc, _ = run(tmp_path, "--pins-only", "--pins-json", str(tmp_path / "pj.json"))
    assert rc == 0 and "pins expected 3 / inspected 3" in capsys.readouterr().out
    (tmp_path / "pj.json").write_text(json.dumps(_rows("a", "b", "c", "gone")))
    rc, _ = run(tmp_path, "--pins-only", "--pins-json", str(tmp_path / "pj.json"))
    assert rc == 3 and "MISSING 1: gone" in capsys.readouterr().out
