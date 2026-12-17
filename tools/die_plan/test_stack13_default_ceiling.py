"""LAYER-DEFAULT 12-17 (OWNER rule): the default routing stack is M1-M9 (stack13 patch, MAX_ROUTING_LAYER = M9); a ceiling of M8 or lower is
never attempted unless OT_ALLOW_LOW_STACK=1 AND OT_ALLOW_LOW_STACK_REASON=<text> are set (the reason is logged into the kit's
stack_ceiling.json receipt); M10 / M11 only through the plan's listed exception layer_budget.stack_exception = {max, reason}.
    python3 -m pytest -q tools/die_plan/test_stack13_default_ceiling.py"""
import json
import re
from pathlib import Path

import pytest

import stack13 as S

LOW = {"OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": "owner-listed exception: fixture"}
EXC11 = {"stack_exception": {"max": "M11", "reason": "M10-M11 listed exception: fixture"}}


def test_default_is_m9_with_stack13_no_flags():
    r = S.resolve({}, {})
    assert r["wanted"] is True and r["max_layer"] == "M9" and r["low_stack_reason"] is None and r["exception"] is None
    assert S.wanted({}, {}) is True and S.wanted(None, {}) is True
    assert S.resolve({"stack_layers": 13}, {})["max_layer"] == "M9"
    assert S.resolve({"stack_layers": None, "partition_signal_max": "M7"}, {})["max_layer"] == "M9"


@pytest.mark.parametrize("env", [{"OT_GEN_STACK13_MAX": "M8"}, {"OT_GEN_STACK13_MAX": "M7"}, {"OT_GEN_STACK13": "0"},
                                 {"OT_GEN_STACK13": "0", "OT_GEN_STACK13_MAX": "M9"}])
def test_a_low_ceiling_is_refused_without_the_override(env):
    with pytest.raises(S.StackCeilingRefused, match="OT_ALLOW_LOW_STACK"):
        S.resolve({}, env)


@pytest.mark.parametrize("lb", [{"stack_layers": 8}, {"stack_layers": "9"}, {"stack_layers": 7}])
def test_a_plan_asking_a_low_stack_is_refused_without_the_override(lb):
    with pytest.raises(S.StackCeilingRefused, match="OT_ALLOW_LOW_STACK"):
        S.resolve(lb, {})


def test_the_override_needs_the_flag_and_a_reason():
    for env in ({"OT_ALLOW_LOW_STACK": "1"}, {"OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": "  "},
                {"OT_ALLOW_LOW_STACK_REASON": "because"}, {"OT_ALLOW_LOW_STACK": "yes", "OT_ALLOW_LOW_STACK_REASON": "because"}):
        with pytest.raises(S.StackCeilingRefused):
            S.resolve({}, dict(env, OT_GEN_STACK13_MAX="M8"))
    r = S.resolve({}, dict(LOW, OT_GEN_STACK13_MAX="M8"))
    assert r["wanted"] is True and r["max_layer"] == "M8" and r["low_stack_reason"] == LOW["OT_ALLOW_LOW_STACK_REASON"]
    r = S.resolve({}, dict(LOW, OT_GEN_STACK13="0"))
    assert r["wanted"] is False and r["low_stack_reason"] == LOW["OT_ALLOW_LOW_STACK_REASON"]
    assert S.resolve({"stack_layers": 8}, dict(LOW))["wanted"] is False


def test_m10_m11_only_through_the_listed_exception():
    for mx in ("M10", "M11"):
        with pytest.raises(S.StackCeilingRefused, match="stack_exception"):
            S.resolve({}, {"OT_GEN_STACK13_MAX": mx})
    with pytest.raises(S.StackCeilingRefused, match="stack_exception"):
        S.resolve({"stack_exception": {"max": "M10", "reason": "x"}}, {"OT_GEN_STACK13_MAX": "M11"})     # exception names another layer
    with pytest.raises(S.StackCeilingRefused, match="stack_exception"):
        S.resolve({"stack_exception": {"max": "M11", "reason": " "}}, {"OT_GEN_STACK13_MAX": "M11"})      # no reason
    with pytest.raises(S.StackCeilingRefused, match="stack_exception"):
        S.resolve({"stack_exception": {"max": "M9", "reason": "x"}}, {})                                   # an exception only lists M10 / M11
    r = S.resolve(EXC11, {"OT_GEN_STACK13_MAX": "M11"})
    assert r["max_layer"] == "M11" and r["exception"] == EXC11["stack_exception"]
    assert S.resolve(EXC11, {})["max_layer"] == "M9"                  # listing the exception never enables it by itself


