import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_bay_window_check as C  # noqa: E402
import rows_kv_hubrepack as HUB  # noqa: E402


def macro(x, y, w=40, h=40, pins=((("p0"), 0, 20),)):
    return HUB.Macro("m", w, h, x, y, "R0", pins)


def bay(x, y):
    return [x, y, x + 3.24, y + 0.81]


def test_every_window_with_free_area_needs_a_bay():
    bays = [bay(10, 10), bay(110, 10), bay(10, 110)]
    bad = C.window_failures(200, 200, bays, [])
    assert [r["window"] for r in bad] == [[100.0, 100.0, 200.0, 200.0]] and bad[0]["nearest_bay_um"] > 90


def test_a_window_covered_by_a_macro_needs_no_bay():
    assert C.window_failures(200, 100, [bay(10, 10)], [macro(100, 0, 100, 100)]) == []
    assert len(C.window_failures(200, 100, [bay(10, 10)], [macro(100, 0, 100, 60)])) == 1         # 40 um strip left free


def test_worst_window_is_listed_first():
    bad = C.window_failures(300, 100, [bay(10, 10)], [])
    assert [r["window"][0] for r in bad] == [200.0, 100.0]


def test_bay_on_a_macro_or_in_front_of_its_pin_face_is_near():
    m = macro(50, 50, pins=(("a", 0, 20),))             # pin on the W face (x = 0 -> side W)
    near = C.pinface_failures([bay(45, 69.8), bay(60, 60), bay(30, 69.8), bay(45, 120)], [m], 4.0)
    got = {tuple(r["bay"][:2]): r["why"] for r in near}
    assert got[(60, 60)] == "footprint" and got[(45, 69.8)] == "pin face W"                      # 1.76 um gap: inside the margin
    assert (30, 69.8) not in got and (45, 120) not in got                                         # 16.76 um away / out of the pin span
    assert near[0]["gap_um"] == 0.0                                                             # closest first, on-macro = 0


def test_a_face_without_pins_has_no_margin():
    m = macro(50, 50, pins=())
    assert C.pinface_failures([bay(45, 69.8)], [m], 4.0) == []


def test_check_prints_the_marker_lines_and_exit_code(tmp_path, capsys):
    tsv = tmp_path / "die_bays.tsv"
    tsv.write_text("x0_um\ty0_um\tx1_um\ty1_um\ttop_layer\tkind\n10.000\t10.000\t13.240\t10.810\tM9\tclock\n"
                   "46.000\t69.800\t49.240\t70.610\tM9\tclock\n0\t0\t1\t1\tM2\trelay\n")
    mj = tmp_path / "m.json"
    mj.write_text(json.dumps([{"name": "hc", "x": 50, "y": 50, "w": 40, "h": 40, "faces": {"W": [20]}}]))
    rc = C.main(["--bays", str(tsv), "--macros-json", str(mj), "--outline", "200", "100"])
    out = capsys.readouterr().out
    assert rc == 1 and "WINDOW-FAIL window [100.0, 0.0, 200.0, 100.0]" in out and "PINFACE-NEAR bay [46.0, 69.8, 49.24, 70.61] um macro hc pin face W" in out
    assert "DIE-BAY-WINDOW-CHECK FAIL windows_failing 1" in out and "bays 2" in out           # the relay row is not a die bay


def test_clean_kit_exits_0_and_bad_input_exits_2(tmp_path, capsys):
    tsv = tmp_path / "b.tsv"
    tsv.write_text("x0_um\ty0_um\tx1_um\ty1_um\ttop_layer\tkind\n10\t10\t13.24\t10.81\tM9\tclock\n")
    mj = tmp_path / "m.json"
    mj.write_text("[]")
    assert C.main(["--bays", str(tsv), "--macros-json", str(mj), "--outline", "100", "100"]) == 0
    assert "DIE-BAY-WINDOW-CHECK PASS" in capsys.readouterr().out
    assert C.main(["--bays", str(tmp_path / "none.tsv"), "--macros-json", str(mj), "--outline", "100", "100"]) == 2
    assert C.main(["--bays", str(tsv), "--macros-json", str(mj)]) == 2


LEF = """MACRO hardcore
  CLASS BLOCK ;
  SIZE 40 BY 40 ;
  PIN d0
    DIRECTION INPUT ;
    PORT
      LAYER M5 ;
        RECT 0 19.9 0.1 20.1 ;
    END
  END d0
  PIN VDD
    USE POWER ;
    PORT
      LAYER M5 ;
        RECT 39.9 5 40 6 ;
    END
  END VDD
END hardcore
"""


def make_kit(tmp_path, orient="R0", bay_x=45.0):
    K = tmp_path / "kit"
    base = K / "run" / "results" / "asap7" / "d" / "base"
    base.mkdir(parents=True)
    (K / "macros").mkdir()
    (K / "macros" / "hardcore.lef").write_text(LEF)
    (K / "config.mk").write_text("export DESIGN_NAME = tt\n")
    (K / "kit_plan.json").write_text(json.dumps({"partition_types": {"tt": {"outline_um": [200, 100]}}}))
    (K / "macro_place.tcl").write_text("place_macro -macro_name {u_hc} -location {50 50} -orientation %s\n" % orient)
    (base / "1_2_yosys.v").write_text("module tt();\n  hardcore u_hc (\n  );\nendmodule\n")
    (base / "die_bays.tsv").write_text("x0_um\ty0_um\tx1_um\ty1_um\ttop_layer\tkind\n"
                                       "10.000\t10.000\t13.240\t10.810\tM9\tclock\n110.000\t10.000\t113.240\t10.810\tM9\tclock\n"
                                       "%.3f\t69.800\t%.3f\t70.610\tM9\tclock\n" % (bay_x, bay_x + 3.24))
    return K


