"""core_m6_clear.py: stripe-end planner, Tcl text, table from a synthetic GDS (needs klayout), kit step."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core_m6_clear as M  # noqa: E402

try:
    import corridor_view as CV
except Exception:                                            # pragma: no cover
    CV = None
needs_klayout = pytest.mark.skipif(CV is None or CV.pya is None, reason="klayout Python module not installed")


def test_end_facing_metal_is_cut_back_to_the_gap():
    new, rep = M.plan_stripe((0, 0, 1000, 288), [(1020, 0, 1100, 288)])
    assert new == (0, 0, 972, 288) and rep["trim_hi"] == 28           # gap 20 -> 48


def test_far_metal_overlap_and_abutment_are_not_touched():
    s = (0, 0, 1000, 288)
    assert M.plan_stripe(s, [(1048, 0, 1100, 288)])[0] == s            # exactly 48: legal
    assert M.plan_stripe(s, [(900, 100, 1100, 200)])[0] == s           # overlapping: connectivity, not this rule
    assert M.plan_stripe(s, [(1000, 0, 1100, 288)])[0] == s            # abutting
    assert M.plan_stripe(s, [(500, 300, 600, 400)]) == (s, dict(trim_lo=0, trim_hi=0, side=[(500, 300, 600, 400)], overlap=0))


def test_corner_neighbour_needs_less_trim_and_low_end_and_vertical_strap():
    # diagonal metal 30 nm above the strap's line and 20 nm past its end: euclid 36 < 48: end back by ceil(sqrt(48^2-30^2)) = 38 from the metal
    new, _ = M.plan_stripe((0, 0, 1000, 288), [(1020, 318, 1100, 400)])
    assert new[2] == 1020 - 38
    assert M.plan_stripe((100, 0, 1000, 288), [(-30, 0, 70, 288)])[0] == (118, 0, 1000, 288)
    assert M.plan_stripe((0, 0, 288, 1000), [(0, 1010, 288, 1100)])[0] == (0, 0, 288, 962)


def test_render_tcl_carries_tables_gap_and_summary_line():
    tcl = M.render_tcl([dict(master="ot_x", m6=[[1, 2, 3, 4], [5, 6, 7, 8]]), dict(master="ot_a", m6=[[9, 9, 10, 10]])], gap_nm=48)
    assert tcl.index("pgm_tab(ot_a)") < tcl.index("pgm_tab(ot_x)") and "{1 2 3 4} {5 6 7 8}" in tcl
    assert "set pgm_gap [expr {int(ceil(48 * $pgm_u))}]" in tcl and "PG_CORE_M6_CLEAR trims=" in tcl
    assert tcl.count("{") == tcl.count("}")


@needs_klayout
def test_table_keeps_only_metal_near_open_area(tmp_path):
    pya = CV.pya
    lef = tmp_path / "t.lef"
    lef.write_text("MACRO t\n  CLASS BLOCK ;\n  SIZE 10.000 BY 10.000 ;\n  OBS\n    LAYER M6 ;\n      RECT 0 0 4 10 ;\n  END\nEND t\n".replace("\\\n", "\n"))
    ly = pya.Layout()
    ly.dbu = 0.00025
    top = ly.create_cell("t")
    l6 = ly.layer(60, 0)
    B = lambda x0, y0, x1, y1: pya.Box(*(int(round(v * 4000)) for v in (x0, y0, x1, y1)))   # noqa: E731
    top.shapes(l6).insert(B(6.0, 2.0, 6.1, 2.1))               # in the open area
    top.shapes(l6).insert(B(3.95, 5.0, 4.0, 5.05))             # under the OBS edge, 0 nm from the open area
    top.shapes(l6).insert(B(1.0, 1.0, 2.0, 2.0))               # 2 um inside the OBS: out of reach
    ly.write(str(tmp_path / "t.gds"))
    t = M.table_from_gds(str(tmp_path / "t.gds"), str(lef))
    assert t["master"] == "t" and sorted(map(tuple, t["m6"])) == [(3950, 5000, 4000, 5050), (6000, 2000, 6100, 2100)]


def test_stage_kit_writes_tcl_only_for_masters_with_metal(tmp_path, monkeypatch):
    import core_cut_keepout as K
    m = tmp_path / "macros"
    m.mkdir()
    for n in ("a", "b"):
        (m / (n + ".lef")).write_text("MACRO %s\nEND %s\n" % (n, n))
        (m / (n + ".gds")).write_bytes(b"x")

    def run(script, jobs, work, tools_dir=None, image=None):
        for j in jobs:
            rects = [[1, 2, 3, 4]] if "a.m6" in j["out"] else []
            (work / j["out"]).write_text(json.dumps(dict(master=Path(j["out"]).name.split(".")[0], m6=rects)))
    monkeypatch.setattr(K, "run_klayout", run)
    rows = {r["master"]: r["m6_rects"] for r in M.stage_kit(tmp_path)}
    assert rows == {"a": 1, "b": 0}
    tcl = (tmp_path / "pg_core_m6_clear.tcl").read_text()
    assert "pgm_tab(a)" in tcl and "pgm_tab(b)" not in tcl
    assert json.loads((tmp_path / "core_m6_clear.json").read_text())["tcl"] is True
