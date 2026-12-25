"""path_respace.py:256 counted a slot with bit_sites_um == [] (a single-station explicit slot) as an EXACT bank; plan_lane then indexed [t - 1] = [-1] on [] and raised IndexError
before any report was written (S81 PLAN-GROWTH-4 rs__t2 / rs__t3 / rs__t7 +604.8 plans).  #617 made an empty bank no bank; REVIEW-PR617 F1-F3: a station must not be added to an empty-bank
slot (bit_sites_um would stay [] with stations 3: schema.validate refuses it) -- such a lane stays unresolved, never "fixed" -- plus the non-empty control and the FREE_BANKS reset."""
import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen  # noqa: E402
import path_respace as PR  # noqa: E402
import rebank_proposal as RB  # noqa: E402
import schema  # noqa: E402

EX = json.loads((HERE / "examples" / "tiny_plan.json").read_text())


@pytest.fixture(autouse=True)
def bank_limits_on(monkeypatch):
    """RB.main sets the module global PR.FREE_BANKS = True: every test starts and ends with the bank limits ON (F3)"""
    monkeypatch.setattr(PR, "FREE_BANKS", False)


def one_station_plan(banks):
    """the tiny plan with every ft_slot at ONE station (a path longer than the 405 um hop limit); BANKS maps slot -> bit_sites_um ([] = an empty bank, absent = no key)"""
    p = copy.deepcopy(EX)
    for s in p["partition_types"]["mid"]["ft_slots"]:
        s["stations"] = 1
        if s["name"] in banks:
            s["bit_sites_um"] = copy.deepcopy(banks[s["name"]])
            s["bit_site_cell_um"] = [0.5, 0.5]
    p["latency"]["lanes"] = gen.latency_table(schema.Plan(p))
    return p


def slots_of(raw):
    return {s["name"]: s for s in raw["partition_types"]["mid"]["ft_slots"]}


def test_a_lane_through_empty_bank_slots_only_stays_unresolved_and_the_output_validates():
    plan = one_station_plan({"fx": [], "fr": []})
    raw2, ops, rep = PR.run(copy.deepcopy(plan))                              # IndexError on main; "fixed" with an invalid plan in #617
    assert not any(v["status"] == "fixed" for v in rep["lanes"].values())
    assert any(v["status"] == "unresolved" and "empty bank" in v.get("why", "") for v in rep["lanes"].values())
    assert rep["summary"]["plus_cycle_lanes"] == 0 and not rep["latency_changed"]
    assert schema.validate(raw2) == [] and ops == []
    for n, s in slots_of(raw2).items():
        assert s["stations"] == 1 and s["bit_sites_um"] == []                 # untouched


def test_a_mixed_plan_adds_where_there_is_no_bank_and_never_to_an_empty_bank_slot():
    plan = one_station_plan({"fx": []})                                       # fr has no bit_sites_um at all
    raw2, ops, rep = PR.run(copy.deepcopy(plan))
    s = slots_of(raw2)
    assert s["fx"]["stations"] == 1 and s["fx"]["bit_sites_um"] == []         # the empty-bank slot got no station
    assert s["fr"]["stations"] > 1 and "bit_sites_um" not in s["fr"]          # the free slot did
    assert any(v["status"] == "fixed" for v in rep["lanes"].values()) and rep["summary"]["plus_cycle_lanes"] >= 1
    assert schema.validate(raw2) == []                                        # F1: the report's "fixed" plan is a valid plan


def test_without_banks_at_all_the_same_plan_is_respaced_as_before():
    raw2, ops, rep = PR.run(one_station_plan({}))
    assert rep["summary"]["plus_cycle_lanes"] >= 1 and schema.validate(raw2) == []


def test_no_add_mode_reports_needs_add_for_an_empty_bank_lane():
    _, _, rep = PR.run(one_station_plan({"fx": [], "fr": []}), allow_add=False)
    assert rep["summary"]["by_status"].get("needs_add", 0) >= 1
    assert not any(v["status"] in ("exact_bank_blocked", "exact_snap_over", "exact_slot_bank_shape") for v in rep["lanes"].values())


