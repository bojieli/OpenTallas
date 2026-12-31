#!/usr/bin/env python3
"""RESVMACRO: die_clock_tree reserved rects on a macro body / halo FAIL the plan gate (planted controls), clear rects pass."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_policy as GP  # noqa: E402
import plan_gate_pre as G  # noqa: E402


def _plan(tmp_path, rect, kind="die_clock_tree"):
    t = {"outline_um": [200.0, 100.0],
         "hard_cores": [{"inst": "u_core", "origin_um": [10.0, 10.0], "outline_um": [20.0, 20.0], "track_offset_um": [1.0, 0.0]}],
         "contents": [{"inst": "u_mem", "lef": "mem.lef", "origin_um": [100.0, 10.0], "outline_um": [30.0, 30.0], "halo_um": 3.0}],
         "clock": {"reserved_sites_um": [{"rect_um": rect, "kind": kind}]}}
    p = tmp_path / "plan.json"
    p.write_text(json.dumps({"partition_types": {"tx": t}}))
    return str(p)


def test_body_of_contents_macro_fails(tmp_path):          # planted: a macro that hard_cores does not list
    out = G.check_resvmacro(_plan(tmp_path, [110.0, 20.0, 115.0, 24.0]))
    assert len(out) == 1 and out[0].startswith("FAIL RESVMACRO tx:") and "body 1," in out[0] and "u_mem" in out[0]


def test_halo_only_fails(tmp_path):
    out = G.check_resvmacro(_plan(tmp_path, [131.0, 20.0, 132.0, 24.0]))   # 1 um right of u_mem, halo 3
    assert len(out) == 1 and "halo only 1," in out[0]


def test_track_offset_counts(tmp_path):
    out = G.check_resvmacro(_plan(tmp_path, [30.5, 15.0, 30.9, 16.0]))     # inside the core only after its 1 um offset
    assert len(out) == 1 and "body 1," in out[0]


def test_physical_part_sram_body_and_halo_fail(tmp_path):   # red control: an SRAM only contents[].physical_parts names
    t = {"outline_um": [200.0, 100.0], "contents": [{"inst": "g", "physical_parts": [
        {"physical_inst": "u_rows", "lef": "sram.lef", "origin_um": [100.0, 10.0], "outline_um": [30.0, 30.0], "orient": "R0"}]}],
         "clock": {"reserved_sites_um": [{"rect_um": [110.0, 20.0, 112.0, 21.0], "kind": "die_clock_tree"},
                                         {"rect_um": [131.0, 20.0, 132.0, 21.0], "kind": "die_clock_tree"}]}}
    p = tmp_path / "plan.json"
    p.write_text(json.dumps({"partition_types": {"tx": t}}))
    out = G.check_resvmacro(str(p))
    assert len(out) == 1 and "body 1, in a macro halo only 1," in out[0] and "u_rows" in out[0]


def test_clear_rect_and_other_kind_pass(tmp_path):
    assert G.check_resvmacro(_plan(tmp_path, [60.0, 60.0, 65.0, 64.0])) == []
    assert G.check_resvmacro(_plan(tmp_path, [110.0, 20.0, 115.0, 24.0], "landing_ring_bank")) == []


def test_blocking_and_wired():
    assert "RESVMACRO" in G.CLASSES and "RESVMACRO" not in GP.REPORT_ONLY
    assert "findings += check_resvmacro(plan)" in Path(G.__file__).read_text()
