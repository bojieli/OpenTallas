"""The S81 gutter kits (COORD 12-19): an SRAM instance inside generate branches (`g_160` / `g_32`) is instantiated by TWO modules in the kit RTL, so the RTL resolver cannot name
one LEF master ("not one unique LEF master") and macro_pin_track failed it closed.  #374 feeds <kit>/kit_plan.json; this pins the case on a REAL two-candidate RTL fixture
(no resolver monkeypatch): without the plan the macro is unresolved and refused, with the kit plan it is resolved and JUDGED (an off-track one is still refused).
    python3 -m pytest -q tools/die_plan/test_pin_track_two_candidate_rtl.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_contract as KC  # noqa: E402
import pin_track as PT  # noqa: E402
from test_pin_track import LEF  # noqa: E402

RTL = """
module ot_sram_160(input clk, input [3:0] a, output [3:0] q);
endmodule
module ot_sram_32(input clk, input [3:0] a, output [3:0] q);
endmodule
module kv_part_bound(input clk, input [3:0] a, output [3:0] q);
    for (genvar i = 0; i < 1; i++) begin : g_m
        if (W == 160) begin : g_160
            ot_sram_160 u_mem (.clk(clk), .a(a), .q(q));
        end else begin : g_32
            ot_sram_32 u_mem (.clk(clk), .a(a), .q(q));
        end
    end
endmodule
module kv_part(input clk, input [3:0] a, output [3:0] q);
    kv_part_bound u_bound (.clk(clk), .a(a), .q(q));
endmodule
"""
INST = "u_bound.g_m[0].g_160.u_mem"


def gutter_kit(tmp_path, y=6.4, kit_plan=True):
    kit = tmp_path / "kit"
    (kit / "macros").mkdir(parents=True)
    (kit / "rtl").mkdir()
    for m in ("ot_sram_160", "ot_sram_32"):
        (kit / "macros" / (m + ".lef")).write_text(LEF.replace("ot_xr", m))
    (kit / "rtl" / "kv_part.sv").write_text(RTL)
    (kit / "config.mk").write_text("\n".join([
        "export DESIGN_NAME = kv_part", "export VERILOG_FILES = /work/rtl/kv_part.sv",
        "export ADDITIONAL_LEFS = /work/macros/ot_sram_160.lef /work/macros/ot_sram_32.lef",
        "export MACRO_PLACEMENT_TCL = /work/macro_place.tcl", ""]))
    (kit / "macro_place.tcl").write_text("place_macro -macro_name {%s} -location {6.4000 %.4f} -orientation R0 -exact\n" % (INST.replace("[", "\\[").replace("]", "\\]"), y))
    (kit / "budget.json").write_text(json.dumps({"type": "t9"}))
    if kit_plan:
        (kit / "kit_plan.json").write_text(json.dumps({"partition_types": {"t9": {"hard_cores": [
            {"inst": INST, "module": "ot_sram_160", "lef": "x", "origin_um": [6.4, y], "outline_um": [10, 6.432]}]}}}))
    return kit


def test_the_rtl_really_has_two_candidates(tmp_path):
    kit = gutter_kit(tmp_path, kit_plan=False)
    sizes = {"ot_sram_160": (10, 6.432), "ot_sram_32": (10, 6.432)}
    master, why = KC._rtl_master_resolver(kit)(INST, sizes)
    assert master is None and "not one unique LEF master" in why and "ot_sram_160" in why and "ot_sram_32" in why, (master, why)


def test_without_a_plan_the_two_candidate_macro_is_refused_as_before(tmp_path):
    kit = gutter_kit(tmp_path, kit_plan=False)
    errs = PT.kit_errors(kit)
    assert len(errs) == 1 and "master not found" in errs[0] and "not one unique LEF master" in errs[0], errs


def test_with_the_kit_plan_the_macro_is_resolved_and_an_on_track_one_passes(tmp_path):
    kit = gutter_kit(tmp_path)
    info = {}
    assert PT.kit_errors(kit, info=info) == [] and info["plan_from"] == "kit_plan.json" and info["masters_from"] == {"plan": 1}


def test_with_the_kit_plan_an_off_track_two_candidate_macro_is_still_refused(tmp_path):
    kit = gutter_kit(tmp_path, y=6.432)
    errs = PT.kit_errors(kit)
    assert len(errs) == 1 and "off the M6 track grid" in errs[0] and errs[0].startswith("%s (ot_sram_160 R0)" % INST), errs


def test_kit_preflight_gets_the_same_answer(tmp_path):
    import kit_preflight as KP
    assert KP.macro_pin_track(gutter_kit(tmp_path)) == []
    errs = KP.macro_pin_track(gutter_kit(tmp_path / "b", kit_plan=False))
    assert len(errs) == 1 and "not one unique LEF master" in errs[0]
