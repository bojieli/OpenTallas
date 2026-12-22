"""path_respace.py:256 counted a slot with bit_sites_um == [] (a single-station explicit slot) as an EXACT bank; plan_lane then indexed [t - 1] = [-1] on [] and raised IndexError
before any report was written (S81 PLAN-GROWTH-4 rs__t2 / rs__t3 / rs__t7 +604.8 plans).  An empty bank is no bank."""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen  # noqa: E402
import path_respace as PR  # noqa: E402
import rebank_proposal as RB  # noqa: E402
import schema  # noqa: E402

EX = json.loads((HERE / "examples" / "tiny_plan.json").read_text())


def one_station_plan(bank):
    """the tiny plan with every ft_slot at ONE station (a path longer than the 405 um hop limit) and bit_sites_um = BANK on each"""
    p = copy.deepcopy(EX)
    for s in p["partition_types"]["mid"]["ft_slots"]:
        s["stations"] = 1
        s["bit_sites_um"] = copy.deepcopy(bank)
        s["bit_site_cell_um"] = [0.5, 0.5]
    p["latency"]["lanes"] = gen.latency_table(schema.Plan(p))
    return p


def test_a_single_station_slot_with_an_empty_bank_is_respaced_not_a_crash():
    raw, ops, rep = PR.run(one_station_plan([]))                              # IndexError before the fix
    assert rep["summary"]["plus_cycle_lanes"] >= 1 and rep["latency_changed"]


def test_an_empty_bank_is_not_an_exact_bank_in_the_report_either():
    _, _, rep = PR.run(one_station_plan([]), allow_add=False)
    assert rep["summary"]["by_status"].get("needs_add", 0) >= 1
    assert not any(v["status"] in ("exact_bank_blocked", "exact_snap_over", "exact_slot_bank_shape") for v in rep["lanes"].values())


def test_the_rebank_proposal_does_not_call_an_empty_bank_exact(tmp_path):
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(one_station_plan([])))
    P = schema.Plan(json.loads(plan.read_text()))
    rep = tmp_path / "stage.json"
    rep.write_text(json.dumps({"lanes": {lid: {"status": "blocked"} for lid in P.lanes}}))
    out = tmp_path / "out.json"
    RB.main([str(plan), str(rep), str(out)])
    slots = [s for row in json.loads(out.read_text())["lanes"] if isinstance(row, dict) for s in row.get("slots", [])] if isinstance(json.loads(out.read_text()).get("lanes"), list) else \
        [s for v in json.loads(out.read_text()).get("lanes", {}).values() for s in v.get("slots", [])]
    assert slots and all(s["exact_bank"] is False and s["bank"] is None for s in slots)
