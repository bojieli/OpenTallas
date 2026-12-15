"""HDLY-SEAT: tools/die_plan/hdly_pad_seat.tcl seats every u_hdly_ HB4 pad of a chain at its capture flop (mock OpenDB in tclsh); off by default.
    python3 -m pytest -q tools/die_plan/test_hdly_pad_seat.py"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import schema as _S  # noqa: E402

SRC = (HERE / "hdly_pad_seat.tcl").read_text()
PROC = SRC[SRC.index("proc ot_hdly_seat"):SRC.index("\not_hdly_seat\n")]
MOCK = r"""
namespace eval ord { proc get_db_block {} { return BLK } }
array set loc {}; array set st {}; array set bbx {}
set insts {}
proc BLK {m} { global insts; return $insts }
proc mk {name x0 y0 x1 y1} { global insts st bbx
  lappend insts $name; set st($name) PLACED; set bbx($name) [list $x0 $y0 $x1 $y1]
  proc $name {m args} "inst [list $name] \$m {*}\$args" }
proc inst {n m args} { global loc st bbx
  switch -- $m {
    getName { return $n } getPlacementStatus { return $st($n) } setPlacementStatus { set st($n) [lindex $args 0] }
    setLocation { set loc($n) $args } getBBox { proc BB_$n {m} "BB [list $n] \$m"; return BB_$n } getMaster { return MST }
    findITerm { return YIT } } }
proc MST {m} { return 0 }
proc BB {n m} { global bbx; lassign $bbx($n) a b c d; switch -- $m { xMin {return $a} yMin {return $b} xMax {return $c} yMax {return $d} } }
proc YIT {m} { return NETX }
proc NETX {m} { return {ITL ITP} }
proc ITL {m} { switch -- $m { isInputSignal {return 1} getInst {return u_ft_cap} } }
proc ITP {m} { switch -- $m { isInputSignal {return 1} getInst {return {u_hdly_ft1_i.g_b[7].g_k[2].u_hb}} } }
proc YIT {m} { switch -- $m { getNet {return NETX} } }
"""
# findITerm returns an object whose getNet is NETX; getITerms of NETX are the loads
MOCK = MOCK.replace("findITerm { return YIT }", "findITerm { return YIT }")
MOCK = MOCK.replace("proc NETX {m} { return {ITL ITP} }", "proc NETX {m} { switch -- $m { getITerms {return {ITL ITP}} } }")
CASE = r"""
mk {u_hdly_ft1_i.g_b[7].g_k[0].u_hb} 0 0 10 10
mk {u_hdly_ft1_i.g_b[7].g_k[1].u_hb} 500 500 510 510
mk {u_hdly_ft1_i.g_b[7].g_k[2].u_hb} 900 100 910 110
mk u_ft_cap 2000 4000 2100 4100
mk u_other 1 1 2 2
"""


def _run(env, show):
    if not shutil.which("tclsh"):
        pytest.skip("tclsh unavailable")
    script = MOCK + CASE + PROC + f"\nset ::env(OT_HDLY_SEAT) {env}\not_hdly_seat\n{show}\n"
    return subprocess.run(["tclsh"], input=script, text=True, capture_output=True, timeout=60)


def test_off_by_default():
    r = _run(0, "puts [array size loc]")
    assert "OT_HDLY_SEAT off" in r.stdout and r.stdout.strip().splitlines()[-1] == "0", r.stdout + r.stderr


def test_pads_seated_at_capture_flop():
    r = _run(1, "foreach k [lsort [array names loc]] { puts \"$k=$loc($k)\" }")
    assert "chains=1 pads_moved=3 chains_skipped=0" in r.stdout, r.stdout + r.stderr
    assert r.stdout.count("=2050 4050") == 3, r.stdout


# --- budgets.r_hdly_seat (gen_phys.hdly_seat_on): the plan-side switch that exports OT_HDLY_SEAT = 1 for a type -----

def test_hdly_seat_on_budget_selects_types():
    """true = every type; [type base names] = only types whose name starts with a listed base; absent/false/[] = off
    (mirrors r_r8_core_seat / r_dly_spread, tested in test_r8_core_seat.py / test_dly_spread.py)."""
    on = gen_phys.hdly_seat_on
    assert on({}, "ot_s81sl_leaf__t24") is False and on({"r_hdly_seat": False}, "x") is False
    assert on({"r_hdly_seat": []}, "x") is False
    assert on({"r_hdly_seat": True}, "anything") is True
    b = {"r_hdly_seat": ["ot_s81sl_leaf__t24", "ot_s81sl_leaf__t28"]}
    assert on(b, "ot_s81sl_leaf__t24") is True and on(b, "ot_s81sl_leaf__t28") is True
    assert on(b, "ot_s81sl_leaf__t1") is False and on(b, None) is False


def test_hdly_seat_on_schema_has_the_key():
    sub = _S.SCHEMA["properties"]["budgets"]["properties"]["r_hdly_seat"]
    assert {"type": "boolean"} in sub["anyOf"] and any(x.get("type") == "array" for x in sub["anyOf"])
    on_disk = json.loads((HERE / "die_plan.schema.json").read_text())
    assert on_disk["properties"]["budgets"]["properties"]["r_hdly_seat"] == sub


S81_PLAN = HERE.parent.parent / "physical" / "die_plan" / "s81" / "die_plan.json"
# S81-SVC-FORM 12-05 confirmed-affected leaf types: t24 (originally proven, ft1 -481.8 -> +10.3 ps), t28 (-4326 ps),
# t39 (-977 ps), t45 (-492 ps), t38 (-299 ps, mild).  All are the "ot_s81sl_leaf__" family (real input buses); the
# same-numbered "slice_station__" partitions are pure feedthrough stations with no buses of their own and are not touched.
HDLY_AFFECTED_TYPES = ["ot_s81sl_leaf__t24", "ot_s81sl_leaf__t28", "ot_s81sl_leaf__t38", "ot_s81sl_leaf__t39", "ot_s81sl_leaf__t45"]


def test_s81_plan_closes_the_confirmed_hdly_seat_gap():
    """Reproduces the gap (budgets.r_hdly_seat absent, as on today's live kit-wave plan) and proves the checked-in S81
    plan now turns HDLY-SEAT on for exactly the confirmed-affected leaf types, and nothing else."""
    on = gen_phys.hdly_seat_on
    # BEFORE: the key absent (today's live plan state) leaves every confirmed-affected type off -- this is the bug
    for tn in HDLY_AFFECTED_TYPES:
        assert on({}, tn) is False, f"pre-fix budgets should leave {tn} off"
    # AFTER: the checked-in plan
    plan = json.loads(S81_PLAN.read_text())
    budgets = plan["budgets"]
    r = budgets.get("r_hdly_seat")
    assert isinstance(r, list) and r, "budgets.r_hdly_seat must be the narrow list-of-type-base-names form, not a blanket true"
    for tn in HDLY_AFFECTED_TYPES:
        assert on(budgets, tn) is True, f"{tn} must be on after the fix"
        assert tn in plan["partition_types"], f"{tn} missing from the S81 plan's partition_types"
    # narrowly scoped: an unrelated leaf type, and the same-numbered but unrelated slice_station__ family, stay off
    assert on(budgets, "ot_s81sl_leaf__t1") is False
    assert on(budgets, "slice_station__t24") is False
    assert plan["partition_types"]["slice_station__t24"].get("buses") == []
