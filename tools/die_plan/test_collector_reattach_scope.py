"""KV-TAPS 11-29: collector_reattach --types / --only-changed (pre-existing over-reach of an unchanged type must not block a changed one)."""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import collector_reattach as CR  # noqa: E402


def _tree(t1_xy):
    return {"root": [0.0, 0.0], "depth": 2,
            "relays": [{"q": "rst_rl_0", "d": "rst_root_n", "xy": [200.0, 0.0], "depth": 1},
                       {"q": "rst_n_t0", "d": "rst_rl_0", "xy": [300.0, 100.0], "depth": 2},
                       {"q": "rst_n_t1", "d": "rst_rl_0", "xy": list(t1_xy), "depth": 2}]}


def _pt(tree, srcs):
    return {"clock": {"landing_contract": {"collector_tree": tree, "collector_root_node": "rst_root_n",
                                           "collector_local_sources": copy.deepcopy(srcs), "collector_children": []}}}


NEAR = [{"name": "cws1_i", "xy_um": [500.0, 0.0], "tap": 1}]
FAR = [{"name": "cws9_i", "xy_um": [2000.0, 0.0], "tap": 1}]     # 1550 um from rst_n_t1 at (450,0): over reach in every plan


def _plans(changed_over=False):
    base = {"partition_types": {"chg": _pt(_tree([450.0, 0.0]), NEAR), "stale": _pt(_tree([450.0, 0.0]), FAR)}}
    cand = {"partition_types": {"chg": _pt(_tree([0.0, 900.0]), NEAR), "stale": _pt(_tree([450.0, 0.0]), FAR)}}
    if changed_over:                                                # changed type with NO relay of its depth in reach
        far = _tree([0.0, 900.0]); far["relays"][1]["xy"] = [0.0, 1200.0]; far["relays"][2]["xy"] = [0.0, 1500.0]
        cand["partition_types"]["chg"] = _pt(far, NEAR)
    return base, cand


def test_default_full_run_unchanged_still_fails_on_unchanged_over_reach():
    base, cand = _plans()
    rep = CR.reattach_plan(base, cand)
    assert "stale" in rep["over"] and "advisory_over" not in rep and "chg" in rep["reattached"]


def test_only_changed_ignores_unchanged_over_reach_but_reports_it():
    base, cand = _plans()
    rep = CR.reattach_plan(base, cand, only_changed=True)
    assert rep["over"] == {} and "stale" in rep["advisory_over"] and "chg" in rep["reattached"]


def test_only_changed_changed_type_over_reach_still_fails():
    base, cand = _plans(changed_over=True)
    try:
        rep = CR.reattach_plan(base, cand, only_changed=True)
    except ValueError:                                              # the tool's own fail-closed refusal
        return
    assert "chg" in rep["over"], "a changed type over reach must still fail closed"


def test_types_scope_touches_and_judges_only_listed():
    base, cand = _plans()
    before = copy.deepcopy(cand["partition_types"]["stale"])
    rep = CR.reattach_plan(base, cand, types={"chg"})
    assert rep["over"] == {} and list(rep["reattached"]) == ["chg"]
    assert cand["partition_types"]["stale"] == before


def test_main_only_changed_exit_code(tmp_path):
    base, cand = _plans()
    b, c, o, r = (tmp_path / n for n in ("b.json", "c.json", "o.json", "r.json"))
    b.write_text(json.dumps(base)); c.write_text(json.dumps(cand))
    assert CR.main([str(b), str(c), str(o), str(r)]) == 1
    assert CR.main([str(b), str(c), str(o), str(r), "--only-changed"]) == 0
    assert json.loads(r.read_text())["verdict"] == "PASS"