class _P:
    """a plan stand-in for bank_classes: P.slot(part, slot)"""
    def __init__(self, slots):
        self.slots = slots

    def slot(self, part, slot):
        return self.slots.get((part, slot))


def test_bank_classes_tells_a_real_bank_an_empty_bank_and_no_bank_apart():
    cross = [dict(part="p", slot="real"), dict(part="p", slot="empty"), dict(part="p", slot="none"), dict(part="p", slot="missing")]
    P = _P({("p", "real"): {"bit_sites_um": [[[1.0, 2.0]]]}, ("p", "empty"): {"bit_sites_um": []}, ("p", "none"): {"stations": 3}})
    exact, no_add = PR.bank_classes(P, cross)
    assert exact == {0} and no_add == {1}                                      # F2: a NON-empty bank is still exact and kept; an empty one is no bank but takes no station


def test_bank_is_exact_only_for_a_non_empty_bank():
    assert RB.bank_is_exact({"bit_sites_um": [[[1.0, 2.0]]]}) is True
    assert RB.bank_is_exact({"bit_sites_um": []}) is False and RB.bank_is_exact({}) is False


def test_the_rebank_proposal_does_not_call_an_empty_bank_exact_and_allows_adds_there(tmp_path):
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(one_station_plan({"fx": [], "fr": []})))
    P = schema.Plan(json.loads(plan.read_text()))
    rep = tmp_path / "stage.json"
    rep.write_text(json.dumps({"lanes": {lid: {"status": "blocked"} for lid in P.lanes}}))
    out = tmp_path / "out.json"
    RB.main([str(plan), str(rep), str(out)])
    doc = json.loads(out.read_text())
    slots = [s for row in doc["lanes"] for s in row.get("slots", [])]
    assert slots and all(s["exact_bank"] is False and s["bank"] is None for s in slots)           # FREE_BANKS: a re-bank proposal may add stations to them


def test_the_free_banks_switch_of_the_rebank_run_does_not_leak_into_the_next_test():
    assert PR.FREE_BANKS is False


def test_bank_fields_of_a_real_bank_and_of_an_empty_one():
    real = RB.bank_fields({"bit_sites_um": [[[1.0, 2.0]]], "width": 16}, 3)
    assert real["exact_bank"] is True and real["bank"] == ("regenerate bit_sites_um: 2 stages x 17 sites, current bank shape as template, one stage anchored at each regs_um[1:]")
    assert RB.bank_fields({"bit_sites_um": []}, 3) == {"exact_bank": False, "bank": None}
    assert RB.bank_fields({}, 2) == {"exact_bank": False, "bank": None}


def test_the_proposal_rows_are_built_with_bank_fields():
    assert "**bank_fields(sl, len(tp))" in Path(RB.__file__).read_text()


# ---- REVIEW-PR619-620 F2 / F3
def two_station_plan(banked=False):
    """a SCHEMA-VALID two-station plan (each slot keeps its own width; a bank is stations-1 stage of width+1 sites)"""
    p = copy.deepcopy(EX)
    for s in p["partition_types"]["mid"]["ft_slots"]:
        s["stations"] = 2
        if banked:
            s["bit_sites_um"] = [[[1296.0 + 0.054 * i, 410.0] for i in range(int(s["width"]) + 1)]]
            s["bit_site_cell_um"] = [0.054, 0.27]
    p["latency"]["lanes"] = gen.latency_table(schema.Plan(p))
    return p


def test_f2_a_slot_with_a_non_empty_bank_still_takes_the_exact_bank_path_in_plan_lane():
    free = PR.run(two_station_plan())[2]["lanes"]["x"]
    assert free["status"] == "fixed" and free["exact"] == []                           # no bank: stations are added and respaced
    banked = PR.run(two_station_plan(True))[2]["lanes"]["x"]
    assert banked["status"] == "blocked" and banked["before"] == 432.0               # a real bank constrains the lane: blocked, nothing added; `exact = set()` made it identical to `free` (fixed)


