"""PINTRACK hardening (reviewer of #374): <kit>/kit_plan.json is a new, unauthenticated input to a fail-closed gate.  A hand-written one mapping an OFF-TRACK instance to a LEF
with no M6 / M7 signal pins made kit_errors return no errors (the macro is judged by the wrong master).  When the plan is the kit's own file (no plan / plan-dir named by the caller)
the synthesized netlist, then the kit RTL, decide first; the plan only names a master they cannot resolve; a master they resolve that the plan contradicts is an error.
An explicit plan / plan-dir (the caller's) keeps its authority exactly as before.
    python3 -m pytest -q tools/die_plan/test_pin_track_kit_plan_trust.py"""
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit_contract as KC  # noqa: E402
import pin_track as PT  # noqa: E402
from test_pin_track import LEF, _kit  # noqa: E402

NOPIN = "MACRO ot_nopin\n  CLASS BLOCK ;\n  SIZE 10 BY 6.432 ;\nEND ot_nopin\n"
NETLIST = "module top ();\n  ot_xr \\u_c.u_xr  (\n    .a(n1)\n  );\nendmodule\n"


def bypass_kit(tmp_path, off_track=True, netlist=True):
    """the reviewer's fixture: ot_xr placed OFF the M6 track grid, a second LEF ot_nopin with no M6 / M7 pins, a hand-written kit_plan.json naming ot_nopin"""
    y = 6.432 if off_track else 6.4
    kit, plan = _kit(tmp_path, 6.4, y, master_by="netlist" if netlist else None)
    (kit / "macros" / "ot_nopin.lef").write_text(NOPIN)
    (kit / "budget.json").write_text(json.dumps({"type": "t9"}))
    (kit / "kit_plan.json").write_text(json.dumps({"partition_types": {"t9": {"hard_cores": [
        {"inst": "u_c.u_xr", "module": "ot_nopin", "lef": "x", "origin_um": [6.4, y], "outline_um": [10, 6.432]}]}}}))
    return kit


def test_the_reviewers_bypass_is_closed_by_the_netlist(tmp_path):
    kit = bypass_kit(tmp_path)
    info = {}
    errs = PT.kit_errors(kit, info=info)
    assert len(errs) == 1 and "kit_plan.json names master ot_nopin but the netlist says ot_xr" in errs[0] and "NOT checked" in errs[0], errs
    assert info["masters_from"] == {"plan-disagrees": 1}


def test_the_bypass_is_closed_by_the_rtl_when_there_is_no_netlist(tmp_path, monkeypatch):
    kit = bypass_kit(tmp_path, netlist=False)
    monkeypatch.setattr(KC, "_rtl_master_resolver", lambda k: (lambda inst, sizes: ("ot_xr", None)))
    errs = PT.kit_errors(kit)
    assert len(errs) == 1 and "kit_plan.json names master ot_nopin but the kit RTL says ot_xr" in errs[0], errs


def test_the_same_hand_plan_without_any_other_evidence_still_resolves_from_the_plan(tmp_path):
    """stated residual: a kit with neither netlist nor resolvable RTL has only the plan (the gutter SRAMs in generate branches); that is the case #374 exists for"""
    kit = bypass_kit(tmp_path, netlist=False)
    info = {}
    errs = PT.kit_errors(kit, info=info)
    assert errs == [] and info["masters_from"] == {"plan": 1}                              # ot_nopin has no pins: nothing to judge (the residual)


def test_an_honest_plan_that_agrees_with_the_netlist_passes_and_is_judged(tmp_path):
    kit, plan = _kit(tmp_path, 6.4, 6.432, master_by="netlist")
    (kit / "budget.json").write_text(json.dumps({"type": "t9"}))
    (kit / "kit_plan.json").write_text(json.dumps({"partition_types": {"t9": {"hard_cores": [
        {"inst": "u_c.u_xr", "module": "ot_xr", "lef": "x", "origin_um": [6.4, 6.432], "outline_um": [10, 6.432]}]}}}))
    info = {}
    errs = PT.kit_errors(kit, info=info)
    assert len(errs) == 1 and "off the M6 track grid" in errs[0], errs                      # judged by the master the netlist (and plan) name: the gate is the same
    assert info["masters_from"] == {"netlist": 1}


def test_an_honest_on_track_kit_with_agreeing_plan_passes(tmp_path):
    kit, plan = _kit(tmp_path, 6.4, 6.4, master_by="netlist")
    (kit / "budget.json").write_text(json.dumps({"type": "t9"}))
    shutil.copy(_write_plan(tmp_path, "ot_xr"), kit / "kit_plan.json")
    assert PT.kit_errors(kit) == []


def _write_plan(tmp_path, module):
    p = tmp_path / "kp.json"
    p.write_text(json.dumps({"partition_types": {"t9": {"hard_cores": [{"inst": "u_c.u_xr", "module": module, "lef": "x", "origin_um": [6.4, 6.4], "outline_um": [10, 6.432]}]}}}))
    return p


def test_a_plan_module_that_is_no_kit_lef_keeps_the_old_resolution(tmp_path):
    """a plan whose module is no kit LEF MACRO (the plan names a logical module): the netlist names the real master, as before; no disagreement error"""
    kit, plan = _kit(tmp_path, 6.4, 6.4, master_by="netlist")
    (kit / "budget.json").write_text(json.dumps({"type": "t9"}))
    shutil.copy(_write_plan(tmp_path, "logical_module_without_lef"), kit / "kit_plan.json")
    info = {}
    assert PT.kit_errors(kit, info=info) == [] and info["masters_from"] == {"netlist": 1}


def test_an_explicit_plan_keeps_its_authority(tmp_path):
    """the caller's --plan is not the kit's own file: it still outranks the netlist exactly as before (only kit_plan.json is distrusted)"""
    kit = bypass_kit(tmp_path)
    explicit = _write_plan(tmp_path, "ot_nopin")
    info = {}
    assert PT.kit_errors(kit, plan=str(explicit), info=info) == [] and info["masters_from"] == {"plan": 1} and "plan_from" not in info


def test_the_disagreement_names_the_instance_and_does_not_hide_other_macros(tmp_path):
    kit = bypass_kit(tmp_path)
    (kit / "macro_place.tcl").write_text("place_macro -macro_name {u_c.u_xr} -location {6.4000 6.4320} -orientation R0 -exact\n"
                                         "place_macro -macro_name {u_c.u_other} -location {40.0 6.4} -orientation R0 -exact\n")
    errs = PT.kit_errors(kit)
    assert any(e.startswith("u_c.u_xr at (6.4, 6.432) R0: kit_plan.json names master ot_nopin") for e in errs), errs
    assert any(e.startswith("u_c.u_other") and "master not found" in e for e in errs), errs
