from copy import deepcopy

import pytest

import reset_copy_candidate as rc
from row_gate import apply_ops


def fixture():
    geom = dict(
        die=(0, 0, 700, 100), core=(0, 0, 700, 100), pins={}, mr=[],
        cells={
            1: ("S", "DFF", 10, 10, 11, 11, "u_bound.rst_q$_DFF_P_"),
            2: ("S", "DFFASR", 20, 10, 21, 11, "u_bound.sink_a$_DFF_PN0_"),
            3: ("S", "DFFASR", 550, 10, 551, 11, "u_bound.sink_b$_DFF_PN0_"),
        },
        nets=[("i1", ["i2", "i3"])], rn=[("local_r", "i1", [("i2", "RESETN"), ("i3", "RESETN")])],
    )
    row = rc.spread.proposal(geom, [rc.spread.measure(geom, net) for net in rc.spread.reset_nets(geom)])["nets"][0]
    probe = {
        geom["cells"][1][6]: {
            "inputs": {"CLK": "clk", "D": "rst_d"},
            "loads": [(geom["cells"][i][6], "RESETN") for i in (2, 3)],
            "data_source_xy": [250, 10], "master": "DFF", "inversion": 1, "chain": ["INV"],
        }
    }
    plan = {"partition_types": {"tile": {"relay_sites": {"other": [5, 5]}, "relay_depth": [{"D": 4}]},
                                "second_tile": {"relay_sites": {"unrelated": [1, 1]}}}}
    return plan, geom, row, probe


def test_copy_preserves_cycle_count_and_existing_plan_rows():
    plan, geom, row, probe = fixture()
    baseline = deepcopy(plan)
    verdicts, candidates = rc.evaluate(plan, "tile", geom, [row], probe)
    assert verdicts == [{"identifier": "local_r", "status": "candidate"}]
    candidate, = candidates
    assert candidate["cycles_added"] == 0
    assert candidate["storage_added"] == 1
    assert candidate["evidence"]["worst_reset_before_um"] == 540
    assert candidate["evidence"]["worst_new_leg_um"] < 405
    assert candidate["automatic_launch"] is False
    assert len(candidate["ops"]) == 1 and candidate["ops"][0]["path"] == "/partition_types/tile"
    updated = deepcopy(plan)
    assert apply_ops(updated, candidate["ops"]) == (1, [])
    typ = updated["partition_types"]["tile"]
    assert typ["relay_split"] == [{"flop": "rst_q", "clones": [{"name": "rst_q__rs1", "sinks": ["sink_b"]}]}]
    assert set(typ["relay_sites"]) == {"other", "rst_q__rs1"}
    assert typ["relay_depth"] == baseline["partition_types"]["tile"]["relay_depth"]
    assert updated["partition_types"]["second_tile"] == baseline["partition_types"]["second_tile"]
    divergent = deepcopy(plan)
    divergent["partition_types"]["tile"]["relay_depth"] = [{"D": 5}]
    applied, conflicts = apply_ops(divergent, candidate["ops"])
    assert applied == 0 and conflicts == ["/partition_types/tile"]
    assert plan == baseline


@pytest.mark.parametrize("change, expected", [
    ("pin", "exact reset load set"),
    ("duplicate", "multiple proposal rows"),
    ("synchroniser", "synchroniser second stage"),
    ("long_input", "does not fit reach budget"),
    ("root", "root differs"),
])
def test_rejects_unproved_copy(change, expected):
    plan, geom, row, probe = fixture()
    rows = [row]
    inspected = next(iter(probe.values()))
    if change == "pin":
        row["rehome"][0]["pin"] = "D"
    elif change == "duplicate":
        rows.append(deepcopy(row))
    elif change == "synchroniser":
        inspected["reason"] = "synchroniser second stage"
    elif change == "long_input":
        inspected["data_source_xy"] = [5, 10]
    elif change == "root":
        row["net"] = "unrelated_reset"
    verdicts, candidates = rc.evaluate(plan, "tile", geom, rows, probe)
    assert not candidates
    assert all(x["status"] == "report-only" and expected in x["reason"] for x in verdicts)


def test_rejects_alias_conflict_with_preexisting_seat():
    plan, geom, row, probe = fixture()
    plan["partition_types"]["tile"]["relay_sites"]["u_bound/rst_q__rs1"] = [40, 40]
    verdicts, candidates = rc.evaluate(plan, "tile", geom, [row], probe)
    assert not candidates and "collide" in verdicts[0]["reason"]


def test_rejects_colliding_stock_short_alias():
    plan, geom, row, probe = fixture()
    geom["cells"][4] = ("S", "DFF", 1, 1, 2, 2, "unrelated.rst_q")
    verdicts, candidates = rc.evaluate(plan, "tile", geom, [row], probe)
    assert not candidates and "ambiguous plan key" in verdicts[0]["reason"]


def test_existing_rows_use_stock_leaf_replacements():
    plan, geom, row, probe = fixture()
    plan["partition_types"]["tile"]["relay_split"] = []
    _, candidates = rc.evaluate(plan, "tile", geom, [row], probe)
    ops = candidates[0]["ops"]
    assert {o["path"] for o in ops} == {"/partition_types/tile/relay_split", "/partition_types/tile/relay_sites"}
    assert apply_ops(plan, ops) == (2, [])
