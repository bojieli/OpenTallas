"""bind refuses a plan with keys the tool's schema does not know, by name (an old tool + a new key must stop, not solve something else)."""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind  # noqa: E402
import schema  # noqa: E402

EX = json.loads((HERE / "examples" / "tiny_plan.json").read_text())


def test_known_plan_has_no_unknown_keys():
    assert bind.unknown_plan_keys(copy.deepcopy(EX)) == []


def test_new_key_stops_by_name():
    p = copy.deepcopy(EX)
    t = next(iter(p["partition_types"]))
    p["partition_types"][t].setdefault("clock", {})["invented_by_a_newer_tool"] = 1
    got = bind.unknown_plan_keys(p)
    assert [k for k, _, _ in got] == ["invented_by_a_newer_tool"]


def test_old_tool_with_a_new_reset_key_stops_by_name():
    """simulates rt 395038ab57c8: the schema of the tool lacks reset.far_parent_pins, the plan carries it"""
    p = copy.deepcopy(EX)
    p.setdefault("reset", {})["far_parent_pins"] = True
    props = schema.SCHEMA["properties"]["reset"]["properties"]
    saved = props.pop("far_parent_pins")
    try:
        got = bind.unknown_plan_keys(p)
    finally:
        props["far_parent_pins"] = saved
    assert [k for k, _, _ in got] == ["far_parent_pins"]
    assert bind.unknown_plan_keys(p) == []          # the current tool knows it
