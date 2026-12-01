"""TOOL-REGDUP Y1: OT_KEEP_MODULES (declared duplicate modules from the plan) -> ot_keep_regs.tcl keeps every register."""
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402

FLOW = HERE.parents[1] / "physical" / "common_flow" / "ot_keep_regs.tcl"


def test_plan_modules_defined_in_the_kit_only(tmp_path):
    (tmp_path / "a.sv").write_text("module bank #(parameter W=8)(input clk);\nendmodule\nmodule top;\nendmodule\n")
    P = SimpleNamespace(raw={"keep_duplicate_modules": ["bank", "other_types_bank"]})
    t = {"keep_duplicate_modules": ["top"]}
    assert gen_phys.keep_duplicate_modules(P, t, tmp_path) == ["bank", "top"]
    assert gen_phys.keep_duplicate_modules(P, t, tmp_path, "x,bank") == ["bank", "top", "x"]
    assert gen_phys.keep_duplicate_modules(SimpleNamespace(raw=None), {}, tmp_path) == []


def test_hook_keeps_module_registers_before_the_keep_cell_pass():
    s = FLOW.read_text()
    i = s.index("OT_KEEP_MODULES")
    assert s.index("yosys proc\n# OT_KEEP_MODULES") < i < s.index("yosys select -set ot_kw {*}")
    assert "%x:+[Q] w:* %i" in s and "$paramod*?${m}" in s