def test_kit_mode_reads_macros_pins_and_bays_from_the_kit(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("KIT_SITECHECK_NODUMP", "1")
    K = make_kit(tmp_path)
    rc = C.main(["--kit", str(K)])
    out = capsys.readouterr().out
    assert rc == 1 and "fallback:macro_place.tcl" in out and "PINFACE-NEAR bay [45.0, 69.8, 48.24, 70.61] um macro u_hc pin face W" in out
    assert "WINDOW-FAIL" not in out and "macros 1" in out


def test_kit_mode_mirrored_macro_moves_the_pin_face(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("KIT_SITECHECK_NODUMP", "1")
    K = make_kit(tmp_path, orient="MY", bay_x=45.0)        # MY puts the d0 pin on the E face: a bay west of the macro is clear
    assert C.main(["--kit", str(K)]) == 0
    assert "PASS" in capsys.readouterr().out
    K2 = make_kit(tmp_path / "b", orient="MY", bay_x=91.0)  # east of the macro (x 50..90), pin y 20 -> 70: inside the margin
    assert C.main(["--kit", str(K2)]) == 1
    assert "pin face E" in capsys.readouterr().out


def test_kit_mode_without_outline_is_an_input_error(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("KIT_SITECHECK_NODUMP", "1")
    K = make_kit(tmp_path)
    (K / "kit_plan.json").write_text("{}")
    assert C.main(["--kit", str(K)]) == 2 and "no outline" in capsys.readouterr().out


def _sitecheck(K, halo="4"):
    import subprocess
    return subprocess.run([sys.executable, "-I", str(Path(__file__).resolve().parent / "kit_sitecheck.py"), str(K), halo],
                          env=dict(os.environ, KIT_SITECHECK_NODUMP="1"), capture_output=True, text=True)


def test_kit_sitecheck_on_near_and_exit_codes(tmp_path):
    K = make_kit(tmp_path)
    (K / "run" / "results" / "asap7" / "d" / "base" / "die_bays.tsv").write_text(
        "x0_um\ty0_um\tx1_um\ty1_um\ttop_layer\tkind\n55.000\t55.000\t58.240\t55.810\tM9\tclock\n45.000\t69.800\t48.240\t70.610\tM9\tclock\n")
    r = _sitecheck(K)
    assert r.returncode == 1 and "on_macro 1 within_4.0um 1" in r.stdout and "  ON die_bay_clock 55.0" in r.stdout and "  NEAR die_bay_clock 45.0" in r.stdout
    assert _sitecheck(K, "1").returncode == 1                                                  # the ON bay still fails at a 1 um halo


def test_kit_sitecheck_error_prints_an_on_line_and_exits_2(tmp_path):
    r = _sitecheck(tmp_path / "missing")
    assert r.returncode == 2 and r.stdout.count("\n  ON CHECK-ERROR") == 1


def test_window_max_gap_and_report_only_keep_the_pinface_rule(tmp_path, capsys):
    tsv = tmp_path / "b.tsv"
    tsv.write_text("x0_um\ty0_um\tx1_um\ty1_um\ttop_layer\tkind\n10\t10\t13.24\t10.81\tM9\tclock\n")
    mj = tmp_path / "m.json"
    mj.write_text("[]")
    base = ["--bays", str(tsv), "--macros-json", str(mj), "--outline", "200", "100"]
    assert C.main(base) == 1 and "WINDOW-FAIL" in capsys.readouterr().out                       # second window is ~101 um away
    assert C.main(base + ["--window-max-gap", "150"]) == 0
    out = capsys.readouterr().out
    assert "WINDOW-INFO" in out and "WINDOW-FAIL" not in out and "windows_info 1" in out
    assert C.main(base + ["--window-max-gap", "50"]) == 1
    capsys.readouterr()
    assert C.main(base + ["--window-report-only"]) == 0
    mj.write_text(json.dumps([{"name": "hc", "x": 14, "y": 0, "w": 20, "h": 20, "faces": {"W": [10.4]}}]))
    assert C.main(base + ["--window-report-only"]) == 1                                         # a bay in front of a pin face still fails
    assert "PINFACE-NEAR" in capsys.readouterr().out


def test_kit_without_plan_takes_the_outline_from_die_area(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("KIT_SITECHECK_NODUMP", "1")
    K = make_kit(tmp_path)
    (K / "kit_plan.json").unlink()
    assert C.main(["--kit", str(K)]) == 2 and "no outline" in capsys.readouterr().out
    (K / "config.mk").write_text("export DESIGN_NAME = tt\nexport DIE_AREA = 0 0 200 100\n")
    assert C.main(["--kit", str(K)]) == 1                                                       # runs: the bay at x 45 is near the pin face
    assert "PINFACE-NEAR" in capsys.readouterr().out
