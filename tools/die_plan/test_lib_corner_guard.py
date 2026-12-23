"""lib_corner_guard: an FF liberty must look like FF (header corner differs from TT; clock-to-output well below TT)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_corner_guard as G  # noqa: E402
import real_views as V  # noqa: E402
import die_sta_related as R  # noqa: E402


def lib(path, temp, volt, c2o, n=10):
    arcs = "".join(f'''
    pin("o{i}") {{
      timing() {{
        related_pin : "clk";
        timing_type : rising_edge;
        cell_rise(template_1) {{
          index_1("1,2,3");
          values("{c2o + i},{c2o + i + 5},{c2o + i + 9}");
        }}
        cell_fall(template_1) {{
          index_1("1,2,3");
          values("{c2o + i},{c2o + i + 5},{c2o + i + 9}");
        }}
      }}
    }}''' for i in range(n))
    Path(path).write_text(f"library (m) {{\n  nom_process : 1.0;\n  nom_temperature : {temp};\n  nom_voltage : {volt};\n{arcs}\n}}\n")


def test_real_ff_passes(tmp_path):
    lib(tmp_path / "t.lib", 25.0, 0.70, 500.0)
    lib(tmp_path / "f.lib", 0.0, 0.77, 410.0)
    assert G.problem(tmp_path / "t.lib", tmp_path / "f.lib") is None


def test_same_header_refused(tmp_path):
    lib(tmp_path / "t.lib", 25.0, 0.70, 500.0)
    lib(tmp_path / "f.lib", 25.0, 0.70, 410.0)                    # right delays, TT header
    assert "header equals TT" in G.problem(tmp_path / "t.lib", tmp_path / "f.lib")


def test_tt_like_clock_to_output_refused_even_with_another_header(tmp_path):
    lib(tmp_path / "t.lib", 25.0, 0.70, 500.0)
    lib(tmp_path / "f.lib", 0.0, 0.77, 496.0)                     # the kp4_dchn kit BC: -3.6 ps
    r = G.problem(tmp_path / "t.lib", tmp_path / "f.lib")
    assert "median FF - TT = -4.0 ps" in r


def test_threshold_is_30_ps(tmp_path):
    lib(tmp_path / "t.lib", 25.0, 0.70, 500.0)
    lib(tmp_path / "f.lib", 0.0, 0.77, 471.0)                     # -29: refused
    assert G.problem(tmp_path / "t.lib", tmp_path / "f.lib")
    lib(tmp_path / "f.lib", 0.0, 0.77, 469.0)                     # -31: passes
    assert G.problem(tmp_path / "t.lib", tmp_path / "f.lib") is None


def test_arc_count_mismatch_refused(tmp_path):
    lib(tmp_path / "t.lib", 25.0, 0.70, 500.0, n=10)
    lib(tmp_path / "f.lib", 0.0, 0.77, 410.0, n=9)
    assert "differ in count" in G.problem(tmp_path / "t.lib", tmp_path / "f.lib")


def test_too_few_arcs_only_the_header_test_applies(tmp_path):
    lib(tmp_path / "t.lib", 25.0, 0.70, 500.0, n=3)
    lib(tmp_path / "f.lib", 0.0, 0.77, 499.0, n=3)
    assert G.problem(tmp_path / "t.lib", tmp_path / "f.lib") is None


def test_files_with_no_arcs_and_no_header_pass(tmp_path):
    (tmp_path / "t.lib").write_text("library(x) {}\n")
    (tmp_path / "f.lib").write_text("library(x) {}\n")
    assert G.problem(tmp_path / "t.lib", tmp_path / "f.lib") is None


def test_core_view_with_tt_like_ff_stays_contract(tmp_path, monkeypatch):
    from test_real_views import _plan_tree, PINS
    monkeypatch.setattr(R, "parse_etm", lambda path, load: {})
    plan, root = _plan_tree(tmp_path, PINS, PINS)
    vd = root / "cmod"
    lib(vd / "cmod_tt.lib", 25.0, 0.70, 500.0)
    lib(vd / "cmod_ff.lib", 25.0, 0.70, 497.0)
    args, st = V.resolve_cores(json.loads(plan.read_text()), plan, [root], tmp_path / "rv")
    assert args == [] and st["cmod"]["status"] == "CONTRACT"
    assert "FF library is not an FF library (FF header equals TT header" in st["cmod"]["reasons"][-1]
    lib(vd / "cmod_ff.lib", 0.0, 0.77, 410.0)
    args, st = V.resolve_cores(json.loads(plan.read_text()), plan, [root], tmp_path / "rv2")
    assert st["cmod"]["status"] == "REAL"
