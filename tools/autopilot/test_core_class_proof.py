"""core_class proof: a station row that kit_istations.core_stations() would send to core_unmapped is refused before it is written.

Fixtures are REAL: the six conns are rows of the S81 t72 armV plan (route-plan.json sha256 2fb5bf125bdbeac3a0111bb6351099b4bc587eaf90c452ce7659b864a08fd702)
with the class tuple kit_istations.core_class returned for them at rt 5bedadaebd82 (kit_istations.py sha256 b1b3db48...); the two failing groups are
the t72 armV placed_scan NEED-STATION core groups (placed_scan.json sha256 77a0b6ce13730d16c573defe86d80d9a3524dd869b7adcd09f7d9f26890ce60b).
The classifier under test is the repo's tools/die_plan/kit_istations.py loaded by path, not a copy.
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core_class_proof as P  # noqa: E402

CORE_CLASS, SHA = P.load_core_class()

# (conn, launch, capture, expected (class, forward, lane)): the plan's own rows
PLAN_ROWS = [
    ("core:u_lf.u_vn.u_a.hw_v|core:u_lf.u_vp.g_ln[2].u_l", "core:u_lf.u_vn.u_a.hw_v", "u_lf.u_vp.g_ln[2].u_l", ("ho", False, 2)),
    ("core:u_lf.u_vn.u_a.hq_v|core:u_lf.u_vp.g_ln[2].u_l", "core:u_lf.u_vn.u_a.hq_v", "u_lf.u_vp.g_ln[2].u_l", ("hi", True, 2)),
    ("core:u_lf.u_vn.u_a.y|core:u_lf.u_vq", "core:u_lf.u_vn.u_a.y", "u_lf.u_vq.y", ("y", True, None)),
    ("core:u_lf.u_vn.u_b.wl_v|core:u_lf.u_vp.u_b0", "core:u_lf.u_vn.u_b.wl_v", "u_lf.u_vp.u_b0", ("vni", False, None)),
    ("core:u_lf.u_vs.sw_d|core:u_lf.u_vsw", "core:u_lf.u_vs.sw_d", "u_lf.u_vsw.i_d", ("sw", True, None)),
    ("core:u_lf.u_vs.sw_ri|core:u_lf.u_vsw", "core:u_lf.u_vs.sw_ri", "u_lf.u_vsw.o_d", ("swr", False, None)),
]

# the two core<->core NEED-STATION groups of the t72 placement, row field 'none' (placed_scan join result)
FAILING = [
    {"src": "u_bound.g_u_lf1_u_vp_driver_xwd_c", "end": "u_bound.u_u_lf1_u_vp_g_wr1_u_w.g_xr.xwd", "cls": "NEED-STATION", "bits": 256, "max_um": 623, "row": "none"},
    {"src": "u_bound.u_u_lf1_u_vs", "end": "u_bound.u_u_lf1_u_vp_g_wr1_u_w.g_slr.g_b.g_r.sv", "cls": "NEED-STATION", "bits": 16, "max_um": 591, "row": "none"},
]


@pytest.mark.parametrize("conn,launch,capture,want", PLAN_ROWS)
def test_plan_rows_map_to_their_class(conn, launch, capture, want):
    assert CORE_CLASS({"conn": conn, "launch": launch, "capture": capture}) == want


def test_plan_rows_pass_the_guard():
    rows = [{"conn": c, "launch": l, "capture": k} for c, l, k, _ in PLAN_ROWS]
    assert P.require_mapped(rows, CORE_CLASS) == len(rows)


def test_rows_built_from_the_real_failing_paths_are_unmapped():
    rows = [P.row_from_group(g) for g in FAILING]
    assert all(rows)
    assert rows[0]["conn"] == "core:u_lf.u_vp.driver_xwd_c|core:u_lf.u_vp.g_wr1_u_w.g_xr.xwd"
    assert rows[1]["conn"] == "core:u_lf.u_vs|core:u_lf.u_vp.g_wr1_u_w.g_slr.g_b.g_r.sv"
    assert P.unmapped(rows, CORE_CLASS) == [r["conn"] for r in rows]
    with pytest.raises(P.CoreUnmapped) as ei:
        P.require_mapped(rows, CORE_CLASS)
    assert len(ei.value.conns) == 2


def test_unmapped_is_the_class_table_not_the_name_conversion():
    # the same endpoints with exact dotted hierarchy still have no class: no CORE_CLASSES entry covers vp-internal or vs -> vp.g_wr
    for conn in ("core:u_lf.u_vp.driver.xwd_c|core:u_lf.u_vp.g_wr1.u_w.g_xr.xwd",
                 "core:u_lf.u_vs.sv|core:u_lf.u_vp.g_wr1.u_w.g_slr.g_b.g_r.sv"):
        assert CORE_CLASS({"conn": conn})[0] is None


def test_bus_rows_are_not_judged():
    assert P.unmapped([{"conn": "bus:o_ft1"}], CORE_CLASS) == []


def test_non_core_endpoint_builds_no_row():
    assert P.row_from_group({"src": "u_bound.u_lpad_leafdn_i0.q", "end": "u_bound.u_u_lf1_u_vp_u_rr.relay", "bits": 20}) is None


def test_receipt_naming_the_conn_fails_half_b():
    conn = "core:u_lf.u_vs|core:u_lf.u_vp.g_wr1_u_w.g_slr.g_b.g_r.sv"
    assert P.check_receipt([{"col_st": {}}, {"core_unmapped": ["other"]}], [conn]) is True
    with pytest.raises(P.CoreUnmapped):
        P.check_receipt([{"core_unmapped": [conn]}], [conn])


def test_cli_exit_status_on_the_real_scan_groups(tmp_path):
    import json
    scan = tmp_path / "placed_scan.json"
    scan.write_text(json.dumps({"groups": FAILING}))
    assert P.main([str(scan)]) == 1
    ok = tmp_path / "ok.json"
    ok.write_text(json.dumps({"groups": [{"src": "u_bound.u_u_lf1_u_vp_u_rr.relay", "end": "x", "cls": "NEED-STATION", "bits": 1}]}))
    assert P.main([str(ok)]) == 2   # no leaf-core row built: NOT JUDGED, never a pass on zero examined
