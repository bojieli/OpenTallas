"""cland_band_gate: a band with less free row area than the kit's own demand is refused before placement (CLOSURE-SVC-LO t6 wide: free 939 um2, need 4544)."""
import re
import subprocess
import sys
from pathlib import Path

import pytest

DP = Path(__file__).resolve().parent
sys.path.insert(0, str(DP))
import cland_band_gate as G  # noqa: E402


def row(prefix="u_cland_ft0_i", free=939.0, need=4544.0, band=4704.0, cells=13791, tag="ring:ft0_i"):
    return dict(prefix=prefix, tag=tag, x0=1.0, y0=2.0, x1=3.0, y1=4.0, band_um2=band, row_sites_um2=2688.0, covered_by_macro_um2=1736.0,
                covered_by_other_um2=0.0, free_um2=free, cells=cells, need_um2=need)


def test_the_t6_wide_case_fails_and_a_roomy_band_passes():
    v = G.judge([row(), row("u_cland_a", free=6000.0, need=4000.0, cells=5)])
    assert [x[0] for x in v] == ["FAIL", "ok"] and "free/need 0.21" in v[0][1] and "u_cland_ft0_i" in v[0][1]
    assert G.summary(v) == "BANDGATE FAIL 1 band(s)"


def test_the_limits_are_exactly_the_demand_and_1_3_times_it():
    assert G.judge([row(free=999.9, need=1000.0)])[0][0] == "FAIL"
    assert G.judge([row(free=1000.0, need=1000.0)])[0][0] == "WARN"
    assert G.judge([row(free=1299.9, need=1000.0)])[0][0] == "WARN"
    assert G.judge([row(free=1300.0, need=1000.0)])[0][0] == "ok"
    assert G.summary(G.judge([row(free=1100.0, need=1000.0)])) == "BANDGATE PASS (1 warn)"


def test_a_band_without_cells_is_skipped_not_passed_by_division():
    v = G.judge([row(need=0.0, cells=0, free=0.0)])
    assert v[0][0] == "SKIP"


def write_tsv(path, rows):
    path.write_text("\t".join(G.COLS) + "\n" + "".join("\t".join(str(r[k]) for k in G.COLS) + "\n" for r in rows))


def test_cli_exit_codes_fail_pass_and_unmeasured(tmp_path, capsys):
    t = tmp_path / "b.tsv"
    write_tsv(t, [row()])
    assert G.main(["--tsv", str(t)]) == 1 and "BANDGATE FAIL" in capsys.readouterr().out
    write_tsv(t, [row(free=9000.0)])
    assert G.main(["--tsv", str(t)]) == 0
    t.write_text("not\ta\theader\n")
    assert G.main(["--tsv", str(t)]) == 2 and "UNMEASURED" in capsys.readouterr().out          # never read as a pass
    assert G.main(["--tsv", str(tmp_path / "missing.tsv")]) == 2
    assert G.main([str(tmp_path)]) == 2                                                          # no floorplan odb


def test_find_odb_prefers_the_io_placement_and_falls_back_to_the_floorplan(tmp_path):
    d = tmp_path / "run/results/asap7/x/base"
    d.mkdir(parents=True)
    assert G.find_odb(tmp_path) is None
    (d / "2_4_floorplan_pdn.odb").write_text("a")
    assert G.find_odb(tmp_path).name == "2_4_floorplan_pdn.odb"
    (d / "3_2_place_iop.odb").write_text("b")
    assert G.find_odb(tmp_path).name == "3_2_place_iop.odb"


def test_measure_runs_the_gate_script_read_only_in_the_image(tmp_path, monkeypatch):
    (tmp_path / "landing_placement.tcl").write_text("x")
    odb = tmp_path / "run/results/asap7/x/base/3_2_place_iop.odb"
    odb.parent.mkdir(parents=True)
    odb.write_text("o")
    seen = []

    def fake(cmd, **kw):
        seen.append(cmd)
        out = [s for s in cmd if s.startswith("PROBE_OUT=")][0].split("/probe/")[1]
        write_tsv(tmp_path / out, [row()])
    monkeypatch.setattr(subprocess, "check_call", fake)
    r = G.measure(tmp_path, odb, tmp_path / "o.tsv")
    cmd = seen[0]
    assert f"{tmp_path}:/work:ro" in cmd and "PROBE_ODB=/work/run/results/asap7/x/base/3_2_place_iop.odb" in cmd and cmd[-1] == "/gate.tcl"
    assert G.judge(G.read_tsv(r))[0][0] == "FAIL"


def test_the_demand_formula_is_the_kits_own():
    """cland_band_need of landing_placement.tcl and the gate's Tcl must compute the same number: the formula lines are identical"""
    kit = (DP / "landing_placement.tcl").read_text()
    gate = (DP / "cland_band_gate.tcl").read_text()
    assert "int(ceil(double([$m getWidth])/0.4*$sp/$ff_sw))*$ff_sw" in kit
    assert "int(ceil(double([[$i getMaster] getWidth])/0.4*$sp/$ff_sw))*$ff_sw" in gate
    assert "set need [expr {$need+double($rw)*$ff_rh}]" in kit and "set need [expr {$need+double($rw)*$ff_rh}]" in gate
    assert r"regexp {^ring:[^@]*@([0-9.]+)$} $tag -> sp" in kit and r"regexp {^ring:[^@]*@([0-9.]+)$} $tag -> sp" in gate
