"""CORE-CLK-COMP: lib-derived core clock offsets; the failing control is the unfixed kit."""
import json
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core_clock_comp as C


def lib(cell, lo, hi, pin="clk"):
    arc = lambda k, v: (f'timing() {{ timing_type : {k}_clock_tree_path; cell_rise(scalar) {{ values("{v}"); }} '
                        f'cell_fall(scalar) {{ values("{v}"); }} }}\n')
    return (f'library(x) {{ time_unit : "1ps";\n cell ("{cell}") {{\n pin("{pin}") {{ direction : input; clock : true;\n'
            + (arc("min", lo) + arc("max", hi) if hi else "") + " }\n }\n}\n")


def kit(tmp_path, rows, mods, lat=True):
    (tmp_path / "macros").mkdir()
    for m, (tt, ff) in mods.items():
        (tmp_path / "macros" / f"{m}_tt.lib").write_text(lib(m, *tt))
        (tmp_path / "macros" / f"{m}_ff.lib").write_text(lib(m, *ff))
    full = [dict(inst=i, module=m, pin="clk", rise_ps=v, fall_ps=v, tap="grid", basis=b) for i, m, v, b in rows]
    (tmp_path / "core_latency.json").write_text(json.dumps(dict(type="t", target_ps=450, rows=full)))
    (tmp_path / "core_latency.txt").write_text("# head\n" + "".join(f"{i} clk {v:g} grid\n" for i, _m, v, _b in rows))
    (tmp_path / "config.mk").write_text("export OT_VCLK_TT = 450\nexport OT_VCLK_FF = 364.5\nexport OT_TAP_TARGET_PS = 450\n"
                                        + ("export OT_CORE_LAT = /work/core_latency.txt\n" if lat else ""))
    return tmp_path


MODS = {"a": ((260, 300), (210, 244)), "sram": ((0, 0), (0, 0))}


def status(rec):
    return {f["inst"]: f["status"] for f in rec["findings"]}


def test_flags_zero_and_missing_but_not_a_value_that_only_differs(tmp_path):
    k = kit(tmp_path, [("good", "a", 285, "signed_view_mean"), ("zero", "a", 0, "x"), ("low", "a", 178.4, "plan"),
                       ("emax", "a", 300, "legacy_etm_max_bound"), ("lead", "a", 100, "declared_lead")], MODS)
    rec = C.check(k)
    assert status(rec) == dict(good="OK", zero="ZERO", low="DIFFERS", emax="DIFFERS", lead="DECLARED")
    assert rec["flagged"] == 1                       # only the zero row; DIFFERS is information
    low = next(f for f in rec["findings"] if f["inst"] == "low")
    assert low["note"] == "below lib min" and low["lib_tt_min_mid_max"] == [260.0, 280.0, 300.0]


def test_control_good_kit_not_flagged(tmp_path):
    assert C.check(kit(tmp_path, [("good", "a", 285, "signed_view_mean")], MODS))["flagged"] == 0


def test_missing_core_row_found_but_not_sram(tmp_path):
    k = kit(tmp_path, [], MODS)
    found = C.assess([], C.kit_views(k), [("u_a", "a"), ("u_m", "sram")])
    assert [(f["inst"], f["status"]) for f in found] == [("u_a", "MISSING")]
    assert C.check(k)["modules_without_row"] == ["a"]


def test_kit_without_core_lat_is_flagged(tmp_path):
    k = kit(tmp_path, [("u", "a", 285, "signed_view_mean")], MODS, lat=False)
    assert status(C.check(k)) == dict(u="NOT_ACTIVE")


def test_apply_is_refused_and_writes_nothing(tmp_path, capsys):
    k = kit(tmp_path, [("zero", "a", 0, "x")], MODS)
    before = {p.name: p.read_bytes() for p in k.iterdir() if p.is_file()}
    assert C.main(["--apply", str(k)]) == 3 and "refused" in capsys.readouterr().err
    rows = json.loads((k / "core_latency.json").read_text())["rows"]
    with pytest.raises(ValueError, match="refused"):
        C.kit_pass(k, rows, [], 450, 0.81, True)
    assert {p.name: p.read_bytes() for p in k.iterdir() if p.is_file()} == before


def test_generator_pass_reports_and_changes_nothing(tmp_path):
    k = kit(tmp_path, [("zero", "a", 0, "x")], MODS)
    rows = json.loads((k / "core_latency.json").read_text())["rows"]
    text = (k / "core_latency.txt").read_text()
    C.kit_pass(k, rows, [], 450, 0.81)
    assert (k / "core_latency.txt").read_text() == text
    assert json.loads((k / "core_clock_comp.json").read_text())["flagged"] == 1


def test_prects_flags_core_tap_ports_without_ideal_latency(tmp_path):
    k = kit(tmp_path, [("u", "a", 285, "signed_view_mean")], MODS)
    (k / "core_taps.txt").write_text("# head\nclk_c0 u clk 0 285\nclk_c1 v clk 0 285\n")
    (k / "prects_estimate.tcl").write_text("set_clock_latency -source -early -clock clk -5 [get_ports {clk_c1}]\n"
                                           "set_clock_latency -clock clk 450.0 [get_ports {clk clk_t1}]\n")
    assert C.check(k)["prects"] == dict(early_tap_ports=2, with_latency=0, without_latency=["clk_c0", "clk_c1"])
    with (k / "prects_estimate.tcl").open("a") as fh:
        fh.write("set_clock_latency -clock clk 450.0 [get_ports {clk_c0 clk_c1}]\n")
    assert C.check(k)["prects"]["without_latency"] == []
