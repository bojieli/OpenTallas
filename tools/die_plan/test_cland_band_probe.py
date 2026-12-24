"""cland_band_probe: the measurement of the landing bands on the real 2_4 floorplan (COORD 12-24).  Limits come from cland_band_gate (one place)."""
import subprocess
import sys
from pathlib import Path

import pytest

DP = Path(__file__).resolve().parent
sys.path.insert(0, str(DP))
import cland_band_gate as GATE  # noqa: E402
import cland_band_probe as P  # noqa: E402


def row(prefix="u_cland_ft0_i", free=4600.0, need=3500.0, band=4704.0, cells=13791, tag="ring:ft0_i", rows=4704.0):
    return dict(prefix=prefix, tag=tag, x0=1.0, y0=2.0, x1=3.0, y1=4.0, band_um2=band, row_sites_um2=rows, covered_by_macro_um2=band - rows,
                covered_by_other_um2=0.0, free_um2=free, cells=cells, need_um2=need)


def verdict(r):
    return P.judge([r])[0][0]


def test_limits_are_the_gates_not_a_copy():
    src = (DP / "cland_band_probe.py").read_text()
    for name in ("MIN_OF_BAND", "MIN_OF_NEED", "WARN_OF_NEED"):
        assert f"GATE.{name}" in src and hasattr(GATE, name)
    import ast
    nums = {n.value for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Constant) and isinstance(n.value, float)}
    assert not nums & {0.95, 1.0, 1.3}, nums                                     # no private copy of a limit
    assert P.judge([row(free=900.0, need=500.0, band=1000.0)])[0][0] == "FAIL"              # free 0.90 of the band, need ok: the 0.95 limit fails it


def test_band_area_limit_is_95_percent_of_the_band_even_with_a_small_need():
    assert verdict(row(free=949.0, need=500.0, band=1000.0, rows=1000.0)) == "FAIL"
    assert verdict(row(free=950.0, need=500.0, band=1000.0, rows=1000.0)) == "ok"


def test_need_limit_and_warn_band():
    assert verdict(row(free=1999.0, need=2000.0, band=2000.0, rows=2000.0)) == "FAIL"
    assert verdict(row(free=2000.0, need=2000.0, band=2100.0, rows=2100.0)) == "WARN"
    assert verdict(row(free=2599.0, need=2000.0, band=2700.0, rows=2700.0)) == "WARN"
    assert verdict(row(free=2600.0, need=2000.0, band=2700.0, rows=2700.0)) == "ok"
    assert P.summary(P.judge([row(free=2000.0, need=2000.0, band=2100.0, rows=2100.0)])) == "BANDPROBE PASS (1 warn)"


def test_a_band_without_rows_fails_and_a_band_without_cells_is_still_judged_by_area():
    v = P.judge([row(rows=0.0, free=0.0, need=0.0, cells=0)])[0]
    assert v[0] == "FAIL" and "no rows" in v[1]
    assert verdict(row(need=0.0, cells=0, free=4600.0)) == "ok"
    assert verdict(row(need=0.0, cells=0, free=100.0)) == "FAIL"


def write_tsv(path, rows):
    path.write_text("\t".join(P.COLS) + "\n" + "".join("\t".join(str(r[k]) for k in P.COLS) + "\n" for r in rows))


def test_cli_exit_codes_and_an_empty_table_is_an_error(tmp_path, capsys):
    t = tmp_path / "b.tsv"
    write_tsv(t, [row(free=100.0)])
    assert P.main(["--tsv", str(t)]) == 1 and "BANDPROBE FAIL" in capsys.readouterr().out
    write_tsv(t, [row()])
    assert P.main(["--tsv", str(t)]) == 0
    write_tsv(t, [])
    assert P.main(["--tsv", str(t)]) == 2 and "no ring band" in capsys.readouterr().out         # header only: not a pass
    t.write_text("")
    assert P.main(["--tsv", str(t)]) == 2
    t.write_text("not\ta\theader\n")
    assert P.main(["--tsv", str(t)]) == 2 and "UNMEASURED" in capsys.readouterr().out
    assert P.main(["--tsv", str(tmp_path / "missing.tsv")]) == 2
    assert P.main([str(tmp_path)]) == 2                                                          # no floorplan odb


def test_only_the_floorplan_database_is_read_never_a_placed_one(tmp_path, monkeypatch):
    d = tmp_path / "run/results/asap7/x/base"
    d.mkdir(parents=True)
    (d / "3_2_place_iop.odb").write_text("b")
    assert P.find_odb(tmp_path) is None                                    # a placed db alone is no floorplan: the cells sit at seed positions
    (d / "2_4_floorplan_pdn.odb").write_text("a")
    assert P.find_odb(tmp_path).name == "2_4_floorplan_pdn.odb"
    (tmp_path / "landing_placement.tcl").write_text("x")
    with pytest.raises(ValueError, match="2_4_floorplan_pdn"):
        P.measure(tmp_path, d / "3_2_place_iop.odb", tmp_path / "o.tsv")
    assert P.main([str(tmp_path), "--odb", str(d / "3_2_place_iop.odb")]) == 2


def test_measure_runs_the_probe_read_only_in_the_image(tmp_path, monkeypatch):
    (tmp_path / "landing_placement.tcl").write_text("x")
    odb = tmp_path / "run/results/asap7/x/base/2_4_floorplan_pdn.odb"
    odb.parent.mkdir(parents=True)
    odb.write_text("o")
    seen = []

    def fake(cmd, **kw):
        seen.append(cmd)
        write_tsv(tmp_path / [s for s in cmd if s.startswith("PROBE_OUT=")][0].split("/probe/")[1], [row()])
    monkeypatch.setattr(subprocess, "check_call", fake)
    r = P.measure(tmp_path, odb, tmp_path / "o.tsv")
    cmd = seen[0]
    assert f"{tmp_path}:/work:ro" in cmd and "PROBE_ODB=/work/run/results/asap7/x/base/2_4_floorplan_pdn.odb" in cmd and cmd[-1] == "/gate.tcl"
    assert P.judge(P.read_tsv(r))[0][0] == "ok"


def test_the_tcl_counts_macro_halos_unions_per_row_and_ignores_movable_cells():
    """the Tcl cannot run here: pin the lines the rule stands on (a mutation of any of them must fail this test)"""
    t = (DP / "cland_band_probe.tcl").read_text()
    assert "[$i getHalo]" in t and "isBlock" in t                                    # macros with their halo
    assert "proc free_len" in t and "lsort -integer -index 0" in t                   # union of the blocking boxes per row, no double count
    assert "getBlockages" in t and "isPlaced" not in t                               # movable placed cells are not cover
    assert "exit 2" in t and "getRows" in t
    kit = (DP / "landing_placement.tcl").read_text()
    assert "int(ceil(double([$m getWidth])/0.4*$sp/$ff_sw))*$ff_sw" in kit and "int(ceil(double([[$i getMaster] getWidth])/0.4*$sp/$ff_sw))*$ff_sw" in t
    assert "set need [expr {$need+double($rw)*$ff_rh}]" in kit and "set need [expr {$need+double($rw)*$ff_rh}]" in t
