"""head_serdes_core_kit.interior_io must accept the clock_entry keyword that gen_core_kit_hbm.main always passes
(`io_tcl(pins, w, h, view, clock_entry=centry)`): the kp4_dchn driver failed with
TypeError: interior_io.<locals>.emit() got an unexpected keyword argument 'clock_entry' (12-24)."""
import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


def _fixtures():
    drv = _load("head_serdes_core_kit_t", "tools/s81_head/head_serdes_core_kit.py")
    calls = []

    def orig(pinlist, w, h, tag):
        calls.append([p["name"] for p in pinlist])
        return "ORIG\n", [dict(bus=p["name"]) for p in pinlist]
    return drv, orig, calls


def test_none_clock_entry_is_byte_identical():
    drv, orig, calls = _fixtures()
    pins = drv.pins()
    emit = drv.interior_io(orig, None)
    with_kw = emit(pins, 216.0, 194.4, "t", clock_entry=None)
    without_kw = emit(pins, 216.0, 194.4, "t")
    assert with_kw == without_kw
    assert "clk" not in calls[0] and "rst_n" not in calls[0]
    assert "place_pin -pin_name {clk}" in with_kw[0] and "place_pin -pin_name {rst_n}" in with_kw[0]


def test_clock_entry_set_is_refused_not_dropped():
    drv, orig, calls = _fixtures()
    emit = drv.interior_io(orig, None)
    with pytest.raises(SystemExit, match="clock-pin-entry"):
        emit(drv.pins(), 216.0, 194.4, "t", clock_entry={"names": {"clk"}, "m5": (0.0, 0.048)})
    assert calls == []


def test_the_call_the_generator_makes_runs():
    drv, orig, _ = _fixtures()
    gen = ROOT / "physical/die_plan/hbm_arch_cores/gen_core_kit_hbm.py"
    if not gen.is_file():
        pytest.skip("generator not in this checkout")
    G = _load("gen_core_kit_hbm_t", "physical/die_plan/hbm_arch_cores/gen_core_kit_hbm.py")
    wrapped = drv.interior_io(G.io_tcl, G)
    text, rows = wrapped(drv.pins(), 216.0, 194.4, "ot_s81_kp4_dchn@head", clock_entry=None)
    assert "place_pin -pin_name {clk}" in text and any(r["bus"] == "clk" for r in rows)
