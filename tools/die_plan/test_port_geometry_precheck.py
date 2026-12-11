"""python3 -m pytest -q tools/die_plan/test_port_geometry_precheck.py"""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import port_geometry_precheck as PC  # noqa: E402
import schema  # noqa: E402

EX = json.loads((HERE / "examples" / "tiny_plan.json").read_text())


def test_clean_plan_has_no_rows():
    rows, n, nerr = PC.scan(EX)
    assert rows == [] and nerr == 0 and n == len(EX["ports"])
    assert PC.main([str(HERE / "examples" / "tiny_plan.json")]) == 0


def test_family():
    assert PC.family("rt_W1_in_0__4") == "rt_W*"
    assert PC.family("x_W1_out__0") == "x_W*"
    assert PC.family("up_s_3__0") == "up_s_*"


def with_type_geometry(shift):
    """tiny plan whose src.x_o and mid.fx slot declare the pin geometry of port x0; the mid side is shifted by `shift`"""
    p = copy.deepcopy(EX)
    for b in p["partition_types"]["src"]["buses"]:
        if b["name"] == "x_o":
            b.update(face="E", window_um=[400.0, 420.0], layers=["M6", "M4"])
    fx = next(s for s in p["partition_types"]["mid"]["ft_slots"] if s["name"] == "fx")
    fx.update(in_window_um=[400.0 + shift, 420.0 + shift], layers=["M6", "M4"])
    return p


def test_aligned_geometry_is_clean():
    p = with_type_geometry(0.0)
    assert not [e for e in schema.validate(p) if "in the die frame" in e]
    assert PC.scan(p)[0] == []


def test_matches_validate_and_names_types(tmp_path):
    p = with_type_geometry(8.64)
    errs = [e for e in schema.validate(p) if "in the die frame" in e]
    rows, _, nerr = PC.scan(p)
    assert errs and nerr == len(errs)                       # same rule, same count as G0
    assert "x0" in [r["port"] for r in rows]
    r = next(r for r in rows if r["port"] == "x0")
    assert (r["src_type"], r["dst_type"], r["face"], r["kind"]) == ("src", "mid", "E", "window")
    assert abs(r["offset_um"] - 8.64) < 1e-6
    f = tmp_path / "plan.json"
    f.write_text(json.dumps(p))
    assert PC.main([str(f), "--json", str(tmp_path / "o.json")]) == 1
    assert json.loads((tmp_path / "o.json").read_text())["g0_errors"] == len(errs)