def test_a_cons_kit_cap_is_a_low_stack():
    with pytest.raises(S.StackCeilingRefused, match="OT_CONS_KIT"):
        S.resolve({}, {"OT_CONS_KIT": "1"})                                   # default cap M6
    with pytest.raises(S.StackCeilingRefused, match="OT_CONS_KIT"):
        S.resolve({}, {"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M8"})
    with pytest.raises(S.StackCeilingRefused, match="OT_CONS_KIT"):           # requested M9, applied M7 (clamped to the kit top)
        S.resolve({}, {"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M9"}, cons_signal_max="M7")
    assert S.resolve({}, {"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M9"})["low_stack_reason"] is None
    assert S.resolve({}, {"OT_CONS_KIT": "0"})["low_stack_reason"] is None
    r = S.resolve({}, dict(LOW, OT_CONS_KIT="1"))
    assert r["wanted"] is True and r["cons_cap"] == "M6" and r["low_stack_reason"] == LOW["OT_ALLOW_LOW_STACK_REASON"]


def test_no_block_signal_on_m12_even_with_the_exception():
    with pytest.raises(S.StackCeilingRefused, match="M12 or above"):
        S.resolve({"stack_exception": {"max": "M11", "reason": "x"}}, {"OT_GEN_STACK13_MAX": "M12"})
    with pytest.raises(S.StackCeilingRefused, match="M12 or above"):
        S.resolve({}, {"OT_GEN_STACK13_MAX": "M13"}, plan_known=False)


def test_the_plan_schema_carries_the_listed_exception_key():
    import copy
    import schema
    raw = json.loads((Path(__file__).parent / "examples" / "tiny_plan.json").read_text())
    ok = copy.deepcopy(raw)
    ok["die"].setdefault("layer_budget", {})["stack_exception"] = {"max": "M11", "reason": "listed: fixture"}
    assert schema.validate_structure(ok) == []
    assert schema.Plan(ok).layer_budget["stack_exception"]["max"] == "M11"
    for bad in ({"max": "M9", "reason": "x"}, {"max": "M11"}, {"max": "M11", "reason": ""}):
        b = copy.deepcopy(raw)
        b["die"].setdefault("layer_budget", {})["stack_exception"] = bad
        assert any("stack_exception" in e for e in schema.validate_structure(b)), bad


def test_receipt_records_ceiling_and_override_reason(tmp_path):
    r = S.resolve({}, dict(LOW, OT_GEN_STACK13_MAX="M8"))
    S.write_ceiling_receipt(tmp_path, r, "unit")
    got = json.loads((tmp_path / "stack_ceiling.json").read_text())
    assert got["max_layer"] == "M8" and got["low_stack_reason"] == LOW["OT_ALLOW_LOW_STACK_REASON"] and got["via"] == "unit"
    S.write_ceiling_receipt(tmp_path, S.resolve({}, {}), "unit")
    assert json.loads((tmp_path / "stack_ceiling.json").read_text())["max_layer"] == "M9"


def test_a_kit_generated_with_no_flags_is_m9_with_the_stack13_files(tmp_path, monkeypatch):
    import gen_phys
    import schema
    for k in ("OT_GEN_STACK13", "OT_GEN_STACK13_MAX", "OT_ALLOW_LOW_STACK", "OT_ALLOW_LOW_STACK_REASON", "OT_GEN_M8_GRANT"):
        monkeypatch.delenv(k, raising=False)
    plan = Path(__file__).parent / "examples" / "tiny_plan.json"
    kit = gen_phys.write_type_kit(schema.Plan(json.loads(plan.read_text())), "mid", str(tmp_path), [])
    cfg = (kit / "config.mk").read_text()
    assert re.findall(r"(?m)^export MAX_ROUTING_LAYER = (\S+)", cfg) == ["M9"]
    for n in ("stack13_kit.json", "stack13.lef", "stack13.rcx.rules", "stack13.py"):
        assert (kit / n).is_file(), n
    assert "override export TECH_LEF = /work/stack13.lef" in cfg
    rec = json.loads((kit / "stack_ceiling.json").read_text())
    assert rec["max_layer"] == "M9" and rec["low_stack_reason"] is None


def test_a_kit_with_an_m8_request_is_refused_and_the_override_is_logged(tmp_path, monkeypatch):
    import gen_phys
    import schema
    for k in ("OT_GEN_STACK13", "OT_ALLOW_LOW_STACK", "OT_ALLOW_LOW_STACK_REASON"):
        monkeypatch.delenv(k, raising=False)
    plan = Path(__file__).parent / "examples" / "tiny_plan.json"
    monkeypatch.setenv("OT_GEN_STACK13_MAX", "M8")
    with pytest.raises(S.StackCeilingRefused, match="OT_ALLOW_LOW_STACK"):
        gen_phys.write_type_kit(schema.Plan(json.loads(plan.read_text())), "mid", str(tmp_path / "a"), [])
    monkeypatch.setenv("OT_ALLOW_LOW_STACK", "1")
    monkeypatch.setenv("OT_ALLOW_LOW_STACK_REASON", "fixture: low stack on purpose")
    kit = gen_phys.write_type_kit(schema.Plan(json.loads(plan.read_text())), "mid", str(tmp_path / "b"), [])
    assert re.findall(r"(?m)^export MAX_ROUTING_LAYER = (\S+)", (kit / "config.mk").read_text()) == ["M8"]
    assert json.loads((kit / "stack_ceiling.json").read_text())["low_stack_reason"] == "fixture: low stack on purpose"
