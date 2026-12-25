"""Regression test for apply_type_m9_grant_override.py (KV-DENSITY-FAM 2026-12-15).

Covers: the narrow add (only die.layer_budget.type_m9_grant changes, scope is exactly the given types, not a
regex/family), the refuse-to-overwrite-an-existing-grant rule, the refuse-to-clobber-an-existing-OUT rule, the
absolute-guide-path requirement (m8_grant resolves a relative name against the plan's own directory, which would be
wrong for an override written somewhere else), and that the receipt names the real sha256 of the guide and of both
plan files.
"""
import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

TOOL = Path(__file__).resolve().parent / "apply_type_m9_grant_override.py"
sys.path.insert(0, str(TOOL.parent))
import apply_type_m9_grant_override as M  # noqa: E402


def _plan(extra_layer_budget=None):
    lb = {"cut_avail": {"M8": 0.0, "M9": 0.0}, "die_layers": 13, "die_use": 0.4, "partition_signal_max": "M7"}
    if extra_layer_budget:
        lb.update(extra_layer_budget)
    return {
        "die": {"name": "qwen_kvsys", "layer_budget": lb, "pg": {"straps": "unchanged"}},
        "partition_types": {
            "kv3_pv_v4n": {"outline_um": [1080.0, 1520.64]},
            "kv3_pv_v4": {"outline_um": [1080.0, 1520.64]},
        },
    }


def test_apply_override_adds_only_the_one_key():
    plan = _plan()
    before = copy.deepcopy(plan)
    out = M.apply_override(plan, ["kv3_pv_v4n"], "/abs/path/to.guide")
    assert plan == before, "apply_override must not mutate its input"
    # every key except die.layer_budget.type_m9_grant is unchanged
    out_lb = out["die"]["layer_budget"]
    before_lb = before["die"]["layer_budget"]
    assert set(out_lb) - set(before_lb) == {"type_m9_grant"}
    for k in before_lb:
        assert out_lb[k] == before_lb[k]
    assert out["partition_types"] == before["partition_types"]
    assert out["die"]["pg"] == before["die"]["pg"]
    grant = out_lb["type_m9_grant"]
    assert grant["enable"] is True
    assert grant["types"] == ["kv3_pv_v4n"]  # exact scope: not kv3_pv, not kv3_pv_v4
    assert grant["guide"] == "/abs/path/to.guide"


def test_apply_override_refuses_existing_grant():
    plan = _plan(extra_layer_budget={"type_m9_grant": {"enable": True, "types": ["other_type"], "guide": "x"}})
    with pytest.raises(ValueError, match="already carries"):
        M.apply_override(plan, ["kv3_pv_v4n"], "/abs/to.guide")


@pytest.mark.parametrize("inactive", [False, {"enable": False, "types": ["other_type"], "guide": "x"}])
def test_apply_override_allows_an_inactive_existing_grant(inactive):
    """m8_grant.grant_config treats type_m9_grant: false and {enable: false, ...} as NO active grant (same as
    absent); rows_kv_m9_grant.py merges into both forms instead of refusing. apply_override must match that
    definition of "active", not refuse on mere key presence."""
    plan = _plan(extra_layer_budget={"type_m9_grant": inactive})
    out = M.apply_override(plan, ["kv3_pv_v4n"], "/abs/to.guide")
    assert out["die"]["layer_budget"]["type_m9_grant"]["types"] == ["kv3_pv_v4n"]


def test_apply_override_requires_at_least_one_type():
    with pytest.raises(ValueError, match="--types"):
        M.apply_override(_plan(), [], "/abs/to.guide")


def test_cli_refuses_relative_guide(tmp_path):
    plan_in = tmp_path / "plan.json"
    plan_in.write_text(json.dumps(_plan()))
    out = tmp_path / "plan_override.json"
    rc = subprocess.call([sys.executable, str(TOOL), str(plan_in), str(out),
                           "--types", "kv3_pv_v4n", "--guide", "relative.guide"])
    assert rc == 2
    assert not out.exists()


def test_cli_refuses_missing_guide_file(tmp_path):
    plan_in = tmp_path / "plan.json"
    plan_in.write_text(json.dumps(_plan()))
    out = tmp_path / "plan_override.json"
    rc = subprocess.call([sys.executable, str(TOOL), str(plan_in), str(out),
                           "--types", "kv3_pv_v4n", "--guide", str(tmp_path / "missing.guide")])
    assert rc == 2
    assert not out.exists()


def test_cli_refuses_to_clobber_existing_out(tmp_path):
    plan_in = tmp_path / "plan.json"
    plan_in.write_text(json.dumps(_plan()))
    guide = tmp_path / "real.guide"
    guide.write_text("GUIDE\n")
    out = tmp_path / "plan_override.json"
    out.write_text("{}")
    rc = subprocess.call([sys.executable, str(TOOL), str(plan_in), str(out),
                           "--types", "kv3_pv_v4n", "--guide", str(guide)])
    assert rc == 2
    assert out.read_text() == "{}"  # untouched


def test_cli_end_to_end_writes_out_and_traceable_receipt(tmp_path):
    plan_in = tmp_path / "plan.json"
    plan_data = _plan()
    plan_in.write_text(json.dumps(plan_data))
    guide = tmp_path / "m9_PROVISIONAL_kv3_pv_v4n.guide"
    guide.write_text("NET clk_PROVISIONAL_a__b M9 ...\n")
    out = tmp_path / "plan_override.json"
    rc = subprocess.call([sys.executable, str(TOOL), str(plan_in), str(out),
                           "--types", "kv3_pv_v4n", "--guide", str(guide),
                           "--why", "test"])
    assert rc == 0
    written = json.loads(out.read_text())
    assert written["die"]["layer_budget"]["type_m9_grant"]["types"] == ["kv3_pv_v4n"]
    assert written["partition_types"] == plan_data["partition_types"]  # everything else carried through unchanged

    receipt = json.loads((tmp_path / (out.name + ".receipt.json")).read_text())
    assert receipt["plan_in_sha256"] == hashlib.sha256(plan_in.read_bytes()).hexdigest()
    assert receipt["out_sha256"] == hashlib.sha256(out.read_bytes()).hexdigest()
    assert receipt["guide_sha256"] == hashlib.sha256(guide.read_bytes()).hexdigest()
    assert receipt["added"]["types"] == ["kv3_pv_v4n"]
    assert receipt["why"] == "test"

    # a second run against the same PLAN_IN with a different OUT must refuse once OUT already has a grant upstream:
    # re-running the CLI against the now-granted `out` (as a new plan_in) must refuse (never double-grant / overwrite)
    out2 = tmp_path / "plan_override2.json"
    rc2 = subprocess.call([sys.executable, str(TOOL), str(out), str(out2),
                           "--types", "kv3_pv_v4n", "--guide", str(guide)])
    assert rc2 == 1
    assert not out2.exists()