def test_f3_no_single_add_helps_the_fallback_never_adds_to_an_empty_bank_crossing(monkeypatch):
    P = schema.Plan(two_station_plan())
    lane = PR.Lane(P, "x")
    longest = max(range(len(lane.cross)), key=lambda c: (lane.cross[c]["hi"] - lane.cross[c]["lo"]) / lane.cross[c]["k"])
    seen = []

    def stuck(cross, ks, D, lim, clear):
        seen.append(list(ks))
        return 500.0, [0.0] * sum(ks)                                                 # always over the limit; no single add lowers it

    monkeypatch.setattr(PR, "_solve", stuck)
    monkeypatch.setattr(PR, "bank_classes", lambda P_, cross: (set(), {longest}))     # the longest crossing is an empty-bank slot
    res = PR.plan_lane(P, lane, 405.0, True, {})
    assert res["status"] == "unresolved"
    assert all(k[longest] == seen[0][longest] for k in seen)                          # never grew
    assert any(k[1 - longest] > seen[0][1 - longest] for k in seen)                   # the other crossing took the adds


# ---- COORD reversal: rigid_refloor.respace keeps its old capability (it pops the bank keys itself)
def test_rigid_refloor_respace_adds_a_station_to_an_empty_bank_slot_and_the_plan_validates():
    import rigid_refloor as RF
    plan = one_station_plan({"fx": [], "fr": []})
    out = RF.respace(plan, [], {"mid": ["fx", "fr"]}, 405.0)
    assert any(v["status"] == "fixed" for v in out["lanes"].values())                # the old capability: fixed, not unresolved
    assert out["stations_added"] and all(b > a for a, b in out["stations_added"].values())
    s = slots_of(plan)
    assert s["fx"]["stations"] > 1 and "bit_sites_um" not in s["fx"]               # respace pops the bank keys, so the plan is valid
    assert schema.validate(plan) == []


def test_the_cli_and_composer_path_still_refuses_the_same_plan_with_a_valid_output():
    raw2, _, rep = PR.run(one_station_plan({"fx": [], "fr": []}))
    assert not any(v["status"] == "fixed" for v in rep["lanes"].values()) and schema.validate(raw2) == []


def test_plan_lane_parameter_defaults_to_the_refusal():
    P = schema.Plan(one_station_plan({"fx": [], "fr": []}))
    lane = PR.Lane(P, "x")
    assert PR.plan_lane(P, lane, 405.0, True, {})["status"] != "fixed"
    assert PR.plan_lane(P, lane, 405.0, True, {}, empty_banks_addable=True)["status"] == "fixed"


def test_f2_fixture_is_a_schema_valid_plan():
    assert schema.validate(two_station_plan(True)) == [] and schema.validate(two_station_plan()) == []


def test_rigid_refloor_respace_keeps_a_real_bank_exact_and_adds_nothing_there():
    """the empty_banks_addable flag frees EMPTY banks only: a slot with a real (non-empty) bank stays exact under rigid_refloor.respace too, the lane stays blocked and the plan is untouched"""
    import rigid_refloor as RF
    plan = two_station_plan(True)
    before = copy.deepcopy(plan["partition_types"]["mid"]["ft_slots"])
    out = RF.respace(plan, [], {"mid": ["fx", "fr"]}, 405.0)
    assert out["lanes"]["x"]["status"] == "blocked" and out["lanes"]["r"]["status"] == "blocked" and out["stations_added"] == {} and out["lane_cycles"] == {}
    assert plan["partition_types"]["mid"]["ft_slots"] == before                        # stations, bit_sites_um and bit_site_cell_um all kept
    assert schema.validate(plan) == []
    free = two_station_plan()
    assert RF.respace(free, [], {"mid": ["fx", "fr"]}, 405.0)["lanes"]["x"]["status"] == "fixed"        # control: the same plan without banks is fixed there
