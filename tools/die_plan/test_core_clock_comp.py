"""CORE-CLK-COMP: lib-derived core clock offsets; the failing control is the unfixed kit."""
import json
from pathlib import Path
import sys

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


def test_flags_zero_stale_etm_max_and_keeps_good(tmp_path):
    k = kit(tmp_path, [("good", "a", 285, "signed_view_mean"), ("zero", "a", 0, "x"), ("stale", "a", 178.4, "plan"),
                       ("emax", "a", 300, "legacy_etm_max_bound"), ("lead", "a", 100, "declared_lead")], MODS)
    rec = C.check(k)
    assert status(rec) == dict(good="OK", zero="ZERO", stale="STALE", emax="ETM_MAX", lead="DECLARED")
    assert rec["flagged"] == 3
    assert (k / "core_latency.txt").read_text().count("zero clk 0 grid") == 1   # control: check never writes


def test_apply_replaces_only_wrong_rows_and_control_passes_after(tmp_path):
    k = kit(tmp_path, [("good", "a", 285, "signed_view_mean"), ("stale", "a", 178.4, "plan")], MODS)
    assert C.check(k)["flagged"] == 1
    rec = C.apply(k)
    assert rec["changed"] == 1
    rows = {r["inst"]: r for r in json.loads((k / "core_latency.json").read_text())["rows"]}
    value = (280 + 227) / 1.81
    assert rows["good"]["rise_ps"] == 285
    assert abs(rows["stale"]["rise_ps"] - value) < .01
    f = next(f for f in rec["findings"] if f["inst"] == "stale")
    assert abs(f["residual_tt"] - (280 - value)) < .1
    after = C.check(k)
    assert after["flagged"] == 0 and (k / "core_latency.txt.precomp").is_file()
    assert (k / "core_latency.txt").read_text().startswith("# head\n")


def test_one_offset_residual_is_balanced():
    v, rt, rf = C.one_offset((300, 300), (200, 200), 0.81)
    assert abs(abs(rt) - abs(rf)) < 1e-6 and 247 < v < 300


def test_generator_adds_missing_row_but_not_for_sram(tmp_path):
    k = kit(tmp_path, [], MODS)
    rows, found = C.compensate([], C.kit_views(k), [("u_a", "a"), ("u_m", "sram")])
    assert [r["inst"] for r in rows] == ["u_a"] and found[0]["status"] == "MISSING"


def test_kit_without_core_lat_is_flagged_and_enabled(tmp_path):
    k = kit(tmp_path, [("u", "a", 285, "signed_view_mean")], MODS, lat=False)
    assert status(C.check(k)) == dict(u="NOT_APPLIED")
    C.apply(k)
    assert "OT_CORE_LAT = /work/core_latency.txt" in (k / "config.mk").read_text()
    assert status(C.check(k)) == dict(u="OK")


def test_module_without_row_reported(tmp_path):
    assert C.check(kit(tmp_path, [], MODS))["modules_without_row"] == ["a"]


def test_generator_pass_is_report_only_by_default_and_applies_on_request(tmp_path):
    k = kit(tmp_path, [("stale", "a", 178.4, "plan")], MODS)
    rows = json.loads((k / "core_latency.json").read_text())["rows"]
    assert C.kit_pass(k, "t", rows, [], 450, 0.81, False) is rows
    assert "178.4" in (k / "core_latency.txt").read_text()
    assert json.loads((k / "core_clock_comp.json").read_text())["flagged"] == 1
    new = C.kit_pass(k, "t", rows, [("u_b", "a")], 450, 0.81, True)
    assert [r["inst"] for r in new] == ["stale", "u_b"] and "178.4" not in (k / "core_latency.txt").read_text()


def test_prects_flags_core_tap_ports_without_ideal_latency(tmp_path):
    k = kit(tmp_path, [("u", "a", 285, "signed_view_mean")], MODS)
    (k / "core_taps.txt").write_text("# head\nclk_c0 u clk 0 285\nclk_c1 v clk 0 285\n")
    (k / "prects_estimate.tcl").write_text("set_clock_latency -source -early -clock clk -5 [get_ports {clk_c1}]\n"
                                           "set_clock_latency -clock clk 450.0 [get_ports {clk clk_t1}]\n")
    assert C.check(k)["prects"] == dict(early_tap_ports=2, with_latency=0, without_latency=["clk_c0", "clk_c1"])
    with (k / "prects_estimate.tcl").open("a") as fh:
        fh.write("set_clock_latency -clock clk 450.0 [get_ports {clk_c0 clk_c1}]\n")
    assert C.check(k)["prects"]["without_latency"] == []
    (k / "prects_estimate.tcl").write_text("")
    (k / "constraint.sdc").write_text("set_clock_latency -clock clk 450.0 [get_ports {clk_c0 clk_c1}]\n")
    assert C.check(k)["prects"]["without_latency"] == []
